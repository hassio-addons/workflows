"""The fixtures to test an app with."""

from __future__ import annotations

from contextlib import ExitStack
from typing import TYPE_CHECKING, Protocol

import pytest
from testcontainers.core.config import testcontainers_config
from testcontainers.core.container import DockerContainer

from .app import App
from .supervisor import Supervisor

if TYPE_CHECKING:
    from collections.abc import Iterator

# The fixtures remove their containers, so there is no need for the container
# that Testcontainers uses to clean up.
testcontainers_config.ryuk_disabled = True


class StartApp(Protocol):
    """Start an app."""

    def __call__(
        self,
        image: str | None = None,
        *,
        env: dict[str, str] | None = None,
        supervisor: Supervisor | None = None,
    ) -> App:
        """Start an image, with environment variables and a Supervisor if given."""


def pytest_addoption(parser: pytest.Parser) -> None:
    """Add the option to choose the image."""
    parser.addoption("--image", help="the image to test")


@pytest.fixture(scope="session")
def image(request: pytest.FixtureRequest) -> str:
    """Return the image that is being tested."""
    if not (name := request.config.getoption("--image")):
        pytest.fail("Tell which image to test, using --image", pytrace=False)
    return name


@pytest.fixture
def supervisor() -> Iterator[Supervisor]:
    """Provide a Supervisor for the app."""
    with Supervisor() as instance:
        yield instance


@pytest.fixture
def start_app(image: str) -> Iterator[StartApp]:
    """Provide a function to start an app, which is removed after the test."""
    default = image
    with ExitStack() as containers:

        def start(
            image: str | None = None,
            *,
            env: dict[str, str] | None = None,
            supervisor: Supervisor | None = None,
        ) -> App:
            container = DockerContainer(image or default, env=dict(env or {}))
            if supervisor:
                container.with_env("SUPERVISOR_SOCKET", supervisor.SOCKET)
                container.with_volume_mapping(
                    supervisor.folder, supervisor.SOCKET_FOLDER, "ro"
                )
            return App(containers.enter_context(container))

        yield start
