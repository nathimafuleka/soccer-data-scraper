// API Configuration
// Change this to your deployed backend URL when deploying to production
export const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000';

export const API_ENDPOINTS = {
  fixtures: `${API_BASE_URL}/api/fixtures`,
  results: `${API_BASE_URL}/api/results`,
  log: `${API_BASE_URL}/api/log`,
  liveScores: `${API_BASE_URL}/api/live-scores`,
  all: `${API_BASE_URL}/api/all`,
  health: `${API_BASE_URL}/api/health`,
};
