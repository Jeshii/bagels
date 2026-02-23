# Development Notes — Bagels App

Purpose
- Short guide for future contributors and next development steps for this minimal Flask + SQLite app.

Project layout
- `app.py` — Flask app, SQLAlchemy model (`Bagel`) and `init_db()` helper.
- `run.py` — development runner (recreates DB with `force=True` during dev).
- `requirements.txt` — Python dependencies.
- `templates/index.html` — single-page UI: searchable list + details panel.
- `static/style.css` — styles for search/list/details UI.
- `bagels.db` — SQLite database (ignored by .gitignore).

Quick start (development)
1. Create and activate a virtualenv:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Run the app (development):
   ```bash
   python run.py
   ```
   App serves on http://127.0.0.1:5001/ by default.

Database and seeding
- The app uses SQLite (`bagels.db`) and `init_db(seed=True, force=False)` to create and optionally seed sample recipes.
- During active development `run.py` calls `init_db(force=True)` to recreate the database so model changes appear immediately. In production, do not use `force=True`.
- For schema migrations in a persistent environment, add Alembic and migration scripts.

Making changes
- Models: update `Bagel` in `app.py` and add migrations (Alembic) for production.
- Routes: add new Flask routes in `app.py` (or split into a package for larger apps).
- Templates: `templates/index.html` currently renders all recipes server-side and uses client-side JS for search and details. Consider converting to a SPA or adding server-side endpoints for filtered search.
- Static assets: add build steps if you introduce tooling (npm, esbuild, etc.).

Frontend behavior
- Search is client-side: typing filters the visible list; a clear button resets the input.
- Clicking a recipe shows its details in the details panel.
- Accessibility: the details panel uses `aria-live` and buttons are keyboard-focusable; consider further ARIA improvements and keyboard shortcuts.

Testing & CI
- Add `pytest` for unit tests (models, simple route tests). Use `test` DB or fixtures to isolate DB state.
- Add a CI workflow (GitHub Actions) to install deps, run tests, and lint.

Formatting & linting
- Recommend `black` for formatting and `ruff` for linting; add `pyproject.toml` and `requirements-dev.txt` if desired.

Docker & deployment
- For deployment, add a `Dockerfile` and optionally `docker-compose` for local dev with a persistent DB or managed DB service.
- Move configuration (ports, DB URL, SECRET_KEY) to environment variables.

Next suggested features
- Add CRUD endpoints and a small admin UI for creating/editing/deleting recipes.
- Add server-side search and pagination for large recipe sets.
- Add user accounts and authentication for protected actions.
- Add API endpoints (JSON) for mobile or JS clients.
- Add tests for the UI (Playwright or Cypress) if you add complex JS behavior.

Notes
- Keep changes small and test DB behavior when modifying models. If you change columns, recreate DB during dev or add proper migrations for production.
- When expanding the app, split `app.py` into a package (e.g., `bagels/__init__.py`, `bagels/models.py`, `bagels/routes.py`) to keep code organized.

Contact
- Leave notes in this file for future contributors with decisions and TODOs.
