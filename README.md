# yuyu-editor（羽瑜影音）

[English](#english)

在本機執行的影片編輯工具，支援 Mac、Windows 和 Android。專案檔永遠屬於使用者：格式公開、不用帳號、不用訂閱。

## 專案報告
這個 repo 放規格、設計和子專案的連結，本身不部署。

| 位置 | 內容 |
|---|---|
| [`SPEC.md`](SPEC.md) | 規格 |
| [`test_plan.md`](test_plan.md) | 測試計畫：每一條規格用什麼確認，以及 Playwright 案例的步驟和預期結果 |
| [`design/`](design/design_system.md) | 設計規範、畫面、圖示的原始檔 |
| `yuyu-editor-app/` | App 本體：引擎、介面、三個平台的外殼 |
| `yuyu-editor-playwright/` | 用 Playwright 操作 App 的測試 |
| `tools/` | 做規格對照表、確認測試真的抓得到錯 |

## 架設 SOP
需要的工具、建置、測試和打包都寫在 `yuyu-editor-app/README.md`。

在 `yuyu-editor-playwright` 跑完 `npm test` 之後，產生規格對照表 `test_report.md`：
```bash
node tools/test_report.mjs
```
確認測試真的抓得到錯：複製一份 App，一次改壞一個地方，看對應的案例會不會失敗。
```bash
node tools/break_check.mjs
```

要重新產生圖示，用 Python 3 做出 SVG，再用任何能轉 SVG 的工具存成 PNG。`full` 是滿版方形，`mac` 是 `yuyu-editor-app/build/icon.png`（1024×1024）用的，`android` 是手機圖示前景用的：
```bash
python3 design/icon.py full > design/icon.svg
```

---

## English
A video editor that runs entirely on your own device, for Mac, Windows and Android. This repository holds the specification, the test plan, the design, and links to the app and its Playwright tests. See `yuyu-editor-app/README.md` for the setup guide. After running the tests, `node tools/test_report.mjs` maps every requirement to its result, and `node tools/break_check.mjs` breaks a copy of the app on purpose to confirm the tests notice.
