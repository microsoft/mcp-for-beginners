# MCP 2026-07-28 遷移盤點

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**盤點日期:** 2026-12-04.
**基準:** `752147d06c4577ba597d187625e29159ffa7b783`.
**狀態:** 盤點涵蓋第 1 層遷移、第 2 層移除及第 3 層範例結果；
並非全儲存庫的完成證明。
第 1 層 (遷移) 結果記錄於
[第 1 層結果](#layer-1-outcomes-migration-pr)。實際刪除項目記錄於
中的 [移除紀錄](#removal-ledger) 以及
[第 2 層結果](#layer-2-outcomes-removal-pr)。新的可執行範例及
剩餘差距記錄於 [第 3 層結果](#layer-3-outcomes-feature-pr).

## 範圍與方法

在編輯任何儲存庫檔案之前，已列舉全部 13,887 個受追蹤路徑。
已搜尋文字檔案（包括每份受追蹤的翻譯）中的指定
版本、生命週期、Roots、Sampling、Logging、傳輸、Tasks 與進度
模式。依賴項資訊清單的盤點不受關鍵字搜尋結果影響，另行進行。
盤點發現 77 份資訊清單、160 份英文課程/範例 README 或模組
Markdown 項目、156 份符合新舊協定詞彙的英文檔案，以及
55 個語言目錄中的 2,896 份符合條件的翻譯檔案。
這些是檔案數量，不是有問題的範例數量。

搜尋項目包含 `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`、工作階段儲存區、
黏性路由、 `roots/list`, `list_roots`, `listRoots`、Roots 回呼/變更
通知、 `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`、資源訂閱、 `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`以及用戶端至伺服器的進度。
擴充檔案集合也包含筆記本、指令碼、資訊清單與鎖定檔。

大多數範例已在先前的變更中移植。搜尋到某個詞並不能
證明存在舊版線路行為。例如，負向測試會確認已移除的標頭
不存在；Apps 課程有一個名稱普通的工具，叫做 `ping`；而 Java
則使用 `initialize` 作為金鑰產生器。這些都不是協定的保持連線機制。

## 權威來源與請求內容的差異

分類範例前請先閱讀：

- [最終變更日誌](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [已棄用功能登錄表](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [候選版本公告](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDK 棄用項目](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [現有的遷移課程](../01-CoreConcepts/mcp-2026-07-28.md)
- [最終版本規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [最終 MRTR 規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks 擴充功能](https://modelcontextprotocol.io/extensions/tasks)

| 要求的功能群組 | 已驗證狀態與實作影響 |
| --- | --- |
| 交握、協定工作階段標頭、協定保持連線 | 已從現代核心移除；保留負向測試與刻意保留的相容性文件，不要在目前建議的用法中使用。 |
| Roots、Sampling、Logging 功能 | 已棄用，尚未移除；最早可移除時間為 2027-07-28 或之後的修訂版。新範例中不要加入這些功能。 |
| Sampling 替代方案 | 規範登錄表建議直接使用 provider API。MRTR 會改變仍已棄用的 Sampling 負載傳遞方式；不會讓 Sampling 成為現行且未棄用的功能。請優先採用現有的直接 provider 範例。 |
| Elicitation | 使用 MRTR。最終 `inputRequests` 值包含 `method` 與 `params`；請勿照抄候選版本公告中已過時的 `type`/`schema` 格式。 |
| Roots 替代方案 | 使用明確的工具引數、資源 URI 或伺服器設定。嵌入 Roots 請求屬於相容性支援，並非新設計的首選。 |
| 請求中繼資料 | 必須提供協定版本與用戶端功能；用戶端識別資訊為 SHOULD，而非 MUST。這些範例會傳送識別資訊，但它不是驗證機制。 |
| 探索與 HTTP 路由 | 實作探索；在 HTTP 標頭中反映方法與協定版本。 `Mcp-Name` 適用於具名作業，不適用於所有 RPC。 |
| 結果與快取提示 | 一般核心結果使用 `complete`；MRTR 使用 `input_required`。可快取的已完成探索/list/read 結果需要 `ttlMs` 與 `cacheScope`；並非所有結果都可快取。 |
| Tasks | 此擴充功能引入 `resultType: "task"`。應予以保留，不要強制讓每個回應都使用 `complete`。使用 get/update/cancel；已移除的 list/結果作業並非替代方案。 |
| 通知與串流 | 變更時使用已選擇加入的 POST 回應訂閱。進度由伺服器傳送至用戶端，並限定於請求範圍。沒有獨立 GET 或事件重播/續傳功能。 |
| 記錄 | 優先使用語言內建的記錄功能寫入 stderr，並使用 OpenTelemetry。每個請求的協定記錄仍是已棄用的相容性行為，不應作為新的可觀測性範例。 |
| 授權與結構描述 | 兌換程式碼前，若有 issuer 則須驗證；將憑證綁定至 issuer；優先使用 CIMD/預先註冊，而非 DCR。使用實際支援 JSON Schema 2020-12 的功能，包括本機參照與有界驗證。 |
| 字面上的零符合項目稽核 | 與保留翻譯、必要的歷史遷移報告/說明、負向測試及有效的內嵌相容性負載不相容。應回報原始符合數並分類每個例外；不要刪除有用的測試，也不要竄改歷史來製造零符合項目。 |

已棄用功能登錄表中「沒有功能遭到移除」的說法 *依據
生命週期政策* 並不會否定變更日誌中具有破壞性的移除項目。
應以最終規格為準，而非歷史上的候選版本公告。

## SDK 支援

已查閱發行說明，而非根據主版本推斷協定支援情況。
支援下限與儲存庫中測試所用的/固定目標版本是兩回事。
保留 [AGENTS.md](../AGENTS.md)所要求的目前目標版本，不要
將已遷移的範例降級至第一個支援版本。
不會只因缺少本機編譯器或套件鏡像，就將範例標記為 LEGACY。

| SDK | 根據發行證據確認的首個穩定支援版本 | 現有儲存庫目標版本 | 注意事項 |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | 使用 `MCPServer` 與現代版 `Client`；檢查實際探索流量。 |
| TypeScript/JavaScript 模組化 SDK | [核心 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) 以及相符的模組化套件 | 2.4.0；Node adapter 2.1.2 | 舊版單體/舊版 adapter 並非目標。各套件的 adapter 版本各自獨立。 |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0，net10.0 | 驗證探索/每個請求的協商，而不只是套件參照。 |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | 使用 `io.modelcontextprotocol.modern`。發行說明明確指出，現代用戶端擴充功能尚未支援。 |
| Spring AI | [已驗證支援版本 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | 明確的 `MODERN` 已存在於伺服器設定中。尚未獨立確認最早支援的版本。 |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` 單獨使用仍會選取舊版生命週期；請使用明確的探索生命週期。 |
| Inspector | [目前穩定版本 2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | 此版本包含安全性修正。請勿以較舊的鏡像預設值取代。 |

## 範例盤點與決策

含大括號的路徑代表同層資料夾，不代表還有其他未檢查的專案。
`ok` 表示靜態盤點中未發現正在使用的禁止項目；執行狀態
仍為 <strong>未驗證</strong> 直到下方記錄結果為止。SDK 版本受到支援，不代表
所有選用擴充功能都已實作。共用測試資訊清單沿用所屬範例的 SDK；僅使用雲端 SDK 的範例並非 MCP 伺服器 SDK。
。

| 檔案/資料夾 | 課程 | 語言/SDK | 使用的功能 | 狀態 (已移除/已棄用/正常) | SDK 是否支援 2026-07-28？ (是/否 + 版本) | 決策 (遷移 / 移除 / 舊版 / 保留) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | 安全性 | TypeScript 模組化 SDK | 現代 HTTP、CIMD、issuer 檢查、明確的 DCR 相容性 | 正常 | 是，2.4.0 | 保留 |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | 第一個伺服器 | C#、Spring AI、Python、Rust、TypeScript | 探索、工具、stdio/HTTP、中繼資料 | 正常 | 是，2.4.0 / 2.1.0，搭配 Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | 保留 |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | 用戶端 | C#、Java、Python、Rust、TypeScript | 現代探索與計算機呼叫 | 正常 | 是，2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | 保留 |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | 用戶端清單 | C#、Java、Python、TypeScript | 測試套件涵蓋的現代用戶端範例 | 正常 | 是，所屬測試套件已固定目標版本 | 保留 |
| `03-GettingStarted/02-client/client_example_rust.rs` | 孤立的用戶端清單 | Rust | 舊版 `serve()` 以及不存在的同層計算機路徑 | 已移除 | 是，rmcp 3.12.1 支援替代方案 | 移除：已於第 2 層完成；與可執行的 Rust 解決方案重複 |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | 模型用戶端 | C#、Java、Python、Rust、TypeScript | 直接整合 provider 與工具分派 | 正常 | 是，所屬資訊清單使用目前目標版本 | 保留 |
| `03-GettingStarted/04-vscode/solution` | VS Code | 主機設定 | 啟動本機計算機 | 正常 | 是，參照現代伺服器；主機支援另行處理 | 保留 |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#、Python | 現代本機傳輸 | 正常 | 是，2.4.0 / 2.3.0 | 保留 |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | 目前的模組化伺服器，但套件說明已過時 | 正常 | 是，2.4.0 | 遷移：修正規格標籤並驗證可執行檔。 **已於第 1 層完成:** `package.json` 說明現已標示 2026-07-28；已驗證建置、原始 stdio 線路及 Inspector 2.17.0 (請參閱結果) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#、Python | 請求範圍的進度與無狀態呼叫 | 正常 | 是，2.4.0 / 2.3.0 | 保留 |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | 現代用戶端、MODERN 伺服器、進度 | 正常 | 是，2.2.0 / Spring AI 2.1.0 | 保留 |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | 明確探索、無狀態 HTTP | 正常 | 是，3.12.1 | 保留 |
| `03-GettingStarted/07-aitk/solution` | 工具組作業 | Python 清單 | 計算機平方根工具 | 正常 | 是，參照 Python 2.3.0 解決方案 | 保留 |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | 進階伺服器 | Python/TypeScript | 結構描述與低階工具處理常式 | 正常 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | 本機 bearer 驗證 | Python/TypeScript | 受保護的現代端點 | 正常 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT 實驗課程 | JWT 程式庫，不含 MCP SDK | 權杖驗證練習 | 正常 | 是，透過附帶的現代驗證範例；不含獨立 MCP 相依項 | 保留 |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | 範圍限定驗證 | Python/TypeScript | JWT 存取權杖與現代工具 | 正常 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/14-sampling/code/python` | 由用戶端擁有的模型請求 | Python | MRTR 嵌入已棄用的 Sampling、provider 回呼、直接呼叫 LLM 的比較 | 已棄用 | 是，2.3.0；不屬於 SDK 不支援的例外 | 移除：已於第 2 層完成；已連結直接 provider 與 elicitation 替代方案 |
| `03-GettingStarted/14-sampling/solution/python` | 產品描述作業 | Python | 透過 MRTR 使用相同的已棄用 Sampling payload | 已棄用 | 是，2.3.0 | 移除：已在第 2 層完成；有用的學習重點已保留在替代說明中 |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript；ext-apps | UI 資源、沙箱化主機、應用程式工具呼叫 | 可 | 是，核心 2.4.0；ext-apps 2.0.4 | 保留；區分應用程式工具名稱與已移除的核心 RPC |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps 啟動器 | npm 包裝程式 | 啟動子專案 | 可 | 是，透過子專案資訊清單 | 保留 |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider SDK | 透過外部服務探索 Toolbox | 可 | 是，MCP 2.3.0；尚未驗證線上服務 | 保留 |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | 計算器 | 六種主要語言 | 工具、探索、現代傳輸 | 可 | 是，目標版本固定為目前版本 | 保留 |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | 共用檢查 | C#、Node、Python | 現代行為的正向測試，以及已移除方法的負向斷言 | 可 | 是，依所屬範例固定的版本 | 僅遷移與變更內容相依的測試/已移除的範例；保留負向斷言 |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | 實務部署 | C#/Aspire | 現代 HTTP 與服務預設值 | 可 | 是，MCP 2.4.0；基礎架構專案沒有 MCP 相依性 | 保留 |
| `04-PracticalImplementation/samples/java/containerapp` | 內容安全 | Java/LangChain4j | 現代工具呼叫與外部安全性提供者 | 可 | 是，已設定現代用戶端；提供者需要認證資訊 | 保留 |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | 實務伺服器 | JavaScript、TypeScript、Python | 現代工具/資源/提示 | 可 | 是，2.4.0 / 2.3.0 | 保留 |
| `04-PracticalImplementation/pagination` | 分頁 | Python | 有限制的清單與游標 | 可 | 是，共用 Python 2.3.0 測試套件 | 保留 |
| `05-AdvancedTopics/samples` 以及根目錄 requirements | 共用進階測試套件 | Python | 明確控制代碼、MRTR elicitation、進度、直接提供者、佇列傳輸 | 可 | 是，2.3.0 | 保留；另行擴充語言涵蓋範圍 |
| `05-AdvancedTopics/mcp-root-contexts` | 明確脈絡 | Python 共用測試套件 | 明確引數/資源與已授權控制代碼，而非 Roots 能力 | 可 | 是，2.3.0 | 保留：已是實用的替代方案 |
| `05-AdvancedTopics/mcp-sampling` | 直接提供者生成 | Python 共用測試套件 | 提供者 Responses API，而非通訊協定 Sampling | 可 | 是，2.3.0 | 保留：登錄庫建議的替代方案 |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | 現代受保護伺服器 | 可 | 是，2.2.0 / 2.1.0 | 保留 |
| `05-AdvancedTopics/web-search-mcp` | 網頁搜尋 | Python 共用測試套件 | 搜尋工具與直接提供者呼叫 | 可 | 是，2.3.0 | 保留 |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | 代理整合 | Python/notebook | 本機 MCP 橋接與雲端邊界 | 可 | 是，共用版本固定為 2.3.0；尚未驗證線上服務 | 保留 |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | 代管代理 | 提供者/代理 SDK | 外部 Toolbox 核准與工具搜尋 | 可 | 沒有直接 MCP 伺服器 SDK；尚未驗證外部通訊協定 | 保留，並明確保留服務版本注意事項 |
| `06-CommunityContributions/samples/python` | CSV 貢獻 | Python | 現代工具與有界限的 CSV 輸入 | 可 | 是，2.3.0 | 保留 |
| `07-LessonsfromEarlyAdoption/samples/python` | 早期採用情境 | Python | 現代工具與隔離提供者的測試 | 可 | 是，2.3.0 | 保留 |
| `08-BestPractices/samples/python` | 最佳實務 | Python | 工具驗證、有界限的行為、現代中繼資料 | 可 | 是，2.3.0 | 保留 |
| `08-BestPractices/reliability-sidecars/python` | 可靠性 sidecar | Python，無 MCP 相依性 | 應用程式層級的重試與冪等性 | 可 | 沒有線路 SDK；可搭配現代伺服器使用 | 保留 |
| `09-CaseStudy/docs-mcp/solution/python` | 文件檢索 | Python | 現代文件工具與學習計畫 | 可 | 是，2.3.0 | 保留 |
| `09-CaseStudy/docs-mcp/solution/scenario3` | 編輯器文件 | 主機設定 | VS Code 中的外部伺服器 | 可 | 外部主機/尚未驗證伺服器行為 | 保留 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` 以及根目錄 pyproject | 工作流程實驗 | Python | 瀏覽器/天氣/GitHub 工具、探索、明確核准 | 可 | 是，2.3.0 | 保留 |
| `11-MCPServerHandsOnLabs/solution` 以及 requirements-test | 資料庫/RAG 實驗 | Python | 現代工具、MRTR、已棄用的通訊協定記錄呼叫 | 已棄用 | 是，2.3.0 | 將記錄輸出遷移至 stderr，並更新相依檢查/文件。 **已在第 1 層完成:** `sales_summary` 透過下列方式將記錄輸出至 stderr： `logging`；線路測試、五份實驗 README 以及 `VALIDATION.md` 已更新 (請參閱結果) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` 英文課程文字 | 課程內容 | 文件與行內程式碼片段 | 目前說明與歷史/棄用參照 | 可 | 將所屬 SDK 表格套用至程式碼片段 | 遷移殘留建議/僅導覽內容；保留正確警告 |
| `01-CoreConcepts/mcp-2026-07-28.md` | 變更內容 | 歷史比較 | 刻意保留的變更前/與變更後的線路範例 | 可 | 不是可執行的舊版範例 | 保留；絕不刪除 |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | 歷史證據 | 文件 | 先前修訂與記錄的限制 | 可 | 不是可執行的範例 | 保留歷史；附加目前結果 |
| `translations/**`, `translated_images/**` | 產生的課程內容 | 產生的副本 | 較舊的通訊協定參照，包括已移除英文課程中的內容 | 已棄用/已移除的參照 | 不要從譯文推斷 SDK 支援情況 | 保持不動；從受影響的英文來源重新產生 |

這份初始清單中沒有已確認的不支援 SDK 舊版範例。
不要因為在這台機器上執行失敗，就為具備現代功能的 SDK 加上錯誤的舊版標籤。
功能支援缺口應列入缺口表。

## 移除清單

第 2 層會從第 1 層基礎內容中刪除下列檔案。以下路徑是
歷史紀錄，並非指向已不存在檔案的連結。受保護的
變更內容課程與產生的翻譯維持不變。

| 實際移除或保留的區域 | 原因 | 替代內容 |
| --- | --- | --- |
| 刪除 `03-GettingStarted/02-client/client_example_rust.rs` | 舊版生命週期；與可執行的現代 Rust 用戶端重複，且沒有獨立的資訊清單/測試項目；參照不存在的同層伺服器 | [現代 Rust 解決方案](../03-GettingStarted/02-client/solution/rust/README.md)；用戶端課程保留該連結，並新增替代說明 |
| 刪除 `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR 傳輸是現代的，但 Sampling 仍已棄用；直接提供者的比較內容與既有生成教學重複 | [直接提供者模型用戶端](../03-GettingStarted/03-llm-client/README.md), [直接生成](../05-AdvancedTopics/mcp-sampling/README.md)，以及 [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| 刪除 `03-GettingStarted/14-sampling/solution/README.md` 以及 `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | 產品作業重複使用相同的已棄用功能，且依賴已刪除的提供者輔助程式 | [課程替代說明](../03-GettingStarted/14-sampling/README.md)；不新增重複作業，也不留下失效的未來範例連結 |
| 從以下位置移除教學課程區段與程式碼片段： `03-GettingStarted/14-sampling/README.md` | 舊文字錯誤地將 MRTR 描述成能使 Sampling 成為目前功能 | 在現有路徑新增簡短替代說明，包含直接提供者/目前的 elicitation 與規範性棄用/變更紀錄連結 |
| 刪除 `03-GettingStarted/tests/python/test_sampling.py`；僅替換與功能無關的保護檢查 | 範例專屬目錄/提供者檢查已不再有隸屬範例；刪除無關的延續保護會使涵蓋範圍倒退 | [僅供測試的 elicitation 固定裝置](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR 迴歸測試](../../../03-GettingStarted/tests/python/test_mrtr.py)，以及現有的 [直接提供者測試](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` 保留已驗證主體的綁定 |
| 獨立 Roots/Module 05 中的 Sampling 課程資料夾名稱 | 非移除對象：內容已教授明確脈絡/直接 API | 保留目前的替代內容並釐清棄用說明 |
| 名為 `ping` | 的 Apps 應用程式工具不是已移除的核心 RPC；一般 `tools/call` 名稱由應用程式自行定義 | 保留 Apps 功能；僅在需要避免混淆時釐清或重新命名 |

總共移除了 15 個檔案：Rust 清單、13 個第 14 課程式碼/文件
檔案，以及 Sampling 測試檔。課程路徑仍保留為簡短說明。
SDK 版本沒有變更；移除兩份過時的資訊清單不算版本升級。

傳入導覽修正涵蓋根目錄 `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`、用戶端與進階伺服器課程、Apps
導覽、共用 Python 測試文件，以及目前的 `changelog.md`
項目。歷史變更紀錄/稽核路徑提及僅作為歷史紀錄，不是有效的
連結或指示。 `.github/samples.json` 不再註冊這兩個
已刪除的範例；文件程式碼片段檢查也不再要求替代說明中包含 Python 程式碼區塊
，而 CI 選取迴歸測試會拒絕已退役的根目錄。

延續完整性、到期時間、請求/呼叫端綁定與相同請求重播
仍透過真實 SDK elicitation 涵蓋。僅供測試的固定裝置不是
新的缺口範例、生產核准系統，也不是第 3 層的替代品。

## 課程地圖

語言欄描述的是可執行的來源程式或示範程式碼片段，而非翻譯。
Module 03 通常支援 Python、TypeScript、C#、Java 和 Rust；其 JavaScript
計算器也是主要範例。Module 05 大多使用 Python，另有 Java
OAuth 與 Python/C# 代管代理。以下未列出的語言不代表 SDK 有問題。

| 模組/課程 | 概念 | 語言或形式 |
| --- | --- | --- |
| 00 導論；詞彙表 | 主機、用戶端、伺服器、術語 | 概念 |
| 01 核心概念；變更內容 | 工具/資源/提示、中繼資料、探索、歷史差異 | Python、JavaScript、C#、Java 程式碼片段；遷移圖 |
| 02 安全性；安全控制；最佳實務與快速參考頁面 | 授權邊界、提示注入、信任、範圍 | 概念、TypeScript CIMD 範例 |
| 02 Azure Content Safety 與實作指南 | 提供者安全邊界 | 連結至實務範例的概念 |
| 03.01 第一個伺服器 | 工具與傳輸 | Python、TypeScript、C#、Java、Rust |
| 03.02 用戶端 | 探索、工具清單/呼叫 | Python、TypeScript、C#、Java、Rust |
| 03.03 LLM 用戶端 | 由用戶端負責的直接提供者整合 | Python、TypeScript、C#、Java、Rust |
| 03.04 VS Code | 主機設定 | JSON 與可執行的伺服器連結 |
| 03.05 Stdio | 本機程序傳輸、stderr 使用規範 | Python、TypeScript、C# |
| 03.06 HTTP 串流 | 無狀態 HTTP、請求範圍的進度 | Python、C#、Java、Rust |
| 03.07 工具組 | 主機/模型實驗 | Python 作業與主機指南 |
| 03.08 測試 | 線路斷言與提供者模擬 | 共用 Python、Node、C#、Java、Rust 測試套件 |
| 03.09 部署 | 無狀態部署與授權 | 概念 |
| 03.10 進階 | 低階工具與驗證 | Python、TypeScript |
| 03.11 簡易驗證 | Bearer/JWT 存取權杖、範圍 | Python、TypeScript |
| 03.12 主機 | 主機專屬設定 | JSON 與指南 |
| 03.13 Inspector | 工具探索、執行、偵錯 | Inspector 命令 |
| 03.14 Sampling 替代說明 | 直接提供者與 elicitation 指引；教學課程已在第 2 層移除 | 僅供參考；沒有可執行的 Sampling 示範 |
| 03.15 Apps | UI 資源、工具、沙箱化主機 | 僅 TypeScript |
| 03.16 Foundry Toolbox | 外部 Toolbox 工具 | Python；需要雲端 |
| 03.17 無狀態核心 | 探索、中繼資料、明確控制代碼、循環監聽器、私有快取提示 | Python、TypeScript、C# |
| 03.18 多輪輸入 | Elicitation、使用者決策、受保護狀態、重試 ID、重播限制 | Python、TypeScript、C# |
| 03 計算器 | 工具實作、錯誤、現代線路檢查 | Python、TypeScript、JavaScript、C#、Java、Rust |
| 04 實務實作；分頁 | 工具/資源/提示、內容安全、部署、分頁 | Python、TypeScript、JavaScript、C#、Java；Python 中的分頁 |
| 05.01 整合 | 提供者邊界 | 共用 Python |
| 05.02 多模態 | 具型別的圖像/音訊/文字內容 | 共用 Python |
| 05.03 OAuth | 受 OAuth 保護的現代 MCP | Java/Spring AI |
| 05.04 明確脈絡 | 允許清單中的引數、資源 URI、會到期的控制代碼 | 共用 Python |
| 05.05 路由 | 應用程式路由；標頭指南 | 共用 Python；沒有可執行的標頭閘道 |
| 05.06 直接生成 | 直接提供者 API、預算、失敗處理 | 共用 Python |
| 05.07 擴充規模 | 複本與應用程式狀態 | 概念說明；沒有可執行的循環配置範例 |
| 05.08 安全性 | 逐項操作授權 | Python 連結與指南 |
| 05.09 網頁搜尋 | 由提供者支援的工具 | Python |
| 05.10 即時串流 | 有界進度/取消 | 共用 Python；沒有可執行的訂閱範例 |
| 05.11 即時搜尋 | 具情境感知的查詢 | 共用 Python |
| 05.12 Entra | 身分識別與授權 | 指南；雲端邊界 |
| 05.13 Foundry 代理程式整合 | MCP 橋接與提供者隔離 | Python/筆記本 |
| 05.14 情境工程 | 情境預算與擷取 | 共用 Python |
| 05.15 自訂傳輸 | 承載實際 MCP 訊息的行程內佇列 | Python |
| 05.16 通訊協定功能 | 探索、MRTR 徵詢、進度、快取提示 | 共用 Python |
| 05.17 對抗式代理程式 | 共用工具、相互對立的推理角色 | 共用 Python |
| 05.18 代管代理程式 | 工具箱探索、核准、工具搜尋 | Python、C#；需要雲端 |
| 06 社群 | 貢獻設計與有界 CSV 工具 | Python |
| 07 早期採用；Microsoft 伺服器 | 情境權衡與主機/服務邊界 | Python 情境與概念指南 |
| 08 最佳做法；可靠性附加元件 | 驗證、重試、冪等性、取消 | Python |
| 09 案例研究索引 | 正式環境模式與注意事項 | 概念說明 |
| 09 Azure DevOps/YouTube | 外部自動化與寫入核准 | 概念說明/外部 |
| 09 API Management | API 至工具閘道 | 外部/雲端指南 |
| 09 Docs MCP，情境 1–3 | 擷取、學習計畫、編輯器整合 | Python 與主機設定 |
| 09 Publora | 遠端發布與授權 | 外部服務指南 |
| 09 旅遊代理程式 | 代理程式協調 | 外部範例指南 |
| 10 實驗 1 | 模型與主機 | 工具組設定 |
| 10 實驗 2 | 瀏覽器工具與模型用戶端 | Python |
| 10 實驗 3 | 天氣伺服器與 Inspector | Python |
| 10 實驗 4 | 已授權的 GitHub/VS Code 自動化 | Python |
| 11.00 簡介 | 資料庫整合 | Python 共用零售解決方案 |
| 11.01 架構 | 儲存庫/提供者邊界 | Python 共用零售解決方案 |
| 11.02 安全性 | 商店授權與租用戶隔離 | Python 共用零售解決方案 |
| 11.03 設定 | 相依性與本機服務 | Python、SQL、容器 |
| 11.04 資料庫 | 結構描述、資料列安全性、向量 | SQL |
| 11.05 MCP 伺服器 | 新式生命週期與 MRTR | Python |
| 11.06 工具 | 有界零售查詢 | Python |
| 11.07 語意搜尋 | 嵌入邊界與擷取 | Python、PostgreSQL/pgvector |
| 11.08 測試 | 通訊協定與資料庫整合 | Python |
| 11.09 VS Code | 本機主機設定 | JSON |
| 11.10 部署 | 受保護的遠端邊界 | 指南；本機範例使用 stdio |
| 11.11 監控 | 應用程式記錄與指標 | Python；通訊協定記錄需要遷移 |
| 11.12 最佳做法 | 授權、失敗處理、作業 | Python 共用解決方案 |
| 12 工具；12.01 Copilot 應用程式 | 主機設定與工具核准 | 設定與指南 |

## 差距分析

P1 是核心伺服器/用戶端正確性，以及取代已移除的教學內容。
P2 是選用擴充功能、作業深度，以及額外的語言同等支援。
P3 是補充教學內容。建議路徑在實際存在前並非連結。
對整個儲存庫進行來源搜尋，未找到明確可執行的 `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`或 JSON Schema `2020-12` 練習。
SDK 隱含支援不等同於課程實際演練該功能。

| 概念 | 目前涵蓋了嗎？ (位置) | 差距 | 建議範例 | 目標模組 | 語言 | 優先順序 (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| 無狀態請求與明確控制代碼 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，於第 3 層新增 | 三種語言的差距已補足；分散式持久化不在範圍內 | 共用應用程式儲存區、明確的購物籃控制代碼、兩個接聽程式、不需親和性 | 03 | Python、TypeScript、C# | P1 |
| 探索與版本選擇 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，於第 3 層新增 | 三種語言的差距已補足；CI 已驗證精確的 Python 版本固定 | 實際 STDIO 探索、不支援的開啟版本錯誤、HTTP 復原、新式 SDK 專用用戶端 | 03 | Python、TypeScript、C# | P1 |
| MRTR 徵詢 | [03.18](../03-GettingStarted/18-multi-round-trip/README.md)，於第 3 層新增 | 三種語言的差距已補足；CI 已驗證精確的 Python 版本固定 | 非敏感的使用者輸入、接受/拒絕/取消、受保護狀態、精確回傳與全新 ID | 03 | Python、TypeScript、C# | P1 |
| Roots 替代方案 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，於第 3 層新增 | 三種語言的差距已補足 | 將允許清單中的文件索引鍵做為一般引數；不允許任意路徑或 Roots 功能 | 03 | Python、TypeScript、C# | P1 |
| Sampling 替代方案 | 03.03 的直接提供者用戶端；05.06 的生成； [替代方案說明](../03-GettingStarted/14-sampling/README.md) | 透過重複使用及新增跨語言使用者輸入/情境連結 | 不重複提供 Sampling 負載範例；MRTR 不會取消 Sampling 的棄用狀態 | 03 與 05 | 既有的 Python、TypeScript、C#、Java、Rust 用戶端 | P1 |
| 變更訂閱 | 通訊協定中的文字說明/串流課程 | 沒有可執行的選擇性串流、確認、通知標記、斷線清理 | `mcp-subscriptions` | 05 | Python、TypeScript、C# 來源驗證後 | P2 |
| Tasks 擴充功能 | 核心概念與遷移課程文字 | 沒有可執行的持久性工作/取得/更新/取消生命週期 | `mcp-tasks` 包含明確的擴充功能交涉與終止錯誤 | 05 | Python、TypeScript、C# 來源驗證後；已確認 Java 2.2 新式用戶端缺少擴充功能 | P2 |
| MCP Apps | 可執行的 TypeScript 伺服器/03.15 的主機 | Python/C# 同等支援與主機矩陣 | 擴充既有課程，而非再複製一份 TypeScript 範例 | 03.15 | Python、C# 僅限已驗證擴充功能 SDK API 時 | P2 |
| 快取範圍與路由標頭 | [03.17](../03-GettingStarted/17-stateless-core/README.md) 閘道與線路檢查 | 標頭一致性/已涵蓋 private 零 TTL 提示；快取命中隔離仍延後處理 | 不實作快取，也不宣稱已測試快取重用 | 03/05 | Python、TypeScript、C# | P2 |
| OpenTelemetry 與 stderr | stderr 記錄器與監控文字說明 | 沒有追蹤情境傳遞練習；零售範例仍會輸出已棄用的通訊協定記錄 | `mcp-observability`，明確 `_meta` 情境加上 stderr 擷取 | 05 | Python、TypeScript、C# 來源驗證後 | P2 |
| 授權強化 | TypeScript CIMD 範例與簽發者測試 | 額外語言的同等支援；不能假設已測試外部驗證服務 | 擴充既有驗證課程，而非重複新增 | 02 | Python、C# 已驗證驗證 SDK 支援後 | P2 |
| 完整 JSON Schema 2020-12 | 一般產生的結構描述 | 沒有專門展示 `$defs`/`$ref`/組合與非物件輸出 | `mcp-json-schema` 搭配僅限本機的參照解析與驗證界限 | 05 | Python、TypeScript、C# 來源驗證後 | P2 |
| 遷移前/遷移後 | 受保護的 01 變更說明課程 | 沒有可執行的並排遷移差異 | 確認替代範例後，將附註差異加入既有課程 | 01 | 先採用 Python；不要恢復舊版建議 | P3 |

## 驗證計畫與證據

**已完成盤點:** 完整追蹤檔案掃描、SDK 資訊清單、英文主題對照表、
官方規格比對，以及版本資訊支援檢查。
**第 1 層執行證據:** 記錄於
[第 1 層成果](#layer-1-outcomes-migration-pr)。第 1 層未變更的範例
未重新執行，先前的儲存庫測試聲明也不是最新的
證據。

初始環境探索只找到 Windows Store Python 啟動器；PATH 中沒有
Node/npm/Java/Maven/Rust 指令，且 .NET 啟動器回報沒有安裝
SDK。Python 盤點嘗試未啟動 Python 程序，因而停止；已完成的盤點改用 PowerShell
。/.NET 取代 Python。
遇到具體缺少工具的錯誤後，嘗試隔離式工具佈建，但不要
變更共用機器設定。不要將無法使用的執行階段歸咎於
沙箱，也不要將範例錯誤標示為 LEGACY。

針對每個已變更的/新範例記錄：精確的 SDK/執行階段、建置/測試指令、
結束代碼、通訊協定/版本錯誤、請求中繼資料、 `resultType`、快取提示、
其公開的功能，以及 Inspector 2.17.0 的結果。出現棄用警告時即判定失敗。
對原始 HTTP，驗證必要標頭及不存在通訊協定工作階段狀態。
僅在測試中模擬提供者邊界；個別回報即時提供者檢查結果。
清除驗證期間啟動的所有程序。

對英文與翻譯版本執行本機連結目標及片段驗證，
並區分既有的翻譯失敗與迴歸問題。翻譯檔案
無法手動修復。外部連結是否可用須另外進行網路
檢查；僅檢查語法的 Markdown grep 並非連結檢查工具。
只要仍有任何類別未檢查或檢查失敗，就不要宣稱沒有失效連結。

## 第 1 層成果 (遷移 PR)

日期：2026-12-04。分支 `leestott-migrate-samples-mcp-2026-07-28`.

### 所做變更

| 路徑 | 變更 | 原因 |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` 記錄 `sales_summary row_count=<n>` 透過 Python `logging` (stderr) 而非 `ctx.session.send_log_message` | 通訊協定 Logging 功能已於 2026-07-28 棄用；SDK 輔助程式在基準執行中產生 `MCPDeprecationWarning` (4 個警告) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | 呼叫 `logging.basicConfig(level=logging.INFO)` 測試伺服器進入點 | 讓 stderr 訊息可在線路測試中觀察 |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` 測試替身會擷取 stderr； `test_wire_mrtr_and_stderr_logging` 斷言沒有 `notifications/message` 即使有 `io.modelcontextprotocol/logLevel: info`，也會斷言 stderr 訊息存在，並斷言重試不會傳送記錄通知 | 取代「會收到通訊協定記錄通知」的斷言 |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | 課程文字現在說明操作員記錄會寫入 stderr，且不會發出通訊協定記錄通知； `08-Testing` 顯示 `-W error` pytest 指令 | 確保英文課程內容與程式碼一致 |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | 已更新列，以及「2026-12-04 重新驗證」小節 | 記錄差異與證據 |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` 標示為 2026-07-28 (實際日期為 2025-11-25) | 過時標籤；程式碼已使用 `serveStdio` 搭配 `legacy: "reject"` |
| `changelog.md` | 新增「2026 年 12 月 4 日」項目 | 儲存庫對重大變更的慣例 |

### SDK 版本升級

無。所有資訊清單皆符合 AGENTS.md 的目標版本固定 (Python `mcp`
2.3.0、搭配 Node adapter 2.1.2 的 TypeScript 2.4.0、C# net10.0 上的 2.4.0、Java SDK
2.2.0 搭配 Spring AI 2.1.0、 `rmcp` 3.12.1、Inspector 2.17.0)。支援下限在上方的
SDK 表格中另行列出，且沒有任何項目降版。

### 已驗證的進入點 (靜態檢視，無需變更)

| 範圍 | 證據 | 結果 |
| --- | --- | --- |
| TypeScript/JavaScript 用戶端 | `versionNegotiation` 固定於 2026-07-28 | 新式；無變更 |
| TypeScript/JavaScript stdio 伺服器 | `serveStdio(..., { legacy: "reject" })` | 新式；無變更 |
| TypeScript/JavaScript HTTP 伺服器 | `createMcpHandler` 每個請求各自使用傳輸 | 新式；無變更 |
| C# | 每個用戶端都會設定 `McpClientOptions { ProtocolVersion = "2026-07-28" }`；HTTP 伺服器使用 `WithHttpTransport(o => o.Stateless = true)` | 新式；無變更 |
| Java | 每個匯入都使用 `io.modelcontextprotocol.modern.*`；Spring AI 伺服器選用 `MODERN` | 新式；無變更 |
| Rust stdio 伺服器 (`01-first-server/solution/rust`, `samples/rust`) | 它們會呼叫 `.serve(stdio())` 但會覆寫 `supported_protocol_versions()` 為 `[V_2026_07_28]` 僅限。於 rmcp 3.12.1 中 `serve_server_with_ct_inner` 回應 `server/discover`，接受第一個包含完整內嵌 `_meta`的請求，並拒絕 `initialize` 因為 `negotiate_protocol_version` 找不到任何可透過交握完成協商的版本。盤點中關於 `serve()` 的注意事項適用於用戶端。 | 依來源檢視屬新式； <strong>未經執行驗證</strong> (未佈建 Rust 工具鏈；未變更任何 Rust 檔案) |
| Python `docs_client.py` | 預設為 `PROTOCOL_VERSION` 搭配實際的 `send_discover`; `--legacy-server` 僅在明確指定外部端點時才啟用，會輸出 stderr 通知，且套裝示範不接受此設定 | 刻意保留的相容性選項；沒有變更 |
| Python `ClientSession(*streams)` 於 `05-AdvancedTopics/samples/queue_transport.py` | 執行時 `python -W error`：探索會列出 2026-07-28、 `tools/list` 和 `tools/call` 成功，結束碼為 0 | 現代版；沒有變更 |
| 孤立項目 `client_example_rust.rs`，lesson-14 Sampling 資料夾 | 未觸及 | 屬於移除層 |

### 驗證證據

主機執行環境已佈建於隔離的工作階段資料夾；未變更共用
環境。Python 3.13.17 (官方 NuGet 套件)、Node 26.14.0
(已依據官方 `SHASUMS256.txt`) 驗證 SHA-256，且 npm 11.21.3。

| 檢查項目 | 指令 (於指定目錄執行) | 結果 |
| --- | --- | --- |
| 修正前的 Labs 基準測試 | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` 位於 `11-MCPServerHandsOnLabs/solution` | 39 項通過、1 項略過、4 項 `MCPDeprecationWarning` 來自 `server.py:99` |
| 篩選器能攔截舊程式碼 | 以還原的舊版 `server.py` 執行相同指令 | 4 項失敗 |
| 修正後的 Labs | 相同指令 | 39 項通過、1 項略過、沒有警告 (最終執行時間：2026-12-04 16:42 UTC) |
| Labs 安裝與編譯 (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | 沒有損壞的需求項目；結束碼為 0 |
| TypeScript stdio 建置 | `npm ci` 接著 `npm run build` 位於 `03-GettingStarted/05-stdio-server/solution/typescript` | 結束碼為 0 |
| TypeScript stdio 線路測試 | 透過 stdio 傳送原始 JSON-RPC | `server/discover` 回傳 `resultType: "complete"` 搭配 `supportedVersions: ["2026-07-28"]`; `tools/list` 和 `tools/call` 成功； `ping` 和 `initialize` 回傳 -32601；stdout 僅包含純 JSON-RPC |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI， `--protocol-era modern`, `tools/list` 和 `tools/call` | 成功 |
| 佇列傳輸範例 | `python -W error queue_transport.py` 位於 `05-AdvancedTopics/samples` | 結束碼為 0 |
| Markdown lint | `markdownlint-cli2` 針對 7 個已變更的 Markdown 檔案，與基準版本比較 | 前後皆有 351 項；沒有新增項目 (全是既有項目，主要為 MD013/MD022/MD032，出現在舊的 `changelog.md` 項目中) |
| 本機連結與錨點 | 針對 7 個已變更 Markdown 檔案的指令碼 | 已檢查 80 個本機連結，0 個缺失，0 個錯誤錨點 |

### 未驗證項目與阻礙因素

- **Labs 資料庫測試.** 有一項測試遭略過，因為 `TEST_DATABASE_URL` 未設定。沒有可用的即時 PostgreSQL/或 pgvector。
- **本機 `httpx2` 固定版本.** `requirements-test.txt` 固定為 2.17.0；唯一可連線的索引 (是過時的 Microsoft 套件 Proxy) 最高只提供 2.16.2，且 `files.pythonhosted.org` 此主機的 TLS 握手失敗。本機 Labs 測試套件以 2.16.2 執行。未使用略過 TLS 檢查的旗標，也未進行全域安裝。 **協調者回報的上游 CI 更新:** [第 1 層 Linux Labs 工作](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) 已安裝指定版本 `mcp==2.3.0` 並 `httpx2==2.17.0`; `python -m pytest -q` 回傳 `39 passed, 1 skipped in 3.00s` 於 `2026-12-04T16:51:34.6614726Z`。這解決了 CI 中離線執行固定版本 Labs 的問題，但未解決本機鏡像的限制。
- **Labs 伺服器的 Inspector.** 此變更未重新執行；先前記錄的執行結果位於 `VALIDATION.md`。stdio 線路測試涵蓋相同行為。
- **Inspector 網頁模式.** Inspector 2.17.0 預設採用舊版協定時期，因此對現代版限定伺服器執行臨時 CLI 測試時會遭拒，除非 `--protocol-era modern` 有傳入。既有的 `npm run inspector` 指令碼和 README 均未變更；使用者可在 UI 中選擇現代版。僅記錄為觀察結果。
- **TypeScript stdio 版本固定.** `serveStdio` 會將連線固定為第一個請求的版本。若第一個請求的 `protocolVersion` 無效，會回傳 -32022；但第一個請求有效後，後續不同版本不會遭拒。這符合 TypeScript SDK 2.4.0 遷移說明，並非範例中的缺陷。
- **未在第 1 層執行:** Java、C# 和 Rust 範例 (未佈建 JDK/、Maven、.NET SDK 或 Rust 工具鏈，且這些程式碼皆未變更)，以及第 1 層未觸及的範例測試套件。請勿將這些項目解讀為支援缺口或 LEGACY 狀態。
- **儲存庫連結基準 (由協調者回報).** 已檢查 8,375 個受追蹤的 Markdown 檔案及 36,470 個本機目標候選項目，並篩除 56 個行內程式碼誤判。本機目標缺失數：英文 0 個、產生的翻譯 2,413 個 (例如 `translations/ar/01-CoreConcepts/README.md:71` 至 `./mcp-2026-07-28-release-candidate.md`，以及 `translations/ar/02-Security/README.md:492` 至 `./mcp-security-best-practices-2025.md`)。這些問題早於本次工作，無法手動編輯。外部 HTTP 連結 (54,630 個出現項目) 以及 973 個帶有片段的連結均未檢查，因此不宣稱整個儲存庫「沒有任何失效連結」。

### 分類後的 grep 例外

刻意不執行字面上的零比對 grep。受保護的遷移課程以外仍有以下命中項目：
：

- 用來斷言 `Mcp-Session-Id` 不存在的項目： `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`，以及 Java 和 Rust 測試。
- `05-AdvancedTopics/tests/test_advanced.py:195`，其中斷言 `ping` 和 `logging/setLevel` 會遭拒。
- 歷史或說明性 `2025-11-25` 文字位於 `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` 和 `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` 以及 `03-GettingStarted/tests/python/test_sampling.py` 在第 1 層時均存在；兩者都會在第 2 層移除。
- 所有 `translations/` 內容都會重新產生，而非手動編輯。

### 需要重新產生翻譯的英文檔案

僅翻譯 Markdown。 `translations/` 未修改。

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

非 Markdown 變更 (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) 以及本工作報告都不需要重新產生。

## 第 2 層成果 (移除 PR)

日期：2026-12-04。分支 `leestott-mcp-invalid-sample-removals`.
基底： `leestott-migrate-samples-mcp-2026-07-28` 於
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

這份 [移除記錄](#removal-ledger) 記錄每項實際刪除內容及其
替代項目。沒有 SDK 升級、全新課程範例或人工翻譯編輯。

### 移除項目的驗證證據

本機執行環境：隔離的 CPython 3.13.17；MCP 2.3.0、pytest 9.2.0、
PyJWT 2.15.1、python-dotenv 1.2.2、OpenAI **3.60.0**, 和 httpx2 **2.16.2**.
提供者版本是診斷用途的替代版本，並非儲存庫中的
OpenAI 3.61.0 固定版本；請參閱下方限制。未降級任何資訊清單中的版本。
Node 26.14.0 直接執行快取的 Inspector 2.17.0 啟動器，並將
`MCP_CATALOG_PATH` 限定於工作階段產物，而非使用者的家目錄。
除非另有說明，以下所有指令皆從儲存庫根目錄執行。

| 檢查項目 | 指令或證據 | 結果 |
| --- | --- | --- |
| 針對性延續測試/驗證回歸 | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 項通過，耗時 4.20 秒；沒有警告 |
| 保留的 Module 03 Python 測試套件 | 搭配相同的警告旗標，並使用 `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 項通過，耗時 39.72 秒；真實 SDK stdio/HTTP、直接提供者邊界皆以模擬方式測試，沒有警告 |
| 測試項目收集、相依項目、語法 | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 收集 47 項；沒有損壞的需求項目；結束碼為 0 |
| 測試套件選取與登錄檔 | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 項通過；選出 30 個可執行的測試套件根目錄；未選入已退役的範例根目錄 |
| 既有的目前 MRTR 替代項目 | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | 結束碼為 0； `Protocol: 2026-07-28 complete`、七個工具、資源/提示結果、 `beginner brief about weather`、三項觀察結果 |
| Inspector，僅供測試的替身 | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`；以 `--method tools/call --tool-name list_records` | 列出 `record` 和 `list_records`；回傳空清單， `isError: false`；結束碼為 0 |
| Inspector，保留的 MRTR 伺服器 | 相同的 `tools/list` 指令，搭配 `05-AdvancedTopics/samples/advanced_server.py` | 七個目前工具；結束碼為 0。SDK 用戶端測試有測試互動式引導功能/，但此 CLI 呼叫沒有測試 |
| 所有英文版本機連結與錨點 | 唯讀 `md_link_audit.py --english` 來自第 1 層工作階段，JSON 報告位於本工作階段 | 177 個英文 Markdown 檔案、1,696 個本機連結、0 個缺失目標、0 個錯誤錨點；未擷取 1,061 個外部連結 |
| 整個儲存庫的本機目標 | 協調者的行內/PowerShell 參照稽核，於暫存刪除項目後執行 | 8,372 個 Markdown 檔案、36,370 個本機目的地候選項目、英文缺失 0 個；產生的翻譯缺失 2,468 個 |
| 受保護檔案與刪除項目 | `git diff --cached --exit-code` 包括翻譯、翻譯圖片、變更說明課程，以及兩個 Module 05 替代課程；並檢查所有已刪除路徑是否存在 | 受保護內容未變更；已刪除目標不存在 |

保留的涵蓋範圍：中期 `input_required` 及已完成的結果、探索、
快取提示、不支援版本錯誤、缺少引導功能、
遭竄改的/過期狀態、已變更的引數、錯誤工具重用、已驗證的
主體綁定、已接受的/已拒絕的/已取消的輸入，以及相同的重播。
原始授權重試現在會使用新的 JSON-RPC ID。既有的負向
線路測試斷言仍涵蓋已移除的標頭/方法。

### 移除作業的剩餘限制

- **Markdown lint 尚未通過.** 預設 `markdownlint-cli2` 針對這十個
  已變更 Markdown 檔案的檢查結果為 757 項，相較第 1 層基準的 747 項
  只有 MD013 (80 欄行長度限制) 出現在新增行中，主要是
  必要的清單/證據表格；沒有新增非行長度規則的失敗項目。
  儲存庫要求合理的長度，而非硬性上限。既有
  格式並未在此移除層中重寫。
- **本機相依項目的確切版本組合：未驗證.** 已設定的套件 Proxy
  提供的 OpenAI 版本最高僅到 3.60.0，因此安裝未變更的
  `openai==3.61.0` 需求項目會失敗。直接連線 PyPI 時，與
  `files.pythonhosted.org`的 TLS 握手失敗。47 項測試使用診斷用的 OpenAI 3.60.0；
  無法據此確認提供者的固定版本。未使用不安全的 TLS 覆寫、
  未變更共用電腦設定，也未變更儲存庫中的固定版本。
- **需要重新產生翻譯.** 缺失的 2,468 個本機
  目標包含基準的 2,413 個目標，另加上 **55 個新的失效連結**:
  `translations/<language>/03-GettingStarted/02-client/README.md` 仍連結到
  。 `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  英文用戶端原始碼現在已指向可執行的解決方案。請重新產生
  全部 55 個對應項目，不要手動編輯，也不要保留錯誤的程式碼替身。
- **連結範圍.** 整個儲存庫的正規表示式稽核不會擷取 54,491 個
  外部連結候選項目，也不會驗證 981 個帶有片段的候選項目。
  另外進行的英文版稽核會驗證本機 Markdown 片段，但不涵蓋所有
  翻譯錨點或完整呈現的網站。候選項目數量與
  初始稽核不同，因為較早階段已篩除行內程式碼誤判。
  這表示英文版本機參照沒有失效，而非整個儲存庫都沒有失效連結。
- **未變更範例的執行環境.** Rust、Java 和 C# 未在本機執行；
  未安裝對應的 SDK，且其原始碼未變更。
  即時提供者呼叫與雲端授權仍屬於 <strong>未驗證</strong> ，因為沒有
  憑證。新的替身僅供測試使用，並非可部署的新課程。
- **刻意不宣稱字面上的零搜尋結果.** 已移除功能相關詞彙
  仍出現在負向測試、歷史紀錄、棄用說明中，
  受保護的 what's-changed 課程、不可變更的翻譯，以及 Apps
  工具名稱中。已刪除作用中的第 14 課 Sampling 實作；名稱
  並未為了製造零筆結果而刻意隱藏。

### 第 2 層重新產生所需的英文來源

請為下方列出的產生語言重新產生這些已變更的英文來源；
不要手動編輯翻譯檔：

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

透過翻譯工作流程，協調或移除這些已刪除來源的過時產生檔案
：

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

這份工作報告與非 Markdown 夾具/設定/測試檔案不
需要重新產生翻譯。現有的產生連結可以繼續過時，
直到該工作流程執行為止；本 PR 並未假裝已修正這些連結。

### 翻譯清理請求：受阻

後續請求要求刪除過時翻譯。追蹤路徑檢查
發現 **165 個確實已失去來源的翻譯檔案**: 上方三個已刪除的英文
README 路徑在全部 55 種產生語言中都有對應檔案。
55 個翻譯版本的第 14 課根目錄 README 仍有英文來源， (目前是
替代說明，)55 個含有過時 Rust
連結的用戶端課程也一樣。這 110 個檔案需要重新產生，而非整份刪除。

此分支上沒有文件所述的 Co-op Translator 工作流程：
`.github/workflows/` 僅包含 `samples-ci.yml`。儲存庫目前的
工作流程清單中也沒有翻譯/清理工作流程。因此，
無法執行自動清理。沒有手動編輯產生檔案，也沒有使用
刪除指令碼做為替代方案。儲存庫維護者需要恢復
已核准的翻譯流程，以協調 165 個失去來源的檔案並
重新產生受影響的來源；本 PR 不宣稱已完成這些工作。

## 第 3 層成果 (功能 PR)

日期：2026-12-04。新範例使用儲存庫現有的目標版本固定值，
而非降級至最低支援版本。未編輯任何產生的翻譯。

### 無狀態核心範例

新增 [03.17](../03-GettingStarted/17-stateless-core/README.md) Python、
TypeScript 和 C# 伺服器與 SDK 用戶端。兩個獨立的 HTTP 接聽器
共用有界的程序內儲存區；第三個接聽器以循環方式轉送。
這證明了跨接聽器控制代碼，而非跨程序的持久儲存。
所有接聽器都僅限迴路位址。公開教學用憑證並非真正的
驗證機制，而且 `clientInfo` 絕不會提供擁有者。

| 實作 | 新增版本固定值 | 建置/執行證據 | Inspector 2.17.0，現代 STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0；uvicorn 0.54.0；httpx2 2.17.0 | 五項測試在 Python 3.13.17 上通過，使用 `-W error`；本機 httpx2 為 2.16.2，因此使用精確版本固定值的 HTTP 驗證 <strong>尚未驗證</strong> | `tools/list` 且 `tools/call create_basket` 在相同診斷環境中通過 |
| TypeScript | 模組化用戶端/伺服器/core 2.4.0；node adapter 2.1.2；zod 4.6.7；TypeScript 6.0.3 | `npm run build`；五項測試在 Node 26.14.0 上通過 | `tools/list` 且 `tools/call create_basket` 通過 |
| C# | ModelContextProtocol / AspNetCore 2.4.0；net10.0 | SDK 10.0.404 建置：零警告/錯誤；五項測試通過 | `tools/list` 且 `tools/call create_basket` 通過 |

各語言 README 中列有指令。共用的標準函式庫測試驅動程式
會執行實際的 SDK 實作，並記錄實際 SDK 用戶端的 HTTP
流量。它會驗證探索、每個請求的中繼資料、相符的路由
標頭、 `complete`、私有的/零 TTL 工具清單提示、穩定的工具排序、
不支援的版本 (`-32022`)、缺少中繼資料 (`-32602`)、具名標頭
不相符 (`-32020`)、跨副本延續、拒絕錯誤擁有者、不允許的
文件索引鍵、冪等新增，以及拒絕本機 HTTP 邊界要求。
全新的 STDIO 程序會獨立測試拒絕不相容的開啟版本。

審查發現一個 TypeScript 閘道錯誤，被測試記錄器的
標頭正規化所掩蓋。直接傳送分塊請求，在修正前重現了 HTTP 500。
閘道現在會移除傳入的 `Transfer-Encoding` 標頭，
並一併移除 `Content-Length` 再以 `fetch`.
轉送緩衝後的本文。共用的跨副本測試會直接透過全部三個閘道，
傳送實際的分塊建立與延續請求，不經過記錄器。

Python 精確版本固定值的還原作業因設定的 Proxy 僅提供
httpx2 2.16.2 而失敗。透過 PyPI 安全重試後找到 2.17.0，但與
files.pythonhosted.org 的 TLS 握手失敗。未降低版本固定值，也未停用 TLS 驗證。
精確版本固定值的 CI 隨後通過，如下所述。Inspector 的 C# 結束記錄
包含取消自動訂閱；指令以零狀態碼結束。
這不是棄用警告，也不是經測試的訂閱課程。

### 多輪往返範例

新增 [03.18](../03-GettingStarted/18-multi-round-trip/README.md) 使用相同的三種
語言與相同的 SDK/執行階段版本固定值。唯讀 `preview_note` 工具
會要求選擇一項非敏感的風格偏好。Python/與 TypeScript 會明確重試；
C# 使用 SDK 的輸入處理常式。所有用戶端都會等待使用者決定。

| 實作 | 狀態保護與能力處理 | 建置/執行證據 | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`、隨機索引鍵、呼叫者/請求繫結、十分鐘 TTL；明確的表單能力閘門 | 五項測試通過，使用 `-W error`；本機 httpx2 2.16.2 表示精確 2.17.0 驗證 <strong>尚未驗證</strong> | 現代 STDIO 探索與 `tools/list` 通過 |
| TypeScript | SDK 簽署編碼器、隨機索引鍵、呼叫者/方法繫結、已檢查的工具/主題、TTL；SDK 會對每個新的輸入請求執行閘控 | 建置通過；五項測試通過 | 現代 STDIO 探索與 `tools/list` 通過 |
| C# | 暫時性的限時資料保護、呼叫者/方法/工具/主題繫結；明確的能力例外 | 建置：零警告/錯誤；五項測試通過 | 現代 STDIO 探索與 `tools/list` 通過 |

涵蓋原始 `input_required` 與 `complete` 結果、缺少/僅 URL 的
表單能力、重新提示時的能力檢查、接受/拒絕/取消、無效
風格、缺少答案、遭修改的狀態、逾期、不同呼叫者/主題，以及
唯讀預覽的安全重播。實際 SDK 用戶端透過
STDIO 與 HTTP 執行測試，包括拒絕/取消/未辨識的輸入。記錄的 HTTP
流量證明重試 ID 為新值、狀態完全回傳、引數未變更，
`inputResponses`、表單能力、中繼資料與路由標頭皆正確。
Inspector 執行結果僅能證明探索功能， <strong>而非</strong> 互動流程已完成。

Python 與 C# 會在每次工具呼叫時拒絕缺少表單能力的情況。TypeScript
會對新的輸入請求進行閘控；已收到答案後的完整結果不
需要再次檢查輸入能力。任何語言都不會將狀態完整性視為
單次使用限制。TypeScript 權杖經過簽署，但未加密。所有索引鍵
都僅存在於程序內；並未宣稱測試了正式環境身分識別、持久性 nonce 儲存區、分散式
索引鍵服務或外部提供者。

### 剩餘缺口與驗證界線

- P1 實作與主要語言間的一致性已具備。Python 精確版本
  相依套件執行仍受本機環境阻礙，並非 SDK 缺口；
  兩個新增 Python 範例隨後都通過精確版本固定值的 Linux CI。
  第 2 層的 Linux CI 另行安裝 mcp 2.3.0，並通過 47 項共用測試，
  ([執行編號 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  但這不能做為這些新範例或 httpx2 2.17.0 的證據。
- P2 訂閱、Tasks、OpenTelemetry 傳播、進階 JSON Schema
  練習、快取命中隔離，以及額外的 Apps/驗證語言一致性
  均延後處理。現有的 TypeScript Apps/與 CIMD 範例不會重複建立。
  Java 2.2 現代用戶端擴充功能的限制仍是另行
  確認的發行說明缺口；未推論出新的不支援 SDK 主張。
- 這兩個系列都已在現有範例 CI 機制中註冊。共用
  驅動程式變更會選取全部六個範例；課程專屬測試會選取
  對應的三種語言版本。選取器測試套件通過 53 項測試。
- 全部八份新增 README 都通過 markdownlint-cli2 0.24.2，並停用 MD013，
  因為此儲存庫沒有強制行長限制。相依套件的
  `node_modules` 文件不在檢查範圍內。
- 英文本機目標與標題片段會和外部 URL 及產生的翻譯分開檢查。
  暫存來源稽核檢查了
  185 個英文檔案與 1,748 個本機連結：缺少目標為零，錯誤
  片段為零；未擷取 1,087 個外部連結。外部 HTTP 可用性與
  產生翻譯的修復狀態仍為 <strong>尚未驗證</strong> ；第 2 層的清理
  阻礙仍然存在。不宣稱整個儲存庫的失效連結數為零。
- 重複的追蹤檔案模式稽核仍會找到歷史說明、
  負向測試、現有的相容性內容及產生的翻譯。
  新伺服器不會實作已移除的操作；共用驅動程式中的
  不存在性斷言是刻意設計的。歷史項目清單並未被抹除，藉此
  製造字面上的零筆相符結果。

### 安全性後續處理

未解決問題的分類檢查未發現一般未解決問題回報安全性缺陷。
Dependabot 警示 1599/1601 指出 `python-dotenv==1.2.1` Python 中的
model-client 與 scoped-auth 解決方案有問題。另一個獨立提交將兩者固定至 1.2.2，
這是第一個修補以下項目的版本
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
六項針對 model-client/與 auth 的測試在將警告視為錯誤的設定下通過。
這些範例會載入 dotenv 檔案；未發現使用諮詢中受影響的重寫 API，
因此不宣稱範例可遭利用。

GitHub 即時檢查顯示 1599/1601 仍為開啟狀態，直到此修正合併至預設
分支並重新掃描。警示 1602/1603 已在第 14 課移除項目
合併至 main 後修正；1310 早已修正。未手動關閉任何警示。

最後一次 npm 還原也在兩個新增的 TypeScript 鎖定檔中發現 `cross-spawn` 兩項傳遞性
警示：一項嚴重
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
以及一項高風險 [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
兩者都影響解析出的 7.0.6，並已在 7.1.0 修補。範例用戶端
會啟動固定的可執行檔，而非接受任意指令；此
相依套件發現不代表已證明範例可遭利用。

設定的 npm 鏡像缺少 7.1.0，且直接連線至 npm registry 的 TLS 失敗。
依循現有的第 3.05 課慣例，兩個新增資訊清單現在都會覆寫為
`cross-spawn` 上游 7.1.0 發行封存檔，並固定至不可變更的提交
`515dc55a97592a3d96745b8ed47d084baff00f1f`。已透過 GitHub 檢查註記發行標籤，
但該標籤未經 GPG 驗證。npm 產生了鎖定項目與
SHA-512 完整性值，並且 `npm ci` 驗證了封存檔。 `npm ls cross-spawn`
每個範例的 reports 都只列出 7.1.0。兩項建置與全部十項 TypeScript 測試
再次通過。MCP SDK 版本固定值未變更。

之後執行的 `npm audit --json` 因設定的稽核 Proxy 回傳 HTTP 429 而失敗。第二個範例的重複稽核因
遇到速率限制而未執行。因此，新的完整 npm 稽核結果
仍為 <strong>尚未驗證</strong>, ，不代表宣稱沒有任何弱點；已透過 GitHub 獨立
驗證這兩項特定警示的受影響版本範圍與上游修補版本。
。

### 功能 PR 開啟後的 CI 證據

[執行編號 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
已在獨立的 cross-spawn 後續處理前，於修訂版 `271314b463f09e460101b68ab10130c1373491f5`,
成功完成。全部六個新增範例工作都通過。
Python 無狀態工作 `145239511138` 已安裝 `httpx2==2.17.0` 並通過
五項測試，用時 5.978 秒；MRTR 工作 `145239511018` 安裝了相同的精確版本固定值，並
以 9.536 秒通過五項測試。這確認了未變更的 Python 來源可用精確版本
固定值執行，同時也沒有掩蓋本機鏡像的限制。
共用 Python 工作 `145239515462` 安裝了 dotenv 1.2.2，並通過 47 項測試。
後續僅變更相依套件的 TypeScript 修改已在本機重新建置並測試；
這次較早的 CI 執行不能做為最終鎖定檔的證據。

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

工作報告與程式碼/組態/測試檔案不需要翻譯。
移除層已透過 PR 1353 合併；功能 PR 以 main 為目標
不需進行 rebase，也不必再次納入這些刪除。

## PR 分離與翻譯重新產生

1. `chore(samples): migrate to MCP spec 2026-07-28`: 此清單、剩餘的
   遷移、相依測試/文件及實際驗證證據。
2. `chore(content): remove samples invalid under MCP 2026-07-28`: 已核准範圍內的
   移除項目、替代說明、連結及測試套件註冊；列出原因。
3. `feat(samples): add MCP 2026-07-28 samples`: 優先處理 P1 範例，每個
   新範例各自使用一個提交、確保各語言皆可執行，然後僅在支援且已驗證時處理 P2。

每個 PR 都必須包含相關表格、實際版本變更 (包括
如果版本固定值已相符，則填寫「無」)、執行證據、尚未解決的缺口，以及
需要重新產生翻譯的確切英文檔案。
後續 PR 依賴前一層；在審查完
移除層之前，不要提交新內容。不要自動合併任何 PR。

第 1 層實際的英文來源清單位於
[第 1 層成果](#english-files-needing-translation-regeneration)；第 2 層的
清單位於 [第 2 層成果](#english-sources-for-layer-2-regeneration).
第 3 層必須新增自己的 `git diff --name-only` 清單。相對應產生的
語言包括：ar、bg、bn、cs、da、de、el、en、es、et、fa、fi、fr、he、hi、hr、
hu、id、it、ja、km、kn、ko、lt、ml、mr、ms、my、ne、nl、no、pa、pcm、pl、pt-BR、
pt-PT、ro、ru、sk、sl、sr、sv、sw、ta、te、th、tl、tr、uk、ur、vi、zh-CN、
zh-HK、zh-MO、zh-TW。

也可能需要重新產生早於此快照的英文遷移檔案所對應的翻譯：
仍有 2,896 個相符的翻譯包含通訊協定術語。這個數字是
清查標記，並不能證明所有這些翻譯都有誤。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->