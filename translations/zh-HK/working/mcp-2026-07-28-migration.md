# MCP 2026-07-28 遷移清單

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**清單日期:** 2026-12-04.
**基準:** `752147d06c4577ba597d187625e29159ffa7b783`.
**狀態:** 清單涵蓋第 1 層遷移、第 2 層移除，以及第 3 層範例結果；
並非整個程式碼庫均已完成的證明。
第 1 層 (遷移) 結果記錄於
[第 1 層結果](#layer-1-outcomes-migration-pr)。實際刪除項目記錄於
的 [移除記錄](#removal-ledger) 及
[第 2 層結果](#layer-2-outcomes-removal-pr)。新的可執行範例及
其餘差距記錄於 [第 3 層結果](#layer-3-outcomes-feature-pr).

## 範圍與方法

在編輯任何程式碼庫檔案之前，已列舉全部 13,887 個受追蹤路徑。
已搜尋文字檔案（包括所有受追蹤的翻譯），查找所要求的
版本、生命週期、Roots、Sampling、Logging、傳輸、Tasks 及進度
模式。另行盤點依賴清單，不以關鍵字搜尋結果為準。
清單找到 77 個依賴清單、160 個英文課程/範例 README 或模組
Markdown 項目、156 個包含新舊協定詞彙的英文檔案，以及
55 個語言目錄中 2,896 個符合條件的已翻譯檔案。
這些是檔案數目，不是有問題範例的數目。

搜尋亦包括 `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`、工作階段儲存區、
黏性路由、 `roots/list`, `list_roots`, `listRoots`、roots 回呼/變更
通知、 `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`、資源訂閱、 `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`，以及由用戶端傳送至伺服器的進度。
擴充檔案類型亦包括筆記本、指令碼、依賴清單及鎖定檔。

大部分範例已在先前的變更中移植。搜尋到某個詞彙並不
能證明仍有舊式線路行為。例如，負面測試會確認已移除的
標頭不存在；Apps 課程有一個一般工具名為 `ping`；而 Java
使用 `initialize` 作為金鑰產生器。以上均不是協定 keep-alive。

## 權威來源及與要求的差異

分類範例前請先閱讀：

- [最終變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [已棄用功能登記冊](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [候選版本網誌](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDK 棄用項目](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [現有遷移課程](../01-CoreConcepts/mcp-2026-07-28.md)
- [最終版本規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [最終 MRTR 規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks 擴充功能](https://modelcontextprotocol.io/extensions/tasks)

| 要求的功能組別 | 已核實狀態及實作影響 |
| --- | --- |
| 握手、協定工作階段標頭、協定 keep-alive | 已從現代核心移除；保留負面測試及有意保留的相容性文件，而非積極建議使用。 |
| Roots、Sampling、Logging 功能 | 已棄用，並未移除；最早可移除日期為 2027-07-28 或之後的修訂版。新範例不得加入這些功能。 |
| Sampling 替代方案 | 規範登記冊建議直接使用 provider API。MRTR 會改變仍已棄用的 Sampling payload 的傳送方式；不會令 Sampling 成為仍在使用且未棄用的功能。優先採用現有的直接 provider 範例。 |
| Elicitation | 使用 MRTR。最終 `inputRequests` 值包含 `method` 及 `params`；不要照搬 RC 網誌中已過時的 `type`/`schema` 結構。 |
| Roots 替代方案 | 使用明確的工具引數、資源 URI 或伺服器設定。嵌入式 Roots 請求屬相容性支援，並非建議採用的新設計。 |
| 請求中繼資料 | 必須提供協定版本及用戶端功能；用戶端身分為 SHOULD，而非 MUST。這些範例會傳送身分資料，但這並非驗證。 |
| 探索及 HTTP 路由 | 實作探索；在 HTTP 標頭中反映方法及協定版本。 `Mcp-Name` 適用於具名操作，並非不加區分地適用於每個 RPC。 |
| 結果及快取提示 | 一般核心結果使用 `complete`；MRTR 使用 `input_required`。可快取的已完成探索/list/read 結果需要 `ttlMs` 及 `cacheScope`；並非每個結果都可快取。 |
| Tasks | 此擴充功能引入 `resultType: "task"`。應予保留，而非強制令每個回應都使用 `complete`。使用 get/update/cancel；已移除的 list/結果操作並非替代方案。 |
| 通知及串流 | 使用已選擇加入的 POST 回應訂閱以接收變更。進度由伺服器傳送至用戶端，並以請求為範圍。沒有獨立 GET 或事件重播/續傳。 |
| 記錄 | 優先使用語言的 logging 功能將記錄寫入 stderr，以及使用 OpenTelemetry。每個請求的協定記錄仍屬已棄用的相容性行為，不應作為新的可觀測性範例。 |
| 授權及結構描述 | 在兌換代碼前驗證已提供的 issuer；將憑證綁定至 issuer；優先採用 CIMD/預先登記而非 DCR。使用實際支援 JSON Schema 2020-12 的功能，包括本機參照及有界驗證。 |
| 字面上的零匹配審核 | 與保留翻譯、必要的歷史遷移報告/提示、負面測試及有效的嵌入式相容性 payload 不相容。報告原始匹配項並逐一分類例外；不要刪除有用的測試，亦不要改寫歷史以刻意達成零匹配。 |

已棄用登記冊所述「沒有功能遭移除」一事 *根據
生命週期政策* 並不否定變更記錄中列明的破壞性移除。
應以最終規格為準，而非歷史上的候選版本網誌。

## SDK 支援

已查閱版本資訊，而非單憑主要
版本推斷協定支援。支援下限與程式碼庫已測試的/固定目標版本是兩回事。
保留 [AGENTS.md](../AGENTS.md)要求的現有目標版本，而非
將已遷移的範例降級至首個支援版本。
本機編譯器或套件鏡像缺失，並不會令任何範例成為 LEGACY。

| SDK | 由版本資料確立的首個穩定支援版本 | 現有程式碼庫目標版本 | 注意事項 |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | 使用 `MCPServer` 及現代 `Client`；檢查實際探索流量。 |
| TypeScript/JavaScript 模組化 SDK | [2.0.0 核心](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) 及相符的模組化套件 | 2.4.0；Node adapter 2.1.2 | 舊版單體式/legacy adapter 並非目標。各套件的 adapter 版本各自獨立。 |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0，net10.0 | 驗證探索/每個請求的協商，而不只是套件參照。 |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | 使用 `io.modelcontextprotocol.modern`。版本資訊明確指出，現代用戶端擴充功能尚未支援。 |
| Spring AI | [已核實支援的版本 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | 明確的 `MODERN` 已出現在伺服器設定中。尚未獨立確定最早支援版本。 |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` 單獨使用仍會選取舊式生命週期；請明確使用探索生命週期。 |
| Inspector | [2.17.0 現行穩定版本](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | 此版本包含安全性修正。不要改用較舊的鏡像預設版本。 |

## 範例清單及決策

含大括號的路徑會列出同級資料夾，並非表示有其他未檢查的專案。
`ok` 表示靜態清單中未發現仍在使用的禁用功能；執行
狀態仍為 <strong>尚未驗證</strong> 直至下方記錄結果。支援的 SDK 版本並不代表
所有可選擴充功能均已實作。共用測試依賴清單沿用所屬範例的 SDK；僅使用雲端 SDK 的範例並非 MCP 伺服器 SDK。
僅使用雲端 SDK 的範例並非 MCP 伺服器 SDK。

| 檔案/資料夾 | 課程 | 語言/SDK | 使用的功能 | 狀態 (已移除/已棄用/可接受) | SDK 是否支援 2026-07-28？ (是/否 + 版本) | 決定 (遷移 / 移除 / 舊版 / 保留) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | 安全性 | TypeScript 模組化 SDK | 現代 HTTP、CIMD、issuer 檢查、明確 DCR 相容性 | 可接受 | 是，2.4.0 | 保留 |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | 第一個伺服器 | C#、Spring AI、Python、Rust、TypeScript | 探索、工具、stdio/HTTP、中繼資料 | 可接受 | 是，2.4.0 / 2.1.0，Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | 保留 |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | 用戶端 | C#、Java、Python、Rust、TypeScript | 現代探索及計算器呼叫 | 可接受 | 是，2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | 保留 |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | 用戶端清單 | C#、Java、Python、TypeScript | 測試套件涵蓋的現代用戶端範例 | 可接受 | 是，所屬測試套件固定版本 | 保留 |
| `03-GettingStarted/02-client/client_example_rust.rs` | 孤立的用戶端清單 | Rust | 舊版 `serve()` 及不存在的同級計算器路徑 | 已移除 | 是，rmcp 3.12.1 支援替代方案 | 移除：已在第 2 層完成；與可執行的 Rust 解決方案重複 |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | 模型用戶端 | C#、Java、Python、Rust、TypeScript | 直接 provider 整合及工具派送 | 可接受 | 是，所屬依賴清單使用現行目標版本 | 保留 |
| `03-GettingStarted/04-vscode/solution` | VS Code | 主機設定 | 啟動本機計算器 | 可接受 | 是，參照現代伺服器；主機支援另作處理 | 保留 |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#、Python | 現代本機傳輸 | 可接受 | 是，2.4.0 / 2.3.0 | 保留 |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | 現行模組化伺服器，但套件說明已過時 | 可接受 | 是，2.4.0 | 遷移：修正規格標籤並驗證可執行檔。 **已在第 1 層完成:** `package.json` 說明現已標示 2026-07-28；已驗證建置、原始 stdio 線路及 Inspector 2.17.0 (請參閱結果) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#、Python | 以請求為範圍的進度及無狀態呼叫 | 可接受 | 是，2.4.0 / 2.3.0 | 保留 |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | 現代用戶端、MODERN 伺服器、進度 | 可接受 | 是，2.2.0 / Spring AI 2.1.0 | 保留 |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | 明確探索、無狀態 HTTP | 可接受 | 是，3.12.1 | 保留 |
| `03-GettingStarted/07-aitk/solution` | 工具包作業 | Python 清單 | 計算器平方根工具 | 可接受 | 是，參照 Python 2.3.0 解決方案 | 保留 |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | 進階伺服器 | Python/TypeScript | 結構描述及低階工具處理常式 | 可接受 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | 本機 bearer 驗證 | Python/TypeScript | 受保護的現代端點 | 可接受 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT 實驗課 | JWT 程式庫，不含 MCP SDK | 權杖驗證練習 | 可接受 | 是，透過隨附的現代驗證範例；沒有獨立 MCP 依賴 | 保留 |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | 範圍限定驗證 | Python/TypeScript | JWT 存取權杖及現代工具 | 可接受 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/14-sampling/code/python` | 由用戶端擁有的模型請求 | Python | 嵌入已棄用 Sampling 的 MRTR、provider 回呼、直接 LLM 比較 | 已棄用 | 是，2.3.0；並非 SDK 不支援的例外 | 移除：已在第 2 層完成；已連結直接 provider 及 elicitation 替代方案 |
| `03-GettingStarted/14-sampling/solution/python` | 產品描述作業 | Python | 透過 MRTR 傳送相同的已棄用 Sampling payload | 已棄用 | Y，2.3.0 | 移除：已在第 2 層完成；有用的學習重點已保留在替代說明中 |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript；ext-apps | UI 資源、沙盒化 host、應用程式工具呼叫 | 可以 | Y，core 2.4.0；ext-apps 2.0.4 | 保留；須區分應用程式工具名稱與已移除的 core RPC |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps 啟動器 | npm wrapper | 啟動子專案 | 可以 | Y，透過子項 manifest | 保留 |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider SDK | 透過外部服務探索 Toolbox | 可以 | Y，MCP 2.3.0；未驗證即時服務 | 保留 |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | 計算器 | 六種主要語言 | 工具、探索、現代傳輸方式 | 可以 | Y，目前目標版本固定 | 保留 |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | 共用檢查 | C#、Node、Python | 現代功能的正向測試，以及對已移除方法的負向斷言 | 可以 | Y，所屬範例版本固定 | 只遷移與變更內容相關的測試/已移除的範例；保留負向斷言 |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | 實用部署 | C#/Aspire | 現代 HTTP 和服務預設值 | 可以 | Y，MCP 2.4.0；基礎架構專案沒有 MCP 相依項 | 保留 |
| `04-PracticalImplementation/samples/java/containerapp` | 內容安全 | Java/LangChain4j | 現代工具呼叫及外部安全 provider | 可以 | Y，已設定現代 client；provider 需要憑證 | 保留 |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | 實用伺服器 | JavaScript、TypeScript、Python | 現代工具/資源/提示 | 可以 | Y，2.4.0 / 2.3.0 | 保留 |
| `04-PracticalImplementation/pagination` | 分頁 | Python | 有界清單和游標 | 可以 | Y，共用 Python 2.3.0 測試套件 | 保留 |
| `05-AdvancedTopics/samples` 及根目錄 requirements | 共用進階測試套件 | Python | 明確控制代碼、MRTR elicitation、進度、直接 provider、佇列傳輸 | 可以 | Y，2.3.0 | 保留；另外擴展語言涵蓋範圍 |
| `05-AdvancedTopics/mcp-root-contexts` | 明確 context | Python 共用測試套件 | 明確引數/資源和已授權控制代碼，而非 Roots 功能 | 可以 | Y，2.3.0 | 保留：已是實用的替代方案 |
| `05-AdvancedTopics/mcp-sampling` | 直接透過 provider 生成 | Python 共用測試套件 | Provider Responses API，而非 protocol Sampling | 可以 | Y，2.3.0 | 保留：registry 建議的替代方案 |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | 現代受保護伺服器 | 可以 | Y，2.2.0 / 2.1.0 | 保留 |
| `05-AdvancedTopics/web-search-mcp` | 網絡搜尋 | Python 共用測試套件 | 搜尋工具和直接 provider 呼叫 | 可以 | Y，2.3.0 | 保留 |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Agent 整合 | Python/notebook | 本機 MCP bridge 和雲端邊界 | 可以 | Y，共用版本固定為 2.3.0；未驗證即時服務 | 保留 |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | 託管 agent | Provider/agent SDK | 外部 Toolbox 核准及工具搜尋 | 可以 | 沒有直接的 MCP server SDK；未驗證外部協定 | 保留，並明確保留服務版本注意事項 |
| `06-CommunityContributions/samples/python` | CSV 貢獻 | Python | 現代工具和有界 CSV 輸入 | 可以 | Y，2.3.0 | 保留 |
| `07-LessonsfromEarlyAdoption/samples/python` | 早期採用情境 | Python | 現代工具和隔離 provider 的測試 | 可以 | Y，2.3.0 | 保留 |
| `08-BestPractices/samples/python` | 最佳做法 | Python | 工具驗證、有界行為、現代 metadata | 可以 | Y，2.3.0 | 保留 |
| `08-BestPractices/reliability-sidecars/python` | 可靠性 sidecar | Python，沒有 MCP 相依項 | 應用程式層級的重試和冪等性 | 可以 | 沒有 wire SDK；可與現代伺服器一同使用 | 保留 |
| `09-CaseStudy/docs-mcp/solution/python` | 文件檢索 | Python | 現代文件工具和學習計劃 | 可以 | Y，2.3.0 | 保留 |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Editor 文件 | Host 設定 | VS Code 中的外部伺服器 | 可以 | 外部 host/未驗證伺服器行為 | 保留 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` 及根目錄 pyproject | 工作流程實驗 | Python | Browser/天氣/GitHub 工具、探索、明確核准 | 可以 | Y，2.3.0 | 保留 |
| `11-MCPServerHandsOnLabs/solution` 及 requirements-test | 資料庫/RAG 實驗 | Python | 現代工具、MRTR、已棄用的 protocol logging 呼叫 | 已棄用 | Y，2.3.0 | 將日誌輸出遷移至 stderr，並更新相依檢查/文件。 **已在第 1 層完成:** `sales_summary` 透過 `logging`將日誌輸出至 stderr；wire 測試、五份實驗 README 及 `VALIDATION.md` 已更新 (請參閱結果) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` 英文課程文字 | 課程內容 | 文件和內嵌程式碼片段 | 目前說明及歷史/棄用參考 | 可以 | 將所屬 SDK 表格套用至程式碼片段 | 遷移其餘建議/只調整導覽；保留準確警告 |
| `01-CoreConcepts/mcp-2026-07-28.md` | 變更內容 | 歷史比較 | 刻意保留的前/後 wire 範例 | 可以 | 不是可執行的舊版範例 | 保留；切勿刪除 |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | 歷史證據 | 文件 | 較早版本及已記錄的限制 | 可以 | 不可執行的範例 | 保留歷史；附加目前結果 |
| `translations/**`, `translated_images/**` | 生成的課程內容 | 生成的副本 | 較舊的 protocol 參考資料，包括已移除的英文課程 | 已棄用/已移除的參考資料 | 不要根據譯文推斷 SDK 支援情況 | 保持原狀；從受影響的英文來源重新生成 |

這份初始清單中沒有已確認使用不受支援 SDK 的 LEGACY 範例。
不要因為在這部機器上執行失敗
，就為具備現代功能的 SDK 加上錯誤的舊版橫幅。缺少功能支援的情況應列在差距表中。

## 移除記錄

第 2 層會從第 1 層基礎中刪除以下檔案。以下路徑是
歷史記錄，並非指向已不存在檔案的連結。受保護的
「變更內容」課程及生成的翻譯均維持不變。

| 實際移除或保留的項目 | 原因 | 替代內容 |
| --- | --- | --- |
| 刪除 `03-GettingStarted/02-client/client_example_rust.rs` | 舊版生命週期；與可執行的現代 Rust client 重複，而且沒有獨立的 manifest/測試項目；引用不存在的同層伺服器 | [現代 Rust 解決方案](../03-GettingStarted/02-client/solution/rust/README.md)；client 課程保留該連結，並新增替代說明 |
| 刪除 `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR 傳輸方式是現代的，但 Sampling 仍已棄用；直接 provider 比較與現有的生成教學重複 | [直接 provider 模型 client](../03-GettingStarted/03-llm-client/README.md), [直接生成](../05-AdvancedTopics/mcp-sampling/README.md)，以及 [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| 刪除 `03-GettingStarted/14-sampling/solution/README.md` 及 `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | 產品作業重複使用相同的已棄用功能，並依賴已刪除的 provider helper | [課程替代說明](../03-GettingStarted/14-sampling/README.md)；不保留重複作業或指向未來範例的失效連結 |
| 從以下位置移除教學章節和程式碼片段 `03-GettingStarted/14-sampling/README.md` | 舊文字錯誤地表示 MRTR 令 Sampling 成為現行功能 | 在現有路徑加入簡短替代說明，提供直接 provider、/現行 elicitation 及規範性棄用/變更記錄連結 |
| 刪除 `03-GettingStarted/tests/python/test_sampling.py`；只替換與功能無關的保護檢查 | 範例專用目錄/provider 檢查已沒有所屬範例；刪除無關的延續保護機制會令測試涵蓋範圍倒退 | [僅供測試的 elicitation fixture](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR 回歸測試](../../../03-GettingStarted/tests/python/test_mrtr.py)，以及現有的 [直接 provider 測試](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` 保留已驗證主體的綁定 |
| 獨立 Roots/Module 05 中 Sampling 課程的資料夾名稱 | 不屬於移除候選項目：內容已教授明確 context/直接 API | 保留目前的替代方案並釐清棄用說明 |
| Apps 應用程式工具的名稱 `ping` | 不是已移除的 core RPC；一般 `tools/call` 名稱由應用程式自行定義 | 保留 Apps 功能；如有需要，只作釐清或重新命名以免混淆 |

總共移除了 15 個檔案：Rust 清單、13 個第 14 課程式碼/文件
檔案，以及 Sampling 測試檔。課程路徑仍保留為簡短說明。
SDK 版本沒有變更；移除兩個過時 manifest 不代表升級版本。

修正指向本頁的導覽連結，涵蓋根目錄、 `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`、client 和進階伺服器課程、Apps
導覽、共用 Python 測試文件，以及目前的 `changelog.md`
項目。歷史變更記錄/稽核路徑的提及仍作為歷史記錄保留，不是有效的
連結或指示。 `.github/samples.json` 已不再註冊任何一個
已刪除的範例；文件程式碼片段檢查不再要求替代說明中出現 Python 程式碼圍欄
，而 CI 選取回歸測試會拒絕已停用的根目錄。

延續完整性、到期時間、請求/呼叫方綁定，以及相同內容重播
仍透過實際 SDK elicitation 進行涵蓋。僅供測試的 fixture 並非
新的缺口範例、生產環境核准系統，也不是第 3 層的替代方案。

## 課程地圖

語言欄指可執行的原始碼或示範程式碼片段，而非翻譯。
Module 03 一般支援 Python、TypeScript、C#、Java 和 Rust；其中的 JavaScript
計算器亦是主要範例。Module 05 主要使用 Python，另有 Java
OAuth 和 Python/C# 託管 agent。以下未列出的語言並不代表 SDK 有缺陷。

| Module/課程 | 概念 | 語言或形式 |
| --- | --- | --- |
| 00 簡介；詞彙表 | Hosts、clients、servers、術語 | 概念 |
| 01 核心概念；變更內容 | 工具/資源/提示、metadata、探索、歷史差異 | Python、JavaScript、C#、Java 程式碼片段；遷移圖 |
| 02 安全性；安全控制；最佳做法及快速參考頁面 | 授權邊界、prompt injection、信任、範圍 | 概念、TypeScript CIMD 範例 |
| 02 Azure Content Safety 和實作指南 | Provider 安全邊界 | 與實用範例連結的概念 |
| 03.01 第一個伺服器 | 工具和傳輸方式 | Python、TypeScript、C#、Java、Rust |
| 03.02 Client | 探索、工具清單/呼叫 | Python、TypeScript、C#、Java、Rust |
| 03.03 LLM client | 由 client 管理的直接 provider 整合 | Python、TypeScript、C#、Java、Rust |
| 03.04 VS Code | Host 設定 | JSON 和可執行伺服器連結 |
| 03.05 Stdio | 本機程序傳輸、stderr 規範 | Python、TypeScript、C# |
| 03.06 HTTP 串流 | 無狀態 HTTP、以請求為範圍的進度 | Python、C#、Java、Rust |
| 03.07 Toolkit | Host/模型實驗 | Python 作業和 host 指引 |
| 03.08 測試 | Wire 斷言和 provider mocks | 共用 Python、Node、C#、Java、Rust 測試套件 |
| 03.09 部署 | 無狀態部署和授權 | 概念 |
| 03.10 進階 | 低階工具和驗證 | Python、TypeScript |
| 03.11 簡易驗證 | Bearer/JWT 存取權杖、範圍 | Python、TypeScript |
| 03.12 Hosts | Host 專屬設定 | JSON 和指引 |
| 03.13 Inspector | 工具探索、執行、除錯 | Inspector 指令 |
| 03.14 Sampling 替代說明 | 直接 provider 和 elicitation 參考資料；第 2 層已移除已棄用的教學 | 僅供參考；沒有可執行的 Sampling 示範 |
| 03.15 Apps | UI 資源、工具、沙盒化 host | 僅限 TypeScript |
| 03.16 Foundry Toolbox | 外部 Toolbox 工具 | Python；需要雲端 |
| 03.17 無狀態核心 | 探索、metadata、明確控制代碼、輪流處理的 listeners、私有快取提示 | Python、TypeScript、C# |
| 03.18 多次往返輸入 | Elicitation、使用者決定、受保護狀態、重試 ID、重播限制 | Python、TypeScript、C# |
| 03 計算器 | 工具實作、錯誤、現代 wire 檢查 | Python、TypeScript、JavaScript、C#、Java、Rust |
| 04 實用實作；分頁 | 工具/資源/提示、內容安全、部署、分頁 | Python、TypeScript、JavaScript、C#、Java；Python 中的分頁 |
| 05.01 整合 | Provider 邊界 | 共用 Python |
| 05.02 多模態 | 具型別的圖像/音訊/文字內容 | 共用 Python |
| 05.03 OAuth | 受 OAuth 保護的現代 MCP | Java/Spring AI |
| 05.04 明確 context | 允許清單中的引數、資源 URI、會過期的控制代碼 | 共用 Python |
| 05.05 路由 | 應用程式路由；header 指引 | 共用 Python；沒有可執行的 header gateway |
| 05.06 直接生成 | 直接 provider API、預算、失敗處理 | 共用 Python |
| 05.07 擴展規模 | 副本與應用程式狀態 | 概念性；沒有可執行的輪詢範例 |
| 05.08 安全性 | 逐項操作授權 | Python 連結及指引 |
| 05.09 網絡搜尋 | 由提供者支援的工具 | Python |
| 05.10 即時串流 | 有界進度/取消 | 共用 Python；沒有可執行的訂閱範例 |
| 05.11 即時搜尋 | 具上下文意識的查詢 | 共用 Python |
| 05.12 Entra | 身分識別與授權 | 指引；雲端界線 |
| 05.13 Foundry 代理程式整合 | MCP 橋接與提供者隔離 | Python/筆記本 |
| 05.14 上下文工程 | 上下文預算與檢索 | 共用 Python |
| 05.15 自訂傳輸 | 承載實際 MCP 訊息的程序內佇列 | Python |
| 05.16 通訊協定功能 | 探索、MRTR 引導、進度、快取提示 | 共用 Python |
| 05.17 對抗性代理程式 | 共用工具、對立的推理角色 | 共用 Python |
| 05.18 託管代理程式 | 工具箱探索、核准、工具搜尋 | Python、C#；需要雲端 |
| 06 社群 | 貢獻設計及有界 CSV 工具 | Python |
| 07 早期採用；Microsoft 伺服器 | 情境取捨及主機/服務界線 | Python 情境及概念性指引 |
| 08 最佳做法；可靠性側車 | 驗證、重試、冪等性、取消 | Python |
| 09 個案研究索引 | 正式環境模式及注意事項 | 概念性 |
| 09 Azure DevOps/YouTube | 外部自動化及寫入核准 | 概念性/外部 |
| 09 API Management | API 至工具閘道 | 外部/雲端指引 |
| 09 Docs MCP，情境 1–3 | 檢索、學習計劃、編輯器整合 | Python 及主機設定 |
| 09 Publora | 遠端發佈及授權 | 外部服務指引 |
| 09 旅遊代理程式 | 代理程式協調 | 外部範例指引 |
| 10 實驗 1 | 模型及主機 | 工具套件設定 |
| 10 實驗 2 | 瀏覽器工具及模型用戶端 | Python |
| 10 實驗 3 | 天氣伺服器及 Inspector | Python |
| 10 實驗 4 | 已授權 GitHub/VS Code 自動化 | Python |
| 11.00 簡介 | 資料庫整合 | Python 共用零售方案 |
| 11.01 架構 | 存放庫/提供者界線 | Python 共用零售方案 |
| 11.02 安全性 | 商店授權及租戶隔離 | Python 共用零售方案 |
| 11.03 設定 | 相依項及本機服務 | Python、SQL、容器 |
| 11.04 資料庫 | 結構描述、資料列安全性、向量 | SQL |
| 11.05 MCP 伺服器 | 現代生命週期及 MRTR | Python |
| 11.06 工具 | 有界零售查詢 | Python |
| 11.07 語意搜尋 | 嵌入界線及檢索 | Python、PostgreSQL/pgvector |
| 11.08 測試 | 通訊協定及資料庫整合 | Python |
| 11.09 VS Code | 本機主機設定 | JSON |
| 11.10 部署 | 受保護的遠端界線 | 指引；本機範例使用 stdio |
| 11.11 監察 | 應用程式記錄及指標 | Python；通訊協定記錄需要遷移 |
| 11.12 最佳做法 | 授權、故障處理、操作 | Python 共用方案 |
| 12 工具；12.01 Copilot 應用程式 | 主機設定及工具核准 | 設定及指引 |

## 差距分析

P1 是核心伺服器/用戶端正確性，以及取代已移除的教學內容。
P2 是選用擴充功能、操作深度及額外語言的功能對等。
P3 是補充教學內容。建議路徑在實際建立前並非連結。
全存放庫來源搜尋未找到明確可執行的 `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`，或 JSON Schema `2020-12` 練習。
SDK 隱含支援不等於有課程實際練習該功能。

| 概念 | 目前涵蓋？ (位置) | 缺口 | 建議範例 | 目標模組 | 語言 | 優先級 (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| 無狀態請求及明確控制代碼 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，於第 3 層新增 | 三種語言均已補足；分散式持久化仍不在範圍內 | 共用應用程式儲存區、明確購物籃控制代碼、兩個監聽器，不設親和性 | 03 | Python、TypeScript、C# | P1 |
| 探索及版本選擇 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，於第 3 層新增 | 三種語言均已補足；CI 已驗證 Python 的確切固定版本 | 實際 STDIO 探索、不支援的開啟版本錯誤、HTTP 復原、僅使用現代版本的 SDK 用戶端 | 03 | Python、TypeScript、C# | P1 |
| MRTR 引導 | [03.18](../03-GettingStarted/18-multi-round-trip/README.md)，於第 3 層新增 | 三種語言均已補足；CI 已驗證 Python 的確切固定版本 | 非敏感的使用者輸入、接受/拒絕/取消、受保護狀態、精確回顯及全新 ID | 03 | Python、TypeScript、C# | P1 |
| Roots 替代方案 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，於第 3 層新增 | 三種語言均已補足 | 將允許清單中的文件鍵作為一般引數；不接受任意路徑或 Roots 能力 | 03 | Python、TypeScript、C# | P1 |
| Sampling 替代方案 | 03.03 的直接提供者用戶端；05.06 的生成； [替代說明](../03-GettingStarted/14-sampling/README.md) | 透過重用及新增跨語言使用者輸入/上下文連結補足 | 不重複建立 Sampling 負載範例；MRTR 不會令 Sampling 取消棄用 | 03 及 05 | 現有 Python、TypeScript、C#、Java、Rust 用戶端 | P1 |
| 變更訂閱 | 通訊協定串流課程中的文字說明/沒有可執行的選擇加入串流、確認、通知標記、斷線清理 | Python、TypeScript、C | `mcp-subscriptions` | 05 | 完成來源驗證後# P2 | Tasks 擴充功能 |
| 核心概念及遷移課程中的文字說明 | 沒有可執行的持久工作 | 取得/更新/取消生命週期/並明確協商擴充功能及處理終結錯誤 | `mcp-tasks` Python、TypeScript、C | 05 | 完成來源驗證後；已確認 Java 2.2 現代用戶端擴充功能缺口# P2 | MCP Apps |
| 可執行的 TypeScript 伺服器 | 03.15 的主機/Python | C/功能對等及主機矩陣# 擴充現有課程，而非再複製一份 TypeScript 課程 | Python、C | 03.15 | 只在確認擴充功能 SDK API 後才加入# P2 | 快取範圍及路由標頭 |
| 閘道及線路檢查 | [03.17](../03-GettingStarted/17-stateless-core/README.md) 標頭一致性 | 已涵蓋 private 零 TTL 提示；快取命中隔離仍延後處理/不實作快取，也不聲稱已測試快取重用 | Python、TypeScript、C | 03/05 | P2# | OpenTelemetry 及 stderr |
| stderr 記錄器及監察文字說明 | 沒有追蹤上下文傳播練習；零售範例仍會輸出已棄用的通訊協定記錄 | ，明確 | `mcp-observability`上下文加上 stderr 擷取 `_meta` Python、TypeScript、C | 05 | 完成來源驗證後# P2 | 加強授權 |
| TypeScript CIMD 範例及簽發者測試 | 其他語言的功能對等；不能假設已測試外部驗證服務 | 擴充現有驗證課程，而非重複建立課程 | Python、C | 02 | 確認驗證 SDK 支援後# P2 | 完整 JSON Schema 2020-12 |
| 一般產生的結構描述 | 沒有專門示範 | 組合及非物件輸出 `$defs`/`$ref`/使用僅限本機的參照解析及驗證限制 | `mcp-json-schema` Python、TypeScript、C | 05 | 完成來源驗證後# P2 | 遷移前 |
| 遷移後/受保護的 01「變更內容」課程 | 沒有可執行的並排遷移差異 | 在證實替代範例可行後，於現有課程加入附註差異 | 先使用 Python；不要恢復舊有建議 | 01 | P3 | 驗證計劃及證據 |

## 已完成盤點

**完整掃描已追蹤檔案、SDK 資訊清單、英文主題地圖、:** 官方規格比對，以及版本說明支援檢查。
第 1 層執行證據
**記錄於:** 第 1 層結果
[。第 1 層未有](#layer-1-outcomes-migration-pr)變更的範例並未重新執行，而先前的存放庫測試聲稱並非最新
證據。
初步環境探索只找到 Windows Store Python 啟動器；PATH 中沒有

Node
npm/Java/Maven/Rust 指令，而 .NET 啟動器回報沒有已安裝的/SDK。Python 盤點嘗試未有啟動 Python 程序，已停止；已完成的盤點使用 PowerShell
而非 .NET。
遇到具體的缺少工具問題後，嘗試隔離式佈建工具，不要更改共用機器設定。不要把無法使用的執行階段歸咎於/沙盒，也不要錯誤標記範例為 LEGACY。
每個已變更或
新增的範例都要記錄：確切 SDK
執行階段、建置

測試指令、/結束代碼、通訊協定/版本錯誤、請求中繼資料、/、快取提示、
其公開功能，以及 Inspector 2.17.0 結果。遇到棄用警告即判定失敗。/對原始 HTTP，驗證必要標頭及不存在通訊協定工作階段狀態。 `resultType`只在測試中模擬提供者界線；另外匯報即時提供者檢查。
清理驗證期間啟動的每個程序。
在英文版及各翻譯版本中執行本機連結目標及片段驗證，並將既有翻譯錯誤與回歸問題分開。翻譯檔案
不得手動修復。外部連結可用性是獨立的網絡
檢查；只檢查語法的 Markdown grep 並非連結檢查工具。

只要任何類別仍未檢查或檢查失敗，就不要聲稱沒有失效連結。
第 1 層結果
遷移 PR
日期：2026-12-04。分支
所作變更

## 路徑 (變更)

原因 `leestott-migrate-samples-mcp-2026-07-28`.

### 記錄

| 透過 Python | stderr | 而非 |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` 通訊協定 Logging 能力已於 2026-07-28 棄用；SDK 輔助程式在基線執行時發出 `sales_summary row_count=<n>` 4 個警告 `logging` (在測試伺服器進入點中的呼叫) 令 stderr 行可在線路測試中觀察到 `ctx.session.send_log_message` | fixture 擷取 stderr； `MCPDeprecationWarning` (斷言沒有) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | 即使有 `logging.basicConfig(level=logging.INFO)` ，亦會斷言 stderr 行存在，並斷言重試不會傳送記錄通知 | 取代原本對收到通訊協定記錄通知的斷言 |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` 課程文字現指出操作員記錄會送往 stderr，並不會發出通訊協定記錄通知； `test_wire_mrtr_and_stderr_logging` 展示一個 `notifications/message` pytest 指令 `io.modelcontextprotocol/logLevel: info`保持英文課程內容與程式碼一致 | 已更新的列及「2026-12-04 重新驗證」小節 |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | 記錄偏差及證據 `08-Testing` 寫作 2026-07-28 `-W error` 實際是 2025-11-25 | 過時標籤；程式碼已使用 |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | 搭配 | 新增「2026 年 12 月 4 日」項目 |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` 重大變更的存放庫慣例 (SDK 版本升級) | 沒有。所有資訊清單均已符合 AGENTS.md 目標固定版本 `serveStdio` Python `legacy: "reject"` |
| `changelog.md` | 2.3.0、TypeScript 2.4.0（Node adapter 2.1.2）、C | net10.0 上的 2.4.0、Java SDK |

### 2.2.0（Spring AI 2.1.0）、

3.12.1、Inspector 2.17.0 (。上方 SDK 表中的支援最低版本會另外列出，沒有任何版本降級。 `mcp`
已驗證的進入點# 靜態審查，無需變更
範疇 `rmcp` 證據)結果
TypeScript

### JavaScript 用戶端 (固定至 2026-07-28)

| 現代版本；無需變更 | TypeScript | JavaScript stdio 伺服器 |
| --- | --- | --- |
| 現代版本；無需變更/TypeScript | `versionNegotiation` JavaScript HTTP 伺服器 | 每個請求使用獨立傳輸 |
| 現代版本；無需變更/C | `serveStdio(..., { legacy: "reject" })` | 每個用戶端均設定 |
| ；HTTP 伺服器使用/現代版本；無需變更 | `createMcpHandler` Java | 每個匯入均為 |
| ；Spring AI 伺服器選用# | 現代版本；無需變更 `McpClientOptions { ProtocolVersion = "2026-07-28" }`Rust stdio 伺服器 `WithHttpTransport(o => o.Stateless = true)` | 它們呼叫 |
| 但覆寫 | 為 `io.modelcontextprotocol.modern.*`僅限如此。在 rmcp 3.12.1 中 `MODERN` | 回應 |
| ，接受第一個包含完整內嵌 (`01-first-server/solution/rust`, `samples/rust`) | 的請求，並拒絕 `.serve(stdio())` 因為 `supported_protocol_versions()` 找不到可透過交握完成的版本。盤點中有關 `[V_2026_07_28]` 的注意事項適用於用戶端一側。 `serve_server_with_ct_inner` 根據來源判讀為現代版本； `server/discover`未經執行驗證 `_meta`未佈建 Rust 工具鏈；沒有變更 Rust 檔案。 `initialize` 無 `negotiate_protocol_version` 無 `serve()` 無 | 無 <strong>無</strong> (無) |
| Python `docs_client.py` | 預設為 `PROTOCOL_VERSION` 配合真正的 `send_discover`; `--legacy-server` 明確外部端點需選擇啟用，會輸出 stderr 提示，並在內置示範中遭拒 | 有意保留的相容性選項；沒有變更 |
| Python `ClientSession(*streams)` 於 `05-AdvancedTopics/samples/queue_transport.py` | 執行時使用 `python -W error`：探索功能會列出 2026-07-28， `tools/list` 並 `tools/call` 成功，退出碼為 0 | 現代；沒有變更 |
| 孤立的 `client_example_rust.rs`，lesson-14 採樣資料夾 | 未觸及 | 屬於移除層 |

### 驗證證據

主機執行環境已配置在隔離的工作階段資料夾中；沒有共用
環境受到變更。Python 3.13.17 (官方 NuGet 套件)，Node 26.14.0
(已對照官方版本驗證 SHA-256 `SHASUMS256.txt`) 和 npm 11.21.3。

| 檢查 | 指令 (從所述目錄執行) | 結果 |
| --- | --- | --- |
| 修正前的 Labs 基準 | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` 於 `11-MCPServerHandsOnLabs/solution` | 39 項通過、1 項略過、4 項 `MCPDeprecationWarning` 來自 `server.py:99` |
| 篩選器捕捉到舊程式碼 | 使用還原的舊 `server.py` 已還原 | 4 項失敗 |
| 修正後的 Labs | 相同指令 | 39 項通過、1 項略過，沒有警告 (最終執行時間為 2026-12-04 16:42 UTC) |
| Labs 安裝及編譯 (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | 沒有損壞的 requirements；退出碼為 0 |
| TypeScript stdio 建置 | `npm ci` 然後 `npm run build` 於 `03-GettingStarted/05-stdio-server/solution/typescript` | 退出碼為 0 |
| TypeScript stdio 線路 | 透過 stdio 傳送原始 JSON-RPC | `server/discover` 傳回 `resultType: "complete"` 使用 `supportedVersions: ["2026-07-28"]`; `tools/list` 和 `tools/call` 成功； `ping` 並 `initialize` 傳回 -32601；stdout 只有純 JSON-RPC |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI， `--protocol-era modern`, `tools/list` 和 `tools/call` | 成功 |
| Queue 傳輸範例 | `python -W error queue_transport.py` 於 `05-AdvancedTopics/samples` | 退出碼為 0 |
| Markdown lint | `markdownlint-cli2` 對 7 個已更改的 Markdown 檔案執行，並與基準比較 | 修正前後均有 351 項；沒有新增項目 (全部為既有項目，主要是 MD013/MD022/舊有項目中的 MD032 `changelog.md` 項目) |
| 本機連結及片段 | 針對 7 個已更改的 Markdown 檔案執行的指令碼 | 已檢查 80 個本機連結，0 個缺失，0 個片段錯誤 |

### 未驗證項目及阻礙

- **Labs 資料庫測試.** 有一項測試被略過，因為 `TEST_DATABASE_URL` 未設定。沒有可用的實際 PostgreSQL/或 pgvector。
- **本機 `httpx2` 版本固定.** `requirements-test.txt` 固定為 2.17.0；唯一可連線的索引 (是過時的 Microsoft 套件 proxy) 最高只到 2.16.2，而且 `files.pythonhosted.org` 此主機與其進行 TLS 握手時失敗。本機 Labs 套件使用 2.16.2 執行。沒有使用略過 TLS 驗證的旗標，也沒有進行全域安裝。 **協調人回報的上游 CI 更新:** [第 1 層 Linux Labs 工作](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) 已安裝確切版本 `mcp==2.3.0` 和 `httpx2==2.17.0`; `python -m pytest -q` 回報 `39 passed, 1 skipped in 3.00s` 於 `2026-12-04T16:51:34.6614726Z`。這解決了 CI 中離線執行固定版本 Labs 的問題，但沒有解決本機鏡像的限制。
- **Labs 伺服器的 Inspector.** 本次變更沒有重新執行；較早記錄的執行結果位於 `VALIDATION.md`。stdio 線路測試會測試相同的行為。
- **Inspector 網頁模式.** Inspector 2.17.0 預設使用舊版協定時期，因此，除非 `--protocol-era modern` 有傳入 `npm run inspector` ，否則會拒絕使用即席 CLI 指令連線至僅支援現代協定的伺服器。現有的 scripts 和 README 均未更改；使用者可在 UI 中選擇現代協定時期。僅記錄為觀察結果。
- **TypeScript stdio 版本固定.** `serveStdio` 會將連線固定至首個請求的版本。若無效的 `protocolVersion` 作為首個請求，會傳回 -32022；但在有效的首個請求之後，不會拒絕不同版本。這符合 TypeScript SDK 2.4.0 遷移說明，並非範例中的缺陷。
- **第 1 層未執行:** Java、C# 和 Rust 範例 (沒有配置 JDK/Maven、.NET SDK 或 Rust 工具鏈，而且這些程式碼均未更改)，以及第 1 層未觸及的範例套件。不要將這些情況解讀為支援缺口或 LEGACY 狀態。
- **儲存庫連結基準 (由協調人回報).** 已檢查 8,375 個受追蹤的 Markdown 檔案及 36,470 個本機目標候選項目，並篩除 56 個行內程式碼誤報。本機目標缺失數：英文 0 個，生成的翻譯 2,413 個 (例如 `translations/ar/01-CoreConcepts/README.md:71` 至 `./mcp-2026-07-28-release-candidate.md`，以及 `translations/ar/02-Security/README.md:492` 至 `./mcp-security-best-practices-2025.md`)。這些問題早於本次工作，不能手動編輯。外部 HTTP 連結 (共有 54,630 個) 出現次數，另有 973 個帶片段的連結未經檢查，因此不會聲稱整個儲存庫「沒有失效連結」。

### 已分類的 grep 例外

刻意不產生字面上的零匹配 grep 結果。受保護的遷移課程以外，剩餘的匹配項包括：
：

- 確認 `Mcp-Session-Id` 不存在的否定斷言： `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`，以及 Java 和 Rust 測試。
- `05-AdvancedTopics/tests/test_advanced.py:195`，其斷言 `ping` 和 `logging/setLevel` 會遭拒。
- 歷史或說明性 `2025-11-25` 中的文字 `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` 和 `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` 和 `03-GettingStarted/tests/python/test_sampling.py` 在第 1 層時仍存在；兩者均在第 2 層移除。
- 所有 `translations/` 內容均會重新生成，而非直接編輯。

### 需要重新生成翻譯的英文檔案

只有 Markdown 會翻譯。 `translations/` 未有修改。

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

非 Markdown 變更 (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) 以及這份工作報告無須重新生成。

## 第 2 層成果 (移除 PR)

日期：2026-12-04。分支 `leestott-mcp-invalid-sample-removals`.
基礎版本： `leestott-migrate-samples-mcp-2026-07-28` 位於
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

該 [移除紀錄](#removal-ledger) 記錄每項實際刪除及其
替代項目。沒有 SDK 升級、課程新範例或手動翻譯修改。

### 移除項目的驗證證據

本機執行環境：隔離的 CPython 3.13.17；MCP 2.3.0、pytest 9.2.0、
PyJWT 2.15.1、python-dotenv 1.2.2、OpenAI **3.60.0**, 及 httpx2 **2.16.2**.
供應商版本是用作診斷的替代版本，並非儲存庫所固定的
OpenAI 3.61.0 版本；請參閱下方的限制。沒有降低任何資訊清單中的版本。
Node 26.14.0 直接執行快取中的 Inspector 2.17.0 啟動器，並將
`MCP_CATALOG_PATH` 限定於工作階段產物，而非使用者的家目錄。
除非另有說明，以下指令均從儲存庫根目錄執行。

| 檢查 | 指令或證據 | 結果 |
| --- | --- | --- |
| 針對性延續/auth 回歸測試 | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 項通過，用時 4.20 秒；沒有警告 |
| 仍保留的 Module 03 Python 套件 | 使用相同警告旗標執行，並加入 `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 項通過，用時 39.72 秒；使用真實 SDK 的 stdio/HTTP，直接供應商邊界已模擬，沒有警告 |
| 收集、相依項目、語法 | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 收集到 47 項；沒有損壞的 requirements；退出碼為 0 |
| 套件選取及登錄 | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 項通過；選出 30 個可執行的套件根目錄；沒有已退役的範例根目錄 |
| 現有的最新 MRTR 替代方案 | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | 退出碼為 0； `Protocol: 2026-07-28 complete`，七個工具、資源/提示結果， `beginner brief about weather`，三項觀察 |
| Inspector、僅供測試的 fixture | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`；以 `--method tools/call --tool-name list_records` | 列出 `record` 及 `list_records`；傳回空清單， `isError: false`；退出碼為 0 |
| Inspector、仍保留的 MRTR 伺服器 | 相同 `tools/list` 指令，使用 `05-AdvancedTopics/samples/advanced_server.py` | 七個現有工具；退出碼為 0。SDK 用戶端測試有測試互動式 elicitation/而非此 CLI 呼叫 |
| 所有英文本機連結及錨點 | 唯讀 `md_link_audit.py --english` 來自第 1 層工作階段，JSON 報告則位於本工作階段 | 177 個英文 Markdown 檔案、1,696 個本機連結、0 個缺失目標、0 個片段錯誤；未擷取 1,061 個外部連結 |
| 整個儲存庫的本機目標 | 協調人的行內/PowerShell 參考審核，在暫存刪除項目後執行 | 8,372 個 Markdown 檔案、36,370 個本機目的地候選項目；英文缺失數為 0，生成的翻譯缺失數為 2,468 |
| 受保護檔案及刪除項目 | `git diff --cached --exit-code` 翻譯、已翻譯圖片、What's Changed 課程，以及兩個 Module 05 替代課程；並檢查所有已刪除路徑是否存在 | 受保護內容未更改；已刪除的目標不存在 |

保留的涵蓋範圍：中期 `input_required` 及已完成的結果、探索功能、
快取提示、不支援版本錯誤、缺少 elicitation 功能、
遭竄改的/過期狀態、已更改引數、錯誤工具重用、已驗證的
主體綁定、已接受的/已拒絕的/已取消輸入，以及相同的重播。
原始授權重試現在會使用新的 JSON-RPC ID。現有的否定
線路斷言（檢查已移除的標頭）/方法仍然保留。

### 移除項目的剩餘限制

- **Markdown lint 尚未通過.** 預設 `markdownlint-cli2` 針對十個
  已更改的 Markdown 檔案執行後回報 757 項，較第 1 層基準多 747 項。只有 MD013
  80 欄行長度規則 (出現在新增行，主要是) 必要的清單
  證據表格；沒有新增非行長度規則的失敗項目。/儲存庫要求行長度合理，而非設有硬性上限。現有
  格式沒有在此移除層中重新編寫。
  精確的本機相依項目組合：未驗證
- **已配置的套件 proxy.** 提供的 OpenAI 版本最高只有 3.60.0，因此安裝未更改的
  需求時會失敗。直接連線 PyPI 時，與
  `openai==3.61.0` 的 TLS 握手也會失敗。47 項測試使用診斷用的 OpenAI 3.60.0；
  `files.pythonhosted.org`這不能證明供應商固定版本可用。沒有使用不安全的 TLS 覆寫、
  更改共用電腦設定或修改儲存庫版本固定。
  生成的翻譯需要重新生成
- **缺失的 2,468 個本機.** 目標包括基準中的 2,413 個目標，以及
  55 個新增的過時連結 <strong>仍然連結至</strong>:
  `translations/<language>/03-GettingStarted/02-client/README.md` 。英文用戶端原始碼現在會指向可執行的解決方案。請重新生成
  全部 55 個對應項目，而非手動編輯或保留錯誤的程式碼替身。 `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  連結範圍
  整個儲存庫的正規表示式審核不會擷取其 54,491 個
- **外部連結候選項目，也不會驗證其 981 個帶片段的候選項目。.** 獨立的英文審核會驗證本機 Markdown 片段，但不會驗證所有
  已翻譯的錨點或完整渲染的網站。由於較早篩除了行內程式碼誤報，
  候選項目數與初始審核不同。
  這表示英文本機參照中沒有失效項目，而非整個儲存庫均沒有失效項目。
  未更改範例的執行環境
  Rust、Java 和 C
- **未在本機執行；.** 沒有安裝相應的 SDK，而且其原始碼未有更改。# 實際供應商呼叫和雲端授權仍屬
  未驗證
  ，因為沒有 **憑證。新 fixture 僅供測試使用，並非可部署的新課程。** 憑證
  。新 fixture 僅供測試使用，並非可部署的新課程。
- **刻意不聲稱搜尋結果為零.** 已移除功能的字詞
  仍會出現在負面測試、歷史記錄、棄用說明、
  受保護的 what's-changed 課程、不可變更的翻譯，以及 Apps
  工具名稱中。已刪除啟用中的第 14 課 Sampling 實作；名稱
  沒有為了製造零搜尋結果而刻意隱藏。

### 第 2 層重新產生所需的英文來源

請為下方列出的產生語言重新產生這些已變更的英文來源；
不要手動編輯已翻譯檔案：

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

透過翻譯工作流程協調或移除這些已刪除來源的過時產生版本
：

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

這份工作報告和非 Markdown 的測試/設定/檔案不
需要重新產生翻譯。現有產生連結可繼續維持過時狀態，
直至該工作流程執行；本 PR 沒有假裝已修正這些連結。

### 翻譯清理請求：受阻

後續請求要求刪除過時翻譯。追蹤路徑檢查
發現 **165 個確實已失去來源的翻譯檔案**: 上述三個已刪除的英文
README 路徑在全部 55 種產生語言中都有對應檔案。
55 個已翻譯的第 14 課根目錄 README 仍有英文來源， (即
取代說明)；另有 55 個客戶端課程含有過時的 Rust
連結。這 110 個檔案需要重新產生，而不是整個檔案刪除。

本分支上沒有文件所述的 Co-op Translator 工作流程：
`.github/workflows/` 只包含 `samples-ci.yml`。儲存庫目前啟用的
工作流程清單中也沒有翻譯/清理工作流程。因此，
無法執行自動清理。沒有手動編輯產生檔案，也沒有使用
刪除指令碼作為替代方案。儲存庫維護者需要恢復已核准的
翻譯流程，以協調處理 165 個失去來源的檔案並
重新產生受影響的來源；本 PR 不聲稱已完成這些工作。

## 第 3 層成果 (功能 PR)

日期：2026-12-04。新範例使用儲存庫現有的目標版本固定值，而
非降級至首次支援版本下限。沒有編輯任何產生的翻譯。

### 無狀態核心範例

新增 [03.17](../03-GettingStarted/17-stateless-core/README.md) Python、
TypeScript 和 C# 伺服器及 SDK 用戶端。兩個獨立的 HTTP 監聽器
共用有界的程序內儲存區；第三個監聽器以輪流方式轉送。
這證明了跨監聽器控制代碼可用，並不代表分開程序的持久儲存。
所有監聽器都只限 loopback。公開教學用憑證並非真正
驗證機制，而 `clientInfo` 不會提供擁有者。

| 實作 | 新增固定版本 | 建置/執行證據 | Inspector 2.17.0、現代 STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0；uvicorn 0.54.0；httpx2 2.17.0 | 在 Python 3.13.17 上五項測試均通過，並使用 `-W error`；本機 httpx2 為 2.16.2，因此使用精確固定版本的 HTTP 驗證 <strong>未經驗證</strong> | `tools/list` ，而且 `tools/call create_basket` 在相同診斷環境中通過 |
| TypeScript | 模組化用戶端/伺服器/core 2.4.0；node adapter 2.1.2；zod 4.6.7；TypeScript 6.0.3 | `npm run build`；在 Node 26.14.0 上五項測試均通過 | `tools/list` 並且 `tools/call create_basket` 已通過 |
| C# | ModelContextProtocol / AspNetCore 2.4.0；net10.0 | SDK 10.0.404 建置：零警告/錯誤；五項測試均通過 | `tools/list` 並且 `tools/call create_basket` 已通過 |

各語言 README 中列有指令。共用標準程式庫測試驅動程式
會執行實際的 SDK 實作，並記錄實際的 SDK 用戶端 HTTP
流量。它會驗證探索、每個要求中的中繼資料、相符的路由
標頭、 `complete`、私有/零 TTL 的工具清單提示、穩定的工具排序、
不支援的版本 (`-32022`)、缺少中繼資料 (`-32602`)、具名標頭
不相符 (`-32020`)、跨複本延續、拒絕錯誤擁有者、拒絕不允許的
文件索引鍵、冪等新增，以及本機 HTTP 邊界拒絕。
全新的 STDIO 程序會獨立測試開啟版本的拒絕情況。

審查發現 TypeScript 閘道有錯誤，被測試記錄器的
標頭正規化掩蓋。直接傳送分塊要求，在修正前重現了 HTTP 500。
閘道現在會移除傳入的 `Transfer-Encoding` 標頭
以及 `Content-Length` ，然後轉送其緩衝的本文，並使用 `fetch`.
共用的跨複本測試會直接透過全部三個閘道傳送真實的分塊建立及延續
要求，不經過記錄器。

Python 精確固定版本還原因設定的 Proxy 僅提供
httpx2 2.16.2 而失敗。透過 PyPI 安全重試找到 2.17.0，但與 files.pythonhosted.org 的 TLS
交握失敗。沒有降低固定版本，也沒有停用 TLS 驗證。其後精確固定版本的 CI
通過，詳情如下。Inspector 的 C# 關閉記錄
包括取消其自動訂閱；指令以零狀態碼結束。
這不是棄用警告，也不是經測試的訂閱課程。

### 多輪往返範例

新增 [03.18](../03-GettingStarted/18-multi-round-trip/README.md) 於相同三種
語言，並使用相同的 SDK/執行階段固定版本。唯讀 `preview_note` 工具
會要求選擇非敏感的樣式。Python/和 TypeScript 會明確重試；
C# 則使用 SDK 的輸入處理常式。所有用戶端都會等待作出決定。

| 實作 | 狀態保護與功能處理 | 建置/執行證據 | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`、隨機索引鍵、呼叫者/要求綁定、十分鐘 TTL；明確的表單功能閘控 | 五項測試均通過，使用 `-W error`；本機 httpx2 2.16.2 表示對精確 2.17.0 的驗證 <strong>未經驗證</strong> | 現代 STDIO 探索及 `tools/list` 已通過 |
| TypeScript | SDK 簽署編碼器、隨機索引鍵、呼叫者/方法綁定、已檢查的工具/主題、TTL；SDK 會閘控每個新輸入要求 | 建置成功；五項測試均通過 | 現代 STDIO 探索及 `tools/list` 已通過 |
| C# | 限時暫存資料保護、呼叫者/方法/工具/主題綁定；明確的功能例外 | 建置：零警告/錯誤；五項測試均通過 | 現代 STDIO 探索及 `tools/list` 已通過 |

測試涵蓋原始 `input_required` 和 `complete` 結果、缺少/只有 URL 的
表單功能、重新提示時的功能檢查、接受/拒絕/取消、無效
樣式、缺少答案、已修改狀態、逾期、不同呼叫者/主題，以及
唯讀預覽的安全重播。透過 STDIO 和 HTTP 測試實際 SDK 用戶端，
包括拒絕/取消/及無法識別的輸入。記錄的 HTTP
流量證明重試 ID 為新 ID、狀態回聲完全相同、引數未變、
`inputResponses`、表單功能、中繼資料及路由標頭。
Inspector 執行結果只證明探索功能， <strong>不</strong> 代表互動流程已完成。

Python 和 C# 會在每次工具呼叫時拒絕缺少表單功能的情況。TypeScript
會閘控新的輸入要求；已有答案後的完整結果不
需要再次檢查輸入功能。任何語言都不會把狀態完整性視為
一次性使用強制機制。TypeScript 權杖經過簽署，但沒有加密。所有索引鍵
都只存在於程序內；並未聲稱測試過正式環境身分識別、持久隨機數儲存區、分散式
索引鍵服務或外部供應商。

### 尚存缺口及驗證界線

- 已具備 P1 實作及主要語言一致性。Python 精確
  依賴項執行仍受本機環境阻礙，並非 SDK 缺口；
  其後兩個新增 Python 範例均通過精確固定版本的 Linux CI。
  第 2 層的 Linux CI 另外安裝 mcp 2.3.0，並通過 47 項共用測試
  ([執行編號 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  這並不能證明這些新範例或 httpx2 2.17.0 的情況。
- P2 訂閱、Tasks、OpenTelemetry 傳播、進階 JSON Schema
  測試、快取命中隔離，以及其他 Apps/驗證語言一致性
  暫緩處理。現有 TypeScript Apps/CIMD 範例不會重複新增。
  Java 2.2 的現代用戶端擴充功能限制仍是另行
  確認的發行說明缺口；沒有推斷新的 SDK 不支援聲明。
- 兩個範例系列均已登記至現有的範例 CI 機制。共用
  驅動程式變更會選取全部六個範例；課程專屬測試則選取
  對應的三個語言版本。選取器測試套件通過 53 項測試。
- 全部八份新增 README 均通過 markdownlint-cli2 0.24.2；停用了 MD013，
  因為此儲存庫沒有強制行長限制。依賴項的
  `node_modules` 文件不在檢查範圍內。
- 英文本機目標及標題片段會與外部 URL 及產生翻譯分開檢查。
  暫存來源稽核檢查了
  185 個英文檔案及 1,748 個本機連結：沒有找不到的目標，也沒有錯誤
  片段；沒有擷取 1,087 個外部連結。外部 HTTP 可用性及
  產生翻譯的修復狀態仍然 <strong>未經驗證</strong> ；第 2 層的清理
  阻礙仍然存在。沒有聲稱整個儲存庫都沒有失效連結。
- 重複執行的追蹤檔案模式稽核仍會找到歷史說明、
  負面測試、現有相容性內容及產生翻譯。
  新增伺服器不會實作已移除的操作；共用驅動程式中的
  不存在斷言是刻意設定的。沒有抹除歷史清單，來
  製造字面上的零匹配結果。

### 安全性後續工作

未結問題分類沒有發現一般未結問題曾報告安全缺陷。
Dependabot 警示 1599/和 1601 指出 `python-dotenv==1.2.1` Python
模型用戶端及範圍限定驗證解決方案中的問題。另一個獨立提交將兩者固定至 1.2.2，
這是修補
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
六項專門的模型用戶端/驗證測試均通過，並將警告視為錯誤。
這些範例會載入 dotenv 檔案；未發現使用公告中受影響的重寫 API，
因此沒有聲稱範例可被利用。

GitHub 即時檢查顯示 1599/和 1601 仍未解決，直至此修正合併至預設
分支並重新掃描為止。警示 1602/和 1603 在第 14 課
移除內容合併至 main 後已修正；1310 已經修正。沒有手動略過任何警示。

最後一次 npm 還原亦在兩個新增的 TypeScript 鎖定檔中發現兩項傳遞性 `cross-spawn` 安全公告：
嚴重級別
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
及高級別 [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
兩者都影響解析出的 7.0.6，並已在 7.1.0 中修補。範例用戶端
會啟動已修正的可執行檔，而非接受任意指令；此依賴項發現
不代表已證明範例可被利用。

設定的 npm 鏡像沒有 7.1.0，而直接連接 npm registry 的 TLS 亦失敗。
依照現有第 3.05 課的慣例，兩份新增資訊清單現在都覆寫
`cross-spawn` 為上游 7.1.0 發行封存檔，並固定至不可變更的提交
`515dc55a97592a3d96745b8ed47d084baff00f1f`。已透過 GitHub 檢查註解發行標籤，
但沒有以 GPG 驗證標籤。npm 產生了鎖定項目及
SHA-512 完整性值，而 `npm ci` 則驗證了封存檔。 `npm ls cross-spawn`
每個範例都只回報 7.1.0。兩項建置及全部十項 TypeScript 測試
再次通過。MCP SDK 固定版本沒有變更。

其後一次 `npm audit --json` 透過設定的稽核
Proxy 時遭遇 HTTP 429 而失敗。達到速率限制後，沒有嘗試第二個範例的重複稽核。
因此，重新執行完整 npm audit 的結果 <strong>未經驗證</strong>, ，不能聲稱沒有漏洞；已透過 GitHub 獨立驗證
兩項特定安全公告的版本範圍及已修補的上游版本。
。

### 功能 PR 開啟後的 CI 證據

[執行編號 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
於修訂版本 `271314b463f09e460101b68ab10130c1373491f5`,
前成功完成，時間早於獨立的 cross-spawn 後續修正。六個新增範例工作全部通過。
Python 無狀態工作 `145239511138` 已安裝 `httpx2==2.17.0` 並通過
五項測試，耗時 5.978 秒；MRTR 工作 `145239511018` 已安裝相同的精確固定版本，並
通過五項測試，耗時 9.536 秒。這確認了這些未變更 Python 來源的精確固定版本執行，
沒有掩飾本機鏡像的限制。
共用 Python 工作 `145239515462` 已安裝 dotenv 1.2.2，並通過 47 項測試。
其後僅涉及依賴項的 TypeScript 變更已在本機重新建置及測試；
較早的這次 CI 執行並不能證明最終鎖定檔的情況。

### 第 3 層重新產生所需的英文來源

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

工作報告和程式碼/設定/測試檔案毋須翻譯。
移除層已透過 PR 1353 合併；功能 PR 以 main 為目標
毋須 rebase，也不要再次包含那些刪除項目。

## PR 分拆與翻譯重新產生

1. `chore(samples): migrate to MCP spec 2026-07-28`：此清單、剩餘的
   遷移項目、相依測試/文件，以及實際驗證證據。
2. `chore(content): remove samples invalid under MCP 2026-07-28`：已核准範圍內的
   移除項目、替代說明、連結和測試套件註冊；列明原因。
3. `feat(samples): add MCP 2026-07-28 samples`：先處理 P1 範例，每個
   新範例各用一個提交，確保各語言均可執行，然後只在有支援且已驗證的情況下處理 P2。

每個 PR 都必須包含相關表格、實際版本變更 (包括
如果固定版本已相符，則填寫「none」)、執行證據、尚未解決的缺口，以及
需要重新產生翻譯的確切英文檔案。
後續 PR 依賴前一層；在
移除層完成審核前，不要合併新內容。不要自動合併任何 PR。

第 1 層的實際英文來源清單位於
[第 1 層成果](#english-files-needing-translation-regeneration)；第 2 層的
清單位於 [第 2 層成果](#english-sources-for-layer-2-regeneration).
第 3 層必須加入自己的 `git diff --name-only` 清單。對應產生的
語言包括：ar、bg、bn、cs、da、de、el、en、es、et、fa、fi、fr、he、hi、hr、
hu、id、it、ja、km、kn、ko、lt、ml、mr、ms、my、ne、nl、no、pa、pcm、pl、pt-BR、
pt-PT、ro、ru、sk、sl、sr、sv、sw、ta、te、th、tl、tr、uk、ur、vi、zh-CN、
zh-HK、zh-MO、zh-TW。

可能亦需要為早於此快照的英文遷移項目重新產生翻譯：
仍有 2,896 個相符的翻譯包含協定術語。這個數字是
清點提示，並不能證明所有這些翻譯都有錯誤。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->