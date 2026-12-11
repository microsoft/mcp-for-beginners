# MCP 生態系中的情境工程

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
可執行情境範例使用 Python **3.13.17** 以及官方
`mcp` SDK **2.3.0**, 中固定的 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預估 60–120 分鐘**, 不含環境設定、下載
和雲端資源佈建。請先完成 [模組 09](../../09-CaseStudy/README.md)
以及 [明確情境課程](../mcp-root-contexts/README.md).
分詞會將文字拆分成模型處理的單位；詞元不一定
與字詞一一對應。

MCP 不會隱含地保存對話或初始化通訊協定工作階段。
將選定的情境傳入工具引數或資源 URI，並使用經授權且由
伺服器產生的控制代碼來保存跨呼叫的應用程式狀態。
[明確情境課程](../mcp-root-contexts/README.md) 介紹了替代方案
以取代已棄用的 Roots。作業記錄應寫入 stderr 或
OpenTelemetry，而非使用已棄用的通訊協定 Logging 功能。

## 概觀

情境工程是 AI 領域中一個新興概念，探討如何在用戶端與 AI 服務互動的過程中，組織、傳遞及維護資訊。隨著模型情境通訊協定 (（MCP）) 生態系不斷演進，了解如何有效管理情境也愈發重要。本模組將介紹情境工程的概念，並探討其在 MCP 實作中的潛在應用。

## 學習目標

完成本模組後，您將能夠：

- 了解情境工程這個新興概念及其在 MCP 應用中的潛在作用
- 辨識 MCP 通訊協定設計所要解決的情境管理關鍵挑戰
- 探索透過更妥善的情境處理來提升模型效能的技巧
- 思考衡量及評估情境有效性的做法
- 將這些新興概念應用於 MCP 架構，以改善 AI 體驗

## 情境工程簡介

情境工程是一個新興概念，著重於刻意設計及管理使用者、應用程式與 AI 模型之間的資訊流。與提示工程等成熟領域不同，情境工程仍由實務工作者在解決如何於適當時機提供 AI 模型所需資訊等獨特挑戰的過程中逐步定義。

隨著大型語言模型 (（LLM）) 不斷演進，情境的重要性也日益明顯。我們提供的情境，其品質、相關性與結構會直接影響模型輸出。情境工程探討這種關係，並致力於制定有效管理情境的原則。

> 「到了 2025 年，現有的模型已極為聰明。但即使是最聰明的人，如果不了解自己被要求做什麼，也無法有效完成工作……『情境工程』是提示工程的下一個階段，重點是在動態系統中自動完成這件事。」— Walden Yan，Cognition AI

情境工程可能涵蓋：

1. <strong>情境選擇</strong>: 判斷哪些資訊與特定任務相關
2. <strong>情境組織</strong>: 整理資訊以盡可能提升模型的理解能力
3. <strong>情境傳遞</strong>: 最佳化資訊傳送給模型的方式與時機
4. <strong>情境維護</strong>: 管理情境隨時間推移的狀態與演變
5. <strong>情境評估</strong>: 衡量並提升情境的有效性

這些重點與 MCP 生態系尤其相關，因為 MCP 提供了一種標準化方式，讓應用程式能將情境提供給 LLM。


## 情境歷程視角

將資訊在 MCP 系統中的歷程追蹤一遍，是呈現情境工程的一種方式：

```mermaid
graph LR
    A[User Input] --> B[Context Assembly]
    B --> C[Model Processing]
    C --> D[Response Generation]
    D --> E[State Management]
    E -->|Next Interaction| A
    
    style A fill:#A8D5BA,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#7FB3D5,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#C39BD3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

### 情境歷程的關鍵階段：

1. <strong>使用者輸入</strong>: 使用者提供的原始資訊 (文字、圖片、文件)
2. <strong>情境組合</strong>: 將使用者輸入與系統情境、對話歷程及其他擷取的資訊結合
3. <strong>模型處理</strong>: AI 模型處理組合後的情境
4. <strong>回應產生</strong>: 模型根據提供的情境產生輸出
5. <strong>狀態管理</strong>: 系統根據互動更新其內部狀態

這個視角凸顯 AI 系統中情境的動態特性，並引出一個重要問題：如何在每個階段妥善管理資訊。

## 情境工程的新興原則

隨著情境工程領域逐漸成形，實務工作者開始提出一些初步原則。這些原則或可協助指引 MCP 的實作選擇：

### 原則 1：分享相關且經授權的情境

讓獲授權做出決策的各個元件，取得一致的決策所需證據
。不要只為了避免資訊零散，就分享完整歷程、憑證
或私人文件。請選取相關證據、
保留其來源資訊，並落實每位接收者的權限。

```mermaid
graph TD
    subgraph "Fragmented Context Approach"
    A1[Agent 1] --- C1[Context 1]
    A2[Agent 2] --- C2[Context 2]
    A3[Agent 3] --- C3[Context 3]
    end
    
    subgraph "Unified Context Approach"
    B1[Agent] --- D1[Authorized shared evidence]
    end
    
    style A1 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A2 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A3 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B1 fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C1 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C2 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C3 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D1 fill:#D7BDE2,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

在 MCP 應用程式中，應在獲授權的
界線內傳遞明確的證據組合。一致性不能凌駕最小權限原則。

### 原則 2：認知到行動隱含著決策

模型採取的每個行動，都隱含著如何解讀情境的決定。如果多個元件根據不同情境採取行動，這些隱含決定可能互相衝突，導致結果不一致。

這項原則對 MCP 應用程式有重要影響：
- 複雜任務應優先採用線性處理，而非在情境零散的情況下平行執行
- 讓每個決策點取得其獲授權讀取的相關資訊
- 保留先前的決策與來源識別碼，但不要轉送機密資料

### 原則 3：在情境深度與視窗限制之間取得平衡

隨著對話與流程變長，情境視窗終究會溢出。有效的情境工程會探索管理全面情境與技術限制之間張力的方法。

目前正在探索的可行方法包括：
- 在減少詞元用量的同時保留重要資訊的情境壓縮
- 根據目前需求的相關性，逐步載入情境
- 摘要整理先前互動，同時保留重要決策與事實

## 情境挑戰與 MCP 通訊協定設計

模型情境通訊協定 (（MCP）) 的設計考量了情境管理的獨特挑戰。了解這些挑戰，有助於說明 MCP 通訊協定設計的關鍵面向：


### 挑戰 1：情境視窗限制
大多數 AI 模型的情境視窗大小固定，限制了它們一次能處理的資訊量。

**MCP 設計回應:** 
- 通訊協定支援結構化、以資源為基礎的情境，可供有效參照
- 資源可分頁並逐步載入

### 挑戰 2：判定相關性
難以判斷哪些資訊最適合納入情境。

**MCP 設計回應:**
- 彈性的工具可根據需求動態擷取資訊
- 結構化提示可讓情境組織方式保持一致

### 挑戰 3：情境持續性
跨互動管理狀態，需要仔細追蹤情境。

**MCP 設計回應:**
- 不會隱含建立通訊協定工作階段或對話歷程
- 透過引數或經授權的控制代碼明確傳遞應用程式狀態
- 解析已儲存的控制代碼時，重新授權並檢查是否過期或已撤銷

### 挑戰 4：多模態情境
不同類型的資料 (文字、圖片、結構化資料) 需要不同的處理方式。

**MCP 設計回應:**
- 通訊協定設計可容納各種內容類型
- 多模態資訊的標準化表示方式

### 挑戰 5：安全性與隱私
情境通常包含必須受到保護的敏感資訊。

**MCP 設計回應:**
- 明確劃分用戶端與伺服器的責任
- 提供本機處理選項，以盡量減少資料暴露

了解這些挑戰及 MCP 的因應方式，可為探索更進階的情境工程技巧奠定基礎。

## 新興的情境工程方法

隨著情境工程領域發展，幾種值得期待的方法正逐漸出現。這些方法代表目前的思考方向，而非已確立的最佳實務；隨著我們累積更多 MCP 實作經驗，它們很可能也會繼續演進。

### 1. 單線性處理

有些實務工作者發現，與分散情境的多代理程式架構相比，單線性處理能產生更一致的結果。這符合維持統一情境的原則。
以下圖表展示一項任務依序經過三個處理
步驟後產生結果。

```mermaid
graph TD
    A[Task Start] --> B[Process Step 1]
    B --> C[Process Step 2]
    C --> D[Process Step 3]
    D --> E[Result]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

線性處理讓每個步驟都能接收前一步的結果。它是否
比平行處理更可靠或有效率，取決於任務；
請使用相同的評估資料集比較兩種方法。

### 2. 情境分塊與優先排序

將大型情境拆分為易於管理的部分，並按重要性排序。

從可執行的 [情境伺服器](../../../../05-AdvancedTopics/samples/advanced_server.py) 和
[用戶端](../../../../05-AdvancedTopics/samples/advanced_client.py)開始。伺服器會公開允許清單中的
目錄和文件資源範本；用戶端會選取文件，並在工具呼叫之間
傳遞明確的控制代碼。此範例不會實作分塊、排序或生成。

若要處理較大的語料庫，請先授權文件，再進行排序並將文件拆分成
有界大小的區塊，根據查詢排序，並在
組合選取的情境時保留來源識別碼。使用固定的評估資料集衡量召回率和詞元用量。
這是應用程式的擷取邏輯，不是 MCP
功能。只分享相關且經授權的情境，不要分享所有可用
文件。

從 `05-AdvancedTopics`開始執行範例：

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

此範例使用公開的本機文件；它不會查詢即時擷取
索引，也不會評估模型輸出。若要分別評估這些項目，請設定
提供者，並根據評估資料集比較結果。

檢查輸出中是否包含目錄項目 `security` 和 `weather`，接著是選取的天氣文件，以及適合初學者的簡介。情境控制代碼
參照伺服器端保存的狀態；它不是憑證，也不是通訊協定工作階段。
如果用戶端無法匯入
，請從 `mcp`模組設定
[啟用環境，](../README.md#run-and-validate) 然後重新執行。

試著回答：如果問題與天氣有關，應選取哪份範例文件？是否應將整個目錄作為私人情境傳送？
只選取並傳送相關且經授權的資訊。目錄是
`weather` 合成的；選取它並不能證明即時擷取系統的品質。
3. 漸進式情境載入

### 按需逐步載入情境，而不是一次載入全部內容。

以下圖表中，應用程式會傳送初始請求，伺服器以最少的情境詢問模型，並視需要補充情境，再將最終回應傳回給使用者。
漸進式情境載入會先使用最少的情境，只有在必要時才逐步擴充。這能大幅減少簡單查詢的詞元用量，同時保留處理複雜問題的能力。
4. 情境壓縮與摘要
縮減情境大小，同時保留重要資訊。

```mermaid
sequenceDiagram
    participant User
    participant App
    participant MCP Server
    participant AI Model

    User->>App: Ask Question
    App->>MCP Server: Initial Request
    MCP Server->>AI Model: Minimal Context
    AI Model->>MCP Server: Initial Response
    
    alt Needs More Context
        MCP Server->>MCP Server: Identify Missing Context
        MCP Server->>MCP Server: Load Additional Context
        MCP Server->>AI Model: Enhanced Context
        AI Model->>MCP Server: Final Response
    end
    
    MCP Server->>App: Response
    App->>User: Answer
```

情境壓縮著重於：

### 移除重複資訊

摘要冗長內容

```mermaid
graph TD
    A[Full Context] --> B[Compression Model]
    B --> C[Compressed Context]
    C --> D[Main Processing Model]
    D --> E[Response]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

擷取關鍵事實與細節
- 保留關鍵情境元素
- 提升詞元使用效率
- 這種方法特別適合在情境視窗中維持長篇對話，或有效率地處理大型文件。有些實務工作者會使用專門模型來壓縮情境並摘要對話歷程。
- 探索情境工程的考量事項
- 在探索情境工程這個新興領域時，使用 MCP 實作時有幾點值得留意。這些並非規定性的最佳實務，而是一些探索方向，可能有助於改善您的特定使用情境。

考量您的情境目標


## 在實作複雜的情境管理方案之前，請先明確說明您的目標：

模型需要哪些具體資訊才能成功完成任務？

### 哪些資訊不可或缺，哪些只是補充？

您的效能限制為何
- 延遲、詞元限制、成本
- 探索分層情境方法
- 有些實務工作者發現，將情境安排為概念層次會有所助益： (核心層)?

### 模型隨時需要的基本資訊

情境層
- <strong>與目前互動相關的情境</strong>: 支援層
- <strong>可能有幫助的其他資訊</strong>: 備援層
- <strong>僅在需要時才存取的資訊</strong>: 研究擷取策略
- **情境的有效性往往取決於您如何擷取資訊：**: 嵌入向量是用來比較語意相似度的數值表示。

### 使用語意搜尋和嵌入向量，尋找概念上相關的資訊

使用以關鍵字為基礎的搜尋，尋找特定事實細節
結合多種擷取方法的混合式方法

- 依據類別、日期或來源等中繼資料篩選，以縮小範圍
- 試驗情境連貫性
- 情境的結構與流程可能影響模型理解：
- 將相關資訊歸在一起

### 採用一致的格式與組織方式

適當時維持邏輯或時間順序
- 避免出現互相矛盾的資訊
- 衡量多代理程式架構的取捨
- 雖然多代理程式架構在許多 AI 框架中廣受歡迎，但在情境管理方面也帶來重大挑戰：
- 情境片段化可能導致代理程式間的決策不一致

### 平行處理可能引發難以調和的衝突

代理程式間的通訊負擔可能抵銷效能提升
- 為維持連貫性，需要複雜的狀態管理
- 在許多情況下，採用全面情境管理的單一代理程式方法，可能比使用情境片段化的多個專用代理程式更可靠。
- 制定評估方法
- 若要持續改善情境工程，請思考如何衡量成效：

A

### B 測試不同的情境結構

監控詞元用量與回應時間
- 追蹤使用者滿意度和任務完成率/分析情境策略在何時及為何失效
- 這些考量是情境工程領域中持續探索的方向。隨著此領域日益成熟，未來很可能會出現更明確的模式與實務。
- 衡量情境有效性：持續演進的架構
- 隨著情境工程逐漸成為一個概念，實務工作者開始探索如何衡量其有效性。目前尚無既定架構，但已有各種指標正在研議，可望為未來工作提供指引。

可能的衡量面向

## 1. 輸入效率考量

情境與回應比例

### 相對於回應大小，需要多少情境？


#### 2. 輸入效率考量

- <strong>情境與回應比例</strong>: 相對於回應大小，需要多少情境？
- **Token 使用率**: 提供的上下文 token 中，有多少比例會影響回應？
- <strong>上下文縮減</strong>: 我們能多有效地壓縮原始資訊？

#### 2. 效能考量

- <strong>延遲影響</strong>: 上下文管理如何影響回應時間？
- **Token 經濟效益**: 我們是否有效地最佳化 token 用量？
- <strong>檢索精確度</strong>: 檢索到的資訊有多相關？
- <strong>資源使用率</strong>: 需要哪些運算資源？

#### 3. 品質考量

- <strong>回應相關性</strong>: 回應是否充分解決了查詢？
- <strong>事實正確性</strong>: 上下文管理是否能提升事實正確性？
- <strong>一致性</strong>: 對於相似查詢，回應是否一致？
- <strong>幻覺率</strong>: 更完善的上下文是否能減少模型幻覺？

#### 4. 使用者體驗考量

- <strong>追問率</strong>: 使用者需要釐清問題的頻率如何？
- <strong>任務完成度</strong>: 使用者是否成功達成目標？
- <strong>滿意度指標</strong>: 使用者如何評價其體驗？

### 測量的探索性方法

在 MCP 實作中試驗上下文工程時，可以考慮以下探索性方法：

1. <strong>基準比較</strong>: 在測試更複雜的方法之前，先以簡單的上下文方法建立基準

2. <strong>逐步變更</strong>: 一次只變更上下文管理的一個面向，以釐清其影響

3. <strong>以使用者為中心的評估</strong>: 結合量化指標與使用者的質化回饋

4. <strong>失敗分析</strong>: 檢視上下文策略失效的案例，以了解可能的改進方向

5. <strong>多面向評估</strong>: 考量效率、品質與使用者體驗之間的取捨

這種實驗性、多面向的測量方法，符合上下文工程仍在萌芽發展的現況。

## 結語

上下文工程是一個新興的探索領域，未來可能成為有效 MCP 應用的核心。審慎思考資訊如何在系統中流動，或許能打造出效率更高、更準確，且對使用者更有價值的 AI 體驗。

本模組所述的技術與方法，代表的是這個領域的初步想法，而非既定實務。隨著 AI 能力演進、我們的理解日益深入，上下文工程或許會發展成更明確的專門領域。目前而言，結合審慎測量進行實驗，似乎是最有效的方法。

## 未來可能的發展方向

上下文工程仍處於發展初期，但已有幾個值得期待的方向逐漸浮現：

- 上下文工程原則可能會大幅影響模型效能、效率、使用者體驗與可靠性
- 對許多使用情境而言，具備完整上下文管理的單執行緒方法，可能勝過多代理架構
- 專用的上下文壓縮模型可能會成為 AI 管線中的標準元件
- 上下文完整性與 token 限制之間的矛盾，很可能會推動上下文處理方式的創新
- 隨著模型更能以類似人類的方式有效溝通，真正的多代理協作或許會更可行
- MCP 實作可能會逐步發展，並將目前實驗中浮現的上下文管理模式標準化

下圖說明一個循環：探索會形成新興
模式，驗證使其成為既定實務，應用於新挑戰，
並透過創新回到探索。

```mermaid
graph TD
    A[Early Explorations] -->|Experimentation| B[Emerging Patterns]
    B -->|Validation| C[Established Practices]
    C -->|Application| D[New Challenges]
    D -->|Innovation| A
    
    style A fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F4D03F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

## 資源

### MCP 官方資源
- [Model Context Protocol 網站](https://modelcontextprotocol.io/)
- [Model Context Protocol 規格](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [MCP 文件](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - 用於視覺化測試 MCP 伺服器的工具

### 上下文工程文章
- [別打造多代理系統：上下文工程原則](https://cognition.ai/blog/dont-build-multi-agents) - Walden Yan 對上下文工程原則的見解
- [建構代理的實用指南](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - OpenAI 提供的有效代理設計指南
- [打造有效的代理](https://www.anthropic.com/engineering/building-effective-agents) - Anthropic 的代理開發方法

### 相關研究
- [大型語言模型的動態檢索增強](https://arxiv.org/abs/2310.01487) - 動態檢索方法的研究
- [迷失於中間：語言模型如何運用長上下文](https://arxiv.org/abs/2307.03172) - 探討上下文處理模式的重要研究
- [以 CLIP 潛在表示進行階層式文字條件影像生成](https://arxiv.org/abs/2204.06125) - DALL-E 2 論文，探討上下文組織方式
- [探索上下文在大型語言模型架構中的角色](https://aclanthology.org/2023.findings-emnlp.124/) - 上下文處理的近期研究
- [多代理協作：綜述](https://arxiv.org/abs/2304.03442) - 多代理系統及其挑戰的相關研究

### 其他資源
- [管理對話歷史記錄與上下文視窗](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG：動態社群選擇](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Semantic Kernel 文件](https://github.com/microsoft/semantic-kernel)
- [Visual Studio Code 的 Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools)

## 接下來 

**上一頁:** [Foundry 代理整合](../mcp-foundry-agent-integration/README.md) ·
**下一頁:** [MCP 自訂傳輸](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->