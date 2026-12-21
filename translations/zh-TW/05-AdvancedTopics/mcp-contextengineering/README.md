# MCP 生態系中的上下文工程

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
可執行的上下文範例使用 Python **3.13.17** 以及官方
`mcp` SDK **2.3.0**, 固定於 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預計 60–120 分鐘**, 不包含環境設定、下載
和雲端佈建。請先完成 [模組 09](../../09-CaseStudy/README.md)
以及 [明確上下文課程](../mcp-root-contexts/README.md).
分詞會將文字拆分為模型處理的單位；詞元不一定
與單字一一對應。

MCP 不會隱含地保存對話或初始化通訊協定工作階段。
在工具引數或資源 URI 中傳遞選定的上下文，並使用經授權、
由伺服器產生的控制代碼來管理跨呼叫的應用程式狀態。
[明確上下文課程](../mcp-root-contexts/README.md) 介紹了替代方案
以取代已棄用的 Roots。作業記錄應寫入 stderr 或
OpenTelemetry，而非使用已棄用的通訊協定 Logging 功能。

## 概覽

上下文工程是 AI 領域中一個新興概念，探討如何在用戶端與 AI 服務的互動過程中建構、傳遞及維護資訊。隨著 Model Context Protocol (（MCP）) 生態系持續演進，了解如何有效管理上下文變得愈發重要。本模組將介紹上下文工程的概念，並探討其在 MCP 實作中的潛在應用。

## 學習目標

完成本模組後，你將能夠：

- 了解上下文工程這個新興概念，以及它在 MCP 應用中的潛在角色
- 指出 MCP 通訊協定設計所要解決的上下文管理主要挑戰
- 探索透過更妥善的上下文處理來提升模型效能的技術
- 思考衡量及評估上下文成效的方法
- 運用這些新興概念，透過 MCP 架構改善 AI 體驗

## 上下文工程簡介

上下文工程是一個新興概念，著重於刻意設計及管理使用者、應用程式與 AI 模型之間的資訊流。與提示工程等已成熟的領域不同，上下文工程仍由實務工作者持續定義，他們正致力於解決如何在適當時機向 AI 模型提供適當資訊的獨特挑戰。

隨著大型語言模型 (（LLM）) 不斷演進，上下文的重要性也日益顯著。我們提供的上下文品質、關聯性與結構，會直接影響模型輸出。上下文工程探討這種關係，並致力於建立有效管理上下文的原則。

> 「2025 年的模型極為聰明。但即使是最聰明的人，若不了解自己被要求完成的工作的上下文，也無法有效執行工作……『上下文工程』是提示工程的下一個階段。它是在動態系統中自動完成這件事。」— Walden Yan，Cognition AI

上下文工程可能涵蓋：

1. <strong>上下文選擇</strong>: 判斷哪些資訊與特定任務相關
2. <strong>上下文結構化</strong>: 組織資訊以盡可能提升模型的理解能力
3. <strong>上下文傳遞</strong>: 最佳化資訊傳送給模型的方式與時機
4. <strong>上下文維護</strong>: 管理上下文隨時間推移的狀態與演變
5. <strong>上下文評估</strong>: 衡量並改善上下文的成效

這些重點與 MCP 生態系尤其相關，因為 MCP 提供標準化方式，讓應用程式能向 LLM 提供上下文。


## 上下文歷程視角

呈現上下文工程的一種方式，是追蹤資訊在 MCP 系統中的流轉歷程：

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

### 上下文歷程的主要階段：

1. <strong>使用者輸入</strong>: 使用者提供的原始資訊 (文字、圖片、文件)
2. <strong>上下文組合</strong>: 將使用者輸入與系統上下文、對話歷史記錄及其他擷取的資訊結合
3. <strong>模型處理</strong>: AI 模型處理組合後的上下文
4. <strong>回應產生</strong>: 模型根據提供的上下文產生輸出
5. <strong>狀態管理</strong>: 系統根據互動更新其內部狀態

這個視角突顯 AI 系統中上下文的動態特性，也引出了關於如何在各個階段妥善管理資訊的重要問題。

## 上下文工程的新興原則

隨著上下文工程領域逐漸成形，實務工作者開始歸納出一些初步原則。這些原則或許有助於制定 MCP 實作決策：

### 原則 1：分享相關且經授權的上下文

讓做出決策所需的證據，在各個元件之間保持一致
並確保這些元件有權做出該決策。不要只為了避免資訊片段化，就分享完整歷史記錄、憑證
或私人文件。選取相關證據，
保留其來源資訊，並確保每個接收方都符合權限要求。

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

在 MCP 應用程式中，應在經授權的
界線之間傳遞明確的證據集合。一致性不能凌駕於最小權限原則之上。

### 原則 2：認知到行動隱含著決策

模型採取的每個行動，都包含對如何解讀上下文的隱含決策。當多個元件根據不同上下文行動時，這些隱含決策可能互相衝突，導致結果不一致。

這項原則對 MCP 應用程式有重要影響：
- 複雜任務應優先採用線性處理，而非在上下文片段化的情況下平行執行
- 讓每個決策點都能取得其有權讀取的相關資訊
- 保留先前的決策與來源識別碼，但不要轉送機密資訊

### 原則 3：在上下文深度與視窗限制之間取得平衡

隨著對話與處理流程變長，上下文視窗終究會溢出。有效的上下文工程會探討如何管理完整上下文與技術限制之間的矛盾。

目前正在探索的可能方法包括：
- 在降低詞元用量的同時保留必要資訊的上下文壓縮
- 根據目前需求的相關性，逐步載入上下文
- 摘要整理先前的互動，同時保留重要決策與事實

## 上下文挑戰與 MCP 通訊協定設計

Model Context Protocol (（MCP）) 的設計考量到了上下文管理的獨特挑戰。了解這些挑戰，有助於說明 MCP 通訊協定設計的幾個關鍵面向：


### 挑戰 1：上下文視窗限制
大多數 AI 模型的上下文視窗大小固定，限制了它們一次能處理的資訊量。

**MCP 設計的因應方式:** 
- 通訊協定支援結構化、以資源為基礎的上下文，可供有效參照
- 資源可分頁並逐步載入

### 挑戰 2：判定相關性
難以判斷應將哪些資訊納入上下文，才最具相關性。

**MCP 設計的因應方式:**
- 彈性的工具可依需求動態擷取資訊
- 結構化提示可讓上下文以一致的方式組織

### 挑戰 3：上下文持續性
跨互動管理狀態，需要仔細追蹤上下文。

**MCP 設計的因應方式:**
- 不提供隱含的通訊協定工作階段或對話歷史記錄
- 以引數或經授權的控制代碼明確傳遞應用程式狀態
- 解析已儲存的控制代碼時，重新授權、檢查到期時間並支援撤銷

### 挑戰 4：多模態上下文
不同類型的資料 (文字、圖片、結構化資料) 需要不同的處理方式。

**MCP 設計的因應方式:**
- 通訊協定設計可容納各種內容類型
- 以標準化方式呈現多模態資訊

### 挑戰 5：安全性與隱私
上下文通常包含必須受到保護的敏感資訊。

**MCP 設計的因應方式:**
- 明確劃分用戶端與伺服器的職責
- 提供本機處理選項，以盡量減少資料曝露

了解這些挑戰以及 MCP 的因應方式，是進一步探索進階上下文工程技術的基礎。

## 新興的上下文工程方法

隨著上下文工程領域持續發展，幾種值得期待的方法逐漸浮現。這些代表目前的思考方向，而非已確立的最佳實務；隨著我們累積更多 MCP 實作經驗，這些方法很可能還會演進。

### 1. 單線程線性處理

有些實務工作者發現，相較於分散上下文的多代理架構，單線程線性處理能產生更一致的結果。這與維持統一上下文的原則相符。
下圖顯示任務依序經過三個處理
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

線性處理可讓每個步驟取得前一個步驟的結果。它是否
比平行處理更可靠或有效率，取決於任務；請使用相同的評估集
比較這兩種方法。

### 2. 上下文分塊與優先排序

將大型上下文拆分成易於管理的區塊，並依重要性排序。

請從可執行的 [上下文伺服器](../../../../05-AdvancedTopics/samples/advanced_server.py) 和
[用戶端](../../../../05-AdvancedTopics/samples/advanced_client.py)開始。伺服器會公開允許清單中的
目錄與文件資源範本；用戶端會選取文件，並在工具呼叫之間
傳遞明確的控制代碼。此範例並未實作分塊、排序或生成。

若要處理較大的語料庫，請先授權文件，再進行排序；接著將文件拆分為
有大小上限的區塊，依查詢排序，並在
組合所選上下文時保留來源識別碼。使用固定的評估集衡量召回率與詞元用量。
這屬於應用程式的擷取邏輯，而不是 MCP
功能。只分享相關且經授權的上下文，而非所有可用
文件。

從 `05-AdvancedTopics`執行範例：

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

此範例使用公開的本機文件；它不會查詢即時擷取
索引，也不會評估模型輸出。若要分別評估這些項目，請設定
提供者，並使用評估資料集比較結果。

請檢查輸出中是否有目錄項目 `security` 與 `weather`，接著是選定的天氣文件和初學者簡介。上下文控制代碼
指向伺服器持有的狀態；它不是憑證，也不是通訊協定工作階段。
如果用戶端無法匯入
，請啟用環境，並從 `mcp`模組設定
[重新執行。](../README.md#run-and-validate) 試著回答這個問題：如果問題與天氣有關，你應該選取哪個範例文件？你應該將整個目錄作為私人上下文傳送嗎？選取

並僅傳送相關且經授權的資訊。目錄是
合成資料；選取它並不能證明即時擷取系統的品質。
`weather` 3. 漸進式上下文載入
依需求逐步載入上下文，而非一次載入所有內容。

### 下圖中，應用程式會傳送初始請求；伺服器以最少上下文向模型

發出詢問，並在必要時加入更多上下文，再將最終回應傳回給使用者。
漸進式上下文載入會先使用最少上下文，僅在必要時擴充。這能大幅降低簡單查詢的詞元用量，同時保留處理複雜問題的能力。
4. 上下文壓縮與摘要
縮減上下文大小，同時保留必要資訊。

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

上下文壓縮著重於：

### 移除重複資訊

摘要整理冗長內容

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

擷取重要事實與細節
- 保留關鍵上下文元素
- 提升詞元使用效率
- 這種方法對於在上下文視窗內維持長對話，或有效處理大型文件，特別有幫助。有些實務工作者會使用專用模型來壓縮上下文及摘要整理對話歷史記錄。
- 探索上下文工程時的考量事項
- 探索上下文工程這個新興領域時，採用 MCP 實作時有幾項考量值得留意。這些並非規定性的最佳實務，而是可能有助於改善特定使用情境的探索方向。

考量你的上下文目標


## 在實作複雜的上下文管理解決方案之前，請明確說明你想達成的目標：

模型需要哪些具體資訊才能成功？

### 哪些資訊不可或缺，哪些只是補充資訊？

你的效能限制為何
- 延遲、詞元限制、成本
- 探索分層上下文方法
- 有些實務工作者發現，將上下文安排成概念層次很有效： (核心層)?

### 模型始終需要的必要資訊

情境層
- <strong>與目前互動相關的上下文</strong>: 支援層
- <strong>可能有所助益的其他資訊</strong>: 備援層
- <strong>僅在需要時才存取的資訊</strong>: 研究擷取策略
- **上下文的成效往往取決於你如何擷取資訊：**: 嵌入向量是用來比較語意相似度的數值表示。

### 使用語意搜尋與嵌入向量尋找概念上相關的資訊

使用關鍵字搜尋尋找特定事實細節
結合多種擷取方法的混合式方法

- 根據類別、日期或來源使用中繼資料篩選，縮小範圍
- 嘗試確保上下文連貫
- 上下文的結構與流向可能會影響模型的理解：
- 將相關資訊放在一起

### 使用一致的格式與組織方式

適當時維持邏輯或時間順序
- 避免資訊互相矛盾
- 權衡多代理架構的取捨
- 多代理架構雖然在許多 AI 框架中很受歡迎，但在上下文管理方面也帶來重大挑戰：
- 上下文片段化可能導致不同代理做出不一致的決策

### 平行處理可能引發難以化解的衝突

代理之間的通訊成本可能抵銷效能提升
- 需要複雜的狀態管理才能維持連貫性
- 在許多情況下，妥善管理完整上下文的單一代理方法，可能比多個上下文片段化的專用代理產生更可靠的結果。
- 建立評估方法
- 若要持續改善上下文工程，請思考如何衡量成效：

A

### B 測試不同的上下文結構

監控詞元用量與回應時間
- 追蹤使用者滿意度與任務完成率/分析上下文策略在何時以及為何失效
- 這些考量是上下文工程領域中正在積極探索的方向。隨著領域日益成熟，更明確的模式與實務很可能會逐漸形成。
- 衡量上下文成效：持續演進的架構
- 上下文工程逐漸成為一個受關注的概念，實務工作者也開始探索如何衡量其成效。目前尚無公認的架構，但已有各種指標正在研議，可望為未來工作提供指引。

可能的衡量面向

## 1. 輸入效率考量

上下文與回應比例

### 相較於回應大小，需要多少上下文？


#### 此段不應留空

- <strong>此段不應留空</strong>: 此段不應留空
- **Token 使用率**: 提供的上下文 token 中，有多少比例會影響回應？
- <strong>上下文縮減</strong>: 我們能多有效地壓縮原始資訊？

#### 2. 效能考量

- <strong>延遲影響</strong>: 上下文管理如何影響回應時間？
- **Token 經濟效益**: 我們是否有效地最佳化 token 使用量？
- <strong>檢索精確度</strong>: 檢索到的資訊有多相關？
- <strong>資源使用率</strong>: 需要哪些運算資源？

#### 3. 品質考量

- <strong>回應相關性</strong>: 回應在多大程度上切合查詢內容？
- <strong>事實準確性</strong>: 上下文管理是否能提升事實正確性？
- <strong>一致性</strong>: 對於類似查詢，回應是否一致？
- <strong>幻覺率</strong>: 更完善的上下文是否能減少模型幻覺？

#### 4. 使用者體驗考量

- <strong>追問率</strong>: 使用者需要釐清問題的頻率有多高？
- <strong>任務完成度</strong>: 使用者是否成功達成目標？
- <strong>滿意度指標</strong>: 使用者如何評價其體驗？

### 測量的探索性方法

在 MCP 實作中試驗上下文工程時，可考慮以下探索性方法：

1. <strong>基準比較</strong>: 在測試更複雜的方法前，先以簡單的上下文方法建立基準

2. <strong>漸進式變更</strong>: 一次只變更上下文管理的一個面向，以隔離其影響

3. <strong>以使用者為中心的評估</strong>: 結合量化指標與使用者的質化回饋

4. <strong>失敗分析</strong>: 檢視上下文策略失效的案例，了解可能的改進方向

5. <strong>多面向評估</strong>: 考量效率、品質與使用者體驗之間的取捨

這種實驗性、多面向的測量方法，符合上下文工程仍在發展中的現況。

## 結語

上下文工程是一個新興的探索領域，未來可能成為有效 MCP 應用的核心。仔細思考資訊如何在系統中流動，或許能打造更有效率、更準確，也更能為使用者帶來價值的 AI 體驗。

本單元所述的技術與方法，代表了這個領域的早期思考，並非已確立的實務。隨著 AI 能力演進、我們的理解日益深入，上下文工程可能發展為一門定義更明確的學科。目前，實驗並搭配審慎的測量，似乎是最具成效的方法。

## 未來可能的發展方向

上下文工程仍處於發展初期，但已有幾個值得期待的方向逐漸浮現：

- 上下文工程原則可能大幅影響模型效能、效率、使用者體驗與可靠性
- 在許多使用情境中，具備完整上下文管理的單執行緒方法，可能勝過多代理架構
- 專用的上下文壓縮模型可能成為 AI 管線中的標準元件
- 上下文完整性與 token 限制之間的拉鋸，可能會推動上下文處理方式的創新
- 隨著模型更擅長以有效率、近似人類的方式溝通，真正的多代理協作可能更具可行性
- MCP 實作可能逐漸演進，將目前實驗中浮現的上下文管理模式標準化

下圖說明一個循環：探索促成新興
模式，驗證使其成為既定實務，應用帶來新的挑戰，
而創新則再度回到探索。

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
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - MCP 伺服器的視覺化測試工具

### 上下文工程文章
- [別建構多代理系統：上下文工程原則](https://cognition.ai/blog/dont-build-multi-agents) - Walden Yan 對上下文工程原則的見解
- [建構代理程式的實用指南](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - OpenAI 關於有效代理程式設計的指南
- [建構有效的代理程式](https://www.anthropic.com/engineering/building-effective-agents) - Anthropic 的代理程式開發方法

### 相關研究
- [大型語言模型的動態檢索增強](https://arxiv.org/abs/2310.01487) - 動態檢索方法的相關研究
- [迷失在中間：語言模型如何運用長上下文](https://arxiv.org/abs/2307.03172) - 關於上下文處理模式的重要研究
- [以 CLIP 潛在表示進行階層式文字條件影像生成](https://arxiv.org/abs/2204.06125) - DALL-E 2 論文中對上下文結構化的見解
- [探索上下文在大型語言模型架構中的角色](https://aclanthology.org/2023.findings-emnlp.124/) - 上下文處理的近期研究
- [多代理協作：調查研究](https://arxiv.org/abs/2304.03442) - 多代理系統及其挑戰的相關研究

### 其他資源
- [管理對話歷史記錄與上下文視窗](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG：動態社群選取](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Semantic Kernel 文件](https://github.com/microsoft/semantic-kernel)
- [Visual Studio Code 的 Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools)

## 接下來 

**上一頁:** [Foundry 代理程式整合](../mcp-foundry-agent-integration/README.md) ·
**下一頁:** [MCP 自訂傳輸](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->