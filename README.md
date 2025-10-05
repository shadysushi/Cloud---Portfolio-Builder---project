## Student Digital Portfolio Builder (Flask)

A Flask app for students to create and share professional portfolio pages without coding.

### Features
- User registration and login
- Dashboard to manage profile, skills, education, projects
- Public portfolio page at `/@username`
- Bootstrap 5 UI
- SQLite locally, Postgres on Heroku

### Quickstart (Local)
1. Ensure Python 3.11+ is installed.
2. Install dependencies:
   ```bash
   pip3 install -r requirements.txt
   ```
3. Initialize the database:
   ```bash
   python3 manage.py init-db
   ```
4. Run the dev server:
   ```bash
   FLASK_APP=wsgi:app FLASK_ENV=development flask run -p 5000
   ```
5. Visit `http://localhost:5000`.

### Environment
Copy `.env.example` to `.env` and adjust values. For local SQLite, defaults will work.

### Deployment (Heroku)
1. Create app and add Postgres addon:
   ```bash
   heroku create <app-name>
   heroku addons:create heroku-postgresql:mini --app <app-name>
   ```
2. Push code:
   ```bash
   git push heroku HEAD:main
   ```
3. Set config vars:
   ```bash
   heroku config:set SECRET_KEY=$(python3 - <<'PY'\nimport secrets; print(secrets.token_urlsafe(32))\nPY\n) --app <app-name>
   ```
4. Run release task (auto via Procfile) or manually:
   ```bash
   heroku run python manage.py init-db --app <app-name>
   ```
5. Scale web:
   ```bash
   heroku ps:scale web=1 --app <app-name>
   ```

### Notes
- Heroku will use `Procfile` with Gunicorn and run DB init in release phase.
- If using Heroku's Postgres, `DATABASE_URL` is provided; the app automatically handles `postgres://` to `postgresql://`.
