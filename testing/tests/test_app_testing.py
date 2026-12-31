"""Tests for the shared parts, using a plain image."""

from __future__ import annotations

import json
from typing import TYPE_CHECKING

import pytest

if TYPE_CHECKING:
    from app_testing import Supervisor
    from app_testing.plugin import StartApp

pytest_plugins = ["pytester"]


def test_logs_and_exit_code(start_app: StartApp) -> None:
    """The log and exit code of an app can be used."""
    app = start_app(env={"SCRIPT": "echo one; echo two; exit 7"})

    app.wait_for_log("two")
    assert app.wait_for_exit() == 7
    assert not app.is_running
    assert app.logs.split() == ["one", "two"]


def test_other_image(start_app: StartApp, image: str) -> None:
    """Another image can be started than the one that is being tested."""
    app = start_app(image=image, env={"SCRIPT": "echo hi"})

    assert app.wait_for_exit() == 0


def test_stop(start_app: StartApp) -> None:
    """An app is asked to stop, instead of killed."""
    app = start_app(
        env={
            "SCRIPT": "trap 'echo bye; exit 3' TERM; echo hi;"
            " while true; do sleep 0.1; done"
        }
    )
    app.wait_for_log("hi")

    assert app.is_running
    assert app.stop() == 3
    assert "bye" in app.logs


def test_wait_for_log_counts(start_app: StartApp) -> None:
    """Waiting for something to be logged twice does not stop after once."""
    app = start_app(env={"SCRIPT": "echo hi; sleep 1; echo hi; sleep 60"})

    app.wait_for_log("hi", times=2)
    assert app.logs.count("hi") == 2


def test_wait_for_log_failures(start_app: StartApp) -> None:
    """The log of the app is shown if it never logs what is expected."""
    app = start_app(env={"SCRIPT": "echo oops; exit 1"})
    with pytest.raises(pytest.fail.Exception, match=r"exit code 1.*(?s:.)*oops"):
        app.wait_for_log("ready")

    app = start_app(env={"SCRIPT": "echo busy; sleep 60"})
    with pytest.raises(pytest.fail.Exception, match=r"within 1 seconds:\nbusy"):
        app.wait_for_log("ready", timeout=1)


def test_run(start_app: StartApp) -> None:
    """Commands can be run in an app, and have to work."""
    app = start_app(env={"SCRIPT": "sleep 60"})

    assert app.run("echo", "hello").strip() == "hello"
    with pytest.raises(pytest.fail.Exception, match="gave 1"):
        app.run("false")


def test_supervisor(start_app: StartApp, supervisor: Supervisor) -> None:
    """An app can reach the Supervisor, on the socket it gets."""
    supervisor.options = {"name": "value"}
    app = start_app(env={"SCRIPT": "sleep 60"}, supervisor=supervisor)

    command = 'curl -s --unix-socket "$SUPERVISOR_SOCKET" http://localhost'
    answer = app.run("sh", "-c", f"{command}/addons/self/options/config")
    assert answer == '{"result": "ok", "data": {"name": "value"}}'
    answer = app.run("sh", "-c", f"{command}/addons/self/info")
    assert json.loads(answer)["data"]["options"] == {"name": "value"}
    answer = app.run("sh", "-c", f"{command}/other")
    assert answer == '{"result": "error", "message": "Unknown: /other"}'
    assert supervisor.requests[-1] == "/other"


def test_image_is_required(pytester: pytest.Pytester) -> None:
    """It's clear what to do when the image is missing."""
    pytester.makepyfile("def test_something(start_app): ...")
    pytester.runpytest().stdout.fnmatch_lines(["*Tell which image to test*--image*"])
