# MCP 2026-07-28 遷移清單

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**清單日期:** 2026-12-04.
**基準:** `752147d06c4577ba597d187625e29159ffa7b783`.
**狀態:** 清單涵蓋第 1 層遷移、第 2 層移除及第 3 層範例結果；
並非整個儲存庫已完成的證明。
第 1 層 (遷移) 結果記錄於
[第 1 層結果](#layer-1-outcomes-migration-pr)。實際刪除項目記錄於
的 [移除紀錄](#removal-ledger) 及
[第 2 層結果](#layer-2-outcomes-removal-pr)。新增的可執行範例及
仍待處理的差距記錄於 [第 3 層結果](#layer-3-outcomes-feature-pr).

## 範圍與方法

在編輯任何儲存庫檔案前，已列出全部 13,887 個已追蹤路徑。
已搜尋文字檔案（包括每個已追蹤的翻譯），查找所要求的
版本、生命週期、Roots、Sampling、Logging、傳輸、Tasks 及進度
相關模式。依賴項清單則獨立於關鍵字命中結果進行盤點。
盤點找到 77 個清單檔、160 個英文課程/範例 README 或模組
Markdown 項目、156 個符合新舊協定用語的英文檔案，以及
55 個語言目錄中 2,896 個符合條件的翻譯檔案。
這些是檔案數目，並非有問題的範例數目。

搜尋亦涵蓋 `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`、工作階段儲存區、
黏性路由、 `roots/list`, `list_roots`, `listRoots`、roots 回呼/變更
通知、 `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`、資源訂閱、 `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`及用戶端至伺服器的進度。
擴展檔案集合亦包括筆記本、指令碼、清單檔及鎖定檔。

大多數範例已在較早的變更中移植。出現相符字詞並不
代表使用舊版線路行為。例如，負面測試會斷言某個已移除的
標頭不存在；Apps 課程有一個普通工具名為 `ping`；而 Java
使用 `initialize` 作為金鑰產生器。以上均不是協定 keep-alive。

## 權威資料來源及與請求的差異

分類範例前請先閱讀：

- [最終變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [已棄用功能登記冊](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [候選版本網誌](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDK 棄用項目](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [現有遷移課程](../01-CoreConcepts/mcp-2026-07-28.md)
- [最終版本規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [最終 MRTR 規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks 擴展](https://modelcontextprotocol.io/extensions/tasks)

| 所要求的功能組別 | 已核實狀態及實作後果 |
| --- | --- |
| 握手、協定工作階段標頭、協定 keep-alive | 已從現代核心移除；保留負面測試及有意的相容性文件，不保留為目前建議用法。 |
| Roots、Sampling、Logging 功能 | 已棄用，尚未移除；最早可移除時間為 2027-07-28 或之後的修訂版。新範例中不要加入這些功能。 |
| Sampling 替代方案 | 規範性登記冊建議直接使用供應商 API。MRTR 會改變仍已棄用的 Sampling 負載的傳送方式；並不會令 Sampling 成為目前有效且未棄用的功能。請優先採用現有的直接供應商範例。 |
| Elicitation | 使用 MRTR。最終 `inputRequests` 值包含 `method` 及 `params`；不要照搬 RC 網誌中已過時的 `type`/`schema` 格式。 |
| Roots 替代方案 | 使用明確的工具引數、資源 URI 或伺服器設定。嵌入式 Roots 請求屬相容性支援，並非首選的新設計。 |
| 請求中繼資料 | 協定版本及用戶端功能為必需項目；用戶端識別資料屬 SHOULD，而非 MUST。這些範例會傳送識別資料，但該資料並非驗證機制。 |
| 探索及 HTTP 路由 | 實作探索；在 HTTP 標頭中對應方法及協定版本。 `Mcp-Name` 適用於指定操作，而非不加區分地套用至每個 RPC。 |
| 結果及快取提示 | 一般核心結果使用 `complete`；MRTR 使用 `input_required`。可快取的已完成探索/清單/讀取結果需要 `ttlMs` 及 `cacheScope`；並非每個結果都可快取。 |
| Tasks | 此擴展引入 `resultType: "task"`。應保留此項，而非強制每個回應都使用 `complete`。使用 get/update/cancel；已移除的 list/結果操作並非替代方案。 |
| 通知及串流 | 使用已選擇啟用、透過 POST 回應傳送的變更訂閱。進度方向為伺服器至用戶端，並限定於請求範圍內。沒有獨立 GET 或事件重播/續傳功能。 |
| 記錄 | 優先使用語言的 stderr 記錄及 OpenTelemetry。每個請求的協定記錄仍屬已棄用的相容性行為，不應作為新的可觀測性範例。 |
| 授權及結構描述 | 兌換代碼前驗證已提供的簽發者；將憑證綁定至簽發者；優先採用 CIMD/預先註冊，而非 DCR。使用真正支援 JSON Schema 2020-12 的功能，包括本機參照及有界驗證。 |
| 字面上的零命中審核 | 與保留翻譯、必要的歷史遷移報告/說明、負面測試及有效的嵌入式相容性負載並不相容。請報告原始命中結果並分類每項例外；不要刪除有用的測試，亦不要改寫歷史以製造零命中。 |

已棄用登記冊聲稱沒有功能遭到移除 *根據
生命週期政策* 並不會否定變更記錄中的破壞性移除。
應以最終規格為準，而非沿用歷史上的候選版本網誌。

## SDK 支援

已查閱版本說明，而非單憑主要
版本推斷協定支援。支援下限與儲存庫已測試的/鎖定目標是兩回事。
保留 [AGENTS.md](../AGENTS.md)要求的現有目標，而非
將已遷移的範例降級至首個支援版本。
不會只因缺少本機編譯器或套件鏡像，就將範例標記為 LEGACY。

| SDK | 根據版本證據確認的首個穩定支援版本 | 現有儲存庫目標 | 注意事項 |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | 使用 `MCPServer` 及現代 `Client`；檢查實際探索流量。 |
| TypeScript/JavaScript 模組化 SDK | [2.0.0 核心](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) 及相應的模組化套件 | 2.4.0；Node 配接器 2.1.2 | 舊版整合式/舊版配接器並非目標。各套件的配接器版本互不相同。 |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0、net10.0 | 確認探索/每個請求的協商，而不只是套件參照。 |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | 使用 `io.modelcontextprotocol.modern`。版本說明明確指出，現代用戶端擴展尚未獲支援。 |
| Spring AI | [已核實支援版本 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | 明確的 `MODERN` 已出現在伺服器設定中。尚未獨立確認最早支援版本。 |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` 單獨使用仍會選擇舊版生命週期；請明確使用探索生命週期。 |
| Inspector | [2.17.0 目前穩定版本](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | 此版本包含安全修正。不要改用較舊鏡像的預設版本。 |

## 範例盤點及決策

含有大括號的路徑表示同級資料夾，並非其他未檢查的專案。
`ok` 表示靜態盤點中未發現目前仍在使用的禁用功能；執行
仍然 <strong>尚未驗證</strong> 直至下文記錄為止。SDK 版本受支援，並不代表
每個可選擴展均已實作。共用測試清單沿用其所屬範例的 SDK；僅使用雲端 SDK 的範例並非 MCP 伺服器 SDK。
。

| 檔案/資料夾 | 課程 | 語言/SDK | 使用的功能 | 狀態 (已移除/已棄用/正常) | SDK 是否支援 2026-07-28？ (是/否 + 版本) | 決策 (遷移 / 移除 / 舊版 / 保留) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | 安全性 | TypeScript 模組化 SDK | 現代 HTTP、CIMD、簽發者檢查、明確的 DCR 相容性 | 正常 | 是，2.4.0 | 保留 |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | 首個伺服器 | C#、Spring AI、Python、Rust、TypeScript | 探索、工具、stdio/HTTP、中繼資料 | 正常 | 是，2.4.0 / 2.1.0，Java 使用 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | 保留 |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | 用戶端 | C#、Java、Python、Rust、TypeScript | 現代探索及計算機呼叫 | 正常 | 是，2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | 保留 |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | 用戶端清單 | C#、Java、Python、TypeScript | 測試套件涵蓋的現代用戶端範例 | 正常 | 是，所屬測試套件已鎖定版本 | 保留 |
| `03-GettingStarted/02-client/client_example_rust.rs` | 孤立的用戶端清單 | Rust | 舊版 `serve()` 及不存在的同級計算機路徑 | 已移除 | 是，rmcp 3.12.1 支援替代方案 | 移除：已於第 2 層完成；與可執行的 Rust 解決方案重複 |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | 模型用戶端 | C#、Java、Python、Rust、TypeScript | 直接供應商整合及工具分派 | 正常 | 是，所屬清單使用目前目標 | 保留 |
| `03-GettingStarted/04-vscode/solution` | VS Code | 主機設定 | 啟動本機計算機 | 正常 | 是，參照現代伺服器；主機支援另行處理 | 保留 |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#、Python | 現代本機傳輸 | 正常 | 是，2.4.0 / 2.3.0 | 保留 |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | 目前的模組化伺服器，但套件說明已過時 | 正常 | 是，2.4.0 | 遷移：修正規格標籤並驗證可執行檔。 **已於第 1 層完成:** `package.json` 說明現已寫明 2026-07-28；已驗證建置、原始 stdio 線路及 Inspector 2.17.0 (查看結果) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#、Python | 請求範圍內的進度及無狀態呼叫 | 正常 | 是，2.4.0 / 2.3.0 | 保留 |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | 現代用戶端、MODERN 伺服器、進度 | 正常 | 是，2.2.0 / Spring AI 2.1.0 | 保留 |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | 明確探索、無狀態 HTTP | 正常 | 是，3.12.1 | 保留 |
| `03-GettingStarted/07-aitk/solution` | 工具包作業 | Python 清單 | 計算機平方根工具 | 正常 | 是，參照 Python 2.3.0 解決方案 | 保留 |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | 進階伺服器 | Python/TypeScript | 結構描述及低階工具處理常式 | 正常 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | 本機 bearer 驗證 | Python/TypeScript | 受保護的現代端點 | 正常 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT 實驗 | JWT 程式庫，不含 MCP SDK | 權杖驗證練習 | 正常 | 是，透過配套的現代驗證範例；沒有獨立的 MCP 依賴項 | 保留 |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | 具範圍限制的驗證 | Python/TypeScript | JWT 存取權杖及現代工具 | 正常 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/14-sampling/code/python` | 由用戶端持有的模型請求 | Python | MRTR 嵌入已棄用的 Sampling、供應商回呼、直接 LLM 比較 | 已棄用 | 是，2.3.0；不屬於 SDK 不受支援的例外 | 移除：已於第 2 層完成；已連結直接供應商及 Elicitation 替代方案 |
| `03-GettingStarted/14-sampling/solution/python` | 產品描述作業 | Python | 透過 MRTR 傳送相同的已棄用 Sampling payload | 已棄用 | 是，2.3.0 | 移除：已在第 2 層完成；有用的學習重點已保留在替代說明中 |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript；ext-apps | UI 資源、沙盒化主機、應用程式工具呼叫 | 正常 | 是，core 2.4.0；ext-apps 2.0.4 | 保留；區分應用程式工具名稱與已移除的 core RPC |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps 啟動器 | npm 包裝程式 | 啟動子專案 | 正常 | 透過子項目 manifest 支援 | 保留 |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider SDK | 探索外部服務中的 Toolbox | 正常 | 是，MCP 2.3.0；未核實線上服務 | 保留 |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | 計算器 | 全部六種主要語言 | 工具、探索、現代傳輸方式 | 正常 | 是，使用目前目標版本的固定版本 | 保留 |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | 共用檢查 | C#、Node、Python | 正向的現代行為，以及對已移除方法的負向斷言 | 正常 | 是，使用所屬範例的固定版本 | 只遷移與變更內容有關的測試/已移除的範例；保留負向斷言 |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | 實際部署 | C#/Aspire | 現代 HTTP 和服務預設設定 | 正常 | 是，MCP 2.4.0；基礎架構專案沒有 MCP 相依性 | 保留 |
| `04-PracticalImplementation/samples/java/containerapp` | 內容安全 | Java/LangChain4j | 現代工具呼叫和外部安全服務 provider | 正常 | 是，已設定現代用戶端；provider 需要憑證 | 保留 |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | 實用伺服器 | JavaScript、TypeScript、Python | 現代工具/資源/提示 | 正常 | 是，2.4.0 / 2.3.0 | 保留 |
| `04-PracticalImplementation/pagination` | 分頁 | Python | 有界清單和游標 | 正常 | 是，共用 Python 2.3.0 測試套件 | 保留 |
| `05-AdvancedTopics/samples` 及根目錄 requirements | 共用進階測試套件 | Python | 明確控制代碼、MRTR elicitation、進度、直接 provider、佇列傳輸 | 正常 | 是，2.3.0 | 保留；另外擴展語言涵蓋範圍 |
| `05-AdvancedTopics/mcp-root-contexts` | 明確內容 | Python 共用測試套件 | 明確引數/資源及已授權控制代碼，而非 Roots capability | 正常 | 是，2.3.0 | 保留：已是實用的替代方案 |
| `05-AdvancedTopics/mcp-sampling` | 直接 provider 生成 | Python 共用測試套件 | Provider Responses API，而非 protocol Sampling | 正常 | 是，2.3.0 | 保留：registry 建議的替代方案 |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | 受保護的現代伺服器 | 正常 | 是，2.2.0 / 2.1.0 | 保留 |
| `05-AdvancedTopics/web-search-mcp` | 網絡搜尋 | Python 共用測試套件 | 搜尋工具和直接 provider 呼叫 | 正常 | 是，2.3.0 | 保留 |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | 代理整合 | Python/notebook | 本機 MCP 橋接和雲端邊界 | 正常 | 是，共用固定版本 2.3.0；未核實線上服務 | 保留 |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | 託管代理 | Provider/代理 SDK | 外部 Toolbox 核准和工具搜尋 | 正常 | 沒有直接 MCP 伺服器 SDK；未核實外部協定 | 保留，並明確保留服務版本注意事項 |
| `06-CommunityContributions/samples/python` | CSV 貢獻 | Python | 現代工具和有界 CSV 輸入 | 正常 | 是，2.3.0 | 保留 |
| `07-LessonsfromEarlyAdoption/samples/python` | 早期採用情境 | Python | 現代工具和隔離 provider 的測試 | 正常 | 是，2.3.0 | 保留 |
| `08-BestPractices/samples/python` | 最佳實務 | Python | 工具驗證、有界行為、現代 metadata | 正常 | 是，2.3.0 | 保留 |
| `08-BestPractices/reliability-sidecars/python` | 可靠性 sidecar | Python，沒有 MCP 相依性 | 應用程式層級的重試和冪等性 | 正常 | 沒有 wire SDK；可配合現代伺服器使用 | 保留 |
| `09-CaseStudy/docs-mcp/solution/python` | 文件檢索 | Python | 現代文件工具和學習計劃 | 正常 | 是，2.3.0 | 保留 |
| `09-CaseStudy/docs-mcp/solution/scenario3` | 編輯器文件 | 主機設定 | VS Code 中的外部伺服器 | 正常 | 外部主機/未核實伺服器行為 | 保留 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` 及根目錄 pyproject | 工作流程實驗 | Python | 瀏覽器/天氣/GitHub 工具、探索、明確核准 | 正常 | 是，2.3.0 | 保留 |
| `11-MCPServerHandsOnLabs/solution` 及 requirements-test | 資料庫/RAG 實驗 | Python | 現代工具、MRTR、已棄用的 protocol logging 呼叫 | 已棄用 | 是，2.3.0 | 將日誌輸出遷移至 stderr，並更新相依檢查/文件。 **已在第 1 層完成:** `sales_summary` 透過 `logging`將日誌輸出至 stderr；wire 測試、五份實驗 README 及 `VALIDATION.md` 已更新 (請參閱結果) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` 英文課程文字 | 課程 | 文件和內嵌程式碼片段 | 目前說明及歷史/棄用參考 | 正常 | 將所屬 SDK 表套用至程式碼片段 | 遷移剩餘建議/僅限導覽；保留準確的警告 |
| `01-CoreConcepts/mcp-2026-07-28.md` | 變更內容 | 歷史比較 | 刻意保留的前後/wire 範例 | 正常 | 不是可執行的舊版範例 | 保留；絕不刪除 |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | 歷史證據 | 文件 | 較早的修訂版本和記錄的限制 | 正常 | 不可執行的範例 | 保留歷史；補充目前結果 |
| `translations/**`, `translated_images/**` | 產生的課程內容 | 產生的副本 | 較舊的 protocol 參考資料，包括已移除的英文課程 | 已棄用/已移除的參考資料 | 不要根據翻譯後的文字推斷 SDK 支援情況 | 保持原樣；從受影響的英文來源重新產生 |

此初始清單中沒有已確認不受 SDK 支援的 LEGACY 範例。
不要因為在此電腦上執行失敗，就為具備現代功能的 SDK 加上錯誤的舊版橫幅
功能支援缺口應列在缺口表中。

## 移除記錄

第 2 層會從第 1 層基礎版本刪除以下檔案。以下路徑是
歷史記錄，並非指向已不存在檔案的連結。受保護的
「變更內容」課程和產生的翻譯均保持不變。

| 實際移除或保留的範圍 | 原因 | 替代內容 |
| --- | --- | --- |
| 刪除 `03-GettingStarted/02-client/client_example_rust.rs` | 舊版生命週期；與可執行的現代 Rust 用戶端重複，且沒有獨立 manifest/測試項目；參照了不存在的同層伺服器 | [現代 Rust 解決方案](../03-GettingStarted/02-client/solution/rust/README.md)；用戶端課程保留該連結，並新增替代說明 |
| 刪除 `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR 傳輸方式是現代的，但 Sampling 仍已棄用；直接 provider 比較與現有的生成教學重複 | [直接 provider 模型用戶端](../03-GettingStarted/03-llm-client/README.md), [直接生成](../05-AdvancedTopics/mcp-sampling/README.md)，以及 [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| 刪除 `03-GettingStarted/14-sampling/solution/README.md` 及 `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | 產品作業重複使用相同的已棄用功能，並依賴已刪除的 provider 輔助程式 | [課程替代說明](../03-GettingStarted/14-sampling/README.md)；不保留重複作業或失效的未來範例連結 |
| 從中移除教學章節和程式碼片段 `03-GettingStarted/14-sampling/README.md` | 舊文字錯誤地將 MRTR 描述為令 Sampling 成為現行功能 | 在現有路徑提供簡短替代說明，並連結至直接 provider、/現行 elicitation 和規範性棄用/變更記錄連結 |
| 刪除 `03-GettingStarted/tests/python/test_sampling.py`；只替換與功能無關的保護檢查 | 範例專屬目錄/provider 檢查已不再有其所屬範例；刪除無關的延續保護會令涵蓋範圍倒退 | [僅供測試的 elicitation fixture](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR 回歸測試](../../../03-GettingStarted/tests/python/test_mrtr.py)，以及現有的 [直接 provider 測試](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` 保留已驗證主體的綁定 |
| 獨立 Roots/Module 05 中的 Sampling 課程資料夾名稱 | 不是移除候選項目：內容已教授明確內容/直接 API | 保留現有替代方案，並釐清棄用說明 |
| 名為 `ping` | 的 Apps 應用程式工具並非已移除的 core RPC；一般 `tools/call` 名稱由應用程式自行定義 | 保留 Apps 功能；只有在需要避免混淆時才釐清或重新命名 |

總共移除了 15 個檔案：Rust 清單、13 個第 14 課程程式碼/文件
檔案，以及 Sampling 測試檔案。課程路徑仍保留簡短說明。
SDK 版本沒有變更；移除兩份過時 manifest 不構成版本升級。

已修正指向此處的導覽連結，包括根目錄 `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`、用戶端和進階伺服器課程、Apps
導覽、共用 Python 測試文件，以及目前的 `changelog.md`
項目。歷史變更記錄/稽核路徑中的提及仍作為歷史記錄保留，而非現行
連結或指示。 `.github/samples.json` 不再註冊任何已刪除的範例；
文件程式碼片段檢查不再要求替代說明中出現 Python 程式碼圍欄
，而 CI 選擇回歸測試會拒絕已退役的根目錄。

延續完整性、到期時間、請求/呼叫者綁定，以及相同請求的重播
仍透過真實 SDK elicitation 涵蓋。僅供測試的 fixture 並非
新的缺口範例、生產核准系統，亦非第 3 層的替代方案。

## 課程地圖

語言欄指可執行的原始碼或示範程式碼片段，而非翻譯。
Module 03 通常支援 Python、TypeScript、C#、Java 和 Rust；其中 JavaScript
計算器也是正式示例。Module 05 主要使用 Python，另有 Java
OAuth 和 Python/C# 託管代理。以下語言未列出並不代表 SDK 不受支援。

| Module/課程 | 概念 | 語言或形式 |
| --- | --- | --- |
| 00 導言；詞彙表 | 主機、用戶端、伺服器、術語 | 概念性 |
| 01 核心概念；變更內容 | 工具/資源/提示、metadata、探索、歷史差異 | Python、JavaScript、C#、Java 程式碼片段；遷移圖 |
| 02 安全性；安全控制；最佳實務和速查頁面 | 授權邊界、提示注入、信任、範圍 | 概念、TypeScript CIMD 範例 |
| 02 Azure Content Safety 和實作指南 | Provider 安全邊界 | 連結至實用範例的概念 |
| 03.01 第一個伺服器 | 工具和傳輸方式 | Python、TypeScript、C#、Java、Rust |
| 03.02 用戶端 | 探索、工具清單/呼叫 | Python、TypeScript、C#、Java、Rust |
| 03.03 LLM 用戶端 | 由用戶端直接整合 provider | Python、TypeScript、C#、Java、Rust |
| 03.04 VS Code | 主機設定 | JSON 和可執行伺服器連結 |
| 03.05 Stdio | 本機程序傳輸、stderr 規範 | Python、TypeScript、C# |
| 03.06 HTTP 串流 | 無狀態 HTTP、請求範圍的進度 | Python、C#、Java、Rust |
| 03.07 Toolkit | 主機/模型實驗 | Python 作業和主機指南 |
| 03.08 測試 | Wire 斷言和 provider 模擬物件 | 共用 Python、Node、C#、Java、Rust 測試套件 |
| 03.09 部署 | 無狀態部署和授權 | 概念性 |
| 03.10 進階 | 低階工具和驗證 | Python、TypeScript |
| 03.11 簡易驗證 | Bearer/JWT 存取 token、範圍 | Python、TypeScript |
| 03.12 主機 | 主機專屬設定 | JSON 和指南 |
| 03.13 Inspector | 工具探索、執行、除錯 | Inspector 指令 |
| 03.14 Sampling 替代說明 | 直接 provider 和 elicitation 參考資料；第 2 層已移除棄用的教學 | 僅供參考；沒有可執行的 Sampling 示範 |
| 03.15 Apps | UI 資源、工具、沙盒化主機 | 僅 TypeScript |
| 03.16 Foundry Toolbox | 外部 Toolbox 工具 | Python；需要雲端 |
| 03.17 無狀態核心 | 探索、metadata、明確控制代碼、循環 listener、私有快取提示 | Python、TypeScript、C# |
| 03.18 多次往返輸入 | Elicitation、使用者決策、受保護狀態、重試 ID、重播限制 | Python、TypeScript、C# |
| 03 計算器 | 工具實作、錯誤、現代 wire 檢查 | Python、TypeScript、JavaScript、C#、Java、Rust |
| 04 實用實作；分頁 | 工具/資源/提示、內容安全、部署、分頁 | Python、TypeScript、JavaScript、C#、Java；Python 中的分頁 |
| 05.01 整合 | Provider 邊界 | 共用 Python |
| 05.02 多模態 | 具型別的圖像/音訊/文字內容 | 共用 Python |
| 05.03 OAuth | 受 OAuth 保護的現代 MCP | Java/Spring AI |
| 05.04 明確內容 | 允許清單中的引數、資源 URI、會過期的控制代碼 | 共用 Python |
| 05.05 路由 | 應用程式路由；標頭指南 | 共用 Python；沒有可執行的標頭閘道 |
| 05.06 直接生成 | 直接 provider API、預算、故障處理 | 共用 Python |
| 05.07 擴展 | 複本與應用程式狀態 | 概念性；沒有可執行的輪流分配範例 |
| 05.08 安全性 | 逐項操作授權 | Python 連結及指引 |
| 05.09 網頁搜尋 | 由供應商支援的工具 | Python |
| 05.10 即時串流 | 有界進度/取消 | 共用 Python；沒有可執行的訂閱範例 |
| 05.11 即時搜尋 | 具上下文感知的查詢 | 共用 Python |
| 05.12 Entra | 身分識別與授權 | 指引；雲端邊界 |
| 05.13 Foundry 代理整合 | MCP 橋接與供應商隔離 | Python/notebook |
| 05.14 上下文工程 | 上下文預算與檢索 | 共用 Python |
| 05.15 自訂傳輸 | 承載實際 MCP 訊息的程序內佇列 | Python |
| 05.16 協定功能 | 探索、MRTR 引導、進度、快取提示 | 共用 Python |
| 05.17 對抗式代理 | 共用工具、對立的推理角色 | 共用 Python |
| 05.18 託管代理 | 工具箱探索、核准、工具搜尋 | Python、C#；需要雲端 |
| 06 社群 | 貢獻設計與有界 CSV 工具 | Python |
| 07 早期採用；Microsoft 伺服器 | 情境權衡與主機/服務邊界 | Python 情境與概念性指引 |
| 08 最佳實務；可靠性附加元件 | 驗證、重試、冪等性、取消 | Python |
| 09 個案研究索引 | 生產模式與注意事項 | 概念性 |
| 09 Azure DevOps/YouTube | 外部自動化與寫入核准 | 概念性/外部 |
| 09 API Management | API 至工具閘道 | 外部/雲端指引 |
| 09 Docs MCP，情境 1–3 | 檢索、學習計劃、編輯器整合 | Python 與主機設定 |
| 09 Publora | 遠端發佈與授權 | 外部服務指引 |
| 09 旅遊代理 | 代理協調 | 外部範例指引 |
| 10 實驗 1 | 模型與主機 | 工具組態設定 |
| 10 實驗 2 | 瀏覽器工具與模型用戶端 | Python |
| 10 實驗 3 | 天氣伺服器與 Inspector | Python |
| 10 實驗 4 | 已授權 GitHub/VS Code 自動化 | Python |
| 11.00 簡介 | 資料庫整合 | Python 共用零售方案 |
| 11.01 架構 | 儲存庫/供應商邊界 | Python 共用零售方案 |
| 11.02 安全性 | 商店授權與租戶隔離 | Python 共用零售方案 |
| 11.03 設定 | 相依項目與本機服務 | Python、SQL、容器 |
| 11.04 資料庫 | 結構描述、資料列安全性、向量 | SQL |
| 11.05 MCP 伺服器 | 現代生命週期與 MRTR | Python |
| 11.06 工具 | 有界零售查詢 | Python |
| 11.07 語意搜尋 | 嵌入邊界與檢索 | Python、PostgreSQL/pgvector |
| 11.08 測試 | 協定與資料庫整合 | Python |
| 11.09 VS Code | 本機主機設定 | JSON |
| 11.10 部署 | 受保護的遠端邊界 | 指引；本機範例使用 stdio |
| 11.11 監控 | 應用程式記錄與指標 | Python；協定記錄需要遷移 |
| 11.12 最佳實務 | 授權、故障處理、操作 | Python 共用方案 |
| 12 工具；12.01 Copilot 應用程式 | 主機設定與工具核准 | 設定與指引 |

## 差距分析

P1 為核心伺服器/用戶端正確性，以及取代已移除的教學內容。
P2 為可選擴充功能、營運深度及額外語言一致性。
P3 為補充教學內容。建議路徑在實際存在前並非連結。
對整個儲存庫進行原始碼搜尋，未找到明確可執行的 `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`或 JSON Schema `2020-12` 練習。
SDK 隱含支援不等同於課程實際演練該功能。

| 概念 | 目前是否涵蓋？ (位置) | 差距 | 建議範例 | 目標模組 | 語言 | 優先次序 (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| 無狀態請求與明確控制代碼 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，於第 3 層新增 | 三種語言均已補足；分散式持久性不在範圍內 | 共用應用程式儲存區、明確購物籃控制代碼、兩個監聽器、不需親和性 | 03 | Python、TypeScript、C# | P1 |
| 探索與版本選擇 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，於第 3 層新增 | 三種語言均已補足；已在 CI 中驗證精確的 Python 固定版本 | 實際 STDIO 探索、不支援的開啟版本錯誤、HTTP 復原、僅限現代版的 SDK 用戶端 | 03 | Python、TypeScript、C# | P1 |
| MRTR 引導 | [03.18](../03-GettingStarted/18-multi-round-trip/README.md)，於第 3 層新增 | 三種語言均已補足；已在 CI 中驗證精確的 Python 固定版本 | 非敏感的使用者輸入、接受/拒絕/取消、受保護狀態、精確回應與全新 ID | 03 | Python、TypeScript、C# | P1 |
| Roots 替代方案 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，於第 3 層新增 | 三種語言均已補足 | 將允許清單中的文件索引鍵作為一般引數；不使用任意路徑或 Roots 功能 | 03 | Python、TypeScript、C# | P1 |
| Sampling 替代方案 | 03.03 中的直接供應商用戶端；05.06 中的生成； [替代說明](../03-GettingStarted/14-sampling/README.md) | 透過重用及新增跨語言使用者輸入/上下文連結已補足 | 不重複製作 Sampling 負載範例；MRTR 不會使 Sampling 解除棄用 | 03 與 05 | 現有的 Python、TypeScript、C#、Java、Rust 用戶端 | P1 |
| 變更訂閱 | 協定串流課程中的文字說明/串流課程 | 沒有可執行的選擇加入串流、確認、通知標記、斷線清理 | `mcp-subscriptions` | 05 | Python、TypeScript、C# 完成原始碼驗證後 | P2 |
| Tasks 擴充功能 | 核心概念與遷移課程文字說明 | 沒有可執行的持久性工作/取得/更新/取消生命週期 | `mcp-tasks` 並明確協商擴充功能及處理終止錯誤 | 05 | Python、TypeScript、C# 完成原始碼驗證後；已確認 Java 2.2 現代用戶端存在擴充功能缺口 | P2 |
| MCP Apps | 可執行的 TypeScript 伺服器/03.15 中的主機 | Python/C# 一致性及主機矩陣 | 擴充現有課程，而非再複製一份 TypeScript 範例 | 03.15 | Python、C# 僅在驗證擴充功能 SDK API 後 | P2 |
| 快取範圍與路由標頭 | [03.17](../03-GettingStarted/17-stateless-core/README.md) 閘道與線路檢查 | 標頭一致性/已涵蓋 private 零 TTL 提示；快取命中隔離仍延後處理 | 不實作快取，也不聲稱已測試快取重用 | 03/05 | Python、TypeScript、C# | P2 |
| OpenTelemetry 與 stderr | stderr 記錄器與監控文字說明 | 沒有追蹤上下文傳播練習；零售方案仍會輸出已棄用的協定記錄 | `mcp-observability`，明確地 `_meta` 上下文加上 stderr 擷取 | 05 | Python、TypeScript、C# 完成原始碼驗證後 | P2 |
| 授權強化 | TypeScript CIMD 範例與簽發者測試 | 其他語言的一致性；不能假設已測試外部驗證服務 | 擴充現有授權課程，而非重複製作 | 02 | Python、C# 驗證授權 SDK 支援後 | P2 |
| 完整 JSON Schema 2020-12 | 一般產生的結構描述 | 沒有專門的 `$defs`/`$ref`/組合與非物件輸出示範 | `mcp-json-schema` 搭配僅限本機的參照解析及驗證界限 | 05 | Python、TypeScript、C# 完成原始碼驗證後 | P2 |
| 遷移前/遷移後 | 受保護的 01 變更說明課程 | 沒有可執行的遷移前後對照差異 | 在確認替代範例可行後，將附註的差異內容加入現有課程 | 01 | 先使用 Python；不要恢復舊版建議 | P3 |

## 驗證計劃與證據

**已完成盤點:** 完整掃描已追蹤檔案、SDK 清單、英文主題對照表、
官方規格比較，以及版本資訊支援檢查。
**第 1 層執行證據:** 已記錄於
[第 1 層成果](#layer-1-outcomes-migration-pr)。第 1 層未變更的範例
未重新執行，先前儲存庫測試聲明亦非最新
證據。

初步環境探索只找到 Windows Store Python 啟動器；PATH 上沒有
Node/npm/Java/Maven/Rust 指令，且 .NET 啟動器回報未安裝任何
SDK。Python 盤點嘗試未能啟動 Python 程序，並已停止；已完成的盤點改用 PowerShell
進行盤點/.NET。
在實際遇到缺少工具的問題後，嘗試隔離式佈建工具，不要
變更共用機器設定。不要將執行環境不可用歸咎於沙盒，也不要錯誤地將範例標記為 LEGACY。
LEGACY。

每個已變更的/新範例均記錄：精確的 SDK/執行環境、建置/測試指令、
結束代碼、協定/版本錯誤、請求中繼資料、 `resultType`、快取提示、
公開的功能，以及 Inspector 2.17.0 結果。若有棄用警告則判定失敗。
對原始 HTTP，驗證必要標頭並確認沒有協定工作階段狀態。
只在測試中模擬供應商邊界；另行報告即時供應商檢查。
清理所有為驗證而啟動的程序。

對英文版本與翻譯版本執行本機連結目標及片段驗證，
並將既有的翻譯失敗與回歸問題分開。不得手動修補翻譯檔案。
外部連結是否可用屬於獨立的網絡檢查；只檢查語法的 Markdown grep 並非連結檢查工具。
不得在任何類別仍未檢查或檢查失敗時聲稱沒有失效連結。
不要聲稱沒有失效連結。

## 第 1 層成果 (遷移 PR)

日期：2026-12-04。分支 `leestott-migrate-samples-mcp-2026-07-28`.

### 所作變更

| 路徑 | 變更 | 原因 |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` 記錄 `sales_summary row_count=<n>` 透過 Python `logging` (stderr) 而非 `ctx.session.send_log_message` | 協定 Logging 功能已於 2026-07-28 棄用；SDK 輔助程式在基準執行中引發了 `MCPDeprecationWarning` (4 個警告) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | 呼叫 `logging.basicConfig(level=logging.INFO)` 位於測試伺服器進入點 | 令 stderr 行在線路測試中可觀察 |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` 測試 fixture 擷取 stderr； `test_wire_mrtr_and_stderr_logging` 斷言沒有 `notifications/message` 即使有 `io.modelcontextprotocol/logLevel: info`，亦會斷言 stderr 行存在，並斷言重試不會傳送記錄通知 | 取代原本對收到協定記錄通知的斷言 |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | 課程文字現說明操作員記錄會寫入 stderr，且不會發出協定記錄通知； `08-Testing` 並顯示 `-W error` pytest 指令 | 確保英文課程與程式碼一致 |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | 已更新的列，加上「2026-12-04 重新驗證」小節 | 記錄差異及證據 |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` 標示為 2026-07-28 (實際為 2025-11-25) | 過時標籤；程式碼已使用 `serveStdio` 搭配 `legacy: "reject"` |
| `changelog.md` | 新增「2026 年 12 月 4 日」項目 | 重大變更的儲存庫慣例 |

### SDK 版本升級

沒有。所有清單均已符合 AGENTS.md 的目標固定版本 (Python `mcp`
2.3.0、TypeScript 2.4.0（Node adapter 2.1.2）、C# 2.4.0（net10.0）、Java SDK
2.2.0（Spring AI 2.1.0）、 `rmcp` 3.12.1、Inspector 2.17.0)。支援下限
已在上方 SDK 表格中另行報告，且未降級任何項目。

### 已驗證進入點 (靜態檢閱，不需變更)

| 範疇 | 證據 | 結果 |
| --- | --- | --- |
| TypeScript/JavaScript 用戶端 | `versionNegotiation` 固定至 2026-07-28 | 現代版；無需變更 |
| TypeScript/JavaScript stdio 伺服器 | `serveStdio(..., { legacy: "reject" })` | 現代版；無需變更 |
| TypeScript/JavaScript HTTP 伺服器 | `createMcpHandler` 逐請求傳輸 | 現代版；無需變更 |
| C# | 每個用戶端均設定 `McpClientOptions { ProtocolVersion = "2026-07-28" }`；HTTP 伺服器使用 `WithHttpTransport(o => o.Stateless = true)` | 現代版；無需變更 |
| Java | 每項匯入均為 `io.modelcontextprotocol.modern.*`；Spring AI 伺服器選用 `MODERN` | 現代版；無需變更 |
| Rust stdio 伺服器 (`01-first-server/solution/rust`, `samples/rust`) | 它們呼叫 `.serve(stdio())` 但將 `supported_protocol_versions()` 覆寫為 `[V_2026_07_28]` 僅限。於 rmcp 3.12.1 中 `serve_server_with_ct_inner` 回應 `server/discover`，接受第一個帶有完整內嵌 `_meta`的請求，並拒絕 `initialize` 因為 `negotiate_protocol_version` 找不到任何可透過交握完成協商的版本。盤點中有關 `serve()` 的注意事項適用於用戶端。 | 依原始碼檢閱判定為現代版； <strong>未經執行驗證</strong> (未佈建 Rust 工具鏈；未變更任何 Rust 檔案) |
| Python `docs_client.py` | 預設為 `PROTOCOL_VERSION` 搭配真正的 `send_discover`; `--legacy-server` 僅在明確指定外部端點時才啟用，會輸出 stderr 提示，且在內置示範中會被拒絕 | 刻意保留的相容性選項；沒有變更 |
| Python `ClientSession(*streams)` 在 `05-AdvancedTopics/samples/queue_transport.py` | 執行結果為 `python -W error`：探索清單列出 2026-07-28， `tools/list` 及 `tools/call` 均成功，結束代碼為 0 | 現代；沒有變更 |
| 孤立資料夾 `client_example_rust.rs`，lesson-14 Sampling 資料夾 | 未觸及 | 屬於移除層 |

### 驗證證據

主機執行環境已配置在隔離的工作階段資料夾中；沒有更改共用
環境。Python 3.13.17 (官方 NuGet 套件)，Node 26.14.0
(已根據官方 `SHASUMS256.txt`) 及 npm 11.21.3 驗證 SHA-256。

| 檢查項目 | 指令 (在指定目錄中) | 結果 |
| --- | --- | --- |
| 修正前的 Labs 基準 | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` 在 `11-MCPServerHandsOnLabs/solution` | 39 項通過、1 項略過、4 項 `MCPDeprecationWarning` 來自 `server.py:99` |
| 篩選器可捕捉舊程式碼 | 以舊版 `server.py` 還原後執行相同指令 | 4 項失敗 |
| 修正後的 Labs | 相同指令 | 39 項通過、1 項略過，沒有警告 (最後一次執行時間：2026-12-04 16:42 UTC) |
| Labs 安裝及編譯 (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | 沒有失效的需求；結束代碼為 0 |
| TypeScript stdio 建置 | `npm ci` 然後 `npm run build` 在 `03-GettingStarted/05-stdio-server/solution/typescript` | 結束代碼為 0 |
| TypeScript stdio 傳輸 | 透過 stdio 傳送原始 JSON-RPC | `server/discover` 傳回 `resultType: "complete"` 連同 `supportedVersions: ["2026-07-28"]`; `tools/list` 及 `tools/call` 均成功； `ping` 及 `initialize` 傳回 -32601；stdout 只有 JSON-RPC |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI， `--protocol-era modern`, `tools/list` 及 `tools/call` | 成功 |
| 佇列傳輸範例 | `python -W error queue_transport.py` 在 `05-AdvancedTopics/samples` | 結束代碼為 0 |
| Markdown lint | `markdownlint-cli2` 針對 7 個已變更的 Markdown 檔案，與基準版本比較 | 前後均有 351 項發現；沒有新增項目 (全是既有項目，主要為 MD013/MD022/舊有 `changelog.md` 項目中的 MD032) |
| 本機連結及錨點 | 針對 7 個已變更 Markdown 檔案執行的指令碼 | 已檢查 80 個本機連結，0 個缺失，0 個無效錨點 |

### 未驗證項目及阻礙

- **Labs 資料庫測試.** 其中一項測試略過，因為 `TEST_DATABASE_URL` 未設定。沒有可用的即時 PostgreSQL/或 pgvector。
- **本機 `httpx2` 版本鎖定.** `requirements-test.txt` 鎖定 2.17.0；唯一可連線的索引 (是過時的 Microsoft 套件代理伺服器) 最高只提供 2.16.2，並且 `files.pythonhosted.org` 此主機的 TLS 握手失敗。本機 Labs 套件使用 2.16.2 執行。沒有使用略過 TLS 驗證的旗標，也沒有全域安裝。 **協調人回報的上游 CI 更新:** [layer 1 Linux Labs 工作](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) 已安裝指定版本 `mcp==2.3.0` 及 `httpx2==2.17.0`; `python -m pytest -q` 並在 `39 passed, 1 skipped in 3.00s` 回傳 `2026-12-04T16:51:34.6614726Z`。這解決了 CI 中離線執行指定版本 Labs 的問題，但未解決本機鏡像的限制。
- **Labs 伺服器的 Inspector.** 本次變更沒有重新執行；先前記錄的執行結果位於 `VALIDATION.md`。stdio 傳輸測試涵蓋相同行為。
- **Inspector 網頁模式.** Inspector 2.17.0 預設使用舊版協定，因此除非傳入 `--protocol-era modern` ，否則即時執行 CLI 指令連線至僅支援現代協定的伺服器時會遭拒絕。現有的 `npm run inspector` 指令碼和 README 均未變更；使用者可在介面中選擇現代版本。此處僅記錄為觀察結果。
- **TypeScript stdio 版本鎖定.** `serveStdio` 會將連線版本鎖定為第一個請求的版本。若第一個請求的 `protocolVersion` 無效，會傳回 -32022；但在第一個有效請求後，後續使用不同版本則不會遭拒絕。這符合 TypeScript SDK 2.4.0 遷移說明，並非範例中的缺陷。
- **未於 layer 1 執行:** Java、C# 及 Rust 範例 (未配置 JDK/Maven、.NET SDK 或 Rust 工具鏈，且這些程式碼均未變更)，以及 layer 1 未觸及的範例套件。不要將此解讀為支援缺口或 LEGACY 狀態。
- **儲存庫連結基準 (由協調人回報).** 已檢查 8,375 個受追蹤的 Markdown 檔案及 36,470 個本機目標候選項目，並篩除 56 個行內程式碼誤報。缺失的本機目標：英文 0 個、已生成翻譯 2,413 個 (例如 `translations/ar/01-CoreConcepts/README.md:71` 至 `./mcp-2026-07-28-release-candidate.md`，以及 `translations/ar/02-Security/README.md:492` 至 `./mcp-security-best-practices-2025.md`)。這些問題早於本次工作，不能手動編輯。外部 HTTP 連結 (54,630 次出現) 及 973 個帶有錨點的連結均未經檢查，因此不會聲稱「整個儲存庫沒有失效連結」。

### 已分類的 grep 例外

刻意不執行結果為零的完全比對 grep。受保護的遷移課程以外，剩餘命中項目如下：
：

- 負向斷言，確認 `Mcp-Session-Id` 不存在： `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`，以及 Java 和 Rust 測試。
- `05-AdvancedTopics/tests/test_advanced.py:195`，其中斷言 `ping` 及 `logging/setLevel` 會遭拒絕。
- 歷史或說明性 `2025-11-25` 文字位於 `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` 及 `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` 及 `03-GettingStarted/tests/python/test_sampling.py` 在 layer 1 時仍然存在；兩者均於 layer 2 移除。
- 所有 `translations/` 內容均會重新生成，而非手動編輯。

### 需要重新生成翻譯的英文檔案

只翻譯 Markdown。 `translations/` 未有修改。

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

非 Markdown 變更 (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) 及本工作報告無需重新生成。

## Layer 2 成果 (移除 PR)

日期：2026-12-04。分支 `leestott-mcp-invalid-sample-removals`.
基準： `leestott-migrate-samples-mcp-2026-07-28` 位於
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

這份 [移除記錄表](#removal-ledger) 記錄每項實際刪除及其
替代項目。沒有升級 SDK、加入新課程範例或手動編輯翻譯。

### 移除項目的驗證證據

本機執行環境：隔離的 CPython 3.13.17；MCP 2.3.0、pytest 9.2.0、
PyJWT 2.15.1、python-dotenv 1.2.2、OpenAI **3.60.0**, 及 httpx2 **2.16.2**.
供應商版本僅作診斷替代用途，並非儲存庫中的
OpenAI 3.61.0 鎖定版本；請參閱下方限制。沒有降低任何資訊清單中的版本。
Node 26.14.0 直接執行快取中的 Inspector 2.17.0 啟動程式，並將
`MCP_CATALOG_PATH` 限制在工作階段項目中，而非使用者的主目錄。
除非另有說明，以下所有指令均在儲存庫根目錄執行。

| 檢查項目 | 指令或證據 | 結果 |
| --- | --- | --- |
| 針對性延續測試/驗證回歸測試 | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 項通過，耗時 4.20 秒；沒有警告 |
| 仍保留的 Module 03 Python 套件 | 使用相同的警告旗標，並搭配 `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 項通過，耗時 39.72 秒；實際 SDK stdio/HTTP、直接供應商邊界已模擬，沒有警告 |
| 收集、相依項目、語法 | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 已收集 47 項；沒有失效的需求；結束代碼為 0 |
| 套件選擇及登錄 | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 項通過；已選取 30 個可執行套件根目錄；沒有已退役範例根目錄 |
| 現有的目前 MRTR 替代項目 | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | 結束代碼為 0； `Protocol: 2026-07-28 complete`，七個工具、資源/提示結果、 `beginner brief about weather`，三項觀察結果 |
| Inspector、僅供測試的測試裝置 | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`；使用以下項目重複執行： `--method tools/call --tool-name list_records` | 列出 `record` 及 `list_records`；傳回空清單， `isError: false`；結束代碼為 0 |
| Inspector、仍保留的 MRTR 伺服器 | 相同 `tools/list` 指令，搭配 `05-AdvancedTopics/samples/advanced_server.py` | 七個目前的工具；結束代碼為 0。SDK 用戶端測試已測試互動式引導/，但此 CLI 呼叫沒有測試 |
| 所有英文的本機連結及錨點 | 唯讀 `md_link_audit.py --english` 取自 layer 1 工作階段，JSON 報告存於本工作階段 | 177 個英文 Markdown 檔案、1,696 個本機連結、0 個缺失目標、0 個無效錨點；沒有擷取 1,061 個外部連結 |
| 整個儲存庫的本機目標 | 協調人的行內/PowerShell 參考審核，於暫存刪除項目後執行 | 8,372 個 Markdown 檔案、36,370 個本機目的地候選項目，英文缺失 0 個；已生成翻譯缺失 2,468 個 |
| 受保護檔案及刪除項目 | `git diff --cached --exit-code` 包括翻譯、已翻譯圖片、變更內容課程，以及兩個 Module 05 替代課程；並檢查所有已刪除路徑的檔案系統存在狀態 | 受保護內容未變更；已刪除目標不存在 |

保留的涵蓋範圍：中期 `input_required` 及已完成的結果、探索、
快取提示、不支援的版本錯誤、缺少引導功能、
遭竄改的/過期狀態、已變更的引數、錯誤工具重用、已驗證的
主體綁定、已接受的/已拒絕的/已取消的輸入，以及相同的重播。
原始授權重試現在使用全新的 JSON-RPC ID。現有的負向
傳輸層斷言仍涵蓋已移除標頭/方法。

### 移除項目的剩餘限制

- **Markdown lint 尚未完全通過.** 預設 `markdownlint-cli2` 針對十個
  已變更 Markdown 檔案執行後，發現 757 項；layer 1 基準版本則為 747 項
  新增行中只出現 MD013 (80 欄行長) 主要出現在
  必要的項目清單/證據表格；沒有新增違反其他規則的情況。
  儲存庫要求行長合理，並非硬性限制。
  此移除層沒有重寫現有格式。
- **本機相依項目的確切版本組合：未驗證.** 已配置的套件代理伺服器
  提供的 OpenAI 版本最高只有 3.60.0，因此安裝未變更的
  `openai==3.61.0` 需求時會失敗。直接連線至 PyPI 時，與
  `files.pythonhosted.org`的 TLS 握手失敗。47 項測試使用診斷用 OpenAI 3.60.0；
  無法據此確認供應商鎖定的確切版本。沒有使用不安全的 TLS 覆寫，
  沒有更改共用機器的設定，也沒有更改儲存庫中的版本鎖定。
- **已生成翻譯需要重新生成.** 缺失的 2,468 個本機
  目標包括基準中的 2,413 個，以及 **55 個新增的過時連結**:
  `translations/<language>/03-GettingStarted/02-client/README.md` 仍連結至
  。 `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  英文用戶端來源現在指向可執行的解決方案。請重新生成
  全部 55 個對應版本，而不要手動編輯或保留無效的程式碼替身。
- **連結範圍.** 整個儲存庫的正規表示式審核不會擷取 54,491 個
  外部連結候選項目，也不會驗證 981 個帶有錨點的候選項目。
  獨立的英文審核會驗證本機 Markdown 錨點，而非所有
  翻譯錨點或完整的已渲染網站。由於較早階段已篩除行內程式碼誤報，
  候選項目數量與初次審核有所不同。
  這表示英文的本機參照沒有失效，並不代表整個儲存庫均沒有失效連結。
- **未變更範例的執行環境.** Rust、Java 及 C# 未於本機執行；
  沒有安裝相應 SDK，而且這些程式碼來源並未變更。
  即時供應商呼叫及雲端授權仍然 <strong>未驗證</strong> ，因為沒有
  憑證。新增的測試裝置僅供測試，並非可部署的新課程。
- **刻意不聲稱搜尋結果為零.** 已移除功能的字詞
  仍會出現在負面測試、歷史紀錄、棄用說明、
  受保護的「what's-changed」課程、不可變更的譯文，以及 Apps
  工具名稱中。Lesson-14 中仍啟用的 Sampling 實作已刪除；名稱
  並未被隱藏以人為製造零搜尋結果。

### 用於第 2 層重新產生的英文來源

請在下列生成語言中重新產生這些已變更的英文來源；不要手動修改
已翻譯的檔案：

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

透過翻譯工作流程協調或移除這些已刪除來源的過時生成對應譯本：
透過翻譯工作流程：

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

本工作報告及非 Markdown 測試夾具/設定/測試檔案無須
重新產生譯文。現有生成連結可繼續保持過時
直至執行該工作流程；本 PR 並未將其偽裝成已修正。

### 翻譯清理要求：受阻

後續要求刪除過時譯文。對受版本控制路徑的檢查
發現 **165 個確實已成孤兒的翻譯檔案**: 上述三個已刪除的英文
README 路徑在全部 55 種生成語言中都有對應檔案。
55 個已翻譯的 lesson-14 根目錄 README 現在都有英文來源， (即
替代說明)；此外，55 個含有過時 Rust 連結的用戶端課程亦然。這 110 個檔案需要重新產生譯文，而非整個檔案刪除。
這 110 個檔案需要重新產生譯文，而非整個檔案刪除。

本分支並未提供有文件記錄的 Co-op Translator 工作流程：
`.github/workflows/` 只包含 `samples-ci.yml`。儲存庫目前的
工作流程清單亦沒有翻譯/清理工作流程。因此，
無法執行自動清理。沒有手動修改生成檔案，亦沒有使用
刪除指令碼作為替代方案。儲存庫維護人員需要恢復
獲批准的翻譯流程，以協調 165 個孤兒檔案並
重新產生受影響的來源；本 PR 並未聲稱已完成此事。

## 第 3 層成果 (功能 PR)

日期：2026-12-04。新範例採用儲存庫現有的目標版本固定設定，而非降級至首次支援版本下限。未有修改任何生成譯文。
未有修改任何生成譯文。

### 無狀態核心範例

已新增 [03.17](../03-GettingStarted/17-stateless-core/README.md) Python、
TypeScript 及 C# 伺服器與 SDK 用戶端。兩個獨立的 HTTP 監聽器
共用有界的程序內儲存區；第三個監聽器則以輪詢方式轉送。
這證明的是監聽器之間的控制代碼可互通，而非獨立程序的持久儲存。
所有監聽器僅限迴圈位址。供教學用途的公開憑證並非真實
驗證資料，而且 `clientInfo` 絕不會提供擁有者。

| 實作 | 新增的固定版本 | 建置/執行證據 | Inspector 2.17.0、現代 STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0；uvicorn 0.54.0；httpx2 2.17.0 | 在 Python 3.13.17 上通過五項測試，並使用 `-W error`；本機 httpx2 為 2.16.2，因此未 <strong>驗證</strong> | `tools/list` ，且 `tools/call create_basket` 在相同診斷環境中通過 |
| TypeScript | 模組化用戶端/伺服器/core 2.4.0；node adapter 2.1.2；zod 4.6.7；TypeScript 6.0.3 | `npm run build`；在 Node 26.14.0 上通過五項測試 | `tools/list` 並 `tools/call create_basket` 通過 |
| C# | ModelContextProtocol / AspNetCore 2.4.0；net10.0 | SDK 10.0.404 建置：零警告/錯誤；通過五項測試 | `tools/list` 並 `tools/call create_basket` 通過 |

各語言 README 均列有指令。共用的標準程式庫測試驅動程式
會執行實際 SDK 實作，並記錄實際 SDK 用戶端 HTTP
流量。它會驗證探索、每項要求的中繼資料、相符的路由
標頭、 `complete`、私人/零 TTL 的工具清單提示、穩定的工具排序、
不支援的版本 (`-32022`)、缺少中繼資料 (`-32602`)、具名標頭
不相符 (`-32020`)、跨複本延續、拒絕錯誤擁有者、不允許的
文件索引鍵、冪等新增，以及本機 HTTP 邊界拒絕。
全新的 STDIO 程序會獨立測試拒絕開啟版本。

審查發現 TypeScript 閘道程式錯誤被測試記錄器的
標頭正規化所掩蓋。修正前，直接傳送分塊要求會重現 HTTP 500。
現在閘道會在轉送緩衝後的本文之前，移除傳入的 `Transfer-Encoding` 標頭
以及 `Content-Length` ，然後轉送本文。 `fetch`.
共用的跨複本測試會直接經過全部三個閘道，傳送真實的分塊建立及延續
要求，過程中不使用記錄器。

Python 精確固定版本的還原作業因設定的代理伺服器只提供
httpx2 2.16.2 而失敗。透過 PyPI 安全重試時找到了 2.17.0，但與 files.pythonhosted.org 的 TLS
交握失敗。沒有降低固定版本，亦沒有停用 TLS 驗證。其後精確固定版本的 CI 已通過，如下所記。Inspector 的 C
關閉記錄# 包括取消其自動訂閱；指令以零狀態碼結束。
這並非棄用警告，也不是經測試的訂閱課程。
這並非棄用警告，也不是經測試的訂閱課程。

### 多輪往返範例

已新增 [03.18](../03-GettingStarted/18-multi-round-trip/README.md) 採用相同的三種
語言及相同的 SDK/執行時固定版本。唯讀 `preview_note` 工具
會要求選擇一項非敏感的風格偏好。Python/及 TypeScript 會明確重試；
C# 則使用 SDK 的輸入處理常式。所有用戶端均會等待決定。

| 實作 | 狀態保護及功能權限處理 | 建置/執行證據 | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`、隨機索引鍵、呼叫者/要求綁定、TTL 十分鐘；明確的表單功能權限閘 | 使用以下版本通過五項測試： `-W error`；本機 httpx2 2.16.2 表示未 <strong>驗證</strong> | 現代 STDIO 探索及 `tools/list` 通過 |
| TypeScript | SDK 簽署編碼器、隨機索引鍵、呼叫者/方法綁定、經核查的工具/主題、TTL；SDK 會閘控每項新的輸入要求 | 建置成功；通過五項測試 | 現代 STDIO 探索及 `tools/list` 通過 |
| C# | 暫存且有時限的資料保護、呼叫者/方法/工具/主題綁定；明確的功能權限例外 | 建置：零警告/錯誤；通過五項測試 | 現代 STDIO 探索及 `tools/list` 通過 |

測試範圍包括原始 `input_required` 及 `complete` 結果、缺少/僅 URL 的
表單功能權限、重新提示時的功能權限檢查、接受/拒絕/取消、無效
風格、缺少答案、修改狀態、過期、不同呼叫者/主題，以及
唯讀預覽的安全重播。實際 SDK 用戶端會透過
STDIO 及 HTTP 進行測試，包括拒絕/取消/無法識別的輸入。記錄的 HTTP
流量證明重試 ID 為全新、狀態完全回顯、引數不變，並包含
`inputResponses`、表單功能權限、中繼資料及路由標頭。
Inspector 執行僅能證明探索功能， <strong>並非</strong> 互動完成。

Python 及 C# 會在每次工具呼叫時拒絕缺少表單功能權限的情況。TypeScript
會閘控新的輸入要求；已存在答案後的完整結果則
無須再檢查輸入功能權限。沒有任何語言將狀態完整性視為
一次性使用的強制機制。TypeScript 權杖有簽署，但沒有加密。所有索引鍵
均為程序本機；未聲稱測試了生產環境身分識別、持久 nonce 儲存區、分散式
索引鍵服務或外部提供者。

### 尚存差距及驗證界限

- 已具備 P1 實作及主要語言間的功能對等。Python 精確
  相依項目執行仍受本機環境阻礙，並非 SDK 差距；
  其後兩個新 Python 範例均通過精確固定版本的 Linux CI。
  第 2 層的 Linux CI 另行安裝 mcp 2.3.0，並通過 47 項共用測試
  ([執行 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  但這並非新範例或 httpx2 2.17.0 的證據。
- P2 訂閱、Tasks、OpenTelemetry 傳播、進階 JSON Schema
  測試、快取命中隔離，以及額外的 Apps/驗證語言對等支援
  均延後處理。現有 TypeScript Apps/CIMD 範例不會重複建立。
  Java 2.2 現代用戶端擴充功能的限制仍是已另行
  確認的版本說明差距；沒有推斷任何新的 SDK 不支援聲稱。
- 兩類範例均已在現有範例 CI 機制中註冊。共用
  驅動程式變更會選取全部六個範例；課程專屬測試則選取
  對應的三種語言版本。選取器測試套件通過 53 項測試。
- 全部八份新 README 均通過 markdownlint-cli2 0.24.2，並停用 MD013
  （因為本儲存庫沒有強制行長限制）。相依項目的
  `node_modules` 文件不包括在內。
- 英文本機目標及標題片段會與外部 URL 及生成譯文分開檢查。已暫存來源的稽核檢查了
  185 個英文檔案及 1,748 個本機連結：找不到目標及錯誤
  片段均為零；1,087 個外部連結未有擷取。外部 HTTP 可用性及
  生成譯文修復仍屬
  未驗證 **；第 2 層的清理** 阻礙仍然存在。未有聲稱整個儲存庫的失效連結為零。
  未有聲稱整個儲存庫的失效連結為零。
- 重複的受追蹤檔案模式稽核仍會找到歷史說明、
  負面測試、現有相容性內容及生成譯文。
  新伺服器不會實作已移除的操作；共用驅動程式中的缺失斷言
  是刻意設置的。歷史清單不會被抹除，以
  人為製造字面上的零符合結果。

### 安全性後續處理

未結問題分類檢查未發現一般未結問題有通報安全缺陷。
Dependabot 警示 1599/及 1601 指出 `python-dotenv==1.2.1` Python 中的
model-client 及 scoped-auth 解決方案存在問題。另一個獨立提交將兩者固定至 1.2.2，
這是針對以下問題的首個修補版本：
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
六項 model-client/驗證測試在將警告視為錯誤的設定下通過。
這些範例會載入 dotenv 檔案；未有發現使用該安全公告所涉的改寫 API，
因此未有聲稱範例可被利用。

GitHub 即時檢查顯示 1599/及 1601 仍處於開啟狀態，直至此修正合併至預設
分支並重新掃描為止。警示 1602/及 1603 在 lesson-14
移除內容合併至 main 後已修正；1310 早已修正。未有手動關閉任何警示。

最後一次 npm 還原亦在兩個新的 TypeScript 鎖定檔中發現兩項傳遞性 `cross-spawn` 安全公告：
嚴重級別
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
及高級別 [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
兩者均影響已解析的 7.0.6，並已在 7.1.0 修補。範例用戶端
會啟動已修正的可執行檔，而非接受任意指令；此相依項目發現並非聲稱範例
已被證明可遭利用。

設定的 npm 鏡像站沒有 7.1.0，而直接連接 npm 登錄站的 TLS 亦失敗。
依循現有 lesson-3.05 慣例，兩份新資訊清單現在均覆寫為
`cross-spawn` 不可變更提交中的上游 7.1.0 發佈封存檔
`515dc55a97592a3d96745b8ed47d084baff00f1f`。已透過 GitHub 核查註釋式發佈標籤
；其標籤未經 GPG 驗證。npm 產生了鎖定項目及
SHA-512 完整性值，並 `npm ci` 驗證了封存檔。 `npm ls cross-spawn`
報告在每個範例中只顯示 7.1.0。兩項建置及全部十項 TypeScript 測試
再次通過。MCP SDK 固定版本不變。

其後一次 `npm audit --json` 在設定的稽核代理伺服器回傳 HTTP 429 時失敗。由於遭遇速率
限制，未有嘗試第二個範例的重複稽核。因此，新的完整 npm 稽核結果
未經 <strong>驗證</strong>, ，亦非零漏洞
聲稱；已透過 GitHub 獨立核實兩項特定安全公告的版本範圍及已修補的上游版本。
已透過 GitHub 獨立核實兩項特定安全公告的版本範圍及已修補的上游版本。

### 功能 PR 開啟後的 CI 證據

[執行 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
已在獨立的 cross-spawn 後續修正之前，於修訂版本 `271314b463f09e460101b68ab10130c1373491f5`,
成功完成。六個新範例工作均已通過。
Python 無狀態工作 `145239511138` 已安裝 `httpx2==2.17.0` 並通過
五項測試，耗時 5.978 秒；MRTR 工作 `145239511018` 已安裝相同的精確固定版本，並
以 9.536 秒通過五項測試。這解決了這些未變更 Python 來源的精確固定版本執行問題，並未掩飾本機鏡像站的限制。
並未掩飾本機鏡像站的限制。
共用的 Python 工作 `145239515462` 已安裝 dotenv 1.2.2，並通過 47 項測試。
其後僅變更相依項目的 TypeScript 修改已在本機重新建置及測試；
較早的這次 CI 執行並非其最終鎖定檔的證據。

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

工作報告及程式碼/設定/測試檔案無須翻譯。
移除層已透過 PR 1353 合併；功能 PR 以 main 為目標
無須重新變基或再次包含那些刪除項目。

## PR 分層及翻譯重新產生

1. `chore(samples): migrate to MCP spec 2026-07-28`：此清單、剩餘的
   遷移、相關測試/文件及實際驗證證據。
2. `chore(content): remove samples invalid under MCP 2026-07-28`：已批准範圍內的
   移除項目、替代說明、連結及測試套件登記；列出原因。
3. `feat(samples): add MCP 2026-07-28 samples`：先處理 P1 樣本，每個
   新樣本各用一個提交，確保各語言均可執行，然後只在有支援且已驗證的情況下處理 P2。

每個 PR 都必須包含相關表格、實際版本變更 (包括
若版本固定值已相符則填寫「無」)、執行證據、尚未解決的問題，以及
確切需要重新產生翻譯的英文檔案。
後續 PR 依賴前一層；在
移除層完成審查前，不要提交新內容。請勿自動合併任何 PR。

第 1 層實際的英文來源清單位於
[第 1 層結果](#english-files-needing-translation-regeneration)；第 2 層的
清單位於 [第 2 層結果](#english-sources-for-layer-2-regeneration).
第 3 層必須加入自己的 `git diff --name-only` 清單。相應生成的
語言為：ar、bg、bn、cs、da、de、el、en、es、et、fa、fi、fr、he、hi、hr、
hu、id、it、ja、km、kn、ko、lt、ml、mr、ms、my、ne、nl、no、pa、pcm、pl、pt-BR、
pt-PT、ro、ru、sk、sl、sr、sv、sw、ta、te、th、tl、tr、uk、ur、vi、zh-CN、
zh-HK、zh-MO、zh-TW。

較此快照更早的英文遷移內容亦可能需要重新產生翻譯：
仍有 2,896 個相符的翻譯包含協定術語。這個數字是
清單提示，並不能證明所有這些翻譯都有錯。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->