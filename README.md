# Bagels — Simple Bagel Recipe App

Minimal Flask app demonstrating a bagel recipes landing page backed by SQLite.

Setup

1. Create a virtual environment and install dependencies:

````markdown
# Bagels — Simple Bagel Recipe App

Minimal Flask app demonstrating a bagel recipes landing page backed by SQLite.

Setup

1. Create a virtual environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run the app:

```bash
# recommended dev runner (recreates dev DB and starts on 5001)
python run.py
```

Open http://127.0.0.1:5001/ to view the landing page.

Configuration & environment

- `run.py` is the recommended development entrypoint: it recreates the local `bagels.db` for convenience and starts the dev server on port 5001. Do not use `run.py` in production.
- To customize behavior (for example, a different port or whether the DB is force-recreated), either edit `run.py` or run the application programmatically using `create_app()` from `app.py`.
- You can enable Flask-style debugging with environment variables (for example `FLASK_DEBUG=1`) when running a Flask development server. For a production-ready deployment, move configuration values such as the database URL and `SECRET_KEY` into environment variables and use a WSGI server (e.g. Gunicorn).
- Before relying on a persistent database in production, add proper migrations (Alembic) rather than recreating the SQLite file.

````
