from venue import Venue
from player import Player
from franchise import Franchise
from coaching_staff import CoachingStaff

class PSL: 
    def __init__(self, season, year): 
        self._season = season
        self._year = year 
 
        # Aggregation: PSL manages but does not exclusively own these 
        self._franchises = []       # list of Franchise objects 
        self._venues = []       # list of Venue objects 
        self._schedule = []       # list of Match objects 

    @property
    def season(self):
        return self._season 
    
    @property
    def year(self):
        return self._year

    # --- Data Loading Methods ---
    def load_venues(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8-sig') as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith('#'): continue
                    self._venues.append(Venue.load_from_line(line))
        except FileNotFoundError:
            print(f"Error: {filename} not found.")

    def load_franchises(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8-sig') as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith('#'): continue
                    self._franchises.append(Franchise.load_from_line(line))
        except FileNotFoundError:
            print(f"Error: {filename} not found.")        

    def load_players(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8-sig') as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith('#'): continue
                    
                    player = Player.load_from_line(line)
                    prefix = player._player_id[4:6] 
                    for franchise in self._franchises:
                        if franchise._franchise_id == prefix:
                            franchise.add_player(player)
                            break
        except FileNotFoundError:
            print(f"Error: {filename} not found.")

    def load_coaching_staff(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8-sig') as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith('#'): continue
                    
                    staff = CoachingStaff.load_from_line(line)
                    for franchise in self._franchises:
                        if franchise._team_name.lower() == staff._franchise_team.lower():
                            franchise.add_staff(staff)
                            break
        except FileNotFoundError:
            print(f"Error: {filename} not found.")

    # --- Season & Match Management ---
    def generate_schedule(self):
        from match import Match
        match_id = 1
        for i in range(len(self._franchises)):
            for j in range(i + 1, len(self._franchises)):
                venue = self._venues[match_id % len(self._venues)] if self._venues else None
                m = Match(f"{match_id:02}", self._franchises[i], self._franchises[j], venue, "2026-03-15", "Group Stage")
                self._schedule.append(m)
                match_id += 1

    def run_season(self):
        print("\n--- Simulating Group Stage Matches ---")
        for match in self._schedule:
            match.simulate_match()
            match.display_scorecard()

    # --- Display Methods ---
    def display_points_table(self):
        sorted_teams = sorted(self._franchises, 
                              key=lambda f: (f.points, f.net_run_rate), 
                              reverse=True)
        print(f"\n{'Pos':<5}{'Team':<25}{'P':<5}{'W':<5}{'L':<5}{'NRR':<10}{'Pts'}")
        for i, team in enumerate(sorted_teams, start=1): 
            print(f"{i:<5}{str(team):<25}{team.matches_played:<5}"
                  f"{team.matches_won:<5}{team.matches_lost:<5}" 
                  f"{team.net_run_rate:<10.2f}{team.points}")

    def display_all_venues(self):
        print("\n--- All PSL Venues ---")
        for venue in self._venues:
            venue.display()
            print("\n")

    def display_all_franchises(self):
        print("=========================================")
        print("         PSL FRANCHISES & SQUADS         ")
        print("=========================================")
        
        for franchise in self._franchises:
            franchise.display()  
            print("--- SQUAD ---")
            franchise.display_squad()
            print("\n" + "=" * 40 + "\n")

    # Other Methods
    def find_top_scorer(self):
        all_players = [p for f in self._franchises for p in f._squad]
        if not all_players:
            return "No players found."
        top_scorer = max(all_players, key=lambda p: p.total_runs)
        return f"{top_scorer._full_name} ({top_scorer._role}) - {top_scorer.total_runs} runs"

    def find_top_wicket_taker(self):
        all_players = [p for f in self._franchises for p in f._squad]
        if not all_players:
            return "No players found."
        top_bowler = max(all_players, key=lambda p: p.total_wickets)
        return f"{top_bowler._full_name} ({top_bowler._role}) - {top_bowler.total_wickets} wickets"    
    
    def __str__(self):
        return f"PSL {self._season} ({self._year}) with {len(self._franchises)} franchises and {len(self._venues)} venues"