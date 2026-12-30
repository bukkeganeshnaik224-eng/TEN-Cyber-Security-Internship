import hashlib
import tempfile
import unittest
from pathlib import Path

from crypto_tools import sha256_file, verify_sha256, md5_hash_text, recover_md5_from_dictionary


class CryptoToolsTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.file_path = Path(self.temp_dir.name) / "sample.txt"
        self.file_path.write_text("Hello Ganesh! Day 3 cryptography lab.", encoding="utf-8")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_sha256_generation(self):
        expected = hashlib.sha256(self.file_path.read_bytes()).hexdigest()
        self.assertEqual(sha256_file(self.file_path), expected)

    def test_sha256_valid_checksum(self):
        expected = hashlib.sha256(self.file_path.read_bytes()).hexdigest()
        self.assertTrue(verify_sha256(self.file_path, expected))

    def test_sha256_wrong_checksum(self):
        self.assertFalse(verify_sha256(self.file_path, "0" * 64))

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            sha256_file(self.file_path.parent / "missing.txt")

    def test_invalid_checksum_format(self):
        with self.assertRaises(ValueError):
            verify_sha256(self.file_path, "not-a-checksum")

    def test_md5_generation(self):
        self.assertEqual(md5_hash_text("hello123"), hashlib.md5(b"hello123").hexdigest())

    def test_md5_dictionary_match(self):
        target = md5_hash_text("hello123")
        self.assertEqual(recover_md5_from_dictionary(target, ["admin", "hello123", "welcome"]), "hello123")

    def test_md5_dictionary_no_match(self):
        target = md5_hash_text("not-in-list")
        self.assertIsNone(recover_md5_from_dictionary(target, ["admin", "guest"]))

    def test_invalid_md5_format(self):
        with self.assertRaises(ValueError):
            recover_md5_from_dictionary("bad-hash", ["hello"])


if __name__ == "__main__":
    unittest.main()
