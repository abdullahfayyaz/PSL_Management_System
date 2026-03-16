import random 
 
class Match: 
    def __init__(self, match_id, team_a, team_b, venue, match_date, match_type): 
        # Association: we reference objects, we do NOT own them 
        self._match_id    = match_id 
        self._team_a      = team_a    # Franchise object 
        self._team_b      = team_b    # Franchise object 
        self._venue       = venue     # Venue object 
        self._match_date  = match_date 
        self._match_type  = match_type 
 
        # Results (populated after simulate_match()) 
        self._score_a     = 0 
        self._score_b     = 0 
        self._wickets_a   = 0 
        self._wickets_b   = 0 
        self._result      = '' 
        self._is_completed = False 
    
     # -------- GETTERS --------
    @property
    def match_id(self):
        return self._match_id

    @property
    def team_a(self):
        return self._team_a

    @property
    def team_b(self):
        return self._team_b

    @property
    def venue(self):
        return self._venue

    @property
    def match_date(self):
        return self._match_date

    @property
    def match_type(self):
        return self._match_type

    @property
    def score_a(self):
        return self._score_a

    @property
    def score_b(self):
        return self._score_b

    @property
    def wickets_a(self):
        return self._wickets_a

    @property
    def wickets_b(self):
        return self._wickets_b

    @property
    def result(self):
        return self._result

    @property
    def is_completed(self):
        return self._is_completed


    # -------- SETTERS WITH VALIDATION --------
    @score_a.setter
    def score_a(self, value):
        if value < 0:
            raise ValueError("Score cannot be negative")
        self._score_a = value

    @score_b.setter
    def score_b(self, value):
        if value < 0:
            raise ValueError("Score cannot be negative")
        self._score_b = value

    @wickets_a.setter
    def wickets_a(self, value):
        if value < 0 or value > 10:
            raise ValueError("Wickets must be between 0 and 10")
        self._wickets_a = value

    @wickets_b.setter
    def wickets_b(self, value):
        if value < 0 or value > 10:
            raise ValueError("Wickets must be between 0 and 10")
        self._wickets_b = value

    @result.setter
    def result(self, value):
        if not isinstance(value, str):
            raise ValueError("Result must be a string")
        self._result = value

    @is_completed.setter
    def is_completed(self, value):
        if not isinstance(value, bool):
            raise ValueError("is_completed must be True or False")
        self._is_completed = value

    def simulate_match(self): 
        # T20 realistic range: 100-220 runs, 0-10 wickets 
        self._score_a   = random.randint(100, 220) 
        self._score_b   = random.randint(100, 220) 
        self._wickets_a = random.randint(0, 10) 
        self._wickets_b = random.randint(0, 10) 
 
        winner = self._team_a if self._score_a > self._score_b else self._team_b 
        diff   = abs(self._score_a - self._score_b) 
        self._result = f'{winner} won by {diff} runs' 
        self._is_completed = True 
 
        # Update franchise records 
        self._team_a.update_result(self._score_a > self._score_b) 
        self._team_b.update_result(self._score_b > self._score_a) 
        self._venue.increment_matches_hosted()       

    def get_winner(self):
        if not self._is_completed:
            return None
        return self._team_a if self._score_a > self._score_b else self._team_b

    def display_scorecard(self):
        print(f"Match {self._match_id} | {self._team_a} vs {self._team_b}")
        print(f"Venue: {self._venue}")
        print(f"{self._team_a}: {self._score_a}/{self._wickets_a}  |  {self._team_b}: {self._score_b}/{self._wickets_b}")
        print(f"Result: {self._result}\n")

    def __str__(self):
        return f"{self._team_a} vs {self._team_b} at {self._venue}"    