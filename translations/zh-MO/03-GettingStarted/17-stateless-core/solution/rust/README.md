# Rust 中的無狀態核心

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

了解探索、每次呼叫的中繼資料、明確控制代碼，以及跨副本
使用官方 Rust SDK 進行授權 (`rmcp`)。請先閱讀
[本課程及僅限本機的身分警告](../../README.md) 再執行 HTTP
模式。本移植版的工具、線路行為及測試，與 Python、
TypeScript 及 C# 解決方案相同。

## 先決條件及設定

請使用 Rust 1.100.1 (edition 2024， `rust-version = "1.100"`)。crate 已固定版本
`rmcp = "=3.12.1"`; `Cargo.lock` 已提交，因此請務必傳入 `--locked`。在
此目錄中：

```powershell
cargo build --locked
```

執行用戶端前先建置：它會啟動同一目錄中的 `server` 二進制檔
。Python 3.13.17 和 `target` 只在執行共用協定測試時 `mcp==2.3.0` 才需要
於 [驗證](#verify).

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

使用 HTTP 時，請讓此伺服器保持運行。它會輸出
`{"url":"http://127.0.0.1:8017/mcp"}`；傳入 `--port 0` 以使用臨時連接埠。

```powershell
cargo run --locked --quiet --bin server -- --http
```

在另一個終端機中：

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

預期會看到相同的行，只是 `Created on A; continued on B` (次序可能會
顛倒)。按 Ctrl+C 停止伺服器。

## 驗證

在此資料夾中執行以下指令，並先執行 `cargo build --locked`。在 macOS 或 Linux 上，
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

預期會有 `4 passed` (個單元測試) 及 `2 passed` (`tests/wire.rs`) 個 Cargo 測試，其中五個
通訊協定測試通過、一個逐字稿測試通過 (個線路步驟)，以及兩個
已列出的工具。 `tools/call` 結果包含 `basket_id` 及
`"replica": "stdio"`.

請讓 Python 測試程式指向已建置的二進制檔，而非 `cargo run`。每個測試程式
每次回覆會等待 15 秒，而冷啟動 `cargo run` 編譯時間也計入
這段等待時間。

## rmcp 在此處的功能與限制

rmcp 3.12.1 無需在此範例中加入額外程式碼，即可提供：

- `server/discover` 及每次請求的 `_meta` 檢查。不支援的版本會
  傳回 `-32022`；缺少中繼資料則會傳回 `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`、快取提示欄位，以及 `Mcp-Method`/`Mcp-Name`
  標頭驗證 (`-32020`).
- 用戶端生命週期、每次請求的中繼資料、在
  `RunningService::call_tool`中的 MRTR 回合，以及標準 HTTP 標頭。
- 迴環 `Host` 及 `Origin` 檢查；只接受使用 HTTP 的 `localhost` 及 `127.0.0.1` 來源。
  此範例實作了：

此範例實作了：

- **工具排序.** `ToolRouter::list_all()` 會按名稱排列工具
  (`handler/server/router/tool.rs`)，因此 `list_tools` 是手動撰寫的，以確保
  `create_basket` 排在 `add_document`之前。它會設定 `ttlMs: 0` 及
  `cacheScope: "private"`.
- **刻意進行的 `1900-01-01` 探測.** 使用 STDIO 時，用戶端會在單一請求中覆寫
  `_meta` 為 `PeerRequestOptions::with_meta`。使用 HTTP 時，它會
  傳送原始 POST：SDK 傳輸只會在 `Mcp-Method` 加入
  2026-07-28 或更新版本 (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **身分、副本及閘道.** axum 中介軟件會強制執行
  教學用權杖，並只接受迴環 Origin。rmcp 會將 HTTP 請求複製
  `Parts` 至請求上下文，處理程序藉此讀取呼叫方。
  兩個副本及輪詢閘道由 axum 實作，而非 rmcp。
- **控制代碼.** 儲存區、24 位元組隨機控制代碼、五分鐘有效期，以及
  100 個籃子的上限均位於 `Store`中，並透過一個 `Arc`.

此範例不會公開資源，因此不會檢查 `resources/read`
在資源不存在時會否傳回 `-32602` 。它亦不會測試 MRTR
`input_required` 結果、 `subscriptions/listen`，或 Tasks 擴充功能。rmcp
雖然有上述各項的類型，但本課程不會驗證它們。

### Windows GNU 工具鏈備註

我們使用 `x86_64-pc-windows-gnu`進行驗證，因為 MSVC 工具鏈需要
Visual Studio Build Tools。使用 GNU 工具鏈時：

- 此 `windows-link` 相依項目需要 `dlltool`，而這需要一個組譯器
  (`as.exe`) Rust GNU 工具鏈並未隨附。工具鏈的
  `dlltool` 會從 `as` 自己的資料夾執行，而非從 `PATH`執行，因此請將 MinGW-w64
  binutils `as.exe` (及 DLL 複製到它旁邊的資料夾) 中。再次執行
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`時，
  只放置 `as.exe` 在 `PATH` 上會因 `CreateProcess`.
- MinGW `dlltool` 路徑超過 260 個字元時而失敗。如果建置
  回報 `Can't open def file`，請設定較短的 `CARGO_TARGET_DIR`路徑，例如
  `C:\t`。二進制檔會改為存放在該處，而非 `target\debug`.

這些步驟只適用於 Windows GNU 工具鏈。本範例未在 Linux、macOS 及 MSVC
上進行建置。

## 移植差異

以下是從 2025-11-25 時期的 rmcp 2.x 伺服器及用戶端，移植至本
2026-07-28 範例時所作的變更。rmcp 3.0.0 是首個支援 2026-07-28 的版本。

- **用戶端啟動.** 在 rmcp 2.x 中， `client_config.serve(transport)` 會先執行
  `initialize`，然後執行 `notifications/initialized`。此用戶端會呼叫
  `serve_with_lifecycle` 並傳入
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  它會傳送 `server/discover` ，並選用伺服器列出的首個偏好版本。
  伺服器列出的版本。
- **握手.** 2025-11-25 工作階段會協商一次。2026-07-28 沒有
  握手。此伺服器只列出 2026-07-28，因此 rmcp 會拒絕舊版
  `initialize` 並傳回 `-32022`.
- **請求中繼資料.** 在 2025-11-25 中，工作階段會攜帶版本及
  功能。現在每個請求都會攜帶 `_meta` 協定版本、
  用戶端資訊及用戶端功能。伺服器會拒絕不支援的
  版本 (`-32022`) 或缺少的欄位 (`-32602`).
- **HTTP.** 2025-11-25 伺服器會使用 `Mcp-Session-Id`、GET 串流，以及
  `with_stateful_mode`。此伺服器不會傳送工作階段標頭。它會使用
  `with_legacy_session_mode(false)` (由 `with_stateful_mode`) 更名而來的
  `with_stateless_protocol_metadata_required(true)`.
- **伺服器狀態.** 處理程序狀態過去會沿用至整個工作階段。使用 HTTP 時，rmcp
  現在會為每個請求建立新的處理程序，因此籃子儲存區位於
  外部。
- **工具結果.** `call_tool` 過去會傳回 `CallToolResult`。現在會
  傳回支援 MRTR 的 `CallToolResponse`; `.into()` 會將一個
  `CallToolResult`.
- **版本政策.** 過去會隱含使用版本。現在
  `supported_protocol_versions()` 及 `get_info().with_protocol_version(...)`
  會指定 2026-07-28。用戶端使用 `Discover`而非 `Auto`，因此舊版對等端
  會被視為錯誤，而非靜默降級。

如欲了解 `Discover` 及 `Auto` 如何選擇協定，請參閱
[Rust 移植指南卡](../../../20-migrate-legacy-peer/cards/rust.md)。如要
親自比較各種模式，請使用對等端執行此 `lifecycle` 範例：

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

預期會有 `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`。
模式包括 `initialize`, `discover`, `auto`及 `auto-pinned`。如使用 HTTP
對等端，請傳入 `http <url>` 而非指令。

資料來源：

- [rmcp-v3.0.0 發行說明](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  及 [RMCP 3.0 移植指南](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 發行版本](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  及其 [變更記錄](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- 規格 [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  及 [Streamable HTTP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->