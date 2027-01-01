import unittest
from core import (READINGS, INDUSTRIES, sea_state, vision_window,
                  thermal_flag, vision_action, decide)


class TestBahrainPiece(unittest.TestCase):
    def test_three_industries(self):
        self.assertEqual(len(INDUSTRIES), 3)
        self.assertEqual({i["no"] for i in INDUSTRIES}, {10, 34, 47})

    def test_at_least_two_domains(self):
        self.assertGreaterEqual(len({i["domain"] for i in INDUSTRIES}), 2)

    def test_two_live_readings(self):
        live = [r for r in READINGS if r.get("url") and r.get("ts")]
        self.assertGreaterEqual(len(live), 2)

    def test_sea_state_slight(self):
        self.assertEqual(sea_state(0.62), "SLIGHT")

    def test_sea_state_calm(self):
        self.assertEqual(sea_state(0.3), "CALM")

    def test_vision_window_bounds(self):
        self.assertEqual(vision_window(0.0), 100.0)
        self.assertEqual(vision_window(5.0), 0.0)

    def test_vision_window_live_value(self):
        self.assertEqual(vision_window(0.62), 81.4)

    def test_thermal_flag(self):
        self.assertEqual(thermal_flag(18.4), "NORMAL")
        self.assertEqual(thermal_flag(20.0), "WARM")

    def test_vision_action_edges(self):
        self.assertEqual(vision_action(80), "SURVEY")
        self.assertEqual(vision_action(50), "REDUCED")
        self.assertEqual(vision_action(30), "HOLD")

    def test_decide_uses_live_readings(self):
        out = decide(READINGS)
        self.assertEqual(out["country"], "Bahrain")
        self.assertEqual(out["currency"], "BHD")
        self.assertEqual(out["action"], "SURVEY")
        print("DECISION:", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
