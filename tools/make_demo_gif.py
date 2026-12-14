"""Render assets/demo.gif: an illustrative chat with the Nom agent.

Run: python tools/make_demo_gif.py  (needs Pillow; uses Windows Segoe UI fonts)
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 720, 520
BG = (14, 22, 33)
HEADER = (23, 33, 43)
OUT_BUBBLE = (43, 82, 120)
IN_BUBBLE = (24, 37, 51)
TEXT = (245, 245, 245)
MUTED = (125, 140, 155)
ACCENT = (106, 178, 242)
FONTS = Path("C:/Windows/Fonts")
ROOT = Path(__file__).resolve().parent.parent

f_text = ImageFont.truetype(str(FONTS / "segoeui.ttf"), 19)
f_bold = ImageFont.truetype(str(FONTS / "segoeuib.ttf"), 19)
f_small = ImageFont.truetype(str(FONTS / "segoeuii.ttf"), 16)
f_head = ImageFont.truetype(str(FONTS / "segoeuib.ttf"), 21)
f_emoji = ImageFont.truetype(str(FONTS / "seguiemj.ttf"), 20)

QUESTION = "Nom, find 3 cheapest flights Tashkent → Dubai for next Friday"
ANSWER = [
    ("Found 3 options for Fri, Dec 25:", f_bold),
    ("1. 07:40 → 10:35 · direct · $214", f_text),
    ("2. 12:15 → 15:05 · direct · $238", f_text),
    ("3. 21:30 → 00:20 · direct · $251", f_text),
    ("Saved to vault: travel/dubai-flights.md", f_text),
    ("— ассистент Alex", f_small),
]
EXAMPLE_NOTE = "illustrative example"


def emoji(img: Image.Image, xy: tuple[int, int], ch: str) -> None:
    ImageDraw.Draw(img).text(xy, ch, font=f_emoji, embedded_color=True)


def base() -> Image.Image:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 64], fill=HEADER)
    d.ellipse([18, 12, 58, 52], fill=ACCENT)
    emoji(img, (27, 20), "🔖")
    d.text((72, 10), "Saved Messages", font=f_head, fill=TEXT)
    d.text((72, 37), "Nom · your AI agent", font=f_small, fill=MUTED)
    d.text((W - 170, 40), EXAMPLE_NOTE, font=f_small, fill=MUTED)
    return img


def wrap(text: str, font: ImageFont.FreeTypeFont, width: int) -> list[str]:
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if font.getlength(trial) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def question_bubble(img: Image.Image, text: str, reaction: str | None) -> int:
    d = ImageDraw.Draw(img)
    lines = wrap(text, f_text, 420) or [""]
    bw = max(f_text.getlength(l) for l in lines) + 36
    bh = len(lines) * 27 + 24 + (34 if reaction else 0)
    x1, y1 = W - 24, 90
    x0 = x1 - max(bw, 120)
    d.rounded_rectangle([x0, y1, x1, y1 + bh], 16, fill=OUT_BUBBLE)
    for i, l in enumerate(lines):
        d.text((x0 + 18, y1 + 12 + i * 27), l, font=f_text, fill=TEXT)
    if reaction:
        ry = y1 + bh - 38
        d.rounded_rectangle([x0 + 14, ry, x0 + 62, ry + 30], 15, fill=(70, 115, 160))
        emoji(img, (x0 + 26, ry + 2), reaction)
    return y1 + bh


def answer_bubble(img: Image.Image, top: int, n_lines: int) -> None:
    d = ImageDraw.Draw(img)
    shown = ANSWER[:n_lines]
    bw = max(f.getlength(t) for t, f in ANSWER) + 36
    bh = len(shown) * 29 + 22
    x0, y0 = 24, top + 22
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 16, fill=IN_BUBBLE)
    for i, (t, f) in enumerate(shown):
        d.text((x0 + 18, y0 + 11 + i * 29), t, font=f, fill=MUTED if f is f_small else TEXT)


def typing_dots(img: Image.Image, top: int, phase: int) -> None:
    d = ImageDraw.Draw(img)
    x0, y0 = 24, top + 22
    d.rounded_rectangle([x0, y0, x0 + 86, y0 + 40], 16, fill=IN_BUBBLE)
    for i in range(3):
        c = TEXT if i == phase % 3 else MUTED
        d.ellipse([x0 + 20 + i * 18, y0 + 15, x0 + 30 + i * 18, y0 + 25], fill=c)


def main() -> None:
    frames: list[Image.Image] = []
    durations: list[int] = []

    def add(img: Image.Image, ms: int) -> None:
        frames.append(img)
        durations.append(ms)

    add(base(), 700)
    for i in range(4, len(QUESTION) + 1, 4):
        img = base()
        question_bubble(img, QUESTION[:i], None)
        add(img, 70)
    img = base()
    question_bubble(img, QUESTION, None)
    add(img, 600)
    for phase in range(6):
        img = base()
        bottom = question_bubble(img, QUESTION, "👀")
        typing_dots(img, bottom, phase)
        add(img, 300)
    for n in range(1, len(ANSWER) + 1):
        img = base()
        bottom = question_bubble(img, QUESTION, "👀")
        answer_bubble(img, bottom, n)
        add(img, 350)
    img = base()
    bottom = question_bubble(img, QUESTION, "👌")
    answer_bubble(img, bottom, len(ANSWER))
    add(img, 3500)

    out = ROOT / "assets" / "demo.gif"
    out.parent.mkdir(exist_ok=True)
    pal = [f.convert("P", palette=Image.Palette.ADAPTIVE, colors=128) for f in frames]
    pal[0].save(out, save_all=True, append_images=pal[1:], duration=durations, loop=0, optimize=True)
    print(out, out.stat().st_size // 1024, "KB,", len(frames), "frames")


if __name__ == "__main__":
    main()
