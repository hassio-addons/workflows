"""A Supervisor that is just real enough for an app to start."""

from __future__ import annotations

import json
import tempfile
import threading
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler
from pathlib import Path
from socketserver import ThreadingUnixStreamServer
from typing import TYPE_CHECKING, Any, Self

if TYPE_CHECKING:
    from types import TracebackType


class Supervisor:
    """A Supervisor, on the socket each app gets.

    Change `options` for the configuration of the app, and `responses` for
    anything else, before starting the app.
    """

    SOCKET_FOLDER = "/run/supervisor/api"
    SOCKET = f"{SOCKET_FOLDER}/supervisor.sock"

    def __init__(self) -> None:
        """Prepare the answers."""
        self.options: dict[str, Any] = {}
        self.responses: dict[str, Any] = {
            "/supervisor/ping": {},
            "/info": {
                "arch": "amd64",
                "homeassistant": "2026.12.0",
                "machine": "generic-x86-64",
                "operating_system": "Home Assistant OS 18.0",
                "supervisor": "2026.12.0",
            },
            "/addons/self/info": {
                "description": "An app that is being tested",
                "name": "Test app",
                "update_available": False,
                "version": "1.0.0",
                "version_latest": "1.0.0",
            },
        }
        self.requests: list[str] = []

    def __enter__(self) -> Self:
        """Start answering."""
        supervisor = self

        class Handler(BaseHTTPRequestHandler):
            """Answer the requests of the app."""

            def do_GET(self) -> None:
                """Answer a request."""
                supervisor.requests.append(self.path)
                data = supervisor.response(self.path)
                if data is None:
                    status = HTTPStatus.NOT_FOUND
                    answer = {"result": "error", "message": f"Unknown: {self.path}"}
                else:
                    status = HTTPStatus.OK
                    answer = {"result": "ok", "data": data}

                body = json.dumps(answer).encode()
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *_: object) -> None:
                """Keep quiet. A socket has no address to log either."""

        self._folder = tempfile.TemporaryDirectory()
        path = Path(self._folder.name)
        self._server = ThreadingUnixStreamServer(str(path / "supervisor.sock"), Handler)
        # An app that is still connected should not keep us from stopping
        self._server.daemon_threads = True
        # Whatever user the app runs as, it has to be able to use it
        path.chmod(0o755)
        (path / "supervisor.sock").chmod(0o666)
        threading.Thread(target=self._server.serve_forever, daemon=True).start()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        """Stop answering."""
        self._server.shutdown()
        self._server.server_close()
        self._folder.cleanup()

    def response(self, path: str) -> Any | None:  # noqa: ANN401
        """Return the answer to a request, or None if there isn't any."""
        data = self.responses.get(path)
        if path == "/addons/self/info" and data is not None:
            return {"options": self.options, **data}
        if path == "/addons/self/options/config" and data is None:
            return self.options
        return data

    @property
    def folder(self) -> str:
        """The folder with the socket, to use in the app."""
        return self._folder.name
