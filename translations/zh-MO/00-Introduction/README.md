# 模型上下文協定簡介 (MCP)

[![可選影片：模型上下文協定簡介](../../../translated_images/zh-MO/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

影片為可選內容；本書面課程已包含所需資訊。
影片提供英文自動字幕，但其準確度尚未
經過核實。內容亦可能描述較早期的協定修訂版本。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

AI 助理有時需要查閱文件或計算結果，才能
作答。應用程式如何連接這些功能，而無須為每項功能
分別建立整合？MCP 提供一種共通方式，讓應用程式與提供這些功能的
軟件通訊。

**預計時間:** 概念部分需時 20–40 分鐘，不包括設定。閱讀本課程或完成
思考練習，均無須安裝軟件、帳戶、API 金鑰或編程經驗。熟悉 AI 助理
會有所幫助，但並非必需。最後的可選本機實作需額外
45–90 分鐘，不包括套件下載時間。
。

## 學習目標

完成本課程後，你將能夠：

- 解釋 MCP 連接甚麼，以及共通協定有何作用。
- 在簡單互動中辨識主機、用戶端、伺服器和模型。
- 區分工具、資源和提示。
- 說明權限和使用者核准在工具請求中的作用。

## 甚麼是模型上下文協定？

「 **模型上下文協定 (MCP)** 」是用來 <strong>開放協定</strong> ，讓 AI
應用程式連接資料和操作。 <strong>協定</strong> 是用於交換訊息的一套規則
。「 **大型語言模型 (LLM)** 」是經過訓練以
理解和生成語言的模型。「 <strong>工具</strong> 」是應用程式可
請求執行的操作，例如搜尋或計算。「MCP <strong>伺服器</strong> 」是提供工具或資料的程式。MCP
用戶端 **是應用程式的一部分，用來** 向伺服器傳送請求。「
應用程式介面 (API) 」是軟件請求另一個元件功能的
方式。LLM 可以
建議採取某項行動，但是否執行以及向模型分享哪些
結果，均由應用程式決定。

---

## 共通協定的重要性

隨着 AI 應用程式日益普及，共通協定可令整合工作更容易
建立、修改和重用。MCP 有助於：

- 為應用程式用戶端與伺服器提供共通介面
- 減少脆弱、一次性的自訂方案
- 讓相容的伺服器可在不同主機應用程式中重用

關注
[MCP 官方儲存庫](https://github.com/modelcontextprotocol/modelcontextprotocol)
以了解協定變更和治理資訊。採用開放協定，並不代表
每個實作都支援相同的修訂版本或可選功能。

## MCP 如何減少重複整合工作

若沒有共通協定，應用程式可能需要為每項工具或資料來源
各自建立整合。MCP 以共通訊息取代部分重複工作。每個伺服器仍須自行整合所提供的
服務，而相容性和維護仍然重要。
。

### 共通協定的優點

| 優點 | 說明 |
| --- | --- |
| 相容性 | 讓不同應用程式互相通訊的共通方式 |
| 一致性 | 共通訊息格式 |
| 重用 | 伺服器可供獲准使用的主機共用 |
| 開發速度 | 共用程式庫可減少重複整合工作 |

---

## MCP 架構

MCP 採用 **用戶端－伺服器模型**, 其中：

- **MCP 主機** 是協調模型存取、使用者互動和權限的應用程式，例如程式碼編輯器或助理。主機可使用本機模型
  或遠端模型供應商。
  。
- **MCP 用戶端** 是主機內的協定元件，負責向
  MCP 伺服器傳送請求。
- **MCP 伺服器** 提供工具、資源、提示和其他協定功能。

### 伺服器可提供甚麼

- <strong>資源</strong> – 用戶端可讀取的資料，例如文件。
- <strong>提示</strong> – 可重用的訊息範本，協助使用者或應用程式
  引導模型。
- <strong>工具</strong> – 用戶端可請求執行的操作，例如搜尋或計算。

以下可選協定詳情並非完成練習所必需：

- <strong>額外輸入</strong> – 如果伺服器需要更多資訊才能完成某項
  操作，便可請求主機索取該資訊。主機可以詢問使用者、檢查其規則，然後
  連同獲准的答案傳送新請求。
- **Sampling** – 一項較舊功能，允許伺服器請求主機使用其
  模型。Sampling 已棄用 (不再建議在新的
  實作中) 使用 `2026-07-28`。新的伺服器不應採用 Sampling。
  需要模型的伺服器可使用另一個獲准連線，連接至提供模型的
  服務。MCP 不會執行模型。
- **Roots** – 一項較舊功能，用於與伺服器分享檔案系統位置。
  Roots 已棄用 (不再建議在新的實作中使用) 。
  `2026-07-28`請改用工具輸入、資源識別碼或可信任的伺服器
  設定。

### 訊息如何傳送

MCP 定義了訊息內容及其傳送方式：

- <strong>訊息</strong>: MCP 使用 JSON-RPC 2.0，這是一種軟件傳送
  請求和回應的共通方式。
- <strong>傳輸方式</strong>: 標準輸入和輸出 (stdio) 讓主機與本機程式通訊
  。Streamable HTTP 透過 HTTP 連接至伺服器；伺服器可以在同一部電腦或另一部電腦上執行。它可使用伺服器傳送的
  事件
  （ (SSE) ），在回應準備就緒時分段傳送。較舊的 HTTP+SSE
  傳輸方式已棄用 (不再建議在新的實作中使用).

你暫時無須記住訊息詳情。在 MCP 中， `2026-07-28`每個
請求都會在中繼資料中包含協定和用戶端詳情 (額外
附加在請求上的資訊)。伺服器可以告知用戶端其支援的
功能。如果雙方的協定版本不相符，伺服器便會傳回錯誤。應用程式仍須負責追蹤自身
狀態，並決定誰可以執行各項操作。
。

---

## MCP 請求的運作方式

例如，助理可能會使用計算器伺服器回答問題：

1. 使用者向主機提出問題。主機會查看伺服器提供的功能，並透過其 MCP 用戶端列出可用工具。
   。
2. 模型會收到獲准使用的上下文和工具說明，並可能提出
   工具呼叫。
3. 主機會檢查其允許執行的操作規則、取得任何所需核准，
   然後透過用戶端傳送呼叫。伺服器亦會自行檢查
   該請求是否獲准。
4. 伺服器執行操作，並將結果傳回主機。主機
   可以將結果分享給模型，然後向使用者顯示答案。

以下圖示亦顯示一個可選的第二伺服器。主機會
與模型獨立通訊，不經 MCP 用戶端。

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
使用一個 MCP 用戶端與本機計算器伺服器通訊，並使用另一個 MCP 用戶端
與遠端搜尋伺服器通訊。使用者向應用程式提出問題，
並收到應用程式的答案。

## 稍後建立伺服器

MCP 伺服器讓 AI 應用程式能夠使用更多工具和資料。

完成核心概念課程後，入門課程會引導你建立伺服器和用戶端。
軟件開發套件 (SDK) 提供
用於處理 MCP 的程式庫和範例：

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

「 [首個伺服器課程](../03-GettingStarted/01-first-server/README.md) 」是
完成核心概念後的實作入門課程。「
[實用實作課程](../04-PracticalImplementation/README.md) 」則是
稍後可選讀的參考資料。請遵循每個課程的設定和相容性指引；單憑 SDK 版本並不能確保協定相容。
。

## MCP 的應用範例

MCP 讓 AI 應用程式能夠使用不同工具和資料：

| 應用程式 | 說明 |
| --- | --- |
| 商業資訊 | 在獲准的商業系統中尋找資訊 |
| 多步驟任務 | 結合獲准使用的工具以完成任務 |
| 文字、圖像和音訊應用程式 | 處理支援的內容類型 |
| 最新資料 | 從資料來源取得近期資訊 |

### 共通介面，而非模型 API

USB-C 的比喻有助理解共通介面，但亦有
其局限。MCP 標準化應用程式用戶端與伺服器之間的通訊，
而非語言模型生成答案的方式，亦非每項服務的運作方式。伺服器
仍需要程式碼連接其資料來源，而主機仍須
連接至語言模型、檢查其權限，並支援與伺服器相同的 MCP
版本。

伺服器可以提供多項工具。每項工具都有名稱、說明和
輸入結構描述 (（即預期接收的資訊說明）)。相容的
用戶端可以列出工具，並請求伺服器執行其中一項。工具是伺服器提供的單一
操作，並非伺服器的另一種稱呼。

### 存取資訊

伺服器亦可向應用程式提供資訊。例如，
伺服器可能允許應用程式在公司圖書館中尋找文件。另一個
伺服器可能會提供傳送電郵或更新記錄的工具。用戶端可以將文件作為
資源讀取，或請求伺服器執行搜尋工具；資源和工具
是不同功能。

伺服器完成設定並獲准使用後，主機便可查明它提供哪些
功能，並透過標準格式列出獲准使用的工具或資源。仍可能需要
設定、登入資料、使用者核准或支援的模型。傳回的說明和內容均是不可信資料，並不代表
可以凌駕主機規則的權限。
。

以下圖示顯示應用程式使用兩個伺服器處理不同的
資訊和操作。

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
使用模型連線連接 AI 模型，並使用獨立的 MCP 用戶端連接兩個
伺服器。每個伺服器均可提供資訊和工具。應用程式
會控制哪些結果可分享給模型。

主機會整合多個伺服器提供的獲准工具和資料。MCP 不會
自動連接伺服器。伺服器亦可使用 MCP
用戶端連接另一個伺服器，但這需要自行設定、
登入資料、權限和安全檢查。

整合多個伺服器並不會合併它們的權限。每個連線只應獲取所需的
存取權限。切勿將一項服務的存取權杖 (（一種用來
證明存取權限的憑證）) 傳給另一項服務。

### 可選：工具呼叫期間提供額外輸入

這個可選範例會進一步說明上述額外輸入功能。如果
伺服器需要更多資訊才能完成操作，便會向主機提出請求。
主機會決定是否詢問使用者，以及答案是否獲准。
然後，主機會向伺服器傳送新請求。伺服器會將結果傳回主機，
由主機決定向模型分享哪些資訊。

## 實際效益和限制

MCP 可協助應用程式：

- <strong>尋找最新資訊</strong>: 模型可以使用訓練資料以外來源的
  資訊。
- <strong>使用專門操作</strong>: 模型可以請求工具執行其本身無法
  完成的任務。
- <strong>使用額外上下文</strong>: 擷取的資訊有助回答問題，
  但內容可能不完整、不正確或帶有惡意，必須加以檢查。
- <strong>控制分享的資料</strong>: 主機可以限制傳送至模型的資料。
  MCP 本身不能保證私隱，亦不能防止敏感資料進入
  提示、記錄或工具結果

## 可選實作：執行本機計算器伺服器

以下思考練習無須使用軟件。如果你想看看 MCP
用戶端如何與實際伺服器通訊，可以執行儲存庫中的 Python 計算器
測試。測試會將伺服器作為本機程序啟動、檢查其協定支援，
並透過標準輸入和輸出呼叫計算器工具
(stdio)。它不會呼叫雲端服務，也無須 API 金鑰。伺服器
原始碼及其測試位於
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**要求:** 此儲存庫的本機副本、CPython 3.13.17，以及
用於下載套件的互聯網連線。下載並解壓縮儲存庫，
或使用現有的工作副本。在以下指令中，儲存庫根目錄是包含
的資料夾；請在該處開始。範例會將 Python `03-GettingStarted`MCP SDK 固定至 2.3.0 版本。以下指令會在範例資料夾內建立虛擬環境，
因此套件不會安裝到系統的 Python。你
無須啟動環境，也無須自行啟動伺服器。
。

1. 切換至範例資料夾，並檢查是否已安裝 Python。版本
   指令應顯示 `Python 3.13.17`.
2. 建立獨立環境、安裝範例和測試所需的相依項目，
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
用戶端能找出伺服器對 MCP 的支援， `2026-07-28`然後呼叫其
計算機工具，用來檢查加法、減法、乘法及
除法是否傳回預期結果，以及除以零時是否傳回錯誤。

**疑難排解:** 如果 Python 顯示不同的版本，請安裝 CPython
3.13.17，並使用該直譯器建立環境。如果你看到
`ModuleNotFoundError` for `mcp` or `pytest`, 請重新執行 `pip install` 指令
，然後使用相同虛擬環境中的 Python 可執行檔執行測試。
如果找不到範例資料夾，請返回儲存庫根目錄
再試一次。測試失敗時會顯示需要處理的斷言或伺服器錯誤；不要
將失敗的結果當作通過。

## 練習：追蹤一次請求

這項練習不需要軟件或帳戶。想像你向助理提出要求，
計算 `12 + 8`。助理所在的主機可以存取計算機 MCP 伺服器。

1. 指出此情境中的主機、用戶端、伺服器及模型。
2. 追蹤從使用者提問到得出答案的請求流程。由誰決定
   是否執行建議的計算？
3. 如果伺服器還提供刪除檔案的工具，僅憑模型的
   建議就可以授權這項操作嗎？

### 檢查你是否理解

1. 助理應用程式是 <strong>主機</strong>. 其 MCP <strong>用戶端</strong> 會傳送
   請求至計算機 <strong>伺服器</strong>. 語言 <strong>模型</strong> 會解讀
   問題，並可能提出計算建議。
2. 主機會向模型提供獲准使用的工具說明。如果模型
   提出計算建議，主機會檢查政策及任何所需的核准，
   然後其用戶端會向伺服器傳送請求。伺服器會傳回 `20`;
   主機可以將該結果傳給模型，並顯示答案。在這項思考練習中，實際上並沒有
   執行任何伺服器。
3. 不可以。主機必須執行其政策並取得任何所需的核准；
   伺服器亦會獨立執行存取控制。應將工具結果視為
   不可信資料，而不是可繞過這些檢查的指示。

如果你混淆了用戶端和伺服器，請重溫 [MCP 架構](#mcp-architecture)
並閱讀其圖表後的文字替代說明。如果你不確定核准方面的內容，請重溫
核准相關內容，請參閱 [MCP 請求的運作方式](#how-an-mcp-request-works).

## 重點摘要

以下是使用 MCP 時的重點摘要：

- **MCP** 將應用程式用戶端與伺服器之間的通訊方式標準化，伺服器可
  提供工具和資料；模型整合則是獨立的
- 讓應用程式更容易 <strong>新增工具和資料</strong> 至應用程式
- 採用 <strong>一致的訊息</strong> 進行通訊
- 讓應用程式 <strong>重用相容的伺服器</strong> 以處理更多工作

## 其他資源

- [MCP GitHub 儲存庫](https://github.com/modelcontextprotocol)

## 繼續探索

上一頁： [課程概覽](../README.md) · 下一頁：
[核心概念](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->