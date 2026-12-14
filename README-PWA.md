# Production PWA checklist

## Backend
- [ ] Keep the YouTube API key in environment variables only.
- [ ] Add `/health` endpoint for uptime checks.
- [ ] Validate query length and target duration.
- [ ] Add rate limiting for `/search`.
- [ ] Restrict CORS to the app domain if needed.
- [ ] Run the app behind a WSGI server in production.
- [ ] Log failures without exposing secrets.
- [ ] Add HTTPS termination via your hosting platform.

## Frontend / PWA
- [ ] Mobile-first layout for phone screens.
- [ ] Large tap targets and clearer status messaging.
- [ ] Manifest file with app name, theme color, and icons.
- [ ] Service worker for caching app shell assets.
- [ ] Offline fallback page.
- [ ] Installable app experience on supported mobile browsers.
- [ ] Touch-friendly buttons and input controls.

## Testing
- [ ] Verify `/health` returns HTTP 200.
- [ ] Test invalid empty queries.
- [ ] Test 429 responses on repeat requests.
- [ ] Test mobile layout on real devices.
- [ ] Test offline fallback behavior.
- [ ] Validate API errors gracefully in the UI.

## Deployment
- [ ] Set production environment variables on the host.
- [ ] Run with Docker or your chosen platform.
- [ ] Use HTTPS in production.
- [ ] Set up CI/CD pipeline.
- [ ] Add uptime monitoring.
- [ ] Add crash/error reporting.
