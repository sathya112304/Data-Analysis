import unittest
from analyzer import calculate_demographic_data

class TestDemographicDataAnalyzer(unittest.TestCase):
    def setUp(self):
        self.results = calculate_demographic_data()

    def test_average_age_men(self):
        self.assertAlmostEqual(self.results['average_age_men'], 39.4, places=1)

    def test_percentage_bachelors(self):
        self.assertAlmostEqual(self.results['percentage_bachelors'], 16.4, places=1)

    def test_higher_education_rich(self):
        self.assertAlmostEqual(self.results['higher_education_rich'], 46.5, places=1)

    def test_lower_education_rich(self):
        self.assertAlmostEqual(self.results['lower_education_rich'], 17.4, places=1)

    def test_min_work_hours(self):
        self.assertEqual(self.results['min_work_hours'], 1)

    def test_rich_percentage(self):
        self.assertAlmostEqual(self.results['rich_percentage'], 10.0, places=1)

    def test_highest_earning_country(self):
        self.assertEqual(self.results['highest_earning_country'], 'India')

    def test_highest_earning_country_percentage(self):
        self.assertAlmostEqual(self.results['highest_earning_country_percentage'], 75.0, places=1)

    def test_top_IN_occupation(self):
        self.assertEqual(self.results['top_IN_occupation'], 'Prof-specialty')

def test_calculate():
    unittest.main(exit=False)