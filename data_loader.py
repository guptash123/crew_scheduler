import json
from utils.time_utils import get_duration, parse_time
from utils.validation import check_compliance
from itertools import combinations
import logging

logging.basicConfig(level=logging.INFO)

class CrewScheduler:
    def __init__(self, sectors, crew_list, aircrafts, airports):
        self.sectors = sectors
        self.crew_list = crew_list
        self.aircrafts = aircrafts
        self.iata_to_city = {a.iata: a.city for a in airports}

    def assign_crew(self):
        assignments = {}
        self.sectors.sort(key=lambda s: (s.date, s.flight_start))

        for sector in self.sectors:
            dep_city = self.iata_to_city.get(sector.dep_airport, sector.dep_airport)
            arr_city = self.iata_to_city.get(sector.arr_airport, sector.arr_airport)

            logging.info(f"Evaluating sector {sector.date} from {sector.dep_airport} to {sector.arr_airport} for aircraft {sector.aircraft}")
            ft = get_duration(sector.flight_start, sector.flight_end)
            dt = get_duration(sector.duty_start, sector.duty_end)

            candidate_crew = []
            for c in self.crew_list:
                if sector.date in c.days_off:
                    continue
                if not any(ac.registration == sector.aircraft and ac.model in c.applicable_models for ac in self.aircrafts):
                    continue
                cost = 0 if c.current_location == dep_city else 1
                candidate_crew.append((c, cost))

            candidate_crew.sort(key=lambda x: x[1])
            crew_only = [c[0] for c in candidate_crew]

            best_team = None
            min_cost = float('inf')

            for team in combinations(crew_only, sector.required_crew):
                team_valid = True
                team_cost = 0
                temp_states = {}

                for c in team:
                    is_traveling = c.current_location != dep_city
                    team_cost += 1 if is_traveling else 0
                    curr_duty = c.duty_hours.get(sector.date, 0)
                    new_duty = curr_duty + (0 if is_traveling else dt)
                    if new_duty > 16 or not check_compliance(ft, new_duty, 1, sector.required_crew):
                        team_valid = False
                        break
                    temp_states[c.emp_no] = (curr_duty, c.current_location)

                if team_valid and team_cost < min_cost:
                    best_team = team
                    min_cost = team_cost

            if best_team:
                for c in best_team:
                    is_traveling = c.current_location != dep_city
                    if not is_traveling:
                        c.duty_hours[sector.date] = c.duty_hours.get(sector.date, 0) + dt
                    c.assigned_sectors.append(f"{sector.date} {sector.dep_airport}-{sector.arr_airport}")
                    c.current_location = arr_city
                assignments[f"{sector.date} {sector.dep_airport}-{sector.arr_airport}"] = {
                    "crew": [c.name for c in best_team],
                    "cost": min_cost
                }
                logging.info(f"  ✅ Assigned crew: {[c.name for c in best_team]} with cost {min_cost}")
            else:
                reason_log = []
                for c in crew_only:
                    reasons = []
                    if sector.date in c.days_off:
                        reasons.append("planned day off")
                    if not any(ac.registration == sector.aircraft and ac.model in c.applicable_models for ac in self.aircrafts):
                        reasons.append("not qualified for aircraft model")
                    if c.current_location != dep_city:
                        reasons.append(f"needs repositioning from {c.current_location}")
                    curr_duty = c.duty_hours.get(sector.date, 0)
                    new_duty = curr_duty + dt
                    if new_duty > 16:
                        reasons.append(f"duty hours exceeded ({new_duty} > 16)")
                    if not check_compliance(ft, new_duty, 1, sector.required_crew):
                        reasons.append("violates FAA compliance")
                    reason_log.append(f"{c.name}: {', '.join(reasons) or 'no issues'}")

                logging.warning(f"  ❌ No valid crew assignment found for sector {sector.date} {sector.dep_airport}-{sector.arr_airport}")
                for line in reason_log:
                    logging.warning(f"    ⛔ {line}")
                assignments[f"{sector.date} {sector.dep_airport}-{sector.arr_airport}"] = {"crew": [], "cost": None, "reasons": reason_log}

        return assignments
