import tempfile
import unittest
from pathlib import Path
from tools.demo import fixture, stage


class Pipeline(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.src = Path(tmp.name)/"tone.wav"
        self.out = Path(tmp.name)/"review"
        self.row = fixture(self.src)

    def test_synthetic_analysis(self):
        stage(self.row, self.src, self.out, demo=True)
        self.assertIn("1.00 s", (self.out/"spectrum.svg").read_text())
        self.assertTrue((self.out/"clip.wav").exists())

    def test_no_consent(self):
        del self.row["status"]
        with self.assertRaisesRegex(ValueError, "未授权"):
            stage(self.row, self.src, self.out)
        self.assertFalse(self.out.exists())

    def test_not_cat(self):
        with self.assertRaises(ValueError):
            stage(self.row, self.src, self.out)
        self.assertFalse(self.out.exists())

    def test_wrong_rate(self):
        self.row["sample_rate"] = 44100
        with self.assertRaises(ValueError):
            stage(self.row, self.src, self.out, demo=True)
