# 🌐 GitHub Pages Deployment Guide

Deploy your Soccer Data frontend to GitHub Pages for free!

---

## 📋 Overview

**What we're deploying:**
- ✅ **Frontend (React)** → GitHub Pages (Free!)
- ✅ **Backend (Flask API)** → Render (Free tier)

**Your URLs will be:**
- Frontend: `https://nathimafuleka.github.io/soccer-data-scraper`
- Backend API: `https://your-app.onrender.com` (we'll set this up)

---

## 🚀 Complete Deployment Steps

### Step 1: Deploy Backend to Render First

1. Go to **https://render.com** and sign up with GitHub

2. Click **"New +"** → **"Web Service"**

3. Connect your **soccer-data-scraper** repository

4. Configure:
   - **Name:** `soccer-data-api`
   - **Runtime:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Instance Type:** `Free`

5. Click **"Create Web Service"**

6. Wait 5-10 minutes for deployment

7. **Copy your Render URL** (e.g., `https://soccer-data-api.onrender.com`)

---

### Step 2: Update Frontend API Configuration

Now we need to tell the frontend where your backend is.

#### Option A: Update GitHub Actions Workflow (Recommended)

1. Go to your repository: **https://github.com/nathimafuleka/soccer-data-scraper**

2. Click **Settings** → **Secrets and variables** → **Actions**

3. Click **"New repository secret"**

4. Add:
   - **Name:** `VITE_API_URL`
   - **Value:** `https://your-render-url.onrender.com` (paste your actual Render URL)

5. Click **"Add secret"**

#### Option B: Hardcode the URL (Quick & Easy)

Edit `frontend/src/config.js` and replace the API_BASE_URL line:

```javascript
export const API_BASE_URL = 'https://your-render-url.onrender.com';
```

---

### Step 3: Enable GitHub Pages

1. Go to: **https://github.com/nathimafuleka/soccer-data-scraper**

2. Click **Settings** (top menu)

3. In the left sidebar, click **Pages**

4. Under **Build and deployment**:
   - **Source:** Select **GitHub Actions**

5. The page will save automatically

---

### Step 4: Update GitHub Actions Workflow

We need to pass the API URL to the build process.

Edit `.github/workflows/deploy-pages.yml` and update the Build step to include the environment variable:

```yaml
- name: Build
  env:
    VITE_API_URL: ${{ secrets.VITE_API_URL }}
  run: |
    cd frontend
    npm run build
```

Or if you hardcoded it in Step 2 Option B, no changes needed!

---

### Step 5: Push Changes and Deploy

```bash
git add .
git commit -m "Configure for GitHub Pages deployment"
git push
```

GitHub Actions will automatically:
1. Build your React app
2. Deploy to GitHub Pages
3. Make it live at: `https://nathimafuleka.github.io/soccer-data-scraper`

---

## ✅ Verify Deployment

### Check GitHub Actions

1. Go to: **https://github.com/nathimafuleka/soccer-data-scraper/actions**

2. You should see a workflow running called **"Deploy to GitHub Pages"**

3. Wait for it to complete (green checkmark)

### Test Your Site

Visit: **https://nathimafuleka.github.io/soccer-data-scraper**

Test all tabs:
- ✅ Live Scores
- ✅ Fixtures
- ✅ Results
- ✅ Standings

---

## 🔧 Update CORS on Backend

Your backend needs to allow requests from GitHub Pages.

Update `app.py`:

```python
from flask_cors import CORS

# Update CORS to allow GitHub Pages
CORS(app, resources={
    r"/api/*": {
        "origins": [
            "http://localhost:3000",
            "https://nathimafuleka.github.io"
        ]
    }
})
```

Then push and redeploy:

```bash
git add app.py
git commit -m "Update CORS for GitHub Pages"
git push
```

Render will automatically redeploy your backend.

---

## 🎉 You're Live!

**Your Live URLs:**
- 🌐 Frontend: `https://nathimafuleka.github.io/soccer-data-scraper`
- 🔌 API: `https://your-app.onrender.com`

---

## 🔄 Making Updates

### Update Frontend
```bash
# Make changes to frontend files
git add .
git commit -m "Update frontend"
git push
```
GitHub Actions will automatically rebuild and deploy!

### Update Backend
```bash
# Make changes to backend files
git add .
git commit -m "Update backend"
git push
```
Render will automatically rebuild and deploy!

---

## 🐛 Troubleshooting

### Frontend shows "Unable to connect to server"

**Check:**
1. Is your backend URL correct in `config.js`?
2. Is your backend running on Render?
3. Did you update CORS settings?

**Fix:**
```bash
# Check backend is running
curl https://your-app.onrender.com/api/health
```

### GitHub Actions fails

**Check:**
1. Go to Actions tab and view the error
2. Make sure `frontend/package.json` is correct
3. Ensure all dependencies are installed

### CORS errors in browser console

**Fix:** Update CORS in `app.py` to include GitHub Pages domain

---

## 📊 Summary

✅ Backend deployed to Render  
✅ Frontend deployed to GitHub Pages  
✅ CORS configured  
✅ Auto-deployment enabled  

**Next:** Share your live app! 🎉

