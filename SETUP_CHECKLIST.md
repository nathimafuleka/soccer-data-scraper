# Setup Checklist ✅

Use this checklist to ensure everything is properly set up.

## Prerequisites

- [ ] Python 3.8 or higher installed
  - Check: `python --version`
- [ ] Node.js 16 or higher installed
  - Check: `node --version`
- [ ] npm installed
  - Check: `npm --version`
- [ ] Internet connection available
- [ ] Ports 5000 and 3000 are free

## Initial Setup

### Backend Setup
- [ ] Navigate to project directory
- [ ] Virtual environment created
  - Run: `python -m venv venv`
- [ ] Virtual environment activated
  - Run: `venv\Scripts\activate`
- [ ] Python dependencies installed
  - Run: `pip install -r requirements.txt`
- [ ] Test scraper works
  - Run: `python test_scraper.py`

### Frontend Setup
- [ ] Navigate to frontend directory
  - Run: `cd frontend`
- [ ] Node dependencies installed
  - Run: `npm install`
- [ ] No installation errors

## Running the Application

### Quick Start Method
- [ ] Double-click `start_all.bat`
- [ ] Backend terminal window opens
- [ ] Frontend terminal window opens
- [ ] Backend shows: "Running on http://127.0.0.1:5000"
- [ ] Frontend shows: "Local: http://localhost:3000"

### Manual Start Method
- [ ] Backend started with `start_backend.bat`
- [ ] Backend running without errors
- [ ] Frontend started with `start_frontend.bat`
- [ ] Frontend running without errors

## Verification

### Backend Verification
- [ ] Open browser to `http://localhost:5000`
- [ ] See API endpoint information or JSON response
- [ ] Test endpoint: `http://localhost:5000/api/health`
- [ ] Should return: `{"status": "healthy", "service": "PSL Data Scraper"}`

### Frontend Verification
- [ ] Open browser to `http://localhost:3000`
- [ ] See Soccer Data header
- [ ] See 4 navigation tabs (Live Scores, Fixtures, Results, Standings)
- [ ] Click each tab - should load without errors

### Data Verification
- [ ] Click "Live Scores" tab
  - [ ] Data loads or shows "No live matches"
  - [ ] Refresh button works
- [ ] Click "Fixtures" tab
  - [ ] Fixtures display or shows empty state
  - [ ] Match cards show team names
- [ ] Click "Results" tab
  - [ ] Results display with scores
  - [ ] Dates are visible
- [ ] Click "Standings" tab
  - [ ] League table displays
  - [ ] All columns visible (Pos, Team, P, W, D, L, etc.)
  - [ ] Legend shows at bottom

## Troubleshooting Checks

### If Backend Won't Start
- [ ] Check Python version: `python --version`
- [ ] Check if port 5000 is in use
- [ ] Try: `pip install --upgrade pip`
- [ ] Try: `pip install -r requirements.txt --force-reinstall`
- [ ] Check for error messages in terminal

### If Frontend Won't Start
- [ ] Check Node version: `node --version`
- [ ] Check if port 3000 is in use
- [ ] Try: `npm cache clean --force`
- [ ] Try: Delete `node_modules` folder and run `npm install` again
- [ ] Check for error messages in terminal

### If Data Won't Load
- [ ] Check internet connection
- [ ] Check if PSL website is accessible: `https://www.psl.co.za`
- [ ] Check browser console for errors (F12)
- [ ] Verify backend is running on port 5000
- [ ] Try refreshing the page

### If Styling Looks Wrong
- [ ] Clear browser cache (Ctrl + Shift + Delete)
- [ ] Hard refresh (Ctrl + F5)
- [ ] Check if CSS files loaded (browser DevTools > Network tab)
- [ ] Try different browser

## File Structure Verification

- [ ] Root directory contains:
  - [ ] `app.py`
  - [ ] `scraper.py`
  - [ ] `test_scraper.py`
  - [ ] `requirements.txt`
  - [ ] `start_all.bat`
  - [ ] `start_backend.bat`
  - [ ] `start_frontend.bat`
  - [ ] `README.md`
  - [ ] `QUICKSTART.md`
  - [ ] `frontend/` directory

- [ ] Frontend directory contains:
  - [ ] `package.json`
  - [ ] `vite.config.js`
  - [ ] `index.html`
  - [ ] `src/` directory
  - [ ] `src/App.jsx`
  - [ ] `src/App.css`
  - [ ] `src/components/` directory

## Performance Checks

- [ ] Page loads in under 3 seconds
- [ ] Tab switching is smooth
- [ ] No console errors in browser DevTools
- [ ] Refresh buttons work instantly
- [ ] Live scores auto-refresh works (wait 30 seconds)

## Browser Compatibility

Test in multiple browsers:
- [ ] Chrome/Edge (Chromium)
- [ ] Firefox
- [ ] Safari (if on Mac)

## Mobile Responsiveness

- [ ] Open DevTools (F12)
- [ ] Toggle device toolbar (Ctrl + Shift + M)
- [ ] Test different screen sizes:
  - [ ] Mobile (375px)
  - [ ] Tablet (768px)
  - [ ] Desktop (1920px)
- [ ] Navigation tabs adapt to small screens
- [ ] Tables are scrollable on mobile
- [ ] Cards stack properly

## Documentation Review

- [ ] Read `README.md`
- [ ] Read `QUICKSTART.md`
- [ ] Review `PROJECT_SUMMARY.md`
- [ ] Check `ARCHITECTURE.md` for understanding

## Optional Enhancements

- [ ] Create `.env` file from `.env.example`
- [ ] Customize CSS colors in `frontend/src/App.css`
- [ ] Add project to Git repository
- [ ] Create GitHub repo and push code

## Production Readiness (Optional)

- [ ] Build frontend: `npm run build`
- [ ] Test production build
- [ ] Configure environment variables
- [ ] Set up proper error logging
- [ ] Add rate limiting
- [ ] Implement caching

## Final Checks

- [ ] Application runs without errors
- [ ] All features work as expected
- [ ] Documentation is clear
- [ ] Ready to use or deploy

---

## Quick Reference Commands

### Start Everything
```bash
start_all.bat
```

### Test Scraper
```bash
venv\Scripts\activate
python test_scraper.py
```

### Install Dependencies
```bash
# Backend
pip install -r requirements.txt

# Frontend
cd frontend
npm install
```

### Stop Servers
Press `Ctrl + C` in each terminal window

---

**Checklist Complete?** 🎉 You're ready to use Soccer Data!

**Having Issues?** Check the troubleshooting section in README.md or QUICKSTART.md
