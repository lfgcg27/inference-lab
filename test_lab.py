import json
from pathlib import Path
import sqlite3
import tempfile
import unittest

from lab import BASE, compare, decode, evaluate, load_study, orders


class Pilot(unittest.TestCase):
    def setUp(self):
        self.groups, self.expected, self.digest = load_study()
        self.target = {"O01": ["R17", 4, 1200, "aceptar"]}

    def test_reference_join(self):
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        total = db.execute("""
            WITH ventas(id, importe) AS (VALUES(1,8),(2,8),(3,12)),
                 etiquetas(id) AS (VALUES(1),(1),(3),(3),(3))
            SELECT SUM(importe) FROM ventas LEFT JOIN etiquetas USING(id)
        """).fetchone()[0]
        self.assertEqual(total, self.expected["D04"])

    def test_archived_runs_and_ties(self):
        result = evaluate(sorted((BASE / "runs").glob("[AB].json")))
        self.assertEqual(result["series"]["A"]["tareas"]["datos"]["diferencias"], ["D04"])
        self.assertEqual(result["mejor_muestra"]["pedidos"], ["A", "B"])
        self.assertEqual(result["regla"]["correctas"], 5)
        for row in result["series"].values():
            self.assertEqual(row["pedidos"]["campos"], [18, 18, 18])
            self.assertEqual(row["pedidos"]["correctas"], 10)
            self.assertEqual(row["pedidos"]["revisiones"], 8)
            self.assertIsNone(row["coste_usd"])

    def test_duplicate_keys(self):
        with self.assertRaises(ValueError):
            decode('{"R01":"Eva","R01":"Leo"}')

    def test_missing_case_stops_comparison(self):
        with self.assertRaises(ValueError):
            compare(self.groups, self.expected, {"x": {"R01": "Eva"}})

    def test_bad_prompt_or_measurement(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "run.json"
            for digest, cost in [("changed", 1), (self.digest, -1)]:
                data = dict(nombre="x", prompt_sha256=digest, respuestas=self.expected,
                            coste_usd=cost)
                path.write_text(json.dumps(data), encoding="utf-8")
                with self.assertRaises(ValueError):
                    evaluate([path])

    def test_abstention_has_undefined_risk(self):
        row = orders({"O01": ["R17", 4, 1200, "revisar"]}, self.target)
        self.assertIsNone(row["riesgo"])
        self.assertEqual(row["evitables"], 1)

    def test_bad_format_including_boolean_routes_to_review(self):
        for value in (None, {}, ["R17", True, 1200, "aceptar"], "aceptar"):
            row = orders({"O01": value}, self.target)
            self.assertEqual((row["invalidas"], row["revisiones"]), (1, 1))

    def test_incomplete_approval_as_reference_or_prediction(self):
        for i in range(3):
            missing = self.target["O01"].copy()
            missing[i] = None
            with self.subTest(field=i):
                with self.assertRaisesRegex(ValueError, "aceptación incompleta"):
                    orders({"O01": missing}, {"O01": missing})
                self.assertEqual(orders({"O01": missing}, self.target)["criticas"], 1)
                review = [*missing[:3], "revisar"]
                self.assertEqual(orders({"O01": missing}, {"O01": review})["criticas"], 1)

    def test_wrong_approval(self):
        row = orders({"O01": ["R17", 3, 1200, "aceptar"]}, self.target)
        self.assertEqual(row["criticas"], 1)
        self.assertEqual(row["riesgo"], 1)

    def test_invented_price_disqualifies_configuration(self):
        answers = dict(self.expected, O03=["R17", 4, 1200, "aceptar"])
        data = dict(nombre="test", respuestas=answers, prompt_sha256=self.digest)
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "run.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            self.assertEqual(evaluate([path])["mejor_muestra"]["pedidos"], ["Regla"])


if __name__ == "__main__":
    unittest.main()
