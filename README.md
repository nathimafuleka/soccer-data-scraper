# Soccer Data ⚽

A modern web application powered by Python to scrape and display data from the Premier Soccer League (PSL) Match Centre (https://psl.co.za/matchcentre), including fixtures, results, league standings, and live scores.

## 🚀 Quick Start

**Want to deploy immediately?** Read **[QUICK_DEPLOY.md](QUICK_DEPLOY.md)** for a 15-minute deployment guide!

**Running locally?** See installation instructions below.

## Features

- **Live Scores** 🔴 - Real-time match updates with auto-refresh
- **Fixtures** 📅 - Upcoming match schedule with dates and venues
- **Results** 🏆 - Recent match results with final scores
- **Standings** 📊 - League table with full statistics

## Tech Stack

### Backend
- **Python 3.8+**
- **Flask** - Web framework
- **BeautifulSoup4** - Web scraping
- **Requests** - HTTP library

### Frontend
- **React 18** - UI framework
- **Vite** - Build tool
- **Lucide React** - Icons
- **Modern CSS** - Responsive design

## Installation

### Prerequisites
- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn

### Backend Setup

1. Navigate to the project directory:
```bash
cd soccerData
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Install Python dependencies:
```bash
pip install -r requirements.txt
```

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install Node dependencies:
```bash
npm install
```

## Running the Application

### Start the Backend Server

From the root directory:
```bash
python app.py
```

The Flask server will start on `http://localhost:5000`

### Start the Frontend Development Server

In a new terminal, from the frontend directory:
```bash
cd frontend
npm run dev
```

The React app will start on `http://localhost:3000`

## API Endpoints

The backend provides the following REST API endpoints:

- `GET /api/fixtures` - Get upcoming fixtures
- `GET /api/results` - Get recent match results
- `GET /api/log` - Get league standings
- `GET /api/live-scores` - Get live match scores
- `GET /api/all` - Get all data at once
- `GET /api/health` - Health check

## Project Structure

```
soccerData/
├── app.py                 # Flask application
├── scraper.py            # PSL web scraper
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── frontend/
    ├── src/
    │   ├── components/
    │   │   ├── LiveScores.jsx
    │   │   ├── Fixtures.jsx
    │   │   ├── Results.jsx
    │   │   └── Standings.jsx
    │   ├── App.jsx
    │   ├── App.css
    │   ├── main.jsx
    │   └── index.css
    ├── index.html
    ├── package.json
    └── vite.config.js
```

## Features in Detail

### Web Scraping
The scraper module uses BeautifulSoup4 to extract data from the PSL website. It handles:
- Dynamic HTML parsing
- Error handling and fallbacks
- Data normalization
- Timestamp tracking

### Responsive Design
The UI is fully responsive and works on:
- Desktop computers
- Tablets
- Mobile phones

### Auto-Refresh
Live scores automatically refresh every 30 seconds to provide real-time updates.

## Building for Production

### Build Frontend
```bash
cd frontend
npm run build
```

The built files will be in `frontend/build/` and can be served by Flask.

### Run Production Server
```bash
python app.py
```

## Testing the API

After starting the backend server, you can test the API endpoints directly in your browser:

```
http://localhost:5000/api/fixtures
http://localhost:5000/api/results
http://localhost:5000/api/log
http://localhost:5000/api/live-scores
http://localhost:5000/api/all
```

You can also use the built-in demo mode in the Live Scores tab (click the 🎬 Demo button) to see example live match data.

## Notes

- The scraper targets the PSL Match Centre page (https://psl.co.za/matchcentre)
- All data is scraped from a single page for efficiency
- The scraper uses multiple fallback strategies to handle different HTML structures
- Live scores refresh automatically every 30 seconds when viewing that tab
- All data is fetched in real-time from the PSL website
- If the website structure changes, the scraper may need updates

## Troubleshooting

### Backend Issues
- Ensure all Python dependencies are installed
- Check that port 5000 is not in use
- Verify internet connection for web scraping

### Frontend Issues
- Clear npm cache: `npm cache clean --force`
- Delete `node_modules` and reinstall: `rm -rf node_modules && npm install`
- Check that port 3000 is not in use

## 🚀 Deployment

Ready to deploy your app? We've got you covered!

### Quick Deploy (15 minutes)
📖 **[QUICK_DEPLOY.md](QUICK_DEPLOY.md)** - Fast deployment to Render or Railway

### Detailed Deployment
📖 **[DEPLOYMENT.md](DEPLOYMENT.md)** - Complete guide for Render, Railway, and Heroku

### Deployment Checklist
✅ **[DEPLOYMENT_CHECKLIST.md](DEPLOYMENT_CHECKLIST.md)** - Step-by-step checklist

### Deployment Files Included
- ✅ `Procfile` - For Heroku
- ✅ `runtime.txt` - Python version specification
- ✅ `render.yaml` - For Render one-click deploy
- ✅ `.github/workflows/ci.yml` - GitHub Actions CI/CD
- ✅ `requirements.txt` - Includes Gunicorn for production

## License

This project is for educational purposes. Please respect the PSL website's terms of service when scraping data.

## Contributing

Feel free to submit issues and enhancement requests!

---

Built with ❤️ using Python & React
