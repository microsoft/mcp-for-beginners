# 以 Python 編寫的首個 MCP 伺服器

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

建立一個本機伺服器，提供算術工具和問候資源。
伺服器使用標準輸入和輸出 (stdio) 來交換結構化的
JSON-RPC 訊息。

## 你將學到的內容

啟動 stdio 伺服器，並將用戶端連接至其工具和資源。

## 先決條件

使用 CPython **3.13.17** 及官方 Python SDK **mcp==2.3.0**.

## 設定及執行

在此目錄中建立並啟用虛擬環境：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

在 macOS 或 Linux 上，改用 `source .venv/bin/activate` 啟用。
伺服器會等待從 stdin 傳入 JSON-RPC 訊息；終端機閒置是預期情況。
按 Ctrl+C 停止伺服器。若要試用範例用戶端，請開啟另一個終端機，
啟用相同的虛擬環境，然後在此目錄中執行：

```sh
python ../../../02-client/client_example_python.py
```

用戶端會啟動自己的伺服器、探索伺服器，並呼叫 `add` 和 `subtract`,
，以及讀取 `greeting://World`。其輸出包括結果 `8` 和 `6` ，以及
問候內容 `Hello, World!`。它會獨立於你的
目前目錄來解析伺服器路徑。完成後，請另外停止第一個伺服器。

## 你將學到的內容

`MCPServer` 會根據類型提示推導工具結構描述，並註冊動態的
資源範本。結構描述描述工具預期的輸入；資源
範本包含一個變數，例如 `{name}` 在 `greeting://{name}`中。一個類型
提示，例如 `a: int`，會聲明預期的 Python 值類型。SDK 會處理
探索、請求中繼資料 (（隨請求一併提供的資訊）)及錯誤。
不需要自訂協定串流介接器或初始化交握。

請在儲存庫根目錄中，依照
[Python 共用測試指引](../../../tests/python/README.md).
操作。這些測試會實際執行 stdio 伺服器、兩個工具、資源範本、
無效引數、確定性清單、快取提示及不支援的版本。

原始碼範例： [官方 SDK 入門指南](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## 疑難排解

如果用戶端無法匯入 `mcp`，請啟用安裝了
所需套件的環境。如果伺服器看似閒置，這是預期情況，直到用戶端
透過 stdio 傳送請求為止。

## 檢查你是否理解

範例用戶端是否需要使用你在第一個終端機中啟動的伺服器？
不需要。它會啟動自己的伺服器程序。

## 摘要

伺服器透過 stdio 提供算術工具和問候資源。

## 下一步

繼續學習 [你的首個用戶端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->