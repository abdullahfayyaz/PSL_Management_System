class CoachingStaff: 
    def __init__(self): 
        self._staff_id = '' 
        self._full_name = '' 
        self._nationality = '' 
        self._role = ''  
        self._experience_years = 0 
        self._qualifications = '' 
        self._franchise_team = '' 
        self._salary = 0.0 

    @classmethod
    def from_data(cls, staff_id, full_name, nationality, role, experience_years, qualifications, franchise_team, salary):
        cs = cls()
        cs._staff_id = staff_id
        cs._full_name = full_name
        cs._nationality = nationality
        cs._role = role      
        cs._experience_years = int(experience_years)
        cs._qualifications = qualifications
        cs._franchise_team = franchise_team
        cs._salary = float(salary)
        return cs
    
    @classmethod
    def load_from_line(cls, line):
        parts = line.strip().split('|')
        if len(parts) != 8:
            raise ValueError("Invalid line format")
        staff_id, full_name, nationality, role, experience_years, qualifications, franchise_team, salary = parts
        return cls.from_data(staff_id, full_name, nationality, role, experience_years, qualifications, franchise_team, salary)  
    
    # Properties
    @property
    def staff_id(self):
        return self._staff_id
    
    @property
    def full_name(self):
        return self._full_name
    
    @property
    def nationality(self):
        return self._nationality    

    @property
    def role(self):
        return self._role

    @property
    def experience_years(self):
        return self._experience_years
    
    @experience_years.setter
    def experience_years(self, value):  
        if not isinstance(value, int) or value < 0:
            raise ValueError("experience_years must be a non-negative integer")
        self._experience_years = value

    @property
    def qualifications(self):
        return self._qualifications

    @property
    def franchise_team(self):
        return self._franchise_team

    @property
    def salary(self):
        return self._salary 
    
    @salary.setter
    def salary(self, value):
        if not isinstance(value, (int, float)) or value < 0:
            raise ValueError("salary must be a non-negative number")
        self._salary = float(value)

    # Methods
    def display(self):
        print(f"""Staff ID: {self.staff_id}    
Full Name: {self.full_name}
Nationality: {self.nationality}
Role: {self.role}
Experience Years: {self.experience_years}
Qualifications: {self.qualifications}
Franchise Team: {self.franchise_team}
Salary: ${self.salary:,.2f}
""")
        
    def __str__(self):
        return f"{self._full_name} ({self._role})"    