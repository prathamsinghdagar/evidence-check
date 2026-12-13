import hashlib
import tempfile
import unittest
from pathlib import Path

from evidence_check import sha256_file, verify_file


class EvidenceCheckTests(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.file = Path(self.temp.name) / "sample.txt"
        self.file.write_bytes(b"hello world")
        self.expected = hashlib.sha256(
            b"hello world"
        ).hexdigest()

    def test_hash(self):
        self.assertEqual(
            sha256_file(self.file), self.expected
        )

    def test_correct_checksum(self):
        self.assertTrue(
            verify_file(self.file, self.expected)
        )

    def test_wrong_checksum(self):
        self.assertFalse(
            verify_file(self.file, "0" * 64)
        )

    def test_modified_file(self):
        self.file.write_bytes(b"changed")
        self.assertFalse(
            verify_file(self.file, self.expected)
        )

    def test_empty_file(self):
        self.file.write_bytes(b"")
        self.assertEqual(
            sha256_file(self.file),
            hashlib.sha256(b"").hexdigest()
        )

    def test_invalid_checksum(self):
        with self.assertRaises(ValueError):
            verify_file(self.file, "invalid")

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            sha256_file(self.file.parent / "missing.txt")


if __name__ == "__main__":
    unittest.main()
