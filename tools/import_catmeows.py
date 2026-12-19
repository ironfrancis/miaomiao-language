"""Rebuild the noncommercial CatMeows selection from the pinned Zenodo ZIP."""
import csv
import hashlib
import sys
import wave
import zipfile
from pathlib import Path

ARCHIVE = "214000280e6ef33b10e39ef063ccc1f2f83d789ab57f2a5d111da63b06f659ae"
CONTEXTS = {"B": "brushing", "F": "waiting_for_food"}


def export(source, target):
    if hashlib.sha256(source.read_bytes()).hexdigest() != ARCHIVE:
        raise ValueError("Unexpected CatMeows archive")
    target.mkdir(parents=True, exist_ok=True)
    exclusions = Path(__file__).resolve().parents[1] / "research/catmeows/excluded.txt"
    excluded = set(exclusions.read_text().splitlines())
    rows = []
    hashes = set()
    with zipfile.ZipFile(source) as archive:
        for name in sorted(archive.namelist()):
            if not name.startswith(("dataset/B_", "dataset/F_")) or not name.endswith(".wav"):
                continue
            context, cat, _, _, _, take = Path(name).stem.split("_")
            with archive.open(name) as stream, wave.open(stream) as audio:
                if audio.getparams()[:3] != (1, 2, 8000):
                    raise ValueError(name)
                frames = audio.getnframes()
                pcm = audio.readframes(frames)
            digest = hashlib.sha256(pcm).hexdigest()
            if len(pcm) != frames * 2 or not any(pcm) or digest in hashes:
                raise ValueError(name)
            hashes.add(digest)
            dest = target / CONTEXTS[context] / f"{cat}-{take}.wav"
            if dest.relative_to(target).as_posix() in excluded:
                continue
            dest.parent.mkdir(exist_ok=True)
            with dest.open("xb") as stream, wave.open(stream, "wb") as audio:
                audio.setparams((1, 2, 8000, 0, "NONE", ""))
                audio.writeframes(pcm)
            rows.append([dest.relative_to(target), cat, CONTEXTS[context], take[0],
                         frames, frames / 8000, name, digest, "CC BY-NC 4.0"])
    with (target / "index.csv").open("x", newline="", encoding="utf8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow("file cat_id context session frames seconds source_path pcm_sha256 license".split())
        writer.writerows(rows)
    print(len(rows), "recordings")


if __name__ == "__main__":
    export(*map(Path, sys.argv[1:]))
