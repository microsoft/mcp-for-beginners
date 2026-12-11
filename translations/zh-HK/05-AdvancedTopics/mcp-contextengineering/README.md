# MCP 生態系統中的上下文工程

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
可執行的上下文範例使用 Python **3.13.17** 及官方
`mcp` SDK **2.3.0**, 中固定的版本 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載
及雲端資源配置。請先完成 [Module 09](../../09-CaseStudy/README.md)
及 [明確上下文課程](../mcp-root-contexts/README.md).
Tokenization 會將文字拆分成模型處理的單位；token 並不總是
與字詞一一對應。

MCP 不會隱式保存對話或初始化協定工作階段。
在工具引數或資源 URI 中傳入選定的上下文，並使用經授權、由伺服器
簽發的控制代碼來保存跨呼叫的應用程式狀態。
[明確上下文課程](../mcp-root-contexts/README.md) 展示了替代方案
以取代已棄用的 Roots。操作記錄應寫入 stderr 或
OpenTelemetry，而非使用已棄用的協定 Logging 功能。

## 概覽

上下文工程是 AI 領域一個新興的概念，探討如何在用戶端與 AI 服務的互動過程中，組織、傳遞及維護資訊。隨着 Model Context Protocol (MCP) 生態系統不斷發展，了解如何有效管理上下文也變得愈來愈重要。本模組會介紹上下文工程的概念，並探討其在 MCP 實作中的潛在應用。

## 學習目標

完成本模組後，你將能夠：

- 了解上下文工程這個新興概念，以及它在 MCP 應用程式中的潛在角色
- 識別 MCP 協定設計所應對的上下文管理主要挑戰
- 探索透過更妥善處理上下文來提升模型效能的技巧
- 考慮衡量和評估上下文成效的方法
- 將這些新興概念應用於 MCP 架構，以改善 AI 體驗

## 上下文工程簡介

上下文工程是一個新興概念，着重刻意設計和管理用戶、應用程式與 AI 模型之間的資訊流。與提示工程等成熟領域不同，上下文工程仍在由業界人士逐步界定，他們正致力解決如何在適當時間向 AI 模型提供適當資訊的獨特挑戰。

大型語言模型 (LLM) 不斷演進，上下文的重要性也日益明顯。我們提供的上下文，其質素、相關性和結構會直接影響模型輸出。上下文工程探討這種關係，並致力制定有效管理上下文的原則。

> 「到了 2025 年，現有模型已非常智能。但即使是最聰明的人，如果不了解自己要做甚麼，也無法有效完成工作……『上下文工程』是提示工程的下一個層次，就是在動態系統中自動完成這件事。」— Walden Yan，Cognition AI

上下文工程可能涵蓋：

1. <strong>上下文選取</strong>: 判斷哪些資訊與特定任務相關
2. <strong>上下文編排</strong>: 整理資訊，以盡量提升模型的理解能力
3. <strong>上下文傳遞</strong>: 優化向模型傳送資訊的方式和時機
4. <strong>上下文維護</strong>: 管理上下文隨時間的狀態和演變
5. <strong>上下文評估</strong>: 衡量並提升上下文的成效

這些重點與 MCP 生態系統尤其相關，因為它提供標準化方式，讓應用程式向 LLM 提供上下文。


## 上下文歷程視角

理解上下文工程的一種方式，是追蹤資訊在 MCP 系統中的流轉歷程：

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
2. <strong>上下文組合</strong>: 將用戶輸入與系統上下文、對話歷史及其他檢索所得資訊結合
3. <strong>模型處理</strong>: AI 模型處理已組合的上下文
4. <strong>回應生成</strong>: 模型根據提供的上下文產生輸出
5. <strong>狀態管理</strong>: 系統根據互動更新其內部狀態

這個視角突顯了 AI 系統中上下文的動態特性，並引出一些重要問題：如何在每個階段妥善管理資訊？

## 上下文工程的新興原則

隨着上下文工程逐漸成形，業界人士開始提出一些初步原則。這些原則或有助於制定 MCP 實作方案：

### 原則 1：分享相關且經授權的上下文

在獲授權作出決策的各個元件之間，保持決策所需的證據一致
。不要只為避免資訊零散而分享完整歷史、憑證
或私人文件。選取相關證據、保留其來源資訊
，並執行每個接收方的權限限制。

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

在 MCP 應用程式中，於經授權的界線之間傳遞明確的證據組合
。一致性不能凌駕最小權限原則。

### 原則 2：認清行動包含隱含決策

模型採取的每個行動，都包含如何詮釋上下文的隱含決策。當多個元件根據不同上下文行動時，這些隱含決策可能互相衝突，導致結果不一致。

這項原則對 MCP 應用程式有重要影響：
- 複雜任務宜採用線性處理，避免在上下文零散的情況下平行執行
- 確保每個決策點都能取得其獲授權讀取的相關資訊
- 保留先前決策及來源識別碼，但不要轉發機密資料

### 原則 3：平衡上下文深度與視窗限制

對話和流程變得更長時，最終會超出上下文視窗的容量。有效的上下文工程會探索如何管理全面上下文與技術限制之間的矛盾。

目前正在探索的可能方法包括：
- 壓縮上下文，在減少 token 用量的同時保留必要資訊
- 根據目前需求的相關性逐步載入上下文
- 摘要整理先前互動，同時保留重要決策和事實

## 上下文挑戰與 MCP 協定設計

Model Context Protocol (MCP) 的設計考慮到上下文管理的獨特挑戰。了解這些挑戰，有助解釋 MCP 協定設計的主要部分：


### 挑戰 1：上下文視窗限制
大部分 AI 模型的上下文視窗大小固定，限制了它們一次能處理的資訊量。

**MCP 設計回應:** 
- 協定支援以結構化、以資源為本的方式提供上下文，方便引用
- 資源可分頁並逐步載入

### 挑戰 2：判斷相關性
難以判斷哪些資訊最適合納入上下文。

**MCP 設計回應:**
- 靈活的工具可按需要動態檢索資訊
- 結構化提示可讓上下文保持一致的編排方式

### 挑戰 3：上下文持續性
跨互動管理狀態，需要仔細追蹤上下文。

**MCP 設計回應:**
- 沒有隱式協定工作階段或對話歷史
- 透過引數或經授權的控制代碼傳遞明確的應用程式狀態
- 解析已儲存的控制代碼時，重新授權、設定到期時間並支援撤銷

### 挑戰 4：多模態上下文
不同類型的資料 (文字、圖片、結構化資料) 需要不同的處理方式。

**MCP 設計回應:**
- 協定設計可容納多種內容類型
- 以標準化方式呈現多模態資訊

### 挑戰 5：安全與私隱
上下文往往包含必須受到保護的敏感資訊。

**MCP 設計回應:**
- 清楚界定用戶端與伺服器各自的責任
- 提供本機處理選項，以盡量減少資料暴露

了解這些挑戰及 MCP 如何應對，有助奠定基礎，進一步探索更進階的上下文工程技巧。

## 新興的上下文工程方法

隨着上下文工程領域逐步發展，幾種具潛力的方法開始湧現。這些方法反映目前的思路，並非已確立的最佳做法；隨着我們累積更多 MCP 實作經驗，它們很可能會繼續演變。

### 1. 單線程線性處理

有別於分散上下文的多智能體架構，有些業界人士發現，單線程線性處理能產生較一致的結果。這與維持統一上下文的原則一致。
以下圖示展示一項任務依次經過三個處理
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
比平行處理更可靠或有效率，取決於任務；請使用相同的評估資料集
比較兩種方法。

### 2. 上下文分塊與優先排序

將大型上下文拆分成易於管理的部分，並優先處理最重要的資訊。

先執行可運作的 [上下文伺服器](../../../../05-AdvancedTopics/samples/advanced_server.py) 和
[用戶端](../../../../05-AdvancedTopics/samples/advanced_client.py)。伺服器提供允許清單中的
目錄和文件資源範本；用戶端選取文件，並在工具呼叫之間
傳遞明確的控制代碼。此測試裝置並未實作分塊、排序或生成。

如要處理更大的語料庫，請先取得文件授權，再進行排序，將文件拆分成
有限大小的區塊，按查詢排序，並在組合所選上下文時保留來源識別碼。
使用固定的評估資料集衡量召回率和 token 用量。這屬於應用程式的檢索邏輯，
並非 MCP 功能。只分享相關且經授權的上下文，切勿分享所有可用
文件。
。

從 `05-AdvancedTopics`開始，執行範例：

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

此測試裝置使用本機公開文件；它不會查詢即時檢索
索引，也不會評估模型輸出。如要分別評估這些項目，請設定
供應商，並使用評估資料集比較結果。

檢查輸出中的目錄項目 `security` 和 `weather`，然後確認是否有
所選的天氣文件和初學者簡介。上下文控制代碼
指向伺服器持有的狀態；它不是憑證，也不是協定工作階段。
如果用戶端無法匯入 `mcp`，請從
[模組設定](../README.md#run-and-validate) 啟用環境，然後重新執行。

試試回答以下問題：如果問題與天氣有關，你應該選取哪個測試裝置？你是否應該
將整個目錄作為私人上下文傳送？只選取並傳送
`weather` 相關且經授權的資訊。目錄內容是
合成的；選取它並不能證明即時檢索系統的質素。

### 3. 漸進式載入上下文

按需要逐步載入上下文，而非一次過全部載入。
以下圖示中，應用程式先傳送初始請求，伺服器再使用最少量上下文
向模型提出請求；如有需要，便會加入更多上下文，然後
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

漸進式載入上下文會先使用最少量的上下文，只在必要時才逐步增加。這能大幅減少簡單查詢的 token 用量，同時仍可處理複雜問題。

### 4. 上下文壓縮與摘要

在保留必要資訊的同時縮減上下文大小。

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

上下文壓縮着重：
- 移除重複資訊
- 摘要整理冗長內容
- 擷取重要事實和細節
- 保留關鍵上下文元素
- 提升 token 使用效率

這種方法特別適合在上下文視窗內維持長對話，或有效處理大型文件。有些業界人士正使用專門模型來壓縮上下文和摘要整理對話歷史。


## 探索上下文工程時的考量

探索上下文工程這個新興領域時，在使用 MCP 實作時有幾點值得留意。以下並非規定性的最佳做法，而是值得探索、或許能改善特定應用情境的方向。

### 考慮你的上下文目標

在實作複雜的上下文管理方案前，先清楚說明你希望達成甚麼目標：
- 模型需要哪些具體資訊才能成功完成任務？
- 哪些資訊是必要的，哪些只是補充？
- 你的效能限制是甚麼 (延遲、token 限額、成本)?

### 探索分層上下文方法

有些業界人士發現，按概念分層編排上下文能有效運作：
- <strong>核心層</strong>: 模型時刻都需要的必要資訊
- <strong>情境層</strong>: 與目前互動相關的上下文
- <strong>輔助層</strong>: 可能有幫助的額外資訊
- <strong>後備層</strong>: 只在需要時才存取的資訊

### 研究檢索策略

上下文的成效往往取決於你如何檢索資訊：
Embedding 是一種用於比較語義相似度的數值表示方式。

- 使用語義搜尋和 embedding 尋找概念上相關的資訊
- 使用關鍵字搜尋查找特定事實細節
- 結合多種檢索方法的混合方案
- 按類別、日期或來源使用中繼資料篩選，以縮窄範圍

### 試驗上下文連貫性

上下文的結構和流向可能會影響模型的理解：
- 將相關資訊歸在一起
- 使用一致的格式和編排方式
- 適當時維持邏輯或時間順序
- 避免出現互相矛盾的資訊

### 衡量多智能體架構的取捨

多智能體架構雖然在許多 AI 框架中十分流行，但在上下文管理方面也帶來不少挑戰：
- 上下文零散可能導致不同智能體作出不一致的決定
- 平行處理可能引發難以協調的衝突
- 智能體之間的通訊開銷可能抵銷效能提升
- 需要複雜的狀態管理才能維持連貫性

在許多情況下，妥善管理全面上下文的單智能體方案，可能比多個上下文零散的專門智能體更可靠。

### 制定評估方法

如要隨時間改善上下文工程，請考慮如何衡量成效：
- A/／B 測試不同的上下文結構
- 監察 token 用量和回應時間
- 追蹤用戶滿意度和任務完成率
- 分析上下文策略在何時及為何失效

這些考量是上下文工程領域正在積極探索的方向。隨着這個領域日漸成熟，更明確的模式和實踐方法很可能會逐步形成。

## 衡量上下文成效：持續演變的框架

隨着上下文工程成為一個新興概念，業界人士開始探討如何衡量其成效。目前尚未有既定框架，但正在考慮各種指標，或有助指引未來的工作。

### 可能的衡量維度


#### 1. 輸入效率考量

- <strong>上下文與回應比例</strong>: 相對於回應的長度，需要多少上下文？
- **Token 使用率**: 提供的上下文 Token 中，有多少百分比會影響回應？
- <strong>上下文精簡</strong>: 我們可以多有效地壓縮原始資訊？

#### 2. 效能考量

- <strong>延遲影響</strong>: 上下文管理會如何影響回應時間？
- **Token 效益**: 我們是否有效地優化 Token 用量？
- <strong>檢索精確度</strong>: 檢索到的資訊有多相關？
- <strong>資源使用率</strong>: 需要哪些運算資源？

#### 3. 品質考量

- <strong>回應相關性</strong>: 回應在多大程度上切合查詢？
- <strong>事實準確度</strong>: 上下文管理能否提高事實正確性？
- <strong>一致性</strong>: 對類似查詢的回應是否一致？
- <strong>幻覺率</strong>: 改善上下文能否減少模型幻覺？

#### 4. 使用者體驗考量

- <strong>追問率</strong>: 使用者有多常需要進一步澄清？
- <strong>任務完成度</strong>: 使用者能否成功達成目標？
- <strong>滿意度指標</strong>: 使用者如何評價其體驗？

### 探索性的測量方法

在 MCP 實作中試驗上下文工程時，可考慮以下探索性方法：

1. <strong>基準比較</strong>: 測試更複雜的方法前，先以簡單的上下文方法建立基準

2. <strong>逐步調整</strong>: 每次只改動上下文管理的一個方面，以便分辨其影響

3. <strong>以使用者為中心的評估</strong>: 結合量化指標與使用者的質化意見

4. <strong>失效分析</strong>: 檢視上下文策略失效的情況，了解可能的改進方向

5. <strong>多維度評估</strong>: 考慮效率、品質和使用者體驗之間的取捨

這種實驗性、多方面的測量方法，與上下文工程仍在發展中的特性相符。

## 總結

上下文工程是一個新興的探索領域，未來可能成為有效 MCP 應用的核心。仔細考慮資訊如何在系統中流動，或許能創造出更有效率、更準確，並為使用者帶來更大價值的 AI 體驗。

本單元所述的技術和方法，代表這個領域的初步探索，並非成熟的實踐。隨着 AI 能力演進、我們的理解日漸深入，上下文工程或會發展成更明確的學科。目前，結合審慎測量進行實驗，似乎是最有效的方法。

## 未來可能的發展方向

上下文工程仍處於發展初期，但已有幾個值得期待的發展方向：

- 上下文工程原則可能會顯著影響模型效能、效率、使用者體驗和可靠性
- 對許多應用情境而言，採用全面上下文管理的單線程方法，可能勝過多代理架構
- 專門的上下文壓縮模型可能會成為 AI 流程中的標準元件
- 上下文完整性與 Token 限制之間的矛盾，可能會推動上下文處理方式創新
- 隨着模型更擅長高效、近似人類的溝通，真正的多代理協作可能會更切實可行
- MCP 實作可能會逐漸標準化在目前實驗中形成的上下文管理模式

下圖展示一個循環：探索帶來新興
模式，驗證使其成為成熟實踐，應用帶來新挑戰，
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
- [MCP 說明文件](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - MCP 伺服器的視覺化測試工具

### 上下文工程文章
- [別建立多代理：上下文工程原則](https://cognition.ai/blog/dont-build-multi-agents) - Walden Yan 對上下文工程原則的見解
- [建構代理的實用指南](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - OpenAI 有關有效代理設計的指南
- [建構有效的代理](https://www.anthropic.com/engineering/building-effective-agents) - Anthropic 的代理開發方法

### 相關研究
- [大型語言模型的動態檢索增強](https://arxiv.org/abs/2310.01487) - 動態檢索方法的相關研究
- [迷失在中間：語言模型如何使用長上下文](https://arxiv.org/abs/2307.03172) - 有關上下文處理模式的重要研究
- [以 CLIP 潛在表示為條件的階層式文字圖像生成](https://arxiv.org/abs/2204.06125) - DALL-E 2 論文，當中探討了上下文結構
- [探索上下文在大型語言模型架構中的角色](https://aclanthology.org/2023.findings-emnlp.124/) - 有關上下文處理的近期研究
- [多代理協作：綜述](https://arxiv.org/abs/2304.03442) - 多代理系統及其挑戰的相關研究

### 其他資源
- [管理對話記錄和上下文視窗](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG：動態社群選擇](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Semantic Kernel 說明文件](https://github.com/microsoft/semantic-kernel)
- [Microsoft Foundry Toolkit for Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## 接下來 

**上一頁:** [Foundry 代理整合](../mcp-foundry-agent-integration/README.md) ·
**下一頁:** [MCP 自訂傳輸](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->