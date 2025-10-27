import React, { useState, useEffect } from 'react';
import { Calendar, RefreshCw, AlertCircle, MapPin } from 'lucide-react';
import { API_ENDPOINTS } from '../config';

const Fixtures = () => {
  const [fixtures, setFixtures] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const fetchFixtures = async () => {
    try {
      setLoading(true);
      setError(null);
      const response = await fetch(API_ENDPOINTS.fixtures);
      const data = await response.json();
      
      if (data.success) {
        setFixtures(data.data);
      } else {
        setError(data.error || 'Failed to fetch fixtures');
      }
    } catch (err) {
      setError('Unable to connect to server');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchFixtures();
  }, []);

  if (loading) {
    return (
      <div className="loading-container">
        <RefreshCw className="spin" size={32} />
        <p>Loading fixtures...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="error-container">
        <AlertCircle size={32} />
        <p>{error}</p>
        <button onClick={fetchFixtures} className="btn-retry">
          Try Again
        </button>
      </div>
    );
  }

  return (
    <div className="section">
      <div className="section-header">
        <h2>
          <Calendar className="section-icon" />
          Upcoming Fixtures
        </h2>
        <button onClick={fetchFixtures} className="btn-refresh" disabled={loading}>
          <RefreshCw className={loading ? 'spin' : ''} size={18} />
          Refresh
        </button>
      </div>

      {fixtures.length === 0 ? (
        <div className="empty-state">
          <Calendar size={48} />
          <p>No upcoming fixtures available</p>
        </div>
      ) : (
        <div className="matches-grid">
          {fixtures.map((fixture, index) => (
            <div key={index} className="match-card">
              <div className="match-date">
                <Calendar size={16} />
                <span>{fixture.date}</span>
              </div>
              {fixture.venue && fixture.venue !== 'TBD' && fixture.venue !== '' && (
                <div className="match-venue">
                  <MapPin size={14} />
                  <span>{fixture.venue}</span>
                </div>
              )}
              <div className="match-teams">
                <div className="team home">
                  {fixture.home_team_image && (
                    <img src={fixture.home_team_image} alt={fixture.home_team} className="team-logo" />
                  )}
                  <span className="team-name">{fixture.home_team}</span>
                </div>
                <div className="vs">VS</div>
                <div className="team away">
                  {fixture.away_team_image && (
                    <img src={fixture.away_team_image} alt={fixture.away_team} className="team-logo" />
                  )}
                  <span className="team-name">{fixture.away_team}</span>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default Fixtures;
