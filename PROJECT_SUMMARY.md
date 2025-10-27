# Soccer Data - Project Summary

## 📋 Overview

A complete full-stack web application for scraping and displaying Premier Soccer League (PSL) data including live scores, fixtures, results, and league standings.

## 🏗️ Architecture

### Backend (Python/Flask)
- **Framework**: Flask with CORS support
- **Scraping**: BeautifulSoup4 + Requests
- **API**: RESTful endpoints returning JSON
- **Port**: 5000 (configurable)

### Frontend (React/Vite)
- **Framework**: React 18 with Vite
- **UI**: Modern, responsive design with CSS
- **Icons**: Lucide React
- **Port**: 3000 (configurable)

## 📁 Project Structure

```
soccerData/
├── Backend Files
│   ├── app.py                    # Flask application & API endpoints
│   ├── scraper.py                # PSL web scraper class
│   ├── test_scraper.py           # Scraper testing utility
│   └── requirements.txt          # Python dependencies
│
├── Frontend Files
│   └── frontend/
│       ├── src/
│       │   ├── components/
│       │   │   ├── LiveScores.jsx    # Live scores component
│       │   │   ├── Fixtures.jsx      # Fixtures component
│       │   │   ├── Results.jsx       # Results component
│       │   │   └── Standings.jsx     # League table component
│       │   ├── App.jsx               # Main app component
│       │   ├── App.css               # Main styles
│       │   ├── main.jsx              # Entry point
│       │   └── index.css             # Base styles
│       ├── index.html                # HTML template
│       ├── package.json              # Node dependencies
│       └── vite.config.js            # Vite configuration
│
├── Startup Scripts (Windows)
│   ├── start_all.bat             # Start both servers
│   ├── start_backend.bat         # Start Flask only
│   └── start_frontend.bat        # Start React only
│
└── Documentation
    ├── README.md                 # Full documentation
    ├── QUICKSTART.md             # Quick start guide
    ├── PROJECT_SUMMARY.md        # This file
    ├── .env.example              # Environment variables template
    └── .gitignore                # Git ignore rules
```

## 🔌 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Serve frontend or API info |
| `/api/fixtures` | GET | Get upcoming fixtures |
| `/api/results` | GET | Get recent match results |
| `/api/log` | GET | Get league standings |
| `/api/live-scores` | GET | Get live match scores |
| `/api/all` | GET | Get all data at once |
| `/api/health` | GET | Health check |

## 🎨 Features

### Live Scores
- Real-time match updates
- Auto-refresh every 30 seconds
- Live indicator with pulse animation
- Match minute display

### Fixtures
- Upcoming match schedule
- Date and time information
- Venue details
- Team matchups

### Results
- Recent match outcomes
- Final scores
- Match dates
- Full-time indicators

### Standings
- Complete league table
- Position, points, goals
- Win/draw/loss records
- Goal difference
- Champions League qualification zones
- Relegation zones
- Color-coded indicators

## 🛠️ Technologies Used

### Backend
- **Python 3.8+**
- **Flask 3.0.0** - Web framework
- **Flask-CORS 4.0.0** - Cross-origin support
- **Requests 2.31.0** - HTTP library
- **BeautifulSoup4 4.12.2** - HTML parsing
- **lxml 4.9.3** - XML/HTML parser

### Frontend
- **React 18.2.0** - UI library
- **Vite 4.4.5** - Build tool
- **Lucide React 0.263.1** - Icon library
- **Modern CSS3** - Styling

## 🚀 Quick Start

### Easiest Method
```bash
# Double-click or run:
start_all.bat
```

### Manual Method
```bash
# Terminal 1 - Backend
start_backend.bat

# Terminal 2 - Frontend
start_frontend.bat
```

Then open: **http://localhost:3000**

## 🧪 Testing

Test the scraper independently:
```bash
venv\Scripts\activate
python test_scraper.py
```

## 🎯 Key Components

### PSLScraper Class (scraper.py)
- `get_fixtures()` - Scrape upcoming matches
- `get_results()` - Scrape recent results
- `get_log()` - Scrape league standings
- `get_live_scores()` - Scrape live matches
- Private parsing methods for each data type

### Flask Routes (app.py)
- RESTful API design
- Error handling
- CORS configuration
- Static file serving for production

### React Components
- **App.jsx** - Main container with tab navigation
- **LiveScores.jsx** - Live match display with auto-refresh
- **Fixtures.jsx** - Upcoming matches grid
- **Results.jsx** - Recent results grid
- **Standings.jsx** - League table with statistics

## 🎨 UI/UX Features

- **Responsive Design** - Works on desktop, tablet, mobile
- **Modern Gradient Background** - Eye-catching purple gradient
- **Card-Based Layout** - Clean, organized content
- **Tab Navigation** - Easy switching between sections
- **Loading States** - Spinner animations during data fetch
- **Error Handling** - User-friendly error messages
- **Refresh Buttons** - Manual data refresh option
- **Auto-Refresh** - Live scores update automatically
- **Color Coding** - Visual indicators for standings zones
- **Smooth Animations** - Hover effects and transitions

## 📊 Data Flow

1. User opens frontend (React app)
2. Component mounts and calls API endpoint
3. Flask receives request
4. Scraper fetches data from PSL website
5. BeautifulSoup parses HTML
6. Data formatted as JSON
7. Response sent to frontend
8. React displays data in UI

## 🔒 Security Considerations

- User-Agent headers to avoid blocking
- Request timeouts to prevent hanging
- Error handling for failed requests
- CORS properly configured
- No sensitive data stored
- Environment variables for configuration

## 🐛 Known Limitations

- Depends on PSL website structure (may break if site changes)
- No data caching (fetches fresh data each time)
- No authentication/rate limiting
- Scraping may be slow for large datasets
- Live scores depend on website having live data

## 🔄 Future Enhancements

Potential improvements:
- Add data caching with Redis
- Implement WebSocket for real-time updates
- Add match statistics and player data
- Include team logos and images
- Add search and filter functionality
- Implement data persistence (database)
- Add user favorites/notifications
- Mobile app version
- Dark mode toggle
- Multi-language support

## 📝 Development Notes

### Adding New Endpoints
1. Add scraper method in `scraper.py`
2. Add route in `app.py`
3. Create React component in `frontend/src/components/`
4. Import and use in `App.jsx`

### Modifying Scraper
- Update parsing logic in `scraper.py`
- Test with `test_scraper.py`
- Adjust for PSL website structure changes

### Styling Changes
- Main styles: `frontend/src/App.css`
- Component-specific: inline or separate CSS files
- Use CSS variables for consistent theming

## 🤝 Contributing

To contribute:
1. Test changes with `test_scraper.py`
2. Ensure both backend and frontend work
3. Update documentation if needed
4. Follow existing code style

## 📄 License

Educational/Personal use. Respect PSL website terms of service.

## 🙏 Acknowledgments

- Premier Soccer League for the data source
- Flask and React communities
- BeautifulSoup4 for excellent HTML parsing

---

**Built with Python & React** | **Last Updated: October 2025**
