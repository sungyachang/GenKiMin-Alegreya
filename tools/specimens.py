"""Typeset specimens directly from the release fonts with Pillow."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parents[1]
paper = "#faf8f0"
ink = "#172e32"
teal = "#196c65"
rust = "#984828"


def face(size, region="TW", style="Regular", suffix=""):
    base = "GenKiMinAlegreya" + region + suffix
    return ImageFont.truetype(
        str(root / "build" / "fonts" / base / f"{base}-{style}.ttf"), size
    )


def page(height):
    global im, d
    im = Image.new("RGB", (1400, height), paper)
    d = ImageDraw.Draw(im)


def line(x, y, text, size, color=ink, **args):
    font = face(size, **args)
    assert x + font.getlength(text) < 1395, text
    d.text((x, y), text, font=font, fill=color, anchor="ls")


def rule(y):
    d.line((68, y, 1330, y), fill="#c3cabc", width=2)


page(580)
line(
    68,
    70,
    "GENKIMIN   /   ALEGREYA                                      TRADITIONAL CHINESE    +    LATIN",
    28,
    teal,
)
rule(97)
line(66, 239, "雨後的書店", 118)
line(745, 232, "After the Rain", 85, rust, style="Italic")
line(70, 351, "午後三點，雨終於停了。巷弄裡的青石板還泛著微光。", 50)
line(70, 436, "窗邊的書架上，藏著一本深藍色的舊書。", 50)
line(70, 523, "“Some books find us at just the right time.”", 58, teal, style="Italic")
im.save(root / "docs" / "reading.png")
page(408)
for i, r in enumerate(("TW", "TC")):
    y = 152 + i * 184
    line(68, y, r, 60, teal, style="Bold")
    for j, c in enumerate("青清者直真令為龍"):
        line(238 + j * 140, y, c, 112, region=r)
rule(201)
im.save(root / "docs" / "forms.png")
page(656)
for i, (name, style, suffix) in enumerate(
    [
        ("Original", "Regular", ""),
        ("K05", "Regular", "-K05"),
        ("K10", "Regular", "-K10"),
        ("K15", "Regular", "-K15"),
        ("Medium", "Medium", ""),
    ]
):
    y = 98 + 124 * i
    line(68, y, name, 44, rust if i == 4 else teal, style="Bold")
    line(306, y, "午後三點，雨停了。  Chapter 3", 68, style=style, suffix=suffix)
    if i < 4:
        rule(y + 42)
im.save(root / "docs" / "weights.png")
page(582)
for col, suffix in enumerate(("", "-K05", "-K10", "-K15")):
    x = 306 + col * 267
    line(x, 70, suffix.lstrip("-") or "Original", 40, teal)
    for row, style in enumerate(("Regular", "Italic", "Bold", "BoldItalic")):
        y = 178 + row * 115
        if col == 0:
            line(68, y, "Bold Italic" if row == 3 else style, 40, teal)
            if row < 3:
                rule(y + 39)
        line(x, y, "雨後 Rain", 52, style=style, suffix=suffix)
im.save(root / "docs" / "styles.png")
page(800)
for i, (r, words) in enumerate([("TWVertical", "TW"), ("TCVertical", "TC")]):
    x = 65 + i * 675
    line(x, 76, words + "  /  Vertical", 43, teal)
    d.line((x, 103, x + 600, 103), fill="#c3cabc", width=2)
    for j, phrase in enumerate(
        [
            "「海風來了！」她說。",
            "遠方的燈塔——亮了。",
            "潮水退去，沙灘上",
            "留下《海邊的信》。",
            "書名是 Sea Letters。",
            "一九二六年，晴。",
        ]
    ):
        font = face(56, r)
        width = round(font.getlength(phrase))
        if width > 650:
            raise ValueError((phrase, width))
        strip = Image.new("RGB", (width + 12, 92), paper)
        ImageDraw.Draw(strip).text((4, 63), phrase, font=font, anchor="ls", fill=ink)
        im.paste(strip.transpose(Image.Transpose.ROTATE_270), (x + 514 - j * 101, 125))
im.save(root / "docs" / "vertical.png")
