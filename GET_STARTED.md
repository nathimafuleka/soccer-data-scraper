# 🚀 Get Started with Soccer Data

Welcome! This guide will get you up and running in **5 minutes**.

## What You Have

A complete web application that scrapes PSL (Premier Soccer League) data:
- ✅ Python Flask backend with REST API
- ✅ React frontend with modern UI
- ✅ Web scraper for PSL website
- ✅ Live scores, fixtures, results, and standings
- ✅ Auto-refresh functionality
- ✅ Responsive design (mobile-friendly)

## Fastest Way to Start

### Windows Users (Recommended)

**Just double-click:** `start_all.bat`

That's it! The script will:
1. Create virtual environment
2. Install all dependencies
3. Start backend server (port 5000)
4. Start frontend server (port 3000)
5. Open in two terminal windows

**Then open your browser to:** `http://localhost:3000`

---

## Manual Setup (If Needed)

### Prerequisites Check

Open PowerShell or Command Prompt and verify:

```bash
python --version    # Should be 3.8+
node --version      # Should be 16+
npm --version       # Should be 8+
```

If any are missing, install them first.

### Step 1: Backend Setup (2 minutes)

```bash
# Navigate to project folder
cd c:\Users\bezyl\Desktop\soccerData

# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Test the scraper (optional)
python test_scraper.py
```

### Step 2: Frontend Setup (2 minutes)

Open a **new terminal** window:

```bash
# Navigate to frontend folder
cd c:\Users\bezyl\Desktop\soccerData\frontend

# Install dependencies
npm install
```

### Step 3: Start Servers (1 minute)

**Terminal 1 (Backend):**
```bash
cd c:\Users\bezyl\Desktop\soccerData
venv\Scripts\activate
python app.py
```

Wait for: `Running on http://127.0.0.1:5000`

**Terminal 2 (Frontend):**
```bash
cd c:\Users\bezyl\Desktop\soccerData\frontend
npm run dev
```

Wait for: `Local: http://localhost:3000`

### Step 4: Open Browser

Navigate to: **http://localhost:3000**

---

## What You'll See

### 🏠 Homepage
- Header with Soccer Data branding
- 4 navigation tabs
- Modern gradient background

### 🔴 Live Scores Tab
- Real-time match updates
- Auto-refreshes every 30 seconds
- Shows current minute
- Live indicator with pulse animation

### 📅 Fixtures Tab
- Upcoming match schedule
- Match dates and times
- Venue information
- Team matchups

### 🏆 Results Tab
- Recent match results
- Final scores
- Match dates
- Full-time indicators

### 📊 Standings Tab
- Complete league table
- Position, team name, statistics
- Goals for/against, goal difference
- Points and form
- Color-coded zones (Champions League, Relegation)

---

## Testing the API

You can test the backend API directly:

### Using Browser
- `http://localhost:5000/api/fixtures`
- `http://localhost:5000/api/results`
- `http://localhost:5000/api/log`
- `http://localhost:5000/api/live-scores`
- `http://localhost:5000/api/all`

### Using PowerShell
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/api/fixtures"
```

### Using Python
```python
import requests
response = requests.get('http://localhost:5000/api/fixtures')
print(response.json())
```

---

## Common Issues & Solutions

### ❌ "Port 5000 already in use"

**Solution 1:** Find and close the app using port 5000
```powershell
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

**Solution 2:** Change the port in `app.py` (line 78)
```python
port = int(os.environ.get('PORT', 5001))  # Changed to 5001
```

### ❌ "Port 3000 already in use"

**Solution:** Change port in `frontend/vite.config.js`
```javascript
server: {
  port: 3001,  // Changed to 3001
  ...
}
```

### ❌ "Module not found" errors

**Backend:**
```bash
venv\Scripts\activate
pip install -r requirements.txt --force-reinstall
```

**Frontend:**
```bash
cd frontend
rm -rf node_modules
npm cache clean --force
npm install
```

### ❌ "Cannot connect to server"

1. Check backend is running (Terminal 1)
2. Check URL is correct: `http://localhost:5000`
3. Check firewall isn't blocking ports
4. Try restarting both servers

### ❌ "No data loading"

1. Check internet connection
2. Verify PSL website is accessible: https://www.psl.co.za
3. Check browser console for errors (F12)
4. Try the refresh button
5. Check backend terminal for error messages

---

## Project Structure Overview

```
soccerData/
├── app.py                    # Flask backend
├── scraper.py                # Web scraper
├── requirements.txt          # Python packages
├── start_all.bat             # Start everything
└── frontend/
    ├── src/
    │   ├── App.jsx           # Main app
    │   ├── App.css           # Styles
    │   └── components/       # React components
    ├── package.json          # Node packages
    └── vite.config.js        # Build config
```

---

## Next Steps

### 🎨 Customize the UI
Edit `frontend/src/App.css` to change:
- Colors (search for color variables)
- Fonts
- Layout
- Animations

### 🔧 Modify the Scraper
Edit `scraper.py` to:
- Add new data fields
- Change parsing logic
- Handle different website structures
- Add error handling

### 📡 Add New API Endpoints
1. Add method in `scraper.py`
2. Add route in `app.py`
3. Create component in `frontend/src/components/`
4. Import in `App.jsx`

### 📚 Learn More
- Read `README.md` for full documentation
- Check `ARCHITECTURE.md` for system design
- Review `PROJECT_SUMMARY.md` for overview
- Use `SETUP_CHECKLIST.md` to verify everything

---

## Stopping the Application

Press `Ctrl + C` in each terminal window to stop the servers.

---

## Getting Help

### Documentation Files
- **README.md** - Complete documentation
- **QUICKSTART.md** - Quick start guide
- **ARCHITECTURE.md** - System architecture
- **PROJECT_SUMMARY.md** - Project overview
- **SETUP_CHECKLIST.md** - Setup verification

### Troubleshooting
1. Check error messages in terminal
2. Check browser console (F12)
3. Verify all dependencies installed
4. Ensure ports are available
5. Check internet connection

---

## Success Checklist

- [ ] Backend running on port 5000
- [ ] Frontend running on port 3000
- [ ] Browser shows Soccer Data
- [ ] All 4 tabs work
- [ ] Data loads successfully
- [ ] Refresh buttons work
- [ ] No console errors

---

## 🎉 You're All Set!

Your Soccer Data app is now running. Enjoy tracking Premier Soccer League data!

**Quick Commands:**
- Start: `start_all.bat`
- Test API: Open `http://localhost:5000/api/fixtures` in browser
- Stop: `Ctrl + C` in terminals

**Access:**
- Frontend: http://localhost:3000
- Backend: http://localhost:5000
- API Docs: http://localhost:5000 (when React not built)

---

**Need more help?** Check the other documentation files or review the code comments.

**Happy coding!** 🚀⚽
