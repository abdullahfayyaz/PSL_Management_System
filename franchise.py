class Franchise: 
    def __init__(self, franchise_id='', team_name='', city='', owner=''): 
        self._franchise_id = franchise_id 
        self._team_name = team_name 
        self._city = city 
        self._owner = owner 
        self._titles_won = 0 
        self._matches_played = 0 
        self._matches_won = 0 
        self._matches_lost = 0 
        self._net_run_rate = 0.0 
        self._points = 0 

        # Composition: Franchise OWNS these lists 
        self._squad = []   # list of Player objects 
        self._staff = []   # list of CoachingStaff objects 

    @classmethod
    def from_data(cls, franchise_id, team_name, city, owner, titles_won, matches_played, matches_won, matches_lost, net_run_rate, points):
        f = cls(franchise_id, team_name, city, owner)
        f._titles_won = int(titles_won)
        f._matches_played = int(matches_played)
        f._matches_won = int(matches_won)
        f._matches_lost = int(matches_lost)
        f._net_run_rate = float(net_run_rate)
        f._points = int(points)
        return f    

    @classmethod
    def load_from_line(cls, line):
        parts = line.strip().split('|')
        if len(parts) != 10:
            raise ValueError("Invalid line format")
        return cls.from_data(*parts)

    @property
    def franchise_id(self):
        return self._franchise_id   

    @property
    def team_name(self):
        return self._team_name      

    @property   
    def city(self):
        return self._city

    @property   
    def owner(self):
        return self._owner  

    @property
    def titles_won(self):   
        return self._titles_won

    @property   
    def matches_played(self):
        return self._matches_played

    @property   
    def matches_won(self):
        return self._matches_won

    @property
    def matches_lost(self):
        return self._matches_lost
    
    @property
    def net_run_rate(self):
        return self._net_run_rate

    @property
    def points(self):
        return self._points

    def add_player(self, player):
        if len(self._squad) < 16:
            self._squad.append(player)
        else:
            print("Squad is full (max 16 players).") 

    def add_staff(self, staff_member):
        self._staff.append(staff_member)

    def remove_player(self, player_id):
        before = len(self._squad)
        self._squad = [p for p in self._squad if p._player_id != player_id]
        if len(self._squad) == before:
            print(f"Player {player_id} not found.")

    def find_player(self, name):
        for player in self._squad:
            if player._full_name.lower() == name.lower():
                return player
        return None

    def update_result(self, won):
        self._matches_played += 1 
        if won:
            self._matches_won += 1 
            self._points += 2 
        else:
            self._matches_lost += 1 

    def display_squad(self):
        if not self._squad:
            print("No players in squad.")
            return
            
        for player in self._squad:
            captain_tag = "(C)" if player._is_captain else ""
            print(f"{player._player_id} | {player._full_name} {captain_tag} - {player._role}")

    def display_staff(self):
        print(f"\n--- {self._team_name} Coaching Staff ---")
        for staff in self._staff:
            staff.display()   

    def display(self):
        print(f"Franchise : {self._team_name}")
        print(f"Owner     : {self._owner}")
        print(f"City      : {self._city}")

    def __str__(self):
        return self._team_name      