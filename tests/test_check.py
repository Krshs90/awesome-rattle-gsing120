import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from check import check

GOOD = """# Awesome Rattle

## Official
- [Rattle](https://github.com/anthropics/rattle) - The language.

## Tools
- [rattle-kit](https://github.com/gsing120/rattle-kit) - Scaffold.

## Learn
- [Brief](https://github.com/gsing120/rattle-kit#how) - Brief.

## Contract templates
- [Parser](https://example.com/parser.md) - Template.

## Community
Nothing yet.
"""


class TestCheck(unittest.TestCase):
    def test_good_list_passes(self):
        findings, count = check(GOOD)
        self.assertEqual(findings, [])
        self.assertEqual(count, 4)

    def test_duplicate_url_flagged(self):
        findings, _ = check(GOOD + "- [Again](https://github.com/anthropics/rattle) - Dup.\n")
        self.assertTrue(any("duplicate URL" in f for f in findings))

    def test_fragment_is_not_duplicate(self):
        findings, _ = check(GOOD)
        self.assertFalse(any("duplicate" in f for f in findings))

    def test_malformed_entry_flagged(self):
        findings, _ = check(GOOD.replace("- [Rattle](https://github.com/anthropics/rattle) - The language.",
                                         "- Rattle https://github.com/anthropics/rattle"))
        self.assertTrue(any("malformed" in f for f in findings))

    def test_missing_period_flagged(self):
        findings, _ = check(GOOD.replace("The language.", "The language"))
        self.assertTrue(any("period" in f for f in findings))

    def test_missing_category_flagged(self):
        findings, _ = check(GOOD.replace("## Community", "## People"))
        self.assertTrue(any("missing category: Community" in f for f in findings))

    def test_real_readme_passes(self):
        path = os.path.join(os.path.dirname(__file__), "..", "README.md")
        with open(path, encoding="utf-8") as f:
            findings, count = check(f.read())
        self.assertEqual(findings, [])
        self.assertGreaterEqual(count, 15)


if __name__ == "__main__":
    unittest.main()
