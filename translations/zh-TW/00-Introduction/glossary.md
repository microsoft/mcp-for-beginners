# MCP 詞彙表

遇到不熟悉的術語時，請查閱本詞彙表，然後返回
[學習指南](../study_guide.md) 或 [簡介](./README.md).
這些定義說明的是 MCP，而非任何特定主機應用程式的介面。
最後三個項目是 Microsoft Foundry 產品名稱和一種課程模式。

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
為目標。以下通訊協定參考資料已於 2026 年 12 月 3 日查核。

## 查找術語

[MCP](#model-context-protocol-mcp), [主機](#host), [用戶端](#client),
[伺服器](#server), [大型語言模型](#large-language-model-llm), [代理程式](#agent),
[工具](#tool), [資源](#resource), [提示](#prompt),
[脈絡](#context), [傳輸方式](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [結構描述](#schema), [SDK](#software-development-kit-sdk),
[探索](#discovery), [功能](#capability),
[請求中繼資料](#request-metadata), [結果類型](#result-type),
[無狀態](#stateless), [引導輸入](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [擴充功能](#extension),
[工作](#task), [驗證](#authentication),
[授權](#authorization), [OAuth](#oauth), [權杖](#access-token),
[範圍](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[提示注入](#prompt-injection), [工具註解](#tool-annotation),
[分頁](#pagination), [RAG](#retrieval-augmented-generation-rag),
[嵌入](#embedding), [根目錄](#roots), [取樣](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCP 橋接器](#mcp-bridge)

## 模型脈絡通訊協定 (MCP)

在
應用程式與伺服器之間交換脈絡並叫用功能的開放通訊協定。MCP 標準化的是用戶端/伺服器邊界，而非
用來呼叫模型的 API。請從 [簡介](./README.md).

## 主機

負責協調使用者介面、模型存取權限、權限控管
和 MCP 用戶端的應用程式。例如，編輯器可以是主機。主機會決定是否
傳送模型提出的工具呼叫；模型本身並不是 MCP 用戶端。

## 用戶端

由主機建立、用來與一部 MCP 伺服器通訊的通訊協定元件。
一個主機可以管理多個用戶端，每個用戶端各自對應不同的伺服器。
請參閱 [核心概念](../01-CoreConcepts/README.md).

## 伺服器

提供 MCP 功能的本機程序或遠端服務，例如工具、
資源和提示。計算機伺服器可以提供一項 `add` 工具，而不必
執行 LLM。試試 [第一個伺服器](../03-GettingStarted/01-first-server/README.md).

## 大型語言模型 (LLM)

處理並產生語言的模型。應用程式可以提供工具說明給 LLM，
並請它提出呼叫方式。應用程式仍會控制執行流程，以及要與模型分享哪些
結果。

## 代理程式

運用模型協助選擇行動以達成目標的應用程式工作流程。
代理程式可能會使用 MCP 工具，但 MCP 並未定義其規劃迴圈，
也不會自動授予它採取行動的權限。

## 工具

用戶端可使用結構化引數叫用的具名作業，例如
`add(a, b)` 或文件搜尋。工具可能會產生副作用。輸入結構描述
會描述有效的引數，但不會授予執行作業的權限。

## 資源

伺服器透過 URI 提供的資料，例如文件或資料庫結構描述。
資源範本會描述帶有參數的一組 URI。知道資源 URI
並不代表可存取其內容。

## 提示

在一般 AI 使用情境中，提供給模型的輸入或指示。MCP <strong>提示</strong>
是由伺服器提供、可重複使用的訊息範本，用戶端可以擷取，
並可選擇提供引數。擷取提示本身不會呼叫模型。
比較 [工具、資源與提示](../04-PracticalImplementation/README.md).

## 脈絡

為了協助模型或應用程式執行工作而提供的資訊，例如
文件摘錄或工具結果。脈絡不會自動變得可信，
也不會凌駕於權限之上。探索
[明確脈絡](../05-AdvancedTopics/mcp-root-contexts/README.md).

## 傳輸方式

承載通訊協定訊息的機制。MCP 定義 stdio 和 Streamable
HTTP 繫結方式；兩者承載相同的核心訊息語意。請參閱官方的
[傳輸方式概覽](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

標準輸入和標準輸出，用於與由用戶端啟動的子程序交換
訊息。診斷記錄應傳送至標準錯誤輸出 (`stderr`),
而非通訊協定的標準輸出 (`stdout`)。試試
[stdio 課程](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

MCP 的標準 HTTP 傳輸方式。每則訊息都是傳送至 MCP
端點的 HTTP POST；回應可以是 JSON，也可以是限定於單一請求的 SSE 串流。它不
需要 MCP 通訊協定工作階段。試試
[HTTP 串流](../03-GettingStarted/06-http-streaming/README.md).

## 伺服器傳送事件 (SSE)

用於從伺服器串流事件的 HTTP 回應格式。Streamable HTTP
可以使用 SSE 框架格式；這與已棄用的 HTTP+SSE 傳輸方式並不相同。
SSE 回應並不能證明模型正在串流產生文字。

## JSON-RPC

用於請求、回應、錯誤和通知的結構化訊息格式。
MCP 使用 JSON-RPC 2.0。請求會帶有 ID，以便將回應與請求配對；
通知則不要求回應。

## 結構描述

以機器可讀形式描述資料結構的文件。工具輸入結構描述會使用
JSON Schema 描述引數，例如必填屬性和數字類型。
驗證會檢查資料格式，不會判斷作業是否獲得授權。

## 軟體開發套件 (SDK)

用於以某種程式設計語言實作用戶端或伺服器的程式庫及相關工具。
SDK 套件版本和 MCP 規格修訂版是不同的識別資訊。請分別確認範例的相依性和支援的
通訊協定修訂版，
並參閱 [快速入門](../03-GettingStarted/README.md).

## 探索

找出伺服器透過
`server/discover`宣告的版本和功能。探索不是驗證，而伺服器宣告支援某項功能也不代表
可以叫用工具。請參閱
[伺服器探索](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## 功能

用戶端或伺服器支援某項功能的宣告。用戶端會在每個請求中附上自己的
功能；伺服器則透過探索宣告其功能。
選用功能需要通訊雙方都支援該功能。
請參閱官方 [架構](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## 請求中繼資料

請求中攜帶的通訊協定資訊，包含其 `_meta` 欄位，其中包括
版本和用戶端功能。Streamable HTTP 也會在標頭中鏡像部分欄位。
中繼資料並不能證明呼叫者的身分。

## 結果類型

用來識別成功通訊協定結果類型的 `resultType` 欄位，
例如 `complete` 或 `input_required`。JSON-RPC 錯誤是獨立的錯誤
回應，而非成功結果。請參閱
[通訊協定功能課程](../05-AdvancedTopics/mcp-protocol-features/README.md).

## 無狀態

每個通訊協定請求都是獨立完整的，不依賴先前的
初始化交握或通訊協定工作階段。應用程式仍可明確管理
狀態，例如透過經授權的控制代碼。無狀態並不表示
每項作業都可重複執行或可安全重試。

## 引導輸入

伺服器在回應中請求使用者提供額外輸入的方式。
主機會呈現請求並收集核准的輸入。在目前的
通訊協定中，這會使用 MRTR 模式，而非伺服器未經請求的回呼。

## 多次往返請求 (MRTR)

一種模式，伺服器會回傳 `input_required`，用戶端取得
所需的輸入，然後用戶端帶著輸入回應和不透明的請求狀態
重新提出作業請求。新請求仍必須經過授權。
請參閱官方的 [MRTR 定義](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## 擴充功能

MCP 中需明確支援相關功能才能選擇啟用的擴充項目。
並非所有主機或伺服器都會自動提供擴充功能。
例如 Tasks 和 MCP Apps；請參閱
[規格概覽](https://modelcontextprotocol.io/specification/2026-07-28).

## 工作

在選用的 Tasks 擴充功能中，長時間執行的作業會以控制代碼表示，
用戶端可使用此控制代碼檢查進度並取得結果。
這與一般工具呼叫或課程練習不同。
使用擴充功能前，請先閱讀 [核心概念](../01-CoreConcepts/README.md) 。

## 驗證

確認提出請求的是誰或什麼。例如，驗證憑證
可以確認呼叫者的身分。這與判斷該身分可以執行哪些
特定作業不同。

## 授權

判斷已驗證的呼叫者可以存取或執行哪些項目。授權應套用至每項
作業和要求的資源，而不只是在連線時檢查。
請從 [MCP 安全性](../02-Security/README.md).

## OAuth

使用存取權杖進行委派存取的架構。在 MCP 的 HTTP
授權流程中，MCP 伺服器是受保護的資源伺服器，而 MCP
用戶端會向授權伺服器取得權杖。OAuth 本身不是使用者
登入通訊協定；OpenID Connect 則增加了身分識別層。
請參閱 [MCP 授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
和 [OAuth 練習](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## 存取權杖

向受保護服務出示的憑證。伺服器必須驗證
權杖，包括其簽發者、預定接收對象、到期時間和適用的
權限。切勿記錄權杖，也不要為了省事而將供某服務使用的權杖轉交
給另一項服務。

## 範圍

透過授權流程請求或授予的具名權限。
範圍可以限制存取權，但不能取代對特定資料或
作業的檢查。只請求所需的權限。

## 程式碼交換證明金鑰 (PKCE)

一種 OAuth 保護機制，會將授權碼交換與
用戶端產生的祕密值（稱為程式碼驗證器）綁定。授權請求會傳送
衍生出的挑戰值；權杖請求則會證明呼叫者知道驗證器。
MCP 授權使用 S256 挑戰方法。

## JSON Web Token (JWT)

表示宣告的格式，常用於存取權杖。簽署過的 JWT
不會因為能解碼就自動可信：接受前請驗證其簽章、簽發者、
預定接收對象、到期時間和適用的權限。
請參閱 [簡易驗證](../03-GettingStarted/11-simple-auth/README.md).

## 用戶端 ID 中繼資料文件 (CIMD)

透過 HTTPS URL 以用戶端 ID 形式擷取的 OAuth 用戶端中繼資料文件。
授權伺服器會驗證文件及其中登錄的重新導向
位置。此文件描述用戶端，但不會授予資料存取權。
請參閱 [MCP 授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 動態用戶端註冊 (DCR)

一種以程式方式註冊用戶端的 OAuth 機制。DCR 已在
MCP 2026-07-28 中棄用；新的整合應視情況改用用戶端 ID 中繼資料文件
或預先註冊。
[比較範例](../02-Security/samples/cimd-dcr-auth/README.md)
保留了舊版流程供學習使用，並非新專案的預設做法。

## 提示注入

試圖引導模型或應用程式偏離預期指示的不可信內容。
擷取的網頁或工具結果可能含有此類內容。
請將外部文字視為資料，並在模型之外強制執行權限控管。
探索 [安全性控制](../02-Security/mcp-security-controls.md).

## 工具註解

工具的中繼資料提示，例如 `readOnlyHint`, `destructiveHint`或
`idempotentHint`。這些提示可協助用戶端說明或處理呼叫，但不是
安全性強制措施，也不能證明工具安全。

## 分頁

傳回有限大小的清單片段，並附上供後續頁面使用的游標。
這可限制回應大小，並讓用戶端按需取得其餘內容。
試試 [分頁](../04-PracticalImplementation/pagination/README.md).

## 檢索增強生成 (RAG)

一種應用程式模式，會擷取相關資訊並提供給
模型，再由模型生成答案。MCP 可以提供檢索工具或資料，
但不會定義或保證 RAG 管線的品質。
探索 [資料庫與 RAG 實驗課程](../11-MCPServerHandsOnLabs/README.md).

## 嵌入向量

內容的數值表示法，可用於相似度
搜尋等操作。相似度並不能證明結果正確，也不代表有權存取結果。
試試 [語意搜尋](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

已棄用的 MCP 功能，用於描述相關的檔案系統位置。
Roots 僅提供資訊，並非存取控制邊界。若要開發新功能，請透過工具引數、資源 URI 或伺服器組態傳入
核准的路徑，
並另外執行存取控制。

## Sampling

已棄用的 MCP 功能，伺服器可透過此功能要求用戶端
生成模型內容。這並不表示一般的模型生成已棄用。
若要整合新的伺服器端功能，請使用經明確授權的模型提供者
API；請參閱 [直接使用提供者生成內容](../05-AdvancedTopics/mcp-sampling/README.md).
官方的 [棄用登錄表](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
會區分已棄用與已移除的功能。

## Foundry Toolkit

Microsoft Foundry Toolkit for Visual Studio Code：可在編輯器中建置
及測試代理程式、模型與 MCP 伺服器的擴充功能。這是
開發工具，不是 MCP 端點，但可用來產生起始程式碼
以建置 [Foundry Toolbox](#foundry-toolbox)。它不是 [MCP 橋接器](#mcp-bridge).
試試 [Foundry Toolkit 課程](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
或閱讀 [Learn 概覽](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Microsoft Foundry 專案中的受控 MCP 端點。它為代理程式提供單一
端點，以使用多種工具，例如 MCP 伺服器、OpenAPI、A2A 和網頁搜尋，
並需要 Azure (付費資源)。標示為 `require_approval=always`
的工具不會阻止 `tools/call`；代理程式的程式碼必須先詢問使用者。
尚未測試與 MCP 2026-07-28 的相容性
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
比較 [Foundry Toolkit](#foundry-toolkit) 與 [MCP 橋接器](#mcp-bridge)，或
閱讀 [Toolbox 概覽](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP 橋接器

在本課程中，主控程式碼會將 MCP 伺服器提供的工具
以函式工具的形式提供給 Foundry 代理程式。主控端會檢查允許清單，並在每次呼叫前徵求你的核准，
再使用 MCP 用戶端執行呼叫並傳回結果。這是課程中的
模式，不是 Microsoft 產品，且不同於
[Foundry Toolbox](#foundry-toolbox) 與 [Foundry Toolkit](#foundry-toolkit).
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