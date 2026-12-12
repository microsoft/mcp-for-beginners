# MCP 核心概念：主機、用戶端與伺服器

**上一頁:** [MCP 簡介](../00-Introduction/README.md) ·
**下一頁:** [2026-07-28 修訂版](./mcp-2026-07-28.md)

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![MCP 核心概念](../../../translated_images/zh-TW/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

選取上方圖片即可觀看選修課程影片。影片可能呈現
較早期的通訊協定修訂版；目前的請求模型請以本課程為準。

「 [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
」提供一種標準方式，讓應用程式連線至外部工具和
資料。大型語言模型（ (LLM) ）可能會建議使用某項工具，但
是否傳送請求以及要分享哪些內容，則由應用程式決定。

**先備知識:** 請先閱讀 [簡介](../00-Introduction/README.md)。不需要
程式設計環境、帳戶或 MCP 使用經驗，即可完成這項
概念練習。

**預估時間:** 20–40 分鐘，不含設定和下載時間。閱讀
架構、伺服器原語、資訊流和重點整理，然後
完成練習。通訊協定細節和特定語言的程式碼是
選讀參考資料；讀完第一堂伺服器課程後再回頭參閱。

## 重要術語

- **通訊協定:** 交換訊息時共同遵守的規則。
- **主機:** 你使用的應用程式。其 <strong>用戶端</strong> 會將 MCP 訊息傳送至
  <strong>伺服器</strong>, 提供功能的程式。
- **傳輸方式:** 訊息傳遞的方式。標準輸入/輸出（ (stdio) ）可連線至
  本機程序；可串流 HTTP 則透過 HTTP 傳送訊息。
- **JSON-RPC:** 以 JSON 撰寫請求和回應的格式。
  <strong>結構描述</strong> 會描述資料的形狀和限制，例如工具輸入。
- **功能:** 支援的功能。 <strong>探索</strong> 可讓用戶端了解
  伺服器支援的項目； **URI** 是資源的識別碼。
- **多次往返請求 (MRTR):** 伺服器會回傳
  需要輸入的結果，用戶端可以使用所要求的輸入重試。

## 主要學習目標

完成本課程後，你將能夠：

- 了解 MCP 用戶端－伺服器架構。
- 辨識主機、用戶端和伺服器的角色與責任。
- 分析讓 MCP 成為彈性整合層的核心功能。
- 了解 MCP 生態系統中的資訊流。
- 說明安全的工具請求，並透過範例檢查理解程度。

## 深入了解 MCP 架構

MCP 生態系統以用戶端－伺服器模型為基礎。這種模組化架構可讓 AI 應用程式有效率地與工具、資料庫、API 和情境資源互動。讓我們將此架構拆解為核心元件。

MCP 的核心採用用戶端－伺服器架構，主機應用程式可連線至多個伺服器：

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

- **MCP 主機**: 例如 VSCode、Claude Desktop、IDE 或 AI 工具等，想透過 MCP 存取資料的程式
- **MCP 用戶端**: 維持一種邏輯關係的通訊協定元件
  與伺服器；MCP `2026-07-28` 請求不依賴單一持續存在的
  連線或工作階段
- **MCP 伺服器**: 透過標準化的 Model Context Protocol，各自公開特定功能的輕量程式
- <strong>本機資料來源</strong>: 你的電腦檔案、資料庫和服務，MCP 伺服器可安全地存取這些資源
- <strong>遠端服務</strong>: 可透過網際網路存取的外部系統，MCP 伺服器可透過 API 連線至這些系統。

MCP 規格是持續演進的標準，採用以日期為基礎的版本編號
(YYYY-MM-DD 格式)。目前的穩定通訊協定版本為 **2026-07-28**
(截至 2026 年 12 月 3 日查核)。請參閱
[2026-07-28 通訊協定規格](https://modelcontextprotocol.io/specification/2026-07-28/).

> **目前版本:** MCP `2026-07-28` 透過移除
> 交握和通訊協定層級的 `initialize` 工作階段 ID，讓傳輸層
> 不具狀態。此版本也正式納入 Extensions 架構，並將 Roots、Sampling 和 Logging 標記為棄用，改採較新的模式。請參閱
> ，了解詳細資訊。
> [MCP 有哪些變更：2026-07-28 規格](./mcp-2026-07-28.md)
> 以取得說明和遷移指引。以下選用的程式碼範例
> 以 `2026-07-28`為目標版本；該版本課程會標示其歷史比較內容。

### 1. 主機

在 Model Context Protocol（ (MCP), **）中，** 主機是 AI 應用程式，是使用者與通訊協定互動的主要介面。主機透過專用用戶端協調多個 MCP 伺服器，每個伺服器各有一個邏輯用戶端關係。主機的範例包括：

- **AI 應用程式**: Claude Desktop、Visual Studio Code、Claude Code
- <strong>開發環境</strong>: 整合 MCP 的 IDE 和程式碼編輯器  
- <strong>自訂應用程式</strong>: 專為特定用途打造的 AI 代理程式和工具

<strong>主機</strong> 是協調 AI 模型互動的應用程式。它們會：

- **協調 AI 模型**: 執行或與 LLM 互動以產生回應，並協調 AI 工作流程
- <strong>管理用戶端關係</strong>: 為每個 MCP 建立並管理一個用戶端
  伺服器，供主機使用
- <strong>控制使用者介面</strong>: 處理對話流程、使用者互動和回應呈現  
- <strong>強制執行安全性</strong>: 控制權限、安全限制和驗證
- <strong>處理使用者同意</strong>: 管理使用者對資料分享和工具執行的核准

### 2. 用戶端

<strong>用戶端</strong> 是由主機為特定 MCP 伺服器建立的通訊協定元件。
這是一對一的邏輯關係，並不代表必須維持
持續存在的網路連線。在 MCP `2026-07-28`中，每個請求都是
獨立完整的，且可由任何伺服器執行個體處理。

<strong>用戶端</strong> 是主機應用程式中的連接器元件。它們會：

- <strong>通訊協定通訊</strong>: 傳送 JSON-RPC 2.0 請求，例如 `tools/call`, `resources/read`，以及 `prompts/get`；使用者的聊天訊息本身並不是 MCP 請求
- <strong>功能探索</strong>: 使用 `server/discover` 了解伺服器支援的
  通訊協定版本、功能和擴充功能
- <strong>工具執行</strong>: 傳送經主機授權的工具呼叫，並將結果傳回主機
- <strong>即時更新</strong>: 選擇接收支援的變更通知，使用 `subscriptions/listen`
- <strong>回應處理</strong>: 解碼通訊協定結果；由主機決定哪些內容會傳給模型和使用者介面

### 3. 伺服器

<strong>伺服器</strong> 是向 MCP 用戶端提供情境、工具和功能的程式。它們可在本機執行（ (與主機位於同一台機器) ），也可遠端執行（ (位於外部平台)），並負責處理用戶端請求和提供結構化回應。伺服器透過標準化的 Model Context Protocol 公開特定功能。

<strong>伺服器</strong> 是提供情境和功能的服務。它們會：

- <strong>功能註冊</strong>: 註冊並公開可用的原語 (資源、提示、工具) 給用戶端
- <strong>請求處理</strong>: 接收並執行用戶端的工具呼叫、資源請求和提示請求
- <strong>提供情境資訊</strong>: 提供情境資訊和資料，以改善模型回應
- <strong>狀態管理</strong>: 透過明確傳遞的控制代碼維護應用程式狀態
  （必要時）放在請求中；MCP `2026-07-28` 沒有通訊協定層級的工作階段
- <strong>即時通知</strong>: 僅向透過下列方式選擇接收的用戶端傳送變更通知： `subscriptions/listen`；與請求相關的進度則留在原始請求的回應串流中

任何人都可以開發伺服器，透過專門功能擴充模型能力，並支援本機和遠端部署情境。

### 4. 伺服器原語

Model Context Protocol（ (MCP) ）中的伺服器提供三種核心 <strong>原語</strong> ，這些原語定義了用戶端、主機和語言模型之間豐富互動的基本構成要素。這些原語會指定可透過通訊協定使用的情境資訊和動作類型。

MCP 伺服器可公開以下三種核心原語中的任意組合：

#### 資源

<strong>資源</strong> 是向 AI 應用程式提供情境資訊的資料來源。它們代表靜態或動態內容，可增進模型的理解和決策能力：

- <strong>情境資料</strong>: 供 AI 模型使用的結構化資訊和情境
- <strong>知識庫</strong>: 文件儲存庫、文章、手冊和研究論文
- <strong>本機資料來源</strong>: 檔案、資料庫和本機系統資訊  
- <strong>外部資料</strong>: API 回應、網路服務和遠端系統資料
- <strong>動態內容</strong>: 會依外部條件更新的即時資料

資源以 URI 識別，並支援透過 `resources/list` 探索，以及透過 `resources/read` 方法擷取：

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

這些 URI 是示意用的識別碼，並非要求存取那些系統的請求。
參數化資源會透過 `resources/templates/list`.
主機會選擇要納入模型情境的資源內容。

#### 提示

<strong>提示</strong> 是可重複使用的範本，有助於建立與語言模型互動的架構。它們提供標準化的互動模式和範本化工作流程：

- <strong>範本式互動</strong>: 預先建構的訊息和對話開場白
- <strong>工作流程範本</strong>: 適用於常見任務和互動的標準化流程
- <strong>少樣本範例</strong>: 用於模型指示的範例式範本
- <strong>由主機選取的指示</strong>: 主機可將範本納入模型情境；這並非伺服器覆寫主機系統指示的方式
- <strong>動態範本</strong>: 可依特定情境調整的參數化提示

提示支援變數替換，並可透過 `prompts/list` 探索及擷取： `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

這是示意用的範本文字，並非 MCP 線上訊息，也不是必須使用的
插值語法。伺服器會實作引數替換；使用者
通常會透過主機選擇提示。

#### 工具

<strong>工具</strong> 是模型可提議使用的可執行函式。主機會套用政策和同意檢查，然後由其 MCP 用戶端將呼叫傳送至伺服器。工具代表 MCP 生態系統中的「動詞」：

- <strong>可執行函式</strong>: 模型可使用特定參數呼叫的個別作業
- <strong>外部系統整合</strong>: API 呼叫、資料庫查詢、檔案作業、計算
- <strong>唯一識別</strong>: 每個工具都有獨特的名稱、描述和參數結構描述
- **結構化 I/O**: 工具會接受經過驗證的參數，並傳回結構化、具型別的回應
- <strong>動作能力</strong>: 讓模型能執行真實世界的動作並擷取即時資料

工具使用 JSON Schema 定義，以驗證參數，並透過 `tools/list` 探索及透過 `tools/call`執行。工具也可包含 <strong>圖示</strong> 作為額外中繼資料，以改善 UI 呈現。

<strong>工具註記</strong>: 工具支援行為註記 (例如 `readOnlyHint`, `destructiveHint`) ，用來描述預期行為。這些是不可信的提示，不是授權，也不能證明安全。

這項概念性工具定義是通訊協定資料，不是 SDK 註冊呼叫：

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

伺服器會驗證引數，並在實作中套用任何省略引數的預設值；
JSON Schema `default` 註記不會填入值。
為模型供應商調整 MCP 工具時，請保留完整的
`inputSchema`，包括 `$defs`、參照和組合關鍵字。不要
只使用 `properties` 和 `required`來重建。如果供應商不
支援某項結構描述功能，請回報此限制，而不是悄悄移除
限制。即使主機也會驗證，仍須保留伺服器端驗證。
請參閱最後一節的 [工具結構描述規則](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## 用戶端原語

在 Model Context Protocol（ (MCP), **）中，用戶端** 可公開原語，讓伺服器能向主機應用程式要求額外功能。這些用戶端原語可讓伺服器實作更豐富、互動性更高的功能，進而存取 AI 模型能力並處理使用者互動。

### Sampling

> **已在 MCP 中棄用 `2026-07-28`:** Sampling 仍可用於
> 相容性，但新的實作應直接整合 LLM
> 供應商 API。若在 2027 年 7 月 28 日當天或之後
> 發布的第一個規格修訂版中，此功能可能會被移除。請參閱
> [MCP 有哪些變更：2026-07-28 規格](./mcp-2026-07-28.md).

**Sampling** 可讓伺服器向用戶端的 AI 應用程式請求語言模型補全。這項原語讓伺服器無須嵌入自己的模型相依項目，也能使用 LLM 功能：

- <strong>不依賴特定模型的存取方式</strong>: 伺服器可在不包含 LLM SDK 或管理模型存取的情況下請求補全
- **限定於請求範圍的 AI**: 處理受支援的用戶端請求時，伺服器可依主機政策請求補全
- **遞迴 LLM 互動**: 支援伺服器需要 AI 協助處理工作的複雜情境
- <strong>動態內容產生</strong>: 讓伺服器使用主機的模型建立情境式回應
- <strong>支援工具呼叫</strong>: 伺服器可包含 `tools` 和 `toolChoice` 參數，讓用戶端的模型能在 Sampling 期間呼叫工具

在此修訂版中，相容性 Sampling 會將 `sampling/createMessage` 嵌入
一個 `InputRequiredResult`；這不是獨立的伺服器至用戶端 RPC。

### Roots

> **已在 MCP 中棄用 `2026-07-28`:** Roots 仍可用於
> 相容性，但新的實作應透過以下方式傳遞目錄或檔案
> 工具參數、資源 URI 或伺服器設定。Roots 符合在
> 2027 年 7 月 28 日當天或之後發布的第一個規格修訂版本中移除的資格。請參閱
> 「MCP 的變更：2026-07-28 規格」
> [MCP 的變更：2026-07-28 規格](./mcp-2026-07-28.md).

**Roots** 提供標準化方式，讓用戶端識別與伺服器相關的檔案系統
位置：

- <strong>檔案系統提示</strong>: 識別與要求相關的目錄和檔案
- <strong>與授權分開</strong>: 不會授予存取權或強制執行安全邊界
- <strong>每個要求的功能</strong>: 用戶端會在要求中繼資料中宣告支援 Roots
- **以 URI 為基礎的識別**: Roots 使用 `file://` URI 識別可存取的目錄和檔案

在 MCP `2026-07-28`中，伺服器會透過 `roots/list` 在處理受支援的用戶端要求時提出要求。用戶端
`InputRequiredResult` 用戶端在重試原始要求時傳回 roots。
用戶端在重試原始要求時傳回 roots。

### 引導式輸入

<strong>引導式輸入</strong> 讓伺服器能透過用戶端介面向使用者要求其他資訊或確認：

- <strong>使用者輸入要求</strong>: 伺服器可在工具執行需要時要求其他資訊
- <strong>確認對話方塊</strong>: 要求使用者核准敏感或影響重大的作業
- <strong>互動式工作流程</strong>: 讓伺服器建立逐步的使用者互動
- <strong>動態參數收集</strong>: 在工具執行期間收集缺少或選填的參數

引導式輸入會使用 `elicitation/create` 方法，在
`InputRequiredResult` 中透過用戶端介面收集使用者輸入。
主機必須宣告相關的引導式輸入功能。使用者可以拒絕
或取消，伺服器不得假設會進行重試。表單引導式輸入
不得收集密碼、權杖或其他敏感憑證。

**URL 模式引導式輸入**: 伺服器可以要求在帶外網頁進行互動。
主機會顯示目的地供使用者檢視；完成該互動
本身並不代表已授權執行無關的工具動作。在此
修訂版本中，用戶端會透過重試原始要求來得知結果，而不是
透過 `notifications/elicitation/complete`.

### 記錄

> **在 MCP 中已棄用 `2026-07-28`:** 記錄仍可使用，以維持
> 相容性，但新的實作應使用 `stderr` 搭配 stdio，並使用
> OpenTelemetry 進行結構化可觀測性。記錄符合在
> 2027 年 7 月 28 日當天或之後發布的第一個規格修訂版本中移除的資格。請參閱
> [MCP 的變更：2026-07-28 規格](./mcp-2026-07-28.md).

<strong>記錄</strong> 允許伺服器向用戶端傳送結構化記錄訊息，以便進行偵錯、監控及營運狀態檢視：

- <strong>偵錯支援</strong>: 讓伺服器提供詳細的執行記錄，以利疑難排解
- <strong>營運監控</strong>: 向用戶端傳送狀態更新和效能指標
- <strong>錯誤回報</strong>: 提供詳細的錯誤脈絡和診斷資訊
- <strong>稽核軌跡</strong>: 建立伺服器作業與決策的完整記錄

相容性記錄需要在 `io.modelcontextprotocol/logLevel` 中包含
原始要求的 `_meta`；若沒有此項，伺服器不得發出
`notifications/message`. `logging/setLevel` 已移除。切勿將診斷
記錄寫入 stdio 伺服器的 stdout，因為 stdout 保留供通訊協定訊息使用。

## MCP 中的資訊流

模型脈絡通訊協定 (MCP) 定義主機、用戶端、伺服器與模型之間的結構化資訊流。了解此資訊流有助於釐清使用者要求的處理方式，以及外部工具和資料如何整合至模型回應。

- <strong>主機建立用戶端</strong>
  主機會透過 stdio 或 Streamable HTTP（兩種標準傳輸方式）為伺服器建立通訊協定用戶端。自訂傳輸方式需要明確協議；WebSocket 並非標準 MCP 傳輸方式。

- <strong>版本與功能探索</strong>
  用戶端可以呼叫 `server/discover` 以了解伺服器支援的版本和功能。每個要求都會在 `_meta`中攜帶其版本與用戶端功能；不會透過初始化交握建立工作階段。

- <strong>使用者要求</strong>  
  使用者與主機互動 (例如輸入提示或命令)。主機負責協調模型對話；MCP 用戶端不會取代主機，也不會代表主機呼叫模型。

- <strong>使用資源或工具</strong>  
  - 用戶端可以向伺服器要求其他脈絡或資源 (例如檔案、資料庫項目或知識庫文章) 以增進模型的理解。
  - 如果模型提議使用工具 (例如擷取資料或執行計算)，主機會檢查權限以及任何必要的核准，然後才由其用戶端將名稱和引數傳送至伺服器。

- <strong>伺服器執行</strong>  
  伺服器會接收資源或工具要求，並執行必要作業 (例如執行函式、查詢資料庫或擷取檔案)，再以結構化格式將結果傳回用戶端。

- <strong>產生回應</strong>  
  用戶端會將通訊協定結果傳回主機。主機會將伺服器內容視為不受信任的資料，並決定要在模型互動中納入哪些內容。

- <strong>呈現結果</strong>  
  主機會向使用者呈現模型的回應，以及相關的工具或資源結果。MCP 不會標準化模型提供者 API 或主機的使用者介面。

此資訊流讓 MCP 能透過無縫連結模型與外部工具及資料來源，支援進階、互動式且具脈絡感知能力的 AI 應用程式。

## 通訊協定架構與層

MCP 由兩個不同的架構層組成，兩者協同運作以提供完整的通訊架構：

### 資料層

此 <strong>資料層</strong> 以 **JSON-RPC 2.0** 為基礎實作核心 MCP 通訊協定。此層定義訊息結構、語意和互動模式：

#### 核心元件

- **JSON-RPC 2.0 通訊協定**: 所有通訊都使用標準化的 JSON-RPC 2.0 訊息格式來表示方法呼叫、回應和通知
- <strong>版本管理與探索</strong>: 在每個要求中宣告通訊協定版本和用戶端功能； `server/discover` 則公開伺服器支援的功能
- <strong>伺服器原語</strong>: 讓伺服器透過工具、資源和提示提供核心功能
- <strong>用戶端輸入</strong>: 使用 MRTR 進行使用者引導式輸入 (要求額外輸入)；Sampling 和 Roots 仍是已棄用的相容性功能
- <strong>通知</strong>: 將選擇加入的變更訂閱與要求相關進度分開處理

#### 主要功能

- <strong>通訊協定版本協商</strong>: 使用以日期為基礎的版本號 (YYYY-MM-DD) 以確保相容性
- <strong>功能探索</strong>: 用戶端可以探索伺服器功能，並在每個要求中宣告自己的功能
- <strong>明確的應用程式狀態</strong>: 狀態會透過一般引數指定，例如由伺服器產生的購物籃代碼，而非隱藏的通訊協定工作階段；代碼永遠不能取代授權

### 傳輸層

此 <strong>傳輸層</strong> 負責管理 MCP 參與者之間的通訊通道、訊息框架和驗證：

#### 支援的傳輸機制

1. **STDIO 傳輸**:
   - 使用以換行符號分隔的 JSON-RPC，透過標準輸入/輸出進行直接的程序通訊
   - 適用於同一部機器上、無需 HTTP 接聽程式的本機程序
   - 常用於本機 MCP 伺服器實作

2. **Streamable HTTP 傳輸**:
   - 使用 HTTP POST 傳送用戶端至伺服器的訊息  
   - 傳回 JSON 或要求範圍內的伺服器傳送事件 (SSE) 回應，即透過 HTTP 傳送的事件串流；HTTP 用戶端必須同時支援這兩種形式
   - 可透過網路與遠端伺服器通訊
   - 對受保護的遠端伺服器使用 MCP 的 OAuth 授權規格
   - 沒有獨立的 GET 事件串流；選擇接收的變更會使用 POST `subscriptions/listen` 回應串流

#### 傳輸抽象

傳輸層會將通訊細節與資料層抽象分離，讓所有傳輸機制都能使用相同的 JSON-RPC 2.0 訊息格式。此抽象讓應用程式能在本機與遠端伺服器之間順暢切換。

### 安全性考量

MCP 實作必須遵循數項重要的安全原則，以確保所有通訊協定作業都安全、可信且可靠：

- <strong>使用者同意與控制</strong>: 存取任何資料或執行任何作業之前，使用者都必須明確同意。他們應能清楚掌控要分享哪些資料，以及授權哪些動作，並透過直覺的使用者介面檢視及核准相關活動。

- <strong>資料隱私</strong>: 只有在取得明確同意後，才能公開使用者資料，且必須透過適當的存取控制加以保護。MCP 實作必須防止未經授權的資料傳輸，並確保所有互動過程都維持隱私。

- <strong>工具安全性</strong>: 讓可用工具及其呼叫過程清楚可見，讓使用者能拒絕使用，並確認敏感或影響重大的作業。MCP 不要求每次呼叫都必須顯示獨立的確認對話方塊。即使主機已核准呼叫，伺服器端授權仍是必要的。

這些是實作責任，並非僅憑
使用 MCP 就能獲得的保證。對於 HTTP，請驗證 `Origin`，並將本機開發接聽程式繫結至
迴路介面，並驗證受保護的要求。請參閱
[傳輸安全性要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## 程式碼範例：主要元件

以下完整的 stdio 伺服器會公開一個 `add` 工具。算術運算讓範例保持
確定性：不需要天氣 API、憑證或模型提供者帳戶。
每個 SDK 都會處理訊息框架、探索、每個要求的中繼資料和結果封裝。
請使用設定為 MCP 的用戶端 `2026-07-28`，而非只支援 `initialize`的用戶端。
這些是參考實作，並非完成概念
練習的必要條件。如需引導式設定，請執行
[第一個伺服器課程](../03-GettingStarted/01-first-server/README.md) ；
該課程會提供環境和測試工作流程。

### .NET：屬性與相依性插入

使用 .NET SDK 10，建立主控台專案並加入固定版本的套件：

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
已編譯的 `ConceptsServer.dll` 路徑作為引數。請使用已編譯的 DLL
，而非 `dotnet run` ，以免建置輸出污染 stdout。
屬性會描述工具；.NET 泛型主機會註冊工具，並負責
伺服器程序的關閉。此 .NET 裝載抽象並非本課程前面
提到的 AI 主機。
明確指定通訊協定版本可拒絕舊版初始化。

來源： [C# SDK v2.4.0 快速入門](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
以及 [通訊協定版本選項](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java：現代伺服器功能

Java SDK 將現代通訊協定分為
`io.modelcontextprotocol.modern`。工具功能提供清單操作
和名稱查詢；傳輸層會提供通訊協定服務，且不需要初始化
交握。

使用 JDK 25 和 Maven，建立空白專案目錄，並將以下內容放入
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

設定用戶端以啟動 `java` ，並提供引數 `-cp`,
`target/classes;target/dependency/*`和 `AddServer`，將專案
目錄設為工作目錄。在 Linux 和 macOS 上，請使用 `:` 取代
`;` 作為類別路徑分隔符號。此功能會在
處理常式執行之前驗證引數。使用 `start().block()` 讓程序在 stdin 關閉前持續運作。

如需以架構為基礎的 Java 專案和建置指示，請使用
[第一個伺服器 Java 解決方案](../03-GettingStarted/01-first-server/solution/java/README.md).
來源： [現代 stdio 伺服器範例](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
以及 [經過驗證的工具功能](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python：型別提示與裝飾器

使用 Python 3.13.17 和官方 `mcp` 套件，而非另一個獨立的
第三方 `fastmcp` 套件：

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

使用支援 `--python`的新版 pip 執行安裝命令，或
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

設定用戶端以啟動虛擬環境的 Python 解譯器
，並使用絕對 `server.py` 路徑。型別提示會產生引數結構描述；
裝飾器則會註冊函式。此伺服器支援現代要求；
SDK 也支援舊版用戶端，因此在檢視本課程時，請明確將用戶端設定為
`2026-07-28` 。

來源： [Python SDK v2.3.0 最簡伺服器](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
以及 [伺服器實作](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript：結構描述與伺服器工廠

使用 Node.js 26.14.0。在空白目錄中安裝模組化伺服器
套件和 Zod：

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

將以下內容儲存為 `server.mjs` (； `.mjs` 副檔名會啟用 ES 模組):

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
`registerTool` 會將經過驗證的結構描述與其實作關聯。
`serveStdio` 會選擇現代服務行為；在此 SDK 中，直接將伺服器連線至
`StdioServerTransport` 屬於舊版路徑，即使已
設定版本亦然。 `legacy: "reject"` 可避免意外回退。

來源： [TypeScript SDK v2.4.0 註冊範例](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
和 [現代 stdio 進入點](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### 跨語言嘗試相同操作

如果您已設定好現代用戶端，請傳送 `server/discover`，接著 `tools/list`，並呼叫 `add`
使用 `{"a": 2, "b": 3}`。結果應代表 `5`。SDK 可能會以不同方式包裝
基本型別結果，因此請檢查 `content` 以及（若有）
`structuredContent` ，而不要假設每個 SDK 都會傳回相同文字。
也請傳送非數字引數，並確認它會失敗，而不是產生
成功的總和。請檢查探索到的支援版本，以及實際請求的
中繼資料：程序正在執行本身，並不能證明它提供哪個協定。

這四個內嵌伺服器都使用 stdio，並等待用戶端輸入；在一般終端機中
執行其中一個不會印出聊天回應。請將 stdout 保留給 MCP 訊息，
並使用 stderr 顯示診斷資訊。如果用戶端無法啟動
伺服器，請檢查可執行檔、指令碼或 DLL 的絕對路徑、工作
目錄，以及已安裝的 SDK 版本。如果探索失敗，請檢查
用戶端是否使用 `2026-07-28` 而非較舊的初始化交握。
請檢查伺服器的 stderr，而不要假設正在執行的程序就有
回應。若要使用引導式用戶端，請參閱
[用戶端課程](../03-GettingStarted/02-client/README.md).

## 安全性與授權

MCP 包含數個內建概念和機制，用於在整個協定中管理安全性與授權：

1. <strong>工具權限控管</strong>:  
  用戶端可以指定模型在每個請求或工作流程中可使用哪些工具。
  這可減少模型意外接觸資訊的情況，但並非伺服器端的存取
  控制。伺服器必須對每個請求獨立授權呼叫者。

2. <strong>驗證</strong>:  
  受保護的遠端伺服器會遵循 MCP OAuth 授權規範。
  請驗證持有者權杖是否適用於預期資源，並區分
  驗證 (誰在呼叫) 與授權 (他們可以做什麼).

3. <strong>驗證</strong>:  
  每個工具都會定義預期型別和限制，伺服器必須在執行前
  驗證引數。僅進行結構描述驗證無法防止注入：
  請在實作中使用參數化資料庫查詢、安全的子程序 API，以及明確的路徑
  界線。

4. <strong>速率限制</strong>:  
  為防止濫用並確保公平使用伺服器資源，MCP 伺服器可以
  對工具呼叫和資源存取實施速率限制。速率限制可以按使用者、憑證、
  操作或全域套用。

結合這些機制後，MCP 為語言模型與外部工具及資料來源的整合提供安全基礎，同時讓使用者和開發人員能細緻控管存取與使用方式。

## 協定訊息與通訊流程

MCP 通訊使用結構化的 **JSON-RPC 2.0** 訊息，促進主機、用戶端與伺服器之間清晰且可靠的互動。協定會針對不同類型的操作定義特定訊息模式：

### 核心訊息類型

#### 請求中繼資料與探索

- <strong>每個請求的中繼資料</strong>: 每個 `2026-07-28` 請求都是獨立完整的。
  中的協定版本與用戶端能力 `_meta` 都是必要項目。用戶端
  身分 (`clientInfo`) 則是 SHOULD：本課程的範例會依慣例傳送此資訊，
  也接受未包含此資訊的請求。這三者都是用戶端自行宣告的
  聲明，而非驗證資訊；絕不可據此授權請求。
  中的 `identity-is-optional` 步驟
  [3.17 線上記錄](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  會測試此行為。
- **`server/discover` 請求**: 取得支援的協定版本、伺服器
  身分、能力與擴充功能（用戶端需要時）。
- **Streamable HTTP 標頭**: HTTP 請求會包含 `MCP-Protocol-Version` 和
  `Mcp-Method`; `tools/call`, `resources/read`，也會包含 `prompts/get` ，並符合本文中的
  `Mcp-Name`或資源 `name` 。協定標頭 `uri`必須與本文的版本中繼資料相符。
  必須與本文的版本中繼資料相符。

較早協定版本中的 `initialize`/`notifications/initialized` 交握與協定層級工作階段 ID
並非 MCP 的一部分 `2026-07-28`.

#### 探索訊息

- **`tools/list` 請求**: 探索伺服器上可用的工具
- **`resources/list` 請求**: 列出可用資源 (資料來源)
- **`prompts/list` 請求**: 取得可用的提示範本

#### 執行訊息

- **`tools/call` 請求**: 使用提供的參數執行特定工具
- **`resources/read` 請求**: 從特定資源取得內容
- **`prompts/get` 請求**: 使用可選參數擷取提示範本

#### 用戶端端輸入請求

- **`elicitation/create`**: 伺服器透過用戶端請求使用者輸入
  介面，同時處理用戶端請求。
- **`sampling/createMessage`**: 已棄用的伺服器 LLM 完成請求。
- **`roots/list`**: 已棄用的伺服器用戶端檔案系統根目錄請求。

在 `2026-07-28`之下，伺服器對用戶端的輸入請求會使用多輪往返
`InputRequiredResult` 模式，而非依賴持續存在的工作階段。

#### 通知訊息

變更通知需要使用支援的 `subscriptions/listen` 請求，並包含
對應的選擇加入篩選條件及確認。這些通知不會廣播
給每個已連線的用戶端：

- **`notifications/tools/list_changed`**: 伺服器通知用戶端工具有所變更
- **`notifications/resources/list_changed`**: 伺服器通知用戶端資源有所變更  
- **`notifications/prompts/list_changed`**: 伺服器通知用戶端提示有所變更

限定於請求的 `notifications/progress` 需要用戶端提供進度權杖，且仍與其來源請求相關聯，而非
變更訂閱串流。已完成且可快取的探索、清單和
資源讀取結果需要
及 `ttlMs` ；請採用公布的 `cacheScope`新鮮度，並依授權情境隔離私人快取，而不只是依
使用者隔離。請勿快取 MRTR 中間結果，或帶有
或
`inputResponses` 的重試結果。請參閱 `requestState`訂閱
[與](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
快取 [。](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### 訊息結構

所有 MCP 訊息都遵循 JSON-RPC 2.0 格式，包含：

- <strong>請求訊息</strong>: 包含 `id` 和 `method`；現代 MCP 請求也必須包含 `params._meta`，儘管基礎 JSON-RPC 將 `params` 視為可選項目
- <strong>回應訊息</strong>: 包含 `id` ，以及 `result` 或 `error`  
- <strong>通知訊息</strong>: 包含 `method` 以及可選的 `params` (不 `id` 需要回應)

成功的結果物件也必須包含 `resultType`: `"complete"` 作為最終
結果，或包含 `"input_required"` 作為 MRTR 中間結果。若缺少
`resultType` ，則視為 `"complete"` 僅適用於較早協定版本伺服器的情況；2026-07-28 伺服器必須傳送此欄位。用戶端必須將
無法辨識的值視為無效。協定錯誤
`resultType` 使用 JSON-RPC
；工具執行失敗則可能是已完成的 `error`工具結果，且帶有
。兩者都不可視為成功輸出。 `isError: true`這種結構化通訊可確保互動可靠、可追蹤且可擴充，支援即時更新、工具串接和健全錯誤處理等進階情境。

Tasks 擴充功能

### 在 MCP

中，Tasks 是正式擴充功能，而非實驗性 `2026-07-28`核心功能。它使用重新設計的
，以及 `tasks/get`, `tasks/update`生命週期；
`tasks/cancel` 已移除。實驗性的 `tasks/list` Tasks API 與此擴充功能不具回溯相容性。請參閱
`2025-11-25` MCP 的變更內容：2026-07-28 規範
[Tasks](./mcp-2026-07-28.md).

**提供持久的執行包裝層，以便延後擷取結果並** 追蹤狀態：
長時間執行的作業

- **追蹤耗時的運算、工作流程自動化和批次處理**: 延後的結果
- **輪詢工作狀態，並在作業完成時取得結果**: 狀態追蹤
- <strong>透過定義的生命週期狀態監控工作進度</strong>: 多步驟作業
- <strong>支援跨越多次互動的複雜工作流程</strong>: Tasks 會包裝標準 MCP 請求，讓無法立即完成的作業可以採用非同步執行模式。

重點摘要

## 架構

- **MCP 採用用戶端－伺服器架構，由主機管理與伺服器的多個用戶端連線**: 參與者
- <strong>此生態系統包含主機</strong>: AI 應用程式 (、用戶端)協定連接器 (以及伺服器)能力提供者 (傳輸機制)
- **通訊支援 stdio**: 本機 (以及 Streamable) HTTP
  遠端 (移除了獨立的 GET 事件串流); `2026-07-28` 核心基本元素
- <strong>伺服器提供工具</strong>: 可執行函式 (、資源)資料來源 (以及提示)範本 (用戶端基本元素)
- **Elicitation 支援使用者輸入，而 Sampling 和**: Roots 僅保留為已棄用的相容性功能
  擴充功能
- **正式的 Tasks 擴充功能提供持久的執行**: 包裝層，適用於長時間執行的作業
  協定基礎
- **以 JSON-RPC 2.0 為基礎，並採用日期版本控制**: 目前版本：
  (即時能力 `2026-07-28`)
- <strong>支援選擇加入的變更訂閱和限定於請求的進度通知</strong>: 安全優先
- **明確的使用者同意、資料隱私保護和安全傳輸都是核心要求**: 練習

## 不必安裝任何東西即可練習：

使用者請助理將 2 和 3 相加。請辨識此情境中的主機、用戶端、伺服器、

1. 工具、輸入和結果。
   請說出主機在執行影響重大的工具呼叫之前應採取的一項行動。
2. 設計一個適用於您領域的工具。寫出其名稱、輸入參數、
3. 預期輸出，以及模型可能建議使用它的情境。
   檢查您的答案

**助理應用程式是主機，其 MCP 元件:** 是用戶端，而計算機程式是伺服器。其
工具 `add` 接收
和 `2` ，並傳回 `3` 。如果操作敏感或影響重大，主機應顯示該操作並要求 `5`確認；伺服器仍必須
授權此請求。您自行設計的工具答案會因人而異。
接下來

---

## 繼續閱讀

2026-07-28 修訂版 [，以了解](./mcp-2026-07-28.md) 目前的請求模型並辨識較舊範例。接著建立
第一個伺服器
[。](../03-GettingStarted/01-first-server/README.md)安全性課程
[接續在入門實作](../02-Security/README.md) 學習順序中
。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->