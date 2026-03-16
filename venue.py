class Venue: 
    def __init__(self): 
        self._venue_id = '' 
        self._stadium_name = '' 
        self._city = '' 
        self._country = '' 
        self._capacity = 0 
        self._pitch_type = ''  
        self._has_floodlights = False
        self._matches_hosted = 0

    @classmethod
    def from_data(cls, venue_id, stadium_name, city, country, capacity, pitch_type, has_floodlights, matches_hosted):
        v = cls()
        v._venue_id = venue_id
        v._stadium_name = stadium_name
        v._city = city
        v._country = country
        v._capacity = int(capacity)
        v._pitch_type = pitch_type
        v._has_floodlights = str(has_floodlights).strip().lower() == 'true'
        v._matches_hosted = int(matches_hosted)
        return v

    @classmethod
    def load_from_line(cls, line):
        parts = line.strip().split('|')
        if len(parts) != 8:
            raise ValueError("Invalid line format")
        venue_id, stadium_name, city, country, capacity, pitch_type, has_floodlights, matches_hosted = parts
        return cls.from_data(venue_id, stadium_name, city, country, capacity, pitch_type, has_floodlights, matches_hosted)
    
    # --- @property getters for all fields --- 
    @property
    def venue_id(self):
        return self._venue_id

    @property
    def stadium_name(self):
        return self._stadium_name

    @property
    def city(self):
        return self._city

    @property
    def country(self):
        return self._country

    @property
    def capacity(self):
        return self._capacity

    @property
    def pitch_type(self):
        return self._pitch_type

    @property
    def has_floodlights(self):
        return self._has_floodlights

    @property
    def matches_hosted(self):
        return self._matches_hosted


    # Methods
    def increment_matches_hosted(self):
        self._matches_hosted += 1

    def display(self):
            print("=========================================")
            print("              VENUE DETAILS              ")
            print("=========================================")
            print(f"Stadium  : {self._stadium_name}")
            print(f"Location : {self._city}, {self._country}")
            print(f"Capacity : {int(self._capacity):,}") 
            print(f"Pitch    : {self._pitch_type}")
            print("=========================================")

    def __str__(self):
        return f"{self._stadium_name}, {self._city}, {self._country}"    