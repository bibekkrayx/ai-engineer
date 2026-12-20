# Python workspace

From the repository root, run `uv sync --locked --all-packages`. UV uses Python 3.13 and installs the root project and all workspace members into `.venv` using the root `uv.lock`. Set your IDE interpreter to the repository’s `.venv/bin/python`.

Run commands from the member directory so relative paths and local configuration resolve there:

```sh
# Run these examples from the repository root
uv --directory 0-llm-calling run --all-packages python main.py
uv --directory 3-new-aiagent run --all-packages python main.py
uv --directory 3-coding-agent run --all-packages python main.py
uv --directory 4-langchain run --all-packages python main.py
uv --directory 0-rag run --all-packages uvicorn app.main:app
uv --directory 0-fastapi/dabbewala run --all-packages uvicorn main:app
uv --directory 0-fastapi/legal-doc-analysis run --all-packages uvicorn main:app
```

The FastAPI examples in `0-fastapi/1basic` and `0-fastapi/2-pincode-lookup` also use `uvicorn main:app` from their respective directories. The Rangmanch entry point currently imports `cgitb`, which Python 3.13 removed. Its original Python 3.11 environment also failed at startup because a route declares `response_model=[ReviewRead]`.

Use `uv add <dependency>` inside a member, or `uv add --package <member-name> <dependency>` from the root. UV updates the member’s `pyproject.toml` and the root lockfile. Use `uv lock` to resolve the whole workspace and `uv sync --all-packages` to install every member’s dependencies. A scoped `uv sync` can remove packages that belong only to other members.
