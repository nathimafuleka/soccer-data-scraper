from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import re
from datetime import datetime
import time

class FlashscoreScraper:
    """Scraper for Flashscore live scores"""
    
    def __init__(self):
        self.url = "https://www.flashscore.com/football/south-africa/betway-premiership/"
        self.driver = None
    
    def _init_driver(self):
        """Initialize Chrome driver with options"""
        if self.driver:
            return
        
        chrome_options = Options()
        chrome_options.add_argument('--headless=new')  # New headless mode
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_argument('--disable-extensions')
        chrome_options.add_argument('--disable-logging')
        chrome_options.add_argument('--log-level=3')
        chrome_options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
        chrome_options.add_experimental_option('excludeSwitches', ['enable-logging'])
        
        try:
            # Try with webdriver-manager first
            print("Installing Chrome driver...")
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            print("Chrome driver initialized successfully!")
        except Exception as e:
            print(f"Error with ChromeDriverManager: {e}")
            try:
                # Fallback: try without service
                print("Trying direct Chrome driver...")
                self.driver = webdriver.Chrome(options=chrome_options)
                print("Chrome driver initialized successfully!")
            except Exception as e2:
                print(f"Error initializing driver: {e2}")
                print("Please ensure Chrome browser is installed on your system.")
                self.driver = None
    
    def _close_driver(self):
        """Close the driver"""
        if self.driver:
            try:
                self.driver.quit()
            except:
                pass
            self.driver = None
    
    def get_live_scores(self):
        """Scrape live scores from Flashscore"""
        try:
            self._init_driver()
            
            if not self.driver:
                return {
                    'success': False,
                    'error': 'Could not initialize browser driver',
                    'data': [],
                    'timestamp': datetime.now().isoformat()
                }
            
            # Load the page
            self.driver.get(self.url)
            
            # Wait for content to load
            time.sleep(3)
            
            # Get page source
            page_source = self.driver.page_source
            soup = BeautifulSoup(page_source, 'html.parser')
            
            live_matches = []
            
            # Find all live match divs
            match_divs = soup.find_all('div', class_=re.compile(r'event__match.*--live'))
            
            for match_div in match_divs:
                try:
                    match_data = self._parse_live_match(match_div)
                    if match_data:
                        live_matches.append(match_data)
                except Exception as e:
                    continue
            
            return {
                'success': True,
                'data': live_matches,
                'count': len(live_matches),
                'timestamp': datetime.now().isoformat()
            }
        
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'data': [],
                'timestamp': datetime.now().isoformat()
            }
        finally:
            self._close_driver()
    
    def _parse_live_match(self, match_div):
        """Parse a single live match from Flashscore"""
        try:
            # Extract minute from event__stage--block
            minute = "LIVE"
            stage_block = match_div.find('div', class_='event__stage--block')
            if stage_block:
                minute_text = stage_block.get_text(strip=True)
                # Remove the blinking space
                minute_text = re.sub(r'\s+', '', minute_text)
                if minute_text:
                    minute = f"{minute_text}'"
            
            # Extract home team
            home_team = None
            home_team_image = None
            home_participant = match_div.find('div', class_='event__homeParticipant')
            if home_participant:
                team_name_elem = home_participant.find('span', {'data-testid': 'wcl-scores-simple-text-01'})
                if team_name_elem:
                    home_team = team_name_elem.get_text(strip=True)
                
                team_logo = home_participant.find('img', {'data-testid': 'wcl-participantLogo'})
                if team_logo and team_logo.get('src'):
                    home_team_image = team_logo.get('src')
            
            # Extract away team
            away_team = None
            away_team_image = None
            away_participant = match_div.find('div', class_='event__awayParticipant')
            if away_participant:
                team_name_elem = away_participant.find('span', {'data-testid': 'wcl-scores-simple-text-01'})
                if team_name_elem:
                    away_team = team_name_elem.get_text(strip=True)
                
                team_logo = away_participant.find('img', {'data-testid': 'wcl-participantLogo'})
                if team_logo and team_logo.get('src'):
                    away_team_image = team_logo.get('src')
            
            # Extract scores
            home_score = "0"
            away_score = "0"
            
            home_score_elem = match_div.find('span', class_='event__score--home')
            if home_score_elem:
                home_score = home_score_elem.get_text(strip=True)
            
            away_score_elem = match_div.find('span', class_='event__score--away')
            if away_score_elem:
                away_score = away_score_elem.get_text(strip=True)
            
            # Validate we have essential data
            if home_team and away_team:
                result = {
                    'home_team': home_team,
                    'away_team': away_team,
                    'home_score': home_score,
                    'away_score': away_score,
                    'minute': minute,
                    'status': 'live'
                }
                
                if home_team_image:
                    result['home_team_image'] = home_team_image
                if away_team_image:
                    result['away_team_image'] = away_team_image
                
                return result
            
            return None
        
        except Exception as e:
            return None
    
    def __del__(self):
        """Cleanup when object is destroyed"""
        self._close_driver()
