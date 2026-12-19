# Rust 無狀態核心

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

學習探索、每次呼叫的中繼資料、明確控制代碼，以及跨副本
使用官方 Rust SDK 進行授權 (`rmcp`)。請先閱讀
[課程與僅限本機的身分警告](../../README.md) 再執行 HTTP
模式。此移植版的工具、線路行為和測試與 Python、
TypeScript 和 C# 解決方案相同。

## 先決條件與設定

使用 Rust 1.100.1 (edition 2024， `rust-version = "1.100"`)。此 crate 固定使用
`rmcp = "=3.12.1"`; `Cargo.lock` 已提交，因此一律傳入 `--locked`。在
此目錄中：

```powershell
cargo build --locked
```

執行用戶端前先建置：它會啟動同層的 `server` 二進位檔，該檔來自
相同的 `target` 資料夾。Python 3.13.17 與 `mcp==2.3.0` 僅供
共用通訊協定測試使用，位於 [驗證](#verify).

## 執行

```powershell
cargo run --locked --quiet --bin client
```

預期輸出：

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

若使用 HTTP，請讓此伺服器持續執行。它會列印
`{"url":"http://127.0.0.1:8017/mcp"}`；傳入 `--port 0` 以使用暫時連接埠。

```powershell
cargo run --locked --quiet --bin server -- --http
```

在另一個終端機中：

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

預期會看到相同的行，但 `Created on A; continued on B` (順序可能會
顛倒)。按 Ctrl+C 停止伺服器。

## 驗證

在此資料夾中執行這些指令，並先執行 `cargo build --locked`。在 macOS 或 Linux 上，
使用 `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

預期會看到 `4 passed` (單元測試) 以及 `2 passed` (`tests/wire.rs`) Cargo 的測試、五個
通過的通訊協定測試、一個通過的逐字稿測試 (個線路步驟)以及兩個
列出的工具。結果 `tools/call` 包含一個 `basket_id` 以及
`"replica": "stdio"`.

將 Python 測試工具指向建置好的二進位檔，而不是 `cargo run`。每個測試工具
每次回覆會等候 15 秒，而冷啟動時的 `cargo run` 編譯時間也會計入
這段等待時間。

## rmcp 在此處的功能與非功能

rmcp 3.12.1 提供以下功能，本範例不需額外程式碼：

- `server/discover` 與每個請求的 `_meta` 檢查。未支援的版本
  會回傳 `-32022`；缺少中繼資料則會回傳 `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`、快取提示欄位，以及 `Mcp-Method`/`Mcp-Name`
  標頭驗證 (`-32020`).
- 用戶端生命週期、每個請求的中繼資料、MRTR 回合（位於
  `RunningService::call_tool`），以及標準 HTTP 標頭。
- 迴環 `Host` 與 `Origin` 檢查；僅接受 `localhost` 與 `127.0.0.1` 使用 HTTP 的來源
  。

此範例實作：

- **工具順序.** `ToolRouter::list_all()` 會依名稱排序工具
  (`handler/server/router/tool.rs`)，因此 `list_tools` 由手動撰寫，以確保
  `create_basket` 位於 `add_document`之前。它會設定 `ttlMs: 0` 與
  `cacheScope: "private"`.
- **刻意的 `1900-01-01` 探測.** 在 STDIO 上，用戶端會針對一個請求覆寫
  `_meta` 為 `PeerRequestOptions::with_meta`。在 HTTP 上，它
  會傳送原始 POST：SDK 傳輸會加入 `Mcp-Method` 僅適用於
  2026-07-28 或更新版本 (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **身分、副本與閘道.** axum 中介軟體會強制執行
  教學用權杖，且只接受迴環 Origins。rmcp 會將 HTTP 請求複製到請求內容中，處理常式藉此讀取呼叫者。
  `Parts` 兩個副本與循環配置閘道使用 axum，而非 rmcp。
  兩個副本與循環配置閘道使用 axum，而非 rmcp。
- **控制代碼.** 儲存區、24 位元組隨機控制代碼、五分鐘到期時間，以及
  100 個購物籃上限都位於 `Store`，並透過一個 `Arc`.

此範例不公開資源，因此不會檢查 `resources/read`
在資源不存在時是否會回傳 `-32602` 。它也不會測試 MRTR
`input_required` 結果、 `subscriptions/listen`或 Tasks 擴充功能。rmcp
都有這些項目的型別，但本課程不會驗證它們。

### Windows GNU 工具鏈注意事項

我們使用 `x86_64-pc-windows-gnu`進行驗證，因為 MSVC 工具鏈需要
Visual Studio Build Tools。使用 GNU 工具鏈時：

- 此 `windows-link` 相依項需要 `dlltool`，而這需要 Rust GNU 工具鏈未隨附的組譯器。工具鏈的
  (`as.exe`) 會從它自己的資料夾執行，而不是從
  `dlltool` 執行 `as` ，因此請複製一份 MinGW-w64 `PATH`binutils
  以及 DLL 到它旁邊 `as.exe` (並放進) 。重新執行
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`會將
  只放在 `as.exe` 上，結果 `PATH` 失敗，並回報 `CreateProcess`.
- MinGW `dlltool` 對超過 260 個字元的路徑會失敗。如果建置
  回報 `Can't open def file`，請設定較短的 `CARGO_TARGET_DIR`，例如
  `C:\t`。接著二進位檔會放在該處，而非 `target\debug`.

這些步驟僅適用於 Windows GNU 工具鏈。本範例未執行 Linux、macOS 和 MSVC
建置。

## 遷移差異

以下是從 2025-11-25 時期的 rmcp 2.x 伺服器和用戶端遷移至此
2026-07-28 範例的變更。rmcp 3.0.0 是第一個支援 2026-07-28 的版本。

- **用戶端啟動.** 在 rmcp 2.x 中， `client_config.serve(transport)` 會執行
  `initialize`，接著 `notifications/initialized`。此用戶端呼叫
  `serve_with_lifecycle` 並帶有
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  它會傳送 `server/discover` 並選取伺服器列出的第一個偏好版本。
  伺服器列出的版本。
- **交握.** 2025-11-25 工作階段只協商一次。2026-07-28 沒有
  交握。此伺服器僅列出 2026-07-28，因此 rmcp 會拒絕舊版
  `initialize` 並回報 `-32022`.
- **請求中繼資料.** 在 2025-11-25 中，工作階段會攜帶版本與
  功能。現在每個請求都會攜帶 `_meta` 通訊協定版本、
  用戶端資訊和用戶端功能。伺服器會拒絕不支援的
  版本 (`-32022`) 或缺少欄位 (`-32602`).
- **HTTP.** 2025-11-25 伺服器使用 `Mcp-Session-Id`、GET 串流，以及
  `with_stateful_mode`。此伺服器不傳送工作階段標頭。它使用
  `with_legacy_session_mode(false)` (（從 `with_stateful_mode`) 更名而來）以及
  `with_stateless_protocol_metadata_required(true)`.
- **伺服器狀態.** 處理常式狀態過去會持續整個工作階段。使用 HTTP 時，rmcp
  現在會為每個請求建立新的處理常式，因此購物籃儲存區位於
  它之外。
- **工具結果.** `call_tool` 過去會回傳 `CallToolResult`。現在則
  回傳能處理 MRTR 的結果 `CallToolResponse`; `.into()` 會將一個
  `CallToolResult`.
- **版本政策.** 版本過去是隱含的。現在
  `supported_protocol_versions()` 以及 `get_info().with_protocol_version(...)`
  會指定 2026-07-28。用戶端使用 `Discover`，而非 `Auto`，因此舊版對等端
  會視為錯誤，而不是靜默降級。

若要瞭解如何 `Discover` 與 `Auto` 選擇通訊協定，請參閱
[Rust 遷移卡](../../../20-migrate-legacy-peer/cards/rust.md)。若要
自行比較這些模式，請執行 `lifecycle` 範例並搭配一個對等端：

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

預期會看到 `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`。這些
模式為 `initialize`, `discover`, `auto`，並且 `auto-pinned`。若是 HTTP
對等端，請傳入 `http <url>` 而非命令。

來源：

- [rmcp-v3.0.0 版本資訊](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  以及 [RMCP 3.0 遷移指南](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 版本](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  及其 [變更記錄](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- 規格 [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  以及 [Streamable HTTP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->