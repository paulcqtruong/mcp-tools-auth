# Example of custom authentication for MCP tools

The project emonstrates per-tool authentication and authorization using scopes, as recommended for an MCP-style server. Adjust the TOKENS and scopes for your real identity and authorization needs.

A complete FastAPI example demonstrating per-tool (endpoint) authentication for an MCP-like server, along with a test script. This code enforces OAuth2 scopes per endpoint. It includes everything: FastAPI app, dummy OAuth2 logic, endpoints, and a working test suite using FastAPI’s TestClient.

## How to Run

### Create a virtual environment (recommended)
   ```sh
   uv venv .venv
   source .venv/bin/activate
   ```

### Install dependencies
- All dependencies are now managed in `pyproject.toml`.
- Install all dependencies: `uv sync`
- Add new dependencies: `uv add <package>`
- Remove dependencies: `uv remove <package>`
- Lock dependencies: `uv lock`
- Update dependencies: `uv pip install --upgrade <package>`

### Run the server in one terminal:

```sh
uv run server.py
```

### Run tests
In another terminal, run the tests:

```sh
uv run test_server.py
```

