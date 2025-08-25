# Deploying Online School on Railway/Railpack (Docker or Nixpacks)

## Option A — Dockerfile (recommended)
1) Put this `Dockerfile` at the **repo root** (same level as `manage.py` and `requirements.txt`).
2) Push to GitHub and connect the repo in Railway.
3) Railway auto-builds Docker and runs:
   `python manage.py migrate --noinput && gunicorn online_school.wsgi:application --bind 0.0.0.0:$PORT`

## Option B — Nixpacks (no Dockerfile)
1) Remove the Dockerfile (Railway prefers Dockerfile if present).
2) Keep `nixpacks.toml` at the root. Railway will:
   - install deps from `requirements.txt`
   - run collectstatic
   - start gunicorn via the `start.cmd`

## Notes
- Ensure `requirements.txt` includes `gunicorn`.
- In `online_school/settings.py`, set:
    STATIC_ROOT = BASE_DIR / "staticfiles"
    STATIC_URL = "/static/"
  Then run `python manage.py collectstatic --noinput` during build.
- Set env vars (optional): `SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS`, DB URL, SMTP creds.
