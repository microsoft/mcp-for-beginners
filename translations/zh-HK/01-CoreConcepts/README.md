# MCP 核心概念：主機、用戶端與伺服器

**上一頁:** [MCP 簡介](../00-Introduction/README.md) ·
**下一頁:** [2026-07-28 修訂版](./mcp-2026-07-28.md)

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![MCP 核心概念](../../../translated_images/zh-HK/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

選取上方圖片以觀看選修課程影片。影片可能展示
較早期的協定修訂版本；請以本課程了解目前的請求模型。

Model Context Protocol（ [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
為應用程式連接外部工具和
資料提供標準方式。大型語言模型（ (LLM) ）可能會建議使用某項工具，但
是否傳送請求以及分享哪些資料，則由應用程式決定。

**先備知識:** 請先閱讀 [簡介](../00-Introduction/README.md)。這個
概念練習毋須編程環境、帳戶或 MCP 使用經驗。
概念練習。

**預計時間:** 20–40 分鐘，不包括設定和下載時間。請閱讀
架構、伺服器原語、資訊流和重點摘要，然後
完成練習。協定細節和特定語言的程式碼
是選讀參考資料；完成第一課伺服器課程後再回來閱讀。

## 必須認識的術語

- **協定:** 用來交換訊息的約定規則。
- **主機:** 你使用的應用程式。其 <strong>用戶端</strong> 會向
  <strong>伺服器</strong>, 傳送 MCP 訊息；伺服器是提供功能的程式。
- **傳輸方式:** 訊息的傳送方式。標準輸入/輸出 (stdio) 用來連接
  本機程序；Streamable HTTP 則透過 HTTP 傳送訊息。
- **JSON-RPC:** 以 JSON 撰寫的請求和回應格式。
  <strong>結構描述</strong> 描述資料形狀和限制的規則，例如工具輸入資料。
- **功能:** 支援的特性。 <strong>探索</strong> 讓用戶端了解
  伺服器支援哪些功能； **URI** 則是資源的識別碼。
- **多往返請求 (MRTR):** 伺服器會傳回一個
  需要輸入的結果，而用戶端可按要求提供輸入後重試。

## 主要學習目標

完成本課程後，你將能夠：

- 了解 MCP 用戶端－伺服器架構。
- 辨識主機、用戶端和伺服器的角色與職責。
- 分析令 MCP 成為靈活整合層的核心功能。
- 了解 MCP 生態系統中的資訊流。
- 說明安全的工具請求，並透過範例檢視自己的理解。

## 深入了解 MCP 架構

MCP 生態系統以用戶端－伺服器模型為基礎。這種模組化結構讓 AI 應用程式能有效率地與工具、資料庫、API 和情境資源互動。讓我們逐一了解這個架構的核心組成部分。

MCP 的核心採用用戶端－伺服器架構，一個主機應用程式可以連接多個伺服器：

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

- **MCP 主機**: 例如 VSCode、Claude Desktop、IDE 或希望透過 MCP 存取資料的 AI 工具等程式
- **MCP 用戶端**: 維持一個邏輯關係的協定元件
  與伺服器之間；MCP `2026-07-28` 請求並不依賴單一持續
  連線或工作階段
- **MCP 伺服器**: 透過標準化的 Model Context Protocol 各自提供特定功能的輕量程式
- <strong>本機資料來源</strong>: MCP 伺服器可安全存取的電腦檔案、資料庫和服務
- <strong>遠端服務</strong>: 可透過網際網絡存取，並由 MCP 伺服器透過 API 連接的外部系統。

MCP 規格是一項持續演進的標準，採用以日期為基礎的版本編號
(YYYY-MM-DD 格式)。目前的穩定協定版本為 **2026-07-28**
(截至 2026 年 12 月 3 日已核實)。請參閱
[2026-07-28 協定規格](https://modelcontextprotocol.io/specification/2026-07-28/).

> **目前版本:** MCP `2026-07-28` 透過移除
> 握手和協定層級的工作階段 ID，令傳輸層 `initialize` 不再具狀態。它亦正式確立 Extensions 架構，並棄用
> Roots、Sampling 和 Logging，改用較新的模式。詳情請參閱
> 。
> [MCP 有何變更：2026-07-28 規格](./mcp-2026-07-28.md)
> ，了解說明和遷移指引。以下選用的程式碼範例
> 以 `2026-07-28`為目標版本；版本課程會標示其歷史比較。

### 1. 主機

在 Model Context Protocol（ (MCP), **）中，主機** 是 AI 應用程式，也是使用者與協定互動的主要介面。主機透過專用用戶端協調多個 MCP 伺服器，每部伺服器各有一個邏輯用戶端關係。主機例子包括：

- **AI 應用程式**: Claude Desktop、Visual Studio Code、Claude Code
- <strong>開發環境</strong>: 整合 MCP 的 IDE 和程式碼編輯器  
- <strong>自訂應用程式</strong>: 專為特定用途建立的 AI 代理和工具

<strong>主機</strong> 是負責協調 AI 模型互動的應用程式。它們會：

- **協調 AI 模型**: 執行或與 LLM 互動以產生回應，並協調 AI 工作流程
- <strong>管理用戶端關係</strong>: 為每部 MCP 伺服器建立和管理一個
  主機所使用的伺服器
- <strong>控制使用者介面</strong>: 處理對話流程、使用者互動和回應呈現  
- <strong>執行安全管理</strong>: 控制權限、安全限制和驗證
- <strong>處理使用者同意</strong>: 管理使用者對資料分享和工具執行的批准

### 2. 用戶端

<strong>用戶端</strong> 是由主機為特定 MCP 伺服器建立的協定元件
。這是邏輯上的一對一關係，並不表示必須維持
持續的網絡連線。在 MCP `2026-07-28`中，每個請求都
可獨立處理，並可由任何伺服器執行個體處理。

<strong>用戶端</strong> 是主機應用程式內的連接器元件。它們會：

- <strong>協定通訊</strong>: 傳送 JSON-RPC 2.0 請求，例如 `tools/call`, `resources/read`，以及 `prompts/get`；使用者的聊天訊息本身並不是 MCP 請求
- <strong>功能探索</strong>: 使用 `server/discover` 了解伺服器支援的
  協定版本、功能和擴充功能
- <strong>工具執行</strong>: 傳送經主機授權的工具呼叫，並將結果傳回主機
- <strong>即時更新</strong>: 選擇接收支援的變更通知，方法是使用 `subscriptions/listen`
- <strong>回應處理</strong>: 解碼協定結果；由主機決定哪些內容會傳送至模型和使用者介面

### 3. 伺服器

<strong>伺服器</strong> 是向 MCP 用戶端提供情境、工具和功能的程式。它們可以在本機執行（ (與主機位於同一部機器) ），也可以在遠端執行（ (在外部平台上)），並負責處理用戶端請求和提供結構化回應。伺服器透過標準化的 Model Context Protocol 提供特定功能。

<strong>伺服器</strong> 是提供情境和功能的服務。它們會：

- <strong>功能註冊</strong>: 註冊並公開可用的原語 (資源、提示和工具) 予用戶端
- <strong>請求處理</strong>: 接收並執行用戶端傳來的工具呼叫、資源請求和提示請求
- <strong>提供情境</strong>: 提供情境資訊和資料，以提升模型回應質素
- <strong>狀態管理</strong>: 透過明確的控制代碼維持應用程式狀態，並在需要時
  於請求中傳遞；MCP `2026-07-28` 沒有協定層級的工作階段
- <strong>即時通知</strong>: 只向透過 `subscriptions/listen`選擇接收通知的用戶端傳送變更通知；與請求相關的進度會留在原請求的回應串流中

任何人都可以開發伺服器，透過專門功能擴展模型能力；伺服器亦支援本機和遠端部署。

### 4. 伺服器原語

Model Context Protocol（ (MCP) ）中的伺服器提供三種核心 <strong>原語</strong> ，構成用戶端、主機和語言模型豐富互動的基本元素。這些原語指定協定可提供的情境資訊和操作類型。

MCP 伺服器可以公開以下三種核心原語的任何組合：

#### 資源

<strong>資源</strong> 是向 AI 應用程式提供情境資訊的資料來源。它們代表可增進模型理解和決策能力的靜態或動態內容：

- <strong>情境資料</strong>: 供 AI 模型使用的結構化資訊和情境
- <strong>知識庫</strong>: 文件儲存庫、文章、手冊和研究論文
- <strong>本機資料來源</strong>: 檔案、資料庫和本機系統資訊  
- <strong>外部資料</strong>: API 回應、網絡服務和遠端系統資料
- <strong>動態內容</strong>: 會因外部條件而更新的即時資料

資源以 URI 識別，並支援透過 `resources/list` 探索，以及透過 `resources/read` 方法擷取：

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

這些 URI 只是示例識別碼，並非用來存取那些系統的請求。
具參數的資源會透過 `resources/templates/list`.
主機會選擇要納入模型情境的資源內容。

#### 提示

<strong>提示</strong> 是可重用的範本，有助整理與語言模型的互動。它們提供標準化的互動模式和範本化工作流程：

- <strong>範本式互動</strong>: 預先編排的訊息和對話開場白
- <strong>工作流程範本</strong>: 適用於常見工作和互動的標準化程序
- <strong>少樣本範例</strong>: 以範例為本的模型指示範本
- <strong>由主機選取的指示</strong>: 主機可將範本納入模型情境，但伺服器不能藉此覆寫主機的系統指示
- <strong>動態範本</strong>: 可按特定情境調整的具參數提示

提示支援變數替換，並可透過 `prompts/list` 探索和擷取，方法是使用 `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

這只是示例範本文字，並非 MCP 線路訊息，也不是必須採用的
插值語法。伺服器會實作引數替換；使用者
通常會透過主機選擇提示。

#### 工具

<strong>工具</strong> 是模型可以提議使用的可執行函式。主機會執行政策和同意檢查，然後由其 MCP 用戶端向伺服器傳送呼叫。工具代表 MCP 生態系統中的「動詞」：

- <strong>可執行函式</strong>: 模型可透過指定參數呼叫的個別操作
- <strong>外部系統整合</strong>: API 呼叫、資料庫查詢、檔案操作和計算
- <strong>獨特識別</strong>: 每項工具都有不同的名稱、描述和參數結構描述
- **結構化輸入/輸出**: 工具會接收經驗證的參數，並傳回結構化、具型別的回應
- <strong>操作能力</strong>: 讓模型能夠執行實際操作並擷取即時資料

工具以 JSON Schema 定義參數驗證，並透過 `tools/list` 探索和執行，方式為 `tools/call`。工具亦可包含 <strong>圖示</strong> 作為額外中繼資料，以改善使用者介面呈現。

<strong>工具註解</strong>: 工具支援描述預期行為的行為註解 (例如 `readOnlyHint`, `destructiveHint`) 。這些是未經信任的提示，不代表已獲授權，也不能證明安全。

這個概念性工具定義是協定資料，並非 SDK 註冊呼叫：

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

伺服器會在其實作中驗證引數，並套用任何省略引數的預設值；
JSON Schema `default` 註解不會填入值。
將 MCP 工具調整至模型供應商時，請保留完整的
`inputSchema`，包括 `$defs`、參照和組合關鍵字。不要
只根據 `properties` 和 `required`重新建構。如果供應商
不支援某項結構描述功能，請說明此限制，而不是默默將
限制丟棄。即使主機亦會驗證，仍須保留伺服器端驗證。
請參閱最後的 [工具結構描述規則](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## 用戶端原語

在 Model Context Protocol（ (MCP), **）中，用戶端** 可以公開原語，讓伺服器向主機應用程式要求額外功能。這些用戶端原語令伺服器實作更豐富、更具互動性，能夠存取 AI 模型功能和使用者互動。

### Sampling

> **已在 MCP 中棄用 `2026-07-28`:** Sampling 仍可用於
> 相容性，但新實作應直接整合 LLM 供應商 API。此功能可能會在
> 2027 年 7 月 28 日或之後發布的首個規格修訂版本中移除。請參閱
> 。
> [MCP 有何變更：2026-07-28 規格](./mcp-2026-07-28.md).

**Sampling** 讓伺服器向用戶端的 AI 應用程式要求語言模型補全。這項原語讓伺服器無須內置自己的模型相依項目，也能使用 LLM 功能：

- <strong>與模型無關的存取</strong>: 伺服器可要求補全，而毋須加入 LLM SDK 或管理模型存取
- **限定於請求的 AI**: 伺服器可在處理受支援的用戶端請求時，按照主機政策要求補全
- **遞迴 LLM 互動**: 支援伺服器需要 AI 協助處理工作的複雜情況
- <strong>動態內容生成</strong>: 讓伺服器使用主機的模型建立情境回應
- <strong>支援工具呼叫</strong>: 伺服器可加入 `tools` 和 `toolChoice` 參數，讓用戶端的模型在 Sampling 期間呼叫工具

在此修訂版本中，相容性 Sampling 會將 `sampling/createMessage` 嵌入
一個 `InputRequiredResult`中；它並非獨立的伺服器至用戶端 RPC。

### Roots

> **已在 MCP 中棄用 `2026-07-28`:** Roots 仍可用於
> 相容性，但新實作應透過目錄或檔案傳遞
> 工具參數、資源 URI 或伺服器設定。Roots 符合資格
> 在 2027 年 7 月 28 日或之後發布的首個規格修訂版本中移除。請參閱
> ：
> [MCP 變更內容：2026-07-28 規格](./mcp-2026-07-28.md).

**Roots** 為用戶端提供標準化方式，以識別與伺服器相關的檔案系統
位置：

- <strong>檔案系統提示</strong>: 識別與要求相關的目錄和檔案
- <strong>獨立授權</strong>: 不會授予存取權或強制執行安全邊界
- <strong>按要求提供能力</strong>: 用戶端會在要求中繼資料中宣告支援 Roots
- **以 URI 為基礎的識別**: Roots 使用 `file://` URI 識別可存取的目錄和檔案

在 MCP `2026-07-28`中，伺服器會在處理受支援的用戶端要求時，要求 `roots/list` ，透過
`InputRequiredResult` 。用戶端
在重試原始要求時傳回 Roots。

### 資訊徵詢

<strong>資訊徵詢</strong> 讓伺服器透過用戶端介面向用戶要求補充資料或確認：

- <strong>用戶輸入要求</strong>: 伺服器可在工具執行時按需要求補充資料
- <strong>確認對話框</strong>: 要求用戶批准敏感或影響重大的操作
- <strong>互動工作流程</strong>: 讓伺服器建立逐步的用戶互動
- <strong>動態參數收集</strong>: 在工具執行期間收集缺少或可選的參數

資訊徵詢使用 `elicitation/create` 方法，在
`InputRequiredResult` 中透過用戶端介面收集用戶輸入。
主機必須宣告相關的資訊徵詢能力。用戶可以拒絕
或取消，伺服器不得假設用戶會重試。表單資訊徵詢
不得收集密碼、權杖或其他敏感憑證。

**URL 模式資訊徵詢**: 伺服器可以要求用戶在帶外進行網頁互動。
主機會顯示目的地供用戶查看；完成該互動
本身並不代表用戶授權執行無關的工具操作。在此
修訂版本中，用戶端會透過重試原始要求，而非
來得知結果。 `notifications/elicitation/complete`.

### 記錄

> **在 MCP 中已棄用 `2026-07-28`:** 記錄仍可供
> 相容性用途使用，但新的實作應使用 `stderr` 搭配 stdio，以及
> OpenTelemetry 進行結構化可觀測性記錄。記錄符合資格在
> 2027 年 7 月 28 日或之後發布的首個規格修訂版本中移除。請參閱
> [：MCP 變更內容：2026-07-28 規格](./mcp-2026-07-28.md).

<strong>記錄</strong> 讓伺服器向用戶端傳送結構化記錄訊息，以便除錯、監察和掌握運作情況：

- <strong>除錯支援</strong>: 讓伺服器提供詳細執行記錄，以便排解問題
- <strong>運作監察</strong>: 向用戶端傳送狀態更新和效能指標
- <strong>錯誤報告</strong>: 提供詳細錯誤脈絡和診斷資料
- <strong>審計記錄</strong>: 建立全面的伺服器操作和決策記錄

相容性記錄要求在 `io.modelcontextprotocol/logLevel` 中包含
原始要求的 `_meta`；若沒有此項，伺服器不得發出
`notifications/message`. `logging/setLevel` 已移除。切勿將診斷
記錄寫入 stdio 伺服器的 stdout，因為該輸出串流保留作傳送協定訊息之用。

## MCP 中的資訊流

模型上下文協定 (MCP) 定義主機、用戶端、伺服器和模型之間的結構化資訊流。了解此流程有助釐清用戶要求如何獲處理，以及外部工具和資料如何整合至模型回應中。

- <strong>主機建立用戶端</strong>
  主機會使用 stdio 或 Streamable HTTP（兩種標準傳輸方式之一）為伺服器建立傳送協定用戶端。自訂傳輸方式須明確協定；WebSocket 並非標準 MCP 傳輸方式。

- <strong>版本與能力探索</strong>
  用戶端可呼叫 `server/discover` 以了解伺服器支援的版本和能力。每個要求都會在 `_meta`中攜帶版本和用戶端能力；初始化交握不會建立工作階段。

- <strong>用戶要求</strong>  
  用戶透過主機互動 (例如輸入提示或指令)。主機負責協調模型對話；MCP 用戶端不會取代主機，也不會代替主機呼叫模型。

- <strong>使用資源或工具</strong>  
  - 用戶端可向伺服器要求額外脈絡或資源 (例如檔案、資料庫項目或知識庫文章) 以增進模型的理解。
  - 如果模型建議使用工具 (例如擷取資料或進行計算)，主機會在用戶端向伺服器傳送名稱和參數前，檢查權限及任何所需的批准。

- <strong>伺服器執行</strong>  
  伺服器收到資源或工具要求後，會執行所需操作 (例如執行函式、查詢資料庫或擷取檔案)，然後以結構化格式將結果傳回用戶端。

- <strong>產生回應</strong>  
  用戶端會將傳送協定結果傳回主機。主機會將伺服器內容視為不可信資料，並決定要在模型互動中加入哪些內容。

- <strong>呈現結果</strong>  
  主機會向用戶呈現模型回應，以及相關的工具或資源結果。MCP 不會標準化模型供應商 API 或主機的用戶介面。

此流程讓 MCP 能夠透過無縫連接模型與外部工具及資料來源，支援進階、互動式和具上下文感知能力的 AI 應用程式。

## 協定架構和層級

MCP 由兩個不同的架構層組成，兩者協同運作，提供完整的通訊框架：

### 資料層

此 <strong>資料層</strong> 以 **JSON-RPC 2.0** 為基礎，實作 MCP 核心協定。此層定義訊息結構、語義和互動模式：

#### 核心元件

- **JSON-RPC 2.0 協定**: 所有通訊均使用標準化的 JSON-RPC 2.0 訊息格式，處理方法呼叫、回應和通知
- <strong>版本管理與探索</strong>: 每個要求均宣告協定版本和用戶端能力； `server/discover` 則公開伺服器支援的能力
- <strong>伺服器基本功能</strong>: 讓伺服器透過工具、資源和提示提供核心功能
- <strong>用戶端輸入</strong>: 使用 MRTR 進行用戶資訊徵詢 (以要求補充輸入)；Sampling 和 Roots 則仍是已棄用的相容性功能
- <strong>通知</strong>: 將選擇加入的變更訂閱與要求相關的進度分開處理

#### 主要功能

- <strong>協定版本協商</strong>: 採用以日期為基礎的版本編號 (YYYY-MM-DD) 以確保相容性
- <strong>能力探索</strong>: 用戶端可探索伺服器能力，並在每個要求中宣告自身能力
- <strong>明確的應用程式狀態</strong>: 狀態透過一般參數指定，例如由伺服器簽發的購物籃代碼，而非隱藏的協定工作階段；代碼絕不能取代授權

### 傳輸層

此 <strong>傳輸層</strong> 負責管理 MCP 參與者之間的通訊通道、訊息框架和驗證：

#### 支援的傳輸機制

1. **STDIO 傳輸**:
   - 透過標準輸入上的換行分隔 JSON-RPC/輸出，直接進行程序間通訊
   - 適用於同一部機器上的本機程序，無須 HTTP 接聽程式
   - 常用於本機 MCP 伺服器實作

2. **Streamable HTTP 傳輸**:
   - 使用 HTTP POST 傳送用戶端至伺服器的訊息  
   - 傳回 JSON 或要求範圍的 Server-Sent Events (SSE) 回應，即透過 HTTP 傳送的事件串流；HTTP 用戶端必須同時支援兩者
   - 支援透過網絡與遠端伺服器通訊
   - 對受保護的遠端伺服器使用 MCP 的 OAuth 授權規格
   - 沒有獨立的 GET 事件串流；選擇接收的變更會使用 POST `subscriptions/listen` 回應串流

#### 傳輸抽象

傳輸層會將通訊細節與資料層抽象分隔，令所有傳輸機制均可使用相同的 JSON-RPC 2.0 訊息格式。此抽象讓應用程式能夠無縫切換本機和遠端伺服器。

### 安全考量

MCP 實作必須遵守多項重要安全原則，確保所有協定操作均安全、可靠：

- <strong>用戶同意與控制</strong>: 存取任何資料或執行任何操作前，必須先取得用戶明確同意。用戶應能清楚控制分享哪些資料，以及授權哪些操作；直觀的用戶介面應支援用戶檢視和批准活動。

- <strong>資料私隱</strong>: 只有在取得明確同意後，才可公開用戶資料，並且必須透過適當的存取控制加以保護。MCP 實作必須防止未經授權的資料傳輸，並確保整個互動過程均維持私隱。

- <strong>工具安全</strong>: 讓用戶看見可用工具及其呼叫方式，並可拒絕使用；敏感或影響重大的操作須先確認。MCP 不要求每次呼叫都另設確認對話框。即使主機已批准呼叫，伺服器端仍須進行授權。

這些屬於實作責任，並非僅使用
MCP 就能保證的事項。使用 HTTP 時，請驗證 `Origin`，並將本機開發接聽程式繫結至
loopback，亦要驗證受保護的要求。請參閱
[傳輸安全要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## 程式碼範例：主要元件

以下完整的 stdio 伺服器會公開一個 `add` 工具。算術運算令範例保持
確定性：無須天氣 API、憑證或模型供應商帳戶。
每個 SDK 都會處理框架、探索、每個要求的中繼資料和結果封套。
請使用為 MCP 設定的用戶端 `2026-07-28`，而非 `initialize`專用用戶端。
以下是參考實作，並非理解概念所
必需。若要跟隨引導設定，請執行
[第一個伺服器課程](../03-GettingStarted/01-first-server/README.md) ；
該課程會提供環境和測試工作流程。

### .NET：屬性和相依性注入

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

使用 `dotnet build`建置。設定 MCP 用戶端以啟動 `dotnet` ，並以
編譯後的 `ConceptsServer.dll` 路徑作為引數。使用已編譯的 DLL
而非 `dotnet run` ，以免建置輸出污染 stdout。
屬性用來描述工具；.NET 泛型主機會註冊工具，並負責
伺服器程序的關閉。此 .NET 託管抽象並非本課程前文
所述的 AI 主機。
明確指定的協定版本會拒絕舊版初始化。

來源： [C# SDK v2.4.0 快速入門](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
及 [協定版本選項](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java：現代伺服器功能

Java SDK 會將現代協定分拆為
`io.modelcontextprotocol.modern`。工具功能同時提供清單操作
和名稱查找；傳輸層無須初始化交握即可提供協定服務。
使用 JDK 25 和 Maven 建立空白專案目錄，並將此

放入其中：
`pom.xml` 在專案中建立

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

目錄，然後將此內容儲存為 `src/main/java` 建置類別並複製其執行階段相依項目：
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

設定用戶端以啟動

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

，並提供引數 `java` ，以及 `-cp`,
`target/classes;target/dependency/*`；將專案 `AddServer`目錄設為工作目錄。在 Linux 和 macOS 上，請使用
而非 `:` 作為類別路徑分隔符。此功能會在
`;` 處理常式執行前驗證參數。使用
讓程序保持運作，直至 stdin 關閉。 `start().block()` 如需以框架為基礎的 Java 專案及建置指示，請使用

第一個伺服器 Java 方案
[。](../03-GettingStarted/01-first-server/solution/java/README.md).
來源： [現代 stdio 伺服器測試範例](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
及 [已驗證的工具功能](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python：型別提示和裝飾器

請使用 Python 3.13.17 和官方 `mcp` 套件，而非另一個
第三方 `fastmcp` 套件：

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

使用支援 `--python`的近期 pip 執行安裝指令，或
啟用 `.venv` 後執行 `python -m pip install "mcp==2.3.0"`.
將此內容儲存為 `server.py`:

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
並提供絕對 `server.py` 路徑。型別提示會產生參數結構描述；
裝飾器則會註冊函式。此伺服器支援現代要求；
SDK 亦支援舊版用戶端，因此檢查本課程時，請明確將用戶端設定為
`2026-07-28` 。

來源： [Python SDK v2.3.0 最精簡伺服器](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
及 [伺服器實作](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript：結構描述和伺服器工廠

請使用 Node.js 26.14.0。在空白目錄中安裝模組化伺服器
套件和 Zod：

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

將此內容儲存為 `server.mjs` (； `.mjs` 副檔名會啟用 ES 模組):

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
`registerTool` 會將已驗證的結構描述與其實作配對。
`serveStdio` 會選擇現代服務模式；在此 SDK 中，直接將伺服器連接至
`StdioServerTransport` 屬於舊版方式，即使已設定版本
亦然。 `legacy: "reject"` 可防止意外回退。

資料來源： [TypeScript SDK v2.4.0 註冊範例](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
以及 [現代 stdio 入口點](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### 嘗試在不同語言中執行相同操作

如果你已設定好現代用戶端，請傳送 `server/discover`，然後 `tools/list`，並呼叫 `add`
並傳入 `{"a": 2, "b": 3}`。結果應代表 `5`。SDK 可能會以不同方式包裝
基本類型結果，因此請檢查 `content` 以及（如有）
`structuredContent` 而不要假設所有 SDK 都會傳回完全相同的文字。
另外，傳入非數字引數，並確認操作會失敗，而不是產生
成功的總和。檢查探索結果中支援的版本，以及實際請求的
中繼資料：程序正在執行本身並不能證明它所使用的協定。

所有四個內嵌伺服器都使用 stdio，並等待用戶端輸入；在
一般終端機中執行其中一個，不會列印聊天回應。標準輸出應只用於
MCP 訊息，診斷資訊則使用標準錯誤。如果用戶端無法啟動
伺服器，請檢查可執行檔、指令碼或 DLL 的絕對路徑、工作
目錄，以及已安裝的 SDK 版本。如果探索失敗，請檢查
用戶端使用的是 `2026-07-28` 而不是較舊的初始化握手。
請檢查伺服器的標準錯誤輸出，而不要假設正在執行的程序
正在回應。如需循序引導的用戶端，請參閱
[用戶端課程](../03-GettingStarted/02-client/README.md).

## 安全性與授權

MCP 內置多種概念和機制，用於在整個協定中管理安全性與授權：

1. <strong>工具權限控制</strong>:  
  用戶端可以指定模型在每個請求或工作流程中可使用哪些工具。
  這可減少模型意外接觸資料的風險，但並非伺服器端的存取
  控制。伺服器必須在每個請求中獨立授權呼叫者。

2. <strong>身份驗證</strong>:  
  受保護的遠端伺服器會遵循 MCP OAuth 授權規範。
  請為預期資源驗證 bearer token，並區分
  身份驗證 (誰在呼叫) 與授權 (他們可以做甚麼).

3. <strong>驗證</strong>:  
  每個工具都會定義預期類型和限制，伺服器必須在執行前驗證
  引數。單靠結構描述驗證並不能防止注入：
  在實作中使用參數化資料庫查詢、安全的子程序 API，以及明確的路徑
  界線。

4. <strong>速率限制</strong>:  
  為防止濫用並確保公平使用伺服器資源，MCP 伺服器可以
  對工具呼叫和資源存取實施速率限制。速率限制可以按用戶、
  憑證、操作或全域套用。

結合這些機制後，MCP 可為語言模型與外部工具及資料來源的整合提供安全基礎，同時讓用戶和開發人員精細控制存取權限和使用方式。

## 協定訊息與通訊流程

MCP 通訊使用結構化的 **JSON-RPC 2.0** 訊息，促進主機、用戶端與伺服器之間清晰可靠的互動。協定會為不同類型的操作定義特定訊息模式：

### 核心訊息類型

#### 請求中繼資料與探索

- <strong>每個請求的中繼資料</strong>: 每個 `2026-07-28` 請求都是獨立完整的。
  中的協定版本和用戶端功能 `_meta` 均為必需。用戶端
  身份 (`clientInfo`) 則屬於 SHOULD：本課程的範例會按
  慣例傳送該項資料，並接受沒有該資料的請求。三者都是用戶端自行聲明的
  身份聲明，並非身份驗證；切勿以此作為
  授權請求的依據。 `identity-is-optional` 步驟會在
  [3.17 線路記錄](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  中測試此項目。
- **`server/discover` 請求**: 在用戶端需要時，取得支援的協定版本、伺服器
  身份、功能與擴充功能。
- **Streamable HTTP 標頭**: HTTP 請求會包含 `MCP-Protocol-Version` 和
  `Mcp-Method`; `tools/call`, `resources/read`，亦會包含 `prompts/get` ，以配合本文的
  `Mcp-Name`或資源 `name` 。協定標頭 `uri`必須與本文中的版本中繼資料一致。
  協定標頭

握手和協定層級的工作階段 ID 屬於較早期的協定版本，並非 MCP `initialize`/`notifications/initialized` 的一部分
。 `2026-07-28`.

#### 探索訊息

- **`tools/list` 請求**: 從伺服器探索可用工具
- **`resources/list` 請求**: 列出可用資源 (資料來源)
- **`prompts/list` 請求**: 取得可用的提示範本

#### 執行訊息

- **`tools/call` 請求**: 使用提供的參數執行指定工具
- **`resources/read` 請求**: 從指定資源取得內容
- **`prompts/get` 請求**: 擷取提示範本，可選擇提供參數

#### 用戶端輸入請求

- **`elicitation/create`**: 伺服器透過用戶端介面
  在處理用戶端請求時，向用戶索取輸入。
- **`sampling/createMessage`**: 已棄用的伺服器請求，用於要求 LLM 完成內容。
- **`roots/list`**: 已棄用的伺服器請求，用於取得用戶端檔案系統根目錄。

在 `2026-07-28`之下，伺服器對用戶端的輸入請求會使用多輪往返
`InputRequiredResult` 模式，而非依賴持續存在的工作階段。

#### 通知訊息

變更通知需要支援的 `subscriptions/listen` 請求，並附上相應的選擇加入篩選條件及確認回覆。它們不會廣播
給每個已連線的用戶端：
通知

- **`notifications/tools/list_changed`**: 伺服器通知用戶端工具變更
- **`notifications/resources/list_changed`**: 伺服器通知用戶端資源變更  
- **`notifications/prompts/list_changed`**: 伺服器通知用戶端提示變更

請求範圍的 `notifications/progress` 需要用戶端提供進度 token，並且會與其來源請求保持關聯，並非與
變更訂閱串流關聯。已完成且可快取的探索、清單及
資源讀取結果需要
和 `ttlMs` ；使用所公布的 `cacheScope`新鮮度設定，並按授權情境隔離私人快取，而不只是按
用戶區分。不要快取 MRTR 中間結果，亦不要快取帶有
或
`inputResponses` 的重試結果。請參閱 `requestState`訂閱
[以及](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
快取 [。](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### 訊息結構

所有 MCP 訊息均遵循 JSON-RPC 2.0 格式，包含：

- <strong>請求訊息</strong>: 包含 `id` 和 `method`；現代 MCP 請求亦必須包含 `params._meta`，即使基礎 JSON-RPC 規範將其列為 `params` 可選項
- <strong>回應訊息</strong>: 包含 `id` 以及 `result` 或 `error`  
- <strong>通知訊息</strong>: 包含 `method` 以及可選的 `params` (無 `id` 或預期回應)

成功的結果物件亦必須包含 `resultType`: `"complete"` ，表示最終
結果；或包含 `"input_required"` ，表示 MRTR 中間結果。若缺少
`resultType` ，則只有在伺服器使用較早期協定 `"complete"` 版本時，才將其視為
；2026-07-28 伺服器 MUST 傳送此項目。用戶端 MUST 將不認識的
`resultType` 值視為無效。協定錯誤
會使用 JSON-RPC `error`；工具執行失敗則可以是已完成的
工具結果，並帶有 `isError: true`。兩者都不可視為成功輸出。

這種結構化通訊可確保互動可靠、可追蹤且可擴充，支援即時更新、工具串接和穩健錯誤處理等進階情境。

### Tasks 擴充功能

在 MCP `2026-07-28`中，Tasks 是官方擴充功能，而非實驗性
核心功能。它採用重新設計的 `tasks/get`, `tasks/update`生命週期；
`tasks/cancel` 已移除。實驗性的 `tasks/list` Tasks API 與此擴充功能不向後相容。請參閱
`2025-11-25` MCP 變更內容：2026-07-28 規範
[。](./mcp-2026-07-28.md).

**Tasks** 提供持久執行包裝器，以便延後擷取結果及
追蹤狀態：

- <strong>長時間執行的操作</strong>: 追蹤高成本運算、工作流程自動化和批次處理
- <strong>延後取得結果</strong>: 輪詢工作狀態，並在操作完成時擷取結果
- <strong>狀態追蹤</strong>: 透過定義的生命週期狀態監察工作進度
- <strong>多步驟操作</strong>: 支援跨越多次互動的複雜工作流程

Tasks 會包裝標準 MCP 請求，讓無法即時完成的操作可採用非同步執行模式。

## 重點摘要

- <strong>架構</strong>: MCP 採用用戶端—伺服器架構，由主機管理與伺服器的多個用戶端連線
- <strong>參與者</strong>: 生態系統包括主機 (AI 應用程式)、用戶端 (協定連接器)和伺服器 (功能提供者)
- <strong>傳輸機制</strong>: 通訊支援 stdio (本機) 以及 Streamable
  HTTP (遠端傳輸); `2026-07-28` 移除了獨立的 GET 事件串流
- <strong>核心原語</strong>: 伺服器會公開工具 (可執行函式)、資源 (資料來源)和提示 (範本)
- <strong>用戶端原語</strong>: Elicitation 支援用戶輸入，而 Sampling 和
  Roots 則僅作為已棄用的相容性功能保留
- <strong>擴充功能</strong>: 官方 Tasks 擴充功能提供持久執行
  包裝器，以支援長時間執行的操作
- <strong>協定基礎</strong>: 以 JSON-RPC 2.0 為基礎，並採用以日期為基準的版本編號
  (目前版本： `2026-07-28`)
- <strong>即時功能</strong>: 支援選擇加入變更訂閱，以及請求範圍的進度通知
- <strong>安全至上</strong>: 明確的用戶同意、資料私隱保護和安全傳輸都是核心要求

## 練習

毋須安裝任何項目即可練習：

1. 用戶要求助理將 2 和 3 相加。在這個情境中，指出主機、用戶端、伺服器、
   工具、輸入和結果。
2. 說出主機在呼叫會造成重大影響的工具前應採取的一項行動。
3. 設計一個適用於你所在領域的工具。寫出其名稱、輸入參數、
   預期輸出，以及模型可能會建議使用它的情況。

**檢查答案:** 助理應用程式是主機，其 MCP 元件
是用戶端，而計算機程式是伺服器。它的 `add` 工具
會接收 `2` 和 `3` ，並傳回 `5`。若操作敏感或會造成重大影響，主機應顯示該操作並徵求
確認；伺服器仍必須授權該請求。你自行設計的工具，答案會因人而異。
。

---

## 下一步

請繼續閱讀 [2026-07-28 修訂版](./mcp-2026-07-28.md) 以了解
目前的請求模型並辨識較舊的範例。然後建立一個
[首個伺服器](../03-GettingStarted/01-first-server/README.md)。
[安全性課程](../02-Security/README.md) 會接續入門實作
系列。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->