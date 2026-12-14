# Deployment guide

## Recommended host

Render is the simplest option for this app because it supports native Python apps, environment variables, and a health check endpoint.

## Prerequisites

- GitHub repository connected to Render
- A valid Google YouTube Data API key

## Set environment variables

On Render or your hosting platform, set:

- `YOUTUBE_API_KEY` = your real YouTube API key
- `FLASK_ENV` = `production`

## Health check

The app exposes:

- `/health` -> returns service status

## Render deployment

1. Push this repo to GitHub.
2. In Render, create a new Web Service.
3. Connect the repo.
4. Choose Python 3 (or let Render use `render.yaml`).
5. Set Build Command to `pip install -r requirements.txt`.
6. Set Start Command to `python -m waitress --listen=*:$PORT backEnd.app1:app`.
7. Add `YOUTUBE_API_KEY` as a secret environment variable and `FLASK_ENV=production`.
8. Deploy.

## Production notes

- Keep the API key off the frontend.
- Do not commit secrets to source control.
- Use HTTPS only.
- Keep the app behind a reverse proxy or PaaS-managed SSL.
- Monitor `/health` and app logs after deployment.
