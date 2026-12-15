import unittest, json
from pathlib import Path
from app import run


class ProjectTests(unittest.TestCase):
    def test_examples(self):
        cases = json.loads(Path("sample.json").read_text(encoding="utf8"))
        expected = ["Eligible","Blocked","Blocked","Blocked","Blocked","Blocked"]
        self.assertEqual(len(cases), len(expected))
        for item, status in zip(cases, expected):
            with self.subTest(item=item):
                self.assertEqual(run(item)["status"], status)
