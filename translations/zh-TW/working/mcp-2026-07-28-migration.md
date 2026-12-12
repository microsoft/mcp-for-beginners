# MCP 2026-07-28 遷移盤點

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**盤點日期:** 2026-12-04.
**基準版本:** `752147d06c4577ba597d187625e29159ffa7b783`.
**狀態:** 盤點包含第 1 層遷移、第 2 層移除，以及第 3 層範例結果；
並非全儲存庫的完成證明。
第 1 層 (遷移) 結果記錄於
[第 1 層結果](#layer-1-outcomes-migration-pr)。實際刪除項目記錄於
中的 [移除記錄](#removal-ledger) 以及
[第 2 層結果](#layer-2-outcomes-removal-pr)。新的可執行範例和
剩餘問題記錄於 [第 3 層結果](#layer-3-outcomes-feature-pr).

## 範圍與方法

在編輯任何儲存庫檔案之前，已列舉全部 13,887 個受追蹤路徑。
已搜尋文字檔案（包括每個受追蹤的翻譯），尋找要求中的
版本、生命週期、Roots、Sampling、Logging、傳輸、Tasks 與進度
相關模式。依附性資訊清單則獨立於關鍵字搜尋結果進行盤點。
盤點發現 77 個資訊清單、160 個英文課程/範例 README 或模組
Markdown 項目、156 個符合新舊協定用語的英文檔案，以及
55 個語言目錄中的 2,896 個符合條件的翻譯檔案。
這些是檔案數量，不是有問題的範例數量。

搜尋內容包括 `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`、工作階段儲存區、
黏性路由、 `roots/list`, `list_roots`, `listRoots`、Roots 回呼/變更
通知、 `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`、資源訂閱、 `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`以及用戶端至伺服器的進度。
擴充檔案類型也包括筆記本、指令碼、資訊清單和鎖定檔。

大多數範例已在先前的變更中移植。出現相符詞彙並不能
證明使用了舊版線上行為。例如，負向測試會確認已移除的
標頭不存在；Apps 課程有一個名稱為 `ping`的普通工具；而 Java
則使用 `initialize` 作為金鑰產生器。這些都不是協定的保持連線機制。

## 權威來源與要求之間的差異

分類範例前請先閱讀：

- [最終變更日誌](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [已棄用功能登錄表](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [候選版本部落格文章](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDK 棄用項目](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [現有遷移課程](../01-CoreConcepts/mcp-2026-07-28.md)
- [最終版本規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [最終 MRTR 規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks 擴充功能](https://modelcontextprotocol.io/extensions/tasks)

| 要求的功能群組 | 已確認的狀態與實作上的影響 |
| --- | --- |
| 交握、協定工作階段標頭、協定保持連線機制 | 已從現代核心移除；保留負向測試和刻意提供的相容性文件，不要將其作為目前建議的用法。 |
| Roots、Sampling、Logging 功能 | 已棄用，未移除；最早可移除時間為 2027-07-28 當天或之後的修訂版本。請勿在新範例中加入這些功能。 |
| Sampling 替代方案 | 規範登錄表建議直接使用提供者 API。MRTR 變更的是仍已棄用的 Sampling 酬載傳遞方式；它並未讓 Sampling 成為目前使用且未棄用的功能。請優先採用現有的直接提供者範例。 |
| Elicitation | 使用 MRTR。最終 `inputRequests` 值包含 `method` 和 `params`；請勿沿用 RC 部落格文章中已過時的 `type`/`schema` 形式。 |
| Roots 替代方案 | 使用明確的工具引數、資源 URI 或伺服器設定。內嵌 Roots 要求屬於相容性支援，不是建議採用的新設計。 |
| 要求中繼資料 | 協定版本和用戶端功能為必要項目；用戶端識別資訊是 SHOULD，而非 MUST。範例中請傳送識別資訊。它不是驗證機制。 |
| 探索與 HTTP 路由 | 實作探索；在 HTTP 標頭中同步指定方法和協定版本。 `Mcp-Name` 適用於具名操作，不是無差別適用於每個 RPC。 |
| 結果與快取提示 | 一般核心結果使用 `complete`；MRTR 使用 `input_required`。可快取的已完成探索/清單/讀取結果需要 `ttlMs` 和 `cacheScope`；並非所有結果都可快取。 |
| Tasks | 此擴充功能引入 `resultType: "task"`。請予以保留，而不是強制讓每個回應都使用 `complete`。使用 get/update/cancel；已移除的 list/result 操作並非替代方案。 |
| 通知與串流 | 使用需明確啟用的 POST 回應訂閱來接收變更。進度是伺服器對用戶端傳送，且與要求範圍相關。沒有獨立 GET 或事件重播/續傳功能。 |
| 記錄 | 優先使用語言的 stderr 記錄功能和 OpenTelemetry。每個要求的協定記錄仍是已棄用的相容性行為，不應作為新的可觀測性範例。 |
| 授權與結構描述 | 在兌換程式碼前驗證已提供的簽發者；將憑證綁定至簽發者；優先採用 CIMD/預先註冊，而非 DCR。使用真正支援 JSON Schema 2020-12 的實作，包括本機參照和有界驗證。 |
| 字面上的零匹配稽核 | 與保留翻譯、必要的歷史遷移報告/說明、負向測試及有效的內嵌相容性酬載不相容。請回報原始匹配結果並分類每個例外；不要刪除有用的測試，也不要為了製造零匹配而改寫歷史。 |

已棄用功能登錄表指出沒有任何功能已移除 *根據
生命週期政策* 這一點，並不會否定變更日誌中列出的破壞性移除項目。
應以最終規格為準，而非歷史上的候選版本部落格文章。

## SDK 支援

已查閱版本發行說明，而非根據主版本
推斷協定支援情況。支援版本下限與儲存庫中已測試的/固定目標版本是兩回事。
保留 [AGENTS.md](../AGENTS.md)要求的目前目標版本，而不是
將已遷移的範例降級至首次支援版本。
本機編譯器或套件鏡像缺失，不代表範例就是 LEGACY。

| SDK | 根據發行證據確認的首個穩定支援版本 | 現有儲存庫目標版本 | 注意事項 |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | 使用 `MCPServer` 與現代 `Client`；請檢查實際探索流量。 |
| TypeScript/JavaScript 模組化 SDK | [2.0.0 核心](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) 以及相符的模組化套件 | 2.4.0；Node 配接器 2.1.2 | 舊版單體/舊版配接器並非目標。各套件的配接器版本彼此獨立。 |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0，net10.0 | 請確認探索/是否逐要求協商，而不只是檢查套件參照。 |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | 使用 `io.modelcontextprotocol.modern`。發行說明明確指出，現代用戶端擴充功能尚未支援。 |
| Spring AI | [已確認支援的版本 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | 明確的 `MODERN` 已存在於伺服器設定中。尚未獨立確認最早支援版本。 |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` 單獨使用仍會選擇舊版生命週期；請使用明確的探索生命週期。 |
| Inspector | [2.17.0 目前穩定版](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | 此版本包含安全性修正。請勿改用較舊的鏡像預設版本。 |

## 範例盤點與決策

含有大括號的路徑代表同層資料夾，不代表還有未檢查的專案。
`ok` 表示靜態盤點未發現目前仍在使用的禁用功能；執行狀況
仍為 <strong>未驗證</strong> ，直到下方記錄為止。SDK 版本受支援，不代表
所有選用擴充功能都已實作。共用測試資訊清單沿用所屬範例的 SDK；僅使用雲端 SDK 的範例並非 MCP 伺服器 SDK。
。

| 檔案/資料夾 | 課程 | 語言/SDK | 使用的功能 | 狀態 (已移除/已棄用/符合) | SDK 是否支援 2026-07-28？ (是/否 + 版本) | 決策 (遷移 / 移除 / 舊版 / 保留) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | 安全性 | TypeScript 模組化 SDK | 現代 HTTP、CIMD、簽發者檢查、明確的 DCR 相容性 | 符合 | 是，2.4.0 | 保留 |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | 第一個伺服器 | C#、Spring AI、Python、Rust、TypeScript | 探索、工具、stdio/HTTP、中繼資料 | 符合 | 是，2.4.0 / 2.1.0；Java 為 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | 保留 |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | 用戶端 | C#、Java、Python、Rust、TypeScript | 現代探索與計算機呼叫 | 符合 | 是，2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | 保留 |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | 用戶端清單 | C#、Java、Python、TypeScript | 測試套件涵蓋的現代用戶端範例 | 符合 | 是，使用所屬測試套件固定的版本 | 保留 |
| `03-GettingStarted/02-client/client_example_rust.rs` | 孤立的用戶端清單 | Rust | 舊版 `serve()` 以及不存在的同層計算機路徑 | 已移除 | 是，rmcp 3.12.1 支援替代方案 | 移除：已於第 2 層完成；與可執行的 Rust 解決方案重複 |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | 模型用戶端 | C#、Java、Python、Rust、TypeScript | 直接提供者整合與工具分派 | 符合 | 是，所屬資訊清單使用目前目標版本 | 保留 |
| `03-GettingStarted/04-vscode/solution` | VS Code | 主機設定 | 啟動本機計算機 | 符合 | 是，參照現代伺服器；主機支援另行處理 | 保留 |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#、Python | 現代本機傳輸 | 符合 | 是，2.4.0 / 2.3.0 | 保留 |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | 目前的模組化伺服器，但套件說明已過時 | 符合 | 是，2.4.0 | 遷移：修正規格標籤並驗證可執行檔。 **已於第 1 層完成:** `package.json` 說明現已標示 2026-07-28；已驗證建置、原始 stdio 線上資料及 Inspector 2.17.0 (請參閱結果) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#、Python | 要求範圍的進度與無狀態呼叫 | 符合 | 是，2.4.0 / 2.3.0 | 保留 |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | 現代用戶端、MODERN 伺服器、進度 | 符合 | 是，2.2.0 / Spring AI 2.1.0 | 保留 |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | 明確探索、無狀態 HTTP | 符合 | 是，3.12.1 | 保留 |
| `03-GettingStarted/07-aitk/solution` | 工具套件指派 | Python 清單 | 計算機平方根工具 | 符合 | 是，參照 Python 2.3.0 解決方案 | 保留 |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | 進階伺服器 | Python/TypeScript | 結構描述與低階工具處理常式 | 符合 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | 本機 Bearer 驗證 | Python/TypeScript | 受保護的現代端點 | 符合 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT 實驗課程 | JWT 程式庫，無 MCP SDK | 權杖驗證練習 | 符合 | 是，透過附帶的現代驗證範例；沒有獨立的 MCP 相依性 | 保留 |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | 具範圍限制的驗證 | Python/TypeScript | JWT 存取權杖與現代工具 | 符合 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/14-sampling/code/python` | 由用戶端擁有的模型要求 | Python | MRTR 內嵌已棄用的 Sampling、提供者回呼、直接 LLM 比較 | 已棄用 | 是，2.3.0；不屬於 SDK 不支援的例外 | 移除：已於第 2 層完成；已連結直接提供者與 Elicitation 替代方案 |
| `03-GettingStarted/14-sampling/solution/python` | 產品描述作業 | Python | 透過 MRTR 傳遞相同的已棄用 Sampling 承載資料 | 已棄用 | 是，2.3.0 | 移除：已在第 2 層完成；有用的學習重點保留在替代說明中 |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript；ext-apps | UI 資源、沙箱化主機、應用程式工具呼叫 | 可 | 是，核心 2.4.0；ext-apps 2.0.4 | 保留；區分應用程式工具名稱與已移除的核心 RPC |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps 啟動器 | npm 包裝程式 | 啟動子專案 | 可 | 透過子專案資訊清單確認 | 保留 |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/提供者 SDK | 對外部服務進行 Toolbox 探索 | 可 | 是，MCP 2.3.0；未驗證線上服務 | 保留 |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | 計算器 | 六種主要語言 | 工具、探索、現代傳輸 | 可 | 是，目前目標版本固定 | 保留 |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | 共用檢查 | C#、Node、Python | 正向現代行為與負向的已移除方法斷言 | 可 | 是，依所屬範例固定版本 | 僅遷移與變更後/已移除範例相依的測試；保留負向斷言 |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | 實務部署 | C#/Aspire | 現代 HTTP 與服務預設值 | 可 | 是，MCP 2.4.0；基礎架構專案沒有 MCP 相依性 | 保留 |
| `04-PracticalImplementation/samples/java/containerapp` | 內容安全 | Java/LangChain4j | 現代工具呼叫與外部安全性提供者 | 可 | 是，已設定現代用戶端；提供者需要憑證 | 保留 |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | 實務伺服器 | JavaScript、TypeScript、Python | 現代工具/資源/提示 | 可 | 是，2.4.0 / 2.3.0 | 保留 |
| `04-PracticalImplementation/pagination` | 分頁 | Python | 有界清單與游標 | 可 | 是，共用 Python 2.3.0 測試套件 | 保留 |
| `05-AdvancedTopics/samples` 及根目錄 requirements | 共用進階測試套件 | Python | 明確控制代碼、MRTR 引導、進度、直接提供者、佇列傳輸 | 可 | 是，2.3.0 | 保留；另行擴充語言涵蓋範圍 |
| `05-AdvancedTopics/mcp-root-contexts` | 明確脈絡 | Python 共用測試套件 | 明確引數/資源與授權控制代碼，而非 Roots 功能 | 可 | 是，2.3.0 | 保留：已是實用的替代方案 |
| `05-AdvancedTopics/mcp-sampling` | 直接提供者生成 | Python 共用測試套件 | 提供者 Responses API，而非通訊協定 Sampling | 可 | 是，2.3.0 | 保留：登錄庫建議的替代方案 |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | 現代受保護伺服器 | 可 | 是，2.2.0 / 2.1.0 | 保留 |
| `05-AdvancedTopics/web-search-mcp` | 網頁搜尋 | Python 共用測試套件 | 搜尋工具與直接提供者呼叫 | 可 | 是，2.3.0 | 保留 |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | 代理程式整合 | Python/筆記本 | 本機 MCP 橋接與雲端界線 | 可 | 是，共用版本固定為 2.3.0；未驗證線上服務 | 保留 |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | 代管代理程式 | 提供者/代理程式 SDK | 外部 Toolbox 核准與工具搜尋 | 可 | 沒有直接的 MCP 伺服器 SDK；未驗證外部通訊協定 | 保留，明確保留服務版本注意事項 |
| `06-CommunityContributions/samples/python` | CSV 貢獻 | Python | 現代工具與有界 CSV 輸入 | 可 | 是，2.3.0 | 保留 |
| `07-LessonsfromEarlyAdoption/samples/python` | 早期採用情境 | Python | 現代工具與隔離提供者的測試 | 可 | 是，2.3.0 | 保留 |
| `08-BestPractices/samples/python` | 最佳做法 | Python | 工具驗證、有界行為、現代中繼資料 | 可 | 是，2.3.0 | 保留 |
| `08-BestPractices/reliability-sidecars/python` | 可靠性輔助模組 | Python，無 MCP 相依性 | 應用程式層級的重試與冪等性 | 可 | 沒有線路 SDK；可搭配現代伺服器使用 | 保留 |
| `09-CaseStudy/docs-mcp/solution/python` | 文件檢索 | Python | 現代文件工具與學習計畫 | 可 | 是，2.3.0 | 保留 |
| `09-CaseStudy/docs-mcp/solution/scenario3` | 編輯器文件 | 主機設定 | VS Code 中的外部伺服器 | 可 | 外部主機/未驗證伺服器行為 | 保留 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` 及根目錄 pyproject | 工作流程實驗 | Python | 瀏覽器/天氣/GitHub 工具、探索、明確核准 | 可 | 是，2.3.0 | 保留 |
| `11-MCPServerHandsOnLabs/solution` 及 requirements-test | 資料庫/RAG 實驗 | Python | 現代工具、MRTR、已棄用的通訊協定記錄呼叫 | 已棄用 | 是，2.3.0 | 將記錄輸出遷移至 stderr，並更新相依檢查/文件。 **已在第 1 層完成:** `sales_summary` 透過 `logging`將記錄輸出至 stderr；線路測試、五份實驗 README 與 `VALIDATION.md` 已更新 (請參閱結果) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` 英文課程文字 | 課程 | 文件與內嵌程式碼片段 | 目前說明與歷史上的/棄用參照 | 可 | 對程式碼片段套用所屬 SDK 表格 | 遷移剩餘的建議/僅限導覽；保留準確警告 |
| `01-CoreConcepts/mcp-2026-07-28.md` | 變更內容 | 歷史比較 | 刻意保留的前/後線路範例 | 可 | 不是可執行的舊版範例 | 保留；絕不刪除 |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | 歷史佐證 | 文件 | 較早的修訂版本與記錄的限制 | 可 | 不可執行的範例 | 保留歷史；附加目前結果 |
| `translations/**`, `translated_images/**` | 產生的課程內容 | 產生的副本 | 較舊的通訊協定參照，包括已移除的英文課程 | 已棄用/已移除的參照 | 不要根據翻譯後的文字推斷 SDK 支援情況 | 保持原樣；從受影響的英文來源重新產生 |

這份初始清單中沒有確認不受支援 SDK 的 LEGACY 範例。
不要因為在這台機器上執行失敗，就對具備現代功能的 SDK 加上錯誤的舊版標示
缺少功能支援的情況應列入差距表。

## 移除清單

第 2 層會從第 1 層基礎版本刪除下列檔案。以下路徑是
歷史記錄，不是指向已不存在檔案的連結。受保護的
變更內容課程與產生的翻譯內容均維持不變。

| 實際移除或保留的區域 | 原因 | 替代內容 |
| --- | --- | --- |
| 刪除 `03-GettingStarted/02-client/client_example_rust.rs` | 舊版生命週期；與可執行的現代 Rust 用戶端重複，且沒有獨立資訊清單/測試項目；引用不存在的同層伺服器 | [現代 Rust 解決方案](../03-GettingStarted/02-client/solution/rust/README.md)；用戶端課程保留該連結並新增替代說明 |
| 刪除 `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR 傳輸雖屬現代方式，但 Sampling 仍已棄用；直接提供者比較與現有生成教學重複 | [直接提供者模型用戶端](../03-GettingStarted/03-llm-client/README.md), [直接生成](../05-AdvancedTopics/mcp-sampling/README.md)，以及 [MRTR 引導](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| 刪除 `03-GettingStarted/14-sampling/solution/README.md` 以及 `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | 產品作業重複使用相同的已棄用功能，且依賴已刪除的提供者輔助程式 | [課程替代說明](../03-GettingStarted/14-sampling/README.md)；不再有重複作業或失效的未來範例連結 |
| 從中移除教學章節與程式碼片段 `03-GettingStarted/14-sampling/README.md` | 舊文字錯誤地將 MRTR 描述為能讓 Sampling 成為目前建議做法 | 在既有路徑提供簡短替代說明，並連結直接提供者、/目前的引導，以及規範性棄用/變更記錄 |
| 刪除 `03-GettingStarted/tests/python/test_sampling.py`；僅替換與功能無關的保護檢查 | 範例專屬目錄/提供者檢查不再有從屬範例；刪除無關的延續保護會降低涵蓋率 | [僅供測試的引導裝置](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR 回歸測試](../../../03-GettingStarted/tests/python/test_mrtr.py)，以及現有的 [直接提供者測試](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` 保留已驗證主體的綁定 |
| 獨立 Roots/第 05 模組中的 Sampling 課程資料夾名稱 | 非移除候選項目：內容已教授明確脈絡/直接 API | 保留目前的替代內容並釐清棄用說明 |
| Apps 應用程式工具名稱 `ping` | 不是已移除的核心 RPC；一般 `tools/call` 名稱由應用程式自行定義 | 保留 Apps 功能；只有在需要避免混淆時才釐清或重新命名 |

總共移除 15 個檔案：Rust 清單、13 個第 14 課程式碼/文件
檔案，以及 Sampling 測試檔。課程路徑保留為簡短說明。
SDK 版本均未變更；移除兩份過時資訊清單不代表升級版本。

修正指向此處的導覽連結，包括根目錄 `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`、用戶端與進階伺服器課程、Apps
導覽、共用 Python 測試文件，以及目前的 `changelog.md`
項目。歷史變更記錄中的/稽核路徑提及保留為歷史記錄，而非有效的
連結或指示。 `.github/samples.json` 不再註冊這兩個
已刪除的範例；文件程式碼片段檢查不再要求替代說明中有 Python 程式碼區塊
，CI 選取回歸測試也會拒絕已淘汰的根目錄。

延續完整性、到期時間、要求/呼叫者綁定與相同重播
仍透過真實 SDK 引導功能涵蓋。僅供測試的裝置不是
新的缺口範例、生產核准系統，也不是第 3 層的替代品。

## 課程地圖

語言欄位表示可執行的原始碼或展示的程式碼片段，不包括翻譯。
第 03 模組通常支援 Python、TypeScript、C#、Java 與 Rust；其 JavaScript
計算器也是一級範例。第 05 模組主要使用 Python，另有 Java
OAuth 與 Python/C# 代管代理程式。以下列出的語言缺漏不代表 SDK 故障。

| 模組/課程 | 概念 | 語言或形式 |
| --- | --- | --- |
| 00 導論；詞彙表 | 主機、用戶端、伺服器、術語 | 概念 |
| 01 核心概念；變更內容 | 工具/資源/提示、中繼資料、探索、歷史差異 | Python、JavaScript、C#、Java 程式碼片段；遷移圖 |
| 02 安全性；安全控制；最佳做法與快速參考頁 | 授權界線、提示注入、信任、範圍 | 概念、TypeScript CIMD 範例 |
| 02 Azure Content Safety 與實作指南 | 提供者安全界線 | 連結至實務範例的概念 |
| 03.01 第一個伺服器 | 工具與傳輸 | Python、TypeScript、C#、Java、Rust |
| 03.02 用戶端 | 探索、工具清單/呼叫 | Python、TypeScript、C#、Java、Rust |
| 03.03 LLM 用戶端 | 由用戶端負責的直接提供者整合 | Python、TypeScript、C#、Java、Rust |
| 03.04 VS Code | 主機設定 | JSON 與可執行伺服器連結 |
| 03.05 Stdio | 本機程序傳輸、stderr 使用規範 | Python、TypeScript、C# |
| 03.06 HTTP 串流 | 無狀態 HTTP、要求範圍的進度 | Python、C#、Java、Rust |
| 03.07 工具套件 | 主機/模型實驗 | Python 作業與主機指南 |
| 03.08 測試 | 線路斷言與提供者模擬 | 共用 Python、Node、C#、Java、Rust 測試套件 |
| 03.09 部署 | 無狀態部署與授權 | 概念 |
| 03.10 進階 | 低階工具與驗證 | Python、TypeScript |
| 03.11 簡易驗證 | Bearer/JWT 存取權杖、範圍 | Python、TypeScript |
| 03.12 主機 | 主機專屬設定 | JSON 與指南 |
| 03.13 Inspector | 工具探索、執行、偵錯 | Inspector 命令 |
| 03.14 Sampling 替代說明 | 直接提供者與引導功能參考；第 2 層已移除已棄用的教學 | 僅供參考；沒有可執行的 Sampling 示範 |
| 03.15 Apps | UI 資源、工具、沙箱化主機 | 僅限 TypeScript |
| 03.16 Foundry Toolbox | 外部 Toolbox 工具 | Python；需要雲端 |
| 03.17 無狀態核心 | 探索、中繼資料、明確控制代碼、循環監聽器、私人快取提示 | Python、TypeScript、C# |
| 03.18 多回合往返輸入 | 引導、使用者決策、受保護狀態、重試 ID、重播限制 | Python、TypeScript、C# |
| 03 計算器 | 工具實作、錯誤、現代線路檢查 | Python、TypeScript、JavaScript、C#、Java、Rust |
| 04 實務實作；分頁 | 工具/資源/提示、內容安全、部署、分頁 | Python、TypeScript、JavaScript、C#、Java；Python 中的分頁 |
| 05.01 整合 | 提供者界線 | 共用 Python |
| 05.02 多模態 | 具型別的影像/音訊/文字內容 | 共用 Python |
| 05.03 OAuth | 受 OAuth 保護的現代 MCP | Java/Spring AI |
| 05.04 明確脈絡 | 允許清單中的引數、資源 URI、會逾期的控制代碼 | 共用 Python |
| 05.05 路由 | 應用程式路由；標頭指南 | 共用 Python；沒有可執行的標頭閘道 |
| 05.06 直接生成 | 直接提供者 API、預算、故障處理 | 共用 Python |
| 05.07 擴展 | 複本與應用程式狀態 | 概念說明；沒有可執行的輪詢範例 |
| 05.08 安全性 | 逐項操作授權 | Python 連結與指引 |
| 05.09 網路搜尋 | 由提供者支援的工具 | Python |
| 05.10 即時串流 | 有界進度/取消 | 共用 Python；沒有可執行的訂閱範例 |
| 05.11 即時搜尋 | 具備情境感知的查詢 | 共用 Python |
| 05.12 Entra | 身分識別與授權 | 指引；雲端界線 |
| 05.13 Foundry 代理程式整合 | MCP 橋接與提供者隔離 | Python/筆記本 |
| 05.14 情境工程 | 情境預算與擷取 | 共用 Python |
| 05.15 自訂傳輸 | 承載實際 MCP 訊息的程序內佇列 | Python |
| 05.16 通訊協定功能 | 探索、MRTR 引導、進度、快取提示 | 共用 Python |
| 05.17 對抗式代理程式 | 共用工具、對立的推理角色 | 共用 Python |
| 05.18 代管代理程式 | 工具箱探索、核准、工具搜尋 | Python、C#；需要雲端 |
| 06 社群 | 貢獻設計與有界 CSV 工具 | Python |
| 07 早期採用；Microsoft 伺服器 | 情境權衡與主機/服務界線 | Python 情境與概念指引 |
| 08 最佳實務；可靠性側掛元件 | 驗證、重試、冪等性、取消 | Python |
| 09 案例研究索引 | 正式環境模式與注意事項 | 概念說明 |
| 09 Azure DevOps/YouTube | 外部自動化與寫入核准 | 概念說明/外部 |
| 09 API Management | API 對工具閘道 | 外部/雲端指引 |
| 09 Docs MCP，情境 1-3 | 擷取、讀書計畫、編輯器整合 | Python 與主機設定 |
| 09 Publora | 遠端發布與授權 | 外部服務指引 |
| 09 旅遊代理程式 | 代理程式協調 | 外部範例指引 |
| 10 實驗 1 | 模型與主機 | 工具組態 |
| 10 實驗 2 | 瀏覽器工具與模型用戶端 | Python |
| 10 實驗 3 | 天氣伺服器與 Inspector | Python |
| 10 實驗 4 | 已授權的 GitHub/VS Code 自動化 | Python |
| 11.00 簡介 | 資料庫整合 | Python 共用零售解決方案 |
| 11.01 架構 | 儲存庫/提供者界線 | Python 共用零售解決方案 |
| 11.02 安全性 | 商店授權與租用戶 | Python 共用零售解決方案 |
| 11.03 設定 | 相依性與本機服務 | Python、SQL、容器 |
| 11.04 資料庫 | 結構描述、資料列安全性、向量 | SQL |
| 11.05 MCP 伺服器 | 新式生命週期與 MRTR | Python |
| 11.06 工具 | 有界零售查詢 | Python |
| 11.07 語意搜尋 | 嵌入界線與擷取 | Python、PostgreSQL/pgvector |
| 11.08 測試 | 通訊協定與資料庫整合 | Python |
| 11.09 VS Code | 本機主機設定 | JSON |
| 11.10 部署 | 受保護的遠端界線 | 指引；本機範例使用 stdio |
| 11.11 監控 | 應用程式記錄與度量指標 | Python；通訊協定記錄需要遷移 |
| 11.12 最佳實務 | 授權、失敗處理、作業 | Python 共用解決方案 |
| 12 工具；12.01 Copilot 應用程式 | 主機設定與工具核准 | 組態與指引 |

## 差距分析

P1 是核心伺服器/用戶端正確性，以及取代已移除的教學內容。
P2 是選用擴充功能、作業深度，以及其他語言的功能一致性。
P3 是補充教學。建議路徑在實際建立前都不是連結。
整個儲存庫的原始碼搜尋未找到明確可執行的 `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`、或 JSON Schema `2020-12` 練習。
SDK 隱含支援不等同於有課程實際演練該功能。

| 概念 | 目前是否涵蓋？ (位置) | 差距 | 建議範例 | 目標模組 | 語言 | 優先級 (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| 無狀態請求與明確控制代碼 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，於第 3 層新增 | 三種語言均已補足；分散式持續性不在範圍內 | 共用應用程式儲存區、明確的購物籃控制代碼、兩個接聽端、不需黏著性 | 03 | Python、TypeScript、C# | P1 |
| 探索與版本選取 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，於第 3 層新增 | 三種語言均已補足；Python 的確切固定版本已在 CI 中驗證 | 實際 STDIO 探索、不支援的開啟版本錯誤、HTTP 復原、僅使用新式 SDK 的用戶端 | 03 | Python、TypeScript、C# | P1 |
| MRTR 引導 | [03.18](../03-GettingStarted/18-multi-round-trip/README.md)，於第 3 層新增 | 三種語言均已補足；Python 的確切固定版本已在 CI 中驗證 | 非敏感的使用者輸入、接受/拒絕/取消、受保護狀態、精確回傳與全新 ID | 03 | Python、TypeScript、C# | P1 |
| Roots 替代方案 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，於第 3 層新增 | 三種語言均已補足 | 將允許清單中的文件索引鍵作為一般引數；不允許任意路徑或 Roots 功能 | 03 | Python、TypeScript、C# | P1 |
| Sampling 替代方案 | 03.03 的直接提供者用戶端；05.06 的生成； [替代說明](../03-GettingStarted/14-sampling/README.md) | 透過重複使用及新增跨語言使用者輸入/情境連結補足 | 沒有重複的 Sampling 負載範例；MRTR 不會讓已棄用的 Sampling 功能恢復有效 | 03 與 05 | 現有的 Python、TypeScript、C#、Java、Rust 用戶端 | P1 |
| 變更訂閱 | 通訊協定說明文字中的/串流課程 | 沒有可執行的選擇性串流、確認、通知標記、斷線清理 | `mcp-subscriptions` | 05 | Python、TypeScript、C# 完成原始碼驗證後 | P2 |
| Tasks 擴充功能 | 核心概念與遷移課程說明文字 | 沒有可執行的持久工作/取得/更新/取消生命週期 | `mcp-tasks` 包含明確的擴充功能交涉與終止錯誤 | 05 | Python、TypeScript、C# 完成原始碼驗證後；已確認 Java 2.2 新式用戶端的擴充功能缺口 | P2 |
| MCP Apps | 可執行的 TypeScript 伺服器/03.15 的主機 | Python/C# 功能一致性與主機矩陣 | 擴充現有課程，而非再新增一份 TypeScript 範例 | 03.15 | Python、C# 僅在確認擴充功能 SDK API 後 | P2 |
| 快取範圍與路由標頭 | [03.17](../03-GettingStarted/17-stateless-core/README.md) 閘道與線路檢查 | 標頭一致性/已涵蓋 private 零 TTL 提示；快取命中隔離仍延後處理 | 不實作快取，也不宣稱已測試快取重用 | 03/05 | Python、TypeScript、C# | P2 |
| OpenTelemetry 與 stderr | stderr 記錄器與監控說明文字 | 沒有追蹤情境傳播練習；零售範例仍會輸出已棄用的通訊協定記錄 | `mcp-observability`，明確指定 `_meta` 情境加上 stderr 擷取 | 05 | Python、TypeScript、C# 完成原始碼驗證後 | P2 |
| 授權強化 | TypeScript CIMD 範例與簽發者測試 | 其他語言的功能一致性；不能假設已測試外部驗證服務 | 擴充現有授權課程，而非重複建立 | 02 | Python、C# 確認驗證 SDK 支援後 | P2 |
| 完整 JSON Schema 2020-12 | 一般產生的結構描述 | 沒有專門的 `$defs`/`$ref`/組合與非物件輸出示範 | `mcp-json-schema` 使用僅限本機的參照解析與驗證界限 | 05 | Python、TypeScript、C# 完成原始碼驗證後 | P2 |
| 遷移前/遷移後 | 受保護的 01 變更說明課程 | 沒有可執行的並排遷移差異 | 替代範例確認無誤後，將附註差異加入現有課程 | 01 | 先使用 Python；不要恢復舊版建議 | P3 |

## 驗證計畫與證據

**盤點已完成:** 完整追蹤檔案掃描、SDK 資訊清單、英文主題對照表、
官方規格比較，以及版本資訊支援檢查。
**第 1 層執行證據:** 記錄於
[第 1 層結果](#layer-1-outcomes-migration-pr)。第 1 層未變更的範例
未重新執行，先前的儲存庫測試聲明也不算最新
證據。

初步環境探索僅找到 Windows Store Python 啟動器；PATH 上沒有
Node/npm/Java/Maven/Rust 命令；另有 .NET 啟動器，但未安裝任何
SDK。Python 盤點嘗試未能啟動 Python 程序，因此
已停止；完成的盤點改用 PowerShell/和 .NET。
在遇到具體缺少工具的問題後，嘗試隔離的工具佈建，不要
變更共用電腦設定。不要將無法使用的執行階段歸咎於
沙箱，也不要將範例誤標為 LEGACY。

針對每個已變更的/新範例記錄：確切的 SDK/執行階段、建置/測試命令、
結束代碼、通訊協定/版本錯誤、請求中繼資料、 `resultType`、快取提示、
公開的功能，以及 Inspector 2.17.0 的結果。若有棄用警告則判定失敗。
對原始 HTTP 驗證必要標頭，並確認沒有通訊協定工作階段狀態。
僅在測試中模擬提供者界線；另行報告即時提供者檢查。
清理驗證期間啟動的所有程序。

執行涵蓋英文與翻譯內容的本機連結目標及片段驗證，
並將既有的翻譯失敗與迴歸問題分開。翻譯檔
不能手動修復。外部連結可用性是另一項網路
檢查；僅檢查語法的 Markdown grep 不是連結檢查工具。
只要任何類別仍未檢查或檢查失敗，就不要聲稱沒有失效連結。

## 第 1 層結果 (遷移 PR)

日期：2026-12-04。分支 `leestott-migrate-samples-mcp-2026-07-28`.

### 所做的變更

| 路徑 | 變更 | 原因 |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` 記錄 `sales_summary row_count=<n>` 透過 Python `logging` (stderr) 而非 `ctx.session.send_log_message` | 通訊協定 Logging 功能已於 2026-07-28 棄用；SDK 輔助程式在基準執行中引發 `MCPDeprecationWarning` (4 個警告) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | 呼叫 `logging.basicConfig(level=logging.INFO)` 測試伺服器進入點中的 | 讓 stderr 行在線路測試中可觀察 |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` 固定資料會擷取 stderr； `test_wire_mrtr_and_stderr_logging` 斷言不存在 `notifications/message` 即使有 `io.modelcontextprotocol/logLevel: info`，也會斷言 stderr 行存在，並斷言重試不會傳送記錄通知 | 取代了「收到通訊協定記錄通知」這項斷言 |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | 課程文字現在說明操作人員記錄會寫入 stderr，且不會發出通訊協定記錄通知； `08-Testing` 並展示 `-W error` pytest 命令 | 讓英文課程內容與程式碼保持一致 |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | 已更新的列，加上「2026-12-04 重新驗證」小節 | 記錄差異與證據 |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` 標示為 2026-07-28 (實際上是 2025-11-25) | 過時標籤；程式碼原本已使用 `serveStdio` 搭配 `legacy: "reject"` |
| `changelog.md` | 新增「2026 年 12 月 4 日」項目 | 重要變更的儲存庫慣例 |

### SDK 版本升級

無。所有資訊清單均已符合 AGENTS.md 的目標固定版本 (Python `mcp`
2.3.0、搭配 Node 配接器 2.1.2 的 TypeScript 2.4.0、C# net10.0 上的 2.4.0、Java SDK
2.2.0 搭配 Spring AI 2.1.0、 `rmcp` 3.12.1、Inspector 2.17.0)。SDK 表格中的支援最低版本另行列出，且沒有任何版本被降級。
上方已另行列出支援最低版本，且沒有任何版本被降級。

### 已驗證的進入點 (靜態檢視，不需要變更)

| 領域 | 證據 | 結果 |
| --- | --- | --- |
| TypeScript/JavaScript 用戶端 | `versionNegotiation` 固定於 2026-07-28 | 新式；無需變更 |
| TypeScript/JavaScript stdio 伺服器 | `serveStdio(..., { legacy: "reject" })` | 新式；無需變更 |
| TypeScript/JavaScript HTTP 伺服器 | `createMcpHandler` 每個請求使用的傳輸 | 新式；無需變更 |
| C# | 每個用戶端都會設定 `McpClientOptions { ProtocolVersion = "2026-07-28" }`；HTTP 伺服器使用 `WithHttpTransport(o => o.Stateless = true)` | 新式；無需變更 |
| Java | 每個匯入項目都是 `io.modelcontextprotocol.modern.*`；Spring AI 伺服器會選擇 `MODERN` | 新式；無需變更 |
| Rust stdio 伺服器 (`01-first-server/solution/rust`, `samples/rust`) | 它們會呼叫 `.serve(stdio())` 但會覆寫 `supported_protocol_versions()` 為 `[V_2026_07_28]` 僅限如此。在 rmcp 3.12.1 中 `serve_server_with_ct_inner` 回應 `server/discover`，接受第一個含有完整內嵌 `_meta`的請求，並拒絕 `initialize` 因為 `negotiate_protocol_version` 找不到任何經由交握完成的版本。盤點中有關 `serve()` 的注意事項適用於用戶端。 | 依原始碼判讀為新式； <strong>執行驗證未完成</strong> (未佈建 Rust 工具鏈；未變更任何 Rust 檔案) |
| Python `docs_client.py` | 預設為 `PROTOCOL_VERSION` 實際的 `send_discover`; `--legacy-server` 僅在明確指定外部端點時才選用，會輸出 stderr 提示，且內建示範不接受此設定 | 刻意保留的相容性選項；無變更 |
| Python `ClientSession(*streams)` 於 `05-AdvancedTopics/samples/queue_transport.py` | 執行時 `python -W error`：探索功能列出 2026-07-28， `tools/list` 並 `tools/call` 成功，結束碼為 0 | 現代版本；無變更 |
| 孤立的 `client_example_rust.rs`，lesson-14 取樣資料夾 | 未觸及 | 屬於移除層 |

### 驗證證據

主機執行環境已在隔離的工作階段資料夾中佈建；未變更任何共用
環境。Python 3.13.17 (官方 NuGet 套件)，Node 26.14.0
(已依據官方來源驗證 SHA-256 `SHASUMS256.txt`) 以及 npm 11.21.3。

| 檢查項目 | 指令 (在指定目錄中) | 結果 |
| --- | --- | --- |
| 修正前的 Labs 基準 | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` 於 `11-MCPServerHandsOnLabs/solution` | 39 個通過、1 個略過、4 個 `MCPDeprecationWarning` 來自 `server.py:99` |
| 篩選器會攔截舊程式碼 | 使用舊版執行相同指令 `server.py` 已還原 | 4 個失敗 |
| 修正後的 Labs | 相同指令 | 39 個通過、1 個略過，沒有警告 (最後一次執行時間：2026-12-04 16:42 UTC) |
| Labs 安裝與編譯 (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | 沒有損壞的需求項目；結束碼為 0 |
| TypeScript stdio 建置 | `npm ci` 接著 `npm run build` 在 `03-GettingStarted/05-stdio-server/solution/typescript` | 結束碼為 0 |
| TypeScript stdio wire | 透過 stdio 傳送原始 JSON-RPC | `server/discover` 回傳 `resultType: "complete"` 帶有 `supportedVersions: ["2026-07-28"]`; `tools/list` 且 `tools/call` 成功； `ping` 且 `initialize` 回傳 -32601；stdout 僅包含純 JSON-RPC |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI， `--protocol-era modern`, `tools/list` 且 `tools/call` | 成功 |
| 佇列傳輸範例 | `python -W error queue_transport.py` 於 `05-AdvancedTopics/samples` | 結束碼為 0 |
| Markdown lint | `markdownlint-cli2` 針對 7 個已變更的 Markdown 檔案，與基礎版本比較 | 前後皆有 351 項發現；沒有新增項目 (全是既有項目，主要為 MD013/MD022/舊有 `changelog.md` 項目中的 MD032) |
| 本機連結與錨點 | 針對 7 個已變更 Markdown 檔案執行的指令碼 | 已檢查 80 個本機連結，0 個缺失、0 個錯誤錨點 |

### 未驗證項目與阻礙

- **Labs 資料庫測試.** 有一項測試略過，因為 `TEST_DATABASE_URL` 未設定。無法使用實際的 PostgreSQL/或 pgvector。
- **本機 `httpx2` 版本釘選.** `requirements-test.txt` 釘選 2.17.0；唯一可連線的索引 (是過時的 Microsoft 套件 Proxy) 最高僅支援 2.16.2，且 `files.pythonhosted.org` 此主機的 TLS 交握失敗。本機 labs 套件使用 2.16.2 執行。未使用略過 TLS 驗證的旗標，也未進行全域安裝。 **協調者回報的上游 CI 更新:** [第 1 層 Linux labs 工作](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) 已安裝精確版本 `mcp==2.3.0` 以及 `httpx2==2.17.0`; `python -m pytest -q` 回報 `39 passed, 1 skipped in 3.00s` 於 `2026-12-04T16:51:34.6614726Z`。這解決了 CI 中精確版本釘選下的離線 labs 執行問題，但本機鏡像站的限制仍然存在。
- **Labs 伺服器的 Inspector.** 這次變更未重新執行；先前記錄的執行結果位於 `VALIDATION.md`。stdio wire 測試涵蓋相同的行為。
- **Inspector 網頁模式.** Inspector 2.17.0 預設採用舊版通訊協定，因此除非傳入 `--protocol-era modern` ，否則會拒絕對僅支援新版的伺服器進行臨時 CLI 呼叫。既有的 `npm run inspector` 指令碼和 README 均未變更；使用者可在 UI 中選取新版。僅記錄為觀察結果。
- **TypeScript stdio 版本釘選.** `serveStdio` 會將連線版本釘選為第一個要求的版本。若第一個要求中的 `protocolVersion` 無效，會回傳 -32022；但在第一個有效要求之後，若版本不同則不會遭拒。這符合 TypeScript SDK 2.4.0 的遷移說明，並非範例中的缺陷。
- **第 1 層未執行:** Java、C# 與 Rust 範例 (未佈建 JDK/Maven、.NET SDK 或 Rust 工具鏈，且這些程式碼都未變更)，以及第 1 層未觸及的範例套件。請勿將這些解讀為支援缺口或 LEGACY 狀態。
- **儲存庫連結基準 (由協調者回報).** 已檢查 8,375 個受追蹤的 Markdown 檔案及 36,470 個本機目標候選項目，並篩除 56 個行內程式碼誤判。缺少的本機目標：英文 0 個、產生的翻譯 2,413 個 (例如 `translations/ar/01-CoreConcepts/README.md:71` 指向 `./mcp-2026-07-28-release-candidate.md`，以及 `translations/ar/02-Security/README.md:492` 指向 `./mcp-security-best-practices-2025.md`)。這些都早於本次工作，無法手動編輯。未檢查外部 HTTP 連結 (共 54,630 個) 次出現，且含片段的連結有 973 個，因此不宣稱整個儲存庫「沒有失效連結」。

### 分類的 grep 例外

刻意不執行結果為零的字面比對 grep。受保護的遷移課程以外，仍有以下命中：
：

- 負向斷言，確認 `Mcp-Session-Id` 不存在： `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`，以及 Java 和 Rust 測試。
- `05-AdvancedTopics/tests/test_advanced.py:195`，其斷言 `ping` 和 `logging/setLevel` 會遭拒。
- 歷史或說明性 `2025-11-25` 文字位於 `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` 和 `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` 以及 `03-GettingStarted/tests/python/test_sampling.py` 在第 1 層時仍存在；兩者都會在第 2 層移除。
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
`package.json`) 以及這份工作報告都不需要重新產生。

## 第 2 層成果 (移除 PR)

日期：2026-12-04。分支 `leestott-mcp-invalid-sample-removals`.
基礎版本： `leestott-migrate-samples-mcp-2026-07-28` 位於
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

此 [移除清單](#removal-ledger) 記錄每項實際刪除及其
替代內容。未升級 SDK、未新增課程範例，也未手動編輯翻譯。

### 移除項目的驗證證據

本機執行環境：隔離的 CPython 3.13.17；MCP 2.3.0、pytest 9.2.0，
PyJWT 2.15.1、python-dotenv 1.2.2、OpenAI **3.60.0**, 以及 httpx2 **2.16.2**.
此處的 Provider 版本僅作為診斷替代版本，並非儲存庫所釘選的
OpenAI 3.61.0；限制詳見下文。未降級任何資訊清單中的版本。
Node 26.14.0 直接執行快取中的 Inspector 2.17.0 啟動器，並將
`MCP_CATALOG_PATH` 限定於工作階段產物，而非使用者的家目錄。
除非另有說明，以下所有指令均從儲存庫根目錄執行。

| 檢查項目 | 指令或證據 | 結果 |
| --- | --- | --- |
| 目標延續/驗證回歸 | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 個通過，耗時 4.20 秒；沒有警告 |
| 保留的 Module 03 Python 套件 | 使用相同的警告旗標，搭配 `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 個通過，耗時 39.72 秒；實際 SDK stdio/HTTP、直接 Provider 邊界皆以模擬方式測試，沒有警告 |
| 收集、相依性、語法 | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 收集到 47 個測試；沒有損壞的需求項目；結束碼為 0 |
| 套件選取與登錄 | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 個通過；選取 30 個可執行的套件根目錄；沒有已退役的範例根目錄 |
| 現有的目前 MRTR 替代項目 | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | 結束碼為 0； `Protocol: 2026-07-28 complete`，七個工具、資源/提示結果， `beginner brief about weather`，三項觀察 |
| Inspector，僅供測試使用的 fixture | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`；使用 `--method tools/call --tool-name list_records` | 列出 `record` 與 `list_records`；回傳空清單， `isError: false`；結束碼為 0 |
| Inspector，保留的 MRTR 伺服器 | 相同的 `tools/list` 指令，並使用 `05-AdvancedTopics/samples/advanced_server.py` | 七個目前的工具；結束碼為 0。SDK 用戶端測試有測試互動式 elicitation/，但此 CLI 呼叫沒有 |
| 所有英文的本機連結與錨點 | 唯讀 `md_link_audit.py --english` 來自第 1 層工作階段，並在此工作階段產生 JSON 報告 | 177 個英文 Markdown 檔案、1,696 個本機連結、0 個缺失目標、0 個錯誤錨點；未擷取 1,061 個外部連結 |
| 整個儲存庫的本機目標 | 協調者的行內/參考 PowerShell 稽核，在暫存刪除項目後執行 | 8,372 個 Markdown 檔案、36,370 個本機目標候選項目；英文缺失 0 個；產生的翻譯缺失 2,468 個 |
| 受保護檔案與刪除項目 | `git diff --cached --exit-code` 包括翻譯、翻譯圖片、What's Changed 課程，以及兩個 Module 05 替代課程；並檢查所有已刪除路徑是否仍存在 | 受保護內容未變更；已刪除目標不存在 |

保留的涵蓋範圍：中期 `input_required` 與完成結果、探索功能、
快取提示、不支援的版本錯誤、缺少 elicitation 能力、
遭竄改的/過期狀態、已變更引數、錯誤工具重複使用、已驗證的
主體綁定、已接受的/已拒絕的/已取消的輸入，以及完全相同的重播。
原始授權重試現在會使用全新的 JSON-RPC ID。既有的負向
wire 標頭斷言/方法仍維持不變。

### 移除項目的剩餘限制

- **Markdown lint 尚未乾淨.** 預設 `markdownlint-cli2` 針對十個
  已變更的 Markdown 檔案執行後回報 757 項發現；第 1 層基礎版本為 747 項
  只有 MD013 (80 欄行長度規則) 出現在新增行中，主要是
  必要的清單/證據表格；沒有新增非長度規則的錯誤。
  儲存庫要求合理的長度，而非硬性上限。既有
  格式並未在此移除層中重寫。
- **本機相依性確切版本組合：未驗證.** 設定的套件 Proxy
  提供的 OpenAI 版本最高只有 3.60.0，因此安裝未變更的
  `openai==3.61.0` 需求會失敗。直接連線 PyPI 時，對
  `files.pythonhosted.org`的 TLS 交握也會失敗。47 個測試使用診斷用的 OpenAI 3.60.0 執行；
  無法藉此確認 Provider 的精確釘選版本。未使用不安全的 TLS 覆寫，
  也未變更共用機器設定或儲存庫版本釘選。
- **需要重新產生翻譯.** 缺少的 2,468 個本機
  目標包括基準版本中的 2,413 個，以及 **55 個新增的過時連結**:
  `translations/<language>/03-GettingStarted/02-client/README.md` 仍連結至
  。 `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  英文用戶端來源現在已指向可執行的解決方案。請重新產生
  全部 55 個對應翻譯，而不要手動編輯或保留無效的程式碼替身。
- **連結範圍.** 整個儲存庫的 regex 稽核不會擷取 54,491 個
  外部連結候選項目，也不會驗證 981 個含片段的候選項目。
  另外執行的英文稽核會驗證本機 Markdown 片段，而非所有
  翻譯錨點或完整轉譯網站。由於較早先篩除了行內程式碼誤判，候選項目數量與
  初次稽核有所不同。
  這代表英文本機參照沒有失效，不代表整個儲存庫都沒有失效連結。
- **未變更範例的執行環境.** Rust、Java 與 C# 未在本機執行；
  未安裝相應的 SDK，且其原始碼未變更。
  實際 Provider 呼叫及雲端授權仍屬於 <strong>未驗證</strong> 的狀態，因為沒有
  認證資料。新增的 fixture 僅供測試使用，不是可部署的新課程。
- **刻意不宣稱搜尋結果為零.** 已移除功能的名稱
  仍出現在負向測試、歷史紀錄、棄用說明中，
  也出現在受保護的 what's-changed 教學、不可變更的翻譯，以及 Apps
  工具名稱中。Lesson 14 中仍啟用的 Sampling 實作已刪除；名稱
  並未為了製造搜尋結果為零而刻意隱藏。

### 第 2 層重新產生翻譯的英文來源

請將這些變更過的英文來源重新產生為下列
語言的翻譯；請勿手動編輯翻譯檔：

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

透過翻譯工作流程，調整或移除這些已刪除來源對應的過時產生檔
：

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

這份工作報告與非 Markdown 的測試樣板/設定/測試檔案不
需要重新產生翻譯。既有產生連結在工作流程執行前仍可能過時
；本 PR 並未將它們偽裝成已修正。

### 翻譯清理請求：受阻

後續請求要求刪除過時翻譯。追蹤路徑檢查
發現 **165 個確實已無來源的翻譯檔案**: 上方刪除的三個英文
README 路徑，在全部 55 種產生語言中都有對應檔案。
55 個已翻譯的 lesson-14 根目錄 README 仍有英文來源， (目前是
替代說明，)此外，55 個用戶端教學也包含過時的 Rust
連結。這 110 個檔案需要重新產生翻譯，而非整份刪除。

此分支沒有文件所述的 Co-op Translator 工作流程：
`.github/workflows/` 僅包含 `samples-ci.yml`。儲存庫目前啟用的
工作流程清單中也沒有翻譯/清理工作流程。因此，
無法執行自動清理。沒有手動編輯產生檔案，也沒有使用
刪除指令碼替代方案。儲存庫維護者需要恢復
核准的翻譯流程，才能調整這 165 個無來源檔案並
重新產生受影響的來源；本 PR 不宣稱此事已完成。

## 第 3 層成果 (功能 PR)

日期：2026-12-04。新範例採用儲存庫既有的目標版本固定值，
而非降版至首次支援版本。未編輯任何產生的翻譯。

### 無狀態核心範例

新增 [03.17](../03-GettingStarted/17-stateless-core/README.md) Python、
TypeScript 和 C# 伺服器與 SDK 用戶端。兩個獨立的 HTTP 監聽器
共用有界的程序內儲存區；第三個監聽器則以輪詢方式轉送。
這可證明跨監聽器的控制代碼可運作，但不代表不同程序間的持久儲存。
所有監聽器都僅監聽迴路位址。教學用的公開認證資料並非真正的
驗證，而 `clientInfo` 絕不會提供擁有者。

| 實作 | 新增固定版本 | 建置/執行證據 | Inspector 2.17.0、現代 STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0；uvicorn 0.54.0；httpx2 2.17.0 | 在 Python 3.13.17 上通過五項測試，使用 `-W error`；本機 httpx2 為 2.16.2，因此使用精確固定版本的 HTTP 驗證 <strong>未驗證</strong> | `tools/list` 且 `tools/call create_basket` 在相同診斷環境中通過 |
| TypeScript | 模組化用戶端/伺服器/core 2.4.0；node adapter 2.1.2；zod 4.6.7；TypeScript 6.0.3 | `npm run build`；在 Node 26.14.0 上通過五項測試 | `tools/list` 且 `tools/call create_basket` 通過 |
| C# | ModelContextProtocol / AspNetCore 2.4.0；net10.0 | SDK 10.0.404 建置：零警告/錯誤；通過五項測試 | `tools/list` 且 `tools/call create_basket` 通過 |

各語言 README 中列有指令。共用的標準程式庫測試驅動程式
會執行實際的 SDK 實作，並記錄實際 SDK 用戶端的 HTTP
流量。它會驗證探索、每個請求中的中繼資料、相符的路由
標頭、 `complete`、私有/零 TTL 的工具清單提示、穩定的工具排序，
不支援的版本 (`-32022`)、缺少中繼資料 (`-32602`)、指定標頭
不符 (`-32020`)、跨複本接續、拒絕錯誤擁有者、拒絕不允許的
文件金鑰、冪等新增，以及拒絕本機 HTTP 邊界請求。
另以全新 STDIO 程序獨立測試拒絕不支援的啟動版本。

審查發現 TypeScript 閘道有一個錯誤，被測試記錄器的
標頭正規化掩蓋。直接傳送分塊請求，在修正前重現 HTTP 500。
現在閘道會移除傳入的 `Transfer-Encoding` 標頭
以及 `Content-Length` ，再以 `fetch`.
轉送其緩衝後的本文。共用的跨複本測試會直接經過全部三個閘道，傳送實際的分塊建立與接續
請求，不使用記錄器。

Python 精確固定版本還原因設定的 Proxy 僅提供
httpx2 2.16.2 而失敗。透過 PyPI 安全重試找到 2.17.0，但與 files.pythonhosted.org
的 TLS 交握失敗。未降低固定版本，也未停用 TLS 驗證。精確固定版本的 CI
隨後通過，如下所記錄。Inspector 的 C# 關閉記錄
包含取消其自動訂閱；指令以零狀態碼結束。
這不是棄用警告，也不是經測試的訂閱教學。

### 多輪往返範例

新增 [03.18](../03-GettingStarted/18-multi-round-trip/README.md) 同樣以這三種
語言實作，並使用相同的 SDK/執行環境固定版本。唯讀 `preview_note` 工具
會要求選擇一個非敏感的風格選項。Python/與 TypeScript 會明確重試；
C# 使用 SDK 的輸入處理常式。所有用戶端都會等待決策。

| 實作 | 狀態保護與能力處理 | 建置/執行證據 | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`、隨機金鑰、呼叫者/請求繫結、十分鐘 TTL；明確的表單能力閘控 | 通過五項測試，使用 `-W error`；本機 httpx2 2.16.2 表示精確的 2.17.0 驗證 <strong>未驗證</strong> | 現代 STDIO 探索與 `tools/list` 通過 |
| TypeScript | SDK 簽署的編碼器、隨機金鑰、呼叫者/方法繫結、已檢查的工具/主題、TTL；SDK 會閘控每個新的輸入請求 | 建置通過；通過五項測試 | 現代 STDIO 探索與 `tools/list` 通過 |
| C# | 暫時性且有時效限制的資料保護、呼叫者/方法/工具/主題繫結；明確的能力例外 | 建置：零警告/錯誤；通過五項測試 | 現代 STDIO 探索與 `tools/list` 通過 |

涵蓋原始 `input_required` 和 `complete` 結果、缺少/僅 URL 的
表單能力、重新提示時的能力檢查、接受/拒絕/取消、無效
風格、缺少答案、遭修改的狀態、到期、不同呼叫者/主題，以及
唯讀預覽的安全重播。實際 SDK 用戶端會透過
STDIO 和 HTTP 進行測試，包括拒絕/取消/無法辨識的輸入。記錄的 HTTP
流量證明重試 ID 為全新、狀態完全相同、引數未變，
`inputResponses`、表單能力、中繼資料和路由標頭。
Inspector 執行結果僅能證明探索功能， <strong>無法證明</strong> 互動式流程已完成。

Python 和 C# 會在每次工具呼叫時拒絕缺少表單能力的情況。TypeScript
會閘控新的輸入請求；若已有答案，完整結果不
需要再次檢查輸入能力。沒有任何語言將狀態完整性視為
單次使用限制。TypeScript 權杖經過簽署，但未加密。所有金鑰
都僅存在於程序本機；未宣稱測試過正式環境身分識別、持久隨機數儲存區、分散式
金鑰服務或外部提供者。

### 剩餘缺口與驗證界線

- 已具備 P1 實作與主要語言的功能對等性。Python 精確
  相依性執行仍受本機環境阻礙，而非 SDK 缺口；
  兩個新的 Python 範例隨後通過精確固定版本的 Linux CI。
  第 2 層的 Linux CI 另行安裝了 mcp 2.3.0，並通過 47 項共用測試
  ([執行 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  這並非新範例或 httpx2 2.17.0 的驗證證據。
- P2 訂閱、Tasks、OpenTelemetry 傳播、進階 JSON Schema
  練習、快取命中隔離，以及其他 Apps/驗證語言功能對等性
  暫緩處理。現有 TypeScript Apps/CIMD 範例不會重複新增。
  Java 2.2 的現代用戶端擴充限制仍是另行
  確認的版本說明缺口；未推斷任何新的不支援 SDK 宣告。
- 兩個範例系列都已註冊至既有的範例 CI 機制。共用
  驅動程式的變更會選取全部六個範例；各教學專屬測試則會選取
  對應的三種語言版本。選取器測試套件通過 53 項測試。
- 全部八份新 README 都通過 markdownlint-cli2 0.24.2；停用 MD013，
  因為此儲存庫沒有強制行長限制。相依項目的
  `node_modules` 文件不在檢查範圍內。
- 英文本機目標與標題片段會分別檢查，不包含
  外部 URL 與產生的翻譯。分階段來源稽核檢查了
  185 個英文檔案與 1,748 個本機連結：沒有缺少的目標，也沒有錯誤的
  片段；未擷取 1,087 個外部連結。外部 HTTP 可用性與
  產生翻譯的修復狀態 <strong>未驗證</strong> ；第 2 層的清理
  阻礙仍然存在。未宣稱全儲存庫的失效連結數為零。
- 重複執行的追蹤檔案模式稽核仍會找到歷史說明、
  負向測試、既有相容性內容與產生的翻譯。
  新伺服器不會實作已移除的作業；共用驅動程式中的不存在性
  斷言是刻意設計的。未刪除歷史清單來
  製造搜尋結果字面上為零的情況。

### 安全性後續處理

未結問題分類未發現一般未結問題回報安全性缺陷。
Dependabot 警示 1599/1601 指出 `python-dotenv==1.2.1` Python 中的
模型用戶端與範圍限定驗證解決方案存在問題。另一個獨立提交將兩者固定至 1.2.2，
這是修補
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
六項模型用戶端/驗證測試皆在將警告視為錯誤的設定下通過。
這些範例會載入 dotenv 檔案；未發現使用公告中受影響的改寫 API，
因此未宣稱範例可受該漏洞利用。

GitHub 即時檢查顯示 1599/1601 仍維持未結狀態，直到此修正進入預設
分支並完成重新掃描為止。警示 1602/1603 在 lesson-14
移除內容進入 main 後已修正；1310 也早已修正。未手動忽略任何警示。

最後一次 npm 還原也揭露兩項傳遞相依性 `cross-spawn` 警示，出現在
兩個新的 TypeScript 鎖定檔案中：嚴重等級
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
與高等級 [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
兩者都影響解析出的 7.0.6，並已在 7.1.0 中修補。範例用戶端
會啟動固定的可執行檔，而非接受任意指令；這項
相依性問題並不代表已證明範例可遭利用。

設定的 npm 鏡像站沒有 7.1.0，直接連線至 npm 登錄站的 TLS 也失敗。
依循既有 lesson-3.05 慣例，兩個新的資訊清單現在都以
`cross-spawn` 上游 7.1.0 版本封存檔（位於不可變更的提交
`515dc55a97592a3d96745b8ed47d084baff00f1f`）覆寫。已透過 GitHub 檢查標註版本標籤，
但該標籤未經 GPG 驗證。npm 產生鎖定項目
與 SHA-512 完整性值，並 `npm ci` 驗證封存檔。 `npm ls cross-spawn`
每個範例都只回報 7.1.0。兩項建置與全部十項 TypeScript 測試
再次通過。MCP SDK 固定版本未變。

後續一次 `npm audit --json` 在設定的稽核 Proxy 上因 HTTP 429 而失敗。
第二個範例的重複稽核在遭遇該速率限制後未執行。
因此，新的完整 npm 稽核結果為 <strong>未驗證</strong>, ，也不代表零漏洞
的宣稱；已透過 GitHub 獨立確認這兩項特定警示的受影響版本範圍與上游修補版本。
。

### 功能 PR 開啟後的 CI 證據

[執行 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
在修訂版本 `271314b463f09e460101b68ab10130c1373491f5`,
成功完成，時間早於獨立的 cross-spawn 後續處理。全部六個新範例工作都通過。
Python 無狀態工作 `145239511138` 已安裝 `httpx2==2.17.0` 並通過
五項測試，耗時 5.978s；MRTR 工作 `145239511018` 安裝了相同的精確固定版本，並
以 9.536s 通過五項測試。這確認了未變更的 Python 來源可用精確固定版本執行，
而未掩蓋本機鏡像站的限制。
共用的 Python 工作 `145239515462` 安裝了 dotenv 1.2.2，並通過 47 項測試。
之後僅變更相依性的 TypeScript 更新已在本機重新建置並測試，
但這次較早的 CI 執行結果不能作為其最終鎖定檔案的證據。

### 第 3 層重新產生翻譯的英文來源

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

工作報告與程式碼/設定/測試檔案不需要翻譯。
移除層已透過 PR 1353 合併；功能 PR 以 main 為目標
不需 rebase，也不要再次納入那些刪除內容。

## PR 分層與翻譯重新產生

1. `chore(samples): migrate to MCP spec 2026-07-28`：此清單、剩餘
   遷移檔、相依測試/文件，以及實際驗證證據。
2. `chore(content): remove samples invalid under MCP 2026-07-28`：核准範圍內的
   移除項目、替代說明、連結與測試套件登錄；列出原因。
3. `feat(samples): add MCP 2026-07-28 samples`：先提供 P1 樣本，每個
   新樣本各自提交一個 commit，確保各語言皆可執行且功能相符，然後只在有支援且已驗證的情況下處理 P2。

每個 PR 都必須包含相關表格、實際版本變更 (包括
若固定版本已相符，則註明「無」)、執行證據、尚未解決的缺口，以及
需要重新產生翻譯的確切英文檔案。
後續 PR 依賴前一層；移除層完成審查前，不要合併新內容。
不要自動合併任何 PR。

第 1 層實際的英文來源清單位於
[第 1 層成果](#english-files-needing-translation-regeneration)；第 2 層的
清單位於 [第 2 層成果](#english-sources-for-layer-2-regeneration).
第 3 層必須加入自己的 `git diff --name-only` 清單。對應產生的
語言為：ar、bg、bn、cs、da、de、el、en、es、et、fa、fi、fr、he、hi、hr、
hu、id、it、ja、km、kn、ko、lt、ml、mr、ms、my、ne、nl、no、pa、pcm、pl、pt-BR、
pt-PT、ro、ru、sk、sl、sr、sv、sw、ta、te、th、tl、tr、uk、ur、vi、zh-CN、
zh-HK、zh-MO、zh-TW。

也可能需要為早於此快照的英文遷移檔重新產生翻譯：
仍有 2,896 筆對應翻譯包含協定術語。這個數字是
清查標記，並不代表所有這些翻譯都不正確。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->