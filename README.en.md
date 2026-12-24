# GenKiMin Alegreya

[繁體中文](README.md) · **English** · [Releases](https://github.com/sungyachang/GenKiMin-Alegreya/releases) · [Build and verification](docs/BUILD.md)

Traditional Chinese reading fonts pairing GenKiMin2 with Alegreya for Latin text, numbers and quotations. Each edition includes a native Medium and three optional weights for e-paper reading.

![Reading sample from After the Rain in Chinese and English](docs/reading.png)

## Which ZIP do I need?

For horizontal text or native vertical layout, start with TW for contemporary Taiwanese forms.

- **X3 with Witch(hunt) Reader** · [Download TW X3](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-X3.zip) to compare the original, K05, K10 and K15. Each family contains Regular and Bold.
- **Desktop, reading apps or standard KOReader** · [Download TW Original](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-Original.zip) for the native weights, including Medium, and Latin italics.

![Choose Standard or Vertical by layout, TW or TC by character forms, then X3, Original, Emboldened or CPFont by device and weight](docs/choose-en.png)

[Standard downloads](#standard) · [Vertical downloads](#vertical) · [Compare TW and TC](#forms)

**Font missing from the X3 list?** A four-style TTF family can exceed the firmware’s memory mapping budget and disappear from the list. Move the old family folder back to your computer, copy the compact X3 folder to the card and restart. Overwriting files can leave old italics behind. For all four styles on firmware supporting CPFont v4, choose one CPFont weight such as K10 in the standard table. Keep only one format per family name.

<a id="forms"></a>
## Compare character forms

**TW** uses contemporary Taiwanese forms. **TC** draws on traditional letterpress forms. Both cover the same characters. Compare the lower half of 青 and the dot in 者.

![TW and TC forms of eight characters](docs/forms.png)

## Choose a weight

![Original, three synthetic weights and native Medium](docs/weights.png)

- **Original** has Regular, Medium, Bold and their italics. Latin letters use genuine Alegreya italics while Chinese remains upright.
- **K05, K10 and K15** approximate KOReader +½, +1 and +1½. Each starts from the original Regular and Italic outlines and retains native Bold and Bold Italic. Expanded advances may change line breaks.
- **Medium** is a separate design. Both Medium and K10 target 500. Compare counters and spacing to decide which reads better at your usual size.

<a id="standard"></a>
## Downloads for v1.1.0

For horizontal text or native vertical layout, use the standard editions below. Start with **Original TTF** on desktop or **X3 TTF** for Witch(hunt) Reader on X3. For the KOReader Vertical Read patch, see [Vertical editions](#vertical).

All 16 standard ZIPs are unchanged from v1.0.0. Existing users can keep their installations. Sizes are compressed. [SHA256SUMS](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/SHA256SUMS)

| Package | TW | TC |
|---|---|---|
| TTF · Original | [ZIP · 54.3 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-Original.zip) | [ZIP · 54.3 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-Original.zip) |
| TTF · Emboldened | [ZIP · 109.7 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-Emboldened.zip) | [ZIP · 109.7 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-Emboldened.zip) |
| TTF · X3 | [ZIP · 73.0 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-X3.zip) | [ZIP · 73.0 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-X3.zip) |
| CPFont · Original | [ZIP · 137.5 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-Original-CPFont.zip) | [ZIP · 137.3 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-Original-CPFont.zip) |
| CPFont · Medium | [ZIP · 139.6 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-Medium-CPFont.zip) | [ZIP · 139.4 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-Medium-CPFont.zip) |
| CPFont · K05 | [ZIP · 140.6 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-K05-CPFont.zip) | [ZIP · 140.4 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-K05-CPFont.zip) |
| CPFont · K10 | [ZIP · 142.9 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-K10-CPFont.zip) | [ZIP · 142.7 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-K10-CPFont.zip) |
| CPFont · K15 | [ZIP · 143.4 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-K15-CPFont.zip) | [ZIP · 143.2 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-K15-CPFont.zip) |

<a id="vertical"></a>
## Vertical editions for rotated pages

The [KOReader Vertical Read patch](https://github.com/plateaukao/koreader_patch_vertical_read) lays out a horizontal page and rotates it clockwise. These editions pre-rotate Chinese glyphs counterclockwise and select vertical punctuation. After rotation the Chinese is upright and Latin runs sideways.

![Simulation of the two Vertical editions after clockwise rotation](docs/vertical.png)

This preview uses actual TTF glyphs in a software simulation. **For KOReader choose TTF.** The X3 and CPFont packages below are experimental. They require an equivalent page rotation workflow. Native vertical text and screen orientation changes alone do not require these editions.

| Package | TW | TC |
|---|---|---|
| TTF · Original | [ZIP · 54.2 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TWVertical-Original.zip) | [ZIP · 54.2 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TCVertical-Original.zip) |
| TTF · Emboldened | [ZIP · 109.4 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TWVertical-Emboldened.zip) | [ZIP · 109.4 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TCVertical-Emboldened.zip) |
| TTF · X3 | [ZIP · 72.8 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TWVertical-X3.zip) | [ZIP · 72.8 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TCVertical-X3.zip) |
| CPFont · Original | [ZIP · 136.8 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TWVertical-Original-CPFont.zip) | [ZIP · 136.6 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TCVertical-Original-CPFont.zip) |
| CPFont · Medium | [ZIP · 138.5 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TWVertical-Medium-CPFont.zip) | [ZIP · 138.2 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TCVertical-Medium-CPFont.zip) |
| CPFont · K05 | [ZIP · 139.2 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TWVertical-K05-CPFont.zip) | [ZIP · 138.9 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TCVertical-K05-CPFont.zip) |
| CPFont · K10 | [ZIP · 140.5 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TWVertical-K10-CPFont.zip) | [ZIP · 140.2 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TCVertical-K10-CPFont.zip) |
| CPFont · K15 | [ZIP · 141.8 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TWVertical-K15-CPFont.zip) | [ZIP · 141.5 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TCVertical-K15-CPFont.zip) |

## Installation

- **TTF** · Install the desired faces or import them into your reading app. Some systems list Medium as a separate family.
- **X3 TTF** · Copy selected folders to `/fonts/` on the card. Original, K05, K10 and K15 each include Regular and Bold only, with full character coverage.
- **CPFont v4** · Copy the family folder to the card, e.g. `/fonts/GenKiMinAlegreyaTW-K10/GenKiMinAlegreyaTW-K10_16.cpfont`. Each archive includes four styles at every integer size from 10 to 18 pt. Medium uses Medium and Medium Italic in the regular and italic slots. Allow about 270 MB per extracted family.
- Restart the reader and select the family. Install only one format per family name. Check embedded font settings if the book overrides your choice.

## Chinese and English on the X3

Compare **Regular, K05, K10 and K15** in a bilingual adaptation of *The Bookshop After the Rain*. Watch where 裡 wraps in the opening sentence, then compare the double *f* in *Coffee* and the spaces inside the letters of *sea*.

Each **528 × 792** page uses the X3 TTFs at 16 pt with two-pass anti-aliasing and Normal darkness. The simulation uses Witch(hunt) Reader’s rasterizer for the text and an X3 screenshot for the footer. Line breaks and gray tones may vary on the device. [Rendering details](docs/BUILD.md#x3-preview)

### TW

![GenKiMin Alegreya TW full-page comparison at four weights](docs/x3/tw.png)

Native size · [Regular](docs/x3/tw/regular.png) · [K05](docs/x3/tw/k05.png) · [K10](docs/x3/tw/k10.png) · [K15](docs/x3/tw/k15.png)

### TC

![GenKiMin Alegreya TC full-page comparison at four weights](docs/x3/tc.png)

Native size · [Regular](docs/x3/tc/regular.png) · [K05](docs/x3/tc/k05.png) · [K10](docs/x3/tc/k10.png) · [K15](docs/x3/tc/k15.png)

## On e-paper

![TW TTF pages reconstructed from X3 screenshots](docs/x3.png)

The monochrome X3 screenshots of 《雨後的書店》 provided glyph positions for a four-level reconstruction of two-pass AA at Normal darkness. Gray tones are estimates. [Original screenshots and method](https://github.com/sungyachang/font-embolden/blob/bec4d96/VALIDATION.md#physical-device-testing)

**Compatibility** · The Witch(hunt) Reader host loader opened all 16 X3 pairs and 180 CPFont files. Its TTF rasterizer can skip complex glyphs such as bold 龘. CPFont contains pre-rendered bitmaps for that character but loses some Latin ligatures and OpenType features. CrossPoint Reader compatibility was checked against its v4 format only. Actual vertical layout depends on reader support for the TTF vertical tables. The Vertical editions have not been tested on a physical reader.

## Credits and licensing

[GenKiMin2 2.000 by But Ko](https://github.com/ButTaiwan/genyo-font) and [Alegreya 2.003 by Huerta Tipográfica](https://github.com/huertatipografica/Alegreya), processed with [font-embolden](https://github.com/sungyachang/font-embolden) and the [Witch(hunt) Reader](https://github.com/jpirnay/witchhunt-reader) converter. OpenAI Codex assisted with the merge and validation tools.

Fonts are released under [SIL OFL 1.1](OFL.txt). Keep the license and copyright notices when sharing, respect reserved names and do not sell the fonts by themselves. [Build notes](docs/BUILD.md) · [Report an issue](https://github.com/sungyachang/GenKiMin-Alegreya/issues)
