import json
from pathlib import Path
import unittest

from ad_review.__main__ import assess


class DirectoryPolicyTests(unittest.TestCase):
    def test_baseline_separates_missing_from_weak_evidence(self):
        result = assess(json.loads(Path("lab/baseline.json").read_text()))
        self.assertEqual([row["status"] for row in result],
                         ["review", "review", "insufficient_evidence", "review"])

    def test_hardened_configuration_meets_all_four_lab_rules(self):
        result = assess(json.loads(Path("lab/hardened.json").read_text()))
        self.assertTrue(all(row["status"] == "meets_lab_baseline" for row in result))

    def test_rejects_out_of_scope_and_malformed_values(self):
        for item in [{"environment":"production","policies":{}},
                     {"environment":"isolated-lab","policies":{"ldap_signing":[]}},
                     {"environment":"isolated-lab","policies":{"unrelated":"enabled"}}]:
            with self.assertRaises(ValueError):
                assess(item)
