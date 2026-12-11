# MCP 核心概念：主機、用戶端與伺服器

**上一頁:** [MCP 簡介](../00-Introduction/README.md) ·
**下一頁:** [2026-07-28 修訂版](./mcp-2026-07-28.md)

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![MCP 核心概念](../../../translated_images/zh-MO/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

選取上方圖片即可觀看可選的課程影片。影片可能展示
較早期的協定修訂版；有關目前的請求模型，請以本課程為準。

此 [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
為應用程式連接外部工具及
資料提供標準方式。大型語言模型 (LLM) 或會建議使用工具，但
是否傳送請求及分享哪些內容，均由應用程式決定。

**先修要求:** 請先閱讀 [簡介](../00-Introduction/README.md)。毋須具備
程式設計環境、帳戶或 MCP 使用經驗，即可完成這項
概念練習。

**預計所需時間:** 20–40 分鐘，不包括設定及下載時間。請閱讀
架構、伺服器原語、資訊流及重點整理，然後
完成練習。協定詳細內容及特定語言的程式碼屬於
可選參考資料；完成第一課伺服器課程後再回來閱讀。

## 須知術語

- **協定:** 用於交換訊息的一套共識規則。
- **主機:** 你使用的應用程式。其 <strong>用戶端</strong> 會向
  <strong>伺服器</strong>, 傳送 MCP 訊息；伺服器是提供功能的程式。
- **傳輸方式:** 訊息傳送的方式。標準輸入/輸出 (stdio) 用於連接
  本機程序；Streamable HTTP 則透過 HTTP 傳送訊息。
- **JSON-RPC:** 以 JSON 編寫請求及回應的一種格式。
  <strong>結構描述</strong> 描述資料形狀及限制的內容，例如工具輸入。
- **功能:** 受支援的功能。 <strong>探索</strong> 讓用戶端了解
  伺服器支援的內容； **URI** 則是資源的識別碼。
- **多輪往返請求 (MRTR):** 伺服器會傳回
  需要輸入的結果，而用戶端可按要求提供輸入並重試。

## 主要學習目標

完成本課程後，你將能夠：

- 理解 MCP 用戶端—伺服器架構。
- 辨識主機、用戶端及伺服器的角色與職責。
- 分析令 MCP 成為靈活整合層的核心功能。
- 了解 MCP 生態系統中的資訊流。
- 描述安全的工具請求，並透過例子檢視自己的理解。

## 深入了解 MCP 架構

MCP 生態系統以用戶端—伺服器模型為基礎。這種模組化結構讓 AI 應用程式能有效率地與工具、資料庫、API 及脈絡資源互動。讓我們逐一了解這個架構的核心組成部分。

MCP 的核心採用用戶端—伺服器架構，主機應用程式可連接多個伺服器：

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **MCP 主機**: 例如 VSCode、Claude Desktop、IDE 或希望透過 MCP 存取資料的 AI 工具
- **MCP 用戶端**: 維持一個邏輯關係的協定元件
  與伺服器之間；MCP `2026-07-28` 請求不依賴單一持續
  連線或工作階段
- **MCP 伺服器**: 輕量級程式，各自透過標準化的 Model Context Protocol 提供特定功能
- <strong>本機資料來源</strong>: 你的電腦檔案、資料庫及服務，MCP 伺服器可安全地存取這些內容
- <strong>遠端服務</strong>: 可透過互聯網存取的外部系統，MCP 伺服器可透過 API 連接這些系統。

MCP 規範是一項持續演進的標準，採用以日期為基礎的版本編號
(YYYY-MM-DD 格式)。目前的穩定協定版本為 **2026-07-28**
(截至 2026 年 12 月 3 日已核對)。請參閱
[2026-07-28 協定規範](https://modelcontextprotocol.io/specification/2026-07-28/).

> **目前版本:** MCP `2026-07-28` 透過移除
> 握手及協定層級的 `initialize` 工作階段 ID，令傳輸層
> 不保留狀態。它亦正式引入 Extensions 架構，並棄用
> Roots、Sampling 及 Logging，改用較新的模式。請參閱
> [MCP 有何變更：2026-07-28 規範](./mcp-2026-07-28.md)
> 以了解說明及遷移指引。以下可選的程式碼範例以
> 為目標版本 `2026-07-28`；版本課程會標示其歷史比較內容。

### 1. 主機

在 Model Context Protocol (MCP), **中，主機** 是 AI 應用程式，作為使用者與協定互動的主要介面。主機透過專用用戶端協調多個 MCP 伺服器，每個伺服器各有一個邏輯用戶端關係。主機例子包括：

- **AI 應用程式**: Claude Desktop、Visual Studio Code、Claude Code
- <strong>開發環境</strong>: 整合 MCP 的 IDE 及程式碼編輯器  
- <strong>自訂應用程式</strong>: 專為特定用途設計的 AI 代理及工具

<strong>主機</strong> 是負責協調 AI 模型互動的應用程式。它們會：

- **協調 AI 模型**: 執行或與 LLM 互動以產生回應，並協調 AI 工作流程
- <strong>管理用戶端關係</strong>: 為每個 MCP 建立並管理一個 MCP 用戶端
  伺服器，供主機使用
- <strong>控制使用者介面</strong>: 處理對話流程、使用者互動及回應顯示  
- <strong>執行安全管控</strong>: 控制權限、安全限制及驗證
- <strong>處理使用者同意</strong>: 管理使用者對資料分享及工具執行的批准

### 2. 用戶端

<strong>用戶端</strong> 是由主機為特定 MCP 伺服器建立的協定元件。這是邏輯上的一對一關係，並非要求建立
持續的網絡連線。在 MCP
中， `2026-07-28`每個請求都是
獨立完整的，並可由任何伺服器實例處理。

<strong>用戶端</strong> 是主機應用程式內的連接器元件。它們會：

- <strong>協定通訊</strong>: 傳送 JSON-RPC 2.0 請求，例如 `tools/call`, `resources/read`，以及 `prompts/get`；使用者的聊天訊息本身並不是 MCP 請求
- <strong>功能探索</strong>: 使用 `server/discover` 了解伺服器支援的
  協定版本、功能及擴充功能
- <strong>工具執行</strong>: 傳送經主機授權的工具呼叫，並將結果傳回主機
- <strong>即時更新</strong>: 選擇接收受支援的變更通知，使用 `subscriptions/listen`
- <strong>回應處理</strong>: 解碼協定結果；主機決定哪些內容會傳送至模型及使用者介面

### 3. 伺服器

<strong>伺服器</strong> 是向 MCP 用戶端提供脈絡、工具及功能的程式。伺服器可在本機執行 (（與主機位於同一部機器）) 或遠端執行 (（位於外部平台）)，並負責處理用戶端請求及提供結構化回應。伺服器透過標準化的 Model Context Protocol 提供特定功能。

<strong>伺服器</strong> 是提供脈絡及功能的服務。它們會：

- <strong>功能註冊</strong>: 註冊並提供可用的原語 (（資源、提示、工具）) 予用戶端
- <strong>請求處理</strong>: 接收並執行用戶端傳送的工具呼叫、資源請求及提示請求
- <strong>脈絡提供</strong>: 提供脈絡資訊及資料，以改善模型回應
- <strong>狀態管理</strong>: 在需要時，透過明確傳入的控制代碼維持應用程式狀態
  請求中；MCP `2026-07-28` 沒有協定層級的工作階段
- <strong>即時通知</strong>: 只向透過 `subscriptions/listen`選擇接收通知的用戶端傳送變更通知；與請求相關的進度會保留在原請求的回應串流中

任何人都可以開發伺服器，透過專門功能擴展模型的能力，並支援本機及遠端部署情境。

### 4. 伺服器原語

Model Context Protocol (MCP) 中的伺服器提供三種核心 <strong>原語</strong> ，界定用戶端、主機及語言模型之間豐富互動的基本構件。這些原語指定協定可提供的脈絡資訊類型及動作。

MCP 伺服器可提供以下三種核心原語的任意組合：

#### 資源

<strong>資源</strong> 是向 AI 應用程式提供脈絡資訊的資料來源。它們代表靜態或動態內容，可提升模型的理解及決策能力：

- <strong>脈絡資料</strong>: 供 AI 模型使用的結構化資訊及脈絡
- <strong>知識庫</strong>: 文件庫、文章、手冊及研究論文
- <strong>本機資料來源</strong>: 檔案、資料庫及本機系統資訊  
- <strong>外部資料</strong>: API 回應、網絡服務及遠端系統資料
- <strong>動態內容</strong>: 會因外部狀況而更新的即時資料

資源以 URI 識別，並支援透過 `resources/list` 進行探索，以及透過 `resources/read` 方法擷取：

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

這些 URI 是示意用的識別碼，並非存取相關系統的請求。
具參數的資源會透過 `resources/templates/list`.
主機選擇要納入模型脈絡的資源內容。

#### 提示

<strong>提示</strong> 是可重複使用的範本，有助整理與語言模型的互動。它們提供標準化的互動模式及範本化工作流程：

- <strong>範本式互動</strong>: 預先整理的訊息及對話開場白
- <strong>工作流程範本</strong>: 常見任務及互動的標準化流程
- <strong>少樣本範例</strong>: 供模型指令使用的範例式範本
- <strong>由主機選取的指令</strong>: 主機可納入模型脈絡的範本，並非讓伺服器凌駕主機系統指令的方式
- <strong>動態範本</strong>: 可按特定脈絡調整的具參數提示

提示支援變數替換，並可透過 `prompts/list` 探索及擷取 `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

這只是示意範本文字，並非 MCP 線路訊息，也不是必須採用的
插值語法。伺服器負責實作引數替換；使用者
通常透過主機選擇提示。

#### 工具

<strong>工具</strong> 是模型可建議使用的可執行函式。主機會執行政策及同意檢查，然後由其 MCP 用戶端向伺服器傳送呼叫。工具代表 MCP 生態系統中的「動詞」：

- <strong>可執行函式</strong>: 模型可使用特定參數呼叫的個別操作
- <strong>外部系統整合</strong>: API 呼叫、資料庫查詢、檔案操作及計算
- <strong>獨特識別</strong>: 每項工具都有獨特名稱、描述及參數結構描述
- **結構化輸入/輸出**: 工具接受經驗證的參數，並傳回具結構及型別的回應
- <strong>動作能力</strong>: 讓模型能執行現實世界的操作及擷取即時資料

工具使用 JSON Schema 定義，以驗證參數，並透過 `tools/list` 探索及透過 `tools/call`執行。工具亦可包含 <strong>圖示</strong> 作為額外中繼資料，讓使用者介面顯示效果更佳。

<strong>工具註釋</strong>: 工具支援描述預期行為的行為註釋 (例如 `readOnlyHint`, `destructiveHint`) 。這些是不受信任的提示，並非權限授予或安全證明。

以下概念性工具定義屬於協定資料，並非 SDK 註冊呼叫：

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

伺服器會在其實作中驗證引數，並套用任何省略引數的預設值；JSON Schema
註釋 `default` 不會填入值。
將 MCP 工具轉換為模型供應商格式時，請保留完整的
`inputSchema`，包括 `$defs`、參照及組合關鍵字。不要
只根據 `properties` 及 `required`重建結構描述。如果供應商
不支援某項結構描述功能，請說明該限制，而非悄悄刪除
限制。即使主機亦會驗證，仍須保留伺服器端驗證。
請參閱最後的 [工具結構描述規則](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## 用戶端原語

在 Model Context Protocol (MCP), **中，用戶端** 可提供原語，讓伺服器向主機應用程式要求額外功能。這些用戶端原語可支援更豐富、更互動的伺服器實作，讓伺服器存取 AI 模型功能及使用者互動。

### Sampling

> **在 MCP 中已棄用 `2026-07-28`:** Sampling 仍可用於
> 相容性，但新的實作應直接整合 LLM 供應商 API。它可能會在 2027 年 7 月 28 日或之後
> 發布的首個規範修訂版中移除。請參閱
> 。
> [MCP 有何變更：2026-07-28 規範](./mcp-2026-07-28.md).

**Sampling** 讓伺服器可向用戶端的 AI 應用程式要求語言模型補全。這項原語讓伺服器無須內置自己的模型依賴項，即可使用 LLM 功能：

- <strong>不依賴模型的存取方式</strong>: 伺服器可要求補全，而無須加入 LLM SDK 或管理模型存取
- **以請求為範圍的 AI**: 伺服器可在處理受支援的用戶端請求時要求補全，但須符合主機政策
- **遞迴 LLM 互動**: 支援伺服器需要 AI 協助處理工作的複雜情境
- <strong>動態內容生成</strong>: 讓伺服器可使用主機的模型建立脈絡式回應
- <strong>工具呼叫支援</strong>: 伺服器可包含 `tools` 及 `toolChoice` 參數，讓用戶端的模型在 Sampling 期間呼叫工具

在此修訂版中，相容性 Sampling 會將 `sampling/createMessage` 嵌入至
一個 `InputRequiredResult`中；它並非獨立的伺服器至用戶端 RPC。

### Roots

> **在 MCP 中已棄用 `2026-07-28`:** Roots 仍可用於
> 相容性，但新的實作應透過以下方式傳遞目錄或檔案
> 工具參數、資源 URI 或伺服器設定。根目錄功能符合移除資格
> ，可在 2027 年 7 月 28 日或之後發布的首個規格修訂版中移除。請參閱
> 《MCP 有哪些變更：2026-07-28 規格》
> [MCP 有哪些變更：2026-07-28 規格](./mcp-2026-07-28.md).

<strong>根目錄</strong> 為用戶端提供標準化方式，以識別與伺服器相關的檔案系統
位置：

- <strong>檔案系統提示</strong>: 識別與請求相關的目錄和檔案
- <strong>獨立授權</strong>: 不會授予存取權或強制執行安全邊界
- <strong>按請求提供能力</strong>: 用戶端會在請求中繼資料中宣告支援根目錄功能
- **以 URI 為基礎的識別**: 根目錄使用 `file://` URI 識別可存取的目錄和檔案

在 MCP `2026-07-28`中，伺服器會透過 `roots/list` ，在處理受支援的用戶端請求時提出要求。用戶端
`InputRequiredResult` 會在重試原始請求時傳回根目錄。
當用戶端重試原始請求時，便會傳回根目錄。

### 徵詢

<strong>徵詢</strong> 讓伺服器能透過用戶端介面向用戶要求更多資料或確認：

- <strong>用戶輸入請求</strong>: 伺服器可在執行工具時按需要要求更多資料
- <strong>確認對話框</strong>: 要求用戶批准敏感或影響重大的操作
- <strong>互動工作流程</strong>: 讓伺服器建立逐步進行的用戶互動
- <strong>動態收集參數</strong>: 在執行工具時收集缺少或可選的參數

徵詢會使用 `elicitation/create` 方法，在
`InputRequiredResult` 中透過用戶端介面收集用戶輸入。
主機必須宣告相關的徵詢能力。用戶可以拒絕
或取消，伺服器不得假設用戶會重試。表單徵詢
不得收集密碼、權杖或其他敏感憑證。

**URL 模式徵詢**: 伺服器可要求用戶在帶外網頁進行互動。
主機會向用戶展示目的地以供檢視；完成該互動
本身並不代表已獲授權執行無關的工具操作。在此
修訂版中，用戶端會透過重試原始請求得知結果，而非
透過 `notifications/elicitation/complete`.

### 記錄

> **已在 MCP 中棄用 `2026-07-28`:** 記錄仍可用於
> 相容性，但新實作應使用 `stderr` 搭配 stdio 的結構化可觀測性，以及
> OpenTelemetry。記錄符合移除資格，
> 可在 2027 年 7 月 28 日或之後發布的首個規格修訂版中移除。請參閱
> [MCP 有哪些變更：2026-07-28 規格](./mcp-2026-07-28.md).

<strong>記錄</strong> 讓伺服器向用戶端傳送結構化記錄訊息，以供偵錯、監察及掌握營運狀況：

- <strong>偵錯支援</strong>: 讓伺服器提供詳細的執行記錄，以便排解問題
- <strong>營運監察</strong>: 向用戶端傳送狀態更新和效能指標
- <strong>錯誤報告</strong>: 提供詳細的錯誤背景資料和診斷資訊
- <strong>審核追蹤記錄</strong>: 建立完整的伺服器操作和決策記錄

相容性記錄要求 `io.modelcontextprotocol/logLevel` 位於
原始請求的 `_meta`；若沒有此項，伺服器不得發出
`notifications/message`. `logging/setLevel` 已移除。切勿將診斷
記錄寫入 stdio 伺服器的 stdout，該輸出串流只供協定訊息使用。

## MCP 中的資訊流

模型上下文協定 (MCP) 定義主機、用戶端、伺服器和模型之間的結構化資訊流。了解此資訊流，有助釐清如何處理用戶請求，以及如何將外部工具和資料整合至模型回應中。

- <strong>主機建立用戶端</strong>
  主機會使用 stdio 或 Streamable HTTP（兩種標準傳輸方式）為伺服器建立協定用戶端。自訂傳輸方式需要明確協議；WebSocket 並非標準 MCP 傳輸方式。

- <strong>版本和能力探索</strong>
  用戶端可呼叫 `server/discover` 以了解伺服器支援的版本和能力。每項請求都會在 `_meta`中攜帶其版本和用戶端能力；初始化握手不會建立工作階段。

- <strong>用戶請求</strong>  
  用戶與主機互動 (例如輸入提示或指令)。主機負責協調模型對話；MCP 用戶端不會取代主機，也不會代表主機呼叫模型。

- <strong>使用資源或工具</strong>  
  - 用戶端可向伺服器請求更多上下文或資源 (例如檔案、資料庫項目或知識庫文章) 以豐富模型的理解。
  - 如果模型提出使用工具 (例如擷取資料或進行計算)，主機會在其用戶端將名稱和引數傳送至伺服器前，檢查權限和任何所需的批准。

- <strong>伺服器執行</strong>  
  伺服器收到資源或工具請求後，會執行所需操作 (例如執行函式、查詢資料庫或擷取檔案)，再以結構化格式將結果傳回用戶端。

- <strong>產生回應</strong>  
  用戶端會將協定結果傳回主機。主機會將伺服器內容視為不可信資料，並決定要在模型互動中納入哪些內容。

- <strong>呈現結果</strong>  
  主機會向用戶呈現模型回應，以及相關的工具或資源結果。MCP 不會標準化模型供應商 API 或主機的用戶介面。

此資訊流讓 MCP 能透過順暢連接模型與外部工具和資料來源，支援進階、互動式且具上下文感知能力的 AI 應用程式。

## 協定架構和層次

MCP 由兩個不同的架構層次組成，兩者協同運作，提供完整的通訊框架：

### 資料層

此 <strong>資料層</strong> 以 **JSON-RPC 2.0** 為基礎，實作核心 MCP 協定。此層定義訊息結構、語義和互動模式：

#### 核心元件

- **JSON-RPC 2.0 協定**: 所有通訊均使用標準化的 JSON-RPC 2.0 訊息格式，以傳送方法呼叫、回應和通知
- <strong>版本管理和探索</strong>: 按每項請求宣告協定版本和用戶端能力； `server/discover` 則會顯示伺服器支援項目
- <strong>伺服器原語</strong>: 讓伺服器透過工具、資源和提示提供核心功能
- <strong>用戶端輸入</strong>: 使用 MRTR 進行用戶徵詢 (要求額外輸入)；Sampling 和 Roots 則仍是已棄用的相容性功能
- <strong>通知</strong>: 將選擇加入的變更訂閱與請求相關的進度分開處理

#### 主要特點

- <strong>協定版本協商</strong>: 採用以日期為基礎的版本編號 (YYYY-MM-DD) 以確保相容性
- <strong>能力探索</strong>: 用戶端可探索伺服器能力，並在每項請求中宣告自身能力
- <strong>明確的應用程式狀態</strong>: 狀態會透過一般引數指定，例如由伺服器建立的購物籃識別碼，而非隱藏的協定工作階段；識別碼絕不能取代授權

### 傳輸層

此 <strong>傳輸層</strong> 負責管理 MCP 參與方之間的通訊通道、訊息框架和驗證：

#### 支援的傳輸機制

1. **STDIO 傳輸**:
   - 使用以換行符分隔的 JSON-RPC，透過標準輸入/輸出進行直接程序通訊
   - 適用於同一部電腦上的本機程序，無須 HTTP 監聽器
   - 常用於本機 MCP 伺服器實作

2. **Streamable HTTP 傳輸**:
   - 使用 HTTP POST 傳送用戶端至伺服器的訊息  
   - 傳回 JSON 或按請求範圍限定的 Server-Sent Events (SSE) 回應，即透過 HTTP 傳送的事件串流；HTTP 用戶端必須同時支援兩者
   - 支援透過網絡與遠端伺服器通訊
   - 對受保護的遠端伺服器使用 MCP 的 OAuth 授權規格
   - 沒有獨立的 GET 事件串流；選擇接收的變更會使用 POST `subscriptions/listen` 回應串流

#### 傳輸抽象層

傳輸層將通訊細節與資料層抽象分隔，讓所有傳輸機制都能使用相同的 JSON-RPC 2.0 訊息格式。此抽象讓應用程式能在本機和遠端伺服器之間順暢切換。

### 安全考量

MCP 實作必須遵守多項關鍵安全原則，確保所有協定操作均安全、可信且穩妥：

- <strong>用戶同意和控制</strong>: 存取任何資料或執行任何操作前，必須取得用戶明確同意。用戶應能清楚掌控分享哪些資料及授權哪些操作，並透過直觀的用戶介面檢視及批准相關活動。

- <strong>資料私隱</strong>: 只有在取得明確同意後，才可公開用戶資料，並且必須透過適當的存取控制予以保護。MCP 實作必須防止未經授權的資料傳輸，並確保所有互動過程中均維持私隱。

- <strong>工具安全</strong>: 讓可用工具及其呼叫過程清晰可見，確保用戶可拒絕使用，並確認敏感或後果重大的操作。MCP 不要求每次呼叫都另設確認對話框。即使用戶已透過主機批准呼叫，伺服器端仍須進行授權。

這些屬於實作責任，並非僅因
使用 MCP 而自動獲得的保障。使用 HTTP 時，請驗證 `Origin`，將本機開發監聽器綁定至
loopback，並驗證受保護的請求。請參閱
[傳輸安全要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## 程式碼範例：主要元件

以下完整的 stdio 伺服器會公開一個 `add` 工具。算術運算讓範例保持
確定性：不需要天氣 API、憑證或模型供應商帳戶。
每個 SDK 都會處理框架、探索、每項請求的中繼資料和結果封套。
請使用已設定為 MCP 的用戶端 `2026-07-28`，而非僅支援 `initialize`的用戶端。
這些是參考實作，並非完成概念
練習的先決條件。如需逐步設定指引，請執行
[第一個伺服器課程](../03-GettingStarted/01-first-server/README.md) ；
該課程會提供環境和測試工作流程。

### .NET：屬性和依賴項注入

使用 .NET SDK 10 建立主控台專案，並加入指定版本的套件：

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

將 `Program.cs` 替換為：

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

使用 `dotnet build`建置。將 MCP 用戶端設定為啟動 `dotnet` ，並以
已編譯的 `ConceptsServer.dll` 路徑作為引數。請使用已編譯的 DLL，
而不要使用 `dotnet run` ，以免建置輸出干擾 stdout。
屬性會描述工具；.NET 泛型主機則負責註冊工具，並管理
伺服器程序的關閉。這項 .NET 主機抽象並非課程前文
所述的 AI 主機。
明確指定的協定版本會拒絕舊版初始化。

來源： [C# SDK v2.4.0 快速入門](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
及 [協定版本選項](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java：現代伺服器功能

Java SDK 將現代協定分拆為
`io.modelcontextprotocol.modern`。工具功能同時提供清單操作
和名稱查詢；傳輸層會提供協定服務，無須初始化
握手。

使用 JDK 25 和 Maven 建立空白專案目錄，並將以下內容放入
`pom.xml` 其中：

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

建立 `src/main/java` 目錄，並在專案中將以下內容儲存為
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

建置類別並複製其執行階段依賴項：

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

設定用戶端以啟動 `java` 並帶上引數 `-cp`,
`target/classes;target/dependency/*`及 `AddServer`，並將專案
目錄設為其工作目錄。在 Linux 和 macOS 上，請使用 `:` 代替
`;` 作為類別路徑分隔符。此功能會在執行
處理常式前驗證引數。使用 `start().block()` 讓程序保持運行，直至 stdin 關閉。

如需以框架為基礎的 Java 專案和建置指示，請使用
[第一個伺服器 Java 解決方案](../03-GettingStarted/01-first-server/solution/java/README.md).
來源： [現代 stdio 伺服器測試夾具](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
及 [已驗證的工具功能](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python：型別提示和裝飾器

使用 Python 3.13.17 和官方 `mcp` 套件，而非另一個獨立的
第三方 `fastmcp` 套件：

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

使用支援 `--python`的近期 pip 執行安裝指令，或
啟用 `.venv` 並執行 `python -m pip install "mcp==2.3.0"`.
將以下內容儲存為 `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

設定用戶端以啟動虛擬環境中的 Python 解譯器，
並提供絕對 `server.py` 路徑。型別提示會產生引數結構描述；
裝飾器則會註冊函式。此伺服器支援現代請求；
SDK 亦支援舊版用戶端，因此在檢視本課程時，請明確將用戶端設定為
`2026-07-28` 。

來源： [Python SDK v2.3.0 最小伺服器](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
及 [伺服器實作](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript：結構描述和伺服器工廠

使用 Node.js 26.14.0。在空白目錄中，安裝模組化伺服器
套件和 Zod：

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

將以下內容儲存為 `server.mjs` (； `.mjs` 此副檔名會啟用 ES 模組):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

設定用戶端以啟動 `node` ，並提供絕對 `server.mjs` 路徑。
`registerTool` 會將經驗證的結構描述與其實作配對。
`serveStdio` 會選用現代服務模式；在此 SDK 中，直接將伺服器連接至
`StdioServerTransport` 屬於舊版做法，即使已設定版本
亦然。 `legacy: "reject"` 可防止意外回退。

來源： [TypeScript SDK v2.4.0 註冊範例](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
及 [現代 stdio 入口點](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### 嘗試在不同語言中執行相同操作

如果你已設定好現代用戶端，請傳送 `server/discover`，然後 `tools/list`，並呼叫 `add`
並傳入 `{"a": 2, "b": 3}`。結果應代表 `5`。各 SDK 對
原始值結果的處理方式可能不同，因此請檢查 `content` 以及（如有）
`structuredContent` 而不要假設每個 SDK 都會傳回完全相同的文字。
另外，請傳入非數字引數，並確認操作會失敗，而非產生
成功的總和。請檢查服務探索所支援的版本，以及實際請求
中繼資料：程序正在執行本身並不能證明它提供哪個協定。

四個內嵌伺服器都使用 stdio，並等待用戶端輸入；在
一般終端機中執行其中一個，不會輸出聊天回覆。標準輸出只應用於
MCP 訊息，診斷資訊則使用標準錯誤輸出。如果用戶端無法啟動
伺服器，請檢查可執行檔、指令碼或 DLL 的絕對路徑、工作
目錄，以及已安裝的 SDK 版本。如果服務探索失敗，請檢查
用戶端是否使用 `2026-07-28` 而非較舊的初始化交握程序。
請檢查伺服器的標準錯誤輸出，而不要假設正在執行的程序有
回應。如需循序引導式的用戶端教學，請參閱
[用戶端課程](../03-GettingStarted/02-client/README.md).

## 安全與授權

MCP 包含多種內置概念和機制，用以在整個協定中管理安全與授權：

1. <strong>工具權限控制</strong>:  
  用戶端可指定模型在每個請求或工作流程中可以使用哪些工具。
  這可減少模型意外接觸資料的風險，但並非伺服器端的存取
  控制。伺服器必須在每個請求中獨立授權呼叫者。

2. <strong>驗證</strong>:  
  受保護的遠端伺服器須遵循 MCP OAuth 授權規範。
  請驗證持有人權杖是否適用於預期資源，並區分
  驗證 (誰正在呼叫) 與授權 (他們可以執行哪些操作).

3. <strong>驗證輸入</strong>:  
  每項工具都會定義預期類型和限制，伺服器必須在執行前
  驗證引數。單靠結構描述驗證並不能防止注入攻擊：
  實作時應使用參數化資料庫查詢、安全的子程序 API，以及明確的路徑
  界限。

4. <strong>速率限制</strong>:  
  為防止濫用並確保公平使用伺服器資源，MCP 伺服器可以
  對工具呼叫和資源存取實施速率限制。速率限制可以按使用者、
  憑證、操作或全域套用。

結合這些機制，MCP 為語言模型與外部工具和資料來源的整合提供安全基礎，同時讓使用者和開發人員能精細控制存取和使用情況。

## 協定訊息與通訊流程

MCP 通訊使用結構化的 **JSON-RPC 2.0** 訊息，促進主機、用戶端與伺服器之間清晰可靠的互動。協定會為不同類型的操作定義特定訊息模式：

### 核心訊息類型

#### 請求中繼資料與服務探索

- <strong>每個請求的中繼資料</strong>: 每個 `2026-07-28` 請求都是獨立完整的。
  中的協定版本和用戶端能力 `_meta` 均為必填。用戶端
  識別資料 (`clientInfo`) 則屬於 SHOULD：本課程的範例會按
  慣例傳送此資料，並接受不含此資料的請求。這三項都是用戶端
  自行聲明的資訊，而非驗證資料；切勿以此作為授權請求的依據。
  以下 `identity-is-optional` 步驟會在
  [3.17 線上記錄](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  中測試這一點。
- **`server/discover` 請求**: 取得受支援的協定版本、伺服器
  識別資料、能力，以及用戶端所需的擴充功能。
- **Streamable HTTP 標頭**: HTTP 請求會包含 `MCP-Protocol-Version` 及
  `Mcp-Method`; `tools/call`, `resources/read`，亦包括 `prompts/get` 亦會包含
  `Mcp-Name`，與本文中的 `name` 或資源 `uri`相符。協定標頭
  必須與本文的版本中繼資料一致。

該 `initialize`/`notifications/initialized` 交握程序及協定層級的工作階段 ID 屬於較早的協定修訂版本，
並非 MCP 的一部分 `2026-07-28`.

#### 服務探索訊息

- **`tools/list` 請求**: 探索伺服器提供的工具
- **`resources/list` 請求**: 列出可用資源 (資料來源)
- **`prompts/list` 請求**: 取得可用的提示範本

#### 執行訊息

- **`tools/call` 請求**: 使用提供的參數執行特定工具
- **`resources/read` 請求**: 取得特定資源的內容
- **`prompts/get` 請求**: 取得附有可選參數的提示範本

#### 用戶端輸入請求

- **`elicitation/create`**: 伺服器透過用戶端要求使用者輸入
  介面，並在處理用戶端請求時取得輸入。
- **`sampling/createMessage`**: 已棄用的伺服器 LLM 完成請求。
- **`roots/list`**: 已棄用的伺服器用戶端檔案系統根目錄請求。

根據 `2026-07-28`，伺服器向用戶端發出的輸入請求會採用多輪往返
`InputRequiredResult` 模式，而非依賴持續存在的工作階段。

#### 通知訊息

變更通知必須使用受支援的 `subscriptions/listen` 請求，並附有
相應的選擇加入篩選條件及確認回覆。通知不會廣播
給每個已連線的用戶端：

- **`notifications/tools/list_changed`**: 伺服器通知用戶端工具有變更
- **`notifications/resources/list_changed`**: 伺服器通知用戶端資源有變更  
- **`notifications/prompts/list_changed`**: 伺服器通知用戶端提示有變更

與請求關聯的 `notifications/progress` 需要用戶端提供進度權杖，並且會與其原始請求保持關聯，而非
與變更訂閱串流關聯。已完成且可快取的服務探索、清單及
資源讀取結果必須包含
以及 `ttlMs` ；請按照所公布的 `cacheScope`新鮮度要求，並按授權情境隔離私人快取，而不只是按
使用者隔離。請勿快取 MRTR 中間結果，亦勿快取攜帶
或
`inputResponses` 的重試結果。請參閱 `requestState`訂閱
[與](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
快取 [訊息結構](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### 所有 MCP 訊息均遵循 JSON-RPC 2.0 格式，包含：

請求訊息

- <strong>包含</strong>: 及 `id` ；現代 MCP 請求亦必須包含 `method`，即使基礎 JSON-RPC 規範將其列為 `params._meta`可選項 `params` 回應訊息
- <strong>包含</strong>: ，以及以下其中一項： `id` 或 `result` 通知訊息 `error`  
- <strong>包含</strong>: 及可選的 `method` 不會有 `params` (或預期回應 `id` 成功結果物件亦必須包含)

，用於最終 `resultType`: `"complete"` 結果；或
用於 MRTR 中間結果。若缺少 `"input_required"` ，只可將其視為
`resultType` 來自較早協定修訂版本的伺服器；2026-07-28 版本的伺服器必須傳送此資料。用戶端必須將 `"complete"` 無法識別的值視為無效。協定錯誤
會使用 JSON-RPC
`resultType` ；工具執行失敗則可表現為已完成的
工具結果，並包含 `error`。切勿將兩者視為成功輸出。
這種結構化通訊可確保互動可靠、可追蹤且可擴充，支援即時更新、工具串接及穩健的錯誤處理等進階情境。 `isError: true`Tasks 擴充功能

在 MCP

### 中，Tasks 是官方擴充功能，而非實驗性

核心功能。它採用重新設計的 `2026-07-28`，以及
生命週期； `tasks/get`, `tasks/update`已移除。實驗性的
`tasks/cancel` Tasks API 與此擴充功能不具向後相容性。請參閱 `tasks/list` 《MCP 的變更：2026-07-28 規範》
`2025-11-25` Tasks
[提供持久執行包裝層，用於延後擷取結果及](./mcp-2026-07-28.md).

**狀態追蹤：** 長時間執行的操作
追蹤耗時的運算、工作流程自動化及批次處理

- <strong>延後的結果</strong>: 輪詢工作狀態，並在操作完成時擷取結果
- <strong>狀態追蹤</strong>: 透過已定義的生命週期狀態監察工作進度
- <strong>多步驟操作</strong>: 支援跨越多次互動的複雜工作流程
- **Tasks 會包裝標準 MCP 請求，讓無法即時完成的操作可以採用非同步執行模式。**: 重點摘要

架構

## MCP 採用用戶端—伺服器架構，由主機管理與伺服器的多個用戶端連線

- <strong>參與者</strong>: 生態系統包括主機
- **AI 應用程式**: 、用戶端 (協定連接器)，以及伺服器 (能力提供者)傳輸機制 (通訊支援 stdio)
- <strong>本機</strong>: 及 Streamable (HTTP) 遠端
  移除了獨立的 GET 事件串流 (核心基本元素); `2026-07-28` 伺服器提供工具
- <strong>可執行的函式</strong>: 、資源 (資料來源)及提示 (範本)用戶端基本元素 (Elicitation 支援使用者輸入；Sampling 和)
- **Roots 則僅以已棄用的相容性功能保留**: 擴充功能
  官方 Tasks 擴充功能提供持久執行
- **包裝層，適用於長時間執行的操作**: 協定基礎
  以 JSON-RPC 2.0 為基礎，並採用日期版本控制
- **目前版本：**: 即時功能
  (支援選擇加入的變更訂閱，以及與請求關聯的進度通知 `2026-07-28`)
- <strong>安全優先</strong>: 明確的使用者同意、資料私隱保護及安全傳輸均為核心要求
- <strong>練習</strong>: 無須安裝任何內容即可練習：

## 使用者要求助理將 2 和 3 相加。請指出此情境中的主機、用戶端、伺服器、

工具、輸入及結果。

1. 指出主機在執行可能帶來重大影響的工具呼叫前應採取的一項行動。
   設計一個適用於你所在領域的工具。寫出其名稱、輸入參數、
2. 預期輸出，以及模型可能建議使用該工具的情境。
3. 檢查你的答案
   助理應用程式是主機，其 MCP 元件

**是用戶端，而計算器程式是伺服器。其:** 工具
接收 `add` 及
，並傳回 `2` 。如果操作敏感或可能帶來重大影響，主機應顯示該操作並要求 `3` 確認；伺服器仍必須授權該請求。你自行設計的工具，答案會因人而異。 `5`接下來
繼續閱讀
2026-07-28 修訂版

---

## 以了解

目前的請求模型，並辨識較舊的範例。然後建立一個 [首個伺服器](./mcp-2026-07-28.md) 。
安全課程
[會接續入門實作](../03-GettingStarted/01-first-server/README.md)內容。
[安全課程](../02-Security/README.md) 接續入門實作
系列。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->