# MCP 詞彙表

遇到不熟悉的術語時，請查閱此詞彙表，然後返回
[學習指南](../study_guide.md) 或 [簡介](./README.md).
這些定義描述的是 MCP，而非任何單一主機應用程式的介面。
最後三個詞條是 Microsoft Foundry 產品及一種課程模式的名稱。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
以下協定參考資料已於 2026 年 12 月 3 日核對。

## 查找術語

[MCP](#model-context-protocol-mcp), [主機](#host), [客戶端](#client),
[伺服器](#server), [大型語言模型](#large-language-model-llm), [代理程式](#agent),
[工具](#tool), [資源](#resource), [提示](#prompt),
[上下文](#context), [傳輸方式](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [結構描述](#schema), [SDK](#software-development-kit-sdk),
[探索](#discovery), [功能](#capability),
[請求中繼資料](#request-metadata), [結果類型](#result-type),
[無狀態](#stateless), [徵詢輸入](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [擴充功能](#extension),
[工作](#task), [驗證](#authentication),
[授權](#authorization), [OAuth](#oauth), [權杖](#access-token),
[範圍](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[提示注入](#prompt-injection), [工具註解](#tool-annotation),
[分頁](#pagination), [RAG](#retrieval-augmented-generation-rag),
[嵌入向量](#embedding), [根目錄](#roots), [抽樣](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCP bridge](#mcp-bridge)

## 模型上下文協定 (MCP)

一種開放協定，用於在以下項目之間交換上下文及呼叫功能：
應用程式與伺服器。MCP 標準化的是客戶端/與伺服器之間的邊界，而非
用於呼叫模型的 API。請從 [簡介](./README.md).

## 主機

負責協調使用者介面、模型存取權限、權限設定，
以及 MCP 客戶端的應用程式。例如，編輯器可以是主機。主機會決定是否
傳送模型提出的工具呼叫；模型本身並不是 MCP 客戶端。

## 客戶端

由主機建立、用來與一部 MCP 伺服器通訊的協定元件。
主機可以管理多個客戶端，每個客戶端都連接至不同的伺服器。
了解兩者的分別，請參閱 [核心概念](../01-CoreConcepts/README.md).

## 伺服器

提供 MCP 功能的本機程序或遠端服務，例如工具、
資源和提示。計算機伺服器可以提供一個 `add` 工具，而無需
執行大型語言模型。試試 [第一部伺服器](../03-GettingStarted/01-first-server/README.md).

## 大型語言模型 (LLM)

能處理及生成語言的模型。應用程式可以向大型語言模型提供工具描述，
並要求它提出呼叫建議。應用程式仍會控制執行程序，以及與模型分享哪些結果。
的內容。

## 代理程式

利用模型協助選擇行動以達成目標的應用程式工作流程。
代理程式可能會使用 MCP 工具，但 MCP 並未定義其規劃循環，亦不會
自動授予它採取行動的權限。

## 工具

客戶端可透過結構化引數呼叫的具名操作，例如
`add(a, b)` 或文件搜尋。工具可能會產生副作用。輸入結構描述
會描述有效引數，但不會授予執行權限。

## 資源

伺服器透過 URI 提供的資料，例如文件或資料庫結構描述。
資源範本會描述一組帶有參數的 URI。知道
資源 URI 並不代表可以存取其內容。

## 提示

在一般 AI 使用情境中，提示是提供給模型的輸入或指示。MCP <strong>提示</strong>
則是由伺服器提供、可重複使用的訊息範本，客戶端可以擷取，
並可選擇提供引數。擷取提示本身不會呼叫模型。
比較 [工具、資源和提示](../04-PracticalImplementation/README.md).

## 上下文

為協助模型或應用程式完成工作而提供的資訊，例如
文件摘錄或工具結果。上下文不會自動可信，亦
不會凌駕於權限之上。了解
[明確上下文](../05-AdvancedTopics/mcp-root-contexts/README.md).

## 傳輸方式

承載協定訊息的機制。MCP 定義了 stdio 和 Streamable
HTTP 繫結；兩者承載的核心訊息語義相同。請參閱官方
[傳輸方式概覽](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

標準輸入和標準輸出，用於與由客戶端啟動的子程序
交換訊息。診斷記錄應傳送至標準錯誤 (`stderr`),
而非協定的標準輸出 (`stdout`)。試試
[stdio 課程](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

MCP 的標準 HTTP 傳輸方式。每則訊息都是發送至 MCP 端點的 HTTP
POST；回應可以是 JSON，亦可以是限定於該請求的 SSE 串流。它不
要求 MCP 協定工作階段。試試
[HTTP 串流](../03-GettingStarted/06-http-streaming/README.md).

## 伺服器傳送事件 (SSE)

用於串流伺服器事件的 HTTP 回應格式。Streamable HTTP
可以使用 SSE 訊框；這與已棄用的 HTTP+SSE 傳輸方式並不相同。
SSE 回應並不能證明模型正在串流生成文字。

## JSON-RPC

用於請求、回應、錯誤及通知的結構化訊息格式。
MCP 使用 JSON-RPC 2.0。請求會有一個 ID，以便配對其回應；
通知則不會要求回應。

## 結構描述

以機器可讀形式描述資料結構。工具輸入結構描述使用
JSON Schema 來描述引數，例如必填屬性和數字類型。
驗證只會檢查格式，不會判斷操作是否獲授權。

## 軟件開發套件 (SDK)

用於以某種程式語言實作客戶端或伺服器的程式庫及支援工具。
SDK 套件版本與 MCP 規格修訂版本是不同的識別項。請分別查看範例的依賴項，以及
所支援的協定修訂版本；請在
中確認後者。 [入門](../03-GettingStarted/README.md).

## 探索

透過伺服器公布的資訊，找出其支援的版本和功能
`server/discover`。探索並非驗證，而伺服器公布支援某項功能亦不代表
獲准呼叫工具。請參閱
[伺服器探索](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## 功能

宣告客戶端或伺服器支援某項功能。客戶端會在每個請求中附上其
支援功能；伺服器則會透過探索公布其支援功能。
使用可選功能時，兩端都必須支援相應功能。
請參閱官方 [架構](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## 請求中繼資料

請求中承載的協定資訊，包括 `_meta` 欄位，以及其
版本和客戶端功能。Streamable HTTP 亦會在標頭中複製部分指定欄位。
中繼資料並不能證明呼叫者的身分。

## 結果類型

用來識別成功協定結果類型的 `resultType` 欄位，
例如 `complete` 或 `input_required`。JSON-RPC 錯誤是獨立的錯誤回應，
並非成功結果。請在
[協定功能課程](../05-AdvancedTopics/mcp-protocol-features/README.md).

## 無狀態

每個協定請求都是自成一體，不依賴先前的
初始化交握或協定工作階段。應用程式仍可明確管理
狀態，例如透過已授權的控制代碼。無狀態並不代表
每項操作都可重複執行或可安全重試。

## 徵詢輸入

伺服器在回應中要求使用者提供額外輸入的方式。
主機會顯示請求並收集已核准的輸入。在現行
協定中，此功能採用 MRTR 模式，而非伺服器主動發起的回呼。

## 多輪往返請求 (MRTR)

一種模式：伺服器會傳回 `input_required`，客戶端取得
所要求的輸入，然後在重試操作時一併提交輸入回應
及不透明的請求狀態。新請求仍須獲得授權。
請參閱官方 [MRTR 定義](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## 擴充功能

須明確支援相應功能才可使用的 MCP 選用附加功能。
並非所有主機或伺服器都會自動提供擴充功能。
例子包括 Tasks 和 MCP Apps；請參閱
[規格概覽](https://modelcontextprotocol.io/specification/2026-07-28).

## 工作

在可選的 Tasks 擴充功能中，指以控制代碼表示的長時間執行操作，
客戶端可使用該控制代碼查看進度及取得結果。
這與一般工具呼叫或課程練習並不相同。
使用擴充功能前，請先閱讀 [核心概念](../01-CoreConcepts/README.md) 。

## 驗證

確認發出請求的是誰或甚麼。例如，驗證憑證
可以確認呼叫者的身分。這與判斷該身分可執行哪些
特定操作並不相同。

## 授權

決定已驗證的呼叫者可以存取或執行甚麼。每項
操作及所要求的資源都要套用授權檢查，而非只在連線時檢查。
請從 [MCP 安全性](../02-Security/README.md).

## OAuth

使用存取權杖進行委派存取的架構。在 MCP 的 HTTP
授權流程中，MCP 伺服器是受保護的資源伺服器，而 MCP
客戶端會從授權伺服器取得權杖。OAuth 本身並非使用者
登入協定；OpenID Connect 則加入了身分識別層。
請參閱 [MCP 授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
及 [OAuth 練習](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## 存取權杖

向受保護服務出示的憑證。伺服器必須驗證
權杖，包括其簽發者、目標對象、到期時間及適用的
權限。切勿記錄權杖，亦切勿為求方便而將指定給某項服務的權杖轉交
給另一項服務。

## 範圍

透過授權流程要求或授予的具名權限。
範圍會限制存取權，但不能取代對特定資料或
操作的檢查。只要求必要的權限。

## 程式碼交換證明金鑰 (PKCE)

一種 OAuth 保護機制，將授權碼交換與客戶端產生的
秘密值（稱為程式碼驗證碼）綁定。授權請求會傳送
衍生出的挑戰值；權杖請求則須證明持有該驗證碼。
MCP 授權使用 S256 挑戰方法。

## JSON Web 權杖 (JWT)

用來表示聲明的格式，常用於存取權杖。已簽署的 JWT
並非只要能解碼就可信：接受前，請先驗證其簽章、簽發者、
目標對象、到期時間及適用權限。
請參閱 [簡易驗證](../03-GettingStarted/11-simple-auth/README.md).

## 客戶端 ID 中繼資料文件 (CIMD)

透過 HTTPS URL 擷取，並以該 URL 作為客戶端 ID 的 OAuth 客戶端中繼資料文件。
授權伺服器會驗證該文件及其已註冊的重新導向
位置。該文件描述的是客戶端，並不會授予資料存取權。
請參閱 [MCP 授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 動態客戶端註冊 (DCR)

以程式方式註冊客戶端的 OAuth 機制。DCR 已在
MCP 2026-07-28 中棄用；新的整合應視乎情況使用客戶端 ID 中繼資料文件
或預先註冊。
[比較範例](../02-Security/samples/cimd-dcr-auth/README.md)
保留了舊式流程供學習之用，並非新工作的預設做法。

## 提示注入

試圖令模型或應用程式偏離原定指示的不可信內容。
擷取的網頁或工具結果可能包含此類內容。
應將外部文字視為資料，並在模型以外強制執行權限。
了解 [安全性控制措施](../02-Security/mcp-security-controls.md).

## 工具註解

關於工具的中繼資料提示，例如 `readOnlyHint`, `destructiveHint`，或
`idempotentHint`。這些提示有助客戶端說明或處理呼叫，但並非
安全性強制措施，亦不能證明工具安全。

## 分頁

傳回清單中有上限的一部分，並附上游標以供擷取後續頁面。
這可限制回應大小，並讓客戶端按需要逐步擷取其餘內容。
試用 [分頁功能](../04-PracticalImplementation/pagination/README.md).

## 檢索增強生成 (RAG)

一種應用程式模式，會擷取相關資訊，並在生成答案前提供給
模型。MCP 可以提供檢索工具或資料，
但不會定義或保證 RAG 流程的質素。
探索 [資料庫和 RAG 實驗課程](../11-MCPServerHandsOnLabs/README.md).

## 嵌入向量

內容的數值表示法，可用於相似度
搜尋等操作。相似度並不能證明結果正確，亦不能證明你有權存取結果。
試用 [語義搜尋](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

已棄用的 MCP 功能，用來描述相關的檔案系統位置。
Roots 只提供資訊，並非存取控制邊界。新項目應透過工具引數、資源 URI 或伺服器設定，
傳入已核准的路徑，
並獨立執行存取控制。

## Sampling

已棄用的 MCP 功能，伺服器可透過此功能要求用戶端生成
模型內容。這並不代表一般的模型生成已被棄用。
如要建立新的伺服器端整合，請使用明確獲授權的模型供應商
API；請參閱 [直接透過供應商生成內容](../05-AdvancedTopics/mcp-sampling/README.md).
官方 [棄用登記冊](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
會區分已棄用和已移除的功能。

## Foundry Toolkit

Microsoft Foundry Toolkit for Visual Studio Code：一個擴充功能，讓你在編輯器中建置
和測試代理程式、模型及 MCP 伺服器。這是
開發工具，而非 MCP 端點，不過它可以產生入門程式碼，
以建立 [Foundry Toolbox](#foundry-toolbox)。它並非 [MCP 橋接器](#mcp-bridge).
試讀 [Foundry Toolkit 課程](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
或閱讀 [Learn 概覽](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Microsoft Foundry 專案中的受管理 MCP 端點。它為代理程式提供一個端點，
以存取多種工具，例如 MCP 伺服器、OpenAPI、A2A 和網絡搜尋，
而且需要 Azure (付費資源)。標示為 `require_approval=always`
不會阻止 `tools/call`；代理程式的程式碼必須先徵求用戶同意。
尚未測試與 MCP 2026-07-28 的相容性
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
比較 [Foundry Toolkit](#foundry-toolkit) 和 [MCP 橋接器](#mcp-bridge)，或
閱讀 [Toolbox 概覽](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP 橋接器

在本課程中，主機程式碼會將 MCP 伺服器提供的工具以函式工具形式提供給 Foundry 代理程式
使用。主機會檢查允許清單，要求你核准每次
呼叫，使用 MCP 用戶端執行呼叫，並傳回結果。這是課程中的
模式，並非 Microsoft 產品，亦有別於
[Foundry Toolbox](#foundry-toolbox) 和 [Foundry Toolkit](#foundry-toolkit).
請參閱 [課程 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
和 [Foundry 函式呼叫](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## 繼續學習

返回 [五階段學習路徑](../study_guide.md#five-stage-learning-path)
或 [核心概念](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->