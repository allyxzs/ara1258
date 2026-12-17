
import json
import os
import sys
import unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from fluxo_assistente.core import DEMO, analyze, grafico_svg, to_json
from fluxo_assistente.web import PAGE

class TestFluxo(unittest.TestCase):
    def test_demo(self):
        s = analyze(DEMO)
        # monthly: retainer x3 in; rent/payroll/software x3 out (Dec 5/15 already past ref? Dec 15 < 17, so software starts Jan)
        self.assertEqual(s["inflow"], 22500)
        self.assertGreater(s["count"], 10)
        self.assertEqual(s["net"], s["inflow"] - s["outflow"])
        dates = [o["date"] for o in s["occurrences"]]
        self.assertEqual(dates, sorted(dates))
        self.assertTrue(all(d >= "2026-12-17" for d in dates))
    def test_weekly_and_monthly(self):
        s = analyze({"reference": "2026-12-17", "months": 1, "rules": [
            {"label": "A", "kind": "in", "amount": 100, "frequency": "monthly", "day": 20},
            {"label": "B", "kind": "out", "amount": 10, "frequency": "weekly", "weekday": 3}]})
        self.assertEqual(s["inflow"], 100)
        self.assertGreaterEqual(s["outflow"], 40)
    def test_duplicates_flagged(self):
        rule = {"label": "Rent", "kind": "out", "amount": 100, "frequency": "monthly", "day": 5}
        s = analyze({"reference": "2026-12-17", "months": 1, "rules": [rule, dict(rule)]})
        self.assertEqual(s["duplicates"], ["Rent"])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            analyze({"rules": []})
        with self.assertRaises(ValueError):
            analyze({"rules": [{"label": "x", "kind": "in", "amount": 1, "frequency": "daily"}]})
    def test_json_and_chart(self):
        s = analyze(DEMO)
        self.assertEqual(len(to_json(s)["metrics"]), 4)
        self.assertEqual(grafico_svg(s), grafico_svg(s))
        self.assertIn("<svg", grafico_svg(s))
    def test_trilingual_page(self):
        for k in ['"en"', '"pt"', '"es"', 'data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage", "ara1258-lang"]:
            self.assertIn(k, PAGE)
        for k in ["title", "slogan", "demo_btn", "run_btn", "occurrences", "inflow", "outflow", "net", "hero"]:
            self.assertEqual(PAGE.count('"' + k + '":'), 3, k)
    def test_readmes(self):
        root = os.path.join(os.path.dirname(__file__), "..")
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(root, f), encoding="utf-8") as fh:
                t = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif", "assets/print.png", "assets/grafico.svg"]:
                self.assertIn(link, t)

if __name__ == "__main__":
    unittest.main()
