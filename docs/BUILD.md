# Building GenKiMin Alegreya

[繁體中文](../README.md) · [English](../README.en.md)

The repository stores the merge, conversion and packaging tools. Font binaries are distributed in release archives. Use Python 3.11 or later and start with a fresh build directory. Allow at least 14 GB of free space in addition to source fonts and tools.

## Inputs

- [GenKiMin2 2.000](https://github.com/ButTaiwan/genyo-font/releases) · put GenKiMin2-R.ttc, GenKiMin2-M.ttc, GenKiMin2-B.ttc and SIL_Open_Font_License_1.1.txt together in one directory.
- [Alegreya 2.003](https://github.com/huertatipografica/Alegreya) · the six static Alegreya-STYLE.ttf files listed in [SOURCES.sha256](SOURCES.sha256). The checksums identify the specific inputs even if a newer release is available.
- [font-embolden](https://github.com/sungyachang/font-embolden) at [`a742a51`](https://github.com/sungyachang/font-embolden/commit/a742a51bf1c09dc5b3d5b8735cdf8e6545c34dcd). Use a checkout with all-style emboldening enabled by default. The older `bec4d96` revision preserves bold outlines.
- [Witch(hunt) Reader](https://github.com/jpirnay/witchhunt-reader/tree/0bdc113eb81f204570b70dd8109af0cc7a9edaa7/lib/EpdFont/scripts) at 0bdc113eb. The scripts directory must contain fontconvert_sdcard.py, kern_extract.py and kern_reduce.py.

Check the licenses of replacement inputs. The included OFL.txt carries the upstream notices for these versions. Update the credits and license if using different sources.

## Build

Run from the project root. Set the four paths to your local inputs.

```sh
GENKI=/path/to/GenKiMin2-ttc
ALEGREYA=/path/to/Alegreya
READER=/path/to/witchhunt-reader
EMBOLDEN=/path/to/font-embolden

python3 -m venv .venv
. .venv/bin/activate
python -m pip install fonttools==4.57.0 freetype-py==2.5.1 Pillow==11.1.0 uharfbuzz
python tools/merge.py "$GENKI" "$ALEGREYA" build/fonts
python tools/check_layout.py "$GENKI" "$ALEGREYA" build/fonts
python -m pip install fonttools==4.69.1 "$EMBOLDEN"
font-embolden build --help | grep -q -- --keep-bold || exit 1
for region in TW TC TWVertical TCVertical; do
  family="GenKiMinAlegreya${region}"
  font-embolden build "build/fonts/$family" --family "$family" -o build/fonts
done
for d in build/fonts/*-K*; do font-embolden verify "$d"; done
python tools/specimens.py
python tools/cpfont.py build/fonts build/cpf "$READER/lib/EpdFont/scripts" --jobs 2
python tools/package.py
python tools/verify.py
(cd dist && sha256sum -c SHA256SUMS)
```

Build all three K families directly from each original family without `--keep-bold`. The default adds 50, 100 or 150 to each style's weight class, expands advances and applies X3 point reduction. Original and Medium alone share native bold bitmaps. The K converter rasterizes all four matching faces at each size.

`tools/verify.py` checks each K manifest against the source and output hashes, expected weight, changed outlines and preserved cmap, GSUB and GPOS. For each edition, size and style it compares the bitmap data across Original, K05, K10 and K15. Reusing a bold bitmap across these levels fails verification.

The script selects a TTC face by PostScript name, takes printable ASCII, Latin letters and supported combining accents from Alegreya, and merges the layout tables. The upright Chinese style is paired with either the corresponding upright or italic Latin style. Rebuilding all 24 original faces with fontTools 4.57.0 matched the distributed fonts in every table except the timestamps and checksum adjustment in head.

For TWVertical and TCVertical, [rotate_cjk.py](../tools/rotate_cjk.py) applies vertical substitutions and rotates CJK outlines counterclockwise before merging. Latin stays horizontal. The Vertical editions omit native vertical metrics to avoid applying the transformation twice. The [layout check](../tools/check_layout.py) compares Chinese outlines, style links, punctuation advances and HarfBuzz shaping of Latin samples against the donors. The [preview](vertical.png) rotates the rendered lines clockwise. No physical reader test of the Vertical workflow was performed.

The CPFont conversion uses each face’s Unicode cmap, including supplementary-plane characters. Conversion can take a long time with the upstream Python pixel loop. The release build accelerated packing locally with NumPy, using the upper two bits of each 8-bit coverage sample, most significant pixel first and zero padding at the end of each glyph. FreeType version and hinting can affect the resulting bitmaps. This is a functional rebuild recipe. Exact ZIP hashes depend on inputs, timestamps and library versions.

## Release checks

All 48 generated faces passed OpenType Sanitizer with the same layout tag ordering warnings as their sources. In a 36 px unhinted FreeType sample (`AaGgAVToÉoffice123書臺灣明體`), total ink increased from Original through K05, K10 and K15 for each of the four styles in every edition. A mixed Latin and Chinese HarfBuzz sample retained glyph IDs, clusters and offsets. Expanded advances can change line breaks.

- 72 TTF files, including 48 generated K faces. Source and output hashes matched the build manifests.
- 180 CPFont v4 files, four style slots per file. Each style has 33,143 Unicode mappings in 2,094 intervals. The verifier checks the TTF character sets and checksums, v4 counts, bitmap lengths and offsets, selected glyph ink, every archived file against its input and the SHA-256 list.
- The [Witch(hunt) Reader SD loader](https://github.com/jpirnay/witchhunt-reader/blob/0bdc113eb81f204570b70dd8109af0cc7a9edaa7/lib/EpdFont/SdCardFont.cpp) loaded all files in a host build. A mixed-language sample produced the same four missing lookups as a separate U+FFFD control. The source fonts lack that replacement character, which the loader adds once per style. Extended Latin ligatures without encoded output glyphs, including Th and fj, can be dropped by the converter.
- [CrossPoint Reader](https://github.com/crosspoint-reader/crosspoint-reader/blob/2.1.0/lib/EpdFont/SdCardFont.cpp) v4 was checked against the source layout and limits, including the 32-byte style records, 4,096 intervals, 65,536 glyphs and 4,096 kerning entries per side. No physical CrossPoint test was performed.
- Sixteen X3 Regular/Bold TTF pairs loaded in the [host harness](https://github.com/sungyachang/font-embolden/blob/bec4d96/tools/reader.cpp) at 10, 12, 16 and 18 pt. The sample 龘 failed in Original Regular and Bold and rendered in both styles at all three K levels. Several rare complex glyphs exceed the outline budget. The CPFont verifier checks the bitmap for 龘 in every slot. Desktop checks cannot confirm available memory or rendering on every device.
- The [TW examples](x3.png) are from the [font-embolden X3 comparison](https://github.com/sungyachang/font-embolden/blob/bec4d96/VALIDATION.md#physical-device-testing). Other specimens are typeset directly from the TTF files with Pillow.

<a id="x3-preview"></a>
## X3 reading simulations

The [TW](x3/tw.png) and [TC](x3/tc.png) grids use the Regular TTF from each of the four families in the corresponding X3 ZIP. The preview inputs were checked byte for byte against those archives. Open the individual pages from the README for the native 528 × 792 images.

The [X3 captures](https://github.com/sungyachang/font-embolden/blob/bec4d96/VALIDATION.md#physical-device-testing) provided the page geometry and the bottom 47 rows of the Regular screenshot. The first baseline sits at y = 49 px, with 61 px between lines. Each line fits 15 full-width cells of 33 px for Regular or 14 cells of 34 px for the K weights. Paragraphs start one cell in. HarfBuzz shaped the text at 16 pt (2,133/64 pixels per em). Chinese advances were rounded to whole pixels. English words wrap at spaces.

The [Witch(hunt) Reader TTF rasterizer](https://github.com/jpirnay/witchhunt-reader/blob/0bdc113eb81f204570b70dd8109af0cc7a9edaa7/lib/EpdFont/ttf/TtfRasterizer.cpp) used stem fitting. The simulation maps the four coverage levels to 255, 170, 85 and 0 for two-pass anti-aliasing at Normal darkness. The body is typeset on a computer. Mixed-language line breaks, gray levels and physical panel contrast have not been verified on a reader.

For all four TW weights, converting every nonwhite pixel to black reproduced the title and first body line in the matching device capture with zero differing pixels. The bilingual passage diverges from the capture after that line.

<a id="mapping-test"></a>
## Why the compact TTF package is called X3

[繁體中文安裝指南](READERS.md) · [Reader guide](READERS.en.md)

On 2026-12-24 we tested the standard TW and TC families (Original, K05, K10 and K15) using the [host harness](https://github.com/sungyachang/font-embolden/blob/bec4d96/tools/reader.cpp) with Witch(hunt) Reader 0bdc113eb. The [family planner](https://github.com/jpirnay/witchhunt-reader/blob/2.58/lib/EpdFont/ttf/TtfFamily.cpp#L443-L467) and registry source matched release 2.58. The test held the usable store at 3,473,408 bytes and increased the free page count passed to `ttf::fitsStore` from 1 until the first success.

Minimums were 23 pages for TW and 24 for TC with two styles, rising to 39 for TW and 40 for TC with four styles. At 32 mapping pages, Regular plus Bold loaded across all eight families and the four-style sets exceeded the budget. At 54 simulated pages all four styles loaded at 10, 12, 16 and 18 pt. The four-style original test excludes Medium and Medium Italic. These are host scenarios. Device builds and available pages vary. We did not measure the mapping budget on an X4, X4 Classic or X4 Pro. CrossPoint recommendations use its published board configuration, format checks and documentation.
