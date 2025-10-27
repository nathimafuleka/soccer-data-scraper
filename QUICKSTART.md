# Quick Start Guide 🚀

Get Soccer Data running in minutes!

## Option 1: Automatic Start (Easiest)

**Double-click** `start_all.bat` 

This will:
- Create virtual environment (if needed)
- Install all dependencies
- Start both backend and frontend servers
- Open two terminal windows

Wait for both servers to start, then open your browser to:
**http://localhost:3000**

## Option 2: Manual Start

### Step 1: Start Backend

1. Open a terminal in the project folder
2. Run:
```bash
start_backend.bat
```

Wait for the message: "Running on http://127.0.0.1:5000"

### Step 2: Start Frontend

1. Open a **new** terminal in the project folder
2. Run:
```bash
start_frontend.bat
```

Wait for the message showing the local URL (usually http://localhost:3000)

### Step 3: Open Browser

Navigate to **http://localhost:3000**

## Testing the Scraper

Before running the full app, you can test if the scraper works:

```bash
# Activate virtual environment
venv\Scripts\activate

# Run test
python test_scraper.py
```

## Troubleshooting

### Port Already in Use

**Backend (Port 5000):**
- Close any other Flask apps
- Or change port in `app.py` (line: `port = int(os.environ.get('PORT', 5000))`)

**Frontend (Port 3000):**
- Close any other React apps
- Or change port in `frontend/vite.config.js`

### Dependencies Not Installing

**Python:**
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**Node:**
```bash
cd frontend
npm cache clean --force
npm install
```

### Can't Connect to PSL Website

- Check your internet connection
- The PSL website might be down
- Website structure may have changed (scraper needs update)

## What You'll See

The app has 4 main sections:

1. **Live Scores** 🔴 - Real-time match updates (auto-refreshes every 30s)
2. **Fixtures** 📅 - Upcoming matches with dates and venues
3. **Results** 🏆 - Recent match results with scores
4. **Standings** 📊 - Full league table with statistics

## Stopping the Servers

Press `Ctrl + C` in each terminal window to stop the servers.

## Next Steps

- Read the full [README.md](README.md) for detailed information
- Customize the UI in `frontend/src/App.css`
- Modify scraper logic in `scraper.py`
- Add new API endpoints in `app.py`

---

**Need Help?** Check the main README.md or the troubleshooting section above.
