# Soccer Data - Architecture Diagram

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER BROWSER                             │
│                    http://localhost:3000                         │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            │ HTTP Requests
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│                    REACT FRONTEND (Vite)                         │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  App.jsx (Main Container)                                │   │
│  │  ├── Tab Navigation                                      │   │
│  │  └── Component Router                                    │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                   │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌──────────┐  │
│  │ LiveScores  │ │  Fixtures   │ │   Results   │ │Standings │  │
│  │   .jsx      │ │    .jsx     │ │    .jsx     │ │   .jsx   │  │
│  └─────────────┘ └─────────────┘ └─────────────┘ └──────────┘  │
│         │                │                │              │       │
│         └────────────────┴────────────────┴──────────────┘       │
│                            │                                     │
│                            │ fetch() API calls                   │
└────────────────────────────┼─────────────────────────────────────┘
                             │
                             │ HTTP/JSON
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                   FLASK BACKEND (Python)                         │
│                    http://localhost:5000                         │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  app.py - Flask Application                              │   │
│  │                                                           │   │
│  │  API Routes:                                             │   │
│  │  ├── GET /api/fixtures      → get_fixtures()            │   │
│  │  ├── GET /api/results       → get_results()             │   │
│  │  ├── GET /api/log           → get_log()                 │   │
│  │  ├── GET /api/live-scores   → get_live_scores()         │   │
│  │  └── GET /api/all           → get_all_data()            │   │
│  └──────────────────────────────────────────────────────────┘   │
│                            │                                     │
│                            │ Function calls                      │
│                            ▼                                     │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  scraper.py - PSLScraper Class                           │   │
│  │                                                           │   │
│  │  Methods:                                                │   │
│  │  ├── get_fixtures()      → Parse fixtures HTML          │   │
│  │  ├── get_results()       → Parse results HTML           │   │
│  │  ├── get_log()           → Parse standings HTML         │   │
│  │  └── get_live_scores()   → Parse live scores HTML       │   │
│  │                                                           │   │
│  │  Helper Methods:                                         │   │
│  │  ├── _parse_fixture()                                    │   │
│  │  ├── _parse_result()                                     │   │
│  │  ├── _parse_standing()                                   │   │
│  │  └── _parse_live_match()                                 │   │
│  └──────────────────────────────────────────────────────────┘   │
│                            │                                     │
│                            │ HTTP Requests                       │
└────────────────────────────┼─────────────────────────────────────┘
                             │
                             │ requests.get()
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      PSL WEBSITE                                 │
│                   https://www.psl.co.za                          │
│                                                                   │
│  ├── /fixtures      (Upcoming matches)                          │
│  ├── /results       (Recent results)                            │
│  ├── /log           (League standings)                          │
│  └── /live-scores   (Live match data)                           │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow Sequence

### 1. User Requests Data

```
User clicks "Fixtures" tab
    ↓
Fixtures.jsx component mounts
    ↓
useEffect() hook triggers
    ↓
fetch('http://localhost:5000/api/fixtures')
```

### 2. Backend Processing

```
Flask receives GET /api/fixtures
    ↓
Route handler calls scraper.get_fixtures()
    ↓
PSLScraper makes HTTP request to PSL website
    ↓
BeautifulSoup parses HTML response
    ↓
_parse_fixture() extracts data from each match
    ↓
Returns JSON: {success: true, data: [...], count: N}
```

### 3. Frontend Display

```
Flask sends JSON response
    ↓
fetch() promise resolves
    ↓
setFixtures(data.data) updates state
    ↓
React re-renders component
    ↓
User sees fixtures in UI
```

## Component Hierarchy

```
App
├── Header
│   ├── Logo (Trophy Icon)
│   └── Subtitle
├── Navigation Tabs
│   ├── Live Scores Tab
│   ├── Fixtures Tab
│   ├── Results Tab
│   └── Standings Tab
├── Main Content
│   └── Active Component (based on tab)
│       ├── LiveScores
│       │   ├── Section Header
│       │   ├── Refresh Button
│       │   ├── Last Update Time
│       │   └── Matches Grid
│       │       └── Match Cards (live indicator, scores, teams)
│       │
│       ├── Fixtures
│       │   ├── Section Header
│       │   ├── Refresh Button
│       │   └── Matches Grid
│       │       └── Match Cards (date, teams, venue)
│       │
│       ├── Results
│       │   ├── Section Header
│       │   ├── Refresh Button
│       │   └── Matches Grid
│       │       └── Match Cards (date, teams, final scores)
│       │
│       └── Standings
│           ├── Section Header
│           ├── Refresh Button
│           ├── Standings Table
│           │   ├── Table Header
│           │   └── Team Rows (position, stats, points)
│           └── Legend (zones explanation)
└── Footer
```

## Technology Stack Layers

```
┌─────────────────────────────────────────┐
│         Presentation Layer              │
│  React Components + CSS + Lucide Icons  │
└─────────────────────────────────────────┘
                  ↕
┌─────────────────────────────────────────┐
│         Application Layer               │
│     Vite Dev Server + React Router      │
└─────────────────────────────────────────┘
                  ↕
┌─────────────────────────────────────────┐
│            API Layer                    │
│      Flask REST API + CORS              │
└─────────────────────────────────────────┘
                  ↕
┌─────────────────────────────────────────┐
│         Business Logic Layer            │
│      PSLScraper Class Methods           │
└─────────────────────────────────────────┘
                  ↕
┌─────────────────────────────────────────┐
│         Data Access Layer               │
│   Requests + BeautifulSoup4 + lxml     │
└─────────────────────────────────────────┘
                  ↕
┌─────────────────────────────────────────┐
│          External Data Source           │
│          PSL Website (HTML)             │
└─────────────────────────────────────────┘
```

## Request/Response Flow

### Successful Request

```
Browser                Frontend              Backend               PSL Site
   │                      │                     │                     │
   │──── Click Tab ──────>│                     │                     │
   │                      │                     │                     │
   │                      │─── GET /api/xxx ───>│                     │
   │                      │                     │                     │
   │                      │                     │─── HTTP Request ───>│
   │                      │                     │                     │
   │                      │                     │<─── HTML Response ──│
   │                      │                     │                     │
   │                      │                     │ (Parse HTML)        │
   │                      │                     │ (Extract Data)      │
   │                      │                     │                     │
   │                      │<─── JSON Response ──│                     │
   │                      │                     │                     │
   │                      │ (Update State)      │                     │
   │<─── Render UI ───────│                     │                     │
   │                      │                     │                     │
```

### Error Handling

```
Browser                Frontend              Backend               PSL Site
   │                      │                     │                     │
   │──── Click Tab ──────>│                     │                     │
   │                      │                     │                     │
   │                      │─── GET /api/xxx ───>│                     │
   │                      │                     │                     │
   │                      │                     │─── HTTP Request ───>│
   │                      │                     │                     │
   │                      │                     │<─── Error/Timeout ──│
   │                      │                     │                     │
   │                      │                     │ (Catch Exception)   │
   │                      │                     │                     │
   │                      │<─── Error JSON ─────│                     │
   │                      │  {success: false}   │                     │
   │                      │                     │                     │
   │                      │ (Show Error UI)     │                     │
   │<─── Error Message ───│                     │                     │
   │                      │                     │                     │
```

## File Dependencies

### Backend Dependencies
```
app.py
  ├── flask (Flask, jsonify, render_template)
  ├── flask_cors (CORS)
  ├── scraper (PSLScraper)
  └── os

scraper.py
  ├── requests
  ├── bs4 (BeautifulSoup)
  ├── datetime
  ├── json
  └── re
```

### Frontend Dependencies
```
App.jsx
  ├── react (useState, useEffect)
  ├── lucide-react (Icons)
  ├── ./components/LiveScores
  ├── ./components/Fixtures
  ├── ./components/Results
  ├── ./components/Standings
  └── ./App.css

Each Component
  ├── react (useState, useEffect)
  ├── lucide-react (Icons)
  └── fetch API (built-in)
```

## Deployment Architecture

### Development
```
localhost:3000 (Vite Dev Server)
      ↓
localhost:5000 (Flask Dev Server)
      ↓
psl.co.za (External)
```

### Production (Potential)
```
yourdomain.com
      ↓
Nginx/Apache (Reverse Proxy)
      ↓
Flask (Gunicorn/uWSGI)
      ↓
psl.co.za (External)
```

---

This architecture provides a clean separation of concerns with:
- **Frontend**: User interface and interaction
- **Backend**: API and business logic
- **Scraper**: Data extraction and parsing
- **External**: Data source (PSL website)
