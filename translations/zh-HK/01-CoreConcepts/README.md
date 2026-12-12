# MCP 核心概念：主機、客戶端和伺服器

**上一頁:** [MCP 簡介](../00-Introduction/README.md) ·
**下一頁:** [2026-07-28 修訂版](./mcp-2026-07-28.md)

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![MCP 核心概念](../../../translated_images/zh-HK/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

選取上方圖片以觀看可選的課程影片。影片可能展示
較早期的協定修訂版；本課程會介紹目前的請求模型。

「 [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
」為應用程式連接外部工具及
資料提供標準方法。大型語言模型（ (LLM) ）可以建議使用工具，但
是否傳送請求以及分享哪些資料，則由應用程式決定。

**先修要求:** 請先閱讀 [簡介](../00-Introduction/README.md)。本概念練習
毋須編程環境、帳戶或 MCP 經驗。
即可完成。

**預計時間:** 20–40 分鐘，不包括設定和下載時間。請閱讀
架構、伺服器原語、資訊流和重點摘要，然後
完成練習。協定細節和特定語言的程式碼
屬於可選的參考資料；完成第一個伺服器課程後再回來閱讀。

## 須知用語

- **協定:** 用於交換訊息的一套共識規則。
- **主機:** 你所使用的應用程式。其 <strong>客戶端</strong> 會向
  <strong>伺服器</strong>, 傳送 MCP 訊息；伺服器是提供功能的程式。
- **傳輸方式:** 訊息的傳送方式。標準輸入/輸出（ (stdio) ）用於連接
  本機程序；Streamable HTTP 則透過 HTTP 傳送訊息。
- **JSON-RPC:** 以 JSON 編寫的請求和回應格式。
  <strong>結構描述</strong> 會描述資料的格式和限制，例如工具輸入。
- **功能:** 受支援的功能。 <strong>探索</strong> 讓客戶端了解
  伺服器支援的功能； **URI** 則是資源的識別碼。
- **多次往返請求 (MRTR):** 伺服器會傳回
  需要輸入的結果，而客戶端可以按要求提供輸入並重試。

## 主要學習目標

完成本課程後，你將能夠：

- 了解 MCP 客戶端—伺服器架構。
- 識別主機、客戶端和伺服器的角色與責任。
- 分析令 MCP 成為靈活整合層的核心功能。
- 了解 MCP 生態系統中的資訊流。
- 描述安全的工具請求，並透過例子檢視自己是否理解。

## 深入了解 MCP 架構

MCP 生態系統以客戶端—伺服器模型為基礎。這種模組化結構讓 AI 應用程式能有效率地與工具、資料庫、API 和脈絡資源互動。以下會逐一介紹這個架構的核心組件。

MCP 的核心採用客戶端—伺服器架構，讓主機應用程式可以連接多部伺服器：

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
- **MCP 客戶端**: 維持與一部伺服器之間單一邏輯關係的協定組件；MCP
  請求不依賴單一持續 `2026-07-28` 連線或工作階段
  。
- **MCP 伺服器**: 透過標準化的 Model Context Protocol 各自提供特定功能的輕量程式
- <strong>本機資料來源</strong>: MCP 伺服器可安全存取的電腦檔案、資料庫和服務
- <strong>遠端服務</strong>: 可透過互聯網存取的外部系統，MCP 伺服器可透過 API 連接這些系統。

MCP 規格是一項不斷演進、採用日期版本編號的標準，格式為
(YYYY-MM-DD)。目前的穩定協定版本是 **2026-07-28**
(截至 2026 年 12 月 3 日核對)。請參閱
[2026-07-28 協定規格](https://modelcontextprotocol.io/specification/2026-07-28/).

> **目前版本:** MCP `2026-07-28` 在傳輸層移除
> 握手和協定層 `initialize` 工作階段 ID，令協定成為無狀態。新版本亦正式確立 Extensions 架構，並將
> Roots、Sampling 和 Logging 標記為棄用，改用較新的模式。請參閱
> 。
> [MCP 有何變更：2026-07-28 規格](./mcp-2026-07-28.md)
> 了解相關說明和遷移指引。以下的可選程式碼例子以
> 為目標版本 `2026-07-28`；版本課程會標示其歷史比較。

### 1. 主機

在 Model Context Protocol（ (MCP), **）中，主機** 是 AI 應用程式，也是使用者與協定互動的主要介面。主機透過專用客戶端協調多部 MCP 伺服器，每部伺服器各自對應一個邏輯客戶端關係。主機的例子包括：

- **AI 應用程式**: Claude Desktop、Visual Studio Code、Claude Code
- <strong>開發環境</strong>: 整合 MCP 的 IDE 和程式碼編輯器  
- <strong>自訂應用程式</strong>: 專門打造的 AI 代理和工具

<strong>主機</strong> 是負責協調 AI 模型互動的應用程式。它們會：

- **協調 AI 模型**: 執行或與 LLM 互動以產生回應，並協調 AI 工作流程
- <strong>管理客戶端關係</strong>: 為每部 MCP 伺服器建立和管理一個客戶端
  供主機使用
- <strong>控制使用者介面</strong>: 處理對話流程、使用者互動和回應呈現  
- <strong>執行安全管控</strong>: 管理權限、安全限制和驗證
- <strong>處理使用者同意</strong>: 管理使用者對分享資料和執行工具的批准

### 2. 客戶端

<strong>客戶端</strong> 是主機為個別 MCP 伺服器建立的協定組件。
這是邏輯上的一對一關係，並不要求維持
持續的網絡連線。在 MCP `2026-07-28`中，每個請求都
包含完整資料，任何伺服器實例均可處理。

<strong>客戶端</strong> 是主機應用程式內的連接器組件。它們會：

- <strong>協定通訊</strong>: 傳送 JSON-RPC 2.0 請求，例如 `tools/call`, `resources/read`和 `prompts/get`；使用者的聊天訊息本身並非 MCP 請求
- <strong>功能探索</strong>: 使用 `server/discover` 了解伺服器支援的
  協定版本、功能和擴充功能
- <strong>執行工具</strong>: 傳送經主機授權的工具呼叫，並將結果傳回主機
- <strong>即時更新</strong>: 選擇接收受支援的變更通知，方法是使用 `subscriptions/listen`
- <strong>處理回應</strong>: 解碼協定結果；主機決定哪些內容會傳送給模型和使用者介面

### 3. 伺服器

<strong>伺服器</strong> 是向 MCP 客戶端提供脈絡、工具和功能的程式。它們可以在本機執行，亦即與主機 (位於同一部電腦) ；也可以遠端執行，亦即 (位於外部平台)，並負責處理客戶端請求和提供結構化回應。伺服器透過標準化的 Model Context Protocol 提供特定功能。

<strong>伺服器</strong> 是提供脈絡和功能的服務。它們會：

- <strong>註冊功能</strong>: 註冊並提供可用的原語 (資源、提示和工具) 予客戶端
- <strong>處理請求</strong>: 接收並執行客戶端傳來的工具呼叫、資源請求和提示請求
- <strong>提供脈絡</strong>: 提供脈絡資訊和資料，以改善模型回應
- <strong>狀態管理</strong>: 在需要時，透過明確傳遞的控制代碼維持應用程式狀態
  於請求中；MCP `2026-07-28` 沒有協定層級的工作階段
- <strong>即時通知</strong>: 只向透過 `subscriptions/listen`選擇接收通知的客戶端傳送變更通知；與請求相關的進度會留在原始請求的回應串流中

任何人均可開發伺服器，透過專門功能擴展模型能力；伺服器亦支援本機和遠端部署。

### 4. 伺服器原語

Model Context Protocol（ (MCP) ）中的伺服器提供三種核心 <strong>原語</strong> ，構成客戶端、主機和語言模型之間豐富互動的基本組件。這些原語會指定協定可提供的脈絡資訊和動作類型。

MCP 伺服器可以提供以下三種核心原語中的任意組合：

#### 資源

<strong>資源</strong> 是向 AI 應用程式提供脈絡資訊的資料來源。資源代表靜態或動態內容，有助提升模型的理解和決策能力：

- <strong>脈絡資料</strong>: 供 AI 模型使用的結構化資訊和脈絡
- <strong>知識庫</strong>: 文件庫、文章、手冊和研究論文
- <strong>本機資料來源</strong>: 檔案、資料庫和本機系統資訊  
- <strong>外部資料</strong>: API 回應、網絡服務和遠端系統資料
- <strong>動態內容</strong>: 會根據外部狀況更新的即時資料

資源以 URI 識別，並支援透過 `resources/list` 探索，以及透過 `resources/read` 方法擷取：

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

這些 URI 只是示意性識別碼，並非存取那些系統的請求。
參數化資源會透過 `resources/templates/list`.
主機選擇要納入模型脈絡的資源內容。

#### 提示

<strong>提示</strong> 是可重用的範本，有助組織與語言模型的互動。它們提供標準化的互動模式和範本化工作流程：

- <strong>範本式互動</strong>: 預先編排的訊息和對話開場白
- <strong>工作流程範本</strong>: 常見工作和互動的標準化步驟
- <strong>少樣本示例</strong>: 以示例引導模型的範本
- <strong>由主機選取的指示</strong>: 主機可以納入模型脈絡的範本；伺服器不能藉此覆寫主機的系統指示
- <strong>動態範本</strong>: 可按特定脈絡調整的參數化提示

提示支援變數代入，並可透過 `prompts/list` 探索和擷取： `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

這是示意性範本文字，並非 MCP 線上訊息，也不是必須使用的
插值語法。伺服器會實作引數代入；使用者
一般會透過主機選取提示。

#### 工具

<strong>工具</strong> 是模型可以建議使用的可執行函式。主機會套用政策和同意檢查，然後由其 MCP 客戶端將呼叫傳送至伺服器。工具代表 MCP 生態系統中的「動詞」：

- <strong>可執行函式</strong>: 模型可以透過指定參數呼叫的獨立操作
- <strong>外部系統整合</strong>: API 呼叫、資料庫查詢、檔案操作和計算
- <strong>獨特識別</strong>: 每項工具都有獨特名稱、描述和參數結構描述
- **結構化輸入/／輸出（**: 工具接受經驗證的參數，並傳回具結構和型別的回應
- <strong>執行動作的能力</strong>: 讓模型執行實際操作和擷取即時資料

工具以 JSON Schema 定義，用於驗證參數，並透過 `tools/list` 探索及透過 `tools/call`執行。工具亦可包含 <strong>圖示</strong> 作為額外中繼資料，改善使用者介面的呈現。

<strong>工具註釋</strong>: 工具支援描述預期行為的行為註釋 (例如 `readOnlyHint`, `destructiveHint`) 。這些註釋屬於不可信提示，並非授權或安全證明。

以下概念性工具定義是協定資料，並非 SDK 註冊呼叫：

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
實作中驗證引數，並套用任何省略引數的預設值；JSON Schema `default` 註釋不會填入值。
將 MCP 工具轉換為模型供應商支援的格式時，請保留完整的
`inputSchema`，包括 `$defs`、參照和組合關鍵字。不要
只根據 `properties` 和 `required`重建結構描述。如果供應商
不支援某項結構描述功能，請說明該限制，不要默默刪除
限制。即使主機也會驗證，仍須保留伺服器端驗證。
請參閱最後的 [工具結構描述規則](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## 客戶端原語

在 Model Context Protocol（ (MCP), **）中，客戶端** 可以提供原語，讓伺服器向主機應用程式請求額外功能。這些客戶端原語讓伺服器實作更豐富、互動性更高，並可使用 AI 模型功能和使用者互動。

### Sampling

> **在 MCP 中已棄用 `2026-07-28`:** Sampling 仍可供
> 相容性用途使用，但新的實作應直接整合 LLM 供應商 API。它可能會在 2027 年 7 月 28 日或之後
> 發布的首個規格修訂版中移除。請參閱
> 。
> [MCP 有何變更：2026-07-28 規格](./mcp-2026-07-28.md).

**Sampling** 讓伺服器向客戶端的 AI 應用程式請求語言模型補全。這項原語讓伺服器無須嵌入自己的模型相依項目，也能使用 LLM 功能：

- <strong>不依賴特定模型的存取方式</strong>: 伺服器可以請求補全，而毋須加入 LLM SDK 或管理模型存取權
- **以請求為範圍的 AI**: 伺服器可以在處理受支援的客戶端請求時，按主機政策請求補全
- **遞迴 LLM 互動**: 支援伺服器需要 AI 協助處理工作的複雜情境
- <strong>動態內容生成</strong>: 讓伺服器使用主機的模型建立脈絡回應
- <strong>支援工具呼叫</strong>: 伺服器可以包含 `tools` 和 `toolChoice` 參數，讓客戶端的模型在 Sampling 期間呼叫工具

在此修訂版中，相容性 Sampling 會將 `sampling/createMessage` 嵌入
一項 `InputRequiredResult`中；它並非獨立的伺服器至客戶端 RPC。

### Roots

> **在 MCP 中已棄用 `2026-07-28`:** Roots 仍可供
> 相容性用途使用，但新的實作應透過
> 工具參數、資源 URI 或伺服器設定。Roots 可於
> 2027 年 7 月 28 日或之後發布的首個規格修訂版本中移除。請參閱
> 《MCP 有何變更：2026-07-28 規格》
> [MCP 有何變更：2026-07-28 規格](./mcp-2026-07-28.md).

**Roots** 為用戶端提供標準化方式，以識別對伺服器有關的檔案系統
位置：

- <strong>檔案系統提示</strong>: 識別與要求相關的目錄和檔案
- <strong>分開授權</strong>: 不會授予存取權或強制執行安全界限
- <strong>每個要求的能力</strong>: 用戶端會在要求中繼資料中宣告支援 Roots
- **以 URI 為基礎的識別**: Roots 使用 `file://` URI 識別可存取的目錄和檔案

在 MCP `2026-07-28`中，伺服器會在處理支援的用戶端要求期間，透過 `roots/list` 要求
`InputRequiredResult` ，用戶端
會在重試原始要求時傳回 roots。

### 引導輸入

<strong>引導輸入</strong> 讓伺服器可以透過用戶端介面向用戶要求更多資料或確認：

- <strong>用戶輸入要求</strong>: 伺服器可在執行工具時按需要要求更多資料
- <strong>確認對話框</strong>: 就敏感或影響重大的操作要求用戶批准
- <strong>互動工作流程</strong>: 讓伺服器建立逐步的用戶互動
- <strong>動態參數收集</strong>: 在執行工具期間收集缺少或可選的參數

引導輸入使用 `elicitation/create` 方法，在
`InputRequiredResult` 中透過用戶端介面收集用戶輸入。
主機必須宣告相關的引導輸入能力。它可以拒絕
或取消，而伺服器不得假設會進行重試。表單引導輸入
不得收集密碼、權杖或其他敏感憑證。

**URL 模式引導輸入**: 伺服器可以要求透過頻外網頁互動。
主機會向用戶顯示目的地以供檢視；完成該互動
本身並不代表獲授權執行無關的工具操作。在此
修訂版本中，用戶端會透過重試原始要求得知結果，而非
透過 `notifications/elicitation/complete`.

### 記錄

> **在 MCP 中已棄用 `2026-07-28`:** 記錄仍可使用，以維持
> 相容性，但新實作應在 `stderr` 配合 stdio 使用，並採用
> OpenTelemetry 進行結構化可觀測性。記錄可於
> 2027 年 7 月 28 日或之後發布的首個規格修訂版本中移除。請參閱
> [《MCP 有何變更：2026-07-28 規格》](./mcp-2026-07-28.md).

<strong>記錄</strong> 讓伺服器可以向用戶端傳送結構化記錄訊息，以便除錯、監察及掌握運作情況：

- <strong>除錯支援</strong>: 讓伺服器提供詳細的執行記錄，以便疑難排解
- <strong>運作監察</strong>: 向用戶端傳送狀態更新和效能指標
- <strong>錯誤報告</strong>: 提供詳細的錯誤背景資料和診斷資訊
- <strong>審核軌跡</strong>: 建立全面的伺服器操作和決策記錄

相容性記錄要求在 `io.modelcontextprotocol/logLevel` 中包含
原始要求的 `_meta`；若沒有此項，伺服器不得發出
`notifications/message`. `logging/setLevel` 已移除。切勿將診斷
記錄寫入 stdio 伺服器的 stdout，因為該位置保留作傳送通訊協定訊息之用。

## MCP 中的資訊流

模型上下文協定 (MCP) 定義主機、用戶端、伺服器和模型之間的結構化資訊流。了解此流程有助釐清如何處理用戶要求，以及如何將外部工具和資料整合至模型回應中。

- <strong>主機建立用戶端</strong>
  主機會使用 stdio 或 Streamable HTTP 這兩種標準傳輸方式，為伺服器建立通訊協定用戶端。自訂傳輸方式需要明確協定；WebSocket 並非標準 MCP 傳輸方式。

- <strong>版本和能力探索</strong>
  用戶端可呼叫 `server/discover` 以了解伺服器支援的版本和能力。每個要求都會在 `_meta`中帶上版本和用戶端能力；初始化交握不會建立工作階段。

- <strong>用戶要求</strong>  
  用戶與主機互動 (例如輸入提示或指令)。主機負責協調模型對話；MCP 用戶端不會取代主機，也不會代替主機呼叫模型。

- <strong>使用資源或工具</strong>  
  - 用戶端可向伺服器要求額外上下文或資源 (例如檔案、資料庫項目或知識庫文章) 以豐富模型的理解。
  - 如果模型提出使用工具 (例如擷取資料或進行計算)，主機會在用戶端將名稱和參數傳送至伺服器前，檢查權限和所需的批准。

- <strong>伺服器執行</strong>  
  伺服器收到資源或工具要求後，會執行所需操作 (例如執行函式、查詢資料庫或擷取檔案)，然後以結構化格式向用戶端傳回結果。

- <strong>產生回應</strong>  
  用戶端會將通訊協定結果傳回主機。主機會將伺服器內容視為不受信任的資料，並決定在模型互動中加入哪些內容。

- <strong>呈現結果</strong>  
  主機會向用戶呈現模型的回應，以及相關工具或資源結果。MCP 不會標準化模型供應商 API 或主機的用戶介面。

此流程讓 MCP 能夠透過無縫連接模型與外部工具及資料來源，支援進階、互動式和具上下文感知能力的 AI 應用程式。

## 通訊協定架構和層次

MCP 由兩個不同的架構層組成，兩者協同運作以提供完整的通訊框架：

### 資料層

「 <strong>資料層</strong> 」使用 **JSON-RPC 2.0** 作為基礎，實作 MCP 核心通訊協定。此層定義訊息結構、語義和互動模式：

#### 核心元件

- **JSON-RPC 2.0 通訊協定**: 所有通訊均使用標準化 JSON-RPC 2.0 訊息格式進行方法呼叫、回應和通知
- <strong>版本控制和探索</strong>: 按每個要求宣告通訊協定版本和用戶端能力； `server/discover` 則會公開伺服器支援情況
- <strong>伺服器原語</strong>: 讓伺服器透過工具、資源和提示提供核心功能
- <strong>用戶端輸入</strong>: 使用 MRTR 進行用戶引導輸入 (要求額外輸入)；Sampling 和 Roots 仍是已棄用的相容性功能
- <strong>通知</strong>: 將選擇加入的變更訂閱與要求相關的進度分開處理

#### 主要功能

- <strong>通訊協定版本協商</strong>: 採用以日期為基礎的版本控制 (YYYY-MM-DD) 以確保相容性
- <strong>能力探索</strong>: 用戶端可探索伺服器能力，並在每個要求中宣告自身能力
- <strong>明確的應用程式狀態</strong>: 狀態透過一般參數（例如伺服器簽發的購物籃識別碼）傳遞，而非隱藏的通訊協定工作階段；識別碼絕不能取代授權

### 傳輸層

「 <strong>傳輸層</strong> 」管理 MCP 參與者之間的通訊通道、訊息框架和驗證：

#### 支援的傳輸機制

1. **STDIO 傳輸**:
   - 在標準輸入上使用以換行符分隔的 JSON-RPC/輸出進行直接程序通訊
   - 適用於同一部電腦上沒有 HTTP 接聽程式的本機程序
   - 常用於本機 MCP 伺服器實作

2. **Streamable HTTP 傳輸**:
   - 使用 HTTP POST 傳送用戶端至伺服器的訊息  
   - 會傳回 JSON 或要求範圍內的伺服器傳送事件 (SSE) 回應，即透過 HTTP 傳送的事件串流；HTTP 用戶端必須同時支援
   - 支援跨網絡的遠端伺服器通訊
   - 使用 MCP 的 OAuth 授權規格保護遠端伺服器
   - 沒有獨立的 GET 事件串流；選擇加入的變更會使用 POST `subscriptions/listen` 回應串流

#### 傳輸抽象層

傳輸層會將通訊細節與資料層抽象分離，讓所有傳輸機制都能使用相同的 JSON-RPC 2.0 訊息格式。此抽象讓應用程式能夠在本機和遠端伺服器之間無縫切換。

### 安全考慮

MCP 實作必須遵守多項重要安全原則，以確保所有通訊協定操作均安全、可靠和穩妥：

- <strong>用戶同意和控制</strong>: 存取任何資料或執行任何操作前，用戶必須明確同意。用戶應能清楚控制要分享哪些資料，以及授權哪些操作，並透過直觀的用戶介面檢視和批准相關活動。

- <strong>資料私隱</strong>: 只有在取得明確同意後，才可公開用戶資料，並必須以適當的存取控制加以保護。MCP 實作必須防止未經授權的資料傳輸，並確保整個互動過程都維持私隱。

- <strong>工具安全</strong>: 讓用戶看見可用工具及其呼叫方式，並確保用戶可以拒絕；對敏感或後果重大的操作則須確認。MCP 不要求每次呼叫都另設確認對話框。即使用戶端主機已批准呼叫，伺服器端仍須進行授權。

這些是實作方的責任，並非單靠
使用 MCP 就能保證。對於 HTTP，請驗證 `Origin`，將本機開發接聽程式綁定至
loopback，並驗證受保護的要求。請參閱
[傳輸安全要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## 程式碼範例：主要元件

以下完整的 stdio 伺服器會公開一個 `add` 工具。算術運算令範例保持
確定性：不需要天氣 API、憑證或模型供應商帳戶。
每個 SDK 都會處理框架、探索、每個要求的中繼資料和結果封套。
請使用設定為 MCP 的用戶端 `2026-07-28`，而非 `initialize`僅支援該項功能的用戶端。
以下是參考實作，並非概念
練習的先決條件。如要按照指引設定，請改為執行
[第一個伺服器課程](../03-GettingStarted/01-first-server/README.md) ；
該課程會提供環境和測試工作流程。

### .NET：屬性和相依性注入

使用 .NET SDK 10 建立主控台專案，並加入固定版本的套件：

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
已編譯的 `ConceptsServer.dll` 路徑作為其參數。使用已編譯的 DLL
而非 `dotnet run` ，避免建置輸出干擾 stdout。
屬性用於描述工具；.NET 泛型主機會註冊工具並負責
伺服器程序的關閉。此 .NET 主機抽象層並非本課程前文
所述的 AI 主機。
明確的通訊協定版本會拒絕舊版初始化。

來源： [C# SDK v2.4.0 快速入門](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
及 [通訊協定版本選項](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java：現代伺服器功能

Java SDK 將現代通訊協定分成
`io.modelcontextprotocol.modern`。工具功能同時提供清單操作
和名稱查詢；傳輸層提供通訊協定服務時不需要初始化
交握。

使用 JDK 25 和 Maven，建立空白專案目錄，並將此
`pom.xml` 放入其中：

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

在專案中建立 `src/main/java` 目錄，然後將此內容儲存為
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

設定用戶端以啟動 `java` 並附上參數 `-cp`,
`target/classes;target/dependency/*`和 `AddServer`，並以專案
目錄作為其工作目錄。在 Linux 和 macOS 上，請使用 `:` 而非
`;` 作為類別路徑分隔符。此功能會在
處理常式執行前驗證參數。使用 `start().block()` 讓程序保持執行，直至 stdin 關閉。

如要使用以框架為基礎的 Java 專案及建置指示，請使用
[第一個伺服器 Java 方案](../03-GettingStarted/01-first-server/solution/java/README.md).
來源： [現代 stdio 伺服器測試樣本](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
及 [已驗證的工具功能](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python：型別提示和裝飾器

使用 Python 3.13.17 和官方 `mcp` 套件，而非獨立的
第三方 `fastmcp` 套件：

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

使用支援 `--python`的近期 pip 執行安裝指令，或
啟用 `.venv` 並執行 `python -m pip install "mcp==2.3.0"`.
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

設定用戶端以啟動虛擬環境的 Python 解譯器
，並使用絕對 `server.py` 路徑。型別提示會產生參數結構描述；
裝飾器則會註冊函式。此伺服器支援現代要求；
SDK 亦支援舊版用戶端，因此在檢視本課程時，請明確將用戶端設定為
`2026-07-28` 。

來源： [Python SDK v2.3.0 最精簡伺服器](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
及 [伺服器實作](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript：結構描述和伺服器工廠

使用 Node.js 26.14.0。在空白目錄中，安裝模組化伺服器
套件和 Zod：

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

將此內容儲存為 `server.mjs` (，其中 `.mjs` 副檔名會啟用 ES 模組):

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

設定用戶端以啟動 `node` ，並使用絕對 `server.mjs` 路徑。
`registerTool` 會將已驗證的結構描述與其實作關聯起來。
`serveStdio` 會選用現代服務模式；在此 SDK 中，直接將伺服器連接至
`StdioServerTransport` 是舊版方式，即使已設定
亦然。 `legacy: "reject"` 可防止意外退回舊版。

來源： [TypeScript SDK v2.4.0 註冊範例](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
及 [現代 stdio 進入點](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### 在不同語言中嘗試相同操作

如果你已設定好現代客戶端，請傳送 `server/discover`，然後 `tools/list`，並呼叫 `add`
並傳入 `{"a": 2, "b": 3}`。結果應代表 `5`。SDK 可能會以不同方式包裝
基本型別結果，因此請檢查 `content` 以及（如有）
`structuredContent` 而不要假設每個 SDK 都會傳回相同文字。
另外，請傳送非數字引數，並確認它會失敗，而不是產生
成功的總和。檢查探索結果中的支援版本，以及實際請求的
中繼資料：程序正在執行本身，並不能證明它提供哪個協定。

四個內嵌伺服器都使用 stdio，並等待客戶端輸入；在普通終端機中執行其中一個，
不會列印聊天回應。stdout 只用於 MCP 訊息，
診斷資訊則使用 stderr。如果客戶端無法啟動
伺服器，請檢查可執行檔、指令碼或 DLL 的絕對路徑、工作
目錄，以及已安裝的 SDK 版本。如果探索失敗，請檢查
客戶端使用的是 `2026-07-28` 而不是較舊的初始化握手。
請檢查伺服器的 stderr，而不要假設正在執行的程序就有
回應。如需逐步引導的客戶端，請參閱
[客戶端課程](../03-GettingStarted/02-client/README.md).

## 安全性與授權

MCP 內置多種概念和機制，用於在整個協定中管理安全性與授權：

1. <strong>工具權限控制</strong>:  
  客戶端可以指定模型在每個請求或工作流程中可使用哪些工具。
  這可減少模型意外接觸資料的機會，但並非伺服器端存取
  控制。伺服器必須在每個請求中獨立授權呼叫方。

2. <strong>驗證</strong>:  
  受保護的遠端伺服器遵循 MCP OAuth 授權規格。
  請驗證 bearer token 是否適用於指定資源，並區分
  身份驗證 (誰在呼叫) 與授權 (他們可以做甚麼).

3. <strong>驗證</strong>:  
  每個工具都會定義預期類型和限制，伺服器必須在執行前
  驗證引數。單靠結構描述驗證並不能防止注入攻擊：
  實作時請使用參數化資料庫查詢、安全的子程序 API，以及明確的路徑
  界限。

4. <strong>速率限制</strong>:  
  為防止濫用並確保公平使用伺服器資源，MCP 伺服器可以
  為工具呼叫和資源存取實施速率限制。速率限制可以
  按使用者、憑證、操作或全域套用。

結合這些機制後，MCP 為語言模型整合外部工具和資料來源提供安全基礎，同時讓使用者和開發人員可精細控制存取和使用方式。

## 協定訊息與通訊流程

MCP 通訊使用結構化的 **JSON-RPC 2.0** 訊息，促進主機、客戶端和伺服器之間清晰可靠的互動。協定為不同類型的操作定義了特定的訊息模式：

### 核心訊息類型

#### 請求中繼資料與探索

- <strong>每個請求的中繼資料</strong>: 每個 `2026-07-28` 請求都是獨立完整的。
  中的協定版本和客戶端能力 `_meta` 均為必填。客戶端
  身份 (`clientInfo`) 屬於 SHOULD：本課程的範例會按
  慣例傳送此資料，亦會接受不包含此資料的請求。以上三項都是客戶端自行聲明的
  聲明，而非身份驗證；絕不可根據
  這些資料授權請求。 `identity-is-optional` 步驟位於
  [3.17 線上逐字記錄](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  中，可用於測試此項。
- **`server/discover` 請求**: 擷取支援的協定版本、伺服器
  身份、能力和擴充功能，供客戶端有需要時使用。
- **Streamable HTTP 標頭**: HTTP 請求包含 `MCP-Protocol-Version` 和
  `Mcp-Method`; `tools/call`, `resources/read`，亦包含 `prompts/get` ，與本文中的
  `Mcp-Name`或資源 `name` 相符。協定標頭 `uri`必須與本文的版本中繼資料相符。
  必須與本文的版本中繼資料相符。

此 `initialize`/`notifications/initialized` 握手和協定層級的工作階段 ID 屬於較早期的協定版本
，並不屬於 MCP `2026-07-28`.

#### 探索訊息

- **`tools/list` 請求**: 探索伺服器上可用的工具
- **`resources/list` 請求**: 列出可用資源 (資料來源)
- **`prompts/list` 請求**: 擷取可用的提示範本

#### 執行訊息

- **`tools/call` 請求**: 使用提供的參數執行指定工具
- **`resources/read` 請求**: 擷取指定資源的內容
- **`prompts/get` 請求**: 使用可選參數取得提示範本

#### 客戶端輸入請求

- **`elicitation/create`**: 伺服器在處理客戶端請求時，透過客戶端
  介面向使用者索取輸入。
- **`sampling/createMessage`**: 已棄用的伺服器請求，用於要求 LLM 完成內容。
- **`roots/list`**: 已棄用的伺服器請求，用於取得客戶端檔案系統根目錄。

在 `2026-07-28`之下，伺服器對客戶端的輸入請求會使用多輪往返
`InputRequiredResult` 模式，而非依賴持續存在的工作階段。

#### 通知訊息

變更通知需要使用支援的 `subscriptions/listen` 請求，並附上
相應的選擇加入篩選條件及確認回覆。通知不會廣播
給每個已連線的客戶端：

- **`notifications/tools/list_changed`**: 伺服器通知客戶端工具有變更
- **`notifications/resources/list_changed`**: 伺服器通知客戶端資源有變更  
- **`notifications/prompts/list_changed`**: 伺服器通知客戶端提示有變更

限定於請求範圍的 `notifications/progress` 需要客戶端提供進度 token，並且會與其來源請求關聯，而不是
與變更訂閱串流關聯。已完成且可快取的探索、列表和
資源讀取結果需要
及 `ttlMs` ；請使用所公布的 `cacheScope`新鮮度資訊，並按授權情境隔離私人快取，而不只是按
使用者隔離。不要快取 MRTR 中間結果，亦不要快取帶有
或
`inputResponses` 的重試結果。請參閱 `requestState`訂閱
[及](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
快取 [快取](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### 訊息結構

所有 MCP 訊息都遵循 JSON-RPC 2.0 格式，包含：

- <strong>請求訊息</strong>: 包括 `id` 及 `method`；現代 MCP 請求亦必須包含 `params._meta`，儘管基本 JSON-RPC 將其列為 `params` 可選
- <strong>回應訊息</strong>: 包括 `id` 以及 `result` 或 `error`  
- <strong>通知訊息</strong>: 包括 `method` 以及可選的 `params` (沒有 `id` 或預期回應)

成功的結果物件亦必須包含 `resultType`: `"complete"` 以表示最終
結果；若為 MRTR 中間結果，則包含 `"input_required"` 。如伺服器來自較早期的協定版本，缺少
`resultType` 可視為 `"complete"` ；2026-07-28 版本的伺服器 MUST 傳送此項。客戶端 MUST 將
不認識的值視為無效。協定錯誤
`resultType` 使用 JSON-RPC
；工具執行失敗則可以是已完成的 `error`工具結果，並帶有
。兩者都不可視為成功輸出。 `isError: true`這種結構化通訊確保互動可靠、可追蹤並可擴充，支援即時更新、工具串接和穩健錯誤處理等進階情境。

Tasks 擴充功能

### 在 MCP

中，Tasks 是官方擴充功能，而非實驗性 `2026-07-28`核心功能。它採用重新設計的
，以及 `tasks/get`, `tasks/update`生命週期；
`tasks/cancel` 已移除。實驗性 `tasks/list` Tasks API 與此擴充功能不向後相容。請參閱
`2025-11-25` MCP 變更內容：2026-07-28 規格
[Tasks](./mcp-2026-07-28.md).

**提供持久執行包裝器，以便延遲擷取結果及** 追蹤狀態：
長時間執行的操作

- **追蹤耗時運算、工作流程自動化和批次處理**: 延遲結果
- **輪詢工作狀態，並在操作完成時擷取結果**: 狀態追蹤
- <strong>透過定義好的生命週期狀態監察工作進度</strong>: 多步驟操作
- <strong>支援跨越多次互動的複雜工作流程</strong>: Tasks 會包裝標準 MCP 請求，為無法即時完成的操作提供非同步執行模式。

重點摘要

## 架構

- **MCP 採用客戶端—伺服器架構，由主機管理與伺服器的多個客戶端連線**: 參與者
- <strong>生態系統包括主機</strong>: AI 應用程式 (、客戶端)協定連接器 (和伺服器)能力提供者 (傳輸機制)
- **通訊支援 stdio**: 本機 (及 Streamable) HTTP
  遠端 (已移除獨立的 GET 事件串流); `2026-07-28` 核心原語
- <strong>伺服器公開工具</strong>: 可執行函式 (、資源)資料來源 (及提示)範本 (客戶端原語)
- **Elicitation 支援使用者輸入，而 Sampling 和**: Roots 僅保留作為已棄用的相容性功能
  擴充功能
- **官方 Tasks 擴充功能提供持久執行**: 包裝器，用於長時間執行的操作
  協定基礎
- **以 JSON-RPC 2.0 為基礎，並採用日期版本控制**: 目前版本：
  (即時功能 `2026-07-28`)
- <strong>支援選擇加入的變更訂閱和限定於請求範圍的進度通知</strong>: 安全為先
- **明確的使用者同意、資料私隱保護和安全傳輸都是核心要求**: 練習

## 無須安裝任何東西即可練習：

使用者要求助理將 2 和 3 相加。請指出此情境中的主機、客戶端、伺服器、

1. 工具、輸入和結果。
   說出主機在執行影響重大的工具呼叫前應採取的一項行動。
2. 設計一個在你的領域中有用的工具。寫出其名稱、輸入參數、
3. 預期輸出，以及模型可能會建議使用它的情境。
   檢查答案

**助理應用程式是主機，其 MCP 元件:** 是客戶端，而計算機程式是伺服器。它的
工具 `add` 接收
和 `2` ，並傳回 `3` 。對於敏感或影響重大的操作，主機應顯示該操作並要求 `5`確認；伺服器仍必須
授權該請求。你自行設計的工具，答案會因人而異。
接下來

---

## 繼續閱讀

2026-07-28 修訂版 [以了解](./mcp-2026-07-28.md) 目前的請求模型並識別較舊的範例。然後建立一個
首個伺服器
[。](../03-GettingStarted/01-first-server/README.md)安全性課程
[會接續入門實作](../02-Security/README.md) 系列。
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->