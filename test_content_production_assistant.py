import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import content_production_assistant as m
class ContentTests(unittest.TestCase):
    def test_a_post_names_the_audience_and_stays_short(self):
        result = m.draft({"topic": "Parking", "audience": "families", "point": "word " * 200}, "post")
        self.assertLessEqual(len(result["body"]), 280)
        self.assertIn("families", result["body"])
        self.assertEqual(result["calendar"], ["Day 1: Parking"])

    def test_unknown_channel_and_empty_brief_are_rejected(self):
        with self.assertRaises(ValueError):
            m.draft({"topic": "A", "audience": "B"}, "billboard")
        with self.assertRaises(ValueError):
            m.draft({"topic": "", "audience": "B"}, "article")
