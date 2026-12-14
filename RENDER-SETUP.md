# Render Deployment: Step-by-Step Guide

## Prerequisites

1. **GitHub account** with your repo pushed
2. **YouTube API key** (get one from [Google Cloud Console](https://console.cloud.google.com/))
3. **Render account** (sign up free at [render.com](https://render.com))

---

## Step 1: Prepare Your GitHub Repo

Make sure your repo is pushed to GitHub with all the new PWA and deployment files:

```bash
git add .
git commit -m "Add PWA, CI, and production deployment setup"
git push origin main
```

Verify these files are in your repo:
- `Dockerfile`
- `render.yaml`
- `requirements.txt`
- `backEnd/app1.py`
- `frontEnd/youTubeRandomizerfull.html`
- `frontEnd/manifest.json`
- `frontEnd/service-worker.js`

---

## Step 2: Create Render Account

1. Go to [render.com](https://render.com)
2. Click **Sign up** (use GitHub to connect directly)
3. Authorize Render to access your GitHub account

---

## Step 3: Connect Your GitHub Repo to Render

1. From the Render dashboard, click **New +**
2. Select **Web Service**
3. Click **Connect a repository**
4. Find and select `youTubeRandoProject` (or your repo name)
5. Click **Connect**

---

## Step 4: Configure the Service

Fill in these fields:

| Field | Value |
|-------|-------|
| Name | `youtube-rando` |
| Environment | `Docker` |
| Build Command | *(leave blank - Render auto-detects)* |
| Start Command | *(leave blank - uses Dockerfile CMD)* |
| Plan | `Free` (or paid if you want guaranteed uptime) |

---

## Step 5: Add Environment Variables

1. Scroll to **Environment Variables**
2. Click **Add Environment Variable**
3. Add these two:

**Variable 1:**
- Key: `YOUTUBE_API_KEY`
- Value: *(paste your YouTube API key)*
- Check the **Secret** checkbox (so it doesn't appear in logs)

**Variable 2:**
- Key: `FLASK_ENV`
- Value: `production`
- Leave **Secret** unchecked

---

## Step 6: Set Health Check

1. Scroll to **Health Check**
2. Set **Health Check Path** to `/health`
3. Leave other defaults

---

## Step 7: Deploy

1. Click **Create Web Service**
2. Render will start building the Docker image
3. Watch the build logs (takes ~2-3 minutes)
4. Once done, you'll see a green checkmark and a live URL like `https://youtube-rando-xxxxx.onrender.com`

---

## Step 8: Test Your App

1. Open the provided Render URL in your browser
2. You should see the YouTube Rando app
3. Try a search to verify the backend works
4. Check `/health` endpoint: `https://youtube-rando-xxxxx.onrender.com/health`

---

## Step 9: Test PWA Install (on Mobile)

1. Open the Render URL on a real Android or iPhone
2. Look for the "Add to Home Screen" prompt or menu option
3. Install the app
4. The app should work offline for the UI shell

---

## Step 10: Enable Auto-Deploy on Push

Render is already set up to auto-deploy on push to main. Every time you push to GitHub:

1. Render detects the push
2. Rebuilds the Docker image
3. Redeploys automatically

---

## Troubleshooting

**App shows 500 errors:**
- Check logs in Render dashboard
- Verify `YOUTUBE_API_KEY` is set correctly
- Make sure the API key is valid in Google Cloud Console

**Build fails:**
- Check build logs for Python or dependency errors
- Verify `requirements.txt` is correct
- Ensure `Dockerfile` is valid

**Health check fails:**
- The `/health` endpoint should respond with `{"status": "ok"}`
- Check that Flask app is starting correctly

---

## After Deployment

### Add a Custom Domain (Optional)

1. In Render dashboard, go to your service
2. Click **Settings** → **Custom Domain**
3. Add your domain (e.g., `youtube-rando.yourdomain.com`)
4. Update DNS records as instructed

### Monitor the App

1. Check **Logs** tab in Render for errors or warnings
2. Monitor the `/health` endpoint for uptime
3. Review search success rates in logs

### Update the App

Push changes to GitHub:
```bash
git push origin main
```
Render auto-deploys within minutes.

---

## Production Checklist

- [ ] Render service is live and responding
- [ ] `/health` endpoint returns 200 OK
- [ ] Search requests work with real YouTube videos
- [ ] PWA install works on mobile
- [ ] App loads offline with cached shell
- [ ] No secrets exposed in logs
- [ ] HTTPS is enabled (Render provides this by default)

---

## Security Notes

- The YouTube API key is kept secret via the Render dashboard
- Never commit `.env` files with real keys
- Keep `FLASK_ENV=production` in deployment
- The app validates queries and rate-limits requests

---

You're now ready to deploy! Follow the steps above and your YouTube Rando app will be live on the internet as an installable PWA.
