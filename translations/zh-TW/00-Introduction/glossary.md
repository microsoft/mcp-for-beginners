# MCP 詞彙表

遇到不熟悉的詞彙時，請查閱此詞彙表，然後返回
[學習指南](../study_guide.md) 或 [簡介](./README.md).
定義說明的是 MCP，而非任何特定主機應用程式的介面。
最後三個詞條是 Microsoft Foundry 產品與課程模式的名稱。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
以下協定參考資料已於 2026 年 12 月 3 日核對。

## 查找詞彙

[MCP](#model-context-protocol-mcp), [主機](#host), [用戶端](#client),
[伺服器](#server), [大型語言模型](#large-language-model-llm), [代理程式](#agent),
[工具](#tool), [資源](#resource), [提示詞](#prompt),
[上下文](#context), [傳輸方式](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [結構描述](#schema), [SDK](#software-development-kit-sdk),
[探索](#discovery), [功能](#capability),
[請求中繼資料](#request-metadata), [結果類型](#result-type),
[無狀態](#stateless), [輸入徵詢](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [擴充功能](#extension),
[工作](#task), [驗證](#authentication),
[授權](#authorization), [OAuth](#oauth), [權杖](#access-token),
[範圍](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[提示注入](#prompt-injection), [工具註記](#tool-annotation),
[分頁](#pagination), [RAG](#retrieval-augmented-generation-rag),
[嵌入向量](#embedding), [根目錄](#roots), [取樣](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCP 橋接器](#mcp-bridge)

## 模型上下文協定 (MCP)

一種開放式協定，用於在以下項目之間交換上下文並呼叫功能：
應用程式與伺服器。MCP 標準化的是用戶端/與伺服器之間的界線，而非
用來呼叫模型的 API。請從 [簡介](./README.md).

## 主機

負責協調使用者介面、模型存取、權限
與 MCP 用戶端的應用程式。例如，編輯器可以是主機。主機會決定是否
傳送模型提出的工具呼叫；模型本身並不是 MCP 用戶端。

## 用戶端

由主機建立、用來與一部 MCP 伺服器通訊的協定元件。
主機可以管理多個用戶端，並讓每個用戶端與不同伺服器關聯。
請在此了解兩者的差異： [核心概念](../01-CoreConcepts/README.md).

## 伺服器

提供 MCP 功能的本機程序或遠端服務，例如工具、
資源與提示詞。計算機伺服器可以提供一個 `add` 工具，不需
執行 LLM。試試 [第一個伺服器](../03-GettingStarted/01-first-server/README.md).

## 大型語言模型 (LLM)

處理並生成語言的模型。應用程式可以提供工具描述，並要求 LLM
提出呼叫建議。應用程式仍會控制執行流程，以及要與模型分享哪些結果。
執行作業和哪些結果會分享給模型，仍由應用程式控制。

## 代理程式

運用模型協助選擇行動以達成目標的應用程式工作流程。
代理程式可能會使用 MCP 工具，但 MCP 並未定義其規劃循環，也不會
自動授予其執行操作的權限。

## 工具

用戶端可使用結構化引數呼叫的具名操作，例如
`add(a, b)` 或搜尋文件。工具可能產生副作用。輸入結構描述
會描述有效引數，但不代表已獲准執行這些操作。

## 資源

伺服器透過 URI 提供的資料，例如文件或資料庫結構描述。
資源範本會描述具有參數的一組 URI。知道資源 URI
並不代表可以存取其內容。

## 提示詞

在一般 AI 使用情境中，提供給模型的輸入或指示。MCP <strong>提示詞</strong>
是由伺服器提供、可重複使用的訊息範本，用戶端可以擷取，
並可選擇提供引數。擷取提示詞本身不會呼叫模型。
比較 [工具、資源與提示詞](../04-PracticalImplementation/README.md).

## 上下文

協助模型或應用程式完成工作的資訊，例如文件摘錄或
工具結果。上下文不會自動可信，也不會覆蓋權限。請探索
明確提供的上下文
[明確的上下文](../05-AdvancedTopics/mcp-root-contexts/README.md).

## 傳輸方式

承載協定訊息的機制。MCP 定義了 stdio 與 Streamable
HTTP 綁定；兩者承載相同的核心訊息語意。請參閱官方的
[傳輸方式概覽](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

標準輸入與標準輸出，用於與
由用戶端啟動的子程序交換訊息。診斷記錄請輸出至標準錯誤 (`stderr`),
而非協定的標準輸出 (`stdout`)。試試
[stdio 課程](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

MCP 的標準 HTTP 傳輸方式。每則訊息都會以 HTTP POST 傳送至 MCP
端點；回應可以是 JSON，也可以是限定於單一請求的 SSE 串流。它不
需要 MCP 協定工作階段。試試
[HTTP 串流](../03-GettingStarted/06-http-streaming/README.md).

## 伺服器傳送事件 (SSE)

一種 HTTP 回應格式，用於串流伺服器傳送的事件。Streamable HTTP
可以使用 SSE 格式框架；這與已棄用的 HTTP+SSE 傳輸方式不同。
SSE 回應並不能證明模型正在串流生成文字。

## JSON-RPC

用於請求、回應、錯誤與通知的結構化訊息格式。
MCP 使用 JSON-RPC 2.0。請求具有 ID，可用來比對其回應；
通知則不會要求回應。

## 結構描述

以機器可讀方式描述資料結構的內容。工具輸入結構描述會使用
JSON Schema 描述引數，例如必要屬性與數值類型。
驗證會檢查格式，而非判斷操作是否已獲授權。

## 軟體開發套件 (SDK)

用於以特定程式語言實作用戶端或伺服器的程式庫及支援工具。
SDK 套件版本與 MCP 規格修訂版本是不同的識別資訊。請分別確認範例的
相依項目與支援的協定修訂版本，詳見
入門指南 [入門指南](../03-GettingStarted/README.md).

## 探索

找出伺服器透過以下內容公告的版本與功能：
`server/discover`。探索並不等於驗證，公告支援某項功能也不代表擁有
呼叫工具的權限。請參閱
[伺服器探索](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## 功能

宣告用戶端或伺服器支援某項功能。用戶端會在每個請求中包含其
功能；伺服器則會透過探索公告其功能。
選用功能需要雙方都支援相關項目才能使用。
請參閱官方的 [架構](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## 請求中繼資料

請求中承載的協定資訊，包括其 `_meta` 欄位，以及其
版本與用戶端功能。Streamable HTTP 也會在標頭中鏡像部分欄位。
中繼資料並不能證明呼叫者的身分。

## 結果類型

用來識別成功協定結果類型的 `resultType` 欄位，
例如 `complete` 或 `input_required`。JSON-RPC 錯誤是獨立的錯誤
回應，而非成功結果。請參閱
[協定功能課程](../05-AdvancedTopics/mcp-protocol-features/README.md).

## 無狀態

每個協定請求都是獨立完整的，不依賴先前的
初始化交握或協定工作階段。應用程式仍可明確管理
狀態，例如透過已授權的控制代碼。無狀態並不代表每項操作都可重複
執行或可安全重試。

## 輸入徵詢

伺服器在回應中要求使用者提供額外輸入的方式。
主機會呈現請求並收集經核准的輸入。在目前的
協定中，這使用 MRTR 模式，而非伺服器未經請求的回呼。

## 多往返請求 (MRTR)

一種模式：伺服器會傳回 `input_required`，用戶端取得所要求的
輸入，再以輸入回應與不透明的請求狀態重試操作。新請求仍必須
獲得授權。
請參閱官方的 [MRTR 定義](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## 擴充功能

需明確支援相關功能才能使用的 MCP 選用擴充項目。
並非每個主機或伺服器都會自動提供擴充功能。
例如 Tasks 與 MCP Apps；請參閱
[規格概覽](https://modelcontextprotocol.io/specification/2026-07-28).

## 工作

在選用的 Tasks 擴充功能中，以控制代碼表示的長時間執行操作；
用戶端可使用該控制代碼檢查進度並取得結果。
這與一般工具呼叫或課程練習不同。
使用擴充功能前，請先閱讀 [核心概念](../01-CoreConcepts/README.md) 。

## 驗證

確認提出請求者是誰或什麼。例如，驗證憑證
可以確認呼叫者的身分。這與判斷該身分可以執行哪些
特定操作不同。

## 授權

決定已驗證的呼叫者可以存取或執行哪些項目。應針對每項
操作及所請求的資源套用授權，而非只在連線時檢查。
請從 [MCP 安全性](../02-Security/README.md).

## OAuth

一種使用存取權杖進行委派存取的架構。在 MCP 的 HTTP
授權流程中，MCP 伺服器是受保護的資源伺服器，而 MCP
用戶端會從授權伺服器取得權杖。OAuth 本身不是使用者
登入協定；OpenID Connect 則加入了身分識別層。
請參閱 [MCP 授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
與 [OAuth 練習](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## 存取權杖

向受保護服務出示的憑證。伺服器必須驗證
權杖，包括其簽發者、預定受眾、到期時間與適用的
權限。切勿記錄權杖，也不要為了省事而將原本供某項服務使用的權杖轉交給
其他服務。

## 範圍

在授權流程中要求或授予的具名權限。
範圍可限制存取，但不能取代對特定資料或
操作的檢查。只要求必要的權限。

## 程式碼交換的金鑰證明 (PKCE)

一種 OAuth 保護機制，可將授權碼交換與
由用戶端產生、稱為 code verifier 的秘密值綁定。授權請求會傳送
衍生出的挑戰值；權杖請求則須證明持有 verifier。
MCP 授權使用 S256 挑戰方法。

## JSON Web Token (JWT)

表示宣告內容的格式，常用於存取權杖。已簽署的 JWT
不會因為可以解碼就自動可信：接受前必須驗證其簽章、簽發者、
受眾、到期時間與適用權限。
請參閱 [簡易驗證](../03-GettingStarted/11-simple-auth/README.md).

## 用戶端 ID 中繼資料文件 (CIMD)

一種 OAuth 用戶端中繼資料文件，透過 HTTPS URL 擷取，並以該 URL 作為用戶端 ID。
授權伺服器會驗證文件及其中登錄的重新導向位置。
此文件描述用戶端，但不會授予資料存取權。
請參閱 [MCP 授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 動態用戶端註冊 (DCR)

一種以程式方式註冊用戶端的 OAuth 機制。DCR 已在 MCP 2026-07-28 中棄用；
新的整合應視情況使用用戶端 ID 中繼資料文件
或預先註冊。此
[比較範例](../02-Security/samples/cimd-dcr-auth/README.md)
保留舊版流程供學習使用，而非作為新工作的預設方式。

## 提示注入

試圖讓模型或應用程式偏離原有指示的不受信任內容。
擷取的網頁或工具結果可能包含此類內容。
應將外部文字視為資料，並在模型之外強制執行權限控管。
探索 [安全性控制](../02-Security/mcp-security-controls.md).

## 工具註記

工具的中繼資料提示，例如 `readOnlyHint`, `destructiveHint`或
`idempotentHint`。提示有助於用戶端說明或處理呼叫，但並非
安全性強制措施，也不能證明工具安全。

## 分頁

傳回清單中有界限的一部分，並提供游標以取得後續頁面。
這可限制回應大小，讓用戶端按需擷取其餘內容。
試試 [分頁](../04-PracticalImplementation/pagination/README.md).

## 檢索增強生成 (RAG)

一種應用程式模式，會擷取相關資訊，並在生成答案前提供給
模型。MCP 可以提供檢索工具或資料，
但不會定義或保證 RAG 管線的品質。
探索 [資料庫與 RAG 實驗課程](../11-MCPServerHandsOnLabs/README.md).

## 嵌入向量

內容的數值表示法，可用於相似度
搜尋等操作。相似並不能證明結果正確，也不能證明你有權存取結果。
試試 [語意搜尋](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

已棄用的 MCP 功能，用來描述相關的檔案系統位置。
Roots 僅提供資訊，並非存取控制邊界。若要開發新功能，請透過工具引數、資源 URI 或伺服器設定
傳入核准的路徑，
並另外強制執行存取控制。

## Sampling

已棄用的 MCP 功能，伺服器可透過此功能要求用戶端
生成模型內容。這不代表一般的模型生成已遭棄用。
若要進行新的伺服器端整合，請使用明確授權的模型提供者
API；請參閱 [直接向提供者要求生成](../05-AdvancedTopics/mcp-sampling/README.md).
官方 [棄用登錄表](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
會區分已棄用與已移除的功能。

## Foundry Toolkit

Microsoft Foundry Toolkit for Visual Studio Code：可在編輯器中建置
及測試代理程式、模型和 MCP 伺服器的擴充功能。這是
開發工具，不是 MCP 端點，但可用來產生入門程式碼
供 [Foundry Toolbox](#foundry-toolbox)使用。它不是 [MCP 橋接器](#mcp-bridge).
試試 [Foundry Toolkit 課程](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
或閱讀 [Learn 概覽](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Microsoft Foundry 專案中的受控 MCP 端點。它為代理程式提供一個
端點，以連接多種工具，例如 MCP 伺服器、OpenAPI、A2A 和網頁搜尋，
而且需要 Azure (付費資源)。標示為 `require_approval=always`
不會阻擋 `tools/call`；代理程式的程式碼必須先徵求使用者同意。
尚未測試與 MCP 2026-07-28 的相容性
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
比較 [Foundry Toolkit](#foundry-toolkit) 與 [MCP 橋接器](#mcp-bridge)，或
閱讀 [Toolbox 概覽](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP 橋接器

在本課程中，主機程式碼會將 MCP 伺服器提供的工具以函式工具形式提供給 Foundry 代理程式
使用。主機會檢查允許清單，請你核准每次呼叫，使用 MCP 用戶端執行呼叫，並傳回結果。這是一種課程中的
模式，不是 Microsoft 產品，且與
不同於
[Foundry Toolbox](#foundry-toolbox) 和 [Foundry Toolkit](#foundry-toolkit).
請參閱 [第 5.13 課](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
以及 [Foundry 函式呼叫](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## 繼續學習

返回 [五階段學習路徑](../study_guide.md#five-stage-learning-path)
或 [核心概念](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->