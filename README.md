# GenKiMin Alegreya

**繁體中文** · [English](README.en.md) · [版本與下載](https://github.com/sungyachang/GenKiMin-Alegreya/releases) · [從原始字型建置](docs/BUILD.md)

把源起明體的中文字形和 Alegreya 的西文字母放進同一套字型，讓書中的人名、數字和英文引文自然穿插在中文段落裡。提供兩種繁體字形、原生 Medium，以及三種適合在電子紙上比較的加粗版本。

![TW 版中英混排。雨後的書店，After the Rain](docs/reading.png)

> **版本提醒**　下方下載連結仍為 v1.1.0，粗體與粗斜體沿用原版。下一版 v1.2.0 尚未發布，會一併加粗 Bold 和 Bold Italic。

## 該下載哪個 ZIP？

**先確認你用哪套韌體或閱讀 App。** 同一台 X4，用 Witch(hunt) Reader 可選 X3 精簡版，用 CrossPoint 則要用 CPFont。X4 Classic 和 X4 是不同機型。請在「關於」或「系統資訊」查看名稱和版本。

下表提供普通版，適用於橫排及軟體原生直排。喜歡臺灣常見字形可先選 **TW 月版**，偏好傳統鉛字風格請選 **TC 丹版**。[比較字形](#forms)

| 韌體或 App | 機型或需求 | TW 月版 | TC 丹版 |
|---|---|---|---|
| Witch(hunt) Reader 2.58 | X3、X4、X4 Classic、X4 Pro | [X3 精簡版](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-X3.zip) | [X3 精簡版](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-X3.zip) |
| Witch(hunt) Reader 2.58 | TTF 載不進去，或需要完整四樣式 | [K10 CPFont](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-K10-CPFont.zip) | [K10 CPFont](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-K10-CPFont.zip) |
| CrossPoint 2.1.0 | X3、X4，或未啟用外部記憶體 | [K10 CPFont](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-K10-CPFont.zip) | [K10 CPFont](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-K10-CPFont.zip) |
| CrossPoint 2.1.0 | X4 Classic、X4 Pro，已啟用 PSRAM | [原版 TTF](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-Original.zip) | [原版 TTF](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-Original.zip) |
| CrossMux（支援 v4） | X3、X4 | [K10 CPFont](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-K10-CPFont.zip) | [K10 CPFont](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-K10-CPFont.zip) |
| 閱星曈原廠 | 閱讀字型支援 TTF，例如甘草韌體 | [原版 TTF](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-Original.zip) | [原版 TTF](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-Original.zip) |
| 閱星曈原廠 | 只接受 BIN 或 XTF | [需轉檔](docs/READERS.md#stock) | [需轉檔](docs/READERS.md#stock) |
| KOReader、Readest、其他支援 TTF 的 App | 一般閱讀，含原生 Medium | [原版 TTF](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-Original.zip) | [原版 TTF](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-Original.zip) |
| 支援 TTF 的閱讀器或 App | 想比較 K05、K10、K15 和西文斜體 | [加粗 TTF](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-Emboldened.zip) | [加粗 TTF](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-Emboldened.zip) |

**檔名中的 X3 代表精簡 TTF 包**，含原版與三種加粗版，每個家族只留 Regular 和 Bold。CPFont 連結先選中等加粗的 K10，想要原版、Medium 或其他字重請看[完整下載表](#standard)。使用 KOReader Vertical Read 等整頁順時針旋轉流程才選 [Vertical](#vertical)。

[各機型安裝、其他韌體與疑難排解](docs/READERS.md) · [開啟決策圖](docs/choose-zh.png)

<details>
<summary>展開下載決策圖</summary>

![依韌體及機型選擇精簡 TTF、CPFont、一般 TTF 或轉檔，再選字形和排版](docs/choose-zh.png)

</details>

<a id="forms"></a>
## 比較字形

**TW（月版）** 採用臺灣常見的現代寫法。**TC（丹版）** 保留傳統鉛字印刷的字形。兩版都是繁體中文，收錄相同字元。看看「青」的下半部和「者」的一點，選你讀得習慣的那一排。

![TW 與 TC 的青、清、者、直、真、令、為、龍](docs/forms.png)

## 比較字重

![TW 版的原始字重、三種加粗程度與原生 Medium](docs/weights.png)

- **Original** 包含 Regular、Medium、Bold 和各自的斜體，共六款 TTF。斜體使用 Alegreya 的西文斜體，中文保持正立。
- **K05、K10、K15** 約對應 KOReader 的 +½、+1、+1½。各級距都從原始輪廓加粗，字元前進寬度會略增，可能改變換行。
- **Medium** 是上游另行設計的字重。和 K10 的目標字重同為 500，但筆畫、字腔和間距會有差異。想找介於 Regular 和 Bold 之間的字重，可以先比較這兩款。

**下一版 v1.2.0 的字重對照**

![TW 版四種樣式從原始到 K15 的中英文比較](docs/styles.png)

| 樣式 | 原始字重 | K05 | K10 | K15 |
|---|---:|---:|---:|---:|
| Regular / Italic | 400 | 450 | 500 | 550 |
| Bold / Bold Italic | 700 | 750 | 800 | 850 |

以 K10 為例，正文從 Regular 加粗至 500，粗體從原始 Bold 加粗至 800，兩款斜體也各自從對應的原始斜體加粗。表中數值為 TTF 標示的字重。完整 TTF 與 CPFont 都含四種樣式，X3 精簡 TTF 只含 Regular 和 Bold。TW、TC 與兩款 Vertical 都適用。Original 和 Medium 維持原樣。升級時請整組替換，避免混用新舊檔案。

<a id="standard"></a>
## 下載 v1.1.0

普通版的 16 個 ZIP 與 v1.0.0 完全相同，已安裝者無須更新。表中列出壓縮檔大小。 [SHA256SUMS](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/SHA256SUMS)

| 下載項目 | TW 月版 | TC 丹版 |
|---|---|---|
| TTF · 原版 | [ZIP · 54.3 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-Original.zip) | [ZIP · 54.3 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-Original.zip) |
| TTF · 加粗版 | [ZIP · 109.7 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-Emboldened.zip) | [ZIP · 109.7 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-Emboldened.zip) |
| TTF · X3 精簡版 | [ZIP · 73.0 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-X3.zip) | [ZIP · 73.0 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-X3.zip) |
| CPFont · 原版 | [ZIP · 137.5 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-Original-CPFont.zip) | [ZIP · 137.3 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-Original-CPFont.zip) |
| CPFont · Medium | [ZIP · 139.6 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-Medium-CPFont.zip) | [ZIP · 139.4 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-Medium-CPFont.zip) |
| CPFont · K05 | [ZIP · 140.6 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-K05-CPFont.zip) | [ZIP · 140.4 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-K05-CPFont.zip) |
| CPFont · K10 | [ZIP · 142.9 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-K10-CPFont.zip) | [ZIP · 142.7 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-K10-CPFont.zip) |
| CPFont · K15 | [ZIP · 143.4 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TW-K15-CPFont.zip) | [ZIP · 143.2 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TC-K15-CPFont.zip) |

<a id="vertical"></a>
## Vertical 預旋轉版

這組字型為 [KOReader Vertical Read 補丁](https://github.com/plateaukao/koreader_patch_vertical_read) 的排版方式製作。中文字形已先逆時針旋轉 90°，並換用直排標點。程式把橫排頁面順時針轉回 90° 後，中文正立，英文側排。若你看到整行中文字側倒，請切回普通版。

![TW 與 TC 預旋轉版在整頁轉向後的示意，包含引號、破折號及側排英文](docs/vertical.png)

上圖由實際 TTF 排字後旋轉，屬於軟體模擬。**KOReader 請下載 TTF。** 下表的 X3 和 CPFont 為實驗用，只有在閱讀器提供相同的整頁旋轉流程時才適用。單純切換螢幕方向或開啟原生直排，通常不需要這些版本。

| 下載項目 | TW 月版 | TC 丹版 |
|---|---|---|
| TTF · 原版 | [ZIP · 54.2 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TWVertical-Original.zip) | [ZIP · 54.2 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TCVertical-Original.zip) |
| TTF · 加粗版 | [ZIP · 109.4 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TWVertical-Emboldened.zip) | [ZIP · 109.4 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TCVertical-Emboldened.zip) |
| TTF · X3 精簡版 | [ZIP · 72.8 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TWVertical-X3.zip) | [ZIP · 72.8 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TCVertical-X3.zip) |
| CPFont · 原版 | [ZIP · 136.8 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TWVertical-Original-CPFont.zip) | [ZIP · 136.6 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TCVertical-Original-CPFont.zip) |
| CPFont · Medium | [ZIP · 138.5 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TWVertical-Medium-CPFont.zip) | [ZIP · 138.2 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TCVertical-Medium-CPFont.zip) |
| CPFont · K05 | [ZIP · 139.2 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TWVertical-K05-CPFont.zip) | [ZIP · 138.9 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TCVertical-K05-CPFont.zip) |
| CPFont · K10 | [ZIP · 140.5 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TWVertical-K10-CPFont.zip) | [ZIP · 140.2 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TCVertical-K10-CPFont.zip) |
| CPFont · K15 | [ZIP · 141.8 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TWVertical-K15-CPFont.zip) | [ZIP · 141.5 MB](https://github.com/sungyachang/GenKiMin-Alegreya/releases/download/v1.1.0/GenKiMinAlegreya-TCVertical-K15-CPFont.zip) |

## 安裝

以下記憶卡路徑適用於 Witch(hunt) Reader 與 CrossPoint。請先解壓縮，其他系統請看[分機型說明](docs/READERS.md)。

- **一般 TTF**　解壓縮後安裝需要的字型，或依閱讀器說明匯入。原生 Medium 在部分系統會單獨列為一個家族。
- **X3 精簡版 TTF**　每包有原版、K05、K10、K15 四個家族，各含 Regular 和 Bold。將想用的家族資料夾複製到記憶卡的 `/fonts/`。精簡的是樣式數量，字元集不變。
- **CPFont v4**　每包有 10 到 18 pt 共九個字級，每級包含四種樣式。將整個家族資料夾放到記憶卡的 `/fonts/`，例如 `/fonts/GenKiMinAlegreyaTW-K10/GenKiMinAlegreyaTW-K10_16.cpfont`。Medium 包以 Medium 和 Medium Italic 作為正文與斜體。解壓後每包約 270 MB，請預留空間。
- 重新啟動閱讀器並選取對應家族。相同名稱的 TTF 與 CPFont 請擇一安裝，避免互相遮蔽。若電子書指定了內嵌字型，請檢查閱讀器是否允許使用自選字型。

## X3 中英混排閱讀模擬

用《雨後的書店》的同一段中英對話，比較 **Regular、K05、K10、K15**。留意第一行的「裡」在哪裡換行，再看英文 *Coffee* 的雙 f 和 *sea* 的字腔。

每頁為 **528 × 792 像素**，使用 X3 版 TTF、16 pt、雙階段抗鋸齒（Two-pass）與一般濃度（Normal）。正文由 Witch(hunt) Reader 光柵化器繪製，頁尾沿用 X3 截圖。實機的換行和灰階可能略有差異。[模擬方法](docs/BUILD.md#x3-preview)

### TW 月版

![GenKiMin Alegreya TW 月版 的四種字重全頁比較](docs/x3/tw.png)

原尺寸 · [Regular](docs/x3/tw/regular.png) · [K05](docs/x3/tw/k05.png) · [K10](docs/x3/tw/k10.png) · [K15](docs/x3/tw/k15.png)

### TC 丹版

![GenKiMin Alegreya TC 丹版 的四種字重全頁比較](docs/x3/tc.png)

原尺寸 · [Regular](docs/x3/tc/regular.png) · [K05](docs/x3/tc/k05.png) · [K10](docs/x3/tc/k10.png) · [K15](docs/x3/tc/k15.png)

## 在電子紙上閱讀

![Xteink X3 上的 TW 版，按實機截圖重建四階灰階](docs/x3.png)

這組 TW 版 TTF 圖片取自《雨後的書店》。X3 截圖只有黑白，圖中依原字型與截圖位置重建 Two-pass、Normal 的四階灰階，亮度是估計值。[原始截圖與方法](https://github.com/sungyachang/font-embolden/blob/bec4d96/VALIDATION.md#physical-device-testing)

**相容性與限制**　Witch(hunt) Reader 的主機版測試可載入 16 組 X3 字型與全部 180 個 CPFont。X3 的 TTF 光柵化器可能略過少數複雜字，例如 Original 的「龘」。CPFont 已包含這個字的點陣，但無法保留所有西文連字與 OpenType 功能。CrossPoint Reader 的建議依據為韌體原始碼與 v4 格式檢查，尚未實機驗證，尚未在實機驗證。一般 TTF 保留直排相關表格，實際直排依閱讀軟體而定。Vertical 版尚未在實機驗證。

## 來源與授權

中文來自 But Ko 的[源起明體 GenKiMin2 2.000](https://github.com/ButTaiwan/genyo-font)，西文來自 Huerta Tipográfica 的 [Alegreya 2.003](https://github.com/huertatipografica/Alegreya)。加粗使用 [font-embolden](https://github.com/sungyachang/font-embolden)，CPFont 轉換使用 [Witch(hunt) Reader](https://github.com/jpirnay/witchhunt-reader) 工具。感謝上游作者，合併與驗證工具由 OpenAI Codex 協助開發。

字型採用 [SIL Open Font License 1.1](OFL.txt)。可依條款修改、分享，請保留著作權與授權文件，遵守保留名稱規定，不得單獨販售字型。[建置與測試紀錄](docs/BUILD.md) · [回報問題](https://github.com/sungyachang/GenKiMin-Alegreya/issues)
