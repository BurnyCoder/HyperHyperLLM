"""Reproduce the seed-zero and staged evidence reel from the public study alone.

The moving border guides reading. Points and intervals retain their measured
positions throughout each chapter. Only these early experiments enter the cache.
"""
import hashlib
import json
import math
import shutil
import subprocess
from functools import lru_cache
from pathlib import Path
from tempfile import TemporaryDirectory

from matplotlib import get_data_path
from PIL import Image, ImageColor, ImageDraw, ImageFont

W, H = 1040, 644
INK, MUTED, RULE = "#122143", "#475d70", "#cfd9e4"
TEAL, PURPLE, ORANGE = "#007269", "#6548ad", "#bd4626"
MINT, PEACH, SKY = "#8fe9db", "#ffa47d", "#cad7f6"
PAPER, WHITE = "#f4f6fa", "#ffffff"
THRESHOLD = .05  # reports/preregistration.md, maximum relative perplexity increase.
SOURCES = ("02", "06", "10")


def _evidence(study):
    """Avoid accidentally replacing the pilot comparison with the later pooled estimate."""
    scores = {r["id"]: r["eval"]["nll"] for r in study["runs"]
              if r["id"] in ("01", "02", "03", "04") and "eval" in r}
    grids = study.get("assignments", {})
    preservation = study.get("preservation", {})
    if (len(scores) != 4 or not all(k in preservation for k in SOURCES)
            or not all(grids.get(k) for k in ("inner", "outer"))):
        return None
    return scores, [grids["inner"], grids["outer"]], [preservation[k] for k in SOURCES]


@lru_cache(maxsize=48)
def _font(size, bold):
    # Matplotlib bundles the same fonts on the reporting host and fresh clones.
    face = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(str(Path(get_data_path()) / "fonts" / "ttf" / face), 2 * size)


class _Slide:
    """Lay out in screen pixels and draw at double resolution for clean diagonal edges."""
    def __init__(self, chapter, title, caption, context):
        self.image = Image.new("RGB", (2 * W, 2 * H), INK)
        self.draw = ImageDraw.Draw(self.image)
        self.active = []
        self.box(0, 70, W, 541, PAPER)
        for y, color in [(39, PEACH), (30, MINT)]:
            self.draw.polygon([(76, 2*y), (110, 2*y-17), (144, 2*y), (110, 2*y+17)], color)
        self.text(87, 35, "HyperHyperLLM", 24, WHITE, True)
        self.text(350, 35, "TinyStories", 19, SKY, True)
        self.text(1000, 35, f"0{chapter + 1} / 03    {context}", 18, MINT, True, "r")
        self.text(40, 116, title, 36, INK, True, width=960)
        self.text(40, 158, caption, 21, MUTED, width=960)
        self.box(32, 194, 1008, 519, WHITE, 18)

    def text(self, x, y, value, size=20, color=INK, bold=False, align="l", width=None):
        # Fit dynamic scores without clipping text in a neighboring column.
        face = _font(size, bold)
        if width and face.getlength(value) > 2 * width:
            face = _font(int(size * 2 * width / face.getlength(value)), bold)
        self.draw.text((2*x, 2*y), value, fill=color, font=face, anchor=align+"m")

    def box(self, x, y, end, bottom, color, radius=0):
        self.draw.rounded_rectangle((2*x, 2*y, 2*end, 2*bottom), radius=2*radius, fill=color)

    def line(self, x, y, end, bottom, color=RULE, width=1):
        self.draw.line((2*x, 2*y, 2*end, 2*bottom), color, width=2*width)

    def axis(self, x0, x1, lo, hi, ticks, fmt):
        """A dot plot can use a restricted range. Every tick uses the same linear map."""
        def pos(value):
            return x0 + (x1 - x0) * (value - lo) / (hi - lo)
        for value in ticks:
            x = pos(value)
            self.line(x, 247, x, 485)
            self.text(x, 225, fmt(value), 18, MUTED, align="m")
        return pos

    def point(self, x, y, color, radius=8):
        self.box(x-radius, y-radius, x+radius, y+radius, color, radius)

    def estimate(self, axis, y, row, color):
        """Separate the mark and whisker so thin paired intervals remain visible."""
        left, right = axis(row["low"]), axis(row["high"])
        self.line(left, y+14, right, y+14, color, 3)
        for x in (left, right):
            self.line(x, y+10, x, y+18, color, 2)
        self.point(axis(row["delta"]), y-2, color)

    def finish(self, result, note):
        self.text(40, 575, result, 26, MINT, True, width=960)
        self.text(40, 613, note, 18, SKY, width=960)
        return self.image.resize((W, H), Image.Resampling.LANCZOS), self.active


def _prompt(scores, focus):
    """Compare run 01 against one baseline at a time, retaining all four coordinates."""
    slide = _Slide(0, "Does a second generator lower loss?",
                   "Prompt conditioning   /   Held-out NLL in nats per token   /   Lower is better",
                   "SEED 0")
    models = [("01", "Two generators", TEAL), ("04", "One generator", PURPLE),
              ("02", "Direct decoder", MUTED), ("03", "Matched direct", MUTED)]
    y = 273 + 63 * (focus + 1)
    slide.box(46, y-27, 994, y+27, "#f1edfc", 9)
    lo = math.floor(min(scores.values()) * 20) / 20
    hi = max(lo + .05, math.ceil(max(scores.values()) * 20) / 20)
    x = slide.axis(359, 822, lo, hi, [lo + i*(hi-lo)/5 for i in range(6)], "{:.2f}".format)
    benchmark = models[focus+1][0]
    gap = scores["01"] - scores[benchmark]
    slide.active.append((x(scores[benchmark]), y, PURPLE))
    # A dotted projection connects the two-generator reading to the active comparison.
    for top in range(284, y-5, 9):
        slide.line(x(scores["01"]), top, x(scores["01"]), top+4, TEAL, 2)
    slide.line(x(scores[benchmark]), y, x(scores["01"]), y, PURPLE, 3)
    slide.line(x(scores["01"]), y-7, x(scores["01"]), y+7, TEAL, 3)
    slide.text(60, 225, "RUN", 16, MUTED, True)
    slide.text(969, 225, "NLL", 16, MUTED, True, "r")
    for j, (rid, label, color) in enumerate(models):
        top = 273 + 63*j
        slide.text(62, top, rid, 19, MUTED)
        slide.text(118, top, label, 22, color, True)
        slide.point(x(scores[rid]), top, color, 10 if rid in ("01", benchmark) else 7)
        slide.text(969, top, f"{scores[rid]:.4f}", 24, color, True, "r")
    return slide.finish(
        f"Two generators vs. {models[focus+1][1].lower()}     {gap:+.4f} nats/token",
        "Positive means higher loss. The matched decoder starts from the same weights as run 01.")


def _codes(grids, focus):
    """Both code assignments use one common signed scale and one target per row."""
    slide = _Slide(1, "Does the initialization help?",
                   "Change in NLL vs. the other two starts   /   Nats per token   /   Negative is better",
                   "POST HOC")
    y = 295 + 72*focus
    slide.box(46, y-31, 994, y+31, "#edf6f5", 9)
    slide.text(65, 225, "TARGET", 16, MUTED, True)
    rows = [[grid["per_target"][t] for t in grid["targets"]] for grid in grids]
    limit = max(.1, math.ceil(10 * max(abs(r[k]) for col in rows for r in col for k in ("high", "low"))) / 10)
    for j, column in enumerate(rows):
        left = 183 + j*408
        slide.text(left+180, 224, ("Inner · match seed", "Outer · assign block 0")[j], 21, INK, True, "m")
        def pos(v):
            return left + 187 + 136*v/limit
        for t in (-limit, 0, limit):
            slide.text(pos(t), 254, f"{t:+g}" if t else "0", 16, MUTED, align="m")
            slide.line(pos(t), 270, pos(t), 474, RULE if t else MUTED)
        for i, row in enumerate(column):
            top = 295 + i*72
            d = row["delta"]
            color = TEAL if d < 0 else ORANGE
            slide.estimate(pos, top, row, color)
            if i == focus:
                slide.active.append((pos(d), top-2, color))
            slide.text(pos(0)+(15 if d < 0 else -15), top, f"{d:+.4f}", 22, color, True,
                       "l" if d < 0 else "r")
            if j == 0:
                slide.text(98, top, "ABC"[i], 26, INK, True, "m")
    slide.text(520, 494, "Whiskers show paired 95% story intervals.", 18, MUTED, align="m")
    a, b = [col[focus]["delta"] for col in rows]
    def direction(v):
        return "lower" if v < 0 else "higher" if v > 0 else "equal"
    return slide.finish(
        f"Target {'ABC'[focus]}    /    Seed match · {direction(a)} loss     /     Block 0 · {direction(b)} loss",
        "The inner code seed matches the decoder’s. The outer fit rotates blocks across three targets.")


def _preservation(rows, focus):
    """Compare relative perplexity increases with the original five-percent benchmark."""
    slide = _Slide(2, "Did reconstruction preserve predictions?",
                   "Perplexity increase vs. the original decoder   /   Two reconstruction stages",
                   "RUN 18")
    y = 291 + 82*focus
    slide.box(46, y-32, 994, y+32, "#fff1ea", 9)
    hi = max(.5, math.ceil(2 * max(r["high"] for r in rows)) / 2)
    lo = min(0, math.floor(2 * min(r["low"] for r in rows)) / 2)
    x = slide.axis(189, 690, lo, hi, range(math.ceil(lo), math.floor(hi)+1), "{:.0%}".format)
    slide.line(x(THRESHOLD), 245, x(THRESHOLD), 486, TEAL, 3)
    slide.text(63, 225, "TARGET", 16, MUTED, True)
    slide.text(847, 225, "CHANGE · 95% INTERVAL", 16, MUTED, True, "m")
    for i, row in enumerate(rows):
        top = 291 + 82*i
        color = ORANGE if row["low"] > THRESHOLD else TEAL if row["high"] <= THRESHOLD else MUTED
        slide.text(98, top, "ABC"[i], 26, INK, True, "m")
        slide.estimate(x, top, row, color)
        if i == focus:
            slide.active.append((x(row["delta"]), top-2, color))
        slide.text(847, top-10, f'{row["delta"]:+.1%}', 25, color, True, "m")
        slide.text(847, top+15, f'[{row["low"]:+.1%}, {row["high"]:+.1%}]', 18, MUTED, align="m")
    slide.text(x(THRESHOLD), 497, f"{THRESHOLD:+.0%} limit", 17, TEAL, True, "m")
    missed = sum(r["low"] > THRESHOLD for r in rows)
    return slide.finish(
        f"Target {'ABC'[focus]}    {rows[focus]['delta']:+.1%}     /     {missed} of {len(rows)} targets exceeded the {THRESHOLD:+.0%} limit",
        f"Preservation requires every paired 95% story interval to lie at or below {THRESHOLD:+.0%}.")


def _frames(evidence):
    """Cycle through comparisons. A progress rail shows elapsed time within the chapter."""
    for scene, data in zip((_prompt, _codes, _preservation), evidence, strict=True):
        for focus in range(3):
            image, active = scene(data, focus)
            # One palette per reading keeps stationary text stable between pulse frames.
            image = image.quantize(colors=192, method=Image.Quantize.FASTOCTREE,
                                   dither=Image.Dither.NONE)
            for step in range(1, 16):
                frame = image.copy()
                draw = ImageDraw.Draw(frame)
                draw.rectangle((0, 65, W, 69), "#334975")
                draw.rectangle((0, 65, W*(15*focus+step)/45, 69), MINT)
                # Pulse only the active point, never its position or the measured interval.
                if step <= 7:
                    radius = 10 + step
                    for x, y, color in active:
                        stroke = tuple(round(v + (246-v)*step/8) for v in ImageColor.getrgb(color))
                        draw.arc((x-radius, y-radius, x+radius, y+radius), 195, 345, fill=stroke, width=2)
                yield frame


def render(study, directory: Path):
    """Write both formats atomically after verification. No work on unrelated releases."""
    data = _evidence(study)
    if data is None:
        return False
    digest = hashlib.sha256(Path(__file__).read_text(encoding="utf-8").encode())
    digest.update(json.dumps(data, sort_keys=True, allow_nan=False).encode())
    key = digest.hexdigest()
    gif, movie = directory / "evidence.gif", directory / "evidence.mp4"
    if gif.is_file() and movie.is_file():
        with gif.open("rb") as f, movie.open("rb") as m:
            if key.encode() in f.read(2048) and key.encode() in m.read(65536):
                return True
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        from imageio_ffmpeg import get_ffmpeg_exe
        ffmpeg = get_ffmpeg_exe()
    directory.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory(dir=directory) as work:
        animation, video = Path(work)/gif.name, Path(work)/movie.name
        # https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html#gif
        frames = _frames(data)
        next(frames).save(animation, save_all=True, append_images=frames, duration=200,
                          loop=0, disposal=1, optimize=True, comment=key.encode())
        # Decode a single GIF loop for identical content. Use H.264 and web-friendly MP4.
        # https://ffmpeg.org/ffmpeg-formats.html#gif
        subprocess.run([ffmpeg, "-nostdin", "-loglevel", "error", "-ignore_loop", "1",
                        "-i", str(animation), "-an", "-vf", "fps=15", "-c:v", "libx264",
                        "-threads", "2", "-crf", "17", "-pix_fmt", "yuv420p",
                        "-metadata", f"comment={key}", "-movflags", "+faststart", str(video)],
                       check=True)
        animation.replace(gif)
        video.replace(movie)
    return True
