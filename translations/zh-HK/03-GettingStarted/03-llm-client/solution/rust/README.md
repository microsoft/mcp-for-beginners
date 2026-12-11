# 執行此範例

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此範例使用官方 Rust SDK `rmcp` 3.12.1.

執行一個將模型連接至本機計算機伺服器的用戶端。

## 學習內容

讓模型選取工具，並將工具結果作為最終答案傳回。

## 先決條件

使用 Rust 1.100.1 (edition 2024)；請參閱 [官方安裝指南](https://www.rust-lang.org/tools/install).
使用完整的儲存庫複本，其中包含同層級的 Rust 伺服器和 Microsoft
Foundry 模型部署。請在此目錄中執行指令。提供者請求
可能會產生費用。
固定的算術提示和工具定義會傳送至提供者，而
模型選取工具時，工具結果亦會傳送。若更改提示，請使用非敏感範例
。

用戶端會透過 Azure OpenAI
v1 端點。

> [!NOTE]
> 傳入 `model` 是你的 Foundry 部署名稱，不一定是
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
本身 (使用 `cargo run`)），取得其工具清單，然後要求已部署的模型
新增兩個數字。如果模型選取 `add`，用戶端會顯示建議的
名稱和參數以供核准。輸入 `y` 以執行
該工具；任何其他回答，或在沒有互動式終端機的情況下執行，都會拒絕該
呼叫。核准並不代表工具安全。若獲核准，用戶端會
將結果傳回模型並列印最終答案。措辭和模型
行為可能有所不同。輸出可能如下：

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

MCP 連線會使用 `server/discover` 而不進行初始化交握。
SDK 會在每個請求中附加版本和用戶端功能。

## -3- 不使用雲端認證進行測試

```bash
cargo test --locked
```

此測試使用模型端點的本機模擬，以及真正的 Rust MCP 伺服器。
它會檢查在輸入非互動式時，模型選取的工具會被拒絕。
核准輔助程式亦會以核准、拒絕及空白回答進行測試。
它不會呼叫 Azure，亦無需金鑰。若要即時執行 Foundry
則需要你自己的部署和認證。

## 你學到的內容

將 MCP 工具結構描述轉換為模型函式定義，並將工具結果傳回模型。

## 疑難排解

如果伺服器無法啟動，請檢查完整複本是否包含同層級的 Rust
伺服器。若提供者發生錯誤，請在同一個終端機中檢查端點、部署和金鑰，
但不要分享金鑰。

## 測試理解程度

是否會 `cargo test` 接觸雲端模型？不會。它使用本機模型模擬。

## 總結

用戶端會執行模型選取的工具，並將結果傳回模型。

## 下一步

繼續 [在 VS Code 中使用伺服器](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->