# 🚀 Deployment Guide

This guide will help you deploy the Soccer Data application to GitHub and various hosting platforms.

## 📋 Table of Contents

1. [Deploy to GitHub](#deploy-to-github)
2. [Deploy to Render (Recommended)](#deploy-to-render)
3. [Deploy to Railway](#deploy-to-railway)
4. [Deploy to Heroku](#deploy-to-heroku)
5. [Environment Variables](#environment-variables)
6. [Troubleshooting](#troubleshooting)

---

## 🐙 Deploy to GitHub

### Step 1: Initialize Git Repository

```bash
cd c:\Users\bezyl\Desktop\soccerData
git init
git add .
git commit -m "Initial commit: Soccer Data scraper app"
```

### Step 2: Create GitHub Repository

1. Go to [GitHub](https://github.com) and log in
2. Click the **+** icon in the top right → **New repository**
3. Name your repository (e.g., `soccer-data-scraper`)
4. Choose **Public** or **Private**
5. **DO NOT** initialize with README (you already have one)
6. Click **Create repository**

### Step 3: Push to GitHub

```bash
# Replace YOUR_USERNAME and YOUR_REPO with your actual values
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git branch -M main
git push -u origin main
```

**Alternative using SSH:**
```bash
git remote add origin git@github.com:YOUR_USERNAME/YOUR_REPO.git
git branch -M main
git push -u origin main
```

---

## 🌐 Deploy to Render (Recommended - Free Tier Available)

Render is recommended because it's free, easy to use, and supports both web services and static sites.

### Prerequisites
- GitHub account with your code pushed
- Render account (sign up at [render.com](https://render.com))

### Step 1: Prepare for Render

Create a `render.yaml` file in your project root (already included if you see it).

### Step 2: Deploy Backend

1. Go to [Render Dashboard](https://dashboard.render.com/)
2. Click **New +** → **Web Service**
3. Connect your GitHub repository
4. Configure:
   - **Name**: `soccer-data-backend`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Instance Type**: `Free`

5. Add environment variable:
   - Key: `PYTHON_VERSION`
   - Value: `3.11.0`

6. Click **Create Web Service**

### Step 3: Deploy Frontend (Optional)

If you want to deploy the React frontend separately:

1. Click **New +** → **Static Site**
2. Connect your GitHub repository
3. Configure:
   - **Name**: `soccer-data-frontend`
   - **Build Command**: `cd frontend && npm install && npm run build`
   - **Publish Directory**: `frontend/dist`

4. Add environment variable:
   - Key: `VITE_API_URL`
   - Value: `https://your-backend-url.onrender.com`

### Step 4: Update CORS Settings

Update `app.py` to allow your frontend domain:

```python
CORS(app, resources={r"/api/*": {"origins": ["https://your-frontend-url.onrender.com"]}})
```

---

## 🚂 Deploy to Railway

Railway offers a simple deployment process with a generous free tier.

### Step 1: Install Railway CLI (Optional)

```bash
npm install -g @railway/cli
```

### Step 2: Deploy via Dashboard

1. Go to [Railway](https://railway.app/)
2. Click **New Project** → **Deploy from GitHub repo**
3. Select your repository
4. Railway will auto-detect Python and deploy
5. Add environment variables if needed
6. Your app will be live at `https://your-app.railway.app`

### Step 3: Configure Start Command

In Railway dashboard:
- Go to **Settings** → **Deploy**
- Set **Start Command**: `gunicorn app:app`

---

## 🟣 Deploy to Heroku

### Prerequisites
- Heroku account
- Heroku CLI installed

### Step 1: Create Procfile

Create a file named `Procfile` (no extension) in your project root:

```
web: gunicorn app:app
```

### Step 2: Add Gunicorn to Requirements

Update `requirements.txt`:
```
Flask==3.0.0
flask-cors==4.0.0
requests==2.31.0
beautifulsoup4==4.12.2
lxml==4.9.3
selenium==4.15.2
webdriver-manager==4.0.1
gunicorn==21.2.0
```

### Step 3: Deploy to Heroku

```bash
# Login to Heroku
heroku login

# Create Heroku app
heroku create your-app-name

# Deploy
git push heroku main

# Open your app
heroku open
```

### Step 4: View Logs

```bash
heroku logs --tail
```

---

## 🔐 Environment Variables

For production deployments, you may want to set these environment variables:

| Variable | Description | Default |
|----------|-------------|---------|
| `PORT` | Port for the Flask app | `5000` |
| `FLASK_ENV` | Flask environment | `production` |
| `DEBUG` | Enable debug mode | `False` |
| `CORS_ORIGINS` | Allowed CORS origins | `*` |

### Setting Environment Variables

**Render:**
- Dashboard → Service → Environment → Add Environment Variable

**Railway:**
- Dashboard → Variables → New Variable

**Heroku:**
```bash
heroku config:set VARIABLE_NAME=value
```

---

## 🐛 Troubleshooting

### Issue: Port Binding Error

**Solution:** Ensure your app uses the PORT environment variable:
```python
port = int(os.environ.get('PORT', 5000))
app.run(host='0.0.0.0', port=port)
```

### Issue: Build Fails on Render/Heroku

**Solution:** 
1. Check Python version compatibility
2. Ensure all dependencies are in `requirements.txt`
3. Check build logs for specific errors

### Issue: Selenium/WebDriver Issues

**Note:** Selenium requires a browser, which may not work on all platforms. Consider:
1. Using headless Chrome with additional buildpacks
2. Switching to API-based solutions
3. Using platforms that support Selenium (like Railway with Docker)

### Issue: CORS Errors

**Solution:** Update CORS configuration in `app.py`:
```python
CORS(app, resources={
    r"/api/*": {
        "origins": ["https://your-frontend-domain.com", "http://localhost:3000"]
    }
})
```

### Issue: Static Files Not Loading

**Solution:** Ensure Flask is configured to serve static files:
```python
app = Flask(__name__, 
            static_folder='frontend/dist',
            static_url_path='')
```

---

## 📝 Additional Notes

### For Production Use:

1. **Remove Debug Mode**: Set `debug=False` in `app.py`
2. **Use Production Server**: Use Gunicorn instead of Flask dev server
3. **Add Rate Limiting**: Prevent abuse of your scraper
4. **Add Caching**: Cache scraped data to reduce load
5. **Monitor Usage**: Set up logging and monitoring
6. **Respect robots.txt**: Ensure you're allowed to scrape the target site

### Recommended Production Setup:

```python
# app.py
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('DEBUG', 'False').lower() == 'true'
    app.run(host='0.0.0.0', port=port, debug=debug)
```

---

## 🎉 Success!

Once deployed, your API will be available at:
- `https://your-app-url.com/api/fixtures`
- `https://your-app-url.com/api/results`
- `https://your-app-url.com/api/log`
- `https://your-app-url.com/api/live-scores`
- `https://your-app-url.com/api/all`

---

**Need Help?** Check the logs on your hosting platform or refer to their documentation.

Built with ❤️ | October 2025
