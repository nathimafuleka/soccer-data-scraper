import React, { useState, useEffect } from 'react';
import { Trophy, RefreshCw, AlertCircle } from 'lucide-react';
import { API_ENDPOINTS } from '../config';

const Results = () => {
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const fetchResults = async () => {
    try {
      setLoading(true);
      setError(null);
      const response = await fetch(API_ENDPOINTS.results);
      const data = await response.json();
      
      if (data.success) {
        setResults(data.data);
      } else {
        setError(data.error || 'Failed to fetch results');
      }
    } catch (err) {
      setError('Unable to connect to server');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchResults();
  }, []);

  if (loading) {
    return (
      <div className="loading-container">
        <RefreshCw className="spin" size={32} />
        <p>Loading results...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="error-container">
        <AlertCircle size={32} />
        <p>{error}</p>
        <button onClick={fetchResults} className="btn-retry">
          Try Again
        </button>
      </div>
    );
  }

  return (
    <div className="section">
      <div className="section-header">
        <h2>
          <Trophy className="section-icon" />
          Recent Results
        </h2>
        <button onClick={fetchResults} className="btn-refresh" disabled={loading}>
          <RefreshCw className={loading ? 'spin' : ''} size={18} />
          Refresh
        </button>
      </div>

      {results.length === 0 ? (
        <div className="empty-state">
          <Trophy size={48} />
          <p>No recent results available</p>
        </div>
      ) : (
        <div className="matches-grid">
          {results.map((result, index) => (
            <div key={index} className="match-card result-card">
              <div className="match-date">
                <Calendar size={16} />
                <span>{result.date}</span>
              </div>
              {result.venue && (
                <div className="match-venue">
                  <MapPin size={14} />
                  <span>{result.venue}</span>
                </div>
              )}
              <div className="match-teams">
                <div className="team home">
                  {result.home_team_image && (
                    <img src={result.home_team_image} alt={result.home_team} className="team-logo" />
                  )}
                  <span className="team-name">{result.home_team}</span>
                  <span className="team-score">{result.home_score}</span>
                </div>
                <div className="vs">FT</div>
                <div className="team away">
                  {result.away_team_image && (
                    <img src={result.away_team_image} alt={result.away_team} className="team-logo" />
                  )}
                  <span className="team-name">{result.away_team}</span>
                  <span className="team-score">{result.away_score}</span>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default Results;
