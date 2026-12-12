# 執行此範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此範例使用官方 Rust SDK `rmcp` 3.12.1.

執行一個用戶端，將模型連接到本機計算機伺服器。

## 您將學到

讓模型選擇工具，並將工具結果傳回以產生最終答案。

## 必要條件

使用 Rust 1.100.1 (edition 2024)；請參閱 [官方安裝指南](https://www.rust-lang.org/tools/install).
使用完整的儲存庫複本，其中包含同層目錄中的 Rust 伺服器和 Microsoft
Foundry 模型部署。請在此目錄中執行命令。提供者請求
可能會產生費用。
固定的算術提示和工具定義會傳送給提供者，
模型選擇工具時，工具結果也會一併傳送。若您變更提示，請使用
非敏感範例。

用戶端會透過 Azure OpenAI
v1 端點呼叫已部署的 Microsoft Foundry 模型。

> [!NOTE]
> 傳入 `model` 的值是您的 Foundry 部署名稱，不一定是
> 底層模型名稱。

## -0- 設定 Microsoft Foundry

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- 建置範例

```bash
cargo build --locked
```

## -2- 執行範例

```bash
cargo run --locked
```

用戶端會從 `01-first-server/solution/rust`
本身 (使用 `cargo run`)啟動計算機 MCP 伺服器、擷取其工具清單，並要求已部署的模型
進行兩個數字的加法。如果模型選擇 `add`，用戶端會顯示建議的
名稱和引數供核准。輸入 `y` 即可執行
；輸入任何其他內容，或在沒有互動式終端機的情況下執行，都會拒絕該
呼叫。核准並不代表工具是安全的。若核准，用戶端會
將結果傳回模型並輸出最終答案。措辭和模型
行為可能有所不同。輸出可能如下所示：

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

MCP 連線使用 `server/discover` ，不進行初始化交握。
SDK 會在每個請求中附加版本和用戶端功能。

## -3- 不使用雲端認證進行測試

```bash
cargo test --locked
```

此測試使用模型端點的本機模擬，以及真實的 Rust MCP 伺服器。
它會檢查在輸入不是互動式輸入時，模型選擇的工具是否會遭到拒絕。
核准輔助函式也會以核准、拒絕和空白回答進行測試。
它不會呼叫 Azure，也不需要金鑰。若要執行即時 Foundry
執行，您需要自己的部署和認證。

## 學習內容

將 MCP 工具結構描述轉換為模型函式定義，並將工具結果傳回模型。

## 疑難排解

如果伺服器無法啟動，請確認完整複本中包含同層目錄中的 Rust
伺服器。若發生提供者錯誤，請在同一個終端機中檢查端點、部署和金鑰，
但不要分享金鑰。

## 檢查您是否理解

是否會 `cargo test` 連線至雲端模型？不會。它使用本機模型模擬。

## 摘要

用戶端會執行模型選擇的工具，並將結果傳回模型。

## 接下來

繼續學習 [在 VS Code 中使用伺服器](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->