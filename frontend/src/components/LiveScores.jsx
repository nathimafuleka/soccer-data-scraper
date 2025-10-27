import React, { useState, useEffect } from 'react';
import { Radio, RefreshCw, AlertCircle } from 'lucide-react';

const LiveScores = () => {
  const [liveMatches, setLiveMatches] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [lastUpdate, setLastUpdate] = useState(null);
  const [demoMode, setDemoMode] = useState(false);

  const getDemoData = () => {
    return [
      {
        home_team: 'Kaizer Chiefs',
        home_team_image: 'https://awesslegacycontent.blob.core.windows.net/newpsl/images/clublogos/Kaizer Chiefs.png',
        away_team: 'Orlando Pirates',
        away_team_image: 'https://awesslegacycontent.blob.core.windows.net/newpsl/images/clublogos/Orlando Pirates.png',
        home_score: '2',
        away_score: '1',
        minute: "67'",
        status: 'live'
      },
      {
        home_team: 'Mamelodi Sundowns',
        home_team_image: 'https://awesslegacycontent.blob.core.windows.net/newpsl/images/clublogos/Mamelodi Sundowns.png',
        away_team: 'Stellenbosch FC',
        away_team_image: 'https://awesslegacycontent.blob.core.windows.net/newpsl/images/clublogos/Stellenbosch FC.png',
        home_score: '1',
        away_score: '1',
        minute: "45+2'",
        status: 'live'
      },
      {
        home_team: 'AmaZulu FC',
        home_team_image: 'https://awesslegacycontent.blob.core.windows.net/newpsl/images/clublogos/AmaZulu FC.png',
        away_team: 'Golden Arrows',
        away_team_image: 'https://awesslegacycontent.blob.core.windows.net/newpsl/images/clublogos/Golden Arrows.png',
        home_score: '0',
        away_score: '0',
        minute: "12'",
        status: 'live'
      }
    ];
  };

  const fetchLiveScores = async () => {
    try {
      setLoading(true);
      setError(null);
      
      if (demoMode) {
        // Use demo data
        setTimeout(() => {
          setLiveMatches(getDemoData());
          setLastUpdate(new Date());
          setLoading(false);
        }, 500);
      } else {
        // Fetch real data
        const response = await fetch('http://localhost:5000/api/live-scores');
        const data = await response.json();
        
        if (data.success) {
          setLiveMatches(data.data);
          setLastUpdate(new Date());
        } else {
          setError(data.error || 'Failed to fetch live scores');
        }
        setLoading(false);
      }
    } catch (err) {
      setError('Unable to connect to server');
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchLiveScores();
    const interval = setInterval(fetchLiveScores, 30000); // Refresh every 30 seconds
    return () => clearInterval(interval);
  }, [demoMode]);

  if (loading && !liveMatches.length) {
    return (
      <div className="loading-container">
        <RefreshCw className="spin" size={32} />
        <p>Loading live scores...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="error-container">
        <AlertCircle size={32} />
        <p>{error}</p>
        <button onClick={fetchLiveScores} className="btn-retry">
          Try Again
        </button>
      </div>
    );
  }

  return (
    <div className="section">
      <div className="section-header">
        <h2>
          <Radio className="section-icon live-pulse" />
          Live Scores
        </h2>
        <div style={{ display: 'flex', gap: '0.5rem', alignItems: 'center' }}>
          <button 
            onClick={() => setDemoMode(!demoMode)} 
            className={`btn-demo ${demoMode ? 'active' : ''}`}
            title={demoMode ? 'Switch to Real Data' : 'Switch to Demo Mode'}
          >
            {demoMode ? '🎬 Demo' : '📡 Live'}
          </button>
          <button onClick={fetchLiveScores} className="btn-refresh" disabled={loading}>
            <RefreshCw className={loading ? 'spin' : ''} size={18} />
            Refresh
          </button>
        </div>
      </div>

      {lastUpdate && (
        <p className="last-update">
          Last updated: {lastUpdate.toLocaleTimeString()}
        </p>
      )}

      {liveMatches.length === 0 ? (
        <div className="empty-state">
          <Radio size={48} />
          <p>No live matches at the moment</p>
        </div>
      ) : (
        <div className="matches-grid">
          {liveMatches.map((match, index) => (
            <div key={index} className="match-card live-match">
              <div className="match-status">
                <span className="live-indicator">● LIVE</span>
                <span className="match-time">{match.minute}</span>
              </div>
              <div className="match-teams">
                <div className="team home">
                  {match.home_team_image && (
                    <img src={match.home_team_image} alt={match.home_team} className="team-logo" />
                  )}
                  <span className="team-name">{match.home_team}</span>
                  <span className="team-score">{match.home_score}</span>
                </div>
                <div className="vs">VS</div>
                <div className="team away">
                  {match.away_team_image && (
                    <img src={match.away_team_image} alt={match.away_team} className="team-logo" />
                  )}
                  <span className="team-name">{match.away_team}</span>
                  <span className="team-score">{match.away_score}</span>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default LiveScores;
