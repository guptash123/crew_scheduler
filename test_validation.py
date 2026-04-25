class FlightSector:
    def __init__(self, date, duty_start, flight_start, flight_end, duty_end, flight_time, duty_time, dep_airport, arr_airport, aircraft, required_crew):
        self.date = date
        self.duty_start = duty_start
        self.flight_start = flight_start
        self.flight_end = flight_end
        self.duty_end = duty_end
        self.flight_time = flight_time
        self.duty_time = duty_time
        self.dep_airport = dep_airport
        self.arr_airport = arr_airport
        self.aircraft = aircraft
        self.required_crew = required_crew