# MCP 詞彙表

遇到不熟悉的術語時，請查閱本詞彙表，然後返回
[學習指南](../study_guide.md) 或 [簡介](./README.md).
定義描述的是 MCP，而非任何特定主機應用程式的介面。
最後三個項目是 Microsoft Foundry 產品和一種課程模式的名稱。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
以下協定參考資料已於 2026 年 12 月 3 日核對。

## 查找術語

[MCP](#model-context-protocol-mcp), [主機](#host), [客戶端](#client),
[伺服器](#server), [大型語言模型](#large-language-model-llm), [代理](#agent),
[工具](#tool), [資源](#resource), [提示](#prompt),
[上下文](#context), [傳輸](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [結構描述](#schema), [SDK](#software-development-kit-sdk),
[探索](#discovery), [功能](#capability),
[請求中繼資料](#request-metadata), [結果類型](#result-type),
[無狀態](#stateless), [徵詢](#elicitation),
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
[MCP 橋接程式](#mcp-bridge)

## 模型上下文協定 (MCP)

一種開放式協定，用於在以下項目之間交換上下文及呼叫功能：
應用程式與伺服器。MCP 標準化的是客戶端與/伺服器之間的界線，而非
用來呼叫模型的 API。請先閱讀 [簡介](./README.md).

## 主機

協調使用者介面、模型存取權限、許可權，
以及 MCP 客戶端的應用程式。例如，編輯器可以是主機。主機會決定是否
傳送模型提出的工具呼叫；模型本身並不是 MCP 客戶端。

## 客戶端

由主機建立、用來與某個 MCP 伺服器通訊的協定元件。
主機可以管理多個客戶端，每個客戶端各自關聯不同的伺服器。
在以下內容了解兩者的分別： [核心概念](../01-CoreConcepts/README.md).

## 伺服器

公開 MCP 功能的本機程序或遠端服務，例如工具、
資源和提示。計算機伺服器可以提供一項 `add` 工具，而無須
執行 LLM。試用 [第一個伺服器](../03-GettingStarted/01-first-server/README.md).

## 大型語言模型 (LLM)

處理和生成語言的模型。應用程式可以向 LLM 提供
工具描述，並要求它提出呼叫建議。應用程式仍然控制
執行方式，以及與模型分享哪些結果。

## 代理

運用模型協助選擇行動以達成目標的應用程式工作流程。
代理可能會使用 MCP 工具，但 MCP 並未定義其規劃循環，也不會
自動授予其行動權限。

## 工具

客戶端可使用結構化引數呼叫的具名操作，例如
`add(a, b)` 或文件搜尋。工具可能產生副作用。輸入結構描述
會描述有效引數，但不會授予執行這些操作的權限。

## 資源

伺服器透過 URI 公開的資料，例如文件或資料庫結構描述。
資源範本會以參數描述一組 URI。知道資源 URI
並不代表獲准存取其內容。

## 提示

在一般 AI 用途中，提供給模型的輸入或指示。 **MCP 提示**
是由伺服器提供、可重複使用的訊息範本，客戶端可以擷取，
並可選擇附上引數。擷取提示本身不會呼叫模型。
比較 [工具、資源和提示](../04-PracticalImplementation/README.md).

## 上下文

協助模型或應用程式完成工作的資訊，例如
文件摘錄或工具結果。上下文不會自動可信，也
不會凌駕許可權。了解
[明確上下文](../05-AdvancedTopics/mcp-root-contexts/README.md).

## 傳輸

承載協定訊息的機制。MCP 定義了 stdio 和 Streamable
HTTP 繫結；兩者承載相同的核心訊息語義。請參閱官方
[傳輸概覽](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

標準輸入和標準輸出，用於與由
客戶端啟動的子程序交換訊息。診斷記錄應傳送至標準錯誤輸出， (`stderr`),
而非協定的標準輸出 (`stdout`)。試試
[stdio 課程](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

MCP 的標準 HTTP 傳輸方式。每則訊息都是傳送至 MCP
端點的 HTTP POST；回應可以是 JSON，或限定於該請求的 SSE 串流。它不
要求 MCP 協定工作階段。試試
[HTTP 串流](../03-GettingStarted/06-http-streaming/README.md).

## 伺服器傳送事件 (SSE)

一種用於從伺服器串流傳送事件的 HTTP 回應格式。Streamable HTTP
可以使用 SSE 框架；這與已棄用的 HTTP+SSE 傳輸方式並不相同。
SSE 回應並不能證明模型正在串流生成文字。

## JSON-RPC

一種用於請求、回應、錯誤和通知的結構化訊息格式。
MCP 使用 JSON-RPC 2.0。請求有一個 ID，以便配對其回應；
通知則不會要求回應。

## 結構描述

以機器可讀方式描述資料結構的內容。工具輸入結構描述使用
JSON Schema 描述引數，例如必填屬性和數字類型。
驗證會檢查格式，不會判斷操作是否獲得授權。

## 軟件開發套件 (SDK)

用於以某種程式語言實作客戶端或伺服器的程式庫及支援工具。
SDK 套件版本和 MCP 規格修訂版本
是不同的識別項。請分別檢查範例的相依項目和支援的
協定修訂版本，詳情請參閱 [入門指南](../03-GettingStarted/README.md).

## 探索

找出伺服器透過以下方式公布的版本和功能：
`server/discover`。探索並非驗證，而公布支援某項功能也不代表
獲准呼叫工具。請參閱
[伺服器探索](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## 功能

表示客戶端或伺服器支援某項功能的聲明。客戶端會在每個請求中
附上其功能；伺服器則透過探索公布其功能。
使用選用功能時，兩端都必須支援相關功能。
請參閱官方 [架構](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## 請求中繼資料

請求中承載的協定資訊，位於 `_meta` 欄位中，包括其
版本和客戶端功能。Streamable HTTP 也會在標頭中映射部分欄位。
中繼資料並不能證明呼叫者的身分。

## 結果類型

用來 `resultType` 識別成功協定結果類型的欄位，
例如 `complete` 或 `input_required`。JSON-RPC 錯誤是另一種錯誤
回應，並非成功結果。請在以下課程了解更多：
[協定功能課程](../05-AdvancedTopics/mcp-protocol-features/README.md).

## 無狀態

每個協定請求都是自成一體，不依賴先前的
初始化握手或協定工作階段。應用程式仍可明確管理
狀態，例如透過已獲授權的控制代碼。無狀態並不
代表每項操作都可以重複執行或安全重試。

## 徵詢

伺服器在回應中要求使用者提供額外輸入的方式。
主機會顯示請求並收集獲批准的輸入。在目前的
協定中，這會使用 MRTR 模式，而非伺服器主動發起的回呼。

## 多輪往返請求 (MRTR)

伺服器傳回 `input_required`，客戶端取得
所需輸入，然後客戶端連同輸入回應和不透明的請求狀態
重試操作的一種模式。新請求仍必須獲得授權。
請參閱官方 [MRTR 定義](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## 擴充功能

MCP 中須明確支援相關功能才能使用的選用擴充項目。
並非所有主機或伺服器都會自動提供擴充功能。
例如 Tasks 和 MCP Apps；請參閱
[規格概覽](https://modelcontextprotocol.io/specification/2026-07-28).

## 工作

在選用的 Tasks 擴充功能中，代表長時間執行操作的
控制代碼，客戶端可用來檢查進度和取得結果。
這與一般工具呼叫或課程練習並不相同。
使用擴充功能前，請先閱讀 [核心概念](../01-CoreConcepts/README.md) 。

## 驗證

確認誰或甚麼正在提出請求。例如，驗證憑證
可以確認呼叫者的身分。這與判斷該身分可以執行哪項
特定操作並不相同。

## 授權

決定已驗證的呼叫者可以存取或執行哪些操作。應針對每項
操作和所請求的資源進行授權，而非只在連線時檢查。
請從以下內容開始： [MCP 安全性](../02-Security/README.md).

## OAuth

一種使用存取權杖進行委派存取的架構。在 MCP 的 HTTP
授權流程中，MCP 伺服器是受保護的資源伺服器，而 MCP
客戶端會從授權伺服器取得權杖。OAuth 本身並非使用者
登入協定；OpenID Connect 會加入身分識別層。
請參閱 [MCP 授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
以及 [OAuth 練習](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## 存取權杖

向受保護服務出示的憑證。伺服器必須驗證
權杖，包括其簽發者、目標對象、到期時間及適用的
權限。切勿記錄權杖，亦不要為圖方便而將原本供某項服務使用的權杖轉交給
另一項服務。

## 範圍

透過授權流程要求或授予的具名權限。
範圍會限制存取權限，但不能取代對特定資料或
操作的檢查。只要求所需的權限。

## 程式碼交換的證明金鑰 (PKCE)

一種 OAuth 保護機制，將授權碼交換繫結至由
客戶端生成、稱為 code verifier 的密碼。授權請求會傳送
衍生出的挑戰值；權杖請求則會證明呼叫者知道該 verifier。
MCP 授權使用 S256 挑戰方法。

## JSON Web 權杖 (JWT)

一種用來表示宣告的格式，常用於存取權杖。已簽署的 JWT
並不會只因為可以解碼就可信：接受前須驗證其簽章、簽發者、
目標對象、到期時間及適用的權限。
請參閱 [簡易驗證](../03-GettingStarted/11-simple-auth/README.md).

## 客戶端 ID 中繼資料文件 (CIMD)

使用 HTTPS URL 作為客戶端 ID 擷取的 OAuth 客戶端中繼資料文件。
授權伺服器會驗證該文件及其中已登記的重新導向
位置。該文件描述客戶端，但不會授予資料存取權。
請參閱 [MCP 授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 動態客戶端登記 (DCR)

一種以程式方式登記客戶端的 OAuth 機制。DCR 已於
MCP 2026-07-28 中棄用；新整合應視乎情況使用客戶端 ID 中繼資料文件
或預先登記。此
[比較範例](../02-Security/samples/cimd-dcr-auth/README.md)
保留了舊有流程供學習用途，並非新工作的預設方式。

## 提示注入

試圖令模型或應用程式偏離原定指示的不可信內容。
擷取的網頁或工具結果可能含有此類
內容。應將外部文字視為資料，並在模型之外執行許可權控制。
了解 [安全控制措施](../02-Security/mcp-security-controls.md).

## 工具註解

有關工具的中繼資料提示，例如 `readOnlyHint`, `destructiveHint`或
`idempotentHint`。提示有助客戶端說明或處理呼叫，但並非
安全性執行機制，也不能證明工具安全。

## 分頁

只傳回清單中有上限的一部分，並提供游標以供取得下一頁。
這可限制回應大小，並讓客戶端按需要逐步取得其餘內容。
試用 [分頁](../04-PracticalImplementation/pagination/README.md).

## 檢索增強生成 (RAG)

一種應用程式模式，會檢索相關資訊，並在生成答案前將其提供給
模型。MCP 可以提供檢索工具或資料，
但不會定義或保證 RAG 管道的品質。
探索 [資料庫和 RAG 實驗](../11-MCPServerHandsOnLabs/README.md).

## 嵌入

內容的數值表示法，可用於相似度搜尋等操作。
相似度並不能證明結果正確，亦不代表你有權存取結果。
試用 [語意搜尋](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

MCP 中已棄用的一項功能，用來描述相關的檔案系統位置。
Roots 只提供資訊，並非存取控制界線。若要進行新的開發，請透過工具引數、資源 URI 或伺服器設定，傳入
已核准的路徑，
並獨立執行存取控制。

## Sampling

MCP 中已棄用的一項功能，伺服器可透過此功能要求用戶端
生成模型內容。這不代表一般的模型生成已被棄用。
若要進行新的伺服器端整合，請使用已明確獲授權的模型供應商
API；請參閱 [直接透過供應商生成內容](../05-AdvancedTopics/mcp-sampling/README.md).
官方 [棄用功能登錄檔](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
會區分已棄用的功能和已移除的功能。

## Foundry Toolkit

Microsoft Foundry Toolkit for Visual Studio Code：一個擴充功能，可讓你在編輯器中建置
和測試代理程式、模型及 MCP 伺服器。這是
開發工具，並非 MCP 端點，但可用來建立入門程式碼
以供 [Foundry Toolbox](#foundry-toolbox)使用。它並非 [MCP 橋接器](#mcp-bridge).
試用 [Foundry Toolkit 課程](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
或閱讀 [Learn 概覽](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Microsoft Foundry 專案中的受管理 MCP 端點。它為代理程式提供一個
端點，以連接多種工具，例如 MCP 伺服器、OpenAPI、A2A 和網絡搜尋，
而且需要 Azure (付費資源)。標示為 `require_approval=always`
不會阻止操作 `tools/call`的工具，仍須由代理程式程式碼先徵求用戶同意。
尚未測試與 MCP 2026-07-28 的相容性
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
比較 [Foundry Toolkit](#foundry-toolkit) 和 [MCP 橋接器](#mcp-bridge)，或
閱讀 [Toolbox 概覽](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP 橋接器

在本課程中，主機程式碼會將 MCP 伺服器提供的工具，以函式工具形式提供給 Foundry 代理程式
使用。主機會檢查允許清單，要求你批准每次呼叫，
使用 MCP 用戶端執行呼叫，並傳回結果。這是課程中的
模式，並非 Microsoft 產品，且有別於
[Foundry Toolbox](#foundry-toolbox) 和 [Foundry Toolkit](#foundry-toolkit).
請參閱 [第 5.13 課](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
和 [Foundry 函式呼叫](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## 繼續學習

返回 [五階段學習路徑](../study_guide.md#five-stage-learning-path)
或 [核心概念](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->