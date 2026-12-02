import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import invoice_ocr as m
class T(unittest.TestCase):
    def test_parse(self):
        got = m.parse("""vendor: sample-vendor
number: sample-number
date: sample-date
total: sample-total""")
        self.assertEqual(got["vendor"], "sample-vendor")
        self.assertEqual(len(got), 4)
    def test_missing(self):
        with self.assertRaises(ValueError):
            m.parse("vendor: only")
    def test_blank_value(self):
        with self.assertRaises(ValueError):
            m.parse("vendor: ")
