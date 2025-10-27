from flask import Flask, jsonify, render_template, send_from_directory
from flask_cors import CORS
from scraper import PSLScraper
from flashscore_scraper import FlashscoreScraper
import os

app = Flask(__name__, 
            static_folder='frontend/build', 
            static_url_path='',
            template_folder='templates')
CORS(app)

scraper = PSLScraper()
flashscore_scraper = FlashscoreScraper()

@app.route('/')
def index():
    """Serve the React frontend or API dashboard"""
    if os.path.exists('frontend/build/index.html'):
        return send_from_directory('frontend/build', 'index.html')
    else:
        # Serve the API dashboard
        return render_template('index.html')

@app.route('/api/fixtures', methods=['GET'])
def get_fixtures():
    """Get upcoming fixtures"""
    data = scraper.get_fixtures()
    return jsonify(data)

@app.route('/api/results', methods=['GET'])
def get_results():
    """Get recent match results"""
    data = scraper.get_results()
    return jsonify(data)

@app.route('/api/log', methods=['GET'])
def get_log():
    """Get league standings/log"""
    data = scraper.get_log()
    return jsonify(data)

@app.route('/api/live-scores', methods=['GET'])
def get_live_scores():
    """Get live match scores from Flashscore"""
    data = flashscore_scraper.get_live_scores()
    return jsonify(data)

@app.route('/api/all', methods=['GET'])
def get_all_data():
    """Get all PSL data at once"""
    return jsonify({
        'fixtures': scraper.get_fixtures(),
        'results': scraper.get_results(),
        'log': scraper.get_log(),
        'live_scores': flashscore_scraper.get_live_scores()
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'PSL Data Scraper'
    })

@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(e):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
