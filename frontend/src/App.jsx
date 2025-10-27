import React, { useState, useEffect } from 'react';
import { Trophy, Calendar, TrendingUp, Radio } from 'lucide-react';
import Fixtures from './components/Fixtures';
import Results from './components/Results';
import Standings from './components/Standings';
import LiveScores from './components/LiveScores';
import './App.css';

function App() {
  const [activeTab, setActiveTab] = useState('live');
  const [loading, setLoading] = useState(false);

  const tabs = [
    { id: 'live', label: 'Live Scores', icon: Radio },
    { id: 'fixtures', label: 'Fixtures', icon: Calendar },
    { id: 'results', label: 'Results', icon: Trophy },
    { id: 'standings', label: 'Standings', icon: TrendingUp },
  ];

  return (
    <div className="app">
      <header className="header">
        <div className="header-content">
          <div className="logo">
            <Trophy className="logo-icon" />
            <h1>PSL Data Hub</h1>
          </div>
          <p className="subtitle">Premier Soccer League - Live Updates</p>
        </div>
      </header>

      <nav className="nav-tabs">
        {tabs.map((tab) => {
          const Icon = tab.icon;
          return (
            <button
              key={tab.id}
              className={`tab ${activeTab === tab.id ? 'active' : ''}`}
              onClick={() => setActiveTab(tab.id)}
            >
              <Icon className="tab-icon" />
              <span>{tab.label}</span>
            </button>
          );
        })}
      </nav>

      <main className="main-content">
        <div className="container">
          {activeTab === 'live' && <LiveScores />}
          {activeTab === 'fixtures' && <Fixtures />}
          {activeTab === 'results' && <Results />}
          {activeTab === 'standings' && <Standings />}
        </div>
      </main>

      <footer className="footer">
        <p>Soccer Data © 2025 - Powered by Python & React</p>
      </footer>
    </div>
  );
}

export default App;
