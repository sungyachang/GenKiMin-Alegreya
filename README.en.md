# GenKiMin Alegreya

[繁體中文](README.md) · **English** · [Releases](https://github.com/sungyachang/GenKiMin-Alegreya/releases) · [Build and verification](docs/BUILD.md)

Traditional Chinese reading fonts pairing GenKiMin2 with Alegreya for Latin text, numbers and quotations. Each edition includes a native Medium and three optional weights for e-paper reading.

![Reading sample from After the Rain in Chinese and English](docs/reading.png)

## Choose a form

**TW** uses contemporary Taiwanese forms. **TC** draws on traditional letterpress forms. Both cover the same characters. Compare the lower half of 青 and the dot in 者.

![TW and TC forms of eight characters](docs/forms.png)

## Choose a weight

![Original, three synthetic weights and native Medium](docs/weights.png)

- **Original** has Regular, Medium, Bold and their italics. Latin letters use genuine Alegreya italics while Chinese remains upright.
- **K05, K10 and K15** approximate KOReader +½, +1 and +1½. Each starts from the original Regular and Italic outlines and retains native Bold and Bold Italic. Expanded advances may change line breaks.
- **Medium** is a separate design. Both Medium and K10 target 500. Compare counters and spacing to decide which reads better at your usual size.

## Downloads for v1.0.0

Start with Original TTF on desktop or X3 TTF for Witch(hunt) Reader on X3. For CPFont v4 choose one region and weight. Links activate when [v1.0.0 is published](https://github.com/sungyachang/GenKiMin-Alegreya/releases). Sizes are compressed.

| Package | TW | TC |
|---|---|---|
| TTF · Original | [ZIP · 54.3 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.0.0/GenKiMinAlegreya-TW-Original.zip) | [ZIP · 54.3 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.0.0/GenKiMinAlegreya-TC-Original.zip) |
| TTF · Emboldened | [ZIP · 109.7 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.0.0/GenKiMinAlegreya-TW-Emboldened.zip) | [ZIP · 109.7 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.0.0/GenKiMinAlegreya-TC-Emboldened.zip) |
| TTF · X3 | [ZIP · 73.0 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.0.0/GenKiMinAlegreya-TW-X3.zip) | [ZIP · 73.0 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.0.0/GenKiMinAlegreya-TC-X3.zip) |
| CPFont · Original | [ZIP · 137.5 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.0.0/GenKiMinAlegreya-TW-Original-CPFont.zip) | [ZIP · 137.3 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.0.0/GenKiMinAlegreya-TC-Original-CPFont.zip) |
| CPFont · Medium | [ZIP · 139.6 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.0.0/GenKiMinAlegreya-TW-Medium-CPFont.zip) | [ZIP · 139.4 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.0.0/GenKiMinAlegreya-TC-Medium-CPFont.zip) |
| CPFont · K05 | [ZIP · 140.6 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.0.0/GenKiMinAlegreya-TW-K05-CPFont.zip) | [ZIP · 140.4 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.0.0/GenKiMinAlegreya-TC-K05-CPFont.zip) |
| CPFont · K10 | [ZIP · 142.9 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.0.0/GenKiMinAlegreya-TW-K10-CPFont.zip) | [ZIP · 142.7 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.0.0/GenKiMinAlegreya-TC-K10-CPFont.zip) |
| CPFont · K15 | [ZIP · 143.4 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.0.0/GenKiMinAlegreya-TW-K15-CPFont.zip) | [ZIP · 143.2 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.0.0/GenKiMinAlegreya-TC-K15-CPFont.zip) |

## Installation

- **TTF** · Install the desired faces or import them into your reading app. Some systems list Medium as a separate family.
- **X3 TTF** · Copy selected folders to `/fonts/` on the card. Original, K05, K10 and K15 each include Regular and Bold only, with full character coverage.
- **CPFont v4** · Copy the family folder to the card, e.g. `/fonts/GenKiMinAlegreyaTW-K10/GenKiMinAlegreyaTW-K10_16.cpfont`. Each archive includes four styles at every integer size from 10 to 18 pt. Medium uses Medium and Medium Italic in the regular and italic slots. Allow about 270 MB per extracted family.
- Restart the reader and select the family. Install only one format per family name. Check embedded font settings if the book overrides your choice.

## On e-paper

![TW TTF pages reconstructed from X3 screenshots](docs/x3.png)

The monochrome X3 screenshots of 《雨後的書店》 provided glyph positions for a four-level reconstruction of two-pass AA at Normal darkness. Gray tones are estimates. [Original screenshots and method](https://github.com/sungyachang/font-embolden/blob/bec4d96/VALIDATION.md#physical-device-testing)

**Compatibility** · The Witch(hunt) Reader host loader opened all eight X3 pairs and 90 CPFont files. Its TTF rasterizer can skip complex glyphs such as bold 龘. CPFont contains pre-rendered bitmaps for that character but loses some Latin ligatures and OpenType features. CrossPoint Reader compatibility was checked against its v4 format only. Actual vertical layout depends on reader support for the TTF vertical tables. Pre-rotated Vertical editions are excluded.

## Credits and licensing

[GenKiMin2 2.000 by But Ko](https://github.com/ButTaiwan/genyo-font) and [Alegreya 2.003 by Huerta Tipográfica](https://github.com/huertatipografica/Alegreya), processed with [font-embolden](https://github.com/sungyachang/font-embolden) and the [Witch(hunt) Reader](https://github.com/jpirnay/witchhunt-reader) converter. OpenAI Codex assisted with the merge and validation tools.

Fonts are released under [SIL OFL 1.1](OFL.txt). Keep the license and copyright notices when sharing, respect reserved names and do not sell the fonts by themselves. [Build notes](docs/BUILD.md) · [Report an issue](https://github.com/sungyachang/GenKiMin-Alegreya/issues)
