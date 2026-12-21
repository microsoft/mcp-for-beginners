# Rust 無狀態核心

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

學習探索、每次呼叫中繼資料、明確控制代碼，以及跨副本
授權，使用官方 Rust SDK (`rmcp`)。請先閱讀
[課程及僅限本機的身分警告](../../README.md) 再執行 HTTP
模式。本移植版與 Python、
TypeScript 及 C# 解決方案具有相同工具、線路行為及測試。

## 先決條件及設定

使用 Rust 1.100.1 (edition 2024 `rust-version = "1.100"`)。crate 固定指定
`rmcp = "=3.12.1"`; `Cargo.lock` 已提交至版本庫，因此務必傳入 `--locked`。在
此目錄中：

```powershell
cargo build --locked
```

執行用戶端前先建置：它會啟動同級的 `server` 二進制檔，來自
同一 `target` 資料夾。只有在執行 `mcp==2.3.0` 時才需要 Python 3.13.17
中共用協定測試 [驗證](#verify).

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

使用 HTTP 時，讓此伺服器保持執行。它會輸出
`{"url":"http://127.0.0.1:8017/mcp"}`；傳入 `--port 0` 以使用臨時連接埠。

```powershell
cargo run --locked --quiet --bin server -- --http
```

在另一個終端機中：

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

預期會有相同的行，但 `Created on A; continued on B` (順序可能
相反)。按 Ctrl+C 停止伺服器。

## 驗證

在此資料夾中執行以下命令，需先完成 `cargo build --locked`。在 macOS 或 Linux 上，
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

預期會有 `4 passed` (個單元測試) 及 `2 passed` (`tests/wire.rs`) 個 Cargo 測試，五個
通過的協定測試、一個通過的逐字稿測試 (個線路步驟)，以及兩個
個列出的工具。結果 `tools/call` 包含一個 `basket_id` 及
`"replica": "stdio"`.

將 Python 測試工具指向已建置的二進制檔，而非 `cargo run`。每個測試工具
每次回覆會等待 15 秒，而冷啟動時的 `cargo run` 編譯時間也計入
此等待時間。

## rmcp 在此處的功能與不做的事

rmcp 3.12.1 提供以下功能，本範例無需額外程式碼：

- `server/discover` 及每個請求的 `_meta` 檢查。不支援的版本會
  傳回 `-32022`；缺少中繼資料則會傳回 `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`、快取提示欄位，以及 `Mcp-Method`/`Mcp-Name`
  標頭驗證 (`-32020`).
- 用戶端生命週期、在
  `RunningService::call_tool`中的 MRTR 回合，以及標準 HTTP 標頭。
- 迴路 `Host` 及 `Origin` 檢查；只接受 `localhost` 及 `127.0.0.1` 來源
  使用 HTTP。

本範例實作：

- **工具順序.** `ToolRouter::list_all()` 會按名稱排序工具
  (`handler/server/router/tool.rs`)，因此 `list_tools` 需手動編寫，以確保
  `create_basket` 排在 `add_document`之前。它會設定 `ttlMs: 0` 及
  `cacheScope: "private"`.
- **刻意設置的 `1900-01-01` 探測.** 使用 STDIO 時，用戶端會為一個請求覆寫
  `_meta` 為 `PeerRequestOptions::with_meta`。使用 HTTP 時，它會
  傳送原始 POST：SDK 傳輸層只會加入 `Mcp-Method` 僅適用於
  2026-07-28 或更新版本 (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **身分、副本及閘道.** axum 中介軟件會強制執行
  教學用權杖，並且只接受迴路 Origin。rmcp 會將 HTTP 請求複製
  `Parts` 至請求內容中，處理常式藉此讀取呼叫者。
  兩個副本及輪詢閘道使用 axum，而非 rmcp。
- **控制代碼.** 儲存區、24 位元組隨機控制代碼、五分鐘到期時間，以及
  100 個籃子的上限均位於 `Store`中，並透過 `Arc`.

本範例不會公開資源，因此不會檢查 `resources/read`
對缺少的資源是否傳回 `-32602` 。它亦不會測試 MRTR
`input_required` 結果、 `subscriptions/listen`，或 Tasks 擴充功能。rmcp
全部都有對應型別，但本課程不會驗證這些功能。

### Windows GNU 工具鏈注意事項

我們使用 `x86_64-pc-windows-gnu`進行驗證，因為 MSVC 工具鏈需要
Visual Studio Build Tools。使用 GNU 工具鏈時：

- 此 `windows-link` 相依項需要 `dlltool`，而它需要 Rust GNU 工具鏈未附帶的組譯器。工具鏈中的
  (`as.exe`) 會
  `dlltool` 從其自身資料夾執行，而非從 `as` 執行，因此請複製 MinGW-w64 `PATH`binutils
  及其 DLL `as.exe` (旁邊) 至
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`。重新執行時
  若將 `as.exe` 只放在 `PATH` 上，則會失敗並顯示 `CreateProcess`.
- MinGW `dlltool` 遇到超過 260 個字元的路徑時會失敗。若建置
  回報 `Can't open def file`，請設定較短的 `CARGO_TARGET_DIR`，例如
  `C:\t`。二進制檔之後會放在該處，而非 `target\debug`.

這些步驟僅適用於 Windows GNU 工具鏈。本範例未執行 Linux、macOS 及 MSVC
建置。

## 移植差異

以下是從 2025-11-25 時期的 rmcp 2.x 伺服器及用戶端，移至本
2026-07-28 範例時所作的變更。rmcp 3.0.0 是首個支援 2026-07-28 的版本。

- **用戶端啟動.** 在 rmcp 2.x 中， `client_config.serve(transport)` 會執行
  `initialize`，然後 `notifications/initialized`。本用戶端會呼叫
  `serve_with_lifecycle` 並使用
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  傳送 `server/discover` ，並選取伺服器所列首個優先版本。
  伺服器所列的版本。
- **握手.** 2025-11-25 工作階段只協商一次。2026-07-28 沒有
  握手。本伺服器只列出 2026-07-28，因此 rmcp 會拒絕舊版
  `initialize` 並附帶 `-32022`.
- **請求中繼資料.** 在 2025-11-25 中，工作階段會承載版本及
  功能。現在每個請求都會承載 `_meta` 協定版本、
  用戶端資訊及用戶端功能。伺服器會拒絕不支援的
  版本 (`-32022`) 或缺少欄位 (`-32602`).
- **HTTP.** 2025-11-25 伺服器會使用 `Mcp-Session-Id`、GET 串流及
  `with_stateful_mode`。本伺服器不會傳送工作階段標頭，而是使用
  `with_legacy_session_mode(false)` (由 `with_stateful_mode`) 更名而來，並且
  `with_stateless_protocol_metadata_required(true)`.
- **伺服器狀態.** 處理常式狀態以前會維持整個工作階段。在 HTTP 中，rmcp
  現在會為每個請求建立新的處理常式，因此籃子儲存區位於其
  外部。
- **工具結果.** `call_tool` 以前會傳回 `CallToolResult`。現在會
  傳回支援 MRTR 的 `CallToolResponse`; `.into()` 會將一個
  `CallToolResult`.
- **版本政策.** 版本以前是隱含的。現在
  `supported_protocol_versions()` 及 `get_info().with_protocol_version(...)`
  會指定 2026-07-28。用戶端使用 `Discover`，而非 `Auto`，因此舊版對等端
  會視為錯誤，而非靜默降級。

如需了解 `Discover` 及 `Auto` 如何選擇協定，請參閱
[Rust 移植指南卡](../../../20-migrate-legacy-peer/cards/rust.md)。若要
自行比較不同模式，請執行 `lifecycle` 範例並連接對等端：

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

預期會有 `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`。這些
模式包括 `initialize`, `discover`, `auto`，以及 `auto-pinned`。若要連接 HTTP
對等端，請傳入 `http <url>` 而非命令。

來源：

- [rmcp-v3.0.0 版本說明](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  及 [RMCP 3.0 移植指南](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 版本](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  及其 [變更記錄](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- 規格 [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  及 [Streamable HTTP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->