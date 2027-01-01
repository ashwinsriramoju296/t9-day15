import unittest
from core import (READINGS, INDUSTRIES, cooling_band, grid_stress,
                  desal_supply_risk, observability_action, decide)


class TestKuwaitPiece(unittest.TestCase):
    def test_three_industries(self):
        self.assertEqual(len(INDUSTRIES), 3)
        self.assertEqual({i["no"] for i in INDUSTRIES}, {58, 9, 46})

    def test_at_least_two_domains(self):
        self.assertGreaterEqual(len({i["domain"] for i in INDUSTRIES}), 2)

    def test_two_live_readings(self):
        live = [r for r in READINGS if r.get("url") and r.get("ts")]
        self.assertGreaterEqual(len(live), 2)

    def test_cooling_band_low(self):
        self.assertEqual(cooling_band(16.9), "LOW")

    def test_cooling_band_extreme(self):
        self.assertEqual(cooling_band(45), "EXTREME")

    def test_grid_stress_range(self):
        s = grid_stress(16.9, 13.3)
        self.assertTrue(0 <= s <= 100)

    def test_access_penalty_reduces_risk_none_when_full(self):
        self.assertEqual(desal_supply_risk(16.9, 13.3, 100.0), grid_stress(16.9, 13.3))

    def test_observability_action_edges(self):
        self.assertEqual(observability_action(75), "ALERT")
        self.assertEqual(observability_action(50), "WATCH")
        self.assertEqual(observability_action(39.9), "NORMAL")

    def test_decide_uses_live_readings(self):
        out = decide(READINGS)
        self.assertEqual(out["country"], "Kuwait")
        self.assertEqual(out["currency"], "KWD")
        self.assertIn(out["action"], ("NORMAL", "WATCH", "ALERT"))
        print("DECISION:", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
