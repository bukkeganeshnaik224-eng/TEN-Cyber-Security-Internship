import hashlib
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from md5_demo import md5_hex

class Md5DemoTests(unittest.TestCase):
    def test_known_demo_value(self):
        self.assertEqual(md5_hex("library-demo"), hashlib.md5(b"library-demo").hexdigest())

    def test_empty_input_function(self):
        self.assertEqual(md5_hex(""), hashlib.md5(b"").hexdigest())

    def test_unicode_input(self):
        self.assertEqual(len(md5_hex("పుస్తకం")), 32)

if __name__ == "__main__":
    unittest.main()
