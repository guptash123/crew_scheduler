class FlightType:
    def __init__(self, name, flight_type, report_fw_cockpit, post_fw_cockpit, report_rw_cockpit, post_rw_cockpit, report_cabin, post_cabin):
        self.name = name
        self.flight_type = flight_type
        self.report_fw_cockpit = report_fw_cockpit
        self.post_fw_cockpit = post_fw_cockpit
        self.report_rw_cockpit = report_rw_cockpit
        self.post_rw_cockpit = post_rw_cockpit
        self.report_cabin = report_cabin
        self.post_cabin = post_cabin