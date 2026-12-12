# Rust 無狀態核心

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

了解探索、每次呼叫的中繼資料、明確控制代碼，以及跨副本
使用官方 Rust SDK 進行授權 (`rmcp`)。請先閱讀
[課程與僅限本機的身分警告](../../README.md) 再執行 HTTP
模式。本移植版的工具、線路行為和測試與 Python、
TypeScript 和 C# 解決方案相同。

## 先決條件與設定

使用 Rust 1.100.1 (edition 2024， `rust-version = "1.100"`)。crate 固定使用
`rmcp = "=3.12.1"`; `Cargo.lock` 已提交，因此務必傳入 `--locked`。在
此目錄中：

```powershell
cargo build --locked
```

執行用戶端前先建置：它會啟動同層的 `server` 二進位檔（來自
相同 `target` 資料夾）。只有執行 `mcp==2.3.0` 時才需要 Python 3.13.17
中的共用協定測試 [驗證](#verify).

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

若使用 HTTP，請讓此伺服器持續執行。它會印出
`{"url":"http://127.0.0.1:8017/mcp"}`；請傳入 `--port 0` 以使用臨時連接埠。

```powershell
cargo run --locked --quiet --bin server -- --http
```

在另一個終端機中：

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

預期會有相同的幾行，除了 `Created on A; continued on B` (順序可能會
顛倒)。按 Ctrl+C 停止伺服器。

## 驗證

在此資料夾中執行，並在 `cargo build --locked`之後執行。在 macOS 或 Linux 上，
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

預期會有 `4 passed` (單元測試) 和 `2 passed` (`tests/wire.rs`) Cargo 的結果、五個
通過的協定測試、一個通過的逐字稿測試 (九個線路步驟)，以及兩個
列出的工具。該 `tools/call` 結果包含 `basket_id` 和
`"replica": "stdio"`.

將 Python 測試框架指向建置好的二進位檔，而不是 `cargo run`。每個測試框架
每次回覆會等待 15 秒，而冷啟動的 `cargo run` 編譯也會計入
該等待時間。

## rmcp 在此的功能與非功能

此範例中不需額外程式碼，rmcp 3.12.1 即提供：

- `server/discover` 以及每個請求的 `_meta` 檢查。若版本不受支援，
  會回傳 `-32022`；缺少中繼資料則會回傳 `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`、快取提示欄位，以及 `Mcp-Method`/`Mcp-Name`
  標頭驗證 (`-32020`).
- 用戶端生命週期、位於
  `RunningService::call_tool`中的每請求中繼資料與 MRTR 回合，以及標準 HTTP 標頭。
- 迴路回送 `Host` 以及 `Origin` 檢查；僅接受透過 HTTP 使用的 `localhost` 和 `127.0.0.1` 來源
  。

此範例實作：

- **工具順序.** `ToolRouter::list_all()` 會依名稱排序工具
  (`handler/server/router/tool.rs`)，因此 `list_tools` 是手動編寫的，以確保
  `create_basket` 位於 `add_document`之前。它會設定 `ttlMs: 0` 以及
  `cacheScope: "private"`.
- **刻意的 `1900-01-01` 探測.** 使用 STDIO 時，用戶端會針對一個請求覆寫
  `_meta` 為 `PeerRequestOptions::with_meta`。使用 HTTP 時，它會
  傳送原始 POST：SDK 傳輸層只會新增 `Mcp-Method` 僅適用於
  2026-07-28 或更新版本 (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **身分、副本與閘道.** axum 中介軟體會強制執行
  教學用權杖，且只接受迴路回送 Origins。rmcp 會將 HTTP 請求複製
  `Parts` 到請求內容中，處理常式藉此讀取呼叫者。
  兩個副本與循環配置閘道是由 axum 實作，而非 rmcp。
- **控制代碼.** 儲存區、24 位元組隨機控制代碼、五分鐘到期時間，以及
  100 個購物籃的上限都位於 `Store`中，並透過一個 `Arc`.

此範例不會公開資源，因此不會檢查 `resources/read`
是否會為不存在的資源回傳 `-32602` 。它也不會測試 MRTR
`input_required` 結果， `subscriptions/listen`或 Tasks 擴充功能。rmcp
為上述項目全都提供型別，但本課程不會驗證它們。

### Windows GNU 工具鏈注意事項

我們使用 `x86_64-pc-windows-gnu`進行驗證，因為 MSVC 工具鏈需要
Visual Studio Build Tools。使用 GNU 工具鏈時：

- 此 `windows-link` 相依項需要 `dlltool`，而這需要 Rust GNU 工具鏈未隨附的組譯器
  (`as.exe`) 。工具鏈的
  `dlltool` 會從 `as` 自己的資料夾執行，而不是從 `PATH`，因此請將 MinGW-w64
  binutils `as.exe` (及其 DLL 複製到它旁邊) 至
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`。重新執行
  若將 `as.exe` 只放在 `PATH` 上，會失敗並顯示 `CreateProcess`.
- MinGW `dlltool` 遇到超過 260 個字元的路徑時會失敗。若建置
  回報 `Can't open def file`，請設定較短的 `CARGO_TARGET_DIR`，例如
  `C:\t`。接著二進位檔會放在該處，而非 `target\debug`.

這些步驟僅適用於 Windows GNU 工具鏈。本範例未執行 Linux、macOS 與 MSVC
建置。

## 移植差異

以下是從 2025-11-25 時期的 rmcp 2.x 伺服器與用戶端，移轉至此
2026-07-28 範例的變更。rmcp 3.0.0 是首個支援 2026-07-28 的版本。

- **用戶端啟動.** 在 rmcp 2.x 中， `client_config.serve(transport)` 會執行
  `initialize`，接著 `notifications/initialized`。此用戶端會呼叫
  `serve_with_lifecycle` 並搭配
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  它會傳送 `server/discover` ，並選取伺服器列出的第一個偏好版本，也就是
  伺服器所列出的。
- **握手.** 2025-11-25 工作階段只會協商一次。2026-07-28 沒有
  握手。此伺服器只列出 2026-07-28，因此 rmcp 會拒絕舊版的
  `initialize` ，並回傳 `-32022`.
- **請求中繼資料.** 在 2025-11-25 中，工作階段會攜帶版本與
  功能。現在每個請求都會攜帶 `_meta` 協定版本、
  用戶端資訊，以及用戶端功能。伺服器會拒絕不支援的
  版本 (`-32022`) 或缺少欄位 (`-32602`).
- **HTTP.** 2025-11-25 伺服器使用 `Mcp-Session-Id`、GET 串流，以及
  `with_stateful_mode`。此伺服器不會傳送工作階段標頭。它使用
  `with_legacy_session_mode(false)` (從 `with_stateful_mode`) 重新命名而來的
  `with_stateless_protocol_metadata_required(true)`.
- **伺服器狀態.** 處理常式狀態過去會維持整個工作階段。在 HTTP 上，rmcp
  現在會為每個請求建立新的處理常式，因此購物籃儲存區位於
  它之外。
- **工具結果.** `call_tool` 過去會回傳 `CallToolResult`。現在則
  會回傳可處理 MRTR 的 `CallToolResponse`; `.into()` 會轉換
  `CallToolResult`.
- **版本政策.** 版本過去是隱含的。現在
  `supported_protocol_versions()` 以及 `get_info().with_protocol_version(...)`
  會指定 2026-07-28。用戶端使用 `Discover`，而非 `Auto`，因此舊版對等端
  會被視為錯誤，而不是默默降級。

若想了解如何 `Discover` 與 `Auto` 選擇協定，請參閱
[Rust 移轉資訊卡](../../../20-migrate-legacy-peer/cards/rust.md)。若要
自行比較各種模式，請執行 `lifecycle` 範例並連線至對等端：

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

預期 `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`。此
模式為 `initialize`, `discover`, `auto`，以及 `auto-pinned`。若是 HTTP
對等端，請傳入 `http <url>` 而非命令。

來源：

- [rmcp-v3.0.0 版本資訊](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  以及 [RMCP 3.0 移轉指南](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 版本](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  及其 [變更記錄](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- 規格 [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  與 [Streamable HTTP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->