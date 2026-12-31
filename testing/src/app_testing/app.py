"""An app, running in a container."""

from __future__ import annotations

import time
from typing import TYPE_CHECKING

import pytest

if TYPE_CHECKING:
    from collections.abc import Callable

    from testcontainers.core.container import DockerContainer


class App:
    """An app, running in a container."""

    def __init__(self, container: DockerContainer) -> None:
        """Use a container that has been started."""
        self._testcontainer = container
        self._container = container.get_wrapped_container()

    @property
    def logs(self) -> str:
        """Everything the app logged so far."""
        return self._container.logs().decode(errors="replace")

    @property
    def is_running(self) -> bool:
        """Whether the app is running."""
        self._container.reload()
        return self._container.status == "running"

    @property
    def exit_code(self) -> int:
        """The exit code of the app, once it has stopped."""
        self._container.reload()
        return self._container.attrs["State"]["ExitCode"]

    def run(self, *command: str) -> str:
        """Run a command inside the app that has to work, and return its output."""
        result = self._testcontainer.exec(list(command))
        output = result.output.decode(errors="replace")
        if result.exit_code:
            pytest.fail(f"{' '.join(command)} gave {result.exit_code}:\n{output}")
        return output

    def stop(self, timeout: int = 20) -> int:
        """Ask the app to stop, like the Supervisor does, and return its exit code."""
        self._container.stop(timeout=timeout)
        return self.exit_code

    def wait_for_exit(self, timeout: float = 30) -> int:
        """Wait until the app stops by itself, and return its exit code."""
        self._wait(lambda: not self.is_running, "stop", timeout)
        return self.exit_code

    def wait_for_log(self, text: str, *, times: int = 1, timeout: float = 30) -> None:
        """Wait until the app has logged something, and keep it from hanging."""

        def logged() -> bool:
            # In this order, to not miss the last things it logged
            running = self.is_running
            if self.logs.count(text) >= times:
                return True
            if not running:
                pytest.fail(
                    f"The app stopped with exit code {self.exit_code}, without"
                    f" logging {text!r}:\n{self.logs}"
                )
            return False

        self._wait(logged, f"log {text!r}", timeout)

    def _wait(self, condition: Callable[[], bool], what: str, timeout: float) -> None:
        """Wait until something is the case."""
        end = time.monotonic() + timeout
        while not condition():
            if time.monotonic() > end:
                pytest.fail(
                    f"The app did not {what} within {timeout:g} seconds:\n{self.logs}"
                )
            time.sleep(0.1)
