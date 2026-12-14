# Deployment guide

## Recommended host

Render is the simplest option for this app because it supports Docker, environment variables, and a health check endpoint.

## Prerequisites

- GitHub repository connected to Render
- A valid Google YouTube Data API key
- Docker installed locally if you want to test builds

## Set environment variables

On Render or your hosting platform, set:

- `YOUTUBE_API_KEY` = your real YouTube API key
- `FLASK_ENV` = `production`

## Deploy using Docker

The project already includes a Dockerfile, so deployment is straightforward:

```bash
docker build -t youtube-rando .
docker run -e YOUTUBE_API_KEY=your_key_here -e FLASK_ENV=production -p 5000:5000 youtube-rando
```

## Health check

The app exposes:

- `/health` -> returns service status

## Render deployment

1. Push this repo to GitHub.
2. In Render, create a new Web Service.
3. Connect the repo.
4. Choose Docker.
5. Use the existing Dockerfile.
6. Add `YOUTUBE_API_KEY` as a secret environment variable.
7. Set `FLASK_ENV=production`.
8. Deploy.

## Production notes

- Keep the API key off the frontend.
- Do not commit secrets to source control.
- Use HTTPS only.
- Keep the app behind a reverse proxy or PaaS-managed SSL.
- Monitor `/health` and app logs after deployment.
