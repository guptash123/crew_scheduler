# This code is a unit test for the validation module in the crew scheduling system.
# It checks if the compliance checking function works correctly for valid and invalid schedules.
# The test cases ensure that the function returns True for a valid schedule and False for an invalid one.
# The test uses the unittest framework, which is a standard Python library for writing and running tests.
# The test can be run directly, and it will execute the defined test cases.
# The test checks the compliance of flight and duty times against defined limits.
import unittest
from utils.validation import check_compliance

class TestValidation(unittest.TestCase):
    def test_valid_schedule(self):
        self.assertTrue(check_compliance(6, 10, 1, 2))
    def test_invalid_schedule(self):
        self.assertFalse(check_compliance(10, 18, 1, 2))

if __name__ == '__main__':
    unittest.main()
