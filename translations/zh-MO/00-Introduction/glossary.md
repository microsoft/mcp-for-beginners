# MCP 詞彙表

遇到不熟悉的術語時，請查閱此詞彙表，然後返回
[學習指南](../study_guide.md) 或 [簡介](./README.md).
定義說明的是 MCP，而非任何特定主機應用程式的介面。
最後三個詞條是 Microsoft Foundry 產品及一種課程模式的名稱。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
以下協定參考資料已於 2026 年 12 月 3 日核對。

## 搜尋術語

[MCP](#model-context-protocol-mcp), [主機](#host), [用戶端](#client),
[伺服器](#server), [大型語言模型](#large-language-model-llm), [代理程式](#agent),
[工具](#tool), [資源](#resource), [提示](#prompt),
[上下文](#context), [傳輸方式](#transport), [stdio](#stdio),
[可串流 HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [結構描述](#schema), [SDK](#software-development-kit-sdk),
[探索](#discovery), [功能](#capability),
[要求中繼資料](#request-metadata), [結果類型](#result-type),
[無狀態](#stateless), [徵詢輸入](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [擴充功能](#extension),
[工作](#task), [驗證](#authentication),
[授權](#authorization), [OAuth](#oauth), [權杖](#access-token),
[範圍](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[提示注入](#prompt-injection), [工具註解](#tool-annotation),
[分頁](#pagination), [RAG](#retrieval-augmented-generation-rag),
[嵌入](#embedding), [根目錄](#roots), [抽樣](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCP bridge](#mcp-bridge)

## 模型上下文協定 (MCP)

一種開放協定，用於在以下項目之間交換上下文及呼叫功能：
應用程式與伺服器。MCP 標準化的是用戶端/與伺服器之間的界線，而非
用來呼叫模型的 API。請從 [簡介](./README.md).

## 主機

負責協調用戶介面、模型存取、權限及
MCP 用戶端的應用程式。例如，編輯器可以是主機。主機會決定是否
傳送模型建議的工具呼叫；模型本身並不是 MCP 用戶端。

## 用戶端

由主機建立、用以與某個 MCP 伺服器通訊的協定元件。
主機可以管理多個用戶端，每個用戶端均與不同伺服器相關聯。
了解兩者的區別，請參閱 [核心概念](../01-CoreConcepts/README.md).

## 伺服器

提供 MCP 功能的本機程序或遠端服務，例如工具、
資源及提示。計算機伺服器可以提供一項 `add` 工具，而不必
執行 LLM。試用 [第一個伺服器](../03-GettingStarted/01-first-server/README.md).

## 大型語言模型 (LLM)

處理及生成語言的模型。應用程式可以向 LLM 提供
工具描述，並要求它建議呼叫方式。應用程式仍會控制
執行操作，以及與模型分享哪些結果。

## 代理程式

運用模型協助選擇行動以達成目標的應用程式工作流程。
代理程式可能會使用 MCP 工具，但 MCP 不會定義其規劃循環，亦不會
自動授予其採取行動的權限。

## 工具

用戶端可透過結構化引數呼叫的具名操作，例如
`add(a, b)` 或文件搜尋。工具可能會產生副作用。輸入結構描述
會說明有效的引數，但不會授予執行這些操作的權限。

## 資源

伺服器透過 URI 提供的資料，例如文件或資料庫結構描述。
資源範本會描述一組帶有參數的 URI。知道某個
資源 URI 並不代表有權存取其內容。

## 提示

在一般 AI 用途中，提供給模型的輸入或指示。MCP <strong>提示</strong>
是由伺服器提供、可重複使用的訊息範本，用戶端可加以擷取，
並可選擇提供引數。擷取提示本身不會呼叫模型。
比較 [工具、資源與提示](../04-PracticalImplementation/README.md).

## 上下文

為協助模型或應用程式完成工作而提供的資訊，例如
文件摘錄或工具結果。上下文並非必然可信，亦
不會凌駕權限。探索
[明確上下文](../05-AdvancedTopics/mcp-root-contexts/README.md).

## 傳輸方式

承載協定訊息的機制。MCP 定義 stdio 與可串流
HTTP 繫結；兩者承載相同的核心訊息語義。請參閱官方
[傳輸方式概覽](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

標準輸入與標準輸出，用於與由用戶端啟動的子程序
交換訊息。診斷日誌應傳送至標準錯誤 (`stderr`),
而非協定的標準輸出 (`stdout`)。試用
[stdio 課程](../03-GettingStarted/05-stdio-server/README.md).

## 可串流 HTTP

MCP 的標準 HTTP 傳輸方式。每則訊息均以 HTTP POST 傳送至 MCP
端點；回應可以是 JSON，亦可以是限定於該要求的 SSE 串流。它不
需要 MCP 協定工作階段。試用
[HTTP 串流](../03-GettingStarted/06-http-streaming/README.md).

## 伺服器傳送事件 (SSE)

一種 HTTP 回應格式，用於串流傳送來自伺服器的事件。可串流 HTTP
可以使用 SSE 框架，但這與已棄用的 HTTP+SSE 傳輸方式並不相同。
SSE 回應並不能證明模型正在串流生成文字。

## JSON-RPC

一種結構化訊息格式，用於傳送要求、回應、錯誤及通知。
MCP 使用 JSON-RPC 2.0。要求會帶有 ID，以便配對其回應；
通知則不要求回應。

## 結構描述

以機器可讀方式描述資料結構的內容。工具輸入結構描述使用
JSON Schema 描述引數，例如必填屬性及數字類型。
驗證會檢查資料形狀，而非操作是否獲授權。

## 軟件開發套件 (SDK)

用於以某種程式語言實作用戶端或伺服器的程式庫及支援工具。
SDK 套件版本與 MCP 規格修訂版是不同的識別項。請分別核對範例的
相依套件及所支援的協定修訂版，詳情請參閱
入門指南 [入門指南](../03-GettingStarted/README.md).

## 探索

尋找伺服器所宣告的版本及功能，方法是查看
`server/discover`。探索並非驗證，而伺服器宣告支援某項功能亦不代表
獲准呼叫工具。請參閱
[伺服器探索](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## 功能

用戶端或伺服器支援某項功能的聲明。用戶端會在每項要求中包含其
功能；伺服器則會透過探索宣告其功能。
使用可選功能時，兩端均須支援相應功能。
請參閱官方 [架構](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## 要求中繼資料

要求中承載的協定資訊，包括其 `_meta` 欄位，例如
版本及用戶端功能。可串流 HTTP 亦會在標頭中反映部分欄位。
中繼資料並不能證明呼叫者的身分。

## 結果類型

用來識別成功協定結果類型的 `resultType` 欄位，
例如 `complete` 或 `input_required`。JSON-RPC 錯誤是獨立的錯誤
回應，而非成功結果。欲了解更多，請參閱
[協定功能課程](../05-AdvancedTopics/mcp-protocol-features/README.md).

## 無狀態

每項協定要求均獨立完整，不依賴先前的
初始化交握或協定工作階段。應用程式仍可明確管理
狀態，例如透過已授權的控制代碼。無狀態並不
代表每項操作都可重複執行，或可安全重試。

## 徵詢輸入

伺服器在回應中要求使用者提供額外輸入的方式。
主機會呈現該要求並收集獲批准的輸入。在現行
協定中，這會使用 MRTR 模式，而非伺服器主動發起的回呼。

## 多次往返要求 (MRTR)

一種模式：伺服器會傳回 `input_required`，用戶端取得所
要求的輸入，然後以輸入回應及不透明要求狀態
重試操作。新要求仍須獲得授權。
請參閱官方 [MRTR 定義](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## 擴充功能

MCP 的選擇性附加功能，須明確支援相應功能。
並非每個主機或伺服器都會自動提供擴充功能。
例如 Tasks 及 MCP Apps；請參閱
[規格概覽](https://modelcontextprotocol.io/specification/2026-07-28).

## 工作

在可選的 Tasks 擴充功能中，長時間執行的操作會以控制代碼表示，
用戶端可使用該控制代碼查詢進度並取得結果。
這與一般工具呼叫或課程練習並不相同。
使用擴充功能前，請先閱讀 [核心概念](../01-CoreConcepts/README.md) 。

## 驗證

確認提出要求的是誰或甚麼。例如，驗證憑證
可以確認呼叫者的身分。這與判定該身分可以執行
哪些特定操作並不相同。

## 授權

決定已驗證的呼叫者可以存取或執行甚麼。應針對每項
操作及所要求的資源實施授權，而不只是連線時檢查。
請從 [MCP 安全性](../02-Security/README.md).

## OAuth

一種使用存取權杖進行委派存取的架構。在 MCP 的 HTTP
授權流程中，MCP 伺服器是受保護的資源伺服器，而 MCP
用戶端則向授權伺服器取得權杖。OAuth 本身並非使用者
登入協定；OpenID Connect 則加入了身分識別層。
請參閱 [MCP 授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
及 [OAuth 練習](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## 存取權杖

向受保護服務出示的憑證。伺服器必須驗證
權杖，包括其簽發者、預定對象、有效期及適用的
權限。切勿記錄權杖，亦不要為圖方便而將原本供某服務使用的權杖轉交
另一服務。

## 範圍

透過授權流程要求或授予的具名權限。
範圍會限制存取權，但不能取代對特定資料或
操作的檢查。只要求所需權限。

## 程式碼交換證明金鑰 (PKCE)

一種 OAuth 防護機制，會將授權碼交換與用戶端產生的
秘密值（稱為程式碼驗證器）綁定。授權要求會傳送
衍生出的挑戰值；權杖要求則須證明持有該驗證器。
MCP 授權使用 S256 挑戰方法。

## JSON Web 權杖 (JWT)

一種表示聲明的格式，常用於存取權杖。已簽署的 JWT
並不會單因可解碼就值得信任：接受前須驗證其簽章、簽發者、
預定對象、有效期及適用權限。
請參閱 [簡易驗證](../03-GettingStarted/11-simple-auth/README.md).

## 用戶端 ID 中繼資料文件 (CIMD)

一種 OAuth 用戶端中繼資料文件，透過 HTTPS URL 擷取，並以該 URL 作為用戶端 ID。
授權伺服器會驗證該文件及其中已登記的重新導向
位置。該文件描述用戶端，但不會授予資料存取權。
請參閱 [MCP 授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 動態用戶端註冊 (DCR)

一種以程式方式註冊用戶端的 OAuth 機制。MCP 2026-07-28 已棄用 DCR；
新的整合應視乎情況使用用戶端 ID 中繼資料文件，
或預先註冊。
[比較範例](../02-Security/samples/cimd-dcr-auth/README.md)
保留了舊有流程供學習用途，並非新工作的預設做法。

## 提示注入

試圖令模型或應用程式偏離其預定指示的不可信內容。
擷取的網頁或工具結果可能包含此類內容。
應將外部文字視為資料，並在模型以外強制執行權限。
探索 [安全性控制](../02-Security/mcp-security-controls.md).

## 工具註解

關於工具的中繼資料提示，例如 `readOnlyHint`, `destructiveHint`或
`idempotentHint`。提示有助用戶端說明或處理呼叫，但並非
安全性強制措施，也不能證明工具安全。

## 分頁

以游標傳回清單中有上限的一部分，以便取得下一頁。
這可限制回應大小，並讓用戶端按需要取回其餘內容。
嘗試 [分頁](../04-PracticalImplementation/pagination/README.md).

## 檢索增強生成 (RAG)

一種應用模式，會檢索相關資訊，並在生成答案前將其提供給
模型。MCP 可提供檢索工具或資料，
但不會定義或保證 RAG 管線的質素。
探索 [資料庫及 RAG 實驗室](../11-MCPServerHandsOnLabs/README.md).

## 嵌入向量

用於相似度搜尋等操作的內容數值表示法。
相似度並不代表結果正確，亦不代表你有權存取結果。
試用 [語意搜尋](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## 根目錄

已棄用的 MCP 功能，用於描述相關的檔案系統位置。
Roots 只是資訊用途，並非存取控制邊界。進行新開發時，請透過工具參數、
資源 URI 或伺服器設定傳入已核准的路徑，
並獨立執行存取控制。

## 抽樣

已棄用的 MCP 功能，伺服器可透過此功能要求用戶端生成
模型內容。這不代表一般模型生成已被棄用。
如要進行新的伺服器端整合，請使用明確獲授權的模型供應商
API；請參閱 [直接由供應商生成](../05-AdvancedTopics/mcp-sampling/README.md).
官方的 [棄用登記冊](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
會區分已棄用與已移除的功能。

## Foundry Toolkit

Microsoft Foundry Toolkit for Visual Studio Code：一個用於在編輯器中建置
及測試代理程式、模型和 MCP 伺服器的擴充功能。這是
開發工具，並非 MCP 端點，但可產生入門程式碼，供
一個 [Foundry Toolbox](#foundry-toolbox)。它並非一個 [MCP bridge](#mcp-bridge).
試用 [Foundry Toolkit 課程](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
或閱讀 [Learn 概覽](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Microsoft Foundry 專案中的受管理 MCP 端點。它為代理程式提供一個
可連接多種工具的端點，例如 MCP 伺服器、OpenAPI、A2A 和網絡搜尋，
而且需要 Azure (付費資源)。標示為 `require_approval=always`
不會阻止 `tools/call`；代理程式程式碼必須先徵求用戶同意。
尚未測試與 MCP 2026-07-28 的相容性
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
比較 [Foundry Toolkit](#foundry-toolkit) 和 [MCP bridge](#mcp-bridge)，或
閱讀 [Toolbox 概覽](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP bridge

在本課程中，主機程式碼會以函式工具形式，向 Foundry 代理程式提供 MCP 伺服器的工具。
主機會檢查允許清單，要求你批准每次呼叫，
使用 MCP 用戶端執行呼叫，並傳回結果。這是課程中的
模式，並非 Microsoft 產品，亦有別於
[Foundry Toolbox](#foundry-toolbox) 和 [Foundry Toolkit](#foundry-toolkit).
請參閱 [課程 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
及 [Foundry 函式呼叫](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## 繼續學習

返回 [五階段學習路徑](../study_guide.md#five-stage-learning-path)
或 [核心概念](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->