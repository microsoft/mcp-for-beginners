# MCP 生態系統中的上下文工程

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
可執行的上下文範例使用 Python **3.13.17** 及官方
`mcp` SDK **2.3.0**, 鎖定於 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**第 5 階段 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載
及雲端配置。請先完成 [模組 09](../../09-CaseStudy/README.md)
以及 [明確上下文課程](../mcp-root-contexts/README.md).
詞元化會將文字拆分成模型處理的單位；詞元不一定
與文字一一對應。

MCP 不會隱式保存對話或初始化協定工作階段。
在工具引數或資源 URI 中傳遞選定的上下文，並使用經授權、
由伺服器簽發的控制代碼管理跨呼叫的應用程式狀態。
[明確上下文課程](../mcp-root-contexts/README.md) 展示了替代方案
以取代已棄用的 Roots。操作記錄應輸出至 stderr 或
OpenTelemetry，而非使用已棄用的協定 Logging 功能。

## 概覽

上下文工程是 AI 領域中一個新興概念，探討如何在用戶端與 AI 服務互動的過程中，建構、傳遞及維護資訊。隨着模型上下文協定 (（MCP）) 生態系統不斷發展，了解如何有效管理上下文變得越來越重要。本模組會介紹上下文工程的概念，並探討其在 MCP 實作中的潛在應用。

## 學習目標

完成本模組後，你將能夠：

- 了解上下文工程這個新興概念，以及它在 MCP 應用程式中的潛在作用
- 辨識 MCP 協定設計所應對的上下文管理主要挑戰
- 探索透過更妥善的上下文處理來提升模型效能的技巧
- 考慮衡量及評估上下文成效的方法
- 將這些新興概念應用於 MCP 架構，改善 AI 體驗

## 上下文工程簡介

上下文工程是一個新興概念，着重刻意設計及管理用戶、應用程式與 AI 模型之間的資訊流。與提示工程等成熟領域不同，上下文工程仍由業界實踐者逐步界定，以解決在適當時間向 AI 模型提供適當資訊時遇到的獨特挑戰。

隨着大型語言模型 (（LLM）) 不斷演進，上下文的重要性也日益顯著。我們提供的上下文，其質素、相關性和結構會直接影響模型輸出。上下文工程探討這種關係，並致力制定有效管理上下文的原則。

> 「到了 2025 年，現有模型已非常智能。但即使是最聰明的人，如果不了解自己要做甚麼，也無法有效完成工作……『上下文工程』是提示工程的下一個層次，就是在動態系統中自動完成這件事。」——Cognition AI 的 Walden Yan

上下文工程可能涵蓋：

1. <strong>上下文選擇</strong>: 判斷哪些資訊與指定任務相關
2. <strong>上下文結構化</strong>: 整理資訊，以充分提升模型的理解能力
3. <strong>上下文傳遞</strong>: 最佳化向模型傳送資訊的方式與時機
4. <strong>上下文維護</strong>: 管理上下文狀態及其隨時間的演變
5. <strong>上下文評估</strong>: 衡量並提升上下文的成效

這些關注範疇與 MCP 生態系統尤其相關，因為 MCP 提供標準化方式，讓應用程式能向 LLM 提供上下文。


## 上下文歷程視角

將資訊在 MCP 系統中的流轉歷程追蹤一遍，是呈現上下文工程的一種方式：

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

1. <strong>用戶輸入</strong>: 用戶提供的原始資訊 (文字、圖片、文件)
2. <strong>上下文組合</strong>: 將用戶輸入與系統上下文、對話記錄及其他擷取的資訊結合
3. <strong>模型處理</strong>: AI 模型處理組合後的上下文
4. <strong>生成回應</strong>: 模型根據提供的上下文產生輸出
5. <strong>狀態管理</strong>: 系統根據互動更新其內部狀態

這個視角突顯了 AI 系統中上下文的動態特性，並引出一些重要問題：如何在每個階段妥善管理資訊？

## 上下文工程的新興原則

隨着上下文工程領域逐漸成形，業界實踐者開始歸納出一些初步原則。這些原則或有助於指引 MCP 實作上的選擇：

### 原則 1：分享相關且獲授權的上下文

在獲授權作出決策的各個元件之間，保持決策所需的證據一致。
不要只為避免資訊零散而分享完整歷史記錄、憑證
或私人文件。應選取相關證據、
保留其來源資訊，並確保每個接收方均具備相應權限。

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

在 MCP 應用程式中，應跨越獲授權的
邊界傳遞明確的證據集。一致性不能凌駕最小權限原則。

### 原則 2：認清行動本身包含隱含決策

模型採取的每項行動，都包含如何解讀上下文的隱含決策。當多個元件根據不同上下文採取行動時，這些隱含決策可能互相衝突，導致結果不一致。

這項原則對 MCP 應用程式有重要影響：
- 處理複雜任務時，優先採用線性處理，而非在上下文零散的情況下平行執行
- 確保每個決策點都能取得其獲授權讀取的相關資訊
- 保留先前的決策及來源識別碼，但不要轉發機密資料

### 原則 3：平衡上下文深度與上下文視窗限制

隨着對話和流程延長，上下文視窗最終會超出容量。有效的上下文工程會探索管理全面上下文與技術限制之間矛盾的方法。

目前正在探索的可行方法包括：
- 在減少詞元用量的同時保留必要資訊的上下文壓縮
- 根據目前需求的相關性，逐步載入上下文
- 摘要整理先前互動，同時保留重要決策和事實

## 上下文挑戰與 MCP 協定設計

模型上下文協定 (（MCP）) 的設計已考慮到上下文管理的獨特挑戰。了解這些挑戰，有助於解釋 MCP 協定設計的主要特點：


### 挑戰 1：上下文視窗限制
大多數 AI 模型的上下文視窗大小固定，限制了它們一次能處理的資訊量。

**MCP 設計的應對方式:** 
- 協定支援以結構化、資源為基礎的上下文，方便有效率地引用
- 資源可分頁並逐步載入

### 挑戰 2：判定相關性
難以判定應在上下文中納入哪些最相關的資訊。

**MCP 設計的應對方式:**
- 彈性的工具可按需要動態擷取資訊
- 結構化提示可實現一致的上下文整理方式

### 挑戰 3：上下文持續性
跨互動管理狀態，需要仔細追蹤上下文。

**MCP 設計的應對方式:**
- 不設隱式協定工作階段或對話歷史記錄
- 透過引數或經授權的控制代碼明確傳遞應用程式狀態
- 解析已儲存的控制代碼時，重新授權、設定到期時間及撤銷權限

### 挑戰 4：多模態上下文
不同類型的資料 (文字、圖片、結構化資料) 需要不同的處理方式。

**MCP 設計的應對方式:**
- 協定設計可容納各種內容類型
- 以標準化方式呈現多模態資訊

### 挑戰 5：安全與私隱
上下文通常包含必須受到保護的敏感資訊。

**MCP 設計的應對方式:**
- 清晰界定用戶端與伺服器的責任
- 提供本機處理選項，以盡量減少資料外洩

了解這些挑戰及 MCP 如何應對，有助為探索更進階的上下文工程技巧奠定基礎。

## 新興的上下文工程方法

隨着上下文工程領域不斷發展，若干有望實現的方案逐漸出現。這些方案反映目前的思路，尚非已確立的最佳實踐；隨着我們累積更多 MCP 實作經驗，它們很可能會繼續演變。

### 1. 單線程線性處理

有別於分散上下文的多智能體架構，一些實踐者發現，單線程線性處理能產生較一致的結果。這與維持統一上下文的原則一致。
下圖展示一項任務依序經過三個處理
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

線性處理讓每個步驟都能接收前一步的結果。它是否
比平行處理更可靠或有效率，取決於任務；
請使用相同的評估資料集比較兩種方法。

### 2. 上下文分塊與優先排序

將大型上下文拆分成易於管理的部分，並優先處理最重要的內容。

先執行可運作的 [上下文伺服器](../../../../05-AdvancedTopics/samples/advanced_server.py) 及
[用戶端](../../../../05-AdvancedTopics/samples/advanced_client.py)。伺服器會提供允許清單中的
目錄及文件資源範本；用戶端選取文件，並在工具呼叫之間
傳遞明確的控制代碼。此測試裝置並未實作分塊、排名或生成。

如要處理較大的語料庫，請先授權文件，再進行排名，將文件拆分成
有界限的區塊，根據查詢進行排名，並在
組合選定的上下文時保留來源識別碼。使用固定的評估資料集，衡量召回率及詞元用量。
這屬於應用程式的擷取邏輯，並非 MCP
功能。只分享相關且獲授權的上下文，不要分享所有可用的
文件。

在 `05-AdvancedTopics`中執行範例：

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

此測試裝置使用公開的本機文件；它不會查詢即時擷取
索引，也不會評估模型輸出。如要分別評估這些項目，請設定
供應者，並根據評估資料集比較結果。

檢查輸出中是否包含目錄項目 `security` 和 `weather`，接着是所選的天氣文件及初學者簡介。上下文控制代碼
指向伺服器所持有的狀態；它不是憑證，也不是協定工作階段。
如果用戶端無法匯入
，請啟用環境，並從 `mcp`模組設定
[重新執行。](../README.md#run-and-validate) 試試以下問題：如果問題與天氣有關，你應該選取哪份測試文件？是否應將整個目錄作為私人上下文傳送？選取

並只傳送相關且獲授權的資訊。目錄內容是
合成資料；選取它並不能證明即時擷取系統的質素。
`weather` 3. 漸進式載入上下文
按需要逐步載入上下文，而非一次過載入所有內容。

### 下圖中，應用程式會發出初始請求；伺服器使用最少量的上下文向模型提出請求，如有需要，便會加入更多上下文，然後

向用戶傳回最終回應。
漸進式載入上下文會從最少量的上下文開始，只在必要時才擴充。這樣可大幅減少簡單查詢的詞元用量，同時保留處理複雜問題的能力。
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

上下文壓縮着重以下方面：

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

提取重要事實和細節
- 保留關鍵上下文元素
- 提高詞元使用效率
- 這種方法對於在上下文視窗中維持長時間對話，或有效率地處理大型文件，尤其有用。一些實踐者正使用專門模型，專門用來壓縮上下文及摘要整理對話歷史記錄。
- 探索上下文工程時的考量事項
- 探索上下文工程這個新興領域時，使用 MCP 實作的過程中有若干事項值得留意。這些並非規定必須遵循的最佳實踐，而是一些探索方向，或可改善你的特定使用案例。

考慮你的上下文目標


## 在實作複雜的上下文管理方案之前，請清楚說明你想達成甚麼目標：

模型需要哪些具體資訊才能成功完成任務？

### 哪些資訊是必要的，哪些只是補充資料？

你的效能限制為何
- 延遲、詞元限制、成本
- 探索分層上下文方法
- 一些實踐者發現，按概念層次安排上下文會有良好效果： (核心層)?

### 模型始終需要的必要資訊

情境層
- <strong>與目前互動相關的上下文</strong>: 支援層
- <strong>可能有用的補充資訊</strong>: 備用層
- <strong>僅在需要時才存取的資訊</strong>: 探索擷取策略
- **上下文的成效往往取決於你如何擷取資訊：**: 嵌入是一種數值表示法，用於比較語義相似度。

### 使用語義搜尋和嵌入，尋找概念上相關的資訊

使用以關鍵詞為基礎的搜尋，尋找特定事實細節
結合多種擷取方法的混合方案

- 按類別、日期或來源篩選中繼資料，以縮小範圍
- 試驗上下文連貫性
- 上下文的結構與流程可能會影響模型的理解：
- 將相關資訊歸在一起

### 使用一致的格式及編排方式

適當時維持邏輯或時間順序
- 避免互相矛盾的資訊
- 權衡多智能體架構的利弊
- 多智能體架構在許多 AI 框架中相當流行，但會帶來不少上下文管理方面的挑戰：
- 上下文零散可能導致不同智能體作出不一致的決策

### 平行處理可能引發難以調解的衝突

智能體之間的通訊開銷可能抵銷效能提升
- 維持連貫性需要複雜的狀態管理
- 在許多情況下，相較於使用上下文零散的多個專門智能體，採用上下文管理完善的單一智能體方案，可能會產生更可靠的結果。
- 制定評估方法
- 為了持續改善上下文工程，請考慮如何衡量成效：

A

### ／B 測試不同的上下文結構

監察詞元用量及回應時間
- 追蹤用戶滿意度及任務完成率/分析上下文策略在何時及為何失效
- 這些考量事項都是上下文工程領域中正在積極探索的方向。隨着領域日趨成熟，更明確的模式和實踐方法很可能會逐漸出現。
- 衡量上下文成效：持續演進的框架
- 隨着上下文工程成為一個新興概念，實踐者開始探索如何衡量其成效。目前尚未有既定框架，但正在考慮各種指標，或可為未來工作提供指引。

潛在的衡量維度

## 1. 輸入效率考量

上下文與回應的比例

### 相對於回應長度，需要多少上下文？


#### 1. 輸入效率考量

- <strong>上下文與回應的比例</strong>: 相對於回應長度，需要多少上下文？
- **Token 使用率**: 提供的上下文 Token 中，有多少百分比會影響回應？
- <strong>上下文精簡</strong>: 我們可以多有效地壓縮原始資訊？

#### 2. 效能考量

- <strong>延遲影響</strong>: 上下文管理會如何影響回應時間？
- **Token 使用效益**: 我們是否有效地優化 Token 用量？
- <strong>檢索精確度</strong>: 檢索到的資訊有多相關？
- <strong>資源使用情況</strong>: 需要哪些運算資源？

#### 3. 品質考量

- <strong>回應相關性</strong>: 回應在多大程度上切合查詢？
- <strong>事實準確性</strong>: 上下文管理會否提升事實正確性？
- <strong>一致性</strong>: 對於類似查詢，回應是否一致？
- <strong>幻覺率</strong>: 更好的上下文會否減少模型幻覺？

#### 4. 使用者體驗考量

- <strong>追問率</strong>: 使用者有多常需要進一步澄清？
- <strong>任務完成度</strong>: 使用者能否成功達成目標？
- <strong>滿意度指標</strong>: 使用者如何評價其體驗？

### 探索性量度方法

在 MCP 實作中試驗上下文工程時，可考慮以下探索性方法：

1. <strong>基準比較</strong>: 在測試較複雜的方法之前，先以簡單的上下文方法建立基準

2. <strong>漸進式改動</strong>: 每次只更改上下文管理的一個方面，以便分辨其影響

3. <strong>以使用者為中心的評估</strong>: 結合量化指標與使用者的質性意見

4. <strong>失效分析</strong>: 檢視上下文策略失效的案例，以了解可改進之處

5. <strong>多維度評估</strong>: 考慮效率、品質與使用者體驗之間的取捨

這種實驗性、多面向的量度方法，符合上下文工程仍在發展中的特點。

## 結語

上下文工程是一個新興的探索領域，或會成為有效 MCP 應用的核心。只要仔細考慮資訊如何在系統中流動，便有可能打造更有效率、更準確，並能為使用者帶來更多價值的 AI 體驗。

本單元所述的技術與方法，只代表這個領域的初步探索，並非既定做法。隨着 AI 能力不斷演進，以及我們的認識日漸深入，上下文工程或會發展成為一門更明確的學科。目前而言，結合審慎量度的實驗似乎是最有效的方法。

## 未來可能的發展方向

上下文工程仍處於起步階段，但已有幾個值得期待的發展方向：

- 上下文工程原則或會對模型效能、效率、使用者體驗及可靠性產生重大影響
- 對許多使用情境而言，全面管理上下文的單執行緒方法或會勝過多代理架構
- 專用的上下文壓縮模型或會成為 AI 流程中的標準元件
- 上下文完整性與 Token 限制之間的矛盾，很可能會推動上下文處理方式的創新
- 隨着模型更擅長以類似人類的方式高效溝通，真正的多代理協作或會更可行
- MCP 實作或會逐步發展，將當前實驗中形成的上下文管理模式標準化

以下圖表展示一個循環：探索促成新興
模式，驗證形成既定做法，應用帶來新挑戰，
而創新則引領我們回到探索。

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
- [不要建構多代理系統：上下文工程原則](https://cognition.ai/blog/dont-build-multi-agents) - Walden Yan 對上下文工程原則的見解
- [建構代理的實用指南](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - OpenAI 有關有效代理設計的指南
- [建構有效的代理](https://www.anthropic.com/engineering/building-effective-agents) - Anthropic 的代理開發方法

### 相關研究
- [大型語言模型的動態檢索增強](https://arxiv.org/abs/2310.01487) - 有關動態檢索方法的研究
- [迷失於中間：語言模型如何運用長上下文](https://arxiv.org/abs/2307.03172) - 有關上下文處理模式的重要研究
- [以 CLIP 潛在表示為條件的階層式文字生成圖像](https://arxiv.org/abs/2204.06125) - DALL-E 2 論文，當中探討了上下文結構設計
- [探索上下文在大型語言模型架構中的作用](https://aclanthology.org/2023.findings-emnlp.124/) - 有關上下文處理的最新研究
- [多代理協作：綜述](https://arxiv.org/abs/2304.03442) - 有關多代理系統及其挑戰的研究

### 其他資源
- [管理對話歷史記錄及上下文視窗](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG：動態社群選擇](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Semantic Kernel 文件](https://github.com/microsoft/semantic-kernel)
- [Visual Studio Code 的 Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools)

## 接下來 

**上一頁:** [Foundry 代理整合](../mcp-foundry-agent-integration/README.md) ·
**下一頁:** [MCP 自訂傳輸](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->