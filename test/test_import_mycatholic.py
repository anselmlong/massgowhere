"""python3 -m unittest discover test"""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
from fetch_mycatholic import fetch_all  # noqa: E402
from import_mycatholic import parish_ids, pick_records  # noqa: E402


def doc(code, updated, masses):
    entry = {"mapValue": {"fields": {"action": {"stringValue": "weekly"}, "type": {"stringValue": "Mass"}}}}
    return {"name": f"x/config/{code}", "updateTime": updated,
            "fields": {"schedule": {"arrayValue": {"values": [entry] * masses}}}}


def pick(*docs):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        got = pick_records(docs)
    return {pid: d["name"].rsplit("/", 1)[1] for pid, d in got.items()}, out.getvalue()


class PickRecords(unittest.TestCase):
    def test_newer_short_code_beats_the_frozen_old_one(self):
        self.assertEqual(pick(doc("stignatius", "2026-12-02", 20), doc("csi", "2026-12-20", 20))[0], {23: "csi"})

    def test_full_name_counts_as_the_same_parish(self):
        self.assertEqual(pick(doc("stanne", "2026-10-21", 20), doc("st anne's church", "2026-12-21", 18))[0],
                         {18: "st anne's church"})

    def test_newer_stub_does_not_wipe_the_week(self):
        got, out = pick(doc("novena", "2026-10-15", 30), doc("nov", "2026-12-16", 0))
        self.assertEqual(got, {17: "novena"})
        self.assertIn("'nov'", out)

    def test_old_code_alone_still_works(self):
        self.assertEqual(pick(doc("sacredheart", "2026-11-16", 9))[0], {16: "sacredheart"})

    def test_unknown_code_is_skipped_with_a_warning(self):
        got, out = pick(doc("zzz", "2026-12-20", 9))
        self.assertEqual(got, {})
        self.assertIn("'zzz'", out)


class ParishIds(unittest.TestCase):
    def test_ignores_files_that_are_not_a_parish(self):
        with tempfile.TemporaryDirectory() as d:
            for name, body in (("18.json", {"id": 18, "name": "St Anne's Church"}), ("_report.json", {"name": "report"})):
                with open(os.path.join(d, name), "w") as f:
                    json.dump(body, f)
            ids = parish_ids(d)
        self.assertEqual(ids["st anne's church"], 18)
        self.assertNotIn("report", ids)


class FetchAll(unittest.TestCase):
    def test_follows_every_page(self):
        pages = iter([{"documents": [1, 2], "nextPageToken": "a/b"}, {"documents": [3]}])
        urls = []
        got = fetch_all("http://x", "k", lambda u: (urls.append(u), next(pages))[1])
        self.assertEqual(got, {"documents": [1, 2, 3]})
        self.assertIn("pageToken=a%2Fb", urls[1])


if __name__ == "__main__":
    unittest.main()
