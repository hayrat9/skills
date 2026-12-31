#!/usr/bin/env python3
"""Registry and structured route regressions; not a visual or model-behavior benchmark."""
import copy
import json
import unittest
from pathlib import Path
from route import choose, load_registry, validate

ROOT = Path(__file__).resolve().parents[1]

class Routes(unittest.TestCase):
    def test_scenarios(self):
        rows = json.loads((ROOT / "references" / "scenarios.json").read_text(encoding="utf-8"))
        for row in rows:
            with self.subTest(row["name"]):
                req = dict(row["request"])
                available = req.pop("available", None)
                actual = choose(req, available=available)
                for key, value in row["expected"].items():
                    if key == "excluded":
                        selected = [actual["lead"]] + actual["supports"]
                        self.assertTrue(all(n not in selected for n in value), (row, actual))
                    else:
                        self.assertEqual(actual[key], value, (row, actual))

    def test_registry_unique_and_valid(self):
        self.assertTrue(validate(load_registry()))

    def test_future_skill_is_data_driven(self):
        reg = copy.deepcopy(load_registry())
        reg["skills"].append({
            "name":"future-accessible-charts", "role":"Accessible charts", "group":"data-viz",
            "rules":[{"objects":["app"],"priority":120,"needs_any":["quality"]}],
            "support":True, "limitations":"Fixture only; not installed.",
            "load":"skill_view(name=future-accessible-charts)"})
        self.assertEqual(choose({"object":"app","mode":"audit","needs":["quality"]}, reg)["lead"],
                         "future-accessible-charts")
        self.assertFalse(choose({"object":"app","mode":"audit","needs":["quality"]}, reg)["target_mutations"])

    def test_duplicate_and_recursive_entries_fail(self):
        reg = copy.deepcopy(load_registry())
        reg["skills"].append(copy.deepcopy(reg["skills"][0]))
        with self.assertRaises(AssertionError):
            validate(reg)
        reg = copy.deepcopy(load_registry())
        reg["skills"][0]["name"] = "design-director"
        with self.assertRaises(AssertionError):
            validate(reg)

if __name__ == "__main__":
    unittest.main(verbosity=2)
