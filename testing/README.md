# App testing

Tests an image for real: it starts a container, with a Supervisor that is just
real enough for the app to work. It's a plugin for [pytest], and uses
[Testcontainers].

```python
def test_app_stops_cleanly(start_app, supervisor):
    supervisor.options["log_level"] = "debug"
    app = start_app(supervisor=supervisor)

    app.wait_for_log("Starting NGINX")
    assert app.stop() == 0
```

- **`start_app`** starts the image, and returns the running app. It takes
  environment variables (`env`) and a Supervisor (`supervisor`), and removes the
  container after the test. Give it the name of an image to start another one.
- **`supervisor`** is a Supervisor for the app. Change its `options` to configure
  the app, and `responses` to have it answer other requests.
- **`image`** is the name of the image that is being tested.

A running app has `logs`, `is_running` and `exit_code`, and can `run` a command,
`stop`, `wait_for_log` and `wait_for_exit`.

## Using it

Put this in `tests/requirements.txt`, using the latest commit of this repository:

```text
app-testing @ git+https://github.com/hassio-addons/workflows@<commit>#subdirectory=testing
```

Then build the image, and run the tests with [uv]:

```bash
docker build --tag test-app example
uv run --no-project --with-requirements tests/requirements.txt \
  pytest tests --image test-app
```

## Working on it

```bash
cd testing
docker build --tag test-app-testing tests
uv run pytest --image test-app-testing
uvx ruff check && uvx ruff format --check
```

[pytest]: https://docs.pytest.org
[testcontainers]: https://testcontainers-python.readthedocs.io
[uv]: https://docs.astral.sh/uv/
