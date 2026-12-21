# Rust 中的無狀態核心

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

了解探索、每次呼叫的中繼資料、明確控制代碼，以及跨副本的
官方 Rust SDK 授權 (`rmcp`)。執行 HTTP
[課程及僅限本機的身分警告](../../README.md) 模式前，請先閱讀
。此移植版本的工具、線路行為和測試與 Python、
TypeScript 和 C# 版本相同。

## 先決條件及設定

使用 Rust 1.100.1 (版次 2024， `rust-version = "1.100"`)。crate 固定使用
`rmcp = "=3.12.1"`; `Cargo.lock` 已納入版本控制，因此務必傳入 `--locked`。在
此目錄中：

```powershell
cargo build --locked
```

執行用戶端前先建置：它會從同級目錄啟動 `server` 二進制檔，位置在
同一個 `target` 資料夾。只有執行 `mcp==2.3.0` 才需要 Python 3.13.17
共享協定測試，位於 [驗證](#verify).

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

對於 HTTP，請讓此伺服器保持執行。它會輸出
`{"url":"http://127.0.0.1:8017/mcp"}`；傳入 `--port 0` 以使用臨時連接埠。

```powershell
cargo run --locked --quiet --bin server -- --http
```

在另一個終端機中：

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

預期會看到相同的行，但 `Created on A; continued on B` (次序可以
相反)。按 Ctrl+C 停止伺服器。

## 驗證

在此資料夾中執行以下指令，之後 `cargo build --locked`。在 macOS 或 Linux 上，
請使用 `target/debug/server`.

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

預期會有 `4 passed` (個單元測試) 及 `2 passed` (`tests/wire.rs`) 個來自 Cargo 的
個通過的協定測試、一個通過的逐字稿測試 (個線路步驟)，以及兩個
個已列出的工具。結果 `tools/call` 包含一個 `basket_id` 和
`"replica": "stdio"`.

請讓 Python 測試工具使用已建置的二進制檔，而非 `cargo run`。每個測試工具
每次回覆會等候 15 秒，而冷啟動時的 `cargo run` 編譯時間亦計入
這段等候時間。

## rmcp 在此處的功能與限制

rmcp 3.12.1 提供以下功能，而此範例無須額外程式碼：

- `server/discover` 以及每個請求的 `_meta` 檢查。不支援的版本
  會傳回 `-32022`；缺少中繼資料則會傳回 `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`、快取提示欄位，以及 `Mcp-Method`/`Mcp-Name`
  標頭驗證 (`-32020`).
- 用戶端生命週期、每個請求的中繼資料、在
  `RunningService::call_tool`中的 MRTR 回合，以及標準 HTTP 標頭。
- 回環 `Host` 和 `Origin` 檢查；只接受使用 HTTP 的 `localhost` 和 `127.0.0.1` 來源。
  此範例使用 HTTP。

此範例實作以下功能：

- **工具排序.** `ToolRouter::list_all()` 會按名稱排列工具
  (`handler/server/router/tool.rs`)，因此 `list_tools` 是手動撰寫，以確保
  `create_basket` 排在 `add_document`之前。它會設定 `ttlMs: 0` 和
  `cacheScope: "private"`.
- **刻意設計的 `1900-01-01` 探測.** 在 STDIO 上，用戶端會為單一請求覆寫
  `_meta` ，改用 `PeerRequestOptions::with_meta`。在 HTTP 上，它
  會傳送原始 POST：SDK 傳輸層只會加入 `Mcp-Method` ，而且只適用於
  2026-07-28 或更新版本 (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **身分、副本及閘道.** axum 中介軟件會強制執行
  教學用權杖，並只接受回環來源。rmcp 會將 HTTP 請求複製
  `Parts` 到請求內容中，處理常式便會從中讀取呼叫者資訊。
  兩個副本和輪詢閘道使用 axum，而非 rmcp。
- **控制代碼.** 儲存區、24 位元組隨機控制代碼、五分鐘到期時間，以及
  個籃子的上限均設於 `Store`，並透過一個 `Arc`.

此範例不會公開資源，因此不會檢查 `resources/read`
在資源不存在時會傳回 `-32602` 。它亦不會測試 MRTR
`input_required` 結果、 `subscriptions/listen`或 Tasks 擴充功能。rmcp
為以上各項都提供了型別，但本課程不會驗證它們。

### Windows GNU 工具鏈注意事項

我們使用 `x86_64-pc-windows-gnu`進行驗證，因為 MSVC 工具鏈需要
Visual Studio Build Tools。使用 GNU 工具鏈時：

- 此 `windows-link` 相依項需要 `dlltool`，而它需要一個組譯器
  (`as.exe`) Rust GNU 工具鏈並未附帶。工具鏈的
  `dlltool` 會從 `as` 執行，而非從 `PATH`自己的資料夾執行，因此請將 MinGW-w64
  binutils `as.exe` (及其 DLL 複製到它旁邊的) 中。重新執行
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`時，若
  只將 `as.exe` 放在 `PATH` 上，便會因 `CreateProcess`.
- MinGW `dlltool` 路徑長度超過 260 個字元而失敗。如果建置
  回報 `Can't open def file`，請設定較短的 `CARGO_TARGET_DIR`，例如
  `C:\t`。二進制檔會放在該處，而非 `target\debug`.

這些步驟只適用於 Windows GNU 工具鏈。本範例沒有執行 Linux、macOS 及 MSVC
建置。

## 遷移差異

以下是從 2025-11-25 時期的 rmcp 2.x 伺服器和用戶端遷移至此
2026-07-28 範例時所作的變更。rmcp 3.0.0 是首個支援 2026-07-28 的版本。

- **用戶端啟動.** 在 rmcp 2.x 中， `client_config.serve(transport)` 會執行
  `initialize`，然後 `notifications/initialized`。此用戶端會呼叫
  `serve_with_lifecycle` 並使用
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  它會傳送 `server/discover` ，並選取伺服器列出的第一個優先版本。
  伺服器所列的版本。
- **交握.** 2025-11-25 工作階段只會協商一次。2026-07-28 沒有
  交握。此伺服器只列出 2026-07-28，因此 rmcp 會拒絕舊版
  `initialize` 的工作階段，並傳回 `-32022`.
- **請求中繼資料.** 在 2025-11-25 中，工作階段會攜帶版本及
  能力。現在每個請求都會攜帶 `_meta` 連同協定版本、
  用戶端資訊及用戶端能力。伺服器會拒絕不支援的
  版本 (`-32022`) 或缺少欄位的請求 (`-32602`).
- **HTTP.** 2025-11-25 伺服器使用 `Mcp-Session-Id`、GET 串流，以及
  `with_stateful_mode`。此伺服器不會傳送工作階段標頭，而是使用
  `with_legacy_session_mode(false)` (由 `with_stateful_mode`) 重新命名而來的項目，以及
  `with_stateless_protocol_metadata_required(true)`.
- **伺服器狀態.** 處理常式狀態以往會維持整個工作階段。在 HTTP 上，rmcp
  現在會為每個請求建立新的處理常式，因此籃子儲存區必須放在
  處理常式之外。
- **工具結果.** `call_tool` 以往會傳回 `CallToolResult`。現在則會
  傳回可處理 MRTR 的結果 `CallToolResponse`; `.into()` 會轉換
  `CallToolResult`.
- **版本政策.** 以往版本是隱含的。現在
  `supported_protocol_versions()` 和 `get_info().with_protocol_version(...)`
  都會指定 2026-07-28。用戶端使用 `Discover`而非 `Auto`，因此舊版對等端
  會視為錯誤，而非靜默降級。

如需了解如何 `Discover` 及 `Auto` 選擇協定，請參閱
[Rust 遷移卡](../../../20-migrate-legacy-peer/cards/rust.md)。若要
自行比較不同模式，請使用對等端執行此 `lifecycle` 範例：

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

預期會有 `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`。
模式包括 `initialize`, `discover`, `auto`，以及 `auto-pinned`。若使用 HTTP
對等端，請傳入 `http <url>` 而非指令。

資料來源：

- [rmcp-v3.0.0 發行說明](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  及 [RMCP 3.0 遷移指南](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 發行資訊](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  及其 [變更記錄](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- 規格 [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  及 [Streamable HTTP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->