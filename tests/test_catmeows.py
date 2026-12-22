import csv
import hashlib
import unittest
import wave
from pathlib import Path


class ResearchAudio(unittest.TestCase):
    def test_index(self):
        root = Path(__file__).resolve().parents[1] / "research/catmeows"
        excluded = set((root / "excluded.txt").read_text().splitlines())
        with (root / "index.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        files = {p.relative_to(root).as_posix() for p in root.rglob("*.wav")}
        self.assertEqual(files, {r["file"] for r in rows})
        self.assertEqual(len(files), len(rows))
        self.assertFalse(files & excluded)
        for row in rows:
            self.assertEqual(row["license"], "CC BY-NC 4.0")
            with wave.open(str(root / row["file"])) as audio:
                self.assertEqual(audio.getparams()[:3], (1, 2, 8000))
                self.assertEqual(audio.getnframes(), int(row["frames"]))
                pcm = audio.readframes(audio.getnframes())
                self.assertEqual(hashlib.sha256(pcm).hexdigest(), row["pcm_sha256"])
