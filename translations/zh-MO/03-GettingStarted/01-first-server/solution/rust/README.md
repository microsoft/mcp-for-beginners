# Rust 首個伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此範例使用官方 Rust SDK `rmcp` 3.12.1.

執行本機 Rust 伺服器，以提供加法工具。

## 你將學到甚麼

透過 stdio 啟動伺服器，並檢查其工具。

## 先決條件

使用 Rust 1.100.1 (edition 2024)；請參閱 [rustup](https://rustup.rs/)。Inspector
命令亦需要 [Node.js](https://nodejs.org/).
請在此目錄中執行以下命令。
請參閱 [首個伺服器課程](../../README.md).

## -1- 安裝依賴項並建置專案

```bash
cargo build --locked
```

## -2- 執行範例

```bash
cargo run --locked
```

伺服器使用 stdio 傳輸，並在 stdin 等候用戶端。Cargo 可能會
輸出建置資訊。按下 `Ctrl+C` 即可停止。

## -3- 測試範例

執行算術、官方 SDK 用戶端及原始通訊協定測試：

```bash
cargo test --locked
```

用戶端使用 `server/discover`，然後在每個
請求的 `_meta`。無需初始化握手。測試亦會檢查
`resultType`、列出快取提示，以及拒絕不受支援的通訊協定版本。

### 準備 MCP Inspector 2.18.0

以下命令使用從
[官方 Inspector 2.18.0 原始碼](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
建置的 CLI。如果你的套件登錄檔中沒有相符的 npm 套件，請從原始碼建置。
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
然後設定 `$env:INSPECTOR_CLI = $inspector`。請使用 `$env:INSPECTOR_CLI` 代替
下方的 `"$INSPECTOR_CLI"` ，並將每個結尾的 `\` 替換為反引號。
執行 Inspector 命令前，請返回 Rust 範例目錄。
Inspector 會篩選伺服器的環境變數。若要使用工作階段本機的 Rust
安裝，請傳遞 `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`，以及
`CARGO_TARGET_DIR` ，並透過重複使用 `-e KEY=VALUE` 選項，在 `--`.

之前明確指定。Inspector 會自行啟動伺服器副本，因此你無需讓步驟 2 中啟動的伺服器繼續執行。
（此片段已包含在前一段）

如要列出工具，請執行：

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

你應會看到 `add` 工具及其 `a` 和 `b` 數字參數。

如要呼叫工具，請執行：

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

傳回的工具內容應包含 `3` ，並顯示沒有工具錯誤。

Inspector 會顯示工具內容，而非完整的線上封套。原始
通訊協定測試會另外驗證 `resultType: "complete"`。
`--protocol-era modern` 選項會選擇以探索為基礎的通訊協定。

## 你學到的內容

透過 stdio 提供具型別的計算機工具，並使用
自包含的 MCP 請求探索該工具。

## 疑難排解

如果 Inspector 無法啟動伺服器，請檢查是否已安裝 Rust 和 Cargo，
以及 `cargo build --locked` 是否能在此目錄中成功執行。

## 檢查你是否理解

Inspector 是否需要讓步驟 2 中的伺服器繼續執行？不需要。所示的
Inspector 命令會自行啟動伺服器。

## 摘要

Inspector 會啟動伺服器，並透過 stdio 呼叫其加法工具。

## 下一步

繼續閱讀 [你的首個用戶端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->