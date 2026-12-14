# YouTube Randomizer

A lightweight Flask + PWA web app that searches YouTube by keywords and target duration, then picks a random matching video.

## Quickstart

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Create a local `.env` file from `.env.example` and set `YOUTUBE_API_KEY`.

3. Run the server:

```bash
python -m backEnd.app1
```

Or run with Waitress (production WSGI server):

```bash
python -m waitress --listen=*:5000 backEnd.app1:app
```

4. Visit: `http://localhost:5000/`

## Tests

```bash
python tools/error_check_template.py
```

## Notes
- For production, set `YOUTUBE_API_KEY` and `FLASK_ENV=production` in your host's environment variables instead of committing `.env`.
