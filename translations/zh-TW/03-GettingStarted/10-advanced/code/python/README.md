# 使用結構描述註冊 Python 工具

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行低階 Python 伺服器，以描述並驗證工具的引數。
結構描述會描述預期的引數名稱和型別。

## 你將學到什麼

使用結構描述註冊工具，並從 MCP 用戶端呼叫它。

## 先備條件

使用 CPython **3.13.17** 和 **mcp==2.3.0**.

## 設定並執行

在此目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

在 macOS 或 Linux 上，使用以下指令啟用 `source .venv/bin/activate`.
用戶端會啟動低階 stdio 伺服器，並呼叫 `add(5, 3)`.
輸出會列出 `add` 工具，而結果內容則包含 `8.0`.

## 學習內容

`tools/schema.py` 使用 Pydantic（Python 資料
驗證程式庫）定義輸入模型；
`tools/add.py` 將結構描述與其處理常式配對。伺服器會公布
完整的 `model_json_schema()` 而不是手動重建容易遺失資訊的結構描述。
它會註冊 SDK `on_*` 處理常式，並針對無效輸入傳回工具錯誤。

執行 [共用 Python 測試](../../../tests/python/README.md) （位於
儲存庫根目錄）。這些測試會驗證探索、正確與無效的呼叫、清單
穩定性，以及在此目錄之外執行用戶端。

原始碼範例： [官方低階伺服器指南](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## 疑難排解

如果 Python 無法匯入 `mcp` 或 `pydantic`，請啟用虛擬環境並
重新執行 `python -m pip install -r requirements.txt` （位於此目錄中）。

## 確認你是否理解

為什麼要提供完整的輸入結構描述？它會告訴用戶端工具接受哪些
引數，並支援驗證。

## 摘要

伺服器會根據結構描述驗證工具引數，並處理每次呼叫。

## 接下來

返回 [進階伺服器課程](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->