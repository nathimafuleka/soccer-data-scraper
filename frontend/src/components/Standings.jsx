import React, { useState, useEffect } from 'react';
import { TrendingUp, RefreshCw, AlertCircle } from 'lucide-react';
import { API_ENDPOINTS } from '../config';

const Standings = () => {
  const [standings, setStandings] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const fetchStandings = async () => {
    try {
      setLoading(true);
      setError(null);
      const response = await fetch(API_ENDPOINTS.log);
      const data = await response.json();
      
      if (data.success) {
        setStandings(data.data);
      } else {
        setError(data.error || 'Failed to fetch standings');
      }
    } catch (err) {
      setError('Unable to connect to server');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchStandings();
  }, []);

  if (loading) {
    return (
      <div className="loading-container">
        <RefreshCw className="spin" size={32} />
        <p>Loading standings...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="error-container">
        <AlertCircle size={32} />
        <p>{error}</p>
        <button onClick={fetchStandings} className="btn-retry">
          Try Again
        </button>
      </div>
    );
  }

  return (
    <div className="section">
      <div className="section-header">
        <h2>
          <TrendingUp className="section-icon" />
          League Standings
        </h2>
        <button onClick={fetchStandings} className="btn-refresh" disabled={loading}>
          <RefreshCw className={loading ? 'spin' : ''} size={18} />
          Refresh
        </button>
      </div>

      {standings.length === 0 ? (
        <div className="empty-state">
          <TrendingUp size={48} />
          <p>No standings data available</p>
        </div>
      ) : (
        <div className="standings-table-container">
          <table className="standings-table">
            <thead>
              <tr>
                <th>Pos</th>
                <th>Team</th>
                <th>P</th>
                <th>W</th>
                <th>D</th>
                <th>L</th>
                <th>GF</th>
                <th>GA</th>
                <th>GD</th>
                <th>Pts</th>
              </tr>
            </thead>
            <tbody>
              {standings.map((team, index) => (
                <tr 
                  key={index} 
                  className={`
                    ${index < 2 ? 'championship' : ''}
                    ${index === 2 ? 'super-cup' : ''}
                    ${index === 14 ? 'playoff' : ''}
                    ${index === 15 ? 'relegation' : ''}
                  `}
                >
                  <td className="position">
                    {team.position}
                    {team.position === 1 && <Award size={14} className="trophy-icon" />}
                  </td>
                  <td className="team-name">
                    <div className="team-name-container">
                      {team.team_logo && (
                        <img src={team.team_logo} alt={team.team} className="team-logo-small" />
                      )}
                      <span>{team.team}</span>
                    </div>
                  </td>
                  <td>{team.played}</td>
                  <td>{team.won}</td>
                  <td>{team.drawn}</td>
                  <td>{team.lost}</td>
                  <td>{team.goals_for}</td>
                  <td>{team.goals_against}</td>
                  <td className={parseInt(team.goal_difference) > 0 ? 'positive' : parseInt(team.goal_difference) < 0 ? 'negative' : ''}>
                    {team.goal_difference}
                  </td>
                  <td className="points"><strong>{team.points}</strong></td>
                </tr>
              ))}
            </tbody>
          </table>
          
          <div className="standings-legend">
            <div className="legend-item">
              <span className="legend-color championship"></span>
              <span>CAF Champions League (1-2)</span>
            </div>
            <div className="legend-item">
              <span className="legend-color super-cup"></span>
              <span>CAF Confederation Cup (3)</span>
            </div>
            <div className="legend-item">
              <span className="legend-color playoff"></span>
              <span>Playoff (15)</span>
            </div>
            <div className="legend-item">
              <span className="legend-color relegation"></span>
              <span>Relegation (16)</span>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default Standings;
