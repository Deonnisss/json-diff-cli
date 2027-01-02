import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from jsondiff import diff, load_json


class DiffTests(unittest.TestCase):
    def test_equal(self):
        self.assertEqual(diff({"a": 1}, {"a": 1}), [])

    def test_nested_and_escape(self):
        self.assertEqual(diff({"a/b~": [1]}, {"a/b~": [2]}),
                         [{"op": "replace", "path": "/a~1b~0/0", "value": 2}])

    def test_types(self):
        self.assertEqual(diff(True, 1)[0]["op"], "replace")

    def test_array_removal(self):
        self.assertEqual([x["path"] for x in diff([1, 2, 3], [1])], ["/2", "/1"])

    def test_duplicate_and_invalid(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "data.json"
            for value in ['{"a":1,"a":2}', 'NaN', '1e999', 'Infinity']:
                p.write_text(value, encoding="utf8")
                with self.assertRaises(ValueError):
                    load_json(p)

    def test_add_and_remove_keys(self):
        self.assertEqual(diff({"a": 1}, {"b": 2}), [
            {"op": "remove", "path": "/a"},
            {"op": "add", "path": "/b", "value": 2},
        ])

    def test_root_replace(self):
        self.assertEqual(diff([], {}), [{"op": "replace", "path": "", "value": {}}])

    def test_array_append(self):
        self.assertEqual(diff([1], [1, 2]), [{"op": "add", "path": "/1", "value": 2}])

    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            p, q = Path(d) / "a.json", Path(d) / "b.json"
            p.write_text("1")
            q.write_text("2")
            run = subprocess.run([sys.executable, "-m", "jsondiff", str(p), str(q)],
                                 capture_output=True, text=True)
            self.assertEqual(run.returncode, 1)
            self.assertEqual(json.loads(run.stdout)[0]["value"], 2)


if __name__ == "__main__":
    unittest.main()
