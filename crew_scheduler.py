class Crew:
    def __init__(self, name, emp_no, nationality, base_city, designation, on_duty_as, applicable_models, critical_airports, days_off, duty_hours={}, preferences=[]):
        self.name = name
        self.emp_no = emp_no
        self.nationality = nationality
        self.base_city = base_city
        self.current_location = base_city
        self.designation = designation
        self.on_duty_as = on_duty_as
        self.applicable_models = applicable_models
        self.critical_airports = critical_airports
        self.days_off = days_off  # list of planned days off
        self.duty_hours = duty_hours  # dict with date as key and duty hours as value
        self.preferences = preferences  # optional preferences (e.g. preferred sectors, time ranges)
        self.assigned_sectors = []  # list of assigned flight sector references
        self.deadhead_count = 0  # number of times crew was deadheaded