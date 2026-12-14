from pathlib import Path
import logging
import os
import traceback

from flask import Flask, jsonify, request

from .rate_limiter import InMemoryRateLimiter

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontEnd"

# Imports the functions from the script. Try package-relative import when
# running as a module (python -m backEnd.app1). Fall back to top-level
# import for local script runs.
try:
    from .youTubeRandomizer import find_random_video, pretty_time
except Exception:
    from youTubeRandomizer import find_random_video, pretty_time

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s - %(message)s",
)
logger = logging.getLogger(__name__)
rate_limiter = InMemoryRateLimiter(limit_per_minute=30)

app = Flask(__name__, static_folder=str(FRONTEND_DIR), static_url_path='')
app.config["JSON_SORT_KEYS"] = False


@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "SAMEORIGIN"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    return response


@app.route('/health')
def health():
    return jsonify({
        "status": "ok",
        "service": "youtube-rando",
        "environment": os.getenv("FLASK_ENV", "development"),
    })


@app.route('/')
def home():
    return app.send_static_file('youTubeRandomizerfull.html')


@app.route('/search', methods=['GET'])
def search():
    try:
        client_key = request.remote_addr or 'unknown'
        if not rate_limiter.allow(client_key):
            return jsonify({'error': 'Too many requests. Please try again in a minute.'}), 429

        query = request.args.get('q', '').strip()
        target_minutes = request.args.get('target', 10, type=int)

        if not query:
            return jsonify({'error': 'No query provided'}), 400

        if len(query) > 120:
            return jsonify({'error': 'Query is too long'}), 400

        if target_minutes < 1 or target_minutes > 180:
            return jsonify({'error': 'Target must be between 1 and 180 minutes'}), 400

        video, error = find_random_video(query, target_minutes=target_minutes)

        if error:
            logger.info("No match: %s", error)
            return jsonify({'error': error}), 404

        return jsonify({
            'title': video['title'],
            'length': pretty_time(video['duration_seconds']),
            'url': video['url'],
        })
    except Exception as exc:
        logger.error("Unhandled exception in /search: %s", exc)
        logger.debug(traceback.format_exc())
        return jsonify({'error': 'Internal server error'}), 500


@app.errorhandler(Exception)
def handle_exception(e):
    logger.exception("Unhandled exception: %s", e)
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    app.run(debug=False, port=5000)