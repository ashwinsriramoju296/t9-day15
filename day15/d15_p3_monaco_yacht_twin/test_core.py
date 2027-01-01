import unittest
from core import (READINGS, INDUSTRIES, charter_window, twin_occupancy_index,
                  usd_price, revenue_forecast, decide)


class TestMonacoPiece(unittest.TestCase):
    def test_three_industries(self):
        self.assertEqual(len(INDUSTRIES), 3)
        self.assertEqual({i["no"] for i in INDUSTRIES}, {11, 44, 54})

    def test_at_least_two_domains(self):
        self.assertGreaterEqual(len({i["domain"] for i in INDUSTRIES}), 2)

    def test_two_live_readings(self):
        live = [r for r in READINGS if r.get("url") and r.get("ts")]
        self.assertGreaterEqual(len(live), 2)

    def test_charter_window_go(self):
        self.assertEqual(charter_window(10.4, 16.6), "GO")

    def test_charter_window_no_go(self):
        self.assertEqual(charter_window(10.4, 40.0), "NO-GO")

    def test_twin_index_range(self):
        idx = twin_occupancy_index(10.4, 16.6)
        self.assertTrue(0 <= idx <= 100)

    def test_usd_price_live_rate(self):
        self.assertEqual(usd_price(1000.0, 1.0585), 1058.5)

    def test_revenue_forecast(self):
        out = revenue_forecast(10, 500.0, 1.0585)
        self.assertEqual(out["eur"], 5000.0)
        self.assertEqual(out["usd"], 5292.5)

    def test_decide_uses_live_readings(self):
        out = decide(READINGS)
        self.assertEqual(out["country"], "Monaco")
        self.assertEqual(out["currency"], "EUR")
        self.assertEqual(out["charter_window"], "GO")
        print("DECISION:", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
