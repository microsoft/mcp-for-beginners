# MCP 核心概念：主機、用戶端及伺服器

**上一頁:** [MCP 簡介](../00-Introduction/README.md) ·
**下一頁:** [2026-07-28 修訂版](./mcp-2026-07-28.md)

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![MCP 核心概念](../../../translated_images/zh-MO/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

選取上方圖片即可觀看選修課程影片。影片可能展示較
早期的協定修訂版；如要了解目前的請求模型，請以本課程為準。

《 [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
為應用程式連接外部工具及
資料提供標準方式。大型語言模型（ (LLM) ）可能會建議使用某項工具，但
是否傳送請求及分享哪些資料，則由應用程式決定。

**先修要求:** 請閱讀 [簡介](../00-Introduction/README.md)。本概念練習毋須
程式設計環境、帳戶或 MCP 使用經驗。
。

**預計時間:** 20–40 分鐘，不包括設定及下載時間。請閱讀
架構、伺服器原語、資訊流及重點摘要，然後
完成練習。協定詳情及特定語言的程式碼屬
選讀參考資料；完成第一個伺服器課程後再回來閱讀。

## 須知術語

- **協定:** 用於交換訊息的一套約定規則。
- **主機:** 你使用的應用程式。其 <strong>用戶端</strong> 會向
  <strong>伺服器</strong>, 傳送 MCP 訊息；伺服器是提供功能的程式。
- **傳輸:** 訊息的傳送方式。標準輸入/輸出 (stdio) 用來連接
  本機程序；Streamable HTTP 則透過 HTTP 傳送訊息。
- **JSON-RPC:** 以 JSON 編寫的請求及回應格式。
  <strong>結構描述</strong> 用於描述資料的形態及限制，例如工具輸入。
- **功能:** 受支援的功能。 <strong>探索</strong> 讓用戶端了解
  伺服器支援甚麼； **URI** 則是資源的識別碼。
- **多輪往返請求 (MRTR):** 指伺服器回傳
  需要輸入的結果，而用戶端可按要求提供輸入並重試的請求。

## 主要學習目標

完成本課程後，你將能夠：

- 了解 MCP 用戶端－伺服器架構。
- 識別主機、用戶端及伺服器的角色與職責。
- 分析令 MCP 成為靈活整合層的核心功能。
- 了解 MCP 生態系統中的資訊流。
- 描述安全的工具請求，並透過例子檢視自己的理解。

## 深入了解 MCP 架構

MCP 生態系統以用戶端－伺服器模型為基礎。這種模組化結構讓 AI 應用程式能有效地與工具、資料庫、API 及脈絡資源互動。讓我們將這個架構拆解為幾個核心組成部分。

MCP 的核心採用用戶端－伺服器架構，主機應用程式可連接多個伺服器：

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

- **MCP 主機**: 例如 VSCode、Claude Desktop、IDE 或 AI 工具等，透過 MCP 存取資料的程式
- **MCP 用戶端**: 維持一個邏輯關係的協定元件
  與伺服器之間；MCP `2026-07-28` 請求不依賴單一持續存在的
  連線或工作階段
- **MCP 伺服器**: 透過標準化的 Model Context Protocol 各自提供特定功能的輕量程式
- <strong>本機資料來源</strong>: MCP 伺服器可安全存取的電腦檔案、資料庫及服務
- <strong>遠端服務</strong>: 可透過互聯網存取，並可由 MCP 伺服器透過 API 連接的外部系統。

MCP 規格是一項持續演進的標準，採用以日期為基礎的版本編號
(YYYY-MM-DD 格式)。目前穩定的協定版本為 **2026-07-28**
(截至 2026 年 12 月 3 日已核實)。請參閱
[2026-07-28 協定規格](https://modelcontextprotocol.io/specification/2026-07-28/).

> **目前版本:** MCP `2026-07-28` 透過移除
> 交握及協定層級的 `initialize` 工作階段 ID，令傳輸層
> 不再具備狀態。此版本亦將 Extensions 架構正式化，並淘汰
> Roots、Sampling 及 Logging，改用較新的模式。請參閱
> [MCP 有何變更：2026-07-28 規格](./mcp-2026-07-28.md)
> 以了解相關說明及遷移指引。以下選讀程式碼範例的目標版本為
> ；版本課程會標示其歷史比較內容。 `2026-07-28`。

### 1. 主機

在 Model Context Protocol（ (MCP), **）中，主機** 是 AI 應用程式，作為用戶與協定互動的主要介面。主機透過專用用戶端協調多個 MCP 伺服器，每個伺服器各有一個邏輯用戶端關係。主機的例子包括：

- **AI 應用程式**: Claude Desktop、Visual Studio Code、Claude Code
- <strong>開發環境</strong>: 整合 MCP 的 IDE 及程式碼編輯器  
- <strong>自訂應用程式</strong>: 專為特定用途而建的 AI 代理及工具

<strong>主機</strong> 是協調 AI 模型互動的應用程式。它們會：

- **協調 AI 模型**: 執行或與 LLM 互動，以產生回應及協調 AI 工作流程
- <strong>管理用戶端關係</strong>: 為每個 MCP 伺服器建立及管理一個用戶端
  供主機使用
- <strong>控制用戶介面</strong>: 處理對話流程、用戶互動及回應呈現  
- <strong>執行安全管控</strong>: 控制權限、安全限制及驗證
- <strong>處理用戶同意</strong>: 管理用戶對資料分享及工具執行的批准

### 2. 用戶端

<strong>用戶端</strong> 是由主機為特定 MCP 伺服器建立的協定元件。這是邏輯上的一對一關係，並不表示必須維持
持續的網絡連線。在 MCP
中 `2026-07-28`，每個請求都是
獨立完整的，並可由任何伺服器執行個體處理。

<strong>用戶端</strong> 是主機應用程式內的連接元件。它們會：

- <strong>協定通訊</strong>: 傳送 JSON-RPC 2.0 請求，例如 `tools/call`, `resources/read`及 `prompts/get`；用戶的聊天訊息本身並不是 MCP 請求
- <strong>功能探索</strong>: 使用 `server/discover` 了解伺服器支援的
  協定版本、功能及擴充功能
- <strong>工具執行</strong>: 傳送經主機授權的工具呼叫，並將結果傳回主機
- <strong>即時更新</strong>: 選擇接收受支援的變更通知 `subscriptions/listen`
- <strong>回應處理</strong>: 解碼協定結果；主機決定哪些內容會送達模型及用戶介面

### 3. 伺服器

<strong>伺服器</strong> 是向 MCP 用戶端提供脈絡、工具及功能的程式。伺服器可在本機執行 (（與主機位於同一部機器）) 或在遠端執行 (（位於外部平台）)，並負責處理用戶端請求及提供結構化回應。伺服器透過標準化的 Model Context Protocol 提供特定功能。

<strong>伺服器</strong> 是提供脈絡及功能的服務。它們會：

- <strong>功能註冊</strong>: 註冊並公開可用的原語 (（資源、提示、工具）) 予用戶端
- <strong>請求處理</strong>: 接收並執行用戶端的工具呼叫、資源請求及提示請求
- <strong>提供脈絡</strong>: 提供脈絡資訊及資料，以改善模型回應
- <strong>狀態管理</strong>: 透過明確傳遞的控制代碼維持應用程式狀態
  （在請求中按需要傳遞）；MCP `2026-07-28` 沒有協定層級的工作階段
- <strong>即時通知</strong>: 只向透過 `subscriptions/listen`選擇接收通知的用戶端傳送變更通知；與請求相關的進度會保留在原始請求的回應串流中

任何人均可開發伺服器，透過專門功能擴展模型能力；伺服器亦支援本機及遠端部署。

### 4. 伺服器原語

Model Context Protocol（ (MCP) ）中的伺服器提供三種核心 <strong>原語</strong> ，它們定義了用戶端、主機及語言模型進行豐富互動的基本構件。這些原語規定了透過協定可用的脈絡資訊及動作類型。

MCP 伺服器可公開以下三種核心原語的任何組合：

#### 資源

<strong>資源</strong> 是向 AI 應用程式提供脈絡資訊的資料來源。它們代表可增進模型理解及決策能力的靜態或動態內容：

- <strong>脈絡資料</strong>: 供 AI 模型使用的結構化資訊及脈絡
- <strong>知識庫</strong>: 文件儲存庫、文章、手冊及研究論文
- <strong>本機資料來源</strong>: 檔案、資料庫及本機系統資訊  
- <strong>外部資料</strong>: API 回應、網絡服務及遠端系統資料
- <strong>動態內容</strong>: 會因外部條件而更新的即時資料

資源以 URI 識別，並支援透過 `resources/list` 進行探索，以及透過 `resources/read` 方法擷取：

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

這些 URI 僅為說明性的識別碼，並非要求存取相關系統的請求。
參數化資源會透過 `resources/templates/list`.
主機會選擇要納入模型脈絡的資源內容。

#### 提示

<strong>提示</strong> 是可重複使用的範本，有助於組織與語言模型的互動。它們提供標準化的互動模式及範本化工作流程：

- <strong>範本式互動</strong>: 預先編排的訊息及對話開場內容
- <strong>工作流程範本</strong>: 常見任務及互動的標準化步驟
- <strong>少量範例</strong>: 以範例為基礎的模型指示範本
- <strong>由主機選取的指示</strong>: 主機可將範本納入模型脈絡，但伺服器不能藉此覆蓋主機的系統指示
- <strong>動態範本</strong>: 可按特定脈絡調整的參數化提示

提示支援變數替換，並可透過 `prompts/list` 探索及擷取 `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

這是說明性的範本文字，並非 MCP 線路訊息，也不是必須採用的
插值語法。伺服器會實作引數替換；用戶
通常會透過主機選擇提示。

#### 工具

<strong>工具</strong> 是模型可建議使用的可執行函式。主機會套用政策及同意檢查，然後由其 MCP 用戶端向伺服器傳送呼叫。工具代表 MCP 生態系統中的「動詞」：

- <strong>可執行函式</strong>: 模型可使用特定參數呼叫的離散操作
- <strong>外部系統整合</strong>: API 呼叫、資料庫查詢、檔案操作及計算
- <strong>唯一識別</strong>: 每項工具均有獨特名稱、說明及參數結構描述
- **結構化輸/出**: 工具會接受經驗證的參數，並傳回具結構及型別的回應
- <strong>動作功能</strong>: 讓模型能夠執行實際操作並擷取即時資料

工具以 JSON Schema 定義參數驗證，並透過 `tools/list` 探索及執行 `tools/call`。工具亦可包含 <strong>圖示</strong> 作為額外中繼資料，以改善用戶介面的呈現效果。

<strong>工具註解</strong>: 工具支援描述預期行為的行為註解 (例如 `readOnlyHint`, `destructiveHint`) 。這些是不可信的提示，並非權限授予或安全證明。

以下是概念性的工具定義，屬於協定資料，並非 SDK 註冊呼叫：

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

伺服器會在其
實作中驗證引數，並套用任何省略引數的預設值；JSON Schema `default` 註解不會填入值。
將 MCP 工具轉換為模型供應商所用格式時，請保留完整的
`inputSchema`，包括 `$defs`、參照及組合關鍵字。不要只根據
及 `properties` 重建結構描述 `required`。如果供應商不
支援某項結構描述功能，請報告此限制，而非默默刪除
限制。即使主機亦會進行驗證，仍須保留伺服器端驗證。
請參閱最後的 [工具結構描述規則](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## 用戶端原語

在 Model Context Protocol（ (MCP), **）中，用戶端** 可公開原語，讓伺服器向主機應用程式請求額外功能。這些用戶端原語讓伺服器實作更豐富、互動性更高，並可存取 AI 模型功能及用戶互動。

### Sampling

> **已在 MCP 中棄用 `2026-07-28`:** Sampling 仍可用於
> 相容性，但新的實作應直接整合 LLM 供應商 API。此功能可能會在
> 2027 年 7 月 28 日或之後發布的首個規格修訂版中移除。請參閱
> 。
> [MCP 有何變更：2026-07-28 規格](./mcp-2026-07-28.md).

**Sampling** 讓伺服器向用戶端的 AI 應用程式請求語言模型補全。此原語讓伺服器無須嵌入自己的模型相依項目，即可使用 LLM 功能：

- <strong>與模型無關的存取</strong>: 伺服器可在不包含 LLM SDK 或管理模型存取的情況下請求補全
- **以請求為範圍的 AI**: 伺服器可在處理受支援的用戶端請求時請求補全，但須遵循主機政策
- **遞迴 LLM 互動**: 支援伺服器需要 AI 協助處理工作的複雜情況
- <strong>動態內容產生</strong>: 讓伺服器使用主機的模型建立具脈絡的回應
- <strong>支援工具呼叫</strong>: 伺服器可包含 `tools` 及 `toolChoice` 參數，讓用戶端的模型在 Sampling 期間呼叫工具

在此修訂版中，相容性 Sampling 會將 `sampling/createMessage` 嵌入
一個 `InputRequiredResult`中；它並非獨立的伺服器至用戶端 RPC。

### Roots

> **已在 MCP 中棄用 `2026-07-28`:** Roots 仍可用於
> 相容性，但新的實作應透過
> 工具參數、資源 URI 或伺服器設定。根目錄符合資格，
> 可在 2027 年 7 月 28 日或之後發布的首個規格修訂版本中移除。請參閱
> 「MCP 有何變更：2026-07-28 規格」
> [MCP 有何變更：2026-07-28 規格](./mcp-2026-07-28.md).

<strong>根目錄</strong> 為用戶端提供標準化方式，以識別與伺服器相關的檔案系統
位置：

- <strong>檔案系統提示</strong>: 識別與請求相關的目錄和檔案
- <strong>獨立授權</strong>: 不會授予存取權或強制執行安全邊界
- <strong>每個請求的能力</strong>: 用戶端會在請求中繼資料中宣告支援根目錄
- **以 URI 識別**: 根目錄使用 `file://` URI 識別可存取的目錄和檔案

在 MCP `2026-07-28`中，伺服器會透過 `roots/list` 在處理受支援的用戶端請求時提出要求。用戶端會
`InputRequiredResult` 在重試原始請求時傳回根目錄。
用戶端在重試原始請求時傳回根目錄。

### 徵詢

<strong>徵詢</strong> 讓伺服器可透過用戶端介面向用戶要求更多資訊或確認：

- <strong>用戶輸入請求</strong>: 伺服器可在工具執行需要時詢問更多資訊
- <strong>確認對話方塊</strong>: 就敏感或影響重大的操作徵求用戶批准
- <strong>互動工作流程</strong>: 讓伺服器建立逐步進行的用戶互動
- <strong>動態收集參數</strong>: 在工具執行期間收集缺失或可選的參數

徵詢會使用 `elicitation/create` 方法，透過
`InputRequiredResult` 收集用戶端介面上的用戶輸入。
主機必須宣告相關的徵詢能力。主機可以拒絕
或取消，伺服器不得假設會進行重試。表單徵詢
不得收集密碼、權杖或其他敏感憑證。

**URL 模式徵詢**: 伺服器可要求在帶外進行網頁互動。
主機會向用戶展示目的地以供審閱；完成該互動本身
並不代表已獲授權執行無關的工具操作。在此
修訂版本中，用戶端會透過重試原始請求得知結果，而非
透過 `notifications/elicitation/complete`.

### 記錄

> **在 MCP 中已棄用 `2026-07-28`:** 記錄仍可用於
> 相容性，但新實作應使用 `stderr` 搭配 stdio，並使用
> OpenTelemetry 進行結構化可觀測性記錄。記錄符合移除資格，
> 可在 2027 年 7 月 28 日或之後發布的首個規格修訂版本中移除。請參閱
> [MCP 有何變更：2026-07-28 規格](./mcp-2026-07-28.md).

<strong>記錄</strong> 讓伺服器向用戶端傳送結構化記錄訊息，以便除錯、監察及掌握營運狀況：

- <strong>除錯支援</strong>: 讓伺服器提供詳細的執行記錄，以便排解問題
- <strong>營運監察</strong>: 向用戶端傳送狀態更新和效能指標
- <strong>錯誤報告</strong>: 提供詳細的錯誤背景資料和診斷資訊
- <strong>審計軌跡</strong>: 全面記錄伺服器操作及決策

相容性記錄要求在 `io.modelcontextprotocol/logLevel` 中包含
來源請求的 `_meta`；若未包含，伺服器不得發出
`notifications/message`. `logging/setLevel` 已移除。切勿將診斷
記錄寫入 stdio 伺服器的 stdout，因為該輸出保留作傳送通訊協定訊息之用。

## MCP 中的資訊流

模型上下文協定 (MCP) 定義主機、用戶端、伺服器和模型之間的結構化資訊流。了解此資訊流有助釐清用戶請求的處理方式，以及外部工具和資料如何整合至模型回應中。

- <strong>主機建立用戶端</strong>
  主機使用 stdio 或 Streamable HTTP 為伺服器建立通訊協定用戶端，這兩者是標準傳輸方式。自訂傳輸方式需要明確協議；WebSocket 並非標準 MCP 傳輸方式。

- <strong>版本和能力探索</strong>
  用戶端可呼叫 `server/discover` 以了解伺服器支援的版本和能力。每個請求都會在 `_meta`中帶上其版本和用戶端能力；初始化交握不會建立工作階段。

- <strong>用戶請求</strong>  
  用戶與主機互動 (例如輸入提示或指令)。主機負責協調模型對話；MCP 用戶端不會取代主機，也不會代替主機呼叫模型。

- <strong>使用資源或工具</strong>  
  - 用戶端可向伺服器請求更多上下文或資源 (例如檔案、資料庫項目或知識庫文章) 以豐富模型的理解。
  - 如果模型提出使用工具 (例如擷取資料或進行計算)，主機會在用戶端將名稱和參數傳送至伺服器之前，檢查權限及所需的批准。

- <strong>伺服器執行</strong>  
  伺服器接收資源或工具請求，執行必要操作 (例如執行函式、查詢資料庫或擷取檔案)，然後以結構化格式將結果傳回用戶端。

- <strong>產生回應</strong>  
  用戶端將通訊協定結果傳回主機。主機會將伺服器內容視為不受信任的資料，並決定要在模型互動中包含哪些內容。

- <strong>呈現結果</strong>  
  主機會向用戶呈現模型回應及相關工具或資源結果。MCP 不會將模型供應商 API 或主機的用戶介面標準化。

此資訊流讓 MCP 能夠透過無縫連接模型與外部工具及資料來源，支援進階、互動式並具備上下文感知能力的 AI 應用程式。

## 通訊協定架構和層

MCP 包含兩個不同的架構層，兩者協同運作，提供完整的通訊框架：

### 資料層

「 <strong>資料層</strong> 使用 **JSON-RPC 2.0** 作為基礎，實作 MCP 核心通訊協定。此層定義訊息結構、語義和互動模式：

#### 核心元件

- **JSON-RPC 2.0 通訊協定**: 所有通訊均使用標準化的 JSON-RPC 2.0 訊息格式，以進行方法呼叫、回應和通知
- <strong>版本設定和探索</strong>: 按請求宣告通訊協定版本和用戶端能力； `server/discover` 公開伺服器支援項目
- <strong>伺服器原語</strong>: 讓伺服器透過工具、資源和提示提供核心功能
- <strong>用戶端輸入</strong>: 使用 MRTR 進行用戶徵詢 (即要求更多輸入)；Sampling 和 Roots 仍是已棄用的相容性功能
- <strong>通知</strong>: 將選擇加入的變更訂閱與請求相關的進度分開處理

#### 主要功能

- <strong>通訊協定版本協商</strong>: 採用以日期為基礎的版本設定 (YYYY-MM-DD) 以確保相容性
- <strong>能力探索</strong>: 用戶端可探索伺服器能力，並在每個請求中宣告自身能力
- <strong>明確的應用程式狀態</strong>: 狀態透過一般參數表示，例如由伺服器建立的購物籃代號，而非隱藏的通訊協定工作階段；代號永遠不能取代授權

### 傳輸層

「 <strong>傳輸層</strong> 負責管理 MCP 參與者之間的通訊通道、訊息框架和驗證：

#### 支援的傳輸機制

1. **STDIO 傳輸**:
   - 透過標準輸入使用以換行符分隔的 JSON-RPC/輸出，以直接進行程序間通訊
   - 適用於同一部機器上的本機程序，無需 HTTP 接聽程式
   - 常用於本機 MCP 伺服器實作

2. **Streamable HTTP 傳輸**:
   - 使用 HTTP POST 傳送用戶端至伺服器的訊息  
   - 傳回 JSON 或與請求範圍相關的伺服器傳送事件 (SSE) 回應，即透過 HTTP 傳送的事件串流；HTTP 用戶端必須同時支援兩者
   - 支援跨網絡與遠端伺服器通訊
   - 對受保護的遠端伺服器使用 MCP OAuth 授權規格
   - 不提供獨立的 GET 事件串流；選擇加入的變更會使用 POST `subscriptions/listen` 回應串流

#### 傳輸抽象層

傳輸層將通訊細節與資料層抽象分離，讓所有傳輸機制都能使用相同的 JSON-RPC 2.0 訊息格式。此抽象層讓應用程式能在本機和遠端伺服器之間無縫切換。

### 安全考量

MCP 實作必須遵守多項重要的安全原則，確保所有通訊協定操作都安全、可靠且值得信賴：

- <strong>用戶同意和控制</strong>: 在存取任何資料或執行任何操作之前，必須取得用戶的明確同意。用戶應能清楚控制分享哪些資料及授權哪些操作，並透過直觀的用戶介面審閱和批准相關活動。

- <strong>資料私隱</strong>: 只有在取得明確同意後，才能公開用戶資料，並且必須透過適當的存取控制措施加以保護。MCP 實作必須防止未經授權的資料傳輸，並確保整個互動過程都維持私隱。

- <strong>工具安全</strong>: 讓可用工具及其呼叫過程清晰可見，讓用戶能夠拒絕，並確認敏感或影響重大的操作。MCP 不要求每次呼叫都顯示獨立的確認對話方塊。即使用戶端主機已批准呼叫，伺服器端仍必須進行授權。

這些屬於實作責任，並非單靠
使用 MCP 就能獲得的保障。對於 HTTP，請驗證 `Origin`，將本機開發接聽程式繫結至
回送位址，並驗證受保護的請求。請參閱
[傳輸安全要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## 程式碼範例：主要元件

以下完整的 stdio 伺服器會公開一個 `add` 工具。算術運算讓範例保持
確定性：不需要天氣 API、憑證或模型供應商帳戶。
每個 SDK 都會處理框架、探索、每個請求的中繼資料和結果封套。
請使用設定為 MCP 的用戶端 `2026-07-28`，而非僅支援 `initialize`的用戶端。
這些是參考實作，並非概念
練習的必要條件。如需循序引導的設定，請執行
[第一個伺服器課程](../03-GettingStarted/01-first-server/README.md) ；
該課程會提供環境和測試工作流程。

### .NET：屬性和相依性注入

使用 .NET SDK 10 建立主控台專案，並新增固定版本的套件：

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

使用 `dotnet build`建置。設定 MCP 用戶端以啟動 `dotnet` ，並使用
已編譯的 `ConceptsServer.dll` 路徑作為其參數。請使用已編譯的 DLL，
而非 `dotnet run` ，以免建置輸出污染 stdout。
屬性會描述工具；.NET 通用主機會註冊該工具，並負責
伺服器程序的關閉。這種 .NET 主機抽象層並非本課程前文
所述的 AI 主機。
明確指定的通訊協定版本會拒絕舊版初始化。

來源： [C# SDK v2.4.0 快速入門](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
和 [通訊協定版本選項](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java：現代伺服器功能

Java SDK 將現代通訊協定分成
`io.modelcontextprotocol.modern`。工具功能會同時提供清單操作
和名稱查找；傳輸層會提供通訊協定服務，且不需要初始化
交握。

使用 JDK 25 和 Maven 建立空白專案目錄，並將以下內容放在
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

在專案中建立 `src/main/java` 目錄，然後將以下內容儲存為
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

建置類別並複製其執行階段相依項目：

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

設定用戶端以啟動 `java` 並傳入參數 `-cp`,
`target/classes;target/dependency/*`和 `AddServer`，並將專案
目錄設為其工作目錄。在 Linux 和 macOS 上，類別路徑分隔符請使用 `:` ，而非
`;` 。該功能會在執行處理常式之前驗證參數。請使用
讓程序保持運作， `start().block()` 直到 stdin 關閉。

如需以框架為基礎的 Java 專案及建置指示，請使用
[第一個伺服器 Java 解決方案](../03-GettingStarted/01-first-server/solution/java/README.md).
來源： [現代 stdio 伺服器測試裝置](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
和 [已驗證的工具功能](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python：型別提示和裝飾器

使用 Python 3.13.17 和官方的 `mcp` 套件，而非獨立的
第三方 `fastmcp` 套件：

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

請使用較新版本的 pip 執行安裝指令，該版本須支援 `--python`；或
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

設定用戶端以啟動虛擬環境的 Python 解譯器，
並使用絕對 `server.py` 路徑。型別提示會產生參數結構描述；
裝飾器則會註冊函式。此伺服器支援現代請求；
SDK 亦支援舊版用戶端，因此檢查本課程時，請明確將用戶端設定為
`2026-07-28` 。

來源： [Python SDK v2.3.0 最小伺服器](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
和 [伺服器實作](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript：結構描述和伺服器工廠

使用 Node.js 26.14.0。在空白目錄中，安裝模組化伺服器
套件和 Zod：

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

將以下內容儲存為 `server.mjs` (。 `.mjs` 副檔名可啟用 ES 模組):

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

設定用戶端以啟動 `node` 並使用絕對 `server.mjs` 路徑。
`registerTool` 會將經驗證的結構描述與其實作關聯。
`serveStdio` 會選用現代服務行為；在此 SDK 中，直接將伺服器連接至
`StdioServerTransport` 屬於舊版做法，即使已
設定版本亦然。 `legacy: "reject"` 可防止意外回退。

來源： [TypeScript SDK v2.4.0 註冊範例](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
及 [現代 stdio 入口點](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### 嘗試在不同語言中執行相同操作

如果你已設定好現代用戶端，請傳送 `server/discover`，然後 `tools/list`，並呼叫 `add`
以 `{"a": 2, "b": 3}`。結果應代表 `5`。各 SDK 可能會以不同方式封裝
原始值，因此請檢查 `content` 以及（如有）
`structuredContent` 而不要假設每個 SDK 都會傳回相同文字。
另傳送一個非數值參數，並確認它會失敗，而非產生
成功的總和。檢查探索結果中支援的版本，以及實際請求
中繼資料：程序正在執行本身並不能證明它提供哪個協定。

四個內嵌伺服器均使用 stdio，並等待用戶端輸入；在普通終端機中執行其中一個，
不會輸出聊天回覆。標準輸出只用於 MCP 訊息，
診斷資訊則使用標準錯誤。如果用戶端無法啟動
伺服器，請檢查可執行檔及指令碼或 DLL 的絕對路徑、工作
目錄，以及已安裝的 SDK 版本。如果探索失敗，請檢查
用戶端是否使用 `2026-07-28` 而非較舊的初始化交握。
請檢查伺服器的標準錯誤，而不要假設正在執行的程序就有
回應。如需循序引導的用戶端，請參閱
[用戶端課程](../03-GettingStarted/02-client/README.md).

## 安全性與授權

MCP 包含多種內建概念及機制，用以管理整個協定中的安全性與授權：

1. <strong>工具權限控制</strong>:  
  用戶端可以指定模型在每個請求或工作流程中可使用哪些工具。
  這可減少模型意外接觸資料的風險，但並非伺服器端存取
  控制。伺服器必須在每個請求中獨立授權呼叫者。

2. <strong>身份驗證</strong>:  
  受保護的遠端伺服器須遵循 MCP OAuth 授權規格。
  請為指定資源驗證 Bearer 權杖，並區分
  身份驗證 (誰在呼叫) 與授權 (他們可以執行哪些操作).

3. <strong>驗證</strong>:  
  每項工具都會定義預期類型及限制，伺服器必須在執行前
  驗證參數。只進行結構描述驗證並不能防止注入：
  實作時應使用參數化資料庫查詢、安全的子程序 API，以及明確的路徑
  界限。

4. <strong>速率限制</strong>:  
  為防止濫用並確保公平使用伺服器資源，MCP 伺服器可以
  對工具呼叫及資源存取實施速率限制。速率限制可按使用者、
  憑證、操作或全域套用。

結合這些機制後，MCP 為語言模型整合外部工具及資料來源提供安全基礎，同時讓使用者和開發人員能細緻控制存取及使用方式。

## 協定訊息與通訊流程

MCP 通訊使用結構化的 **JSON-RPC 2.0** 訊息，促進主機、用戶端及伺服器之間清晰可靠的互動。協定為不同類型的操作定義了特定訊息模式：

### 核心訊息類型

#### 請求中繼資料與探索

- <strong>每個請求的中繼資料</strong>: 每個 `2026-07-28` 請求都是獨立完整的。
  中的協定版本及用戶端功能為 `_meta` 必需項目。用戶端
  身份 (`clientInfo`) 則屬 SHOULD：本課程的範例會按
  慣例傳送此項目，並接受未包含此項目的請求。三者均為用戶端自行聲明，
  而非身份驗證；切勿以此作為授權請求的依據。
  中的 `identity-is-optional` 步驟會在
  [3.17 線上傳輸記錄](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  中測試這一點。
- **`server/discover` 請求**: 在用戶端需要時，擷取支援的協定版本、伺服器
  身份、功能及擴充項目。
- **Streamable HTTP 標頭**: HTTP 請求包含 `MCP-Protocol-Version` 及
  `Mcp-Method`; `tools/call`, `resources/read`，亦 `prompts/get` 包含
  `Mcp-Name`，與本文中的 `name` 或資源 `uri`相符。協定標頭
  必須與本文的版本中繼資料一致。

此前的 `initialize`/`notifications/initialized` 交握及協定層級工作階段 ID 屬於較早的協定修訂版本，
並非 MCP 的一部分 `2026-07-28`.

#### 探索訊息

- **`tools/list` 請求**: 探索伺服器上可用的工具
- **`resources/list` 請求**: 列出可用資源 (資料來源)
- **`prompts/list` 請求**: 擷取可用的提示範本

#### 執行訊息

- **`tools/call` 請求**: 使用提供的參數執行指定工具
- **`resources/read` 請求**: 從指定資源擷取內容
- **`prompts/get` 請求**: 使用可選參數擷取提示範本

#### 用戶端輸入請求

- **`elicitation/create`**: 伺服器在處理用戶端請求期間，透過用戶端
  介面向使用者請求輸入。
- **`sampling/createMessage`**: 已棄用的伺服器 LLM 完成請求。
- **`roots/list`**: 已棄用的伺服器用戶端檔案系統根目錄請求。

在 `2026-07-28`下，伺服器對用戶端的輸入請求會使用多次往返
`InputRequiredResult` 模式，而非依賴持續存在的工作階段。

#### 通知訊息

變更通知需要使用受支援的 `subscriptions/listen` 請求，並提供
相應的選擇加入篩選條件及確認。通知不會廣播
給每個已連線的用戶端：

- **`notifications/tools/list_changed`**: 伺服器通知用戶端工具有變更
- **`notifications/resources/list_changed`**: 伺服器通知用戶端資源有變更  
- **`notifications/prompts/list_changed`**: 伺服器通知用戶端提示有變更

請求範圍內的 `notifications/progress` 需要用戶端提供進度權杖，並且會與其來源請求保持關聯，
而非與變更訂閱串流關聯。已完成且可快取的探索、清單及
資源讀取結果需要
及 `ttlMs` ；請使用所宣告的 `cacheScope`新鮮度，並按授權情境隔離私人快取，而不只是按
使用者隔離。請勿快取 MRTR 中間結果，或帶有
或
`inputResponses` 的重試結果。請參閱 `requestState`訂閱
[及](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
快取 [訊息結構](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### 所有 MCP 訊息均遵循 JSON-RPC 2.0 格式，包含：

請求訊息

- <strong>包含</strong>: 及 `id` ；現代 MCP 請求亦必須包含 `method`，即使基礎 JSON-RPC 將 `params._meta`設為可選項目 `params` 回應訊息
- <strong>包含</strong>: 及以下其中一項： `id` 或 `result` 通知訊息 `error`  
- <strong>包含</strong>: 及可選的 `method` ；不需要 `params` (或預期回應 `id` 成功的結果物件亦需要)

用於最終 `resultType`: `"complete"` 結果，或
用於 MRTR 中間結果。若缺少 `"input_required"` ，則只將其視為
`resultType` 來自較早協定修訂版本的伺服器；2026-07-28 的伺服器 MUST 傳送此項目。用戶端 MUST 將 `"complete"` 不認識的值視為無效。協定錯誤
使用 JSON-RPC
`resultType` ；工具執行失敗則可以是已完成的
工具結果，並帶有 `error`。不要將兩者視為成功輸出。
這種結構化通訊確保互動可靠、可追蹤且可擴充，支援即時更新、工具串接及穩健錯誤處理等進階情境。 `isError: true`Tasks 擴充功能

在 MCP

### 中，Tasks 是官方擴充功能，而非實驗性

核心功能。它採用重新設計的 `2026-07-28`，並且
生命週期； `tasks/get`, `tasks/update`已移除。實驗性
`tasks/cancel` Tasks API 與此擴充功能不向後相容。請參閱 `tasks/list` MCP 有何變更：2026-07-28 規格
`2025-11-25` Tasks
[提供持久化的執行封裝，以便延後擷取結果及](./mcp-2026-07-28.md).

**追蹤狀態：** 長時間執行的操作
追蹤耗時的運算、工作流程自動化及批次處理

- <strong>延後結果</strong>: 輪詢工作狀態，並在操作完成時擷取結果
- <strong>狀態追蹤</strong>: 透過已定義的生命週期狀態監察工作進度
- <strong>多步驟操作</strong>: 支援跨多次互動的複雜工作流程
- **Tasks 將標準 MCP 請求封裝起來，讓無法即時完成的操作可採用非同步執行模式。**: 重點摘要

架構

## MCP 採用用戶端－伺服器架構，主機負責管理與伺服器的多個用戶端連線

- <strong>參與者</strong>: 此生態系統包括主機
- **AI 應用程式**: 、用戶端 (協定連接器)，以及伺服器 (功能提供者)傳輸機制 (通訊支援 stdio)
- <strong>本機</strong>: 及 Streamable (HTTP) 遠端
  移除了獨立的 GET 事件串流 (核心原語); `2026-07-28` 伺服器會公開工具
- <strong>可執行函式</strong>: 、資源 (資料來源)及提示 (範本)用戶端原語 (Elicitation 支援使用者輸入，而 Sampling 及)
- **Roots 僅保留為已棄用的相容功能**: 擴充功能
  官方 Tasks 擴充功能提供持久化執行
- **封裝，用於長時間執行的操作**: 協定基礎
  以 JSON-RPC 2.0 為基礎，並採用日期版本控制
- **目前：**: 即時功能
  (支援選擇加入的變更訂閱及請求範圍內的進度通知 `2026-07-28`)
- <strong>安全性優先</strong>: 明確的使用者同意、資料私隱保護及安全傳輸均為核心要求
- <strong>練習</strong>: 無須安裝任何內容即可練習：

## 使用者要求助理將 2 和 3 相加。請指出此情境中的主機、用戶端、伺服器、

工具、輸入及結果。

1. 在進行影響重大的工具呼叫前，主機應採取哪一項措施？
   設計一項對你的領域有用的工具。寫出其名稱、輸入參數、
2. 預期輸出，以及模型可能建議使用它的情境。
3. 核對答案
   助理應用程式是主機，其 MCP 元件

**是用戶端，而計算機程式是伺服器。其:** 工具
接收 `add` 並且
，然後傳回 `2` 。對於敏感或影響重大的操作，主機應顯示操作內容並 `3` 要求確認；伺服器仍必須 `5`授權該請求。你設計的工具答案會因人而異。
接下來
繼續閱讀

---

## 2026-07-28 修訂版

以了解 [目前的請求模型並識別較舊的範例。接著建立](./mcp-2026-07-28.md) 第一個伺服器
。
[安全性課程](../03-GettingStarted/01-first-server/README.md)接續介紹性的實作
[學習順序。](../02-Security/README.md) MCP 基礎概念
。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->