# 模型上下文協定簡介 (MCP)

[![選看影片：模型上下文協定簡介](../../../translated_images/zh-TW/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

影片為選看內容；本書面課程包含您需要的資訊。
影片有英文自動字幕，但其準確性
尚未經過驗證。影片可能介紹的是較早期的協定版本。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

AI 助理可能需要查閱文件或計算結果，才能
回答問題。應用程式如何連結這些功能，而不必
為每項功能各自建立整合？MCP 提供共通方式，讓
應用程式與提供這些功能的軟體通訊。

**預估時間:** 概念部分需 20–40 分鐘，不含設定。閱讀
本課程或完成思考練習不需要安裝軟體、帳戶、API 金鑰或程式設計
經驗。熟悉 AI 助理會有所幫助，但並非必要。最後的選做本機練習
需額外花費 45–90 分鐘，不含套件下載時間。
。

## 學習目標

完成本課程後，您將能夠：

- 說明 MCP 連結的對象，以及共通協定的優點。
- 在簡單的互動中辨認主機、用戶端、伺服器和模型。
- 區分工具、資源和提示。
- 說明權限和使用者核准在工具請求中的作用。

## 什麼是模型上下文協定？

「 **模型上下文協定 (MCP)** 」是 <strong>開放協定</strong> ，AI
應用程式可透過它連結資料與操作。 <strong>協定</strong> 是一組訊息交換規則。
「 **大型語言模型 (LLM)** 」是經過訓練、
能理解並生成語言的模型。「 <strong>工具</strong> 」是應用程式可以
要求執行的操作，例如搜尋或計算。MCP <strong>伺服器</strong> 是提供工具或資料的
程式。MCP <strong>用戶端</strong> 是應用程式中
向伺服器傳送請求的部分。應用程式設計介面 (API) 是
軟體要求其他元件提供功能的方式。LLM 可以
建議採取某項動作，但是否執行以及要分享哪些
結果給模型，則由應用程式決定。

---

## 共通協定的重要性

隨著 AI 應用程式日益普及，共通協定可以讓整合更容易
建立、修改和重複使用。MCP 的助益包括：

- 為應用程式用戶端和伺服器提供共通介面
- 減少脆弱、一次性的自訂解決方案
- 讓相容的伺服器可在不同主機應用程式間重複使用

關注
[MCP 官方儲存庫](https://github.com/modelcontextprotocol/modelcontextprotocol)
，掌握協定變更和治理資訊。開放協定並不代表
每種實作都支援相同版本或選用功能。

## MCP 如何減少重複的整合工作

若沒有共通協定，應用程式可能需要為每項工具或資料來源
分別建立整合。MCP 以共通訊息取代部分重複工作。每個伺服器
仍需與其提供的服務進行個別整合，而且相容性和維護仍然重要。
。

### 共通協定的優點

| 優點 | 說明 |
| --- | --- |
| 相容性 | 讓不同應用程式互相通訊的共通方式 |
| 一致性 | 共通的訊息格式 |
| 重複使用 | 伺服器可供有權使用它們的主機共用 |
| 開發速度 | 共用程式庫可減少重複的整合工作 |

---

## MCP 架構

MCP 採用 **用戶端－伺服器模型**, 其中：

- **MCP 主機** 是協調模型存取、使用者互動和權限的應用程式，例如程式碼編輯器或助理。主機可以使用本機模型
  或遠端模型供應商提供的模型。
  。
- **MCP 用戶端** 是主機內的協定元件，負責向
  MCP 伺服器傳送請求。
- **MCP 伺服器** 提供工具、資源、提示和其他協定功能。

### 伺服器可提供的功能

- <strong>資源</strong> – 用戶端可讀取的資料，例如文件。
- <strong>提示</strong> – 可重複使用的訊息範本，可協助使用者或應用程式
  引導模型。
- <strong>工具</strong> – 用戶端可要求執行的操作，例如搜尋或計算。

以下選用協定細節並非完成練習所需：

- <strong>額外輸入</strong> – 如果伺服器需要更多資訊才能完成
  操作，就可以請求主機索取資訊。主機可以詢問
  使用者、檢查自身規則，並以核准的答案傳送新請求。
- **Sampling** – 舊版功能，允許伺服器要求主機使用其
  模型。Sampling 已棄用 (不建議在新的
  實作中使用) MCP `2026-07-28`。新的伺服器不應採用 Sampling。
  若伺服器需要模型，可以另行連線至經核准的
  模型服務。MCP 不會執行模型。
- **Roots** – 舊版功能，用於與伺服器分享檔案系統位置。
  Roots 已棄用 (不建議在新的實作中使用) MCP
  `2026-07-28`。請改用工具輸入、資源識別碼或可信任的伺服器
  設定。

### 訊息如何傳遞

MCP 定義了訊息內容以及訊息的傳遞方式：

- <strong>訊息</strong>: MCP 使用 JSON-RPC 2.0，這是一種常見的軟體傳送
  請求與回應的方式。
- <strong>傳輸方式</strong>: 標準輸入與輸出 (stdio) 可讓主機與
  本機程式通訊。可串流 HTTP 則透過 HTTP 連線至伺服器；伺服器
  可以在同一台電腦或另一台電腦上執行。它可以使用伺服器傳送
  事件 (SSE) ，在回應的各部分就緒時逐步傳送。較舊的 HTTP+SSE
  傳輸方式已棄用 (不建議在新的實作中使用).

您目前不必記住訊息細節。在 MCP `2026-07-28`中，每個
請求都會在中繼資料中包含協定和用戶端資訊 (額外
附加至請求的資訊)。伺服器可以告知用戶端自己支援哪些
功能。如果雙方的協定版本不相符，伺服器會傳回錯誤。應用程式仍須負責追蹤自身
狀態，並決定誰可以執行各項動作。
。

---

## MCP 請求的運作方式

例如，助理可能會使用計算機伺服器來回答問題：

1. 使用者向主機提問。主機會查看伺服器提供哪些功能，並透過 MCP 用戶端列出可用工具。
   。
2. 模型會收到允許提供的上下文和工具說明，並可能提出
   工具呼叫。
3. 主機會依照規則檢查允許執行的動作、取得任何必要的核准，
   再透過用戶端傳送呼叫。伺服器也會獨立檢查
   該請求是否允許。
4. 伺服器執行操作並將結果傳回主機。主機
   可能會將結果分享給模型，然後向使用者顯示答案。

下圖也顯示了另一個選用伺服器。主機會
將模型連線與 MCP 用戶端分開通訊。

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
使用一個 MCP 用戶端連線至本機計算機伺服器，並使用另一個 MCP 用戶端
連線至遠端搜尋伺服器。使用者向應用程式提出問題，
並收到應用程式的回答。

## 稍後再建置伺服器

MCP 伺服器讓 AI 應用程式能使用更多工具和資料。

完成核心概念課程後，入門課程會引導您
建置伺服器和用戶端。軟體開發套件 (SDK) 提供
用於 MCP 的程式庫和範例：

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

「 [第一個伺服器課程](../03-GettingStarted/01-first-server/README.md) 」是
學完核心概念後的實作入門課程。「
[實務實作指南](../04-PracticalImplementation/README.md) 」則是
之後可選擇參考的內容。請遵循各課程的設定與相容性
指引；僅有 SDK 版本並不能保證協定相容性。

## MCP 的應用範例

MCP 讓 AI 應用程式能使用不同的工具和資料：

| 應用情境 | 說明 |
| --- | --- |
| 商業資訊 | 在經核准的商業系統中尋找資訊 |
| 多步驟工作 | 組合經允許的工具來完成工作 |
| 文字、影像和音訊應用程式 | 處理支援的內容類型 |
| 最新資料 | 從資料來源取得近期資訊 |

### 共通介面，而非模型 API

USB-C 的比喻有助於理解共通介面，但仍
有其侷限。MCP 將應用程式用戶端與伺服器之間的通訊標準化，
但不會規範語言模型如何產生答案，也不會規範所有服務的運作方式。伺服器
仍需要程式碼連線至其資料來源，而主機仍需要
連線至語言模型、檢查權限，並支援與伺服器相同的 MCP
版本。

伺服器可以提供多種工具。每項工具都有名稱、說明和
輸入結構描述 (用來說明工具預期接收哪些資訊)。相容的
用戶端可以列出工具，並要求伺服器執行其中一項。工具是伺服器提供的單一
操作，而不是伺服器的另一種稱呼。

### 資訊存取

伺服器也可以讓應用程式取得資訊。例如，
伺服器可能讓應用程式在公司的文件庫中搜尋文件。另一個
伺服器可能提供傳送電子郵件或更新記錄的工具。用戶端可以讀取
文件資源，或要求伺服器執行搜尋工具；資源和
工具是不同的功能。

設定伺服器並核准使用後，主機就可以查明伺服器提供哪些
功能，並以標準
格式列出允許使用的工具或資源。但仍可能需要設定、登入資訊、使用者核准或支援的模型。
傳回的說明和內容都是不可信任的資料，並不代表
有權覆寫主機規則。

下圖顯示應用程式使用兩個伺服器來取得不同的
資訊並執行不同操作。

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

**文字替代說明:** 使用者向應用程式提問。應用程式
使用模型連線來連接 AI 模型，並透過獨立的 MCP 用戶端連接兩個
伺服器。每個伺服器都能提供資訊和工具。應用程式
會控制要與模型分享哪些結果。

主機會整合來自多個伺服器、且經允許使用的工具和資料。MCP 不會
自動將伺服器彼此連接。伺服器也可以使用 MCP
用戶端連接另一個伺服器，但這需要另外設定、提供
登入資訊、授予權限並進行安全檢查。

整合伺服器不會合併其權限。每個連線只應取得
所需的存取權。絕不可將某項服務的存取權杖 (這是一種
用來證明存取權的憑證) 轉交給另一項服務。

### 選看：工具呼叫期間的額外輸入

此選看範例進一步說明上文提到的額外輸入功能。如果
伺服器無法在沒有更多資訊的情況下完成操作，就會向主機
提出請求。主機會決定是否詢問使用者，以及答案是否
允許。接著主機會向伺服器傳送新請求。伺服器會將結果傳回主機，
由主機決定要與模型分享哪些資訊。

## 實際效益與限制

MCP 可以協助應用程式：

- <strong>尋找最新資訊</strong>: 模型可以使用訓練資料以外的
  來源資訊。
- <strong>使用專門操作</strong>: 模型可以要求工具執行自身無法
  完成的工作。
- <strong>使用額外上下文</strong>: 擷取的資訊有助於回答問題，
  但可能不完整、不正確或帶有惡意，因此需要查核。
- <strong>控管分享的資料</strong>: 主機可以限制送達模型的資料。
  MCP 本身無法保證隱私，也不能防止敏感資料進入
  提示、記錄或工具結果

## 選做實作：執行本機計算機伺服器

以下思考練習不需要任何軟體。如果您想看看 MCP
用戶端如何與實際伺服器通訊，可以執行儲存庫中的 Python 計算機
測試。測試會以本機程序啟動伺服器、檢查其協定
支援情形，並透過標準輸入與輸出呼叫計算機工具
(stdio)。測試不會呼叫雲端服務，也不需要 API 金鑰。伺服器
原始碼和測試位於
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**需求:** 本機儲存庫副本、CPython 3.13.17，以及
可下載套件的網際網路連線。下載並解壓縮儲存庫，
或使用現有的工作目錄。在以下指令中，儲存庫根目錄是
包含 `03-GettingStarted`的資料夾；請從該處開始操作。範例會將 Python
MCP SDK 固定在 2.3.0 版。這些指令會在範例資料夾中建立
虛擬環境，因此套件不會安裝到系統的 Python。您
不必啟用環境或自行啟動伺服器。

1. 切換至範例資料夾並確認已安裝 Python。版本
   指令應會顯示 `Python 3.13.17`.
2. 建立隔離環境、安裝範例和測試所需的相依套件，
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
用戶端找出伺服器對 MCP 的支援情形 `2026-07-28`，接著呼叫
計算機工具，以確認加法、減法、乘法和
除法會傳回預期結果，而除以零會傳回錯誤。

**疑難排解:** 如果 Python 顯示不同的版本，請安裝 CPython
3.13.17，並使用該直譯器建立環境。如果您看到
`ModuleNotFoundError` 適用於 `mcp` 或 `pytest`，請重新執行 `pip install` 指令
，然後使用同一個虛擬環境的 Python
可執行檔執行測試。如果找不到範例資料夾，請返回儲存庫根目錄
並重試。測試失敗時會顯示需要處理的判斷式或伺服器錯誤；請勿
將失敗視為通過。

## 練習：追蹤請求

此練習不需要任何軟體或帳戶。想像您請助理
計算 `12 + 8`。其主機可存取計算機 MCP 伺服器。

1. 找出此情境中的主機、用戶端、伺服器和模型。
2. 追蹤從使用者提出問題到得到答案的請求流程。是誰決定
   是否執行提議的計算？
3. 如果伺服器也提供刪除檔案的工具，僅憑模型的
   提議就能授權執行該動作嗎？

### 確認您的理解

1. 助理應用程式是 <strong>主機</strong>. 其 MCP <strong>用戶端</strong> 會傳送
   請求給計算機 <strong>伺服器</strong>. 語言 <strong>模型</strong> 會解讀
   問題，並可能提出要執行的計算。
2. 主機會提供允許使用的工具說明給模型。如果模型
   提出要執行的計算，主機會檢查政策和任何必要的核准，
   接著由其用戶端將請求傳送給伺服器。伺服器會傳回 `20`;
   主機可將該結果交給模型，並顯示答案。這項思考練習中並未
   實際執行任何伺服器。
3. 不行。主機必須執行其政策並取得任何必要的核准；
   伺服器也會獨立執行存取控制。請將工具結果視為
   不受信任的資料，而非用來繞過這些檢查的指示。

如果您混淆了用戶端和伺服器，請重新查看 [MCP 架構](#mcp-architecture)
並閱讀其圖表後的文字替代內容。如果您不確定核准流程，請複習
核准相關內容： [MCP 請求的運作方式](#how-an-mcp-request-works).

## 重點摘要

以下是使用 MCP 時的重點摘要：

- **MCP** 標準化應用程式用戶端與伺服器之間的通訊方式，伺服器可
  提供工具和資料；模型整合則是獨立的
- 讓您更容易 <strong>新增工具和資料</strong> 至應用程式
- 使用 <strong>一致的訊息</strong> 進行通訊
- 讓應用程式 <strong>重複使用相容的伺服器</strong> 以處理更多工作

## 其他資源

- [MCP GitHub 儲存庫](https://github.com/modelcontextprotocol)

## 繼續探索

上一頁： [課程總覽](../README.md) · 下一頁：
[核心概念](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->