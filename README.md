# YouTube Randomizer — Docker quickstart

Build the container locally:

```bash
docker build -t youtrando:latest .
```

Run the container (provide your YouTube API key as an environment variable):

```bash
docker run -e YOUTUBE_API_KEY=your_api_key_here -p 5000:5000 youtrando:latest
```

Visit: http://localhost:5000/

Notes:
- The app runs with `waitress` (WSGI) inside the container. `requirements.txt` is used to install dependencies.
- For development, copy `.env.example` to `.env` and fill in `YOUTUBE_API_KEY`.
- For production, set `YOUTUBE_API_KEY` in your host/CI/CD environment instead of committing it.

Next steps:
- Add a `docker-compose.yml` if you plan to run additional services (databases, caches).
- Add a CI job to build the image and push to a registry (GitHub Actions, GitLab CI, etc.).
