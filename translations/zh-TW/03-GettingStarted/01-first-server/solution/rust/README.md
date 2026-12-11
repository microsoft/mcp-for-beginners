# Rust 第一個伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此範例使用官方 Rust SDK `rmcp` 3.12.1.

執行一個會公開加法工具的本機 Rust 伺服器。

## 你將學到的內容

透過 stdio 啟動伺服器並檢視其工具。

## 先決條件

使用 Rust 1.100.1 (edition 2024)；請參閱 [rustup](https://rustup.rs/)。Inspector
指令也需要 [Node.js](https://nodejs.org/).
請從此目錄執行下列指令。
檢視 [第一個伺服器課程](../../README.md).

## -1- 安裝相依套件並建置專案

```bash
cargo build --locked
```

## -2- 執行範例

```bash
cargo run --locked
```

伺服器使用 stdio 傳輸，並在 stdin 等候用戶端連線。Cargo 可能會
輸出建置資訊。按下 `Ctrl+C` 即可停止。

## -3- 測試範例

執行算術、官方 SDK 用戶端及原始通訊協定測試：

```bash
cargo test --locked
```

用戶端使用 `server/discover`，接著在每個
的 `_meta`。不需要初始化交握。測試也會檢查
`resultType`、列出快取提示，並拒絕不支援的通訊協定版本。

### 準備 MCP Inspector 2.18.0

以下指令使用從
[官方 Inspector 2.18.0 原始碼](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
如果你的套件庫中沒有相符的 npm 套件，請從原始碼建置。
在另一個工具目錄中，執行：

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

在 PowerShell 中，使用 [從原始碼建置指南](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
然後設定 `$env:INSPECTOR_CLI = $inspector`使用 `$env:INSPECTOR_CLI` 來取代
而非 `"$INSPECTOR_CLI"` 下方的內容，並將每個行尾的 `\` 替換為反引號。
執行 Inspector 指令之前，請返回 Rust 範例目錄。
Inspector 會篩選伺服器的環境變數。若 Rust 是安裝在工作階段專屬位置，請
安裝，請傳遞 `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`，以及
`CARGO_TARGET_DIR` 明確指定，並在 `-e KEY=VALUE` 選項之前 `--`.

Inspector 會自行啟動伺服器，因此不需要讓步驟 2 中的伺服器持續
執行。

若要列出工具，請執行：

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

您應該會看到 `add` 工具，其 `a` 和 `b` 數值參數。

若要呼叫工具，請執行：

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

傳回的工具內容應包含 `3` 並表示沒有工具錯誤。

Inspector 顯示工具內容，而非完整的線上封套。原始
通訊協定測試會另外驗證 `resultType: "complete"`。此
`--protocol-era modern` 選項會選取探索式通訊協定。

## 你學到的內容

透過 stdio 公開具型別的計算機工具，並使用
自成一體的 MCP 請求來探索它。

## 疑難排解

如果 Inspector 無法啟動伺服器，請確認已安裝 Rust 和 Cargo
且 `cargo build --locked` 在此目錄中執行成功。

## 確認理解程度

Inspector 是否需要步驟 2 的伺服器持續執行？不需要。下列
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