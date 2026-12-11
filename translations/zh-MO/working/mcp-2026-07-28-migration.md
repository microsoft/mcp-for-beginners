# MCP 2026-07-28 遷移盤點

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**盤點日期:** 2026-12-04.
**基準:** `752147d06c4577ba597d187625e29159ffa7b783`.
**狀態:** 盤點涵蓋第 1 層遷移、第 2 層移除，以及第 3 層範例結果；
並非整個儲存庫的完成證明。
第 1 層 (遷移) 結果記錄於
[第 1 層結果](#layer-1-outcomes-migration-pr)。實際刪除項目記錄於
的 [移除台帳](#removal-ledger) 及
[第 2 層結果](#layer-2-outcomes-removal-pr)。新的可執行範例及
剩餘差距記錄於 [第 3 層結果](#layer-3-outcomes-feature-pr).

## 範圍與方法

在編輯任何儲存庫檔案之前，已列舉全部 13,887 個已追蹤路徑。
已搜尋文字檔案（包括每個已追蹤的翻譯），查找所要求的
版本、生命週期、Roots、Sampling、Logging、傳輸、Tasks 及進度
模式。依賴項清單已獨立於關鍵字搜尋結果進行盤點。
盤點找到 77 個清單檔案、160 個英文課程/範例 README 或模組
Markdown 項目、156 個符合舊或新協定詞彙的英文檔案，以及
55 個語言目錄中 2,896 個符合條件的已翻譯檔案。
這些是檔案數量，並非有問題的範例數量。

搜尋範圍包括 `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`、工作階段儲存區、
黏性路由、 `roots/list`, `list_roots`, `listRoots`、roots 回呼/變更
通知、 `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`、資源訂閱、 `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`及用戶端至伺服器的進度。
擴展名單亦包括筆記本、指令碼、清單檔案及鎖定檔案。

大部分範例已在較早的變更中完成移植。出現相符詞語並不
代表存在舊版線路行為的證據。例如，負面測試會斷言某個已移除的
標頭不存在；Apps 課程中有一個普通工具名為 `ping`；而 Java
使用 `initialize` 作為金鑰產生器。以上均非協定保活機制。

## 權威來源及與要求的差異

分類範例前請先閱讀：

- [最終變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [已棄用功能登記冊](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [候選版本網誌](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDK 弃用項目](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [現有遷移課程](../01-CoreConcepts/mcp-2026-07-28.md)
- [最終版本規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [最終 MRTR 規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks 擴展](https://modelcontextprotocol.io/extensions/tasks)

| 要求的功能組別 | 已核實狀態及實作影響 |
| --- | --- |
| 握手、協定工作階段標頭、協定保活機制 | 已從現代核心移除；保留負面測試及有意保留的相容性文件，而非建議仍在使用。 |
| Roots、Sampling、Logging 功能 | 已棄用，並未移除；最早可移除時間為 2027-07-28 或之後的修訂版。新範例中不要引入這些功能。 |
| Sampling 替代方案 | 規範登記冊建議使用直接的 provider API。MRTR 會改變仍已棄用的 Sampling payload 的傳遞方式；不會使 Sampling 成為仍有效且未棄用的功能。優先使用現有的直接 provider 範例。 |
| Elicitation | 使用 MRTR。最終 `inputRequests` 值包含 `method` 及 `params`；不要照搬 RC 網誌中已過時的 `type`/`schema` 格式。 |
| Roots 替代方案 | 使用明確的工具引數、資源 URI 或伺服器設定。嵌入式 Roots 請求屬於相容性支援，並非首選的新設計。 |
| 請求中繼資料 | 必須提供協定版本及用戶端功能；用戶端識別資料屬 SHOULD，而非 MUST。這些範例會傳送識別資料，但它並非身份驗證。 |
| 探索及 HTTP 路由 | 實作探索；在 HTTP 標頭中鏡像方法及協定版本。 `Mcp-Name` 適用於具名操作，不會一概適用於每個 RPC。 |
| 結果及快取提示 | 一般核心結果使用 `complete`；MRTR 使用 `input_required`。可快取的已完成探索/list/read 結果需要 `ttlMs` 及 `cacheScope`；並非每個結果都可快取。 |
| Tasks | 此擴展引入 `resultType: "task"`。應予保留，而非強制每個回應都使用 `complete`。使用 get/update/cancel；已移除的 list/result 操作並非替代方案。 |
| 通知及串流 | 使用選擇加入的 POST 回應訂閱來接收變更。進度由伺服器傳送至用戶端，並以請求為範圍。沒有獨立 GET 或事件重播/恢復。 |
| 記錄 | 優先使用語言的 stderr 記錄及 OpenTelemetry。每個請求的協定記錄仍屬已棄用的相容性行為，不應作為新的可觀測性範例。 |
| 授權及結構描述 | 在兌換代碼前驗證已提供的 issuer；將憑證綁定至 issuer；優先採用 CIMD/預先註冊，而非 DCR。使用真正支援 JSON Schema 2020-12 的方案，包括本機參照及有界驗證。 |
| 字面上的零匹配審核 | 與保留翻譯、必需的歷史遷移報告/提示、負面測試及有效的嵌入式相容性 payload 不相容。報告原始匹配結果並逐一分類例外；不要刪除有用的測試，也不要改寫歷史來製造零匹配。 |

已棄用功能登記冊所述「沒有任何功能已移除」 *依據
生命週期政策* 並不會抵銷變更記錄中的破壞性移除。
應以最終規格為準，而非歷史上的候選版本網誌。

## SDK 支援

已查閱發行說明，而非根據主要
版本推斷協定支援。支援下限與儲存庫已測試的/固定目標版本並不相同。
保留 [AGENTS.md](../AGENTS.md)所要求的目前目標版本，而不要
將已遷移的範例降級至首個提供支援的版本。
本機編譯器或套件鏡像缺失，並不會令任何範例成為 LEGACY。

| SDK | 由發行證據確立的首個穩定支援版本 | 現有儲存庫目標版本 | 注意事項 |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | 使用 `MCPServer` 及現代 `Client`；檢查實際探索流量。 |
| TypeScript/JavaScript 模組化 SDK | [2.0.0 核心](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) 及相符的模組化套件 | 2.4.0；Node 介面卡 2.1.2 | 舊版單體式/舊版介面卡並非目標版本。各套件的介面卡版本各自獨立。 |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0、net10.0 | 驗證探索/每個請求的協商，而不只是套件參照。 |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | 使用 `io.modelcontextprotocol.modern`。發行說明明確指出，目前尚未支援現代用戶端擴展。 |
| Spring AI | [已核實提供支援的 2.1.0 版本](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | 明確的 `MODERN` 已出現在伺服器設定中。未有獨立確立最早支援版本。 |
| Rust | [單獨使用 rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` 仍會選用舊版生命週期；請明確使用探索生命週期。 |
| Inspector | [2.17.0 目前穩定版本](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | 此版本包含安全修正。不要以較舊的鏡像預設版本取代。 |

## 範例盤點及決定

含有大括號的路徑會列出同級資料夾，並不代表有其他未檢查的專案。
`ok` 表示靜態盤點中未發現仍在使用的違規項目；執行結果
仍為 <strong>未經驗證</strong> 直至下方記錄為止。SDK 版本提供支援，並不代表
所有可選擴展均已實作。共用測試清單沿用其所屬範例的 SDK；僅限雲端 SDK 的範例並非 MCP 伺服器 SDK。
共用測試清單會沿用所屬範例的 SDK；僅使用雲端 SDK 的範例並非 MCP 伺服器 SDK。

| 檔案/資料夾 | 課程 | 語言/SDK | 使用的功能 | 狀態 (已移除/已棄用/正常) | SDK 是否支援 2026-07-28？ (是/否 + 版本) | 決定 (遷移 / 移除 / 舊版 / 保留) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | 安全性 | TypeScript 模組化 SDK | 現代 HTTP、CIMD、issuer 檢查、明確的 DCR 相容性 | 正常 | 是，2.4.0 | 保留 |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | 首個伺服器 | C#、Spring AI、Python、Rust、TypeScript | 探索、工具、stdio/HTTP、中繼資料 | 正常 | 是，2.4.0 / 2.1.0，Java 為 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | 保留 |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | 用戶端 | C#、Java、Python、Rust、TypeScript | 現代探索及計算機呼叫 | 正常 | 是，2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | 保留 |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | 用戶端清單 | C#、Java、Python、TypeScript | 測試套件涵蓋的現代用戶端範例 | 正常 | 是，所屬測試套件已固定目標版本 | 保留 |
| `03-GettingStarted/02-client/client_example_rust.rs` | 孤立的用戶端清單 | Rust | 舊版 `serve()` 及不存在的同級計算機路徑 | 已移除 | 是，rmcp 3.12.1 支援替代方案 | 移除：已於第 2 層完成；與可執行的 Rust 方案重複 |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | 模型用戶端 | C#、Java、Python、Rust、TypeScript | 直接 provider 整合及工具派發 | 正常 | 是，所屬清單使用目前目標版本 | 保留 |
| `03-GettingStarted/04-vscode/solution` | VS Code | 主機設定 | 啟動本機計算機 | 正常 | 是，參照現代伺服器；主機支援另計 | 保留 |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#、Python | 現代本機傳輸 | 正常 | 是，2.4.0 / 2.3.0 | 保留 |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | 目前的模組化伺服器，但套件說明已過時 | 正常 | 是，2.4.0 | 遷移：修正規格標籤並驗證可執行檔。 **已於第 1 層完成:** `package.json` 說明現已改為 2026-07-28；已驗證建置、原始 stdio 線路及 Inspector 2.17.0 (參閱結果) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#、Python | 以請求為範圍的進度及無狀態呼叫 | 正常 | 是，2.4.0 / 2.3.0 | 保留 |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | 現代用戶端、MODERN 伺服器、進度 | 正常 | 是，2.2.0 / Spring AI 2.1.0 | 保留 |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | 明確探索、無狀態 HTTP | 正常 | 是，3.12.1 | 保留 |
| `03-GettingStarted/07-aitk/solution` | 工具包作業 | Python 清單 | 計算機平方根工具 | 正常 | 是，參照 Python 2.3.0 方案 | 保留 |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | 進階伺服器 | Python/TypeScript | 結構描述及低層工具處理常式 | 正常 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | 本機 bearer 驗證 | Python/TypeScript | 受保護的現代端點 | 正常 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT 實驗 | JWT 程式庫，不使用 MCP SDK | 權杖驗證練習 | 正常 | 是，透過隨附的現代驗證範例；不依賴獨立的 MCP | 保留 |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | 具範圍限制的驗證 | Python/TypeScript | JWT 存取權杖及現代工具 | 正常 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/14-sampling/code/python` | 由用戶端擁有的模型請求 | Python | MRTR 將已棄用的 Sampling 嵌入其中、provider 回呼、直接 LLM 比較 | 已棄用 | 是，2.3.0；不屬於 SDK 不受支援的例外 | 移除：已於第 2 層完成；已連結直接 provider 及 elicitation 替代方案 |
| `03-GettingStarted/14-sampling/solution/python` | 產品描述作業 | Python | 透過 MRTR 傳送相同的已棄用 Sampling payload | 已棄用 | Y，2.3.0 | 移除：已在第 2 層處理；有用的學習要點保留在替代說明中 |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript；ext-apps | UI 資源、沙盒化主機、應用程式工具呼叫 | 符合 | Y，核心 2.4.0；ext-apps 2.0.4 | 保留；區分應用程式工具名稱與已移除的核心 RPC |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps 啟動器 | npm 封裝程式 | 啟動子專案 | 符合 | Y，透過子專案資訊清單 | 保留 |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider SDK | 透過外部服務探索 Toolbox | 符合 | Y，MCP 2.3.0；未驗證即時服務 | 保留 |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | 計算器 | 全部六種主要語言 | 工具、探索、現代傳輸方式 | 符合 | Y，現行目標版本固定值 | 保留 |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | 共用檢查 | C#、Node、Python | 正面的現代行為及對已移除方法的負面斷言 | 符合 | Y，所屬範例固定版本 | 只遷移與變更內容緊密耦合的測試/已移除的範例；保留負面斷言 |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | 實用部署 | C#/Aspire | 現代 HTTP 與服務預設值 | 符合 | Y，MCP 2.4.0；基礎架構專案沒有 MCP 相依項 | 保留 |
| `04-PracticalImplementation/samples/java/containerapp` | 內容安全 | Java/LangChain4j | 現代工具呼叫與外部安全供應商 | 符合 | Y，已設定現代用戶端；供應商需要認證資料 | 保留 |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | 實用伺服器 | JavaScript、TypeScript、Python | 現代工具/資源/提示 | 符合 | Y，2.4.0 / 2.3.0 | 保留 |
| `04-PracticalImplementation/pagination` | 分頁 | Python | 有界清單與游標 | 符合 | Y，共用 Python 2.3.0 套件 | 保留 |
| `05-AdvancedTopics/samples` 及根目錄 requirements | 共用進階套件 | Python | 明確控制代碼、MRTR elicitation、進度、直接 provider、佇列傳輸 | 符合 | Y，2.3.0 | 保留；另行擴展語言支援 |
| `05-AdvancedTopics/mcp-root-contexts` | 明確上下文 | Python 共用套件 | 明確引數/資源及獲授權的控制代碼，而非 Roots 功能 | 符合 | Y，2.3.0 | 保留：已是實用的替代方案 |
| `05-AdvancedTopics/mcp-sampling` | 直接 provider 生成 | Python 共用套件 | Provider Responses API，而非協定 Sampling | 符合 | Y，2.3.0 | 保留：登錄庫建議的替代方案 |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | 現代化受保護伺服器 | 符合 | Y，2.2.0 / 2.1.0 | 保留 |
| `05-AdvancedTopics/web-search-mcp` | 網絡搜尋 | Python 共用套件 | 搜尋工具與直接 provider 呼叫 | 符合 | Y，2.3.0 | 保留 |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Agent 整合 | Python/筆記本 | 本機 MCP 橋接與雲端邊界 | 符合 | Y，共用 2.3.0 固定版本；未驗證即時服務 | 保留 |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | 託管 agent | Provider/agent SDK | 外部 Toolbox 核准與工具搜尋 | 符合 | 沒有直接 MCP 伺服器 SDK；未驗證外部協定 | 保留，並明確保留服務版本注意事項 |
| `06-CommunityContributions/samples/python` | CSV 貢獻 | Python | 現代工具與有界 CSV 輸入 | 符合 | Y，2.3.0 | 保留 |
| `07-LessonsfromEarlyAdoption/samples/python` | 早期採用情境 | Python | 現代工具與隔離 provider 的測試 | 符合 | Y，2.3.0 | 保留 |
| `08-BestPractices/samples/python` | 最佳做法 | Python | 工具驗證、有界行為、現代中繼資料 | 符合 | Y，2.3.0 | 保留 |
| `08-BestPractices/reliability-sidecars/python` | 可靠性 sidecar | Python，沒有 MCP 相依項 | 應用程式層級重試與冪等性 | 符合 | 沒有線路協定 SDK；可與現代伺服器並用 | 保留 |
| `09-CaseStudy/docs-mcp/solution/python` | 文件檢索 | Python | 現代文件工具與學習計劃 | 符合 | Y，2.3.0 | 保留 |
| `09-CaseStudy/docs-mcp/solution/scenario3` | 編輯器文件 | 主機設定 | VS Code 中的外部伺服器 | 符合 | 外部主機/未驗證伺服器行為 | 保留 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` 及根目錄 pyproject | 工作流程實驗 | Python | 瀏覽器/天氣/GitHub 工具、探索、明確核准 | 符合 | Y，2.3.0 | 保留 |
| `11-MCPServerHandsOnLabs/solution` 及 requirements-test | 資料庫/RAG 實驗 | Python | 現代工具、MRTR、已棄用的協定記錄呼叫 | 已棄用 | Y，2.3.0 | 將記錄輸出遷移至 stderr，並更新相依檢查/文件。 **已在第 1 層完成:** `sales_summary` 透過 `logging`將記錄輸出至 stderr；線路測試、五份實驗 README 及 `VALIDATION.md` 已更新 (請參閱成果) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` 英文課程文字 | 課程 | 文件及內嵌程式碼片段 | 現行說明及歷史/棄用參考 | 符合 | 將所屬 SDK 表格套用至程式碼片段 | 遷移剩餘建議/僅限導覽；保留準確警告 |
| `01-CoreConcepts/mcp-2026-07-28.md` | 變更內容 | 歷史比較 | 刻意保留的變更前/之後的線路範例 | 符合 | 並非可執行的舊版範例 | 保留；絕不可刪除 |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | 歷史證據 | 文件 | 較早的修訂版本及記錄的限制 | 符合 | 不可執行的範例 | 保留歷史；附加現行成果 |
| `translations/**`, `translated_images/**` | 產生的課程內容 | 產生的副本 | 較舊的協定參考，包括已移除的英文課程 | 已棄用/已移除的參考 | 不要從翻譯文字推斷 SDK 支援情況 | 保持原樣；從受影響的英文來源重新產生 |

這份初始清單中沒有已確認的不受支援 SDK 舊版範例。
不要因為在這部電腦上執行失敗，便為支援現代功能的 SDK 加上錯誤的舊版標籤。
缺少功能支援的情況應列入差距表。

## 移除記錄

第 2 層會從第 1 層基礎內容中刪除以下檔案。下列路徑是
歷史記錄，而非已不存在檔案的連結。受保護的
變更內容課程及產生的翻譯均維持不變。

| 實際移除或保留的範圍 | 原因 | 替代內容 |
| --- | --- | --- |
| 刪除 `03-GettingStarted/02-client/client_example_rust.rs` | 舊版生命週期；與可執行的現代 Rust 用戶端重複，且沒有獨立資訊清單/測試項目；參照不存在的同級伺服器 | [現代 Rust 解決方案](../03-GettingStarted/02-client/solution/rust/README.md)；用戶端課程保留該連結並新增替代說明 |
| 刪除 `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR 傳輸方式屬於現代方式，但 Sampling 仍已棄用；直接 provider 比較與現有生成教學重複 | [直接 provider 模型用戶端](../03-GettingStarted/03-llm-client/README.md), [直接生成](../05-AdvancedTopics/mcp-sampling/README.md)，以及 [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| 刪除 `03-GettingStarted/14-sampling/solution/README.md` 及 `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | 產品作業重複相同的已棄用功能，並依賴已刪除的 provider 輔助程式 | [課程替代說明](../03-GettingStarted/14-sampling/README.md)；不保留重複作業或失效的未來範例連結 |
| 移除以下內容中的教學章節及程式碼片段 `03-GettingStarted/14-sampling/README.md` | 舊文字錯誤地將 MRTR 描述為令 Sampling 成為現行功能 | 在現有路徑保留簡短替代說明，並提供直接 provider、/現行 elicitation 及規範性棄用/變更記錄連結 |
| 刪除 `03-GettingStarted/tests/python/test_sampling.py`；只替換與功能無關的保護檢查 | 範例專用目錄/provider 檢查已沒有所屬範例；刪除無關的延續保護會令測試覆蓋倒退 | [僅供測試的 elicitation 固定裝置](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR 回歸測試](../../../03-GettingStarted/tests/python/test_mrtr.py)，以及現有的 [直接 provider 測試](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` 會保留已驗證主體綁定 |
| 獨立 Roots/Module 05 中的 Sampling 課程資料夾名稱 | 並非移除候選項：內容已教授明確上下文/直接 API | 保留現行替代方案，並釐清棄用說明 |
| Apps 應用程式工具名稱為 `ping` | 並非已移除的核心 RPC；一般 `tools/call` 名稱由應用程式自行定義 | 保留 Apps 功能；只有在有需要避免混淆時才釐清或重新命名 |

總共移除了 15 個檔案：Rust 清單、13 個第 14 課程式碼/文件
檔案，以及 Sampling 測試檔案。課程路徑保留為簡短說明。
沒有 SDK 版本變更；移除兩份過時資訊清單不算版本升級。

已修正的導入導覽涵蓋根目錄 `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`、用戶端及進階伺服器課程、Apps
導覽、共用 Python 測試文件，以及現行 `changelog.md`
項目。歷史變更記錄/稽核路徑提及保留作歷史記錄，並非現行
連結或指示。 `.github/samples.json` 不再登錄任何一個
已刪除的範例；文件程式碼片段檢查亦不再要求 Python 程式碼圍欄
出現在替代說明中；CI 選擇回歸測試亦會拒絕已退役路徑。

延續完整性、到期時間、請求/呼叫方綁定及相同內容重播
仍透過實際 SDK elicitation 涵蓋。僅供測試的固定裝置並非
新的差距範例、生產核准系統，亦不是第 3 層的替代方案。

## 課程地圖

語言欄指可執行的來源程式碼或示範程式碼片段，而非翻譯。
Module 03 通常支援 Python、TypeScript、C#、Java 及 Rust；其 JavaScript
計算器亦是正式範例。Module 05 主要使用 Python，另有 Java
OAuth 及 Python/C# 託管 agent。以下未列出的語言並不代表 SDK 失效。

| 模組/課程 | 概念 | 語言或形式 |
| --- | --- | --- |
| 00 引言；詞彙表 | 主機、用戶端、伺服器、術語 | 概念性 |
| 01 核心概念；變更內容 | 工具/資源/提示、中繼資料、探索、歷史差異 | Python、JavaScript、C#、Java 程式碼片段；遷移圖 |
| 02 安全；安全控制；最佳做法及快速參考頁 | 授權邊界、提示注入、信任、範圍 | 概念、TypeScript CIMD 範例 |
| 02 Azure Content Safety 及實作指南 | Provider 安全邊界 | 與實用範例連結的概念 |
| 03.01 第一個伺服器 | 工具與傳輸方式 | Python、TypeScript、C#、Java、Rust |
| 03.02 用戶端 | 探索、工具清單/呼叫 | Python、TypeScript、C#、Java、Rust |
| 03.03 LLM 用戶端 | 由用戶端管理的直接 provider 整合 | Python、TypeScript、C#、Java、Rust |
| 03.04 VS Code | 主機設定 | JSON 及可執行伺服器連結 |
| 03.05 Stdio | 本機程序傳輸、stderr 使用規範 | Python、TypeScript、C# |
| 03.06 HTTP 串流 | 無狀態 HTTP、以請求為範圍的進度 | Python、C#、Java、Rust |
| 03.07 工具套件 | 主機/模型實驗 | Python 作業及主機指引 |
| 03.08 測試 | 線路斷言與 provider 模擬 | 共用 Python、Node、C#、Java、Rust 套件 |
| 03.09 部署 | 無狀態部署及授權 | 概念性 |
| 03.10 進階 | 低階工具與驗證 | Python、TypeScript |
| 03.11 簡易驗證 | Bearer/JWT 存取權杖、範圍 | Python、TypeScript |
| 03.12 主機 | 主機專屬設定 | JSON 及指引 |
| 03.13 Inspector | 工具探索、執行、除錯 | Inspector 指令 |
| 03.14 Sampling 替代說明 | 直接 provider 及 elicitation 指引；第 2 層已移除已棄用的教學 | 僅供參考；沒有可執行的 Sampling 示範 |
| 03.15 Apps | UI 資源、工具、沙盒化主機 | 僅限 TypeScript |
| 03.16 Foundry Toolbox | 外部 Toolbox 工具 | Python；需要雲端 |
| 03.17 無狀態核心 | 探索、中繼資料、明確控制代碼、循環監聽器、私人快取提示 | Python、TypeScript、C# |
| 03.18 多輪輸入 | Elicitation、使用者決策、受保護狀態、重試 ID、重播限制 | Python、TypeScript、C# |
| 03 計算器 | 工具實作、錯誤、現代線路檢查 | Python、TypeScript、JavaScript、C#、Java、Rust |
| 04 實用實作；分頁 | 工具/資源/提示、內容安全、部署、分頁 | Python、TypeScript、JavaScript、C#、Java；Python 中的分頁 |
| 05.01 整合 | Provider 邊界 | 共用 Python |
| 05.02 多模態 | 具型別的圖像/音訊/文字內容 | 共用 Python |
| 05.03 OAuth | 受 OAuth 保護的現代 MCP | Java/Spring AI |
| 05.04 明確上下文 | 允許清單中的引數、資源 URI、會過期的控制代碼 | 共用 Python |
| 05.05 路由 | 應用程式路由；標頭指引 | 共用 Python；沒有可執行的標頭閘道 |
| 05.06 直接生成 | 直接 provider API、預算、故障處理 | 共用 Python |
| 05.07 擴展 | 副本與應用程式狀態 | 概念說明；沒有可執行的輪詢範例 |
| 05.08 安全性 | 逐項操作授權 | Python 連結及指引 |
| 05.09 網頁搜尋 | 由提供者支援的工具 | Python |
| 05.10 即時串流 | 有界進度/取消 | 共用 Python；沒有可執行的訂閱範例 |
| 05.11 即時搜尋 | 具情境感知的查詢 | 共用 Python |
| 05.12 Entra | 身分與授權 | 指引；雲端邊界 |
| 05.13 Foundry 代理整合 | MCP 橋接及提供者隔離 | Python/筆記本 |
| 05.14 情境工程 | 情境預算與擷取 | 共用 Python |
| 05.15 自訂傳輸 | 承載實際 MCP 訊息的程序內佇列 | Python |
| 05.16 協定功能 | 探索、MRTR 引導、進度、快取提示 | 共用 Python |
| 05.17 對抗式代理 | 共用工具、對立的推理角色 | 共用 Python |
| 05.18 託管代理 | 工具箱探索、核准、工具搜尋 | Python、C#；需要雲端 |
| 06 社群 | 貢獻設計及有界 CSV 工具 | Python |
| 07 早期採用；Microsoft 伺服器 | 情境取捨及主機/服務邊界 | Python 情境及概念指引 |
| 08 最佳實務；可靠性 sidecar | 驗證、重試、冪等性、取消 | Python |
| 09 個案研究索引 | 生產模式及注意事項 | 概念說明 |
| 09 Azure DevOps/YouTube | 外部自動化及寫入核准 | 概念說明/外部 |
| 09 API Management | API 至工具閘道 | 外部/雲端指引 |
| 09 Docs MCP，情境 1–3 | 擷取、學習計劃、編輯器整合 | Python 及主機設定 |
| 09 Publora | 遠端發佈及授權 | 外部服務指引 |
| 09 旅行代理 | 代理協調 | 外部範例指引 |
| 10 實驗 1 | 模型及主機 | 工具組設定 |
| 10 實驗 2 | 瀏覽器工具及模型用戶端 | Python |
| 10 實驗 3 | 天氣伺服器及 Inspector | Python |
| 10 實驗 4 | 已授權的 GitHub/VS Code 自動化 | Python |
| 11.00 簡介 | 資料庫整合 | Python 共用零售解決方案 |
| 11.01 架構 | 儲存庫/提供者邊界 | Python 共用零售解決方案 |
| 11.02 安全性 | 商店授權及租戶 | Python 共用零售解決方案 |
| 11.03 設定 | 相依項目及本機服務 | Python、SQL、容器 |
| 11.04 資料庫 | 結構描述、資料列安全性、向量 | SQL |
| 11.05 MCP 伺服器 | 現代生命週期及 MRTR | Python |
| 11.06 工具 | 有界零售查詢 | Python |
| 11.07 語意搜尋 | 嵌入邊界及擷取 | Python、PostgreSQL/pgvector |
| 11.08 測試 | 協定及資料庫整合 | Python |
| 11.09 VS Code | 本機主機設定 | JSON |
| 11.10 部署 | 受保護的遠端邊界 | 指引；本機範例使用 stdio |
| 11.11 監察 | 應用程式記錄及指標 | Python；協定記錄需要遷移 |
| 11.12 最佳實務 | 授權、故障處理、操作 | Python 共用解決方案 |
| 12 工具；12.01 Copilot 應用程式 | 主機設定及工具核准 | 設定及指引 |

## 差距分析

P1 是核心伺服器/用戶端正確性，以及取代已移除的教學內容。
P2 是可選擴充功能、操作深度及更多語言的功能對等。
P3 是補充教學內容。建議的路徑在實際存在前並非連結。
對整個儲存庫進行來源搜尋，未找到明確可執行的 `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`、或 JSON Schema `2020-12` 練習。
SDK 隱含支援並不等於有課程實際運用該功能。

| 概念 | 目前是否涵蓋？ (位置) | 差距 | 建議範例 | 目標模組 | 語言 | 優先級 (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| 無狀態請求及明確控制代碼 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，於第 3 層新增 | 三種語言均已完成；分散式持久化不在範圍內 | 共用應用程式儲存區、明確的購物籃控制代碼、兩個監聽器，不設親和性 | 03 | Python、TypeScript、C# | P1 |
| 探索及版本選取 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，於第 3 層新增 | 三種語言均已完成；CI 已驗證 Python 的確切固定版本 | 實際 STDIO 探索、不支援的開啟版本錯誤、HTTP 復原、僅使用現代用戶端的 SDK | 03 | Python、TypeScript、C# | P1 |
| MRTR 引導 | [03.18](../03-GettingStarted/18-multi-round-trip/README.md)，於第 3 層新增 | 三種語言均已完成；CI 已驗證 Python 的確切固定版本 | 非敏感使用者輸入、接受/拒絕/取消、受保護的狀態、精確回顯及全新 ID | 03 | Python、TypeScript、C# | P1 |
| Roots 替代方案 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，於第 3 層新增 | 三種語言均已完成 | 將允許清單中的文件索引鍵作為一般引數；不允許任意路徑或 Roots 功能 | 03 | Python、TypeScript、C# | P1 |
| Sampling 替代方案 | 03.03 的直接提供者用戶端；05.06 的生成； [替代方案備註](../03-GettingStarted/14-sampling/README.md) | 透過重用及新增跨語言使用者輸入/情境連結 | 沒有重複的 Sampling 負載範例；MRTR 不會令 Sampling 撤銷棄用 | 03 及 05 | 現有的 Python、TypeScript、C#、Java、Rust 用戶端 | P1 |
| 變更訂閱 | 協定串流中的文字說明/課程 | 沒有可執行的選擇性串流、確認、通知標記、斷線清理 | `mcp-subscriptions` | 05 | Python、TypeScript、C# 來源驗證後 | P2 |
| Tasks 擴充功能 | 核心概念及遷移課程的文字說明 | 沒有可執行的持久工作/取得/更新/取消生命週期 | `mcp-tasks` 並明確協商擴充功能及終止錯誤 | 05 | Python、TypeScript、C# 來源驗證後；已確認 Java 2.2 現代用戶端缺少擴充功能 | P2 |
| MCP Apps | 可執行的 TypeScript 伺服器/03.15 的主機 | Python/C# 功能對等及主機矩陣 | 擴展現有課程，不要再新增一份 TypeScript 副本 | 03.15 | Python、C# 僅在驗證擴充功能 SDK API 後 | P2 |
| 快取範圍及路由標頭 | [03.17](../03-GettingStarted/17-stateless-core/README.md) 閘道及線路檢查 | 標頭一致性/已涵蓋 private 零 TTL 提示；快取命中隔離仍延後處理 | 不實作快取，也不宣稱已測試快取重用 | 03/05 | Python、TypeScript、C# | P2 |
| OpenTelemetry 及 stderr | stderr 記錄器及監察文字說明 | 沒有追蹤情境傳播練習；零售範例仍會輸出已棄用的協定記錄 | `mcp-observability`，明確的 `_meta` 情境及 stderr 擷取 | 05 | Python、TypeScript、C# 來源驗證後 | P2 |
| 強化授權 | TypeScript CIMD 範例及 issuer 測試 | 其他語言的功能對等；不能假設已測試外部授權服務 | 擴展現有授權課程，而非重複新增 | 02 | Python、C# 已驗證授權 SDK 支援後 | P2 |
| 完整 JSON Schema 2020-12 | 一般產生的結構描述 | 沒有針對性的 `$defs`/`$ref`/組合及非物件輸出示範 | `mcp-json-schema` 採用僅限本機的參照解析及驗證界限 | 05 | Python、TypeScript、C# 來源驗證後 | P2 |
| 遷移前/遷移後 | 受保護的 01「變更內容」課程 | 沒有可執行的並排遷移差異 | 在替代範例通過驗證後，於現有課程加入註解差異 | 01 | 先以 Python 為主；不要重新採用舊版建議 | P3 |

## 驗證計劃及證據

**已完成盤點:** 完整追蹤檔案掃描、SDK 資訊清單、英文主題對照表、
官方規格比較及版本說明支援檢查。
**第 1 層執行證據:** 已記錄於
[第 1 層成果](#layer-1-outcomes-migration-pr)。第 1 層未有變更的範例
並未重新執行，而先前的儲存庫測試聲明並非最新
證據。

初步環境探索只找到 Windows Store Python 啟動器，PATH 上沒有
Node/npm/Java/Maven/Rust 指令，而 .NET 啟動器回報沒有安裝
SDK。Python 盤點嘗試未能啟動 Python 程序，
因此已停止；已完成的盤點改用 PowerShell/的 .NET。
遇到具體的缺少工具問題後，可嘗試隔離式工具佈建，不要
變更共用機器設定。不要將無法使用的執行階段歸咎於
沙盒，也不要錯誤標示範例為 LEGACY。

對每個已變更/或新增的範例記錄：確切 SDK/執行階段、建置/測試指令、
結束代碼、協定/版本錯誤、請求中繼資料、 `resultType`、快取提示、
其公開功能，以及 Inspector 2.17.0 的結果。遇到棄用警告即視為失敗。
對原始 HTTP，驗證必要標頭及不存在協定工作階段狀態。
只在測試中模擬提供者邊界；分開報告即時提供者檢查。
清理驗證期間啟動的每個程序。

對英文及翻譯內容執行本機連結目標及片段驗證，
並將既有翻譯失敗與回歸問題分開。不得手動修復
翻譯檔案。外部連結是否可用屬於獨立的網絡
檢查；只檢查語法的 Markdown grep 並非連結檢查器。
只要仍有任何類別尚未檢查或檢查失敗，就不得聲稱所有連結均正常。

## 第 1 層成果 (遷移 PR)

日期：2026-12-04。分支 `leestott-migrate-samples-mcp-2026-07-28`.

### 所作變更

| 路徑 | 變更 | 原因 |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` 記錄 `sales_summary row_count=<n>` 透過 Python `logging` (stderr) 而非 `ctx.session.send_log_message` | 協定 Logging 功能已於 2026-07-28 棄用；基準執行時 SDK 輔助程式引發了 `MCPDeprecationWarning` (4 個警告) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | 呼叫 `logging.basicConfig(level=logging.INFO)` 測試伺服器進入點中的 | 令 stderr 行在線路測試中可觀察 |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` 測試 fixture 擷取 stderr； `test_wire_mrtr_and_stderr_logging` 斷言沒有 `notifications/message` 即使出現 `io.modelcontextprotocol/logLevel: info`，亦會斷言 stderr 行存在，且重試不會傳送記錄通知 | 取代了協定記錄通知會到達的斷言 |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | 課程文字現說明操作員記錄會寫入 stderr，且不會發出協定記錄通知； `08-Testing` 並展示 `-W error` pytest 指令 | 保持英文課程與程式碼一致 |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | 已更新的列及「2026-12-04 重新驗證」小節 | 記錄偏差及證據 |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` 寫作 2026-07-28 (原為 2025-11-25) | 過時標籤；程式碼已使用 `serveStdio` 與 `legacy: "reject"` |
| `changelog.md` | 新增「2026 年 12 月 4 日」項目 | 重大變更的儲存庫慣例 |

### SDK 版本更新

無。所有資訊清單均已符合 AGENTS.md 的目標固定版本 (Python `mcp`
2.3.0，TypeScript 2.4.0，Node adapter 2.1.2，C# 2.4.0（net10.0），Java SDK
2.2.0，搭配 Spring AI 2.1.0， `rmcp` 3.12.1，Inspector 2.17.0)。上方 SDK 表格另行列出支援下限，且沒有降級任何項目。
上方 SDK 表格另行列出支援下限，且沒有降級任何項目。

### 已驗證的進入點 (靜態審查，無須變更)

| 範圍 | 證據 | 結果 |
| --- | --- | --- |
| TypeScript/JavaScript 用戶端 | `versionNegotiation` 已固定至 2026-07-28 | 現代；無變更 |
| TypeScript/JavaScript stdio 伺服器 | `serveStdio(..., { legacy: "reject" })` | 現代；無變更 |
| TypeScript/JavaScript HTTP 伺服器 | `createMcpHandler` 逐請求傳輸 | 現代；無變更 |
| C# | 每個用戶端均設定 `McpClientOptions { ProtocolVersion = "2026-07-28" }`；HTTP 伺服器使用 `WithHttpTransport(o => o.Stateless = true)` | 現代；無變更 |
| Java | 每個匯入均為 `io.modelcontextprotocol.modern.*`；Spring AI 伺服器選用 `MODERN` | 現代；無變更 |
| Rust stdio 伺服器 (`01-first-server/solution/rust`, `samples/rust`) | 它們呼叫 `.serve(stdio())` 但將 `supported_protocol_versions()` 覆寫為 `[V_2026_07_28]` 僅限。在 rmcp 3.12.1 中， `serve_server_with_ct_inner` 回應 `server/discover`，接受第一個帶有完整內嵌 `_meta`的請求，並拒絕 `initialize` 因為 `negotiate_protocol_version` 找不到任何可透過交握完成協商的版本。盤點中有關 `serve()` 的注意事項適用於用戶端。 | 根據來源檢視屬現代； **執行驗證：未驗證** (未佈建 Rust 工具鏈；沒有變更 Rust 檔案) |
| Python `docs_client.py` | 預設為 `PROTOCOL_VERSION` 配合實際的 `send_discover`; `--legacy-server` 只有在明確指定外部端點時才會啟用，並會輸出 stderr 提示；用於隨附示範時則會被拒絕 | 刻意保留的相容性選項；沒有變更 |
| Python `ClientSession(*streams)` 在 `05-AdvancedTopics/samples/queue_transport.py` | 執行時使用 `python -W error`：探索結果列出 2026-07-28， `tools/list` 和 `tools/call` 成功，結束碼為 0 | 現代版本；沒有變更 |
| 孤立的 `client_example_rust.rs`，lesson-14 Sampling 資料夾 | 未有觸及 | 屬於移除層 |

### 驗證證據

主機執行環境是在隔離的工作階段資料夾中配置；沒有變更任何共用
環境。Python 3.13.17 (官方 NuGet 套件)、Node 26.14.0
(已根據官方來源驗證 SHA-256 `SHASUMS256.txt`) 及 npm 11.21.3。

| 檢查項目 | 指令 (從指定目錄執行) | 結果 |
| --- | --- | --- |
| 修正前的 Labs 基準 | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` 在 `11-MCPServerHandsOnLabs/solution` | 39 個通過、1 個略過、4 個 `MCPDeprecationWarning` 來自 `server.py:99` |
| 篩選器能捕捉舊程式碼 | 使用還原後的舊 `server.py` 版本執行相同指令 | 4 個失敗 |
| 修正後的 Labs | 相同指令 | 39 個通過、1 個略過，沒有警告 (最後一次執行：2026-12-04 16:42 UTC) |
| Labs 安裝及編譯 (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | 沒有損壞的需求項目；結束碼為 0 |
| TypeScript stdio 建置 | `npm ci` 然後 `npm run build` 在 `03-GettingStarted/05-stdio-server/solution/typescript` | 結束碼為 0 |
| TypeScript stdio 線路測試 | 透過 stdio 傳送原始 JSON-RPC | `server/discover` 傳回 `resultType: "complete"` 並以 `supportedVersions: ["2026-07-28"]`; `tools/list` 及 `tools/call` 成功； `ping` 並 `initialize` 傳回 -32601；stdout 僅包含 JSON-RPC |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI， `--protocol-era modern`, `tools/list` 及 `tools/call` | 成功 |
| 佇列傳輸範例 | `python -W error queue_transport.py` 在 `05-AdvancedTopics/samples` | 結束碼為 0 |
| Markdown lint | `markdownlint-cli2` 針對 7 個已變更的 Markdown 檔案，與基準版本比較 | 變更前後均有 351 項發現；沒有新增發現 (全部都是既有項目，主要為 MD013/MD022/MD032，出現在舊有 `changelog.md` 項目中) |
| 本地連結及錨點 | 針對 7 個已變更 Markdown 檔案的指令碼 | 已檢查 80 個本地連結，0 個缺失，0 個錯誤錨點 |

### 未驗證項目及阻礙因素

- **Labs 資料庫測試.** 有一項測試被略過，因為 `TEST_DATABASE_URL` 未設定。當時沒有可用的實際 PostgreSQL/或 pgvector。
- **本地 `httpx2` 固定版本.** `requirements-test.txt` 固定使用 2.17.0；唯一可連線的索引 (是過時的 Microsoft 套件代理伺服器) 最高只提供 2.16.2，並且 `files.pythonhosted.org` 此主機的 TLS 握手失敗。本地 Labs 測試套件使用 2.16.2 執行。沒有使用繞過 TLS 驗證的旗標，也沒有全域安裝套件。 **協調人回報的上游 CI 更新:** [第 1 層 Linux Labs 工作](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) 已安裝指定版本 `mcp==2.3.0` 及 `httpx2==2.17.0`; `python -m pytest -q` 並回報 `39 passed, 1 skipped in 3.00s` 於 `2026-12-04T16:51:34.6614726Z`。這解決了 CI 中離線執行固定版本測試的問題，但不包括本地鏡像限制。
- **Labs 伺服器的 Inspector.** 此變更沒有重新執行；較早記錄的執行結果在 `VALIDATION.md`。stdio 線路測試涵蓋相同行為。
- **Inspector 網頁模式.** Inspector 2.17.0 預設使用舊版協定時期，因此除非傳入 `--protocol-era modern` ，否則針對僅支援現代協定的伺服器執行臨時 CLI 指令時會被拒絕。現有的 `npm run inspector` 指令碼及 README 均未變更；使用者可在 UI 中選擇現代時期。此處僅記錄為觀察結果。
- **TypeScript stdio 版本固定.** `serveStdio` 會將連線固定為第一個請求的版本。若第一個請求中的 `protocolVersion` 無效，會傳回 -32022；但在第一個有效請求之後，不會拒絕不同版本。這符合 TypeScript SDK 2.4.0 遷移說明所述，並非範例中的缺陷。
- **未在第 1 層執行:** Java、C# 及 Rust 範例 (沒有配置 JDK、/Maven、.NET SDK 或 Rust 工具鏈，而且這些程式碼均沒有變更)，以及第 1 層未觸及的範例測試套件。不要將這些情況解讀為支援缺口或 LEGACY 狀態。
- **儲存庫連結基準 (由協調人回報).** 已檢查 8,375 個已追蹤的 Markdown 檔案及 36,470 個本地目標候選項目，並篩除 56 個行內程式碼誤報。缺失的本地目標：英文 0 個、生成的翻譯 2,413 個 (例如 `translations/ar/01-CoreConcepts/README.md:71` 至 `./mcp-2026-07-28-release-candidate.md`，以及 `translations/ar/02-Security/README.md:492` 至 `./mcp-security-best-practices-2025.md`)。這些問題早於本次工作，不能手動編輯。外部 HTTP 連結 (共 54,630 個) 及 973 個包含錨點的連結均未檢查，因此不會聲稱整個儲存庫「完全沒有失效連結」。

### 分類後的 grep 例外

刻意不執行字面上完全零匹配的 grep。受保護的遷移課程以外，仍有以下命中：
：

- 確認 `Mcp-Session-Id` 不存在的否定斷言： `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`，以及 Java 和 Rust 測試。
- `05-AdvancedTopics/tests/test_advanced.py:195`，用以斷言 `ping` 及 `logging/setLevel` 會被拒絕。
- 歷史或說明性 `2025-11-25` 文字位於 `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` 及 `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` 和 `03-GettingStarted/tests/python/test_sampling.py` 在第 1 層時仍然存在；兩者均在第 2 層移除。
- 所有 `translations/` 內容均會重新生成，而非手動編輯。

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
`package.json`) 及本工作報告均無需重新生成。

## 第 2 層成果 (移除 PR)

日期：2026-12-04。分支 `leestott-mcp-invalid-sample-removals`.
基準： `leestott-migrate-samples-mcp-2026-07-28` 於
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

該 [移除記錄](#removal-ledger) 記錄每項實際刪除及其
替代項目。沒有 SDK 升級、沒有新增課程範例，也沒有手動編輯翻譯。

### 移除項目的驗證證據

本地執行環境：隔離的 CPython 3.13.17；MCP 2.3.0、pytest 9.2.0、
PyJWT 2.15.1、python-dotenv 1.2.2、OpenAI **3.60.0**, 及 httpx2 **2.16.2**.
供應商版本是用作診斷的替代版本，並非儲存庫固定的
OpenAI 3.61.0；請參閱下方限制。沒有降低任何清單中指定的版本。
Node 26.14.0 直接執行快取中的 Inspector 2.17.0 啟動程式，並將
`MCP_CATALOG_PATH` 範圍限制在工作階段產物，而非使用者的主目錄。
除非另有說明，以下所有指令均從儲存庫根目錄執行。

| 檢查項目 | 指令或證據 | 結果 |
| --- | --- | --- |
| 針對性延續測試/驗證回歸測試 | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 個通過，用時 4.20 秒；沒有警告 |
| 保留的 Module 03 Python 測試套件 | 使用相同警告旗標，並配合 `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 個通過，用時 39.72 秒；實際 SDK stdio/HTTP，直接供應商邊界已模擬，沒有警告 |
| 收集、依賴項目、語法 | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 收集到 47 項；沒有損壞的需求項目；結束碼為 0 |
| 測試套件選取及登錄表 | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 個通過；選取了 30 個可執行的測試套件根目錄；沒有已退役的範例根目錄 |
| 現有的當前 MRTR 替代項目 | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | 結束碼為 0； `Protocol: 2026-07-28 complete`、七個工具、資源/提示結果、 `beginner brief about weather`、三項觀察結果 |
| Inspector，僅供測試使用的固定測試資料 | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`；使用以下項目重複測試： `--method tools/call --tool-name list_records` | 列出 `record` 及 `list_records`；傳回空清單， `isError: false`；結束碼為 0 |
| Inspector，保留的 MRTR 伺服器 | 相同的 `tools/list` 指令，並使用 `05-AdvancedTopics/samples/advanced_server.py` | 七個現行工具；結束碼為 0。SDK 用戶端測試有測試互動式 elicitation，這次 CLI 呼叫則沒有/測試 |
| 所有英文本地連結及錨點 | 唯讀 `md_link_audit.py --english` 資料來自第 1 層工作階段，JSON 報告則在本工作階段中 | 177 個英文 Markdown 檔案、1,696 個本地連結、0 個缺失目標、0 個錯誤錨點；沒有擷取 1,061 個外部連結 |
| 整個儲存庫的本地目標 | 協調人的行內/參照 PowerShell 稽核，在暫存刪除項目後執行 | 8,372 個 Markdown 檔案、36,370 個本地目的地候選項目、英文缺失 0 個；生成的翻譯缺失 2,468 個 |
| 受保護檔案及刪除項目 | `git diff --cached --exit-code` 翻譯、已翻譯圖片、What's Changed 課程，以及兩個 Module 05 替代課程；並對所有已刪除路徑進行檔案系統存在性檢查 | 受保護內容未變；已刪除目標不存在 |

保留的涵蓋範圍：中期 `input_required` 及已完成的結果、探索、
快取提示、不支援的版本錯誤、缺少 elicitation 功能、
遭竄改的/過期狀態、變更的引數、錯誤工具重用、已驗證的
主體綁定、已接受的/已拒絕的/已取消的輸入，以及相同的重播。
原始授權重試現在會使用新的 JSON-RPC ID。既有的否定
線路測試對已移除標頭的斷言/及方法仍然保留。

### 移除項目的其餘限制

- **Markdown lint 未能全部通過.** 預設 `markdownlint-cli2` 針對這十個
  已變更 Markdown 檔案的檢查結果為 757 項發現，相較第 1 層基準的 747 項。只有 MD013
  （80 欄行長度） (出現在新增行中，主要是) 必需的盤點
  證據表格；沒有新增非行長度規則的失敗項目。/儲存庫要求行長合理，但沒有硬性限制。現有
  格式並未在此移除層中重新編排。
  ：未驗證
- **已設定的套件代理伺服器.** 提供的 OpenAI 版本最高只有 3.60.0，因此安裝未變更的
  需求項目會失敗。直接連線 PyPI 時，與
  `openai==3.61.0` 的 TLS 握手失敗。47 項測試執行使用診斷用 OpenAI 3.60.0；
  `files.pythonhosted.org`這並不能證明使用了固定的供應商版本。沒有使用不安全的 TLS 覆寫，
  也沒有變更共用機器設定或儲存庫中的固定版本。
  ：需要重新生成翻譯
- **缺失的 2,468 個本地.** 目標包括基準的 2,413 個目標，另加
  55 個新增的過時連結 <strong>仍然連結至</strong>:
  `translations/<language>/03-GettingStarted/02-client/README.md` 英文用戶端來源現已指向可執行的解決方案。請重新生成
  全部 55 個對應版本，而不是手動編輯或保留虛假的程式碼替代內容。 `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  ：連結範圍
  整個儲存庫的正規表示式稽核不會擷取 54,491 個
- **外部連結候選項目，也不會驗證 981 個包含錨點的候選項目。.** 獨立的英文稽核會驗證本地 Markdown 錨點，而非所有
  翻譯後的錨點或完整的已渲染網站。候選項目數量與
  初次稽核不同，因為較早階段已篩除行內程式碼誤報。
  這表示英文本地參照沒有失效，而非整個儲存庫完全沒有失效連結。
  ：未變更範例的執行環境
  Rust、Java 及 C
- **未在本地執行；.** 沒有安裝相應的 SDK，而且其原始碼並未變更。# 實際供應商呼叫及雲端授權仍屬
  未驗證
  ，因為沒有 **認證資料。新的固定測試資料僅供測試，並非可部署的新課程。** 著手處理前
  並未作出任何課程替代方案。
- **刻意不聲稱 grep 命中數為零.** 已移除功能的名稱
  仍見於否定測試、歷史記錄、棄用說明、
  受保護的 what's-changed 課程、不可變更的翻譯，以及 Apps
  工具名稱中。第 14 課的有效 Sampling 實作已刪除；名稱
  並未為了製造零命中而隱去。

### 用於重新產生第 2 層內容的英文原文

請在下列產生的語言中重新產生這些已變更的英文原文；不要手動編輯已翻譯檔案：
請勿手動編輯已翻譯檔案：

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

透過翻譯工作流程協調或移除這些已刪除原文的過時產生版本：
透過翻譯工作流程：

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

本工作報告及非 Markdown 夾具/設定/測試檔案毋須
重新產生翻譯。現有的產生連結可維持過時狀態，直至該工作流程執行；本 PR 並未假裝已修正這些連結。
直至該工作流程執行；本 PR 並未假裝已修正這些連結。

### 翻譯清理請求：受阻

後續請求刪除過時翻譯。對已追蹤路徑進行檢查後
發現 **165 個確實無對應原文的已翻譯檔案**: 上述三個已刪除的英文
README 路徑在全部 55 種產生語言中均有對應檔案。
55 份已翻譯的第 14 課根目錄 README 目前有英文原文 (即
替代說明)，而 55 份包含過時 Rust
連結的用戶端課程亦然。這 110 個檔案需要重新產生，而非整份刪除。

本分支並未提供有文件記載的 Co-op Translator 工作流程：
`.github/workflows/` 僅包含 `samples-ci.yml`。存放庫目前啟用的
工作流程清單亦沒有翻譯/清理工作流程。因此，
無法執行自動清理。沒有手動編輯產生檔案，亦沒有使用刪除指令碼作為替代方案。存放庫維護者需要恢復
已核准的翻譯程序，以協調 165 個無對應原文的檔案並
重新產生受影響的原文；本 PR 並未聲稱已完成此事。
本 PR 並未聲稱已完成此事。

## 第 3 層成果 (功能 PR)

日期：2026-12-04。新範例採用存放庫現有的目標版本鎖定，而非降級至首次支援版本下限。沒有編輯任何產生的翻譯。
沒有編輯任何產生的翻譯。

### 無狀態核心範例

新增 [03.17](../03-GettingStarted/17-stateless-core/README.md) Python、
TypeScript 和 C# 伺服器及 SDK 用戶端。兩個獨立的 HTTP 監聽器
共用一個有界的程序內儲存區；第三個監聽器以循環方式轉送。
這證明了跨監聽器控制代碼可用，並非獨立程序的持久儲存。
所有監聽器僅限迴路位址。公開教學用憑證並非真正的
驗證資料，而且 `clientInfo` 不會提供擁有者。

| 實作 | 新增版本鎖定 | 建置/執行證據 | Inspector 2.17.0、現代 STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0；uvicorn 0.54.0；httpx2 2.17.0 | 五項測試在 Python 3.13.17 上通過，並使用 `-W error`；本機 httpx2 為 2.16.2，因此使用精確版本鎖定的 HTTP 驗證 <strong>尚未驗證</strong> | `tools/list` 及 `tools/call create_basket` 在相同診斷環境中通過 |
| TypeScript | 模組化用戶端/伺服器/core 2.4.0；node adapter 2.1.2；zod 4.6.7；TypeScript 6.0.3 | `npm run build`；五項測試在 Node 26.14.0 上通過 | `tools/list` 及 `tools/call create_basket` 通過 |
| C# | ModelContextProtocol / AspNetCore 2.4.0；net10.0 | SDK 10.0.404 建置：零警告/錯誤；五項測試通過 | `tools/list` 及 `tools/call create_basket` 通過 |

各語言 README 中列有指令。共用的標準程式庫測試驅動程式
會執行實際的 SDK 實作，並記錄實際 SDK 用戶端的 HTTP
流量。它會驗證探索、每個請求的中繼資料、相符的路由
標頭、 `complete`、私有的/零 TTL 工具清單提示、穩定的工具排序、
不支援的版本 (`-32022`)、缺少中繼資料 (`-32602`)、具名標頭
不符 (`-32020`)、跨複本延續、拒絕錯誤擁有者、不允許的
文件金鑰、冪等新增，以及本機 HTTP 邊界拒絕。
全新的 STDIO 程序會獨立測試開啟版本拒絕。

審查發現 TypeScript 閘道程式錯誤被測試記錄器的
標頭正規化掩蓋。直接傳送分塊請求，在修正前重現了 HTTP 500。
閘道現會在轉送緩衝後的本文之前，移除傳入的 `Transfer-Encoding` 標頭
以及 `Content-Length` 。 `fetch`.
共用的跨複本測試會直接透過三個閘道傳送真實的分塊建立與延續
請求，不經過記錄器。

Python 精確版本鎖定的套件還原因設定的 Proxy 僅提供至
httpx2 2.16.2 而失敗。透過 PyPI 安全重試時找到 2.17.0，但與 files.pythonhosted.org 的 TLS
交握失敗。沒有降低版本鎖定，亦沒有停用 TLS 驗證。其後精確版本鎖定的 CI 通過，如下所述。Inspector 的 C
關閉記錄# 包括取消其自動訂閱；指令以零狀態碼結束。
這不是棄用警告，也不是經測試的訂閱課程。
這不是棄用警告，也不是經測試的訂閱課程。

### 多輪往返範例

新增 [03.18](../03-GettingStarted/18-multi-round-trip/README.md) 至相同的三種
語言，並採用相同 SDK/執行時版本鎖定。唯讀 `preview_note` 工具
會要求選擇一項非敏感的樣式。Python 和/TypeScript 會明確重試；
C# 則使用 SDK 的輸入處理器。所有用戶端都會等待決定。

| 實作 | 狀態保護及能力處理 | 建置/執行證據 | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`、隨機金鑰、呼叫者/請求綁定、十分鐘 TTL；明確的表單能力閘控 | 五項測試通過，使用 `-W error`；本機 httpx2 2.16.2 表示精確的 2.17.0 驗證 <strong>尚未驗證</strong> | 現代 STDIO 探索及 `tools/list` 通過 |
| TypeScript | SDK 簽署編碼器、隨機金鑰、呼叫者/方法綁定、已檢查的工具/主題、TTL；SDK 會對每個新的輸入請求進行閘控 | 建置通過；五項測試通過 | 現代 STDIO 探索及 `tools/list` 通過 |
| C# | 暫時性限時資料保護、呼叫者/方法/工具/主題綁定；明確的能力例外 | 建置：零警告/錯誤；五項測試通過 | 現代 STDIO 探索及 `tools/list` 通過 |

涵蓋原始 `input_required` 和 `complete` 結果、缺少/僅 URL
表單能力、重新提示能力檢查、接受/拒絕/取消、無效
樣式、缺少答案、修改狀態、過期、不同呼叫者/主題，以及
唯讀預覽的安全重播。實際 SDK 用戶端會透過
STDIO 和 HTTP 測試，包括拒絕/取消/未識別的輸入。已記錄的 HTTP
流量證明重試 ID 為全新、狀態完全回送、引數不變，並包含
`inputResponses`、表單能力、中繼資料及路由標頭。
Inspector 執行僅證明探索功能， <strong>並非</strong> 互動流程已完成。

Python 和 C# 會在每次工具呼叫時拒絕缺少表單能力的情況。TypeScript
會對新的輸入請求進行閘控；已有答案後收到完整結果，則
毋須再次檢查輸入能力。沒有任何語言將狀態完整性視為
一次性使用強制機制。TypeScript 權杖已簽署，並未加密。所有金鑰
都只存在於程序內；沒有聲稱測試了正式環境身分識別、持久 nonce 儲存區、分散式
金鑰服務或外部提供者。

### 尚存缺口及驗證界限

- 已具備 P1 實作及主要語言的一致性。Python 精確
  相依套件的執行仍受本機環境阻礙，而非 SDK 缺口；
  其後兩個新的 Python 範例均通過精確版本鎖定的 Linux CI。
  第 2 層的 Linux CI 另外安裝了 mcp 2.3.0，並通過 47 項共用測試
  ([執行編號 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  但這並非新範例或 httpx2 2.17.0 的證據。
- P2 訂閱、Tasks、OpenTelemetry 傳播、進階 JSON Schema
  練習、快取命中隔離，以及額外的 Apps/驗證語言一致性
  暫緩處理。現有的 TypeScript Apps/不會重複製作 CIMD 範例。
  Java 2.2 現代用戶端擴充功能的限制仍是已另行確認的
  版本說明缺口；沒有推斷任何新的不支援 SDK 聲明。
- 兩個範例系列均已在現有的範例 CI 機制中註冊。共用
  驅動程式變更會選取全部六個範例；課程專屬測試會選取
  相應的三種語言版本。選取器測試套件通過 53 項測試。
- 全部八份新 README 均通過 markdownlint-cli2 0.24.2 檢查，並停用 MD013
  ，因為本存放庫沒有強制行長限制。相依套件的
  `node_modules` 文件不包括在內。
- 英文本機目標及標題片段會與外部 URL 及產生的翻譯分開檢查。已暫存原文的稽核檢查了
  185 份英文檔案及 1,748 個本機連結：沒有缺少的目標，也沒有錯誤的
  片段；未擷取 1,087 個外部連結。外部 HTTP 是否可用，以及
  產生翻譯是否已修復，仍然
  尚未驗證 **；第 2 層的清理** 阻礙仍然存在。不會聲稱全存放庫的失效連結數為零。
  不會聲稱全存放庫的失效連結數為零。
- 重複執行的已追蹤檔案模式稽核仍會找到歷史說明、
  否定測試、現有相容性內容及產生的翻譯。
  新伺服器不會實作已移除的操作；共用驅動程式中的不存在性
  斷言是刻意設計的。沒有抹去歷史清單來
  製造字面上的零命中結果。

### 安全性後續處理

未解決事項分流檢查未發現一般開放問題回報安全缺陷。
Dependabot 警示 1599/及 1601 指出 `python-dotenv==1.2.1` Python 中的
model-client 及 scoped-auth 解決方案存在問題。另一個獨立提交將兩者鎖定至 1.2.2，即
首個修補以下項目的版本
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
六項 model-client/auth 重點測試均通過，並將警告視為錯誤。
這些範例會載入 dotenv 檔案；未發現使用公告中受影響的重寫 API，
因此不會聲稱範例可被利用。

GitHub 即時檢查顯示 1599/及 1601 仍處於開啟狀態，直至此修正合併至預設
分支並重新掃描為止。警示 1602/及 1603 已在第 14 課移除內容合併至 main 後修正；
1310 亦已修正。沒有手動關閉任何警示。

最後一次 npm 還原亦揭示了兩項傳遞式 `cross-spawn` 安全公告，影響
兩個新的 TypeScript 鎖定檔：嚴重級別
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
及高級別 [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
兩者均影響解析出的 7.0.6，並已在 7.1.0 修補。範例用戶端
會啟動已固定的可執行檔，而非接受任意指令；這項
相依套件問題並非聲稱已證明範例可被利用。

設定的 npm 鏡像沒有 7.1.0，而直接連線至 npm registry 的 TLS 亦告失敗。
依照現有 lesson-3.05 慣例，兩份新 manifest 現在會覆寫
`cross-spawn` 為不可變更提交中的上游 7.1.0 發佈封存檔
`515dc55a97592a3d96745b8ed47d084baff00f1f`。該附註式發佈標籤已透過 GitHub 檢查；其標籤未經 GPG 驗證。
npm 產生了鎖定項目及 SHA-512 完整性值，並
驗證了封存檔。 `npm ci` 驗證了封存檔。 `npm ls cross-spawn`
每個範例只回報 7.1.0。兩項建置及全部十項 TypeScript 測試
再次通過。MCP SDK 版本鎖定維持不變。

其後一次 `npm audit --json` 在設定的稽核 Proxy 上因 HTTP 429 而失敗。第二個範例的重複稽核在遇到該速率
限制後未有嘗試。因此，新一輪完整 npm audit
尚未驗證 <strong>並非聲稱漏洞數為零</strong>, ；兩項特定安全公告的受影響版本範圍及已修補的上游版本，均已透過 GitHub
獨立核實。
獨立核實。

### 功能 PR 開啟後的 CI 證據

[執行編號 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
已於修訂版本 `271314b463f09e460101b68ab10130c1373491f5`,
成功完成，時間早於獨立的 cross-spawn 後續修正。六個新增範例工作均已通過。
Python 無狀態工作 `145239511138` 已安裝 `httpx2==2.17.0` 並通過
五項測試，用時 5.978 秒；MRTR 工作 `145239511018` 安裝了相同的精確版本鎖定，並
通過五項測試，用時 9.536 秒。這解決了這些未變更 Python 原文的精確版本鎖定執行問題，且沒有掩飾本機鏡像的限制。
本機鏡像的限制。
共用 Python 工作 `145239515462` 安裝了 dotenv 1.2.2，並通過 47 項測試。
其後僅變更相依套件的 TypeScript 修改已在本機重新建置及測試；
這次較早的 CI 執行並非其最終鎖定檔的證據。

### 用於重新產生第 3 層內容的英文原文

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

工作報告及程式碼/組態/測試檔案無須翻譯。
移除層已透過 PR 1353 合併；功能 PR 以 main 為目標
無須 rebase，亦不要再次包含那些刪除項目。

## PR 分拆及翻譯重新產生

1. `chore(samples): migrate to MCP spec 2026-07-28`：此清單、剩餘的
   遷移、相依測試/文件，以及實際驗證證據。
2. `chore(content): remove samples invalid under MCP 2026-07-28`：已核准範圍內的
   移除項目、替代說明、連結及測試套件登記；請列明原因。
3. `feat(samples): add MCP 2026-07-28 samples`：先處理 P1 範例，每個
   新範例各自提交一次，確保可執行且各語言一致，然後只在有支援並已驗證的情況下處理 P2。

每個 PR 必須包含相關表格、實際版本變更 (包括
若固定版本已相符，請填寫「無」)、執行證據、尚未解決的差距，以及
需要重新產生翻譯的確切英文檔案。
後續 PR 相依於前一層；在
移除層完成審查前，不要合併新內容。不要自動合併任何 PR。

第 1 層實際英文來源清單位於
[第 1 層成果](#english-files-needing-translation-regeneration)；第 2 層的
清單位於 [第 2 層成果](#english-sources-for-layer-2-regeneration).
第 3 層必須加入自己的 `git diff --name-only` 清單。對應的已產生語言為：ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW。
zh-HK, zh-MO, zh-TW。

較此快照更早的英文遷移檔案亦可能需要重新產生翻譯：
仍有 2,896 個相符的翻譯包含協定術語。這個數字
只是清查標記，並不能證明所有這些翻譯都有誤。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->