import requests
from bs4 import BeautifulSoup
import re
from datetime import datetime
import json
import os

class PSLScraper:
    """Scraper for PSL (Premier Soccer League) website data"""
    def __init__(self):
        self.base_url = "https://www.psl.co.za"
        self.match_centre_url = "https://psl.co.za/matchcentre"
        self.match_tracker_file = "match_tracker.json"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        }
    
    def _load_match_tracker(self):
        """Load match tracking data from JSON file"""
        try:
            if os.path.exists(self.match_tracker_file):
                with open(self.match_tracker_file, 'r') as f:
                    return json.load(f)
            return {}
        except Exception as e:
            return {}
    
    def _save_match_tracker(self, tracker_data):
        """Save match tracking data to JSON file"""
        try:
            with open(self.match_tracker_file, 'w') as f:
                json.dump(tracker_data, f, indent=2)
        except Exception as e:
            pass
    
    def _get_match_key(self, home_team, away_team):
        """Generate unique key for a match"""
        return f"{home_team}_vs_{away_team}".replace(" ", "_").lower()
    
    def _get_scheduled_kickoff(self, home_team, away_team):
        """Get scheduled kickoff time from fixtures"""
        try:
            fixtures_data = self.get_fixtures()
            if fixtures_data.get('success') and fixtures_data.get('data'):
                for fixture in fixtures_data['data']:
                    if (fixture.get('home_team') == home_team and 
                        fixture.get('away_team') == away_team):
                        # Parse the date/time from fixture
                        date_str = fixture.get('date', '')
                        # Try to extract time from date string
                        # Format examples: "19 Oct 15:30", "19 Oct 2025 15:30"
                        time_match = re.search(r'(\d{1,2}):(\d{2})', date_str)
                        if time_match:
                            hour = int(time_match.group(1))
                            minute = int(time_match.group(2))
                            
                            # Create datetime for today with the scheduled time
                            now = datetime.now()
                            scheduled_time = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
                            
                            # If scheduled time is in the future (more than 2 hours), it might be yesterday's match
                            if (scheduled_time - now).total_seconds() > 7200:
                                scheduled_time = scheduled_time.replace(day=now.day - 1)
                            
                            return scheduled_time
        except Exception as e:
            pass
        return None
    
    def _calculate_match_minute(self, match_key, home_team, away_team):
        """Calculate match minute based on scheduled kickoff time"""
        tracker = self._load_match_tracker()
        
        if match_key not in tracker:
            # First time seeing this match - try to get scheduled kickoff
            scheduled_kickoff = self._get_scheduled_kickoff(home_team, away_team)
            
            if scheduled_kickoff:
                start_time = scheduled_kickoff
            else:
                # Fallback: use current time if no scheduled time found
                start_time = datetime.now()
            
            tracker[match_key] = {
                'start_time': start_time.isoformat(),
                'status': 'live',
                'home_team': home_team,
                'away_team': away_team
            }
            self._save_match_tracker(tracker)
        
        # Calculate elapsed time from start
        try:
            start_time = datetime.fromisoformat(tracker[match_key]['start_time'])
            elapsed = datetime.now() - start_time
            total_minutes = int(elapsed.total_seconds() / 60)
            
            # Handle negative minutes (if we detect match before scheduled time)
            if total_minutes < 0:
                return "0'"
            
            # Simple calculation: show actual elapsed minutes
            # 0-45: First half
            if total_minutes <= 45:
                return f"{total_minutes}'"
            # 46-50: Half time break (show HT)
            elif total_minutes <= 50:
                return "HT"
            # 51-95: Second half (show as 46-90)
            elif total_minutes <= 95:
                game_minute = total_minutes - 5  # Subtract 5 min half-time
                return f"{game_minute}'"
            # 96+: Extra time
            else:
                extra_minutes = total_minutes - 95
                return f"90+{extra_minutes}'"
        except Exception as e:
            return "LIVE"
    
    def _cleanup_finished_matches(self):
        """Remove matches that are no longer live"""
        tracker = self._load_match_tracker()
        current_time = datetime.now()
        
        # Remove matches older than 3 hours
        cleaned_tracker = {}
        for match_key, data in tracker.items():
            try:
                start_time = datetime.fromisoformat(data['start_time'])
                elapsed = current_time - start_time
                if elapsed.total_seconds() < 10800:  # 3 hours
                    cleaned_tracker[match_key] = data
            except:
                continue
        
        if len(cleaned_tracker) != len(tracker):
            self._save_match_tracker(cleaned_tracker)
    
    def get_match_centre_html(self):
        """Fetch the full Match Centre page HTML"""
        try:
            response = requests.get(self.match_centre_url, headers=self.headers, timeout=15)
            response.raise_for_status()
            return BeautifulSoup(response.content, 'html.parser')
        except Exception as e:
            print(f"Error fetching Match Centre: {e}")
            return None
    
    def get_fixtures(self):
        """Scrape upcoming fixtures from Match Centre"""
        try:
            soup = self.get_match_centre_html()
            if not soup:
                return {
                    'success': False,
                    'error': 'Could not fetch Match Centre page',
                    'data': [],
                    'timestamp': datetime.now().isoformat()
                }
            
            fixtures = []
            
            # Look for the specific fixtures table
            fixtures_table = soup.find('table', {'id': 'table-standings-fixtures'})
            
            if not fixtures_table:
                # Fallback: look for table with fixtures class
                fixtures_table = soup.find('table', class_=re.compile(r'fixtures', re.I))
            
            if not fixtures_table:
                # Fallback: Look for fixtures tab content
                fixtures_tab = soup.find('div', {'id': 'widget-tabbed-fixtures'})
                if fixtures_tab:
                    fixtures_table = fixtures_tab.find('table')
            
            if fixtures_table:
                rows = fixtures_table.find_all('tr')
                
                i = 1  # Start after header
                while i < len(rows):
                    row = rows[i]
                    
                    # Skip if this is a footer row (check both spellings)
                    row_classes = row.get('class', [])
                    if 'results-footer-row' in row_classes or 'fixtrures-footer-row' in row_classes or 'fixtures-footer-row' in row_classes:
                        i += 1
                        continue
                    
                    try:
                        # Check if next row is a footer row
                        footer_row = None
                        if i + 1 < len(rows):
                            next_row = rows[i + 1]
                            next_classes = next_row.get('class', [])
                            if 'results-footer-row' in next_classes or 'fixtrures-footer-row' in next_classes or 'fixtures-footer-row' in next_classes:
                                footer_row = next_row
                        
                        fixture_data = self._parse_fixture_from_table(row, footer_row)
                        if fixture_data:
                            fixtures.append(fixture_data)
                    except Exception as e:
                        continue
                    
                    i += 1
            else:
                # Fallback: search entire page
                match_items = soup.find_all(['div', 'article', 'li'], class_=re.compile(r'fixture.*match|match.*fixture', re.I))
                for item in match_items[:20]:
                    try:
                        fixture_data = self._parse_fixture_enhanced(item)
                        if fixture_data:
                            fixtures.append(fixture_data)
                    except Exception as e:
                        continue
            
            return {
                'success': True,
                'data': fixtures,
                'count': len(fixtures),
                'timestamp': datetime.now().isoformat()
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'data': [],
                'timestamp': datetime.now().isoformat()
            }
    
    def get_results(self):
        """Scrape recent match results from Match Centre"""
        try:
            soup = self.get_match_centre_html()
            if not soup:
                return {
                    'success': False,
                    'error': 'Could not fetch Match Centre page',
                    'data': [],
                    'timestamp': datetime.now().isoformat()
                }
            
            results = []
            
            # Look for the specific results table
            results_table = soup.find('table', {'id': 'table-standings-results'})
            
            if not results_table:
                # Fallback: look for table with results class
                results_table = soup.find('table', class_=re.compile(r'results', re.I))
            
            if results_table:
                # Parse table rows
                rows = results_table.find_all('tr')
                
                i = 1  # Start after header
                while i < len(rows):
                    row = rows[i]
                    
                    # Skip if this is a footer row
                    if 'results-footer-row' in row.get('class', []):
                        i += 1
                        continue
                    
                    try:
                        # Check if next row is a footer row
                        footer_row = None
                        if i + 1 < len(rows):
                            next_row = rows[i + 1]
                            if 'results-footer-row' in next_row.get('class', []):
                                footer_row = next_row
                        
                        result_data = self._parse_result_from_table(row, footer_row)
                        if result_data:
                            results.append(result_data)
                    except Exception as e:
                        continue
                    
                    i += 1
            else:
                # Fallback: Look for results tab content
                results_tab = soup.find('div', {'id': 'widget-tabbed-results'})
                if results_tab:
                    match_items = results_tab.find_all(['div', 'article', 'li', 'tr'], class_=re.compile(r'match|game|result', re.I))
                    for item in match_items[:20]:
                        try:
                            result_data = self._parse_result_enhanced(item)
                            if result_data:
                                results.append(result_data)
                        except Exception as e:
                            continue
            
            return {
                'success': True,
                'data': results,
                'count': len(results),
                'timestamp': datetime.now().isoformat()
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'data': [],
                'timestamp': datetime.now().isoformat()
            }
    
    def get_log(self):
        """Scrape league standings/log from Match Centre"""
        try:
            soup = self.get_match_centre_html()
            if not soup:
                return {
                    'success': False,
                    'error': 'Could not fetch Match Centre page',
                    'data': [],
                    'timestamp': datetime.now().isoformat()
                }
            
            standings = []
            
            # Look for standings/log tab content
            log_tab = soup.find('div', {'id': 'widget-tabbed-log'})
            
            if not log_tab:
                # Try other common log/standings IDs
                log_tab = soup.find('div', {'id': re.compile(r'log|standing|table', re.I)})
            
            # Find standings table
            if log_tab:
                table = log_tab.find('table')
            else:
                # Look for table with standings/log class
                table = soup.find('table', class_=re.compile(r'standings|log', re.I))
            
            if not table:
                # Try finding any table that looks like standings
                table = soup.find('table', {'id': re.compile(r'standing|log', re.I)})
            
            if table:
                rows = table.find_all('tr')[1:]  # Skip header
                
                for idx, row in enumerate(rows, 1):
                    try:
                        standing_data = self._parse_standing_enhanced(row, idx)
                        if standing_data:
                            standings.append(standing_data)
                    except Exception as e:
                        continue
            
            return {
                'success': True,
                'data': standings,
                'count': len(standings),
                'timestamp': datetime.now().isoformat()
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'data': [],
                'timestamp': datetime.now().isoformat()
            }
    
    def get_live_scores(self):
        """Scrape live match scores from Match Centre"""
        try:
            # Cleanup old matches first
            self._cleanup_finished_matches()
            
            soup = self.get_match_centre_html()
            if not soup:
                return {
                    'success': False,
                    'error': 'Could not fetch Match Centre page',
                    'data': [],
                    'timestamp': datetime.now().isoformat()
                }
            
            live_matches = []
            
            # Look for live scores tab content
            live_tab = soup.find('div', {'id': 'widget-tabbed-live'})
            
            if not live_tab:
                # Try other common live IDs
                live_tab = soup.find('div', {'id': re.compile(r'live', re.I)})
            
            if live_tab:
                # Look for live table with specific class
                live_table = live_tab.find('table', class_='live')
                if not live_table:
                    live_table = live_tab.find('table', class_=re.compile(r'live', re.I))
                if not live_table:
                    live_table = live_tab.find('table')
                
                if live_table:
                    # Find all tbody elements (each match is in a tbody)
                    tbodies = live_table.find_all('tbody')
                    for tbody in tbodies:
                        rows = tbody.find_all('tr')
                        for row in rows:
                            try:
                                live_data = self._parse_live_from_table(row)
                                if live_data:
                                    live_matches.append(live_data)
                            except Exception as e:
                                continue
                else:
                    # Look for match items in live tab
                    match_items = live_tab.find_all(['div', 'article', 'li'], class_=re.compile(r'match|game', re.I))
                    for item in match_items[:10]:
                        try:
                            live_data = self._parse_live_match_enhanced(item)
                            if live_data:
                                live_matches.append(live_data)
                        except Exception as e:
                            continue
            else:
                # Fallback: search for live indicators in entire page
                match_items = soup.find_all(['div', 'article', 'li'], class_=re.compile(r'live.*match|match.*live', re.I))
                for item in match_items[:10]:
                    try:
                        live_data = self._parse_live_match_enhanced(item)
                        if live_data:
                            live_matches.append(live_data)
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
    
    def _parse_fixture(self, element):
        """Parse fixture element"""
        text = element.get_text(strip=True, separator=' ')
        
        # Extract team names (look for common patterns)
        teams = element.find_all(['span', 'div', 'td'], class_=re.compile(r'team|club'))
        
        home_team = teams[0].get_text(strip=True) if len(teams) > 0 else "Team A"
        away_team = teams[1].get_text(strip=True) if len(teams) > 1 else "Team B"
        
        # Extract date/time
        date_elem = element.find(['span', 'div', 'td'], class_=re.compile(r'date|time'))
        match_date = date_elem.get_text(strip=True) if date_elem else "TBD"
        
        # Extract venue
        venue_elem = element.find(['span', 'div', 'td'], class_=re.compile(r'venue|stadium'))
        venue = venue_elem.get_text(strip=True) if venue_elem else "TBD"
        
        return {
            'home_team': home_team,
            'away_team': away_team,
            'date': match_date,
            'venue': venue,
            'status': 'scheduled'
        }
    
    def _parse_result(self, element):
        """Parse result element"""
        text = element.get_text(strip=True, separator=' ')
        
        # Extract team names
        teams = element.find_all(['span', 'div', 'td'], class_=re.compile(r'team|club'))
        
        home_team = teams[0].get_text(strip=True) if len(teams) > 0 else "Team A"
        away_team = teams[1].get_text(strip=True) if len(teams) > 1 else "Team B"
        
        # Extract scores
        scores = element.find_all(['span', 'div', 'td'], class_=re.compile(r'score'))
        home_score = scores[0].get_text(strip=True) if len(scores) > 0 else "0"
        away_score = scores[1].get_text(strip=True) if len(scores) > 1 else "0"
        
        # Extract date
        date_elem = element.find(['span', 'div', 'td'], class_=re.compile(r'date|time'))
        match_date = date_elem.get_text(strip=True) if date_elem else "Recent"
        
        return {
            'home_team': home_team,
            'away_team': away_team,
            'home_score': home_score,
            'away_score': away_score,
            'date': match_date,
            'status': 'completed'
        }
    
    def _parse_standing(self, row, position):
        """Parse standing/log row"""
        cells = row.find_all(['td', 'th'])
        
        if len(cells) < 4:
            return None
        
        team_name = cells[1].get_text(strip=True) if len(cells) > 1 else f"Team {position}"
        played = cells[2].get_text(strip=True) if len(cells) > 2 else "0"
        won = cells[3].get_text(strip=True) if len(cells) > 3 else "0"
        drawn = cells[4].get_text(strip=True) if len(cells) > 4 else "0"
        lost = cells[5].get_text(strip=True) if len(cells) > 5 else "0"
        gf = cells[6].get_text(strip=True) if len(cells) > 6 else "0"
        ga = cells[7].get_text(strip=True) if len(cells) > 7 else "0"
        gd = cells[8].get_text(strip=True) if len(cells) > 8 else "0"
        points = cells[9].get_text(strip=True) if len(cells) > 9 else "0"
        
        return {
            'position': position,
            'team': team_name,
            'played': played,
            'won': won,
            'drawn': drawn,
            'lost': lost,
            'goals_for': gf,
            'goals_against': ga,
            'goal_difference': gd,
            'points': points
        }
    
    def _parse_live_match(self, element):
        """Parse live match element"""
        text = element.get_text(strip=True, separator=' ')
        
        # Check if actually live
        is_live = 'live' in text.lower() or 'min' in text.lower()
        
        # Extract team names
        teams = element.find_all(['span', 'div', 'td'], class_=re.compile(r'team|club'))
        
        home_team = teams[0].get_text(strip=True) if len(teams) > 0 else "Team A"
        away_team = teams[1].get_text(strip=True) if len(teams) > 1 else "Team B"
        
        # Extract scores
        scores = element.find_all(['span', 'div', 'td'], class_=re.compile(r'score'))
        home_score = scores[0].get_text(strip=True) if len(scores) > 0 else "0"
        away_score = scores[1].get_text(strip=True) if len(scores) > 1 else "0"
        
        # Extract minute
        minute_elem = element.find(['span', 'div'], class_=re.compile(r'minute|time'))
        minute = minute_elem.get_text(strip=True) if minute_elem else "0'"
        
        return {
            'home_team': home_team,
            'away_team': away_team,
            'home_score': home_score,
            'away_score': away_score,
            'minute': minute,
            'status': 'live' if is_live else 'scheduled'
        }
    
    # Enhanced parsing methods for Match Centre
    def _parse_fixture_enhanced(self, element):
        """Enhanced parsing for fixtures from Match Centre"""
        try:
            text = element.get_text(strip=True, separator='|')
            
            # Try multiple strategies to extract team names
            teams = []
            
            # Strategy 1: Look for team class
            team_elems = element.find_all(['span', 'div', 'p', 'h3', 'h4'], class_=re.compile(r'team|club', re.I))
            if team_elems and len(team_elems) >= 2:
                teams = [t.get_text(strip=True) for t in team_elems[:2]]
            
            # Strategy 2: Look for specific structure
            if not teams:
                team_elems = element.find_all(['span', 'div', 'p'], recursive=True)
                potential_teams = [t.get_text(strip=True) for t in team_elems if t.get_text(strip=True) and len(t.get_text(strip=True)) > 3]
                if len(potential_teams) >= 2:
                    teams = potential_teams[:2]
            
            # Strategy 3: Parse from text
            if not teams and 'vs' in text.lower():
                parts = text.lower().split('vs')
                if len(parts) >= 2:
                    teams = [parts[0].strip(), parts[1].strip()]
            
            home_team = teams[0] if len(teams) > 0 else "Home Team"
            away_team = teams[1] if len(teams) > 1 else "Away Team"
            
            # Extract date/time
            date_elem = element.find(['span', 'div', 'time', 'p'], class_=re.compile(r'date|time|when', re.I))
            match_date = date_elem.get_text(strip=True) if date_elem else "TBD"
            
            # Extract venue
            venue_elem = element.find(['span', 'div', 'p'], class_=re.compile(r'venue|stadium|where', re.I))
            venue = venue_elem.get_text(strip=True) if venue_elem else "TBD"
            
            return {
                'home_team': home_team,
                'away_team': away_team,
                'date': match_date,
                'venue': venue,
                'status': 'scheduled'
            }
        except Exception as e:
            return None
    
    def _parse_result_enhanced(self, element):
        """Enhanced parsing for results from Match Centre"""
        try:
            text = element.get_text(strip=True, separator='|')
            
            # Extract team names
            teams = []
            team_elems = element.find_all(['span', 'div', 'p', 'h3', 'h4'], class_=re.compile(r'team|club', re.I))
            if team_elems and len(team_elems) >= 2:
                teams = [t.get_text(strip=True) for t in team_elems[:2]]
            
            if not teams:
                team_elems = element.find_all(['span', 'div', 'p'], recursive=True)
                potential_teams = [t.get_text(strip=True) for t in team_elems if t.get_text(strip=True) and len(t.get_text(strip=True)) > 3]
                if len(potential_teams) >= 2:
                    teams = potential_teams[:2]
            
            home_team = teams[0] if len(teams) > 0 else "Home Team"
            away_team = teams[1] if len(teams) > 1 else "Away Team"
            
            # Extract scores - look for numbers
            score_elems = element.find_all(['span', 'div', 'strong'], class_=re.compile(r'score|goal', re.I))
            scores = []
            
            if score_elems:
                for elem in score_elems:
                    score_text = elem.get_text(strip=True)
                    if score_text.isdigit():
                        scores.append(score_text)
            
            # Fallback: extract numbers from text
            if not scores:
                numbers = re.findall(r'\b\d+\b', text)
                scores = numbers[:2] if len(numbers) >= 2 else ['0', '0']
            
            home_score = scores[0] if len(scores) > 0 else "0"
            away_score = scores[1] if len(scores) > 1 else "0"
            
            # Extract date
            date_elem = element.find(['span', 'div', 'time', 'p'], class_=re.compile(r'date|time|when', re.I))
            match_date = date_elem.get_text(strip=True) if date_elem else "Recent"
            
            return {
                'home_team': home_team,
                'away_team': away_team,
                'home_score': home_score,
                'away_score': away_score,
                'date': match_date,
                'status': 'completed'
            }
        except Exception as e:
            return None
    
    def _parse_standing_enhanced(self, row, position):
        """Enhanced parsing for standings from Match Centre"""
        try:
            cells = row.find_all(['td', 'th'])
            
            if len(cells) < 3:
                return None
            
            # Extract position (might be in first cell or separate)
            pos_text = cells[0].get_text(strip=True)
            if pos_text.isdigit():
                position = int(pos_text)
                team_idx = 1
            else:
                team_idx = 0
            
            # Extract team name and logo
            team_cell = cells[team_idx]
            team_name = team_cell.get_text(strip=True)
            
            # Look for team logo
            team_logo = None
            img = team_cell.find('img')
            if img and img.get('src'):
                img_src = img.get('src')
                # Make absolute URL if relative
                if img_src.startswith('/'):
                    team_logo = f"{self.base_url}{img_src}"
                elif not img_src.startswith('http'):
                    team_logo = f"{self.base_url}/{img_src}"
                else:
                    team_logo = img_src
            
            # Remove position number if it's in the team name
            team_name = re.sub(r'^\d+\s*', '', team_name)
            
            # Extract statistics
            stats_cells = cells[team_idx + 1:]
            
            played = stats_cells[0].get_text(strip=True) if len(stats_cells) > 0 else "0"
            won = stats_cells[1].get_text(strip=True) if len(stats_cells) > 1 else "0"
            drawn = stats_cells[2].get_text(strip=True) if len(stats_cells) > 2 else "0"
            lost = stats_cells[3].get_text(strip=True) if len(stats_cells) > 3 else "0"
            gf = stats_cells[4].get_text(strip=True) if len(stats_cells) > 4 else "0"
            ga = stats_cells[5].get_text(strip=True) if len(stats_cells) > 5 else "0"
            gd = stats_cells[6].get_text(strip=True) if len(stats_cells) > 6 else "0"
            points = stats_cells[7].get_text(strip=True) if len(stats_cells) > 7 else "0"
            
            # Clean up numeric values
            played = re.sub(r'[^\d-]', '', played) or "0"
            won = re.sub(r'[^\d-]', '', won) or "0"
            drawn = re.sub(r'[^\d-]', '', drawn) or "0"
            lost = re.sub(r'[^\d-]', '', lost) or "0"
            gf = re.sub(r'[^\d-]', '', gf) or "0"
            ga = re.sub(r'[^\d-]', '', ga) or "0"
            gd = re.sub(r'[^\d-]', '', gd) or "0"
            points = re.sub(r'[^\d-]', '', points) or "0"
            
            result = {
                'position': position,
                'team': team_name,
                'played': played,
                'won': won,
                'drawn': drawn,
                'lost': lost,
                'goals_for': gf,
                'goals_against': ga,
                'goal_difference': gd,
                'points': points
            }
            
            # Add team logo if found
            if team_logo:
                result['team_logo'] = team_logo
            
            return result
        except Exception as e:
            return None
    
    def _parse_live_match_enhanced(self, element):
        """Enhanced parsing for live matches from Match Centre"""
        try:
            text = element.get_text(strip=True, separator='|')
            
            # Check if actually live
            is_live = bool(re.search(r'live|min|\'', text, re.I))
            
            # Extract team names
            teams = []
            team_elems = element.find_all(['span', 'div', 'p', 'h3', 'h4'], class_=re.compile(r'team|club', re.I))
            if team_elems and len(team_elems) >= 2:
                teams = [t.get_text(strip=True) for t in team_elems[:2]]
            
            if not teams:
                team_elems = element.find_all(['span', 'div', 'p'], recursive=True)
                potential_teams = [t.get_text(strip=True) for t in team_elems if t.get_text(strip=True) and len(t.get_text(strip=True)) > 3]
                if len(potential_teams) >= 2:
                    teams = potential_teams[:2]
            
            home_team = teams[0] if len(teams) > 0 else "Home Team"
            away_team = teams[1] if len(teams) > 1 else "Away Team"
            
            # Extract scores
            score_elems = element.find_all(['span', 'div', 'strong'], class_=re.compile(r'score|goal', re.I))
            scores = []
            
            if score_elems:
                for elem in score_elems:
                    score_text = elem.get_text(strip=True)
                    if score_text.isdigit():
                        scores.append(score_text)
            
            if not scores:
                numbers = re.findall(r'\b\d+\b', text)
                scores = numbers[:2] if len(numbers) >= 2 else ['0', '0']
            
            home_score = scores[0] if len(scores) > 0 else "0"
            away_score = scores[1] if len(scores) > 1 else "0"
            
            # Extract minute
            minute_elem = element.find(['span', 'div'], class_=re.compile(r'minute|time|clock', re.I))
            if minute_elem:
                minute = minute_elem.get_text(strip=True)
            else:
                # Look for minute pattern in text
                minute_match = re.search(r"(\d+)'|(\d+)\s*min", text, re.I)
                minute = minute_match.group(0) if minute_match else "0'"
            
            return {
                'home_team': home_team,
                'away_team': away_team,
                'home_score': home_score,
                'away_score': away_score,
                'minute': minute,
                'status': 'live' if is_live else 'scheduled'
            }
        except Exception as e:
            return None
    
    def _parse_result_from_table(self, row, footer_row=None):
        """Parse result from table row (specific to PSL Match Centre table structure)"""
        try:
            cells = row.find_all(['td', 'th'])
            
            if len(cells) < 3:
                return None
            
            # Extract all text from the row
            row_text = row.get_text(strip=True, separator='|')
            
            # Strategy 1: Parse cells in order, skipping separators
            teams = []
            team_images = []
            scores = []
            date = ""
            venue = ""
            
            for cell in cells:
                cell_text = cell.get_text(strip=True)
                
                # Look for team images in the cell
                img = cell.find('img')
                if img and img.get('src'):
                    img_src = img.get('src')
                    # Make absolute URL if relative
                    if img_src.startswith('/'):
                        img_src = f"{self.base_url}{img_src}"
                    team_images.append(img_src)
                
                # Skip empty cells
                if not cell_text:
                    continue
                
                # Skip separator cells (-, vs, etc.)
                if cell_text in ['-', 'vs', 'VS', ':', 'v']:
                    continue
                
                # Check if cell contains a score (single or double digit)
                if re.match(r'^\d{1,2}$', cell_text):
                    scores.append(cell_text)
                # Check if cell contains a date pattern
                elif re.search(r'\d{1,2}[/-]\d{1,2}|\d{4}|jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec', cell_text, re.I):
                    date = cell_text
                # Check if it's NOT a score and has reasonable length for team name
                elif len(cell_text) > 2 and not re.match(r'^\d+$', cell_text):
                    # Only add if it doesn't look like a separator or number
                    if not re.match(r'^[-:vs]+$', cell_text, re.I):
                        teams.append(cell_text)
            
            # Parse footer row if provided
            # Footer structure: <tr class="results-footer-row"><td colspan="3">18 Oct 2025 - Moses Mabhida Stadium, Durban</td></tr>
            if footer_row:
                # Get the td with results-footer-block class or any td
                footer_cell = footer_row.find('td', class_='results-footer-block')
                if not footer_cell:
                    footer_cell = footer_row.find('td')
                
                if footer_cell:
                    footer_text = footer_cell.get_text(strip=True)
                    
                    # Split by dash to separate date and venue
                    # Format: "18 Oct 2025 - Moses Mabhida Stadium, Durban"
                    if ' - ' in footer_text:
                        parts = footer_text.split(' - ', 1)
                        date = parts[0].strip()
                        venue = parts[1].strip()
                    elif footer_text:
                        # If no dash, treat entire text as date
                        date = footer_text
            
            # Ensure we have at least 2 teams and 2 scores
            if len(teams) >= 2 and len(scores) >= 2:
                result = {
                    'home_team': teams[0],
                    'away_team': teams[1],
                    'home_score': scores[0],
                    'away_score': scores[1],
                    'date': date if date else "Recent",
                    'venue': venue if venue else "",
                    'status': 'completed'
                }
                
                # Add team images if found
                if len(team_images) >= 1:
                    result['home_team_image'] = team_images[0]
                if len(team_images) >= 2:
                    result['away_team_image'] = team_images[1]
                
                return result
            
            # Strategy 2: Try to parse from row text with pattern matching
            # Pattern: "Team A 2 - 1 Team B" or "Team A|2|-|1|Team B"
            
            # Split by common separators and extract data
            parts = [p.strip() for p in re.split(r'[|\-:]', row_text) if p.strip()]
            
            # Try to identify teams and scores from parts
            if len(parts) >= 4:
                potential_teams = []
                potential_scores = []
                
                for part in parts:
                    if re.match(r'^\d{1,2}$', part):
                        potential_scores.append(part)
                    elif len(part) > 2 and not part.isdigit():
                        potential_teams.append(part)
                
                if len(potential_teams) >= 2 and len(potential_scores) >= 2:
                    result = {
                        'home_team': potential_teams[0],
                        'away_team': potential_teams[1],
                        'home_score': potential_scores[0],
                        'away_score': potential_scores[1],
                        'date': date if date else "Recent",
                        'venue': venue if venue else "",
                        'status': 'completed'
                    }
                    
                    # Add team images if found
                    if len(team_images) >= 1:
                        result['home_team_image'] = team_images[0]
                    if len(team_images) >= 2:
                        result['away_team_image'] = team_images[1]
                    
                    return result
            
            # Strategy 3: Pattern matching for "Team A X - Y Team B"
            score_pattern = r'(.+?)\s*(\d{1,2})\s*[-:]\s*(\d{1,2})\s*(.+)'
            score_match = re.search(score_pattern, row_text)
            
            if score_match:
                result = {
                    'home_team': score_match.group(1).strip(),
                    'away_team': score_match.group(4).strip(),
                    'home_score': score_match.group(2),
                    'away_score': score_match.group(3),
                    'date': date if date else "Recent",
                    'venue': venue if venue else "",
                    'status': 'completed'
                }
                
                # Add team images if found
                if len(team_images) >= 1:
                    result['home_team_image'] = team_images[0]
                if len(team_images) >= 2:
                    result['away_team_image'] = team_images[1]
                
                return result
            
            return None
        except Exception as e:
            return None
    
    def _parse_fixture_from_table(self, row, footer_row=None):
        """Parse fixture from table row"""
        try:
            cells = row.find_all(['td', 'th'])
            
            if len(cells) < 2:
                return None
            
            row_text = row.get_text(strip=True, separator='|')
            
            teams = []
            team_images = []
            date = ""
            venue = ""
            
            # Check for specific fixture structure with team-meta class
            team_meta_elements = row.find_all('h6', class_='team-meta__name')
            if team_meta_elements:
                # Extract team names from h6 elements
                for team_elem in team_meta_elements:
                    team_name = team_elem.get_text(strip=True)
                    if team_name:
                        teams.append(team_name)
                
                # Extract team images from team-meta__logo
                team_logo_elements = row.find_all('figure', class_='team-meta__logo')
                for logo_elem in team_logo_elements:
                    img = logo_elem.find('img')
                    if img and img.get('src'):
                        img_src = img.get('src')
                        # Make absolute URL if relative
                        if img_src.startswith('/'):
                            img_src = f"{self.base_url}{img_src}"
                        elif not img_src.startswith('http'):
                            img_src = f"{self.base_url}/{img_src}"
                        team_images.append(img_src)
            else:
                # Fallback: original parsing logic
                for cell in cells:
                    cell_text = cell.get_text(strip=True)
                    
                    # Look for team images in the cell
                    img = cell.find('img')
                    if img and img.get('src'):
                        img_src = img.get('src')
                        # Make absolute URL if relative
                        if img_src.startswith('/'):
                            img_src = f"{self.base_url}{img_src}"
                        team_images.append(img_src)
                    
                    # Skip empty cells
                    if not cell_text:
                        continue
                    
                    # Skip separator cells
                    if cell_text in ['-', 'vs', 'VS', ':', 'v']:
                        continue
                    
                    # Check if cell contains a date pattern
                    if re.search(r'\d{1,2}[/-]\d{1,2}|\d{4}|jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec', cell_text, re.I):
                        date = cell_text
                    # Check for venue/stadium keywords
                    elif re.search(r'stadium|arena|park|field', cell_text, re.I):
                        venue = cell_text
                    # Otherwise, might be a team name
                    elif len(cell_text) > 2 and not cell_text.isdigit() and 'vs' not in cell_text.lower():
                        teams.append(cell_text)
            
            # Parse footer row if provided
            # Footer can have class 'results-footer-block' or 'fixtures-footer-block'
            if footer_row:
                footer_cell = footer_row.find('td', class_='fixtures-footer-block')
                if not footer_cell:
                    footer_cell = footer_row.find('td', class_='results-footer-block')
                if not footer_cell:
                    footer_cell = footer_row.find('td')
                
                if footer_cell:
                    footer_text = footer_cell.get_text(strip=True)
                    
                    # Split by dash to separate date/time and venue
                    # Format: "19 Oct 15:30 - Dr Molemela Stadium, Bloemfontein"
                    if ' - ' in footer_text:
                        parts = footer_text.split(' - ', 1)
                        date = parts[0].strip()
                        venue = parts[1].strip()
                    elif footer_text:
                        date = footer_text
            
            # Ensure we have at least 2 teams
            if len(teams) >= 2:
                result = {
                    'home_team': teams[0],
                    'away_team': teams[1],
                    'date': date if date else "TBD",
                    'venue': venue if venue else "",
                    'status': 'scheduled'
                }
                
                # Add team images if found
                if len(team_images) >= 1:
                    result['home_team_image'] = team_images[0]
                if len(team_images) >= 2:
                    result['away_team_image'] = team_images[1]
                
                return result
            
            # Fallback: try to parse "Team A vs Team B" pattern
            vs_pattern = r'(.+?)\s+vs\s+(.+)'
            vs_match = re.search(vs_pattern, row_text, re.I)
            
            if vs_match:
                result = {
                    'home_team': vs_match.group(1).strip(),
                    'away_team': vs_match.group(2).strip(),
                    'date': date if date else "TBD",
                    'venue': venue if venue else "",
                    'status': 'scheduled'
                }
                
                # Add team images if found
                if len(team_images) >= 1:
                    result['home_team_image'] = team_images[0]
                if len(team_images) >= 2:
                    result['away_team_image'] = team_images[1]
                
                return result
            
            return None
        except Exception as e:
            return None
    
    def _parse_live_from_table(self, row):
        """Parse live match from table row"""
        try:
            # Skip footer rows
            row_classes = row.get('class', [])
            if 'live-footer-row' in row_classes:
                return None
            
            # Only process live-top-row
            if 'live-top-row' not in row_classes:
                return None
            
            cells = row.find_all(['td', 'th'])
            
            if len(cells) < 3:
                return None
            
            # Extract home team info
            home_team = None
            home_team_image = None
            team1_cell = row.find('td', class_='live-team1')
            if team1_cell:
                team_name_elem = team1_cell.find('h6', class_='team-meta__name')
                if team_name_elem:
                    home_team = team_name_elem.get_text(strip=True)
                
                team_logo_elem = team1_cell.find('figure', class_='team-meta__logo')
                if team_logo_elem:
                    img = team_logo_elem.find('img')
                    if img and img.get('src'):
                        img_src = img.get('src')
                        if img_src.startswith('/'):
                            home_team_image = f"{self.base_url}{img_src}"
                        elif not img_src.startswith('http'):
                            home_team_image = f"{self.base_url}/{img_src}"
                        else:
                            home_team_image = img_src
            
            # Extract away team info
            away_team = None
            away_team_image = None
            team2_cell = row.find('td', class_='live-team2')
            if team2_cell:
                team_name_elem = team2_cell.find('h6', class_='team-meta__name')
                if team_name_elem:
                    away_team = team_name_elem.get_text(strip=True)
                
                team_logo_elem = team2_cell.find('figure', class_='team-meta__logo')
                if team_logo_elem:
                    img = team_logo_elem.find('img')
                    if img and img.get('src'):
                        img_src = img.get('src')
                        if img_src.startswith('/'):
                            away_team_image = f"{self.base_url}{img_src}"
                        elif not img_src.startswith('http'):
                            away_team_image = f"{self.base_url}/{img_src}"
                        else:
                            away_team_image = img_src
            
            # Extract score
            home_score = "0"
            away_score = "0"
            score_cell = row.find('td', class_='live-score')
            if score_cell:
                score_text = score_cell.get_text(strip=True)
                # Parse score like "0 - 0" or "2-1"
                score_match = re.search(r'(\d+)\s*[-:]\s*(\d+)', score_text)
                if score_match:
                    home_score = score_match.group(1)
                    away_score = score_match.group(2)
            
            # Validate we have the essential data
            if home_team and away_team:
                # Calculate match minute based on scheduled kickoff time
                match_key = self._get_match_key(home_team, away_team)
                minute = self._calculate_match_minute(match_key, home_team, away_team)
                
                result = {
                    'home_team': home_team,
                    'away_team': away_team,
                    'home_score': home_score,
                    'away_score': away_score,
                    'minute': minute,
                    'status': 'live'
                }
                
                # Add team images if found
                if home_team_image:
                    result['home_team_image'] = home_team_image
                if away_team_image:
                    result['away_team_image'] = away_team_image
                
                return result
            
            return None
        except Exception as e:
            return None
