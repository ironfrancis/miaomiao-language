"""Stage one approved recording locally, or run a synthetic smoke test."""
import json
import math
import re
import struct
import sys
import wave
from pathlib import Path

FIELDS = set("cat_id recording_id kind context before behavior after guess changes status license sample_rate channels bits frames".split())


def fixture(path):
    with wave.open(str(path), "wb") as f:
        f.setparams((1, 2, 8000, 0, "NONE", ""))
        phase = 0
        for i in range(8000):
            phase += math.tau * (400 + 900 * math.sin(math.pi*i/8000)) / 8000
            f.writeframesraw(struct.pack("<h", int(14000 * math.sin(phase))))
    return dict(cat_id="test-cat", recording_id="test-tone", kind="synthetic",
                context="测试", before="生成", behavior="滑音", after="结束",
                guess="", changes="无", status="approved", license="test-only",
                sample_rate=8000, channels=1, bits=16, frames=8000)


def spectrum(samples, rate):
    n = 256
    window = [0.5 - 0.5*math.cos(math.tau*i/n) for i in range(n)]
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 224">',
           '<rect width="900" height="224" rx="12" fill="#182434"/>']
    for x in range(140):
        start = int(x*(len(samples)-math.ceil(n*rate/8000))/139)
        block = [samples[start+(i*rate)//8000] * window[i] for i in range(n)]
        for k in range(1, 65):
            coeff = 2*math.cos(math.tau*k/n)
            a = b = 0
            for value in block:
                a, b = value + coeff*a - b, a
            power = max(0, a*a+b*b-coeff*a*b)
            opacity = min(1, math.log10(1+power/1e7)/4)
            if opacity > .02:
                svg.append(f'<rect x="{44+x*6}" y="{10+(64-k)*3}" width="6" height="3" fill="#ffb454" opacity="{opacity:.2f}"/>')
    svg.append(f'<g fill="white" font-family="sans-serif" font-size="12"><text x="6" y="20">2 kHz</text><text x="6" y="201">0 Hz</text><text x="44" y="218">0 s</text><text x="830" y="218">{len(samples)/rate:.2f} s</text></g></svg>')
    return "\n".join(svg)


def stage(row, src, out, *, demo=False):
    if set(row) != FIELDS or row["status"] != "approved":
        raise ValueError("字段不完整或未授权")
    for key in FIELDS - {"sample_rate", "channels", "bits", "frames"}:
        if not isinstance(row[key], str) or (key != "guess" and not row[key].strip()):
            raise ValueError(key)
    if demo:
        if row["kind"] != "synthetic" or row["license"] != "test-only" or row["recording_id"] != "test-tone":
            raise ValueError("仅测试")
    elif (row["kind"] != "cat" or row["license"] != "CC BY 4.0"
          or not re.fullmatch("cat-[a-f0-9]{8}", row["cat_id"])
          or not re.fullmatch("rec-[a-f0-9]{8}", row["recording_id"])):
        raise ValueError("类型、许可或编号错误")
    with wave.open(str(src), "rb") as f:
        rate, count = f.getframerate(), f.getnframes()
        params = (rate, f.getnchannels(), f.getsampwidth()*8, count)
        if (params != tuple(row[k] for k in ("sample_rate", "channels", "bits", "frames"))
                or params[1:3] != (1, 16) or not 8000 <= rate <= 96000
                or not rate*(1 if demo else 2) <= count <= rate*30):
            raise ValueError("音频参数不符")
        raw = f.readframes(count)
    samples = struct.unpack(f"<{count}h", raw)
    plot = spectrum(samples, rate)
    out.mkdir(parents=True, exist_ok=False)
    with wave.open(str(out / "clip.wav"), "wb") as dest:
        dest.setparams((1, 2, rate, 0, "NONE", ""))
        dest.writeframes(raw)
    (out / "record.json").write_text(json.dumps(row, ensure_ascii=False, indent=2), encoding="utf8")
    (out / "spectrum.svg").write_text(plot, encoding="utf8")
    print(row["kind"], row["recording_id"], f"{count/rate:.3f} s", out)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        import tempfile
        import shutil
        root = Path("build")
        root.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=root) as tmp:
            tone = root / "tone.wav"
            stage(fixture(tone), tone, Path(tmp)/"test", demo=True)
            for name in ("record.json", "spectrum.svg"):
                shutil.copyfile(Path(tmp)/"test"/name, root/name)
            print("合成演示 → build/")
    else:
        record, audio, target = map(Path, sys.argv[1:])
        stage(json.loads(record.read_text(encoding="utf8")), audio, target)
