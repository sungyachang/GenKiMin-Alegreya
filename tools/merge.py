"""Rebuild the original six static TrueType styles from GenKiMin2 and Alegreya."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
from io import BytesIO
from pathlib import Path
from unicodedata import category, name

from fontTools import subset
from fontTools.merge import Merger
from fontTools.otlLib.maxContextCalc import maxCtxFont
from fontTools.ttLib import TTCollection, TTFont, newTable
from fontTools.ttLib.tables.otTables import LangSysRecord
from rotate_cjk import prepare_for_koreader

STYLES = {
    "Regular": ("R", "Regular", 400, False),
    "Bold": ("B", "Bold", 700, False),
    "Italic": ("R", "Italic", 400, True),
    "Bold Italic": ("B", "BoldItalic", 700, True),
    "Medium": ("M", "Medium", 500, False),
    "Medium Italic": ("M", "MediumItalic", 500, True),
}


def font_data(font):
    data = BytesIO()
    font.save(data)
    data.seek(0)
    return data


def use_alegreya(codepoint):
    character = chr(codepoint)
    return (
        0x20 <= codepoint <= 0x7E
        or 0x0300 <= codepoint <= 0x036F
        or (category(character).startswith("L") and "LATIN" in name(character, ""))
    )


def latin_script(font, table):
    records = font[table].table.ScriptList.ScriptRecord
    return next(record.Script for record in records if record.ScriptTag == "latn")


def combine_language_defaults(chinese, latin):
    for table in ("GPOS", "GSUB"):
        scripts = (latin_script(chinese, table), latin_script(latin, table))
        language_tags = {
            record.LangSysTag for script in scripts for record in script.LangSysRecord
        }
        for script in scripts:
            known = {record.LangSysTag for record in script.LangSysRecord}
            for tag in language_tags - known:
                record = LangSysRecord()
                record.LangSysTag = tag
                record.LangSys = deepcopy(script.DefaultLangSys)
                script.LangSysRecord.append(record)
            script.LangSysRecord.sort(key=lambda record: record.LangSysTag)
            script.LangSysCount = len(script.LangSysRecord)


def set_family_metadata(
    font, chinese, latin, style, file_style, weight, italic, family, notice
):
    font["name"] = newTable("name")
    name_table = font["name"]
    name_table.names = [
        deepcopy(record) for record in latin["name"].names if record.nameID >= 256
    ]
    postscript = f"{family.replace(' ', '')}-{file_style}"
    copyright_notice = f"{notice}\n{latin['name'].getDebugName(0)}"
    names = {
        0: copyright_notice,
        1: family + (" Medium" if weight == 500 else ""),
        2: ("Italic" if italic else "Regular") if weight == 500 else style,
        3: f"1.000;NONE;{postscript}",
        4: f"{family} {style}",
        5: "Version 1.000",
        6: postscript,
        13: "This Font Software is licensed under the SIL Open Font License, Version 1.1.",
        14: "https://openfontlicense.org/",
        16: family,
        17: style,
    }
    for name_id, value in names.items():
        name_table.setName(value, name_id, 3, 1, 0x0409)
        name_table.setName(value, name_id, 1, 0, 0)

    bold = weight == 700
    font["head"].fontRevision = 1.0
    font["head"].macStyle = int(bold) | (int(italic) << 1)
    font["post"].italicAngle = latin["post"].italicAngle
    for field in ("ascent", "descent", "lineGap"):
        setattr(font["hhea"], field, getattr(chinese["hhea"], field))
    for field in ("caretSlopeRise", "caretSlopeRun", "caretOffset"):
        setattr(font["hhea"], field, getattr(latin["hhea"], field))

    os2 = font["OS/2"]
    os2.version = 4
    os2.achVendID = "NONE"
    os2.usWeightClass = weight
    os2.fsSelection = (
        (int(italic) << 0)
        | (int(bold) << 5)
        | (int(not italic and not bold) << 6)
        | (1 << 7)
    )
    for field in ("sTypoAscender", "sTypoDescender", "sTypoLineGap"):
        setattr(os2, field, getattr(chinese["OS/2"], field))
    for field in ("sxHeight", "sCapHeight"):
        setattr(os2, field, getattr(latin["OS/2"], field))
    os2.usWinAscent = max(chinese["OS/2"].usWinAscent, latin["head"].yMax)
    os2.usWinDescent = max(chinese["OS/2"].usWinDescent, -latin["head"].yMin)
    os2.recalcAvgCharWidth(font)
    os2.recalcUnicodeRanges(font)
    os2.usMaxContext = maxCtxFont(font)


def build(
    chinese, latin_path, target, style, file_style, weight, italic, family, notice
):
    if chinese["head"].unitsPerEm != 1000:
        raise ValueError("Expected 1000 UPM")
    latin_source = TTFont(latin_path, recalcTimestamp=False)
    latin = TTFont(latin_path, recalcTimestamp=False)
    chinese.getGlyphOrder()
    base_cmap = chinese.getBestCmap().copy()
    preferred = {
        codepoint for codepoint in latin.getBestCmap() if use_alegreya(codepoint)
    }
    if not set(range(0x20, 0x7F)) <= preferred or latin["head"].unitsPerEm != 1000:
        raise ValueError("Expected Alegreya with printable ASCII at 1000 UPM")
    for table in chinese["cmap"].tables:
        for codepoint in preferred:
            table.cmap.pop(codepoint, None)

    options = subset.Options()
    options.layout_features = ["*"]
    options.hinting = False
    subsetter = subset.Subsetter(options=options)
    subsetter.populate(unicodes=preferred)
    subsetter.subset(latin)
    combine_language_defaults(chinese, latin)

    if "vhea" in chinese:
        latin["vhea"] = deepcopy(chinese["vhea"])
        latin["vmtx"] = newTable("vmtx")
        latin["vmtx"].metrics = {
            glyph: (
                1000,
                chinese["hhea"].ascent - getattr(latin["glyf"][glyph], "yMax", 0),
            )
            for glyph in latin.getGlyphOrder()
        }
    latin_mapped_ids = {
        codepoint: len(chinese.getGlyphOrder()) + latin.getGlyphID(glyph)
        for codepoint, glyph in latin.getBestCmap().items()
    }
    merger = Merger()
    merger.options.drop_tables = ["BASE", "DSIG"]
    font = merger.merge([font_data(chinese), font_data(latin)])
    font.recalcTimestamp = False
    if "BASE" in chinese:
        font["BASE"] = chinese["BASE"]
    set_family_metadata(
        font, chinese, latin_source, style, file_style, weight, italic, family, notice
    )
    font.save(target)
    return base_cmap, latin_mapped_ids


def generate(task):
    args, region, style = task
    code, suffix, weight, italic = STYLES[style]
    family = f"GenKiMin Alegreya {region}"
    stem = family.replace(" ", "")
    folder = args.output / stem
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / f"{stem}-{suffix}.ttf"
    if target.exists():
        raise FileExistsError(target)
    license_file = args.genki / "SIL_Open_Font_License_1.1.txt"
    notice = " ".join(
        license_file.read_text(encoding="utf-8-sig").split("\n\n")[0].splitlines()
    )
    collection = TTCollection(args.genki / f"GenKiMin2-{code}.ttc", lazy=True)
    try:
        (face,) = (
            f
            for f in collection.fonts
            if f["name"].getDebugName(6) == f"GenKiMin2{region[:2]}-{code}"
        )
        face.recalcTimestamp = False
        chinese = TTFont(font_data(face), recalcTimestamp=False)
    finally:
        collection.close()
    if region.endswith("Vertical"):
        prepare_for_koreader(chinese)
    latin = args.alegreya / f"Alegreya-{suffix}.ttf"
    base, donor = build(
        chinese, latin, target, style, suffix, weight, italic, family, notice
    )
    with TTFont(target) as result:
        actual = {cp: result.getGlyphID(g) for cp, g in result.getBestCmap().items()}
        expected = {cp: chinese.getGlyphID(g) for cp, g in base.items()}
        if actual != expected | donor:
            raise ValueError(f"Unexpected character mapping in {target}")
    print(target, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("genki", "alegreya", "output"):
        parser.add_argument(arg, type=Path)
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()
    with ProcessPoolExecutor(args.jobs) as pool:
        list(
            pool.map(
                generate,
                [
                    (args, r, s)
                    for r in ("TC", "TW", "TC Vertical", "TW Vertical")
                    for s in STYLES
                ],
            )
        )
