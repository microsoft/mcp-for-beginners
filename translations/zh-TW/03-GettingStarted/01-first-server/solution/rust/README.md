# Rust 第一個伺服器

本課程的目標是 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此範例使用官方 Rust SDK `rmcp` 3.12.1.

執行本機 Rust 伺服器，讓它公開一個加法工具。

## 你將學到什麼

透過 stdio 啟動伺服器並檢查其工具。

## 先決條件

使用 Rust 1.100.1 (2024 版)；請參閱 [rustup](https://rustup.rs/)。Inspector
指令也需要 [Node.js](https://nodejs.org/).
請在此目錄中執行下列指令。
請參閱 [first-server 課程](../../README.md).

## -1- 安裝相依項目並建置專案

```bash
cargo build --locked
```

## -2- 執行範例

```bash
cargo run --locked
```

伺服器使用 stdio 傳輸，並在 stdin 上等待用戶端連線。Cargo 可能會
印出建置資訊。按下 `Ctrl+C` 即可停止。

## -3- 測試範例

執行算術、官方 SDK 用戶端和原始通訊協定測試：

```bash
cargo test --locked
```

用戶端使用 `server/discover`，接著在每個
要求的 `_meta`。不需要初始化交握。測試也會檢查
`resultType`、列出快取提示，並拒絕不支援的通訊協定版本。

### 準備 MCP Inspector 2.18.0

下列指令使用從
[官方 Inspector 2.18.0 原始碼](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
建置的 CLI。如果你的套件庫沒有對應的 npm 套件，請從原始碼建置。
在另一個工具目錄中執行：

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

在 PowerShell 中，請使用 [原始碼建置指南](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
，接著設定 `$env:INSPECTOR_CLI = $inspector`。請使用 `$env:INSPECTOR_CLI` 取代
，並將下方每個結尾的 `"$INSPECTOR_CLI"` 替換 `\` 為反引號。
執行 Inspector 指令前，請先返回 Rust 範例目錄。
Inspector 會篩選伺服器的環境變數。若 Rust
安裝在工作階段專用的位置，請轉送 `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`，並
`CARGO_TARGET_DIR` 使用重複的 `-e KEY=VALUE` 選項明確指定，且要放在 `--`.

之前。
Inspector 會啟動自己的伺服器副本，因此不必讓步驟 2 中的伺服器持續執行。

若要列出工具，請執行：

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

你應該會看到 `add` 工具及其 `a` 和 `b` 數值參數。

若要呼叫工具，請執行：

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

傳回的工具內容應包含 `3` ，並指出沒有工具錯誤。

Inspector 會顯示工具內容，而非完整的線上封裝。原始
通訊協定測試會另外驗證 `resultType: "complete"`。
`--protocol-era modern` 選項會選取探索式通訊協定。

## 你學到的內容

透過 stdio 公開具型別的計算機工具，並使用
獨立的 MCP 要求來探索該工具。

## 疑難排解

如果 Inspector 無法啟動伺服器，請確認已安裝 Rust 和 Cargo，
並確認在此目錄中執行 `cargo build --locked` 會成功。

## 確認你的理解

Inspector 是否需要步驟 2 中的伺服器持續執行？不需要。所示的
Inspector 指令會啟動自己的伺服器。

## 摘要

Inspector 會啟動伺服器，並透過 stdio 呼叫其加法工具。

## 接下來

繼續閱讀 [你的第一個用戶端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->