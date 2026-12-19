# MCP 生態系統中的脈絡工程

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
可執行的脈絡範例使用 Python **3.13.17** 及官方
`mcp` SDK **2.3.0**, 固定於 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載
及雲端資源配置。請先完成 [Module 09](../../09-CaseStudy/README.md)
及 [明確脈絡課程](../mcp-root-contexts/README.md).
分詞會將文字拆分成模型處理的單位；詞元不一定
與詞語一一對應。

MCP 不會隱式保存對話或初始化協定工作階段。
在工具引數或資源 URI 中傳遞選定的脈絡，並使用經授權且由
伺服器產生的控制代碼管理跨呼叫的應用程式狀態。
[明確脈絡課程](../mcp-root-contexts/README.md) 展示了替代方案
以取代已棄用的 Roots。操作記錄應寫入 stderr 或
OpenTelemetry，而非使用已棄用的協定 Logging 功能。

## 概覽

脈絡工程是 AI 領域中一個新興概念，探討如何在用戶與 AI 服務互動的過程中，組織、提供及維護資訊。隨着 Model Context Protocol (（MCP）) 生態系統不斷演變，了解如何有效管理脈絡變得愈發重要。本單元將介紹脈絡工程的概念，並探討其在 MCP 實作中的潛在應用。

## 學習目標

完成本單元後，你將能夠：

- 了解脈絡工程這個新興概念及其在 MCP 應用中的潛在作用
- 識別 MCP 協定設計所應對的脈絡管理主要挑戰
- 探討透過更妥善處理脈絡來提升模型效能的技術
- 思考衡量及評估脈絡成效的方法
- 將這些新興概念應用於 MCP 架構，改善 AI 體驗

## 脈絡工程簡介

脈絡工程是一個新興概念，着重於刻意設計及管理用戶、應用程式與 AI 模型之間的資訊流。與提示工程等成熟領域不同，脈絡工程仍由業界人士不斷界定，以應對在恰當時機向 AI 模型提供適當資訊所帶來的獨特挑戰。

隨着大型語言模型 (（LLM）) 不斷演進，脈絡的重要性也愈發明顯。我們提供的脈絡，其品質、相關性及結構會直接影響模型的輸出。脈絡工程探討這種關係，並致力制定有效管理脈絡的原則。

> 「到了 2025 年，現有的模型已非常聰明。但即使是最聰明的人，如果不了解自己要做甚麼，也無法有效完成工作……『脈絡工程』是提示工程的下一個階段，旨在動態系統中自動完成這些工作。」——Cognition AI 的 Walden Yan

脈絡工程可能涵蓋：

1. <strong>脈絡選擇</strong>: 判斷哪些資訊與指定任務相關
2. <strong>脈絡組織</strong>: 整理資訊，盡量提升模型的理解能力
3. <strong>脈絡傳遞</strong>: 優化向模型傳送資訊的方式及時機
4. <strong>脈絡維護</strong>: 管理脈絡隨時間變化的狀態
5. <strong>脈絡評估</strong>: 衡量並提升脈絡的成效

這些重點與 MCP 生態系統尤為相關，因為 MCP 為應用程式向 LLM 提供脈絡提供了標準化方式。


## 脈絡旅程視角

呈現脈絡工程的一種方式，是追蹤資訊在 MCP 系統中流轉的過程：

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

### 脈絡旅程的主要階段：

1. <strong>用戶輸入</strong>: 來自用戶的原始資訊 (文字、圖像、文件)
2. <strong>脈絡組合</strong>: 將用戶輸入與系統脈絡、對話記錄及其他檢索到的資訊結合
3. <strong>模型處理</strong>: AI 模型處理組合後的脈絡
4. <strong>回應生成</strong>: 模型根據所提供的脈絡產生輸出
5. <strong>狀態管理</strong>: 系統根據互動更新其內部狀態

這個視角突顯了 AI 系統中脈絡的動態特性，並引出一些重要問題：如何在各個階段妥善管理資訊？

## 脈絡工程的新興原則

隨着脈絡工程逐漸成形，業界人士開始提出一些初步原則。這些原則或有助於指引 MCP 實作的選擇：

### 原則 1：分享相關且獲授權的脈絡

在獲授權作出決定的各個元件之間，保持所需證據一致
以作出該決定。不要只為避免資訊分散而分享完整記錄、憑證，
或私人文件。應選取相關證據、
保留其來源資訊，並確保每位接收者均具備相應權限。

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
界線之間傳遞明確的證據集合。一致性不能凌駕最小權限原則。

### 原則 2：認清行動本身包含隱含決策

模型採取的每個行動，都包含了如何解讀脈絡的隱含決策。如果多個元件根據不同脈絡採取行動，這些隱含決策可能互相衝突，導致結果不一致。

這項原則對 MCP 應用程式有重要影響：
- 處理複雜任務時，優先採用線性處理，而非在脈絡分散的情況下平行執行
- 確保每個決策點都能取得其獲授權讀取的相關資訊
- 保留先前的決策和來源識別碼，但不要轉發機密

### 原則 3：在脈絡深度與視窗限制之間取得平衡

隨着對話和流程變長，脈絡視窗最終會超出容量。有效的脈絡工程會探討如何管理全面脈絡與技術限制之間的矛盾。

目前正在探索的可行方法包括：
- 壓縮脈絡，在減少詞元用量的同時保留必要資訊
- 根據當前需求的相關程度，逐步載入脈絡
- 摘要整理先前互動，同時保留重要決策和事實

## 脈絡挑戰與 MCP 協定設計

Model Context Protocol (（MCP）) 的設計考慮到脈絡管理的獨特挑戰。了解這些挑戰有助解釋 MCP 協定設計的主要部分：


### 挑戰 1：脈絡視窗限制
大多數 AI 模型的脈絡視窗大小固定，限制了它們一次可處理的資訊量。

**MCP 設計的應對方式:** 
- 協定支援以結構化、資源為本的方式提供脈絡，方便高效引用
- 資源可分頁並逐步載入

### 挑戰 2：判斷相關性
要判斷哪些資訊最值得納入脈絡並不容易。

**MCP 設計的應對方式:**
- 靈活的工具可按需要動態檢索資訊
- 結構化提示可讓脈絡組織方式保持一致

### 挑戰 3：脈絡持續性
要在多次互動之間管理狀態，需要仔細追蹤脈絡。

**MCP 設計的應對方式:**
- 沒有隱式協定工作階段或對話記錄
- 透過引數或獲授權的控制代碼明確傳遞應用程式狀態
- 解析已儲存的控制代碼時，重新授權、設定到期時間並支援撤銷

### 挑戰 4：多模態脈絡
不同類型的資料 (文字、圖像、結構化資料) 需要不同的處理方式。

**MCP 設計的應對方式:**
- 協定設計可容納各種內容類型
- 以標準化方式呈現多模態資訊

### 挑戰 5：安全與私隱
脈絡通常包含必須受到保護的敏感資訊。

**MCP 設計的應對方式:**
- 清楚界定用戶端與伺服器的責任
- 提供本機處理選項，以盡量減少資料暴露

了解這些挑戰及 MCP 的應對方式，有助為探索更進階的脈絡工程技術奠定基礎。

## 新興脈絡工程方法

隨着脈絡工程逐步發展，幾種有望奏效的方法開始湧現。這些方法反映的是目前的思路，而非已確立的最佳實踐；隨着我們累積更多 MCP 實作經驗，它們很可能會繼續演變。

### 1. 單線程線性處理

有些業界人士發現，與分散脈絡的多代理架構相比，單線程線性處理能產生較一致的結果。這與保持脈絡統一的原則一致。
以下圖表展示一項任務依次經過三個處理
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

線性處理讓每個步驟都能接收前一個步驟的結果。至於它
是否比平行處理更可靠或有效率，取決於任務；
請使用相同的評估集比較兩種方法。

### 2. 脈絡分塊與優先排序

將大型脈絡拆分成易於管理的部分，並優先處理最重要的內容。

先執行可運作的 [脈絡伺服器](../../../../05-AdvancedTopics/samples/advanced_server.py) 及
[用戶端](../../../../05-AdvancedTopics/samples/advanced_client.py)。伺服器會提供允許清單中的
目錄和文件資源範本；用戶端選取文件，並在工具呼叫之間
傳遞明確的控制代碼。此範例並未實作分塊、排序或生成。

對於較大的語料庫，應先授權文件，再進行排序、拆分成
有大小限制的區塊，並按查詢排序；組合所選脈絡時，
應保留來源識別碼。使用固定的評估集衡量召回率及詞元用量。
這屬於應用程式檢索邏輯，而非 MCP
功能。只分享相關且獲授權的脈絡，而非所有可用的
文件。

從 `05-AdvancedTopics`開始，執行範例：

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

此範例使用公開的本機文件；不會查詢即時檢索
索引，也不會評估模型輸出。若要分別評估這些項目，請設定
服務提供者，並以評估資料集比較結果。

檢查輸出是否包含目錄項目 `security` 及 `weather`，然後是
所選的天氣文件和初學者簡介。脈絡控制代碼
指向伺服器持有的狀態；它不是憑證或協定工作階段。
如果用戶端無法匯入 `mcp`，請從
[模組設定](../README.md#run-and-validate) 啟動環境並重新執行。

試着檢查一下：如果問題與天氣有關，你應選取哪個範例項目？
是否應將整個目錄作為私人脈絡傳送？請選取
`weather` 並只傳送相關且獲授權的資訊。該目錄是
合成資料；選取它並不能證明即時檢索系統的品質。

### 3. 漸進式脈絡載入

按需要逐步載入脈絡，而非一次載入全部內容。
在下圖中，應用程式先傳送初始請求，伺服器以最少脈絡
向模型提問，並在有需要時加入脈絡，然後
向用戶返回最終回應。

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

漸進式脈絡載入會先使用最少脈絡，只在必要時才擴充。這樣可大幅減少簡單查詢的詞元用量，同時保留處理複雜問題的能力。

### 4. 脈絡壓縮與摘要

在保留必要資訊的同時縮減脈絡。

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

脈絡壓縮着重於：
- 移除重複資訊
- 摘要整理冗長內容
- 提取關鍵事實和細節
- 保留關鍵脈絡元素
- 提高詞元使用效率

這種方法對於在脈絡視窗內維持長時間對話，或高效處理大型文件，尤其有用。有些業界人士會使用專門模型來壓縮脈絡及摘要整理對話記錄。


## 探索脈絡工程時的考量

在探索脈絡工程這個新興領域時，使用 MCP 實作時有幾點值得留意。這些並非規定必須遵循的最佳實踐，而是一些值得探索的方向，或能改善你的特定應用情境。

### 考慮你的脈絡目標

在實作複雜的脈絡管理方案前，請清楚說明你希望達成甚麼目標：
- 模型需要哪些具體資訊才能成功完成任務？
- 哪些資訊不可或缺，哪些只是補充？
- 你的效能限制是甚麼？ (延遲、詞元限制、成本)?

### 探索分層脈絡方法

有些業界人士發現，按概念層次組織脈絡能帶來良好成效：
- <strong>核心層</strong>: 模型始終需要的必要資訊
- <strong>情境層</strong>: 與目前互動相關的脈絡
- <strong>支援層</strong>: 可能有用的補充資訊
- <strong>後備層</strong>: 只在需要時才存取的資訊

### 研究檢索策略

脈絡的成效往往取決於你如何檢索資訊：
嵌入向量是一種用於比較語義相似度的數值表示。

- 使用語義搜尋和嵌入向量尋找概念上相關的資訊
- 使用關鍵詞搜尋查找特定事實細節
- 結合多種檢索方法的混合方式
- 按類別、日期或來源使用中繼資料篩選，以縮小範圍

### 嘗試提升脈絡連貫性

脈絡的結構與流動方式可能會影響模型的理解：
- 將相關資訊放在一起
- 採用一致的格式和組織方式
- 在適當情況下保持邏輯或時間順序
- 避免出現互相矛盾的資訊

### 權衡多代理架構的利弊

雖然多代理架構在許多 AI 框架中相當普遍，但在脈絡管理方面也帶來重大挑戰：
- 脈絡分散可能導致各代理作出不一致的決策
- 平行處理可能引發難以調和的衝突
- 代理之間的通訊開銷可能抵銷效能提升
- 需要複雜的狀態管理才能維持連貫性

在許多情況下，妥善管理全面脈絡的單代理方法，可能比使用多個脈絡分散的專門代理產生更可靠的結果。

### 制定評估方法

若要持續改善脈絡工程，請考慮如何衡量成效：
- A/／B 測試不同的脈絡結構
- 監察詞元用量和回應時間
- 追蹤用戶滿意度及任務完成率
- 分析脈絡策略在何時及為何失效

這些考量是脈絡工程領域中持續探索的方向。隨着領域日漸成熟，更明確的模式和實踐很可能會逐步形成。

## 衡量脈絡成效：持續演進的框架

隨着脈絡工程逐漸成為一個概念，業界人士開始探討如何衡量其成效。目前尚未有既定框架，但已有各種指標正在研究中，或可為未來工作提供指引。

### 可能的衡量面向


#### 1. 輸入效率考量

- <strong>脈絡與回應比例</strong>: 相對於回應大小，需要多少脈絡？
- **Token 使用量**: 所提供的上下文 Token 中，有多少百分比會影響回應？
- <strong>上下文縮減</strong>: 我們可以多有效地壓縮原始資訊？

#### 2. 效能考量

- <strong>延遲影響</strong>: 上下文管理如何影響回應時間？
- **Token 經濟效益**: 我們是否有效地最佳化 Token 使用量？
- <strong>檢索精確度</strong>: 檢索到的資訊有多相關？
- <strong>資源使用量</strong>: 需要哪些運算資源？

#### 3. 品質考量

- <strong>回應相關性</strong>: 回應在多大程度上切合查詢？
- <strong>事實準確度</strong>: 上下文管理能否提升事實正確性？
- <strong>一致性</strong>: 對於類似查詢，回應是否一致？
- <strong>幻覺率</strong>: 更好的上下文能否減少模型產生幻覺？

#### 4. 使用者體驗考量

- <strong>跟進率</strong>: 使用者多常需要進一步澄清？
- <strong>任務完成情況</strong>: 使用者能否成功達成目標？
- <strong>滿意度指標</strong>: 使用者如何評價其體驗？

### 測量的探索性方法

在 MCP 實作中試驗上下文工程時，可考慮以下探索性方法：

1. <strong>基準比較</strong>: 先以簡單的上下文方法建立基準，再測試較精密的方法

2. <strong>漸進式調整</strong>: 每次只更改上下文管理的一個方面，以分辨其影響

3. <strong>以使用者為中心的評估</strong>: 結合量化指標與使用者的質性回饋

4. <strong>失敗分析</strong>: 檢視上下文策略未能奏效的情況，了解可能的改進方向

5. <strong>多維度評估</strong>: 考慮效率、品質與使用者體驗之間的取捨

這種實驗性、多面向的測量方法，符合上下文工程仍在發展中的現況。

## 結語

上下文工程是一個新興的探索領域，或會成為有效 MCP 應用的核心。只要審慎考慮資訊如何在系統中流動，便有機會打造更有效率、更準確，並能為使用者帶來更大價值的 AI 體驗。

本模組所述的技巧與方法，代表這個領域的初步探索，並非既定做法。隨着 AI 能力演進及我們加深理解，上下文工程或會發展成一門更明確的學科。目前而言，結合審慎測量進行實驗，似乎是最有效的方法。

## 未來可能的發展方向

上下文工程仍處於起步階段，但已有幾個值得期待的發展方向：

- 上下文工程原則可能會對模型效能、效率、使用者體驗及可靠性產生重大影響
- 在許多使用情境中，具備全面上下文管理的單執行緒方法，可能勝過多代理架構
- 專門的上下文壓縮模型可能會成為 AI 流程中的標準元件
- 上下文完整性與 Token 限制之間的矛盾，很可能會推動上下文處理方式創新
- 隨着模型更能有效地進行類似人類的溝通，真正的多代理協作或會變得更可行
- MCP 實作可能會逐步標準化在當前實驗中形成的上下文管理模式

下圖說明一個循環：探索帶來新興
模式，驗證帶來既定做法，應用帶來新挑戰，
而創新則回到探索。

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
- [不要建構多代理：上下文工程原則](https://cognition.ai/blog/dont-build-multi-agents) - Walden Yan 對上下文工程原則的見解
- [建構代理的實用指南](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - OpenAI 關於有效代理設計的指南
- [建構有效的代理](https://www.anthropic.com/engineering/building-effective-agents) - Anthropic 的代理開發方法

### 相關研究
- [大型語言模型的動態檢索增強](https://arxiv.org/abs/2310.01487) - 動態檢索方法的研究
- [迷失在中間：語言模型如何使用長上下文](https://arxiv.org/abs/2307.03172) - 關於上下文處理模式的重要研究
- [以 CLIP 潛在表示為條件的階層式文字生成圖像](https://arxiv.org/abs/2204.06125) - DALL-E 2 論文，探討上下文結構安排的見解
- [探索上下文在大型語言模型架構中的角色](https://aclanthology.org/2023.findings-emnlp.124/) - 關於上下文處理的最新研究
- [多代理協作：綜述](https://arxiv.org/abs/2304.03442) - 多代理系統及其挑戰的研究

### 其他資源
- [管理對話記錄與上下文視窗](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG：動態社群選擇](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Semantic Kernel 文件](https://github.com/microsoft/semantic-kernel)
- [適用於 Visual Studio Code 的 Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools)

## 接下來 

**上一頁:** [Foundry 代理整合](../mcp-foundry-agent-integration/README.md) ·
**下一頁:** [MCP 自訂傳輸](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->