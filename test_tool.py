import unittest
from datetime import date
from pathlib import Path
from tool import report

class PortfolioTests(unittest.TestCase):
    def test_due(self):
        r=report(Path(__file__).with_name("example.csv"),date(2026,12,15))
        self.assertEqual(r["annual_renewal_cost"],"12.50")
        self.assertEqual(r["due"][0]["days_remaining"],17)
    def test_outside_window(self):
        self.assertEqual(report(Path(__file__).with_name("example.csv"),date(2026,1,1))["due"],[])
