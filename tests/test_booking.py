"""Checks the important parts of the booking page. Run: python3 -m unittest discover tests"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOME = (ROOT / "index.html").read_text()


class BookingPage(unittest.TestCase):
    def test_one_headline(self):
        self.assertEqual(len(re.findall(r"<h1>[^<]+</h1>", HOME)), 1)

    def test_button_opens_confirmation(self):
        link = re.search(r'class="button" href="([^"]+)"', HOME)
        self.assertIsNotNone(link)
        self.assertEqual(link.group(1), "thanks.html")
        self.assertTrue((ROOT / link.group(1)).is_file())

    def test_no_conflict_markers(self):
        self.assertNotRegex(HOME, r"(?m)^(<{7}|={7}|>{7})")


if __name__ == "__main__":
    unittest.main()
