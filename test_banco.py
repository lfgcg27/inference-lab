"""Regression tests for the paired benchmark, independent of the private holdout."""

import json
from pathlib import Path
import tempfile
import unittest

from banco import DEV, fingerprint, forms, load_bank, read_run, score
from lab import decode


class BankTests(unittest.TestCase):
    def setUp(self):
        self.bank = load_bank()
        self.groups, self.expected, self.pairs = self.bank
        self.prompts = forms(self.groups, self.pairs)

    def test_complementary_forms(self):
        sets = []
        for prompt in self.prompts.values():
            tasks = decode(prompt.split("\n\n", 1)[1])
            self.assertEqual([len(g) for g in tasks.values()], [6, 6, 6])
            ids = {k for group in tasks.values() for k in group}
            for pair in self.pairs.values():
                self.assertEqual(len(ids.intersection(pair)), 1)
            sets.append(ids)
        self.assertFalse(sets[0] & sets[1])
        self.assertEqual(sets[0] | sets[1], set(self.expected))

    def test_archived_runs_match_questionnaire(self):
        for profile in ("ligero", "equilibrado"):
            data = read_run(DEV / profile, self.prompts)
            self.assertEqual(set(data), set(self.expected))

    def test_one_error_breaks_one_pair(self):
        run = dict(self.expected, R11=True)
        stats = score(self.bank, {"x": run})["x"]["tareas"]["razonamiento"]
        self.assertEqual((stats["aciertos"], stats["pares_completos"]), (11, 5))

    def test_two_errors_in_one_pair(self):
        run = dict(self.expected, R11="70", R19=0)
        stats = score(self.bank, {"x": run})["x"]["tareas"]["razonamiento"]
        self.assertEqual((stats["aciertos"], stats["pares_completos"]), (10, 5))

    def test_rejects_mixed_forms_and_prompt_change(self):
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            for form in self.prompts:
                (folder / f"{form}.json").write_text(json.dumps(self.expected))
            for digest in ("wrong", fingerprint(self.prompts)):
                (folder / "ficha.json").write_text(json.dumps({"cuestionario": digest}))
                with self.assertRaises(ValueError):
                    read_run(folder, self.prompts)

    def test_nonstandard_json_rejected(self):
        for token in ("NaN", "Infinity", "-Infinity"):
            with self.assertRaises(ValueError):
                decode(token)

    def test_final_scoring_with_synthetic_cases_only(self):
        groups = {"python": {"P": "Prueba"}, "pedidos": {"O": "Consulta"}}
        target = {"P": 0, "O": [None, None, None, "revisar"]}
        self.assertEqual(set(forms(groups, {})), {"F"})
        result = score((groups, target, {}), {"x": target})
        self.assertEqual(result["x"]["pedidos"]["revisiones"], 1)
        self.assertEqual(result["Regla"]["pedidos"]["revisiones"], 1)
        self.assertNotIn("pares", result["x"]["tareas"]["python"])


if __name__ == "__main__":
    unittest.main()
