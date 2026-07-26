# primera_api — AGENTS.md

## Stack
- **Python 3.14** (per `.python-version`)
- **Flask** single-module app in `main.py`
- **UV** for package management (use `uv add`, `uv sync`, `uv run`)

## Setup
```powershell
uv venv .venv
.venv\Scripts\activate
uv sync
```

## Run
```powershell
uv run flask --app main run --debug
```

## Entrypoint
`main.py` — registers a single route (`/`) that renders `templates/index.html`.

## Notable
- No `app.run()` call in `main.py`; relies on Flask CLI.
- No tests, lint, or type-check configuration yet.
- Dev server is standard Flask (debug mode off by default).
