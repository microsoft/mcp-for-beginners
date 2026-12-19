# MCP 生態系統中的脈絡工程

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
可執行的脈絡範例使用 Python **3.13.17** 及官方
`mcp` SDK **2.3.0**, 固定於 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載
及雲端佈建。請先完成 [Module 09](../../09-CaseStudy/README.md)
及 [明確脈絡課程](../mcp-root-contexts/README.md).
分詞會將文字拆分成模型處理的單位；詞元並不一定
與詞語一一對應。

MCP 不會隱式保存對話或初始化協定工作階段。
在工具引數或資源 URI 中傳遞所選脈絡，並使用經授權、由伺服器
產生的控制代碼來保存跨呼叫的應用程式狀態。
[明確脈絡課程](../mcp-root-contexts/README.md) 展示替代方案
以取代已棄用的 Roots。操作記錄應寫入 stderr 或
OpenTelemetry，而非使用已棄用的協定 Logging 功能。

## 概覽

脈絡工程是 AI 領域一個新興概念，探討如何在用戶端與 AI 服務的互動過程中組織、傳遞及維持資訊。隨着 Model Context Protocol (（MCP）) 生態系統不斷演變，了解如何有效管理脈絡變得愈來愈重要。本模組會介紹脈絡工程的概念，並探討其在 MCP 實作中的潛在應用。

## 學習目標

完成本模組後，你將能夠：

- 了解脈絡工程這個新興概念，以及它在 MCP 應用中的潛在作用
- 識別 MCP 協定設計所應對的脈絡管理主要挑戰
- 探索透過更妥善處理脈絡來提升模型效能的技巧
- 考慮衡量及評估脈絡成效的方法
- 將這些新興概念應用於 MCP 架構，改善 AI 體驗

## 脈絡工程簡介

脈絡工程是一個新興概念，着重刻意設計及管理用戶、應用程式與 AI 模型之間的資訊流。與提示工程等成熟領域不同，從業者仍在界定脈絡工程，同時致力解決如何在適當時間向 AI 模型提供適當資訊的獨特挑戰。

隨着大型語言模型 (（LLM）) 不斷演進，脈絡的重要性亦愈來愈明顯。我們提供的脈絡，其質素、相關性和結構會直接影響模型輸出。脈絡工程探討這種關係，並尋求制定有效管理脈絡的原則。

> 「到了 2025 年，市面上的模型已經非常聰明。但即使是最聰明的人，如果不了解自己要做甚麼，也無法有效完成工作……『脈絡工程』是提示工程的下一個層次，講求在動態系統中自動完成這件事。」— Walden Yan，Cognition AI

脈絡工程可能涵蓋：

1. <strong>脈絡選取</strong>: 判斷哪些資訊與指定任務相關
2. <strong>脈絡結構化</strong>: 整理資訊，以盡量提升模型的理解能力
3. <strong>脈絡傳遞</strong>: 優化向模型傳送資訊的方式和時機
4. <strong>脈絡維護</strong>: 管理脈絡隨時間變化的狀態
5. <strong>脈絡評估</strong>: 衡量及提升脈絡的成效

這些重點與 MCP 生態系統尤其相關，因為 MCP 提供標準化方式，讓應用程式向 LLM 提供脈絡。


## 脈絡歷程視角

將資訊在 MCP 系統中的歷程追蹤出來，是呈現脈絡工程的一種方式：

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

### 脈絡歷程的主要階段：

1. <strong>用戶輸入</strong>: 來自用戶的原始資訊 (文字、圖片、文件)
2. <strong>脈絡組合</strong>: 將用戶輸入與系統脈絡、對話記錄及其他檢索所得資訊結合
3. <strong>模型處理</strong>: AI 模型處理組合而成的脈絡
4. <strong>回應生成</strong>: 模型根據所提供的脈絡產生輸出
5. <strong>狀態管理</strong>: 系統根據互動更新其內部狀態

這個視角突顯 AI 系統中脈絡的動態特性，亦引出一些重要問題：在每個階段如何妥善管理資訊？

## 脈絡工程的新興原則

隨着脈絡工程逐漸成形，從業者開始歸納出一些初步原則。這些原則或有助於指引 MCP 實作的選擇：

### 原則 1：分享相關且經授權的脈絡

確保獲授權作出決定的各個元件，所依據的證據一致
。不要只為避免資訊分散而分享完整記錄、憑證
或私人文件。請選取相關證據，
保留其來源資訊，並執行每位接收者的權限限制。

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

在 MCP 應用程式中，於已獲授權的
界線之間傳遞明確的證據集合。一致性不能凌駕最小權限原則。

### 原則 2：認清行動包含隱含決定

模型採取的每項行動，都包含如何詮釋脈絡的隱含決定。當多個元件根據不同脈絡採取行動時，這些隱含決定可能互相衝突，導致結果不一致。

這項原則對 MCP 應用程式有重要啟示：
- 處理複雜任務時，優先採用線性處理，而非在脈絡分散的情況下平行執行
- 確保每個決策點都能取得其獲授權讀取的相關資訊
- 保留先前的決定及來源識別碼，但不要轉發機密

### 原則 3：平衡脈絡深度與視窗限制

隨着對話和流程延長，脈絡視窗最終會超出容量。有效的脈絡工程會探索管理這種矛盾的方法，在完整脈絡與技術限制之間取得平衡。

目前正在探索的潛在方法包括：
- 壓縮脈絡，在減少詞元用量的同時保留重要資訊
- 根據當前需要的相關程度，逐步載入脈絡
- 摘要整理先前的互動，同時保留重要決定和事實

## 脈絡挑戰與 MCP 協定設計

Model Context Protocol (（MCP）) 的設計已考慮脈絡管理的獨特挑戰。了解這些挑戰，有助解釋 MCP 協定設計的主要特點：


### 挑戰 1：脈絡視窗限制
大部分 AI 模型的脈絡視窗大小固定，限制了它們一次可處理的資訊量。

**MCP 設計回應:** 
- 協定支援結構化、以資源為本的脈絡，方便有效率地引用
- 資源可分頁並逐步載入

### 挑戰 2：判定相關性
難以判斷哪些資訊最適合納入脈絡。

**MCP 設計回應:**
- 靈活的工具可按需要動態檢索資訊
- 結構化提示可令脈絡整理方式保持一致

### 挑戰 3：脈絡持續性
要在不同互動之間管理狀態，需要仔細追蹤脈絡。

**MCP 設計回應:**
- 不設隱式協定工作階段或對話記錄
- 透過引數或已授權的控制代碼明確傳遞應用程式狀態
- 解析已儲存的控制代碼時，重新授權、設定到期時間及撤銷權限

### 挑戰 4：多模態脈絡
不同類型的資料 (（文字、圖片、結構化資料）) 需要不同的處理方式。

**MCP 設計回應:**
- 協定設計可容納各種內容類型
- 多模態資訊的標準化表示方式

### 挑戰 5：安全與私隱
脈絡通常包含必須受到保護的敏感資訊。

**MCP 設計回應:**
- 清晰界定用戶端與伺服器的責任
- 提供本機處理選項，以盡量減少資料暴露

了解這些挑戰及 MCP 的應對方式，為探索更進階的脈絡工程技巧奠定基礎。

## 新興脈絡工程方法

隨着脈絡工程領域發展，幾種具潛力的方法逐漸湧現。這些方法反映目前的思路，而非已確立的最佳做法；隨着我們累積更多 MCP 實作經驗，它們很可能會繼續演變。

### 1. 單線程線性處理

有些從業者發現，與分散脈絡的多代理架構相比，單線程線性處理能帶來更一致的結果。這符合維持脈絡統一的原則。
以下圖表展示一項任務依序經過三個處理
步驟，然後產生結果。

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

線性處理讓每個步驟都能接收上一個步驟的結果。它是否
比平行處理更可靠或有效率，視乎任務而定；請使用相同的評估資料集
比較兩種方法。

### 2. 脈絡分塊與優先排序

將大型脈絡拆分成易於管理的部分，並優先處理最重要的內容。

從可執行的 [脈絡伺服器](../../../../05-AdvancedTopics/samples/advanced_server.py) 及
[用戶端](../../../../05-AdvancedTopics/samples/advanced_client.py)開始。伺服器會提供允許清單中的
目錄和文件資源範本；用戶端選取文件，並在工具呼叫之間傳遞明確控制代碼。此測試裝置並未實作分塊、排序或生成。
。

對於較大的語料庫，請先授權文件再排序，將文件拆分成
有限大小的區塊，按查詢排序，並在
組合所選脈絡時保留來源識別碼。使用固定的評估資料集衡量召回率及詞元用量。
這屬於應用程式的檢索邏輯，而非 MCP
功能。只分享相關且經授權的脈絡，不要分享所有可用的
文件。

在 `05-AdvancedTopics`中執行範例：

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

此測試裝置使用公開的本機文件；它不會查詢即時檢索
索引，也不會評估模型輸出。如要分別評估這些項目，請設定
提供者，並將結果與評估資料集比較。

檢查輸出中是否有目錄項目 `security` 及 `weather`，接着
查看所選的天氣文件及初學者簡介。脈絡控制代碼
指向伺服器保存的狀態；它不是憑證或協定工作階段。
如果用戶端無法匯入 `mcp`，請從
[模組設定](../README.md#run-and-validate) 啟用環境，然後重新執行。

試試看：如果問題與天氣有關，你應該選取哪份測試文件？你應否將整個目錄作為私人脈絡傳送？選取
並只傳送相關且經授權的資訊。目錄內容是
`weather` 合成資料；選取它並不能證明即時檢索系統的質素。
。

### 3. 漸進式脈絡載入

按需要逐步載入脈絡，而非一次過全部載入。
在以下圖表中，應用程式會發出初始請求，伺服器會以最少脈絡
向模型查詢；如有需要，便會加入更多脈絡，然後
向用戶傳回最終回應。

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

漸進式脈絡載入會先使用最少脈絡，只在有需要時才逐步擴充。這可以大幅減少簡單查詢的詞元用量，同時保留處理複雜問題的能力。

### 4. 脈絡壓縮與摘要

縮減脈絡大小，同時保留重要資訊。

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

脈絡壓縮着重：
- 移除冗餘資訊
- 摘要整理冗長內容
- 擷取重要事實和細節
- 保留關鍵脈絡元素
- 提升詞元使用效率

這種方法對於在脈絡視窗內維持長篇對話，或有效處理大型文件，尤其有用。有些從業者正使用專門模型來壓縮脈絡，以及摘要整理對話記錄。


## 探索脈絡工程時的考量

探索脈絡工程這個新興領域時，使用 MCP 實作有幾項值得留意的考量。這些並非指示性的最佳做法，而是一些探索方向，可能有助改善你的特定應用場景。

### 考慮你的脈絡目標

在實作複雜的脈絡管理方案前，先清楚說明你想達成甚麼目標：
- 模型要成功完成任務，需要哪些具體資訊？
- 哪些資訊不可或缺，哪些只是補充？
- 你的效能限制是甚麼 (延遲、詞元限制、成本)?

### 探索分層脈絡方法

有些從業者發現，按概念層次整理脈絡頗為有效：
- <strong>核心層</strong>: 模型時刻都需要的重要資訊
- <strong>情境層</strong>: 與當前互動相關的脈絡
- <strong>輔助層</strong>: 可能有幫助的額外資訊
- <strong>後備層</strong>: 只在有需要時才存取的資訊

### 研究檢索策略

脈絡的成效往往取決於你如何檢索資訊：
嵌入向量是一種數值表示方式，用於比較語義相似度。

- 以語義搜尋和嵌入向量尋找概念上相關的資訊
- 以關鍵字搜尋特定事實細節
- 結合多種檢索方法的混合方案
- 按類別、日期或來源使用中繼資料篩選，縮小範圍

### 試驗脈絡連貫性

脈絡的結構和流程可能會影響模型的理解能力：
- 將相關資訊放在一起
- 採用一致的格式及組織方式
- 在適當情況下維持邏輯或時間順序
- 避免出現互相矛盾的資訊

### 權衡多代理架構的取捨

多代理架構雖然在許多 AI 框架中相當普遍，但會為脈絡管理帶來重大挑戰：
- 脈絡分散可能令不同代理作出不一致的決定
- 平行處理可能引入難以調和的衝突
- 代理之間的通訊開銷可能抵銷效能提升
- 需要複雜的狀態管理才能維持連貫性

很多情況下，妥善管理完整脈絡的單代理方案，可能比脈絡分散的多個專門代理更可靠。

### 制定評估方法

如要逐步改善脈絡工程，請考慮如何衡量成效：
- A/／B 測試不同的脈絡結構
- 監察詞元用量及回應時間
- 追蹤用戶滿意度及任務完成率
- 分析脈絡策略在何時及為何失效

這些考量是脈絡工程領域中正在積極探索的方向。隨着領域日漸成熟，更明確的模式和做法很可能會逐步形成。

## 衡量脈絡成效：不斷演變的框架

隨着脈絡工程成為一個新興概念，從業者開始探索如何衡量其成效。目前尚未有既定框架，但正在考慮各種指標，或可為未來工作提供指引。

### 潛在衡量範疇


#### 1. 輸入效率考量

- <strong>脈絡與回應比例</strong>: 相對於回應長度，需要多少脈絡？
- **Token 使用率**: 提供的上下文 token 中，有多少百分比會影響回應？
- <strong>上下文縮減</strong>: 我們可以多有效地壓縮原始資訊？

#### 2. 效能考量

- <strong>延遲影響</strong>: 上下文管理如何影響回應時間？
- **Token 經濟效益**: 我們是否有效地最佳化 token 使用？
- <strong>檢索精確度</strong>: 檢索到的資訊有多相關？
- <strong>資源使用量</strong>: 需要哪些運算資源？

#### 3. 品質考量

- <strong>回應相關性</strong>: 回應對查詢的回應程度如何？
- <strong>事實準確性</strong>: 上下文管理有否提升事實正確性？
- <strong>一致性</strong>: 面對相似查詢時，回應是否一致？
- <strong>幻覺率</strong>: 更佳的上下文能否減少模型幻覺？

#### 4. 使用者體驗考量

- <strong>追問率</strong>: 使用者需要澄清的頻率有多高？
- <strong>任務完成度</strong>: 使用者能否成功達成目標？
- <strong>滿意度指標</strong>: 使用者如何評價其體驗？

### 測量的探索性方法

在 MCP 實作中試驗上下文工程時，可考慮以下探索性方法：

1. <strong>基準比較</strong>: 先以簡單的上下文方法建立基準，再測試較複雜的方法

2. <strong>逐步變更</strong>: 每次只變更上下文管理的一個方面，以分辨其影響

3. <strong>以使用者為中心的評估</strong>: 結合量化指標與使用者的質性意見

4. <strong>失誤分析</strong>: 檢視上下文策略失效的個案，以了解可能的改進方向

5. <strong>多維度評估</strong>: 考慮效率、品質和使用者體驗之間的取捨

這種實驗性、多方面的測量方法，符合上下文工程仍處於發展初期的現況。

## 總結

上下文工程是一個新興的探索領域，或會成為有效 MCP 應用的核心。仔細考慮資訊如何在系統中流動，有助你打造更有效率、更準確，並對使用者更有價值的 AI 體驗。

本單元所述的技巧和方法，代表了這個領域的初步構想，並非既定做法。隨着 AI 能力不斷演進、我們的理解日益深入，上下文工程或會發展成一門更明確的學科。目前，結合審慎測量的實驗似乎是最有效的方法。

## 未來可能的發展方向

上下文工程仍處於發展初期，但已有幾個具潛力的方向逐漸浮現：

- 上下文工程原則或會對模型效能、效率、使用者體驗和可靠性帶來重大影響
- 對許多使用情境而言，採用全面上下文管理的單一執行緒方法，可能勝過多代理架構
- 專門的上下文壓縮模型或會成為 AI 流程中的標準元件
- 上下文完整度與 token 限制之間的矛盾，很可能會推動上下文處理方式的創新
- 隨着模型更擅長以高效、近似人類的方式溝通，真正的多代理協作或會更可行
- MCP 實作或會逐步發展，將現時實驗中浮現的上下文管理模式標準化

下圖展示一個循環：探索帶來新興
模式，驗證形成既定做法，應用帶來新挑戰，
而創新則讓我們回到探索。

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
- [不要建立多代理：上下文工程原則](https://cognition.ai/blog/dont-build-multi-agents) - Walden Yan 對上下文工程原則的見解
- [建構代理的實用指南](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - OpenAI 有關有效代理設計的指南
- [建構有效的代理](https://www.anthropic.com/engineering/building-effective-agents) - Anthropic 的代理開發方法

### 相關研究
- [大型語言模型的動態檢索增強](https://arxiv.org/abs/2310.01487) - 有關動態檢索方法的研究
- [迷失在中間：語言模型如何使用長上下文](https://arxiv.org/abs/2307.03172) - 有關上下文處理模式的重要研究
- [以 CLIP 潛在表示為條件的階層式文字條件圖像生成](https://arxiv.org/abs/2204.06125) - DALL-E 2 論文，探討上下文結構的見解
- [探索上下文在大型語言模型架構中的角色](https://aclanthology.org/2023.findings-emnlp.124/) - 有關上下文處理的近期研究
- [多代理協作：綜述](https://arxiv.org/abs/2304.03442) - 有關多代理系統及其挑戰的研究

### 其他資源
- [管理對話記錄和上下文視窗](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG：動態社群選擇](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Semantic Kernel 文件](https://github.com/microsoft/semantic-kernel)
- [Visual Studio Code 的 Microsoft Foundry 工具組](https://github.com/microsoft/foundry-dev-tools)

## 接下來 

**上一頁:** [Foundry 代理整合](../mcp-foundry-agent-integration/README.md) ·
**下一頁:** [MCP 自訂傳輸](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->