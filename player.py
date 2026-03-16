class Player: 
    def __init__(self): 
        # Identity 
        self._player_id = ''  
        self._full_name = '' 
        self._nationality = '' 
        self._age = 0 
 
        # Role 
        self._role = ''     
        self._batting_style = ''    
        self._bowling_style = ''     
 
        # Career Statistics 
        self._total_runs = 0 
        self._total_wickets = 0 
        self._matches_played = 0 
        self._batting_avg = 0.0 
        self._bowling_avg = 0.0 
 
        # Contract 
        self._salary = 0.0    
        self._is_captain = False

    @classmethod 
    def from_data(cls, player_id, full_name, nationality, 
                  age, role, bat_style, bowl_style, 
                  runs, wickets, matches, salary): 
        p = cls() 
        p._player_id = player_id 
        p._full_name = full_name 
        p._nationality = nationality 
        p._age = int(age) 
        p._role = role 
        p._batting_style = bat_style 
        p._bowling_style = bowl_style 
        p._total_runs = int(runs) 
        p._total_wickets = int(wickets) 
        p._matches_played = int(matches) 
        p._salary = float(salary) 
        p.compute_averages() 
        return p
    
    @classmethod
    def load_from_line(cls, line):
        parts = line.strip().split('|')
        if len(parts) != 11:
            raise ValueError("Invalid line format")
        player_id, full_name, nationality, age, role, bat_style, bowl_style, runs, wickets, matches, salary = parts
        return cls.from_data(player_id, full_name, nationality, age, role, bat_style, bowl_style, runs, wickets, matches, salary) 

    # Properties

    @property
    def player_id(self):
        return self._player_id

    @property
    def full_name(self):
        return self._full_name

    @property
    def nationality(self):
        return self._nationality

    @property
    def age(self):
        return self._age

    @property
    def role(self):
        return self._role

    @property
    def batting_style(self):
        return self._batting_style

    @property
    def bowling_style(self):
        return self._bowling_style

    @property
    def total_runs(self):
        return self._total_runs

    @total_runs.setter
    def total_runs(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError("total_runs must be a non-negative integer")
        self._total_runs = value
        self.compute_averages()

    @property
    def total_wickets(self):
        return self._total_wickets

    @total_wickets.setter
    def total_wickets(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError("total_wickets must be a non-negative integer")
        self._total_wickets = value
        self.compute_averages()

    @property
    def matches_played(self):
        return self._matches_played

    @property
    def batting_avg(self):
        return self._batting_avg

    @property
    def bowling_avg(self):
        return self._bowling_avg

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if not isinstance(value, (int, float)) or value < 0:
            raise ValueError("salary must be a non-negative number")
        self._salary = value

    @property
    def is_captain(self):
        return self._is_captain

    # Methods

    def compute_averages(self):
        if self._matches_played > 0:
            self._batting_avg = self._total_runs / self._matches_played
            self._bowling_avg = self._total_wickets / self._matches_played
        else:
            self._batting_avg = 0.0
            self._bowling_avg = 0.0

    def display(self):
        print(f"""
Player Profile Card
-------------------
Player ID: {self.player_id}
Full Name: {self.full_name}
Nationality: {self.nationality}
Age: {self.age}
Role: {self.role}
Batting Style: {self.batting_style}
Bowling Style: {self.bowling_style}
Total Runs: {self.total_runs}
Total Wickets: {self.total_wickets}
Matches Played: {self.matches_played}
Batting Average: {self.batting_avg:.2f}
Bowling Average: {self.bowling_avg:.2f}
Salary: ${self.salary:,.2f}
Is Captain: {self.is_captain}
""")
        
    def __str__(self):  
        return f"{self.full_name} ({self.role})"