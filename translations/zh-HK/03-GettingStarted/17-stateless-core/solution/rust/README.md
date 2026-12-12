# Rust 無狀態核心

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

了解探索、每次呼叫的中繼資料、明確控制代碼，以及跨副本
使用官方 Rust SDK 進行授權 (`rmcp`)。請先閱讀
[課程及僅限本機的身分識別警告](../../README.md) ，再執行 HTTP
模式。此移植版本與 Python、
TypeScript 和 C# 版本有相同的工具、線路行為和測試。

## 先備條件和設定

使用 Rust 1.100.1 (edition 2024， `rust-version = "1.100"`)。此 crate 固定使用
`rmcp = "=3.12.1"`; `Cargo.lock` 已提交，因此請一律傳入 `--locked`。在
此目錄中：

```powershell
cargo build --locked
```

執行用戶端前先建置：它會從同一個目錄啟動旁邊的 `server` 二進制檔
資料夾。Python 3.13.17 和 `target` 僅在執行 `mcp==2.3.0` 中
共用通訊協定測試時才需要 [驗證](#verify).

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

使用 HTTP 時，請讓此伺服器保持執行。它會輸出
`{"url":"http://127.0.0.1:8017/mcp"}`；傳入 `--port 0` 以使用臨時連接埠。

```powershell
cargo run --locked --quiet --bin server -- --http
```

在另一個終端機中：

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

預期會輸出相同的行，但 `Created on A; continued on B` (次序可能會
倒轉)。按 Ctrl+C 停止伺服器。

## 驗證

在此資料夾中執行以下指令，並先執行 `cargo build --locked`。在 macOS 或 Linux 上，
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

預期會有 `4 passed` (個單元測試) 及 `2 passed` (`tests/wire.rs`) 個 Cargo 測試、五個
通過的通訊協定測試、一個通過的逐字稿測試 (個線路步驟)，以及兩個
已列出的工具。結果 `tools/call` 包含一個 `basket_id` 及
`"replica": "stdio"`.

將 Python 測試程式指向建置好的二進制檔，而不是 `cargo run`。每個測試程式
每次回覆會等候 15 秒，而冷啟動時的 `cargo run` 編譯時間也計入
這段等候時間。

## rmcp 在此處的功能與限制

rmcp 3.12.1 無需在此範例中加入額外程式碼，便會提供：

- `server/discover` 及每個請求的 `_meta` 檢查。不支援的版本會
  傳回 `-32022`；缺少中繼資料則會傳回 `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`、快取提示欄位，以及 `Mcp-Method`/`Mcp-Name`
  標頭驗證 (`-32020`).
- 用戶端生命週期、每個請求的中繼資料、
  `RunningService::call_tool`中的 MRTR 回合，以及標準 HTTP 標頭。
- 迴圈本機 `Host` 及 `Origin` 檢查；只接受使用 HTTP 的 `localhost` 和 `127.0.0.1` 來源。
  。

此範例實作：

- **工具排序.** `ToolRouter::list_all()` 會按名稱排序工具
  (`handler/server/router/tool.rs`)，因此 `list_tools` 是手動編寫，以確保
  `create_basket` 排在 `add_document`之前。它會設定 `ttlMs: 0` 和
  `cacheScope: "private"`.
- **刻意設計的 `1900-01-01` 探測.** 使用 STDIO 時，用戶端會為一個請求覆寫
  `_meta` 為 `PeerRequestOptions::with_meta`。使用 HTTP 時，它會
  傳送原始 POST：SDK 傳輸層只會加入 `Mcp-Method` ，且僅適用於
  2026-07-28 或更新版本 (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **身分識別、副本和閘道.** axum 中介軟件會強制執行
  教學用 token，並且只接受迴圈本機 Origins。rmcp 會將 HTTP 請求複製
  `Parts` 至請求內容，處理常式便會從中讀取呼叫者資料。
  兩個副本和輪流分配的閘道是以 axum 而非 rmcp 建置。
- **控制代碼.** 儲存區、24 位元組的隨機控制代碼、五分鐘期限，以及
  個籃子的上限都位於 `Store`，並透過一個 `Arc`.

此範例不會公開資源，因此不會檢查 `resources/read`
在資源不存在時會否傳回 `-32602` 。它也不會測試 MRTR
`input_required` 結果、 `subscriptions/listen`或 Tasks 擴充功能。rmcp
具備以上所有項目的型別，但本課程不會驗證它們。

### Windows GNU 工具鏈注意事項

我們使用 `x86_64-pc-windows-gnu`進行驗證，因為 MSVC 工具鏈需要
Visual Studio Build Tools。使用 GNU 工具鏈時：

- 此 `windows-link` 相依項目需要 `dlltool`，而這需要組譯器
  (`as.exe`) Rust GNU 工具鏈並未附帶。工具鏈的
  `dlltool` 會從 `as` 自己的資料夾執行，而非從 `PATH`執行，因此請將 MinGW-w64
  binutils `as.exe` (及其 DLL 複製到旁邊) 。重新執行時
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`，如果
  只放在 `as.exe` 之中 `PATH` ，便會失敗並顯示 `CreateProcess`.
- MinGW `dlltool` 無法處理長於 260 個字元的路徑。如果建置
  回報 `Can't open def file`，請設定較短的 `CARGO_TARGET_DIR`，例如
  `C:\t`。二進制檔會存放在該位置，而非 `target\debug`.

這些步驟只適用於 Windows GNU 工具鏈。本範例未在 Linux、macOS 和 MSVC 上
建置。

## 遷移差異

以下是從 2025-11-25 時期的 rmcp 2.x 伺服器和用戶端，遷移至此
2026-07-28 範例的變更。rmcp 3.0.0 是首個支援 2026-07-28 的版本。

- **用戶端啟動.** 在 rmcp 2.x 中， `client_config.serve(transport)` 會執行
  `initialize`，然後 `notifications/initialized`。此用戶端會呼叫
  `serve_with_lifecycle` 並傳入
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  。它會傳送 `server/discover` ，並從伺服器列出的版本中選取第一個優先版本。
  。
- **交握.** 2025-11-25 工作階段會協商一次。2026-07-28 沒有
  交握。此伺服器只列出 2026-07-28，因此 rmcp 會拒絕舊版
  `initialize` ，並傳回 `-32022`.
- **請求中繼資料.** 在 2025-11-25 中，工作階段會攜帶版本和
  功能。現在每個請求都會攜帶 `_meta` 以及通訊協定版本、
  用戶端資訊和用戶端功能。伺服器會拒絕不支援的
  版本 (`-32022`) 或缺少的欄位 (`-32602`).
- **HTTP.** 2025-11-25 伺服器會使用 `Mcp-Session-Id`、GET 串流，以及
  `with_stateful_mode`。此伺服器不會傳送工作階段標頭，而會使用
  `with_legacy_session_mode(false)` (，名稱由 `with_stateful_mode`) 改為，並使用
  `with_stateless_protocol_metadata_required(true)`.
- **伺服器狀態.** 處理常式狀態以往會維持整個工作階段。現在使用 HTTP 時，rmcp
  會為每個請求建立新的處理常式，因此籃子儲存區會放在
  處理常式之外。
- **工具結果.** `call_tool` 以往會傳回 `CallToolResult`。現在會
  傳回支援 MRTR 的結果 `CallToolResponse`; `.into()` 將一個
  `CallToolResult`.
- **版本政策.** 以往會隱含使用版本。現在
  `supported_protocol_versions()` 和 `get_info().with_protocol_version(...)`
  會指定 2026-07-28。用戶端使用 `Discover`，而非 `Auto`，因此舊版對等端
  會被視為錯誤，而不是靜默降級。

如要了解 `Discover` 和 `Auto` 如何選擇通訊協定，請參閱
[Rust 遷移指南](../../../20-migrate-legacy-peer/cards/rust.md)。如要
自行比較各種模式，請使用對等端執行此 `lifecycle` 範例：

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

預期會有 `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`。此處的
模式包括 `initialize`, `discover`, `auto`和 `auto-pinned`。如使用 HTTP
對等端，請傳入 `http <url>` 而非指令。

資料來源：

- [rmcp-v3.0.0 發行說明](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  及 [RMCP 3.0 遷移指南](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 發行版本](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  及其 [變更記錄](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- 規格 [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  及 [Streamable HTTP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->