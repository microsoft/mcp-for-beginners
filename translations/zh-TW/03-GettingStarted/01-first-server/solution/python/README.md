# 第一個 Python MCP 伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

建置一個本機伺服器，提供算術工具和問候資源。
伺服器使用標準輸入和輸出 (stdio) 來交換結構化的
JSON-RPC 訊息與用戶端通訊。

## 你將學到什麼

啟動 stdio 伺服器，並將用戶端連線至其工具和資源。

## 先決條件

使用 CPython **3.13.17** 和官方 Python SDK **mcp==2.3.0**.

## 設定並執行

在此目錄中建立並啟用虛擬環境：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

在 macOS 或 Linux 上，請改用 `source .venv/bin/activate` 來啟用。
伺服器會等待 stdin 上的 JSON-RPC 訊息；終端機閒置是正常情況。
按下 Ctrl+C 停止伺服器。若要試用範例用戶端，請開啟第二個終端機，
啟用相同的虛擬環境，並在此目錄中執行：

```sh
python ../../../02-client/client_example_python.py
```

用戶端會啟動自己的伺服器、探索伺服器，並呼叫 `add` 和 `subtract`,
，並讀取 `greeting://World`。其輸出包含結果 `8` 和 `6` 以及
問候 `Hello, World!`。它會獨立於你的
目前目錄解析伺服器路徑。完成後，請另外停止第一個伺服器。

## 你將學到的內容

`MCPServer` 會根據型別提示推導工具結構描述，並註冊動態的
資源範本。結構描述會說明工具預期的輸入；資源
範本包含變數，例如 `{name}` 中的 `greeting://{name}`。型別
提示，例如 `a: int`，會宣告預期的 Python 值型別。SDK 會處理
探索、請求中繼資料 (隨附於請求的資訊)，以及錯誤。
不需要自訂通訊協定串流介面卡或初始化交握。

請從儲存庫根目錄依照
[共用的 Python 測試說明](../../../tests/python/README.md).
這些測試會實際執行 stdio 伺服器、兩個工具、資源範本、
無效引數、確定性清單、快取提示和不支援的版本。

原始碼模式： [官方 SDK 入門指南](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## 疑難排解

如果用戶端無法匯入 `mcp`，請啟用安裝了
需求套件的環境。如果伺服器看起來閒置，這是正常的，直到用戶端
透過 stdio 傳送請求為止。

## 檢查你的理解

範例用戶端是否需要你在第一個終端機啟動的伺服器？
不需要。它會啟動自己的伺服器程序。

## 摘要

伺服器透過 stdio 提供算術工具和問候資源。

## 接下來

繼續閱讀 [你的第一個用戶端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->