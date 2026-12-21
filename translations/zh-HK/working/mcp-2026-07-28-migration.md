# MCP 2026-07-28 遷移盤點

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**盤點日期:** 2026-12-04.
**基準:** `752147d06c4577ba597d187625e29159ffa7b783`.
**狀態:** 盤點涵蓋第 1 層遷移、第 2 層移除，以及第 3 層範例結果；
並非整個程式碼庫的完成證明。
第 1 層 (遷移) 結果記錄於
[第 1 層結果](#layer-1-outcomes-migration-pr)。實際刪除記錄於
「 [移除記錄](#removal-ledger) 」及
[第 2 層結果](#layer-2-outcomes-removal-pr)。新加入的可執行範例及
剩餘差距記錄於 [第 3 層結果](#layer-3-outcomes-feature-pr).

## 範圍及方法

在編輯任何程式碼庫檔案之前，已列出全部 13,887 個受追蹤路徑。
已搜尋文字檔案（包括所有受追蹤的翻譯）中與以下項目相關的
版本、生命週期、Roots、Sampling、Logging、傳輸、Tasks 及進度
模式。依賴項清單與關鍵字命中結果分開盤點。
盤點發現 77 個資訊清單、160 篇英文課程/範例 README 或模組
Markdown 項目、156 個符合新舊協定詞彙的英文檔案，以及
分佈於 55 個語言目錄的 2,896 個符合條件的翻譯檔案。
這些是檔案數目，並非有問題範例的數目。

搜尋範圍包括 `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`、工作階段儲存區、
黏性路由、 `roots/list`, `list_roots`, `listRoots`、roots 回呼/變更
通知、 `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`、資源訂閱、 `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`，以及用戶端至伺服器的進度。
擴充檔案類型亦包括筆記簿、指令碼、資訊清單及鎖定檔。

大部分範例已在較早的變更中完成移植。出現匹配字詞並不代表
採用舊式線路行為。例如，負面測試會斷言已移除的標頭
不存在；Apps 課程中有一個普通工具名為 `ping`；而 Java
使用 `initialize` 作為金鑰產生器。以上都不是協定 keep-alive。

## 權威來源及與要求的差異

分類範例前請先閱讀：

- [最終變更日誌](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [已棄用功能登記冊](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [候選版本網誌](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDK 棄用項目](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [現有遷移課程](../01-CoreConcepts/mcp-2026-07-28.md)
- [最終版本規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [最終 MRTR 規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks 擴充功能](https://modelcontextprotocol.io/extensions/tasks)

| 要求的功能組別 | 已核實狀態及實作影響 |
| --- | --- |
| 交握、協定工作階段標頭、協定 keep-alive | 已從現代核心移除；保留負面測試及有意保留的相容性文件，不要再建議採用。 |
| Roots、Sampling、Logging 功能 | 已棄用但未移除；最早可移除時間為 2027-07-28 或之後的修訂版本。新範例中不要引入這些功能。 |
| Sampling 替代方案 | 規範性登記冊建議直接使用 provider API。MRTR 會改變仍已棄用的 Sampling payload 的傳遞方式；不會令 Sampling 成為仍可啟用且未被棄用的功能。優先採用現有的 direct-provider 範例。 |
| Elicitation | 使用 MRTR。最終 `inputRequests` 值包含 `method` 及 `params`；不要照搬候選版本網誌中已過時的 `type`/`schema` 格式。 |
| Roots 替代方案 | 使用明確的工具引數、資源 URI 或伺服器設定。內嵌 Roots 請求屬於相容性支援，並非建議採用的新設計。 |
| 請求中繼資料 | 必須提供協定版本及用戶端功能；用戶端識別資料屬 SHOULD，而非 MUST。這些範例會傳送識別資料，但它並非驗證機制。 |
| 探索及 HTTP 路由 | 實作探索；在 HTTP 標頭中沿用方法及協定版本。 `Mcp-Name` 適用於具名操作，不應不加區分地套用至所有 RPC。 |
| 結果及快取提示 | 一般核心結果使用 `complete`；MRTR 使用 `input_required`。可快取的已完成探索/清單/讀取結果必須包含 `ttlMs` 及 `cacheScope`；並非所有結果都可快取。 |
| Tasks | 此擴充功能會引入 `resultType: "task"`。應予保留，不要強制每個回應都使用 `complete`。使用 get/update/cancel；已移除的 list/結果操作並非替代方案。 |
| 通知及串流 | 使用已選擇加入的 POST 回應訂閱來接收變更。進度由伺服器傳送至用戶端，並限定於個別請求。沒有獨立 GET 或事件重播/續傳功能。 |
| 記錄 | 優先使用語言本身的 stderr 記錄功能及 OpenTelemetry。每個請求的協定記錄仍屬已棄用的相容性行為，不應作為新的可觀測性範例。 |
| 授權及結構描述 | 兌換程式碼前先驗證已提供的 issuer；將憑證綁定至 issuer；優先採用 CIMD/預先註冊而非 DCR。使用實際支援 JSON Schema 2020-12 的功能，包括本機參照及有界驗證。 |
| 字面上的零匹配審核 | 與保留現有翻譯、必需的歷史遷移報告/提示、負面測試及有效的內嵌相容性 payload 不相容。報告原始匹配結果並逐項分類例外；不要刪除有用的測試，亦不要改寫歷史以製造零匹配。 |

已棄用功能登記冊聲稱沒有功能遭移除 *根據
生命週期政策* 這一點，並不會否定變更日誌中具破壞性的移除。
應以最終規格為準，而非以歷史上的候選版本網誌為準。

## SDK 支援

已核對版本說明，而非根據主要版本
推斷協定支援。支援下限與程式碼庫已測試的/固定目標版本是兩回事。
保留 [AGENTS.md](../AGENTS.md)要求的現有目標版本，而非
將已遷移的範例降級至首個支援版本。
本機編譯器或套件鏡像缺失，不會令任何範例成為 LEGACY。

| SDK | 根據版本證據確認的首個穩定支援版本 | 程式碼庫現有目標版本 | 注意事項 |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | 使用 `MCPServer` 及現代的 `Client`；檢查實際探索流量。 |
| TypeScript/JavaScript 模組化 SDK | [2.0.0 核心](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) 及相符的模組化套件 | 2.4.0；Node adapter 2.1.2 | 舊版整合式/legacy adapter 並非目標。各套件的 adapter 版本各自獨立。 |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0，net10.0 | 核實探索/每個請求的協商，而不只是套件參照。 |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | 使用 `io.modelcontextprotocol.modern`。版本說明明確指出，現代用戶端擴充功能尚未獲支援。 |
| Spring AI | [已核實支援的版本 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | 明確的 `MODERN` 已出現在伺服器設定中。尚未獨立確認最早支援版本。 |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` 本身仍會選用舊版生命週期；請使用明確的探索生命週期。 |
| Inspector | [2.17.0 現行穩定版](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | 此版本包含安全性修正。不要以較舊的鏡像預設版本取代。 |

## 範例盤點及決策

含大括號的路徑表示同級資料夾，而非其他未檢查的專案。
`ok` 表示靜態盤點中未發現正在使用的禁用功能；執行結果
仍為 <strong>未驗證</strong> 直至在下方記錄為止。SDK 版本受支援，不代表
所有可選擴充功能均已實作。共用測試資訊清單沿用其所屬範例的 SDK；僅使用雲端 SDK 的範例並非 MCP 伺服器 SDK。
僅使用雲端 SDK 的範例並非 MCP 伺服器 SDK。

| 檔案/資料夾 | 課程 | 語言/SDK | 使用的功能 | 狀態 (已移除/已棄用/正常) | SDK 是否支援 2026-07-28？ (是/否 + 版本) | 決策 (遷移 / 移除 / 舊版 / 保留) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | 安全性 | TypeScript 模組化 SDK | 現代 HTTP、CIMD、issuer 檢查、明確的 DCR 相容性 | 正常 | 是，2.4.0 | 保留 |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | 首個伺服器 | C#、Spring AI、Python、Rust、TypeScript | 探索、工具、stdio/HTTP、中繼資料 | 正常 | 是，2.4.0 / 2.1.0，Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | 保留 |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | 用戶端 | C#、Java、Python、Rust、TypeScript | 現代探索及計算器呼叫 | 正常 | 是，2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | 保留 |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | 用戶端清單 | C#、Java、Python、TypeScript | 測試套件涵蓋的現代用戶端範例 | 正常 | 是，所屬測試套件已固定版本 | 保留 |
| `03-GettingStarted/02-client/client_example_rust.rs` | 孤立的用戶端清單 | Rust | 舊版 `serve()` 及不存在的同級計算器路徑 | 已移除 | 是，rmcp 3.12.1 支援替代方案 | 移除：已在第 2 層完成；與可執行的 Rust 解決方案重複 |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | 模型用戶端 | C#、Java、Python、Rust、TypeScript | 直接 provider 整合及工具派發 | 正常 | 是，所屬資訊清單使用現行目標版本 | 保留 |
| `03-GettingStarted/04-vscode/solution` | VS Code | 主機設定 | 啟動本機計算器 | 正常 | 是，參照現代伺服器；主機支援另行處理 | 保留 |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#、Python | 現代本機傳輸 | 正常 | 是，2.4.0 / 2.3.0 | 保留 |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | 現行模組化伺服器，但套件描述已過時 | 正常 | 是，2.4.0 | 遷移：修正規格標籤並核實可執行檔。 **已在第 1 層完成:** `package.json` 描述現已寫明 2026-07-28；已核實建置、原始 stdio 線路及 Inspector 2.17.0 (請參閱結果) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#、Python | 請求範圍的進度及無狀態呼叫 | 正常 | 是，2.4.0 / 2.3.0 | 保留 |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | 現代用戶端、MODERN 伺服器、進度 | 正常 | 是，2.2.0 / Spring AI 2.1.0 | 保留 |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | 明確探索、無狀態 HTTP | 正常 | 是，3.12.1 | 保留 |
| `03-GettingStarted/07-aitk/solution` | 工具套件作業 | Python 清單 | 計算器平方根工具 | 正常 | 是，參照 Python 2.3.0 解決方案 | 保留 |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | 進階伺服器 | Python/TypeScript | 結構描述及低階工具處理常式 | 正常 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | 本機 bearer 驗證 | Python/TypeScript | 受保護的現代端點 | 正常 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT 實驗 | JWT 程式庫，不含 MCP SDK | 權杖驗證練習 | 正常 | 是，透過附帶的現代驗證範例；沒有獨立 MCP 依賴項 | 保留 |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | 範圍限定驗證 | Python/TypeScript | JWT 存取權杖及現代工具 | 正常 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/14-sampling/code/python` | 由用戶端擁有的模型請求 | Python | MRTR 內嵌已棄用的 Sampling、provider 回呼、直接 LLM 比較 | 已棄用 | 是，2.3.0；並非不支援 SDK 的例外 | 移除：已在第 2 層完成；已連結直接 provider 及 elicitation 替代方案 |
| `03-GettingStarted/14-sampling/solution/python` | 產品描述作業 | Python | 透過 MRTR 傳送相同的已棄用 Sampling payload | 已棄用 | Y，2.3.0 | 移除：已在第 2 層處理；替代說明保留有用的學習重點 |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript；ext-apps | UI 資源、沙盒化主機、應用程式工具呼叫 | 正常 | Y，core 2.4.0；ext-apps 2.0.4 | 保留；區分應用程式工具名稱與已移除的核心 RPC |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps 啟動器 | npm 包裝程式 | 啟動子專案 | 正常 | Y，透過子項目 manifest | 保留 |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider SDK | 探索外部服務中的 Toolbox | 正常 | Y，MCP 2.3.0；未驗證即時服務 | 保留 |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | 計算器 | 全部六種主要語言 | 工具、探索、現代傳輸方式 | 正常 | Y，現行目標版本鎖定 | 保留 |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | 共用檢查 | C#、Node、Python | 現代行為的正向斷言，以及已移除方法的負向斷言 | 正常 | Y，採用所屬範例的版本鎖定 | 只遷移與變更相關的測試/已移除的範例；保留負向斷言 |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | 實用部署 | C#/Aspire | 現代 HTTP 和服務預設值 | 正常 | Y，MCP 2.4.0；基礎設施專案沒有 MCP 依賴項 | 保留 |
| `04-PracticalImplementation/samples/java/containerapp` | 內容安全 | Java/LangChain4j | 現代工具呼叫及外部安全供應商 | 正常 | Y，已設定現代用戶端；供應商需要憑證 | 保留 |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | 實用伺服器 | JavaScript、TypeScript、Python | 現代工具/資源/提示 | 正常 | Y，2.4.0 / 2.3.0 | 保留 |
| `04-PracticalImplementation/pagination` | 分頁 | Python | 有界清單和游標 | 正常 | Y，共用 Python 2.3.0 測試套件 | 保留 |
| `05-AdvancedTopics/samples` 及根目錄 requirements | 共用進階測試套件 | Python | 明確控制代碼、MRTR elicitation、進度、直接 provider、佇列傳輸 | 正常 | Y，2.3.0 | 保留；另行擴展語言涵蓋範圍 |
| `05-AdvancedTopics/mcp-root-contexts` | 明確上下文 | Python 共用測試套件 | 明確引數/資源和已授權控制代碼，而非 Roots 功能 | 正常 | Y，2.3.0 | 保留：已是實用的替代方案 |
| `05-AdvancedTopics/mcp-sampling` | 直接 provider 生成 | Python 共用測試套件 | Provider Responses API，而非協定 Sampling | 正常 | Y，2.3.0 | 保留：registry 建議的替代方案 |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | 現代受保護伺服器 | 正常 | Y，2.2.0 / 2.1.0 | 保留 |
| `05-AdvancedTopics/web-search-mcp` | 網絡搜尋 | Python 共用測試套件 | 搜尋工具和直接 provider 呼叫 | 正常 | Y，2.3.0 | 保留 |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | 代理整合 | Python/notebook | 本機 MCP 橋接和雲端邊界 | 正常 | Y，共用 2.3.0 版本鎖定；未驗證即時服務 | 保留 |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | 託管代理 | Provider/代理 SDK | 外部 Toolbox 核准和工具搜尋 | 正常 | 沒有直接 MCP 伺服器 SDK；未驗證外部協定 | 保留，並明確保留服務版本注意事項 |
| `06-CommunityContributions/samples/python` | CSV 貢獻 | Python | 現代工具和有界 CSV 輸入 | 正常 | Y，2.3.0 | 保留 |
| `07-LessonsfromEarlyAdoption/samples/python` | 早期採用情境 | Python | 現代工具和隔離 provider 的測試 | 正常 | Y，2.3.0 | 保留 |
| `08-BestPractices/samples/python` | 最佳做法 | Python | 工具驗證、有界行為、現代 metadata | 正常 | Y，2.3.0 | 保留 |
| `08-BestPractices/reliability-sidecars/python` | 可靠性 sidecar | Python，沒有 MCP 依賴項 | 應用程式層級重試和冪等性 | 正常 | 沒有 wire SDK；可與現代伺服器配合使用 | 保留 |
| `09-CaseStudy/docs-mcp/solution/python` | 文件檢索 | Python | 現代文件工具和學習計劃 | 正常 | Y，2.3.0 | 保留 |
| `09-CaseStudy/docs-mcp/solution/scenario3` | 編輯器文件 | 主機設定 | VS Code 中的外部伺服器 | 正常 | 外部主機/未驗證伺服器行為 | 保留 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` 及根目錄 pyproject | 工作流程實驗 | Python | Browser/weather/GitHub 工具、探索、明確核准 | 正常 | Y，2.3.0 | 保留 |
| `11-MCPServerHandsOnLabs/solution` 及 requirements-test | 資料庫/RAG 實驗 | Python | 現代工具、MRTR、已棄用的協定記錄呼叫 | 已棄用 | Y，2.3.0 | 將記錄輸出遷移至 stderr，並更新相依檢查/文件。 **已在第 1 層完成:** `sales_summary` 透過 `logging`將記錄輸出至 stderr；wire 測試、五份實驗 README 及 `VALIDATION.md` 已更新 (查看結果) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` 英文課程文字 | 課程 | 文件和行內程式碼片段 | 現行說明及歷史/棄用參考 | 正常 | 將所屬 SDK 表套用至程式碼片段 | 遷移剩餘建議/只更新導覽；保留準確警告 |
| `01-CoreConcepts/mcp-2026-07-28.md` | 變更內容 | 歷史比較 | 刻意保留的前後/wire 範例 | 正常 | 並非可執行的舊版範例 | 保留；絕不可刪除 |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | 歷史證據 | 文件 | 較早版本及記錄的限制 | 正常 | 不可執行的範例 | 保留歷史；補充現行結果 |
| `translations/**`, `translated_images/**` | 產生的課程內容 | 產生的副本 | 較舊的協定參考，包括已移除的英文課程 | 已棄用/已移除的參考 | 不可根據翻譯後的文字推斷 SDK 支援情況 | 原樣保留；從受影響的英文來源重新產生 |

這份初步清單沒有已確認的不支援 SDK LEGACY 範例。
不要因為現代 SDK 在這部機器上無法執行，便加上錯誤的舊版橫幅
功能支援缺口應列於缺口表。

## 移除記錄

第 2 層會從第 1 層基礎版本刪除以下檔案。以下路徑是
歷史記錄，而非指向已不存在檔案的連結。受保護的
「變更內容」課程及已產生的翻譯維持不變。

| 實際移除或保留的範圍 | 原因 | 替代內容 |
| --- | --- | --- |
| 刪除 `03-GettingStarted/02-client/client_example_rust.rs` | 舊版生命週期；與可執行的現代 Rust 用戶端重複，且沒有獨立的 manifest/測試項目；參照不存在的同級伺服器 | [現代 Rust 解決方案](../03-GettingStarted/02-client/solution/rust/README.md)；用戶端課程保留該連結，並加入替代說明 |
| 刪除 `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR 傳輸方式是現代的，但 Sampling 仍已棄用；直接 provider 比較與現有生成教學重複 | [直接 provider 模型用戶端](../03-GettingStarted/03-llm-client/README.md), [直接生成](../05-AdvancedTopics/mcp-sampling/README.md)，以及 [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| 刪除 `03-GettingStarted/14-sampling/solution/README.md` 及 `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | 產品作業重複使用相同的已棄用功能，並依賴已刪除的 provider 輔助程式 | [課程替代說明](../03-GettingStarted/14-sampling/README.md)；不加入重複作業或失效的未來範例連結 |
| 從以下位置移除教學章節和程式碼片段： `03-GettingStarted/14-sampling/README.md` | 舊文字錯誤地將 MRTR 描述為令 Sampling 成為現行功能 | 在現有路徑加入簡短替代說明，並連結至直接 provider、/現行 elicitation 和規範性棄用/變更記錄 |
| 刪除 `03-GettingStarted/tests/python/test_sampling.py`；只替換與功能無關的保護檢查 | 範例專屬目錄/provider 檢查已沒有所屬範例；刪除無關的延續保護會令涵蓋範圍倒退 | [僅供測試的 elicitation fixture](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR 回歸測試](../../../03-GettingStarted/tests/python/test_mrtr.py)，以及現有的 [直接 provider 測試](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` 保留已驗證主體的綁定 |
| 獨立 Roots/Module 05 中 Sampling 課程資料夾名稱 | 並非移除候選項目：內容已教授明確上下文/直接 API | 保留現行替代方案並釐清棄用說明 |
| 名為 `ping` | 的 Apps 應用程式工具並非已移除的核心 RPC；一般 `tools/call` 名稱由應用程式自行定義 | 保留 Apps 功能；只在有需要避免混淆時才釐清或重新命名 |

總共移除了 15 個檔案：Rust 清單、13 個 lesson-14 程式碼/文件
檔案，以及 Sampling 測試檔案。課程路徑保留為簡短說明。
沒有 SDK 版本變更；移除兩份過時 manifest 不算版本升級。

修復指向以下內容的內部導覽：根目錄 `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`、用戶端和進階伺服器課程、Apps
導覽、共用 Python 測試文件，以及現行 `changelog.md`
項目。歷史變更記錄/稽核路徑提及只作歷史記錄，並非現行
連結或指示。 `.github/samples.json` 不再註冊任何已刪除的範例；
文件程式碼片段檢查不再要求替代說明中包含 Python 程式碼圍欄
，而 CI 選取回歸測試會拒絕已退役的根目錄。

延續完整性、到期時間、請求/呼叫方綁定，以及相同內容重播
仍由真實 SDK elicitation 涵蓋。僅供測試的 fixture 並非
新的缺口範例、生產核准系統，或第 3 層的替代方案。

## 課程對照表

語言欄描述可執行的原始碼或示範程式碼片段，而非翻譯。
Module 03 一般支援 Python、TypeScript、C#、Java 和 Rust；其 JavaScript
計算器亦是一個一級範例。Module 05 大多使用 Python，另有 Java
OAuth 和 Python/C# 託管代理。以下未列出的語言並不代表 SDK 不支援。

| Module/課程 | 概念 | 語言或形式 |
| --- | --- | --- |
| 00 介紹；詞彙表 | 主機、用戶端、伺服器、術語 | 概念 |
| 01 核心概念；變更內容 | 工具/資源/提示、metadata、探索、歷史差異 | Python、JavaScript、C#、Java 程式碼片段；遷移圖示 |
| 02 安全；安全控制；最佳做法和快速參考頁面 | 授權邊界、提示注入、信任、範圍 | 概念、TypeScript CIMD 範例 |
| 02 Azure Content Safety 和實作指南 | Provider 安全邊界 | 連結至實用範例的概念 |
| 03.01 第一個伺服器 | 工具和傳輸方式 | Python、TypeScript、C#、Java、Rust |
| 03.02 用戶端 | 探索、工具清單/呼叫 | Python、TypeScript、C#、Java、Rust |
| 03.03 LLM 用戶端 | 由用戶端管理的直接 provider 整合 | Python、TypeScript、C#、Java、Rust |
| 03.04 VS Code | 主機設定 | JSON 和可執行伺服器連結 |
| 03.05 Stdio | 本機程序傳輸、stderr 規範 | Python、TypeScript、C# |
| 03.06 HTTP 串流 | 無狀態 HTTP、請求範圍進度 | Python、C#、Java、Rust |
| 03.07 Toolkit | 主機/模型實驗 | Python 作業和主機指引 |
| 03.08 測試 | Wire 斷言和 provider 模擬 | 共用 Python、Node、C#、Java、Rust 測試套件 |
| 03.09 部署 | 無狀態部署和授權 | 概念 |
| 03.10 進階 | 低階工具和驗證 | Python、TypeScript |
| 03.11 簡單驗證 | Bearer/JWT 存取權杖、範圍 | Python、TypeScript |
| 03.12 主機 | 主機專屬設定 | JSON 和指引 |
| 03.13 Inspector | 工具探索、執行、偵錯 | Inspector 指令 |
| 03.14 Sampling 替代說明 | 直接 provider 和 elicitation 指引；已在第 2 層移除已棄用的教學 | 僅供參考；沒有可執行的 Sampling 示範 |
| 03.15 Apps | UI 資源、工具、沙盒化主機 | 僅限 TypeScript |
| 03.16 Foundry Toolbox | 外部 Toolbox 工具 | Python；需要雲端 |
| 03.17 無狀態核心 | 探索、metadata、明確控制代碼、輪詢監聽器、私人快取提示 | Python、TypeScript、C# |
| 03.18 多輪輸入 | Elicitation、使用者決定、受保護狀態、重試 ID、重播限制 | Python、TypeScript、C# |
| 03 計算器 | 工具實作、錯誤、現代 wire 檢查 | Python、TypeScript、JavaScript、C#、Java、Rust |
| 04 實用實作；分頁 | 工具/資源/提示、內容安全、部署、分頁 | Python、TypeScript、JavaScript、C#、Java；Python 中的分頁 |
| 05.01 整合 | Provider 邊界 | 共用 Python |
| 05.02 多模態 | 具型別的圖像/音訊/文字內容 | 共用 Python |
| 05.03 OAuth | 受 OAuth 保護的現代 MCP | Java/Spring AI |
| 05.04 明確上下文 | 允許清單中的引數、資源 URI、會過期的控制代碼 | 共用 Python |
| 05.05 路由 | 應用程式路由；標頭指引 | 共用 Python；沒有可執行的標頭閘道 |
| 05.06 直接生成 | 直接 provider API、預算、故障處理 | 共用 Python |
| 05.07 擴展 | 副本與應用程式狀態 | 概念說明；沒有可執行的輪循範例 |
| 05.08 安全性 | 逐項操作授權 | Python 連結及指引 |
| 05.09 網頁搜尋 | 由提供者支援的工具 | Python |
| 05.10 即時串流 | 有界進度/取消 | 共用 Python；沒有可執行的訂閱範例 |
| 05.11 即時搜尋 | 具備情境感知的查詢 | 共用 Python |
| 05.12 Entra | 身分識別與授權 | 指引；雲端界線 |
| 05.13 Foundry 代理程式整合 | MCP 橋接及提供者隔離 | Python/筆記本 |
| 05.14 情境工程 | 情境預算與擷取 | 共用 Python |
| 05.15 自訂傳輸 | 承載實際 MCP 訊息的程序內佇列 | Python |
| 05.16 協定功能 | 探索、MRTR 引導、進度、快取提示 | 共用 Python |
| 05.17 對抗性代理程式 | 共用工具、互相對立的推理角色 | 共用 Python |
| 05.18 託管代理程式 | 工具箱探索、核准、工具搜尋 | Python、C#；需要雲端 |
| 06 社群 | 貢獻設計及有界 CSV 工具 | Python |
| 07 早期採用；Microsoft 伺服器 | 情境取捨及主機/服務界線 | Python 情境及概念指引 |
| 08 最佳實務；可靠性側掛元件 | 驗證、重試、冪等性、取消 | Python |
| 09 個案研究索引 | 正式環境模式及注意事項 | 概念說明 |
| 09 Azure DevOps/YouTube | 外部自動化及寫入核准 | 概念說明/外部 |
| 09 API Management | API 至工具閘道 | 外部/雲端指引 |
| 09 Docs MCP，情境 1-3 | 擷取、學習計劃、編輯器整合 | Python 及主機設定 |
| 09 Publora | 遠端發布及授權 | 外部服務指引 |
| 09 旅遊代理程式 | 代理程式協調 | 外部範例指引 |
| 10 實驗 1 | 模型及主機 | 工具組設定 |
| 10 實驗 2 | 瀏覽器工具及模型用戶端 | Python |
| 10 實驗 3 | 天氣伺服器及 Inspector | Python |
| 10 實驗 4 | 已授權的 GitHub/VS Code 自動化 | Python |
| 11.00 簡介 | 資料庫整合 | Python 共用零售方案 |
| 11.01 架構 | 儲存庫/提供者界線 | Python 共用零售方案 |
| 11.02 安全性 | 商店授權及租用戶隔離 | Python 共用零售方案 |
| 11.03 設定 | 相依項目及本機服務 | Python、SQL、容器 |
| 11.04 資料庫 | 結構描述、資料列安全性、向量 | SQL |
| 11.05 MCP 伺服器 | 現代生命週期及 MRTR | Python |
| 11.06 工具 | 有界零售查詢 | Python |
| 11.07 語意搜尋 | 嵌入界線及擷取 | Python、PostgreSQL/pgvector |
| 11.08 測試 | 協定及資料庫整合 | Python |
| 11.09 VS Code | 本機主機設定 | JSON |
| 11.10 部署 | 受保護的遠端界線 | 指引；本機範例使用 stdio |
| 11.11 監察 | 應用程式記錄及指標 | Python；協定記錄需要遷移 |
| 11.12 最佳實務 | 授權、故障處理、作業 | Python 共用方案 |
| 12 工具；12.01 Copilot app | 主機設定及工具核准 | 設定及指引 |

## 差距分析

P1 是核心伺服器/用戶端正確性及取代已移除的教學內容。
P2 是可選擴充功能、作業深度及額外語言一致性。
P3 是補充教學內容。建議路徑在實際建立前並非連結。
對整個儲存庫進行來源搜尋，未發現明確可執行的 `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`或 JSON Schema `2020-12` 練習。
SDK 隱含支援並不等同於課程有實際運用該功能。

| 概念 | 目前是否已涵蓋？ (位置) | 差距 | 建議範例 | 目標模組 | 語言 | 優先級 (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| 無狀態請求及明確控制代碼 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，於第 3 層新增 | 三種語言均已完成；分散式持久化不在範圍內 | 共用應用程式存放區、明確的購物籃控制代碼、兩個監聽器，不依賴親和性 | 03 | Python、TypeScript、C# | P1 |
| 探索及版本選擇 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，於第 3 層新增 | 三種語言均已完成；Python 的確切版本釘選已在 CI 驗證 | 實際 STDIO 探索、不支援的開啟版本錯誤、HTTP 復原、僅使用現代版的 SDK 用戶端 | 03 | Python、TypeScript、C# | P1 |
| MRTR 引導 | [03.18](../03-GettingStarted/18-multi-round-trip/README.md)，於第 3 層新增 | 三種語言均已完成；Python 的確切版本釘選已在 CI 驗證 | 非敏感的使用者輸入、接受/拒絕/取消、受保護狀態、精確回應及全新 ID | 03 | Python、TypeScript、C# | P1 |
| Roots 取代方案 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，於第 3 層新增 | 三種語言均已完成 | 將允許清單中的文件索引鍵作為一般引數；不允許任意路徑或 Roots 功能 | 03 | Python、TypeScript、C# | P1 |
| Sampling 取代方案 | 03.03 的直接提供者用戶端；05.06 的生成； [取代方案註記](../03-GettingStarted/14-sampling/README.md) | 透過重用及新增跨語言的使用者輸入/情境連結而完成 | 不重複提供 Sampling 負載範例；MRTR 不會令 Sampling 取消棄用 | 03 及 05 | 現有的 Python、TypeScript、C#、Java、Rust 用戶端 | P1 |
| 變更訂閱 | 協定中的文字說明/串流課程 | 沒有可執行的選擇性串流、確認、通知標記、斷線清理 | `mcp-subscriptions` | 05 | Python、TypeScript、C# 來源驗證後 | P2 |
| Tasks 擴充功能 | 核心概念及遷移課程文字說明 | 沒有可執行的持久任務/取得/更新/取消生命週期 | `mcp-tasks` 並具備明確的擴充功能協商及終止錯誤 | 05 | Python、TypeScript、C# 來源驗證後；已確認 Java 2.2 現代用戶端的擴充功能缺口 | P2 |
| MCP Apps | 可執行的 TypeScript 伺服器/03.15 的主機 | Python/C# 一致性及主機矩陣 | 擴充現有課程，而非另建一份 TypeScript 副本 | 03.15 | Python、C# 僅在驗證擴充功能 SDK API 後 | P2 |
| 快取範圍及路由標頭 | [03.17](../03-GettingStarted/17-stateless-core/README.md) 閘道及線路檢查 | 標頭一致性/已涵蓋 private 零 TTL 提示；快取命中隔離仍未處理 | 沒有快取實作，也沒有聲稱已測試快取重用 | 03/05 | Python、TypeScript、C# | P2 |
| OpenTelemetry 及 stderr | stderr 記錄器及監察文字說明 | 沒有追蹤情境傳遞練習；零售方案仍會輸出已棄用的協定記錄 | `mcp-observability`，明確 `_meta` 情境加上 stderr 擷取 | 05 | Python、TypeScript、C# 來源驗證後 | P2 |
| 強化授權 | TypeScript CIMD 範例及發行者測試 | 額外語言一致性；不能假設已測試外部驗證服務 | 擴充現有授權課程，而非重複建立 | 02 | Python、C# 驗證授權 SDK 支援後 | P2 |
| 完整 JSON Schema 2020-12 | 一般產生的結構描述 | 沒有針對性的 `$defs`/`$ref`/組合及非物件輸出示範 | `mcp-json-schema` 使用僅限本機的參照解析及驗證界限 | 05 | Python、TypeScript、C# 來源驗證後 | P2 |
| 遷移前/遷移後 | 受保護的 01 變更說明課程 | 沒有可執行的並排遷移差異 | 在確認取代範例可行後，將註解差異加入現有課程 | 01 | 先做 Python；不要恢復舊有建議 | P3 |

## 驗證計劃及證據

**已完成盤點:** 完整的已追蹤檔案掃描、SDK 資訊清單、英文主題地圖、
官方規格比較及版本資訊支援檢查。
**第 1 層執行證據:** 記錄於
[第 1 層結果](#layer-1-outcomes-migration-pr)。第 1 層未有
變更的範例並未重新執行，先前有關儲存庫測試的聲稱亦不屬於最新
證據。

初步環境探索只找到 Windows Store Python 啟動器；PATH 上沒有
Node/npm/Java/Maven/或 Rust 命令，且 .NET 啟動器回報沒有已安裝的
SDK。Python 清查嘗試未能啟動 Python 程序，
因此已停止；已完成的清查改用 PowerShell/及 .NET。
在具體遇到缺少工具的問題後，嘗試隔離佈建工具，不要
更改共用機器設定。不要將無法使用的執行階段歸咎於
沙盒，也不要把範例錯誤標示為 LEGACY。

對每個已變更或/新增的範例記錄：確切的 SDK/執行階段、建置/測試命令、
結束代碼、協定/版本錯誤、請求中繼資料、 `resultType`, 快取提示、
其公開功能，以及 Inspector 2.17.0 的結果。遇到棄用警告即判定失敗。
對原始 HTTP，驗證所需標頭及不存在協定工作階段狀態。
只在測試中模擬提供者界線；另行報告即時提供者檢查。
清理所有為驗證而啟動的程序。

在英文版及各翻譯版本中執行本機連結目標及片段驗證，
並將既有的翻譯錯誤與回歸問題分開。翻譯檔案
不可手動修補。外部連結是否可用屬於另一項網絡
檢查；只檢查語法的 Markdown grep 並非連結檢查器。
只要任何類別仍未檢查或未通過，就不要聲稱沒有失效連結。

## 第 1 層結果 (遷移 PR)

日期：2026-12-04。分支 `leestott-migrate-samples-mcp-2026-07-28`.

### 所作變更

| 路徑 | 變更 | 原因 |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` 記錄 `sales_summary row_count=<n>` 透過 Python `logging` (標準錯誤) 而非 `ctx.session.send_log_message` | 協定 Logging 功能已於 2026-07-28 棄用；SDK 輔助程式在基準執行中觸發了 `MCPDeprecationWarning` (4 個警告) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | 呼叫 `logging.basicConfig(level=logging.INFO)` 位於測試伺服器進入點 | 令 stderr 行在線路測試中可觀察 |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` 測試替身會擷取 stderr； `test_wire_mrtr_and_stderr_logging` 斷言沒有 `notifications/message` 即使有 `io.modelcontextprotocol/logLevel: info`，亦會斷言 stderr 行，並斷言重試不會傳送記錄通知 | 取代原本斷言會收到協定記錄通知的做法 |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | 課程文字現已指出，操作員記錄會寫入 stderr，且不會發出協定記錄通知； `08-Testing` 並顯示 `-W error` pytest 命令 | 保持英文課程內容與程式碼一致 |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | 已更新的項目，以及「2026-12-04 重新驗證」小節 | 記錄偏差及證據 |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` 寫作 2026-07-28 (實際上是 2025-11-25) | 過時標籤；程式碼已使用 `serveStdio` 搭配 `legacy: "reject"` |
| `changelog.md` | 新增「2026 年 12 月 4 日」項目 | 重大變更的儲存庫慣例 |

### SDK 版本升級

沒有。所有資訊清單均已符合 AGENTS.md 的目標版本釘選 (Python `mcp`
2.3.0、TypeScript 2.4.0（Node adapter 2.1.2）、C# 2.4.0（net10.0）、Java SDK
2.2.0（Spring AI 2.1.0）、 `rmcp` 3.12.1、Inspector 2.17.0)。上方 SDK 表格中的支援最低版本另行列出，沒有任何項目被降級。
以上

### 已驗證的進入點 (靜態檢視，不需要變更)

| 範疇 | 證據 | 結果 |
| --- | --- | --- |
| TypeScript/JavaScript 用戶端 | `versionNegotiation` 已釘選至 2026-07-28 | 現代版；無需變更 |
| TypeScript/JavaScript stdio 伺服器 | `serveStdio(..., { legacy: "reject" })` | 現代版；無需變更 |
| TypeScript/JavaScript HTTP 伺服器 | `createMcpHandler` 每個請求的傳輸 | 現代版；無需變更 |
| C# | 每個用戶端均會設定 `McpClientOptions { ProtocolVersion = "2026-07-28" }`；HTTP 伺服器使用 `WithHttpTransport(o => o.Stateless = true)` | 現代版；無需變更 |
| Java | 每個匯入項目均為 `io.modelcontextprotocol.modern.*`；Spring AI 伺服器會選用 `MODERN` | 現代版；無需變更 |
| Rust stdio 伺服器 (`01-first-server/solution/rust`, `samples/rust`) | 它們會呼叫 `.serve(stdio())` 但會覆寫 `supported_protocol_versions()` 為 `[V_2026_07_28]` 僅限。在 rmcp 3.12.1 中 `serve_server_with_ct_inner` 回應 `server/discover`，接受第一個包含完整內嵌 `_meta`的請求，並拒絕 `initialize` ，因為 `negotiate_protocol_version` 找不到可完成交握的版本。關於 `serve()` 的清查注意事項適用於用戶端。 | 根據來源檢視屬現代版； <strong>未經執行驗證</strong> (未佈建 Rust 工具鏈；沒有變更 Rust 檔案) |
| Python `docs_client.py` | 預設為 `PROTOCOL_VERSION` 使用真實 `send_discover`; `--legacy-server` 只有明確指定外部端點時才會啟用，並會輸出 stderr 通知；隨附示範會拒絕此選項 | 刻意保留的相容性選項；沒有變更 |
| Python `ClientSession(*streams)` 於 `05-AdvancedTopics/samples/queue_transport.py` | 執行時使用 `python -W error`：探索功能列出 2026-07-28， `tools/list` 和 `tools/call` 成功，exit 0 | 現代版本；沒有變更 |
| 孤立項目 `client_example_rust.rs`，lesson-14 Sampling 資料夾 | 未觸及 | 屬於移除層 |

### 驗證證據

主機執行環境已配置於隔離的工作階段資料夾；沒有變更任何共用
環境。Python 3.13.17 (官方 NuGet 套件)，Node 26.14.0
(SHA-256 已與官方版本核對 `SHASUMS256.txt`) 及 npm 11.21.3。

| 檢查項目 | 指令 (在指定目錄中執行) | 結果 |
| --- | --- | --- |
| 修正前的 Labs 基準測試 | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` 於 `11-MCPServerHandsOnLabs/solution` | 39 項通過、1 項略過、4 項 `MCPDeprecationWarning` 來自 `server.py:99` |
| 篩選器可捕捉舊程式碼 | 以還原的舊 `server.py` 程式碼 | 4 項失敗 |
| 修正後的 Labs | 相同指令 | 39 項通過、1 項略過，沒有警告 (最後一次執行：2026-12-04 16:42 UTC) |
| Labs 安裝及編譯 (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | 沒有損壞的 requirements；exit 0 |
| TypeScript stdio 建置 | `npm ci` 然後 `npm run build` 於 `03-GettingStarted/05-stdio-server/solution/typescript` | Exit 0 |
| TypeScript stdio 通訊 | 透過 stdio 傳送原始 JSON-RPC | `server/discover` 回傳 `resultType: "complete"` 及 `supportedVersions: ["2026-07-28"]`; `tools/list` 和 `tools/call` 成功； `ping` 和 `initialize` 回傳 -32601；stdout 只有 JSON-RPC |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI， `--protocol-era modern`, `tools/list` 及 `tools/call` | 成功 |
| 佇列傳輸範例 | `python -W error queue_transport.py` 於 `05-AdvancedTopics/samples` | Exit 0 |
| Markdown lint | `markdownlint-cli2` 針對 7 個已變更的 Markdown 檔案，並與基準版本比較 | 變更前後均有 351 項發現；沒有新增發現 (全部為既有項目，主要是 MD013/MD022/MD032，位於舊有 `changelog.md` 項目) |
| 本機連結及錨點 | 針對 7 個已變更 Markdown 檔案執行的指令碼 | 已檢查 80 個本機連結，0 個缺失，0 個錯誤錨點 |

### 未驗證項目及阻礙因素

- **Labs 資料庫測試.** 有一項測試略過，因為 `TEST_DATABASE_URL` 未設定。沒有可用的即時 PostgreSQL/或 pgvector。
- **本機 `httpx2` 固定版本.** `requirements-test.txt` 固定為 2.17.0；唯一可連線的索引 (是過時的 Microsoft 套件 Proxy) 最高只到 2.16.2，並且 `files.pythonhosted.org` 此主機的 TLS 握手失敗。本機 Labs 套件以 2.16.2 執行。沒有使用略過 TLS 檢查的旗標，也沒有全域安裝。 **協調者回報的上游 CI 更新:** [layer 1 Linux Labs 工作](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) 已安裝指定版本 `mcp==2.3.0` 及 `httpx2==2.17.0`; `python -m pytest -q` 回傳 `39 passed, 1 skipped in 3.00s` 於 `2026-12-04T16:51:34.6614726Z`。這解決了 CI 中離線執行指定版本 Labs 的問題，但不包括本機鏡像的限制。
- **Labs 伺服器的 Inspector.** 這次變更沒有重新執行；先前記錄的執行結果位於 `VALIDATION.md`。stdio 通訊測試涵蓋相同行為。
- **Inspector 網頁模式.** Inspector 2.17.0 預設使用舊版協定時期，因此除非傳入 `--protocol-era modern` ，否則會拒絕透過臨時 CLI 指令連線至僅支援現代版本的伺服器。現有的 `npm run inspector` 指令碼和 README 沒有變更；使用者可在 UI 中選擇現代版本。僅作為觀察記錄。
- **TypeScript stdio 版本固定.** `serveStdio` 會將連線版本固定為第一個請求所用的版本。若第一個請求的 `protocolVersion` 無效，會回傳 -32022；但第一個有效請求之後若使用不同版本，則不會遭拒絕。這與 TypeScript SDK 2.4.0 遷移說明一致，並非範例中的缺陷。
- **未在 layer 1 執行:** Java、C# 及 Rust 範例 (沒有配置 JDK/、Maven、.NET SDK 或 Rust 工具鏈，而且這些程式碼都沒有變更)，以及 layer 1 未觸及的範例套件。不要將這些視為支援缺口或 LEGACY 狀態。
- **儲存庫連結基準 (由協調者回報).** 已檢查 8,375 個受追蹤的 Markdown 檔案及 36,470 個本機目標候選項目，並篩除 56 個行內程式碼誤報。缺失的本機目標：英文 0 個，產生的翻譯 2,413 個 (例如 `translations/ar/01-CoreConcepts/README.md:71` 至 `./mcp-2026-07-28-release-candidate.md`，以及 `translations/ar/02-Security/README.md:492` 至 `./mcp-security-best-practices-2025.md`)。這些問題早於本次工作，不能手動編輯。外部 HTTP 連結 (54,630 個出現位置) 以及 973 個含錨點的連結未經檢查，因此不會聲稱「整個儲存庫沒有損壞的連結」。

### 已分類的 grep 例外

我們刻意不執行結果為零的字面比對 grep。受保護的遷移課程以外，仍有以下命中項目：
：

- 斷言 `Mcp-Session-Id` 不存在： `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`，以及 Java 和 Rust 測試。
- `05-AdvancedTopics/tests/test_advanced.py:195`，其中斷言 `ping` 和 `logging/setLevel` 會遭拒絕。
- 歷史或說明性 `2025-11-25` 文字位於 `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` 及 `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` 和 `03-GettingStarted/tests/python/test_sampling.py` 在 layer 1 時仍然存在；兩者都會在 layer 2 移除。
- 所有 `translations/` 內容都會重新產生，而非編輯。

### 需要重新產生翻譯的英文檔案

只翻譯 Markdown。 `translations/` 未有修改。

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

非 Markdown 變更 (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) 以及本工作報告都無需重新產生。

## Layer 2 結果 (移除 PR)

日期：2026-12-04。分支 `leestott-mcp-invalid-sample-removals`.
基底： `leestott-migrate-samples-mcp-2026-07-28` 位於
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

此 [移除清單](#removal-ledger) 記錄每項實際刪除及其
替代項目。沒有升級 SDK、加入新的課程範例，亦沒有手動編輯翻譯。

### 移除項目的驗證證據

本機執行環境：隔離的 CPython 3.13.17；MCP 2.3.0、pytest 9.2.0、
PyJWT 2.15.1、python-dotenv 1.2.2、OpenAI **3.60.0**, 及 httpx2 **2.16.2**.
提供者版本只作診斷用途，並非儲存庫所固定的
OpenAI 3.61.0 版本；請參閱下方的限制。沒有降級任何資訊清單。
Node 26.14.0 直接執行快取的 Inspector 2.17.0 啟動程式，並將
`MCP_CATALOG_PATH` 限制在工作階段產物，而非使用者的家目錄。
除非另有說明，以下所有指令均從儲存庫根目錄執行。

| 檢查項目 | 指令或證據 | 結果 |
| --- | --- | --- |
| 指定範圍的延續測試/驗證回歸 | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 項通過，用時 4.20 秒；沒有警告 |
| 保留的 Module 03 Python 套件 | 相同警告旗標，並使用 `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 項通過，用時 39.72 秒；真實 SDK stdio/HTTP，直接提供者邊界已模擬，沒有警告 |
| 收集、相依性、語法 | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 已收集 47 項；沒有損壞的 requirements；exit 0 |
| 套件選擇及登錄 | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 項通過；選取了 30 個可執行套件根目錄；沒有已退役的範例根目錄 |
| 現有的現行 MRTR 替代項目 | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Exit 0； `Protocol: 2026-07-28 complete`，七個工具、資源/提示結果、 `beginner brief about weather`，三項觀察 |
| Inspector，僅供測試的 fixture | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`；以……重複執行 `--method tools/call --tool-name list_records` | 列出 `record` 及 `list_records`；回傳空清單， `isError: false`；exit 0 |
| Inspector，保留的 MRTR 伺服器 | 相同 `tools/list` 指令，使用 `05-AdvancedTopics/samples/advanced_server.py` | 七個現行工具；exit 0。SDK 用戶端測試已測試互動式引導收集/功能，而非此 CLI 呼叫 |
| 所有英文的本機連結及錨點 | 唯讀 `md_link_audit.py --english` 來自 layer 1 工作階段，JSON 報告位於此工作階段 | 177 個英文 Markdown 檔案、1,696 個本機連結、0 個缺失目標、0 個錯誤錨點；沒有擷取 1,061 個外部連結 |
| 整個儲存庫的本機目標 | 協調者的行內/參考 PowerShell 稽核，於暫存刪除項目後執行 | 8,372 個 Markdown 檔案、36,370 個本機目的地候選項目；英文缺失 0 個；產生的翻譯缺失 2,468 個 |
| 受保護檔案及刪除項目 | `git diff --cached --exit-code` 包括翻譯、翻譯圖片、What's Changed 課程及兩個 Module 05 替代課程；對所有已刪除路徑進行檔案系統存在性檢查 | 受保護內容未變；已刪除的目標不存在 |

保留的涵蓋範圍：中期 `input_required` 及已完成的結果、探索功能、
快取提示、不支援版本錯誤、缺少引導收集功能、
遭竄改的/過期狀態、已變更的引數、錯誤工具重用、已驗證的
主體綁定、已接受的/已拒絕的/已取消的輸入，以及相同的重播。
原始授權重試現在會使用新的 JSON-RPC ID。現有的負面
線路斷言仍保留，涵蓋已移除的標頭/方法。

### 移除項目的剩餘限制

- **Markdown lint 未達乾淨狀態.** 預設 `markdownlint-cli2` 針對十個
  已變更的 Markdown 檔案，回報 757 項發現，而 layer 1 基準版本為 747 項
  只有 MD013 (80 欄行長度規則) 出現在新增行，主要是
  所需的項目清單/證據表格；沒有新增其他規則的失敗項目。
  儲存庫要求長度合理，而非硬性限制。既有
  格式不會在此移除層中重寫。
- **精確的本機相依套件組合：未驗證.** 已設定的套件 Proxy
  提供的 OpenAI 版本最高只有 3.60.0，因此安裝未變更的
  `openai==3.61.0` 需求時會失敗。直接連線 PyPI 時，與
  `files.pythonhosted.org`的 TLS 握手失敗。47 項測試的執行使用診斷用的 OpenAI 3.60.0；
  這不能證明提供者的指定版本可用。沒有使用不安全的 TLS 覆寫、
  變更共用機器設定，或變更儲存庫版本固定設定。
- **需要重新產生翻譯.** 2,468 個缺失的本機
  目標包括基準的 2,413 個目標，加上 **55 個新增的過時連結**:
  `translations/<language>/03-GettingStarted/02-client/README.md` 仍然連結至
  。 `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  英文用戶端來源現在指向可執行的解決方案。請重新產生
  全部 55 個對應項目，而非手動編輯或保留虛假的程式碼替身。
- **連結範圍.** 整個儲存庫的 regex 稽核不會擷取 54,491 個
  外部連結候選項目，也不會驗證 981 個含錨點的候選項目。
  另外的英文稽核會驗證本機 Markdown 錨點，而非所有
  翻譯錨點或完整的已渲染網站。候選項目數目與
  初始稽核不同，因為較早已篩除行內程式碼誤報。
  這代表英文本機參照沒有損壞，而非整個儲存庫都沒有損壞項目。
- **未變更的範例執行環境.** Rust、Java 和 C# 未在本機執行；
  沒有安裝相應的 SDK，而且其來源程式碼未有變更。
  即時提供者呼叫及雲端授權仍然 <strong>未驗證</strong> 因為沒有
  認證資料。新的 fixture 僅供測試使用，並非可部署的新課程。
- **刻意不聲稱搜尋結果為零.** 已移除功能的字詞
  仍見於負面測試、歷史記錄、棄用說明、
  受保護的 what's-changed 教學、不可變更的譯文，以及 Apps
  工具名稱中。已刪除有效的第 14 課 Sampling 實作；名稱
  並未被隱藏來製造零搜尋結果。

### 用於第 2 層重新產生的英文來源

請為下方列出的已產生語言重新產生這些已變更的英文來源
；請勿手動編輯已翻譯檔案：

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

透過翻譯工作流程協調或移除這些已刪除來源的過時已產生對應檔案：
透過翻譯工作流程：

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

這份工作報告及非 Markdown 夾具/設定/測試檔案毋須
重新產生譯文。現有已產生連結可以維持過時
直至該工作流程執行；本 PR 並沒有假裝已修正它們。

### 翻譯清理請求：受阻

後續請求刪除過時譯文。追蹤路徑檢查
發現有 **165 個確實已無來源的已翻譯檔案**: 上方三個已刪除的英文
README 路徑在全部 55 種已產生語言中都有對應檔案。
55 個已翻譯的第 14 課根目錄 README 仍有英文來源 (現時是
替代說明)；此外，55 個包含過時 Rust
連結的客戶端課程亦然。這 110 個檔案需要重新產生，而非整個檔案刪除。

此處分支沒有文件所述的 Co-op Translator 工作流程：
`.github/workflows/` 只包含 `samples-ci.yml`。存放庫目前啟用的
工作流程清單亦沒有翻譯/清理工作流程。因此，
無法執行自動清理。沒有手動編輯已產生檔案，亦沒有使用
刪除指令碼作為替代方案。存放庫維護者需要恢復已核准的
翻譯程序，以協調這 165 個無來源檔案並
重新產生受影響的來源；本 PR 並未聲稱已完成此事。

## 第 3 層成果 (功能 PR)

日期：2026-12-04。新範例使用存放庫現有的目標版本鎖定，
而非降級至首次支援版本下限。沒有編輯任何已產生譯文。

### 無狀態核心範例

新增 [03.17](../03-GettingStarted/17-stateless-core/README.md) Python、
TypeScript 及 C# 伺服器和 SDK 客戶端。兩個獨立的 HTTP 監聽器
共用有界的進程內儲存區；第三個監聽器則以輪流方式轉送。
這證明的是跨監聽器控制代碼，而非獨立進程的持久儲存。
所有監聽器只限 loopback。公開的教學憑證並非真實
驗證資料，而 `clientInfo` 不會提供 owner。

| 實作 | 新增版本鎖定 | 建置/執行證據 | Inspector 2.17.0、現代 STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0；uvicorn 0.54.0；httpx2 2.17.0 | 五項測試在 Python 3.13.17 上通過，並使用 `-W error`；本機 httpx2 為 2.16.2，因此使用精確版本鎖定進行的 HTTP 驗證 <strong>未經驗證</strong> | `tools/list` 而且 `tools/call create_basket` 在同一診斷環境中通過 |
| TypeScript | 模組化客戶端/伺服器/core 2.4.0；node adapter 2.1.2；zod 4.6.7；TypeScript 6.0.3 | `npm run build`；五項測試在 Node 26.14.0 上通過 | `tools/list` 並且 `tools/call create_basket` 通過 |
| C# | ModelContextProtocol / AspNetCore 2.4.0；net10.0 | SDK 10.0.404 建置：零警告/錯誤；五項測試通過 | `tools/list` 並且 `tools/call create_basket` 通過 |

各語言 README 均列出指令。共用的標準程式庫測試驅動程式
會執行實際的 SDK 實作，並記錄實際 SDK 客戶端的 HTTP
流量。它會驗證探索、每個請求上的中繼資料、相符的路由
標頭、 `complete`、私有的/零 TTL 工具清單提示、穩定的工具排序、
不支援的版本 (`-32022`)、缺少中繼資料 (`-32602`)、具名標頭
不相符 (`-32020`)、跨複本延續、拒絕錯誤的擁有者、拒絕不允許的
文件金鑰、冪等新增，以及本機 HTTP 邊界拒絕。
全新的 STDIO 進程會獨立測試開啟版本拒絕。

審查發現 TypeScript 閘道錯誤被測試記錄器的
標頭正規化掩蓋。直接發送分塊請求，在修正前重現了 HTTP 500。
閘道現會移除傳入的 `Transfer-Encoding` 標頭
以及 `Content-Length` ，然後連同已緩衝的本文轉送，使用 `fetch`.
共用的跨複本測試會直接透過全部三個閘道發送真實的分塊建立及延續
請求，不經測試記錄器。

Python 精確版本鎖定的還原程序在設定的代理伺服器上失敗，因為它只
提供至 httpx2 2.16.2。使用 PyPI 安全重試後找到 2.17.0，但與 files.pythonhosted.org 的 TLS
握手失敗。沒有降低版本鎖定，也沒有停用 TLS 驗證。其後精確版本鎖定 CI 通過，詳見下文。Inspector 的 C
關閉記錄# 包括取消其自動訂閱；指令以零狀態碼結束。
這並非棄用警告，也不是經測試的訂閱課程。
多輪往返範例

### 新增

同樣以三種 [03.18](../03-GettingStarted/18-multi-round-trip/README.md) 語言實作，並使用相同的 SDK
執行階段版本鎖定。唯讀/工具 `preview_note` 會要求選擇一項非敏感的風格設定。Python
和 TypeScript 會明確重試；/C
則使用 SDK 的輸入處理器。所有客戶端都會等待決定。# 實作

| 狀態保護及功能處理 | 建置 | 執行證據/Inspector 2.17.0 | Python |
| --- | --- | --- | --- |
| SDK | 、隨機金鑰、呼叫者 `RequestStateSecurity`請求綁定、十分鐘 TTL；明確的表單功能閘門/五項測試通過，使用 | ；本機 httpx2 2.16.2 表示對精確 2.17.0 的驗證 `-W error`未經驗證 **現代 STDIO 探索及** | 通過 `tools/list` TypeScript |
| SDK 簽署編碼器、隨機金鑰、呼叫者 | 方法綁定、已檢查的工具/主題、TTL；SDK 會閘控每個新的輸入請求/建置通過；五項測試通過 | 現代 STDIO 探索及 | 通過 `tools/list` C |
| 短暫且有時限的資料保護、呼叫者# | 方法/工具/主題綁定；明確的功能例外/建置：零警告 | 錯誤；五項測試通過/現代 STDIO 探索及 | 通過 `tools/list` 測試範圍包括原始 |

和 `input_required` 結果、缺少 `complete` 僅 URL 的/表單功能、重新提示時的功能檢查、接受
拒絕/取消、無效的/風格、缺少答案、已修改的狀態、過期、不同呼叫者
主題，以及/唯讀預覽的安全重播。實際 SDK 客戶端會透過
STDIO 和 HTTP 進行測試，包括拒絕
取消/無法識別的輸入。記錄的 HTTP/流量證明重試 ID 是新的、狀態回傳完全相同、引數不變，並包含
、表單功能、中繼資料及路由標頭。
`inputResponses`Inspector 執行只確認探索，
並非 **互動式完成。** Python 和 C

會在每次工具呼叫時拒絕缺少表單功能的情況。TypeScript# 會閘控新的輸入請求；已有答案後收到完整結果，
毋須再次檢查輸入功能。沒有任何語言會將狀態完整性視為
一次性使用限制。TypeScript 權杖經簽署，但沒有加密。所有金鑰
都只存在於進程本機；沒有聲稱測試過正式環境身分識別、持久 nonce 儲存區、分散式
金鑰服務或外部提供者。
剩餘差距及驗證界線

### 已提供 P1 實作及主要語言一致性。Python 精確

- 相依項目執行仍受本機環境阻礙，並非 SDK 差距；
  其後，兩個新 Python 範例的精確版本鎖定 Linux CI 均通過。
  第 2 層的 Linux CI 另行安裝 mcp 2.3.0，並通過 47 項共用測試
  執行 47383895934
  ([但這並非新範例或 httpx2 2.17.0 的證據。](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  P2 訂閱、Tasks、OpenTelemetry 傳播、進階 JSON Schema
- 練習、快取命中隔離，以及更多 Apps
  驗證語言一致性/均延後處理。現有的 TypeScript Apps
  CIMD 範例不會重複建立。/Java 2.2 現代客戶端擴充功能的限制仍是另行確認的
  發行說明差距；沒有推斷新的 SDK 不支援項目。
  兩個範例系列均已加入現有範例 CI 機制。共用
- 驅動程式的變更會選取全部六個範例；課程專屬測試則會選取
  相應的三種語言版本。選取器測試套件通過 53 項測試。
  所有八份新 README 均通過 markdownlint-cli2 0.24.2；停用了 MD013，
- 因為此存放庫沒有硬性行長限制。相依項目的
  文件不在檢查範圍內。
  `node_modules` 英文本機目標及標題片段會與外部 URL 及已產生譯文分開檢查。已暫存來源的審核檢查了
- 185 個英文檔案及 1,748 個本機連結：沒有缺失目標，也沒有錯誤
  片段；沒有擷取 1,087 個外部連結。外部 HTTP 可用性及
  已產生譯文修正仍然
  未經驗證
  ；第 2 層的清理 **阻礙仍然適用。沒有聲稱整個存放庫的失效連結為零。** 重複執行的追蹤檔案模式審核仍會找到歷史說明、
  負面測試、現有相容性內容及已產生譯文。
- 新伺服器不會實作已移除的操作；共用驅動程式中的不存在斷言是刻意設置。
  不會抹除歷史清單來
  製造字面上的零匹配結果。
  安全性後續跟進
  未結問題分流沒有發現任何一般未結問題報告安全缺陷。

### Dependabot 警示 1599

1601 指出
Python/model-client 和 scoped-auth 解決方案中存在問題。另一個獨立提交將兩者版本鎖定至 1.2.2， `python-dotenv==1.2.1` 這是修正
GHSA-mf9w-mj56-hr94
CVE-2026-28684
[的首個已修補版本。 / 六項專項 model-client](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
auth 測試均通過，並將警告視為錯誤。/這些範例會載入 dotenv 檔案；未發現使用該公告中受影響的改寫 API，
因此沒有聲稱範例可受其攻擊。
GitHub 即時檢查顯示 1599

1601 仍維持未結狀態，直至此修正合併至預設/分支並重新掃描。警示 1602
1603 在第 14 課的移除內容合併至 main 後，現已修正；1310 亦已修正。沒有手動關閉任何警示。/最後一次 npm 還原亦揭示兩個新的 TypeScript 鎖定檔中有兩項傳遞相依項目
安全公告：

兩者均有嚴重級別 `cross-spawn` GHSA-ghv9-86vm-4v8m
以及高級別
[GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
兩者均影響解析出的 7.0.6，並已在 7.1.0 修補。範例客戶端 [會啟動已修正的可執行檔，而非接受任意指令；這項](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
相依項目發現並不代表已證明範例可遭利用。
設定的 npm 鏡像沒有 7.1.0，而直接連接 npm registry 的 TLS 亦失敗。
遵循現有的 lesson-3.05 慣例，兩個新資訊清單現已覆寫

為上游 7.1.0 發行封存檔，並固定至不可變更的提交
。已透過 GitHub 核對附註發行標籤
`cross-spawn` ；該標籤並未經 GPG 驗證。npm 產生了鎖定項目和
`515dc55a97592a3d96745b8ed47d084baff00f1f`SHA-512 完整性值，而
亦驗證了封存檔。
每個範例只回報 7.1.0。兩個建置及全部十項 TypeScript 測試 `npm ci` 再次通過。MCP SDK 版本鎖定維持不變。 `npm ls cross-spawn`
其後一次
在設定的審核代理伺服器上以 HTTP 429 失敗。第二個範例的重複審核在遭遇該速率

限制後並未嘗試。因此，最新一次完整 npm audit 的狀態為 `npm audit --json` 未經驗證
，並非聲稱漏洞數目為零
；已透過 GitHub 獨立核實這兩項具體安全公告的版本範圍及上游修補版本。 **功能 PR 開啟後的 CI 證據**, 執行 47389520063
在獨立的 cross-spawn 後續修正之前，以該修訂版本成功完成。六個新範例工作全部通過。
Python 無狀態工作

### 已安裝

[並通過](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
五項測試，用時 5.978 秒；MRTR 工作 `271314b463f09e460101b68ab10130c1373491f5`,
安裝了相同的精確版本鎖定，並
在 9.536 秒內通過五項測試。這確認了這些 `145239511138` 未變更的 Python 來源可按精確版本鎖定執行，同時沒有掩飾本機鏡像的限制。 `httpx2==2.17.0` 共用 Python 工作
安裝 dotenv 1.2.2，並通過 47 項測試。 `145239511018` 其後僅變更相依項目的 TypeScript 更新已在本機重新建置及測試；
此較早的 CI 執行結果不能作為最終鎖定檔的證據。
用於第 3 層重新產生的英文來源
第 3 層重新產生的英文來源 `145239515462` 第 3 層重新產生的英文來源
第 3 層重新產生的英文來源
第 3 層重新產生的英文來源

### 用於第 3 層重新產生的英文來源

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

工作報告及程式碼/設定/測試檔案毋須翻譯。
移除層已透過 PR 1353 合併；功能 PR 以 main 為目標
毋須 rebase，也不要再次包含這些刪除項目。

## PR 拆分及翻譯重新生成

1. `chore(samples): migrate to MCP spec 2026-07-28`：這份清單、尚餘的
   遷移、相依測試/文件，以及實際驗證證據。
2. `chore(content): remove samples invalid under MCP 2026-07-28`：已批准範圍內的
   移除項目、替代說明、連結及測試套件登記；列明原因。
3. `feat(samples): add MCP 2026-07-28 samples`：先處理 P1 範例，每個
   新範例各用一個提交，確保各語言都可執行且功能對等，然後只在有支援且已驗證的情況下處理 P2。

每個 PR 必須包含相關表格、實際版本變更 (包括
若固定版本已相符則填「無」)、執行證據、未解決的差距，以及
需要重新生成翻譯的確切英文檔案。
後續 PR 依賴前一層；在
移除層經審核前，不要提交新內容。不要自動合併任何 PR。

第 1 層的實際英文來源清單位於
[第 1 層成果](#english-files-needing-translation-regeneration)；第 2 層的
清單位於 [第 2 層成果](#english-sources-for-layer-2-regeneration).
第 3 層必須新增自己的 `git diff --name-only` 清單。相應生成的
語言包括： ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW。

此快照之前的英文遷移檔案亦可能需要重新生成翻譯：
2,896 個相應譯文仍包含協定術語。這個數字
只是清單中的提示，並不代表所有這些譯文都有錯。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->