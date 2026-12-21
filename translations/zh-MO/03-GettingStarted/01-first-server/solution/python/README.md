# Python 中的第一個 MCP 伺服器

本課以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

建立一個本機伺服器，提供算術工具及問候資源。
伺服器使用標準輸入和輸出 (stdio) 以交換結構化
JSON-RPC 訊息與用戶端通訊。

## 學習內容

啟動 stdio 伺服器，並將用戶端連接至其工具及資源。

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

在 macOS 或 Linux 上，請改為使用 `source .venv/bin/activate` 啟用。
伺服器會在 stdin 等候 JSON-RPC 訊息；終端機閒置屬正常情況。
按 Ctrl+C 停止伺服器。若要試用範例用戶端，請開啟另一個終端機，
啟用相同的虛擬環境，並在此目錄中執行：

```sh
python ../../../02-client/client_example_python.py
```

用戶端會啟動自己的伺服器、探索該伺服器，並呼叫 `add` 及 `subtract`,
以及讀取 `greeting://World`。其輸出包括結果 `8` 及 `6` 和
問候語 `Hello, World!`。它會獨立於你的
目前目錄解析伺服器路徑。完成後，請另外停止第一個伺服器。

## 你會學到甚麼

`MCPServer` 會根據型別提示推導工具結構描述，並註冊動態
資源範本。結構描述會說明工具預期的輸入；資源
範本包含一個變數，例如 `{name}` 位於 `greeting://{name}`中。型別
提示，例如 `a: int`，會宣告預期的 Python 值類型。SDK 會處理
探索、請求中繼資料 (隨請求附帶的資訊)，以及錯誤。
無須自訂通訊協定串流介面卡或初始化交握。

在存放庫根目錄中，請按照
[共用 Python 測試指示](../../../tests/python/README.md).
這些測試會執行實際的 stdio 伺服器、兩個工具、資源範本、
無效引數、確定性清單、快取提示及不支援的版本。

原始碼模式： [官方 SDK 入門步驟](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## 疑難排解

如果用戶端無法匯入 `mcp`，請啟用安裝了
的環境。若伺服器看似閒置，這是正常情況，直到用戶端透過 stdio
傳送請求為止。

## 檢查你是否理解

範例用戶端需要使用你在第一個終端機啟動的伺服器嗎？
不需要。它會啟動自己的伺服器程序。

## 摘要

伺服器透過 stdio 提供算術工具及問候資源。

## 下一步

繼續閱讀 [你的第一個用戶端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->