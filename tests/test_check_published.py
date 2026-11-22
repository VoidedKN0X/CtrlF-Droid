"""Unit tests for scripts/check_published.py: a 404 for the live index only counts as
"nothing published yet" when the run was started as a first publish.

    python -m unittest discover -s tests
"""
import io
import json
import os
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import check_published  # noqa: E402

URL = "https://example.test/repo/index-v1.json"


def not_found(*_args, **_kwargs):
    raise urllib.error.HTTPError(URL, 404, "Not Found", {}, io.BytesIO(b""))


class FetchTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.out = Path(self.dir.name) / "published.json"
        # No waiting between attempts in tests.
        self.sleep = mock.patch.object(check_published.time, "sleep", lambda _s: None)
        self.sleep.start()

    def tearDown(self):
        self.sleep.stop()
        self.dir.cleanup()

    def test_404_stops_the_run_by_default(self):
        with mock.patch.dict(os.environ, {"ALLOW_FIRST_PUBLISH": ""}), \
                mock.patch.object(check_published.urllib.request, "urlopen", not_found):
            with self.assertRaises(SystemExit) as stop:
                check_published.fetch(str(self.out), URL)
        self.assertNotEqual(stop.exception.code, 0)
        self.assertFalse(self.out.exists())

    def test_404_is_a_first_publish_only_when_allowed(self):
        with mock.patch.dict(os.environ, {"ALLOW_FIRST_PUBLISH": "1"}), \
                mock.patch.object(check_published.urllib.request, "urlopen", not_found):
            check_published.fetch(str(self.out), URL)
        self.assertEqual(json.loads(self.out.read_text()), check_published.NOTHING_PUBLISHED)

    def test_other_values_do_not_allow_it(self):
        for value in ("true", "0", "yes", " 1"):
            with mock.patch.dict(os.environ, {"ALLOW_FIRST_PUBLISH": value}):
                self.assertFalse(check_published.first_publish_allowed(), value)

    def test_server_errors_still_stop_the_run_when_allowed(self):
        def broken(*_args, **_kwargs):
            raise urllib.error.HTTPError(URL, 503, "Unavailable", {}, io.BytesIO(b""))

        with mock.patch.dict(os.environ, {"ALLOW_FIRST_PUBLISH": "1"}), \
                mock.patch.object(check_published.urllib.request, "urlopen", broken):
            with self.assertRaises(SystemExit):
                check_published.fetch(str(self.out), URL)


if __name__ == "__main__":
    unittest.main()
