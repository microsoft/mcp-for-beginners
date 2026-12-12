# 模型上下文協定簡介 (MCP)

[![選看影片：模型上下文協定簡介](../../../translated_images/zh-TW/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

影片為選看；本書面課程包含您需要的資訊。
影片有英文自動字幕，但其準確性尚未
經過驗證。影片內容可能描述較早期的協定版本。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

AI 助理可能需要查閱文件或計算結果，才能
回答問題。應用程式如何連接這些功能，而不必
為每項功能各自建置不同的整合？MCP 提供一種共用方式，讓
應用程式與提供這些功能的軟體互相通訊。

**預估時間:** 概念約需 20–40 分鐘，不含設定時間。閱讀
本課程或完成思考練習不需要安裝軟體、帳戶、API 金鑰或程式設計經驗。
熟悉 AI 助理會有所幫助，但並非必要。最後的選擇性本機實作還需
額外 45–90 分鐘，不含套件下載時間。
（時間）

## 學習目標

完成本課程後，您將能夠：

- 說明 MCP 連接的對象，以及共用協定的好處。
- 在簡單的互動中辨識主機、用戶端、伺服器和模型。
- 區分工具、資源和提示。
- 說明權限和使用者核准在工具要求中的作用。

## 什麼是模型上下文協定？

「 **模型上下文協定 (MCP)** 」是一種 <strong>開放協定</strong> ，AI
應用程式可透過它連接資料和操作項目。「 <strong>協定</strong> 」
是用來交換訊息的一組規則。「 **大型語言模型 (LLM)** 」是經過訓練的模型，
能理解並產生語言。「 <strong>工具</strong> 」是應用程式可以要求執行的操作，
例如搜尋或計算。「MCP <strong>伺服器</strong> 」是提供工具或資料的程式。「MCP
用戶端 **」是應用程式的一部分，負責** 向伺服器傳送要求。「應用程式介面
」 (API) 」是
軟體向另一個元件要求其功能的一種方式。LLM 可以
建議採取某項行動，但是否採取行動以及要分享哪些
結果給模型，則由應用程式決定。

---

## 共用協定的重要性

隨著 AI 應用程式日益普及，共用協定能讓整合更容易
建置、變更和重複使用。MCP 的助益包括：

- 為應用程式用戶端和伺服器提供通用介面
- 減少脆弱、一次性的客製化解決方案
- 讓相容的伺服器能在不同的主機應用程式間重複使用

關注
[MCP 官方儲存庫](https://github.com/modelcontextprotocol/modelcontextprotocol)
以掌握協定變更和治理資訊。開放協定並不代表
每種實作都支援相同的版本或選用功能。

## MCP 如何減少重複的整合工作

沒有共用協定時，應用程式可能需要為每種工具或資料來源
各自建立整合。MCP 以通用訊息取代部分重複工作。每個伺服器
仍需要與其提供的服務進行整合，相容性和維護工作也依然重要。
（相容性和維護仍然重要。）

### 共用協定的優點

| 優點 | 說明 |
| --- | --- |
| 相容性 | 不同應用程式之間的通用通訊方式 |
| 一致性 | 通用訊息格式 |
| 重複使用 | 伺服器可供有權使用的主機共用 |
| 開發速度 | 共用程式庫可減少重複的整合工作 |

---

## MCP 架構

MCP 採用 **用戶端－伺服器模型**, 其中：

- **MCP 主機** 是程式碼編輯器或助理等應用程式，負責協調
  模型存取、使用者互動和權限。主機可以使用本機模型
  或遠端模型供應商的模型。
- **MCP 用戶端** 是主機內的協定元件，負責向
  MCP 伺服器傳送要求。
- **MCP 伺服器** 提供工具、資源、提示和其他協定功能。

### 伺服器可提供的功能

- <strong>資源</strong> – 用戶端可讀取的資料，例如文件。
- <strong>提示</strong> – 可重複使用的訊息範本，協助使用者或應用程式
  引導模型。
- <strong>工具</strong> – 用戶端可要求執行的操作，例如搜尋或計算。

以下選用的協定細節並非完成練習所必需：

- <strong>額外輸入</strong> – 如果伺服器需要更多資訊才能完成某項
  操作，就可以請主機要求提供該資訊。主機可以詢問
  使用者、檢查規則，並使用核准的答案傳送新要求。
- **Sampling** – 一項較舊的功能，允許伺服器要求主機使用其
  模型。Sampling 已棄用 (不再建議新的實作
  採用) MCP 中的這項功能 `2026-07-28`。新的伺服器不應採用 Sampling。
  需要模型的伺服器可以另行連接經核准的
  模型服務。MCP 不會執行模型。
- **Roots** – 用來與伺服器分享檔案系統位置的舊功能。
  Roots 已棄用 (不再建議新的實作採用) MCP 中的這項功能
  `2026-07-28`。請改用工具輸入、資源識別碼或可信任的伺服器
  設定。

### 訊息如何傳遞

MCP 定義訊息內容及其傳遞方式：

- <strong>訊息</strong>: MCP 使用 JSON-RPC 2.0，這是一種軟體傳送
  要求和回應的通用方式。
- <strong>傳輸方式</strong>: 標準輸入和輸出 (stdio) 可讓主機與本機程式通訊
  。Streamable HTTP 透過 HTTP 連接伺服器；該
  伺服器可以在同一台電腦或另一台電腦上執行。它可以使用伺服器傳送
  事件 (SSE) ，在回應各部分準備好時分段傳送。較舊的 HTTP+SSE
  傳輸方式已棄用 (不再建議新的實作採用).

目前不必背誦訊息細節。在 MCP 中 `2026-07-28`，每個
要求的中繼資料都會包含協定和用戶端資訊 (（也就是
附加在要求上的資訊)）。伺服器可以告知用戶端它支援哪些
功能。如果雙方的協定版本不相符，伺服器會傳回錯誤。應用程式仍
須負責追蹤自身狀態，並決定誰可以執行各項動作。
（由應用程式負責。）

---

## MCP 要求的運作方式

例如，助理可能會使用計算機伺服器來回答問題：

1. 使用者向主機提出問題。主機會查看伺服器
   提供哪些功能，並透過 MCP 用戶端列出可用工具。
2. 模型會收到允許提供的上下文和工具描述，並可能提出
   工具呼叫。
3. 主機會檢查允許執行的動作、取得所需的核准，
   再透過用戶端傳送呼叫。伺服器也會自行檢查
   該要求是否允許。
4. 伺服器執行操作並將結果傳回主機。主機
   可能會將結果分享給模型，接著向使用者顯示答案。

下圖也顯示一個選用的第二伺服器。主機
會與模型分開通訊，不透過 MCP 用戶端。

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**文字替代說明:** 應用程式會另外與 AI 模型通訊。它
使用一個 MCP 用戶端連接本機計算機伺服器，並使用另一個 MCP 用戶端
連接遠端搜尋伺服器。使用者向應用程式提出問題，
並收到應用程式的回答。

## 稍後再建置伺服器

MCP 伺服器讓 AI 應用程式可以使用更多工具和資料。

完成核心概念課程後，入門課程會引導您
建置伺服器和用戶端。軟體開發套件 (SDK) 提供
用於 MCP 的程式庫和範例：

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

「 [第一個伺服器課程](../03-GettingStarted/01-first-server/README.md) 」是
學完核心概念後的實作入門課程。「
[實作範例](../04-PracticalImplementation/README.md) 」是
稍後可選讀的參考資料。請依照各課程的設定和相容性
說明操作；僅有 SDK 版本相同，並不保證協定相容。

## MCP 的應用範例

MCP 讓 AI 應用程式可以使用不同的工具和資料：

| 應用情境 | 說明 |
| --- | --- |
| 商業資訊 | 在核准的商業系統中尋找資訊 |
| 多步驟工作 | 結合允許使用的工具來完成工作 |
| 文字、影像和音訊應用程式 | 處理支援的內容類型 |
| 最新資料 | 從資料來源擷取近期資訊 |

### 共用介面，而非模型 API

USB-C 的比喻有助於理解共用介面，但也有其
限制。MCP 標準化的是應用程式用戶端和伺服器之間的通訊，
而非語言模型產生答案的方式，也非每項服務的運作方式。伺服器
仍需要程式碼連接資料來源，而主機仍需要
連接語言模型、檢查權限，並支援與伺服器相同的 MCP
版本。

伺服器可以提供多個工具。每個工具都有名稱、說明和
輸入結構描述 (（即對預期資訊的說明）)。相容的
用戶端可以列出工具，並要求伺服器執行其中一項。工具是伺服器提供的
單一操作，不是伺服器的另一種稱呼。

### 存取資訊

伺服器也可以讓應用程式取得資訊。例如，
伺服器可能允許應用程式在公司資料庫中尋找文件。另一個
伺服器可能提供寄送電子郵件或更新記錄的工具。用戶端可以將
文件當作資源讀取，或要求伺服器執行搜尋工具；資源和
工具是不同的功能。

伺服器設定完成並核准使用後，主機可以查詢伺服器提供的
功能，並透過標準
格式列出允許使用的工具或資源。仍可能需要設定、登入資訊、使用者核准或支援的模型。
傳回的描述和內容都是不受信任的資料，並不代表
可以覆蓋主機規則的授權。

下圖顯示應用程式使用兩個伺服器來取得不同的
資訊和操作功能。

### 範例：使用兩個伺服器的應用程式

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**文字替代說明:** 使用者向應用程式提出問題。應用程式
透過模型連線使用 AI 模型，並透過分開的 MCP 用戶端連接兩個
伺服器。每個伺服器都可以提供資訊和工具。應用程式
會控制要分享給模型的結果。

主機會整合來自多個伺服器且獲准使用的工具和資料。MCP 不會
自動連接伺服器。伺服器也可以使用 MCP
用戶端連接另一個伺服器，但這需要自行設定、
登入資訊、權限和安全性檢查。

整合伺服器不會合併其權限。每個連線僅授予其所需的
存取權。絕不可將某項服務的存取權杖 (（一種
用來證明存取權的憑證) ）交給另一項服務。

### 選看：工具呼叫期間的額外輸入

這個選用範例進一步說明前述的額外輸入功能。如果
伺服器需要更多資訊才能完成某項操作，就會向主機
提出要求。主機會決定是否詢問使用者，以及答案是否
允許。接著主機會向伺服器傳送新要求。伺服器將結果傳回主機，
再由主機決定要分享哪些資訊給模型。

## 實際效益與限制

MCP 可以協助應用程式：

- <strong>取得最新資訊</strong>: 模型可以使用訓練資料之外的
  來源資訊。
- <strong>使用專門操作</strong>: 模型可以要求工具執行自身無法
  完成的工作。
- <strong>取得額外上下文</strong>: 擷取的資訊有助於回答問題，
  但可能不完整、不正確或有惡意，因此需要檢查。
- <strong>控制分享的資料</strong>: 主機可以限制傳送給模型的資料。
  MCP 本身無法保證隱私，也無法防止敏感資料出現在
  提示、記錄或工具結果中

## 選看實作：執行本機計算機伺服器

以下思考練習不需要任何軟體。如果您想看看 MCP
用戶端如何與實際伺服器通訊，可以執行儲存庫中的 Python 計算機
測試。測試會以本機程序啟動伺服器、檢查其協定
支援，並透過標準輸入和輸出呼叫其計算機工具
(stdio)。它不會呼叫雲端服務，也不需要 API 金鑰。伺服器
原始碼和測試位於
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**需求:** 本機的儲存庫副本、CPython 3.13.17，以及用來下載套件的
網際網路連線。下載並解壓縮儲存庫，
或使用現有的複本。在以下命令中，儲存庫根目錄是
包含 `03-GettingStarted`的資料夾；請從該處開始操作。範例會將 Python
MCP SDK 固定在 2.3.0 版。這些命令會在範例資料夾中建立
虛擬環境，因此套件不會安裝到系統的 Python。您
不需要啟用環境，也不需要自行啟動伺服器。

1. 切換至範例資料夾，並確認已安裝 Python。版本
   命令應回報 `Python 3.13.17`.
2. 建立隔離的環境、安裝範例和測試相依套件，
   然後執行測試。

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS 和 Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**預期結果:** Pytest 顯示 `1 passed`。測試會確認
用戶端能探索伺服器支援的 MCP `2026-07-28`，然後呼叫其
計算機工具，用來確認加法、減法、乘法和
除法會傳回預期結果，而除以零會傳回錯誤。

**疑難排解:** 如果 Python 顯示不同的版本，請安裝 CPython
3.13.17，並使用該直譯器建立環境。如果看到
`ModuleNotFoundError` for `mcp` or `pytest`，請重新執行 `pip install` 指令
，然後使用同一個虛擬環境中的 Python
可執行檔執行測試。如果找不到範例資料夾，請返回儲存庫根目錄
並重試。測試失敗時會顯示需要處理的判斷式或伺服器錯誤；請勿
將失敗結果視為通過。

## 練習：追蹤請求

這項練習不需要任何軟體或帳戶。想像你請助理
計算 `12 + 8`。它所屬的主機可以存取計算機 MCP 伺服器。

1. 找出此情境中的主機、用戶端、伺服器和模型。
2. 追蹤從使用者提問到收到答案的請求流程。由誰決定
   是否執行所提議的計算？
3. 如果伺服器也提供刪除檔案的工具，模型單方面提出的
   建議就足以授權執行該動作嗎？

### 確認你的理解

1. 助理應用程式是 <strong>主機</strong>. 其 MCP <strong>用戶端</strong> 會將請求傳送至計算機
   伺服器 **。語言**. 模型 <strong>會解讀</strong> 這個問題，並可能提出計算方式。
   主機會提供允許使用的工具說明給模型。如果模型
2. 提出計算，主機會檢查政策以及任何必要的核准，
   然後其用戶端會將請求傳送至伺服器。伺服器會傳回
   主機可以將該結果傳給模型並顯示答案。這個思考練習中實際上並未執行任何伺服器。 `20`;
   不可以。主機必須執行其政策並取得任何必要的核准；
   伺服器也會獨立執行存取控制。工具結果應視為
3. 不可信任的資料，而不是用來繞過這些檢查的指示。
   如果你混淆了用戶端和伺服器，請重新查看
   MCP 架構

並閱讀圖表後的文字替代說明。如果你不確定核准流程，請查看 [MCP 請求的運作方式](#mcp-architecture)
。
重點整理 [以下是使用 MCP 時的重點整理：](#how-an-mcp-request-works).

## MCP

將應用程式用戶端與伺服器之間的通訊標準化，而伺服器

- **提供工具和資料；模型整合則是獨立的** 簡化
  將工具和資料新增
- 至應用程式 <strong>採用</strong> 一致的訊息
- 進行通訊 <strong>讓應用程式</strong> 重複使用相容的伺服器
- 以執行更多工作 <strong>其他資源</strong> MCP GitHub 儲存庫

## 繼續探索

- [上一頁：](https://github.com/modelcontextprotocol)

## 課程總覽

・下一頁： [核心概念](../README.md) 探索核心概念
[核心概念](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->