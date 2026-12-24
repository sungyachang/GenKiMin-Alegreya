"""Check CPFont v4 slots, character coverage and bitmap bounds; test every ZIP."""

import hashlib
import struct
import zipfile

from fontTools.ttLib import TTFont
from package import BUILD, OUT, ROOT, packages


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_font(path, codes):
    blob = path.read_bytes()
    require(struct.unpack_from("<8sHHB", blob) == (b"CPFONT\0\0", 4, 1, 4), path)
    end = 160
    for slot in range(4):
        style, ni, ng, _, _, _, kl, kr, l, r, n, start = struct.unpack_from(
            "<B3xIIBhhHHBBBI4x", blob, 32 + slot * 32
        )
        require(
            style == slot
            and ni <= 4096
            and ng <= 65536
            and max(kl, kr) <= 4096
            and start == end,
            path,
        )
        glyphs = start + 12 * ni
        chars = []
        for a, b, i in struct.iter_unpack("<III", blob[start:glyphs]):
            require(i == len(chars) and a <= b <= 0x10FFFF, path)
            chars.extend(range(a, b + 1))
        require(chars == codes and len(chars) == ng, path)
        tables = glyphs + 16 * ng
        end = tables + 3 * (kl + kr) + l * r + n * 8
        total = 0
        for cp, (w, h, length, offset) in zip(
            chars, struct.iter_unpack("<BB6xH2xI", blob[glyphs:tables]), strict=True
        ):
            if length != (w * h + 3) // 4 or offset != total:
                raise ValueError(f"{path}: invalid glyph U+{cp:04X}")
            if cp in (0x41, 0x9F98, 0x66F8, 0x4E2D, 0x3002) and not any(
                blob[end + offset : end + offset + length]
            ):
                raise ValueError(f"{path}: empty glyph U+{cp:04X}")
            total += length
        end += total
    require(end == len(blob), path)


if __name__ == "__main__":
    with TTFont(next((BUILD / "fonts").glob("*/*Regular.ttf"))) as face:
        codes = sorted(face.getBestCmap())
    for p in (BUILD / "fonts").glob("*/*.ttf"):
        with TTFont(p, checkChecksums=2) as face:
            require(sorted(face.getBestCmap()) == codes, p)
            for tag in face.reader.tables:
                face.reader[tag]
    for path in (BUILD / "cpf").glob("*/*.cpfont"):
        check_font(path, codes)
    sums = {}
    for name, files, count, _ in packages():
        path = OUT / (name + ".zip")
        with zipfile.ZipFile(path) as z:
            require(
                len(z.infolist()) == count + 2
                and z.read("OFL.txt") == (ROOT / "OFL.txt").read_bytes(),
                path,
            )
            require("README.txt" in z.namelist(), path)
            for file in files:
                require(
                    z.read(f"{file.parent.name}/{file.name}") == file.read_bytes(), file
                )
        with path.open("rb") as src:
            sums[path.name] = hashlib.file_digest(src, "sha256").hexdigest()
    require(
        (OUT / "SHA256SUMS").read_text()
        == "".join(f"{sums[n]}  {n}\n" for n in sorted(sums)),
        "SHA256SUMS",
    )
    print(f"Verified {len(sums)} packages, {len(codes)} codepoints per style")
