# 模型上下文協定簡介 (MCP)

[![選看影片：模型上下文協定簡介](../../../translated_images/zh-HK/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

影片為選看內容；本書面課程已包含所需資訊。
影片設有英文自動字幕，但其準確度尚未
經過驗證。影片可能描述較早的協定修訂版本。

本課程以以下版本為準： [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

AI 助手在回答問題前，可能需要查閱文件或計算結果。
它所屬的應用程式如何連接這些功能，而無須
為每項功能分別建立整合？MCP 提供一種共通方式，讓
應用程式與提供這些功能的軟件通訊。

**預計時間:** 概念部分需時 20–40 分鐘，不包括設定時間。閱讀
本課程或完成思考練習，無須安裝軟件、建立帳戶、取得 API 金鑰，
亦無須具備編程經驗。熟悉 AI 助手會有幫助，
但並非必須。文末的選做本機練習需要
額外 45–90 分鐘，不包括下載套件的時間。

## 學習目標

完成本課程後，你將能夠：

- 解釋 MCP 連接哪些部分，以及共通協定為何有幫助。
- 在簡單互動中識別主機、用戶端、伺服器及模型。
- 區分工具、資源及提示範本。
- 描述權限和使用者批准在工具請求中的角色。

## 甚麼是模型上下文協定？

所謂 **模型上下文協定 (MCP)** 是一種 <strong>開放協定</strong> ，讓 AI
應用程式連接資料和操作。 <strong>協定</strong> 是一套用於
交換訊息的規則。 **大型語言模型 (LLM)** 是經訓練
以理解及生成語言的模型。 <strong>工具</strong> 是應用程式
可以請求執行的操作，例如搜尋或計算。MCP <strong>伺服器</strong> 是
提供工具或資料的程式。MCP <strong>用戶端</strong> 是應用程式中
向伺服器傳送請求的部分。應用程式介面 (API) 是
軟件請求使用另一組件功能的一種方式。LLM 可以
建議採取某項行動，但由應用程式決定是否執行，以及
與模型分享哪些結果。

---

## 共通協定為何重要

隨着 AI 應用程式增長，共通協定可以令整合更容易
建立、變更及重用。MCP 的幫助包括：

- 在應用程式用戶端與伺服器之間提供共通介面
- 減少容易失效的單次定製解決方案
- 讓相容的伺服器可由不同主機應用程式重用

請關注
[MCP 官方儲存庫](https://github.com/modelcontextprotocol/modelcontextprotocol)
，了解協定變更及治理資訊。開放協定並不保證
所有實作都支援相同的修訂版本或選用功能。

## MCP 如何減少重複的整合工作

沒有共通協定的話，應用程式可能需要為每個工具或資料來源
分別建立整合。MCP 以共通訊息取代部分
重複工作。每個伺服器仍需要與其提供的服務
建立各自的整合，相容性及維護仍然重要。

### 共通協定的好處

| 好處 | 說明 |
| --- | --- |
| 相容性 | 讓不同應用程式以共通方式通訊 |
| 一致性 | 共通的訊息格式 |
| 重用 | 伺服器可供有權使用的主機共用 |
| 開發速度 | 共用程式庫可減少重複的整合工作 |

---

## MCP 架構

MCP 採用 **用戶端－伺服器模型**, ，當中：

- **MCP 主機** 是程式碼編輯器或助手等應用程式，負責協調
  模型存取、使用者互動及權限。主機可以使用本機模型
  或遠端模型供應商。
- **MCP 用戶端** 是主機內的協定組件，負責向
  MCP 伺服器傳送請求。
- **MCP 伺服器** 提供工具、資源、提示範本及其他協定功能。

### 伺服器可以提供甚麼

- <strong>資源</strong> －用戶端可以讀取的資料，例如文件。
- <strong>提示範本</strong> －可重用的訊息範本，協助使用者或應用程式
  引導模型。
- <strong>工具</strong> －用戶端可以請求執行的操作，例如搜尋或計算。

以下選用協定細節並非完成練習所需：

- <strong>額外輸入</strong> －如果伺服器需要更多資料才能完成
  操作，可以要求主機索取該資料。主機可以詢問
  使用者、檢查自身規則，並以獲批准的答案傳送新請求。
- **Sampling** －一項較舊的功能，讓伺服器要求主機使用其
  模型。Sampling 在 MCP 中已被棄用 (即不再建議在新的
  實作中使用) ，適用於 MCP `2026-07-28`。新伺服器不應採用 Sampling。
  需要模型的伺服器可以透過獨立且獲批准的連接，使用
  提供模型的服務。MCP 不會執行模型。
- **Roots** －一項較舊的功能，用於與伺服器分享檔案系統位置。
  Roots 在 MCP 中已被棄用 (即不再建議在新的實作中使用) ，適用於 MCP
  `2026-07-28`。請改用工具輸入、資源識別碼或可信任的伺服器
  設定。

### 訊息如何傳送

MCP 定義了訊息本身及其傳送方式：

- <strong>訊息</strong>: MCP 使用 JSON-RPC 2.0，這是軟件傳送
  請求及回應的常見方式。
- <strong>傳輸方式</strong>: 標準輸入及輸出 (stdio) 讓主機與
  本機程式通訊。Streamable HTTP 透過 HTTP 連接伺服器；
  伺服器可以在同一部或另一部電腦上運行。它可以使用伺服器傳送的
  事件 (SSE) ，在回應各部分準備好時逐部分傳送。較舊的 HTTP+SSE
  傳輸方式已被棄用 (即不再建議在新的實作中使用).

你暫時無須記住訊息細節。在 MCP `2026-07-28`中，每個
請求都會在中繼資料中包含協定及用戶端詳情 (即附加於請求的
額外資料)。伺服器可以告知用戶端其
支援的功能。如果雙方的協定版本不相符，伺服器
會回傳錯誤。應用程式仍須自行追蹤其
狀態，並決定誰可以執行各項操作。

---

## MCP 請求如何運作

例如，助手可能使用計算機伺服器來回答問題：

1. 使用者向主機提出問題。主機透過其 MCP 用戶端檢查伺服器
   提供的功能，並列出可用工具。
2. 模型收到獲准提供的上下文及工具描述，並可能建議
   呼叫工具。
3. 主機檢查自身規則以確認允許的操作，取得任何所需批准，
   然後透過用戶端傳送呼叫請求。伺服器會獨立檢查
   該請求是否獲准。
4. 伺服器執行操作並將結果回傳主機。
   主機可以與模型分享結果，然後向使用者顯示答案。

下圖亦顯示一個選用的第二伺服器。主機
與模型的通訊獨立於其 MCP 用戶端。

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

**文字替代說明:** 應用程式獨立地與 AI 模型通訊。它
使用一個 MCP 用戶端與本機計算機伺服器通訊，並使用另一個 MCP 用戶端
與遠端搜尋伺服器通訊。使用者向應用程式提出問題，
並收到其答案。

## 稍後建立伺服器

MCP 伺服器讓 AI 應用程式使用更多工具和資料。

完成核心概念課程後，入門課程會引導你
建立伺服器及用戶端。軟件開發工具套件 (SDK) 提供
使用 MCP 所需的程式庫及範例：

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

完成核心概念課程後， [首個伺服器課程](../03-GettingStarted/01-first-server/README.md) 是
動手實作的起點。
[實際實作範例](../04-PracticalImplementation/README.md) 是
可供日後選閱的參考資料。請遵循各課程的設定及相容性
指引；單憑 SDK 版本並不能保證協定相容。

## MCP 的應用範例

MCP 讓 AI 應用程式使用不同的工具和資料：

| 應用 | 說明 |
| --- | --- |
| 商業資訊 | 在獲批准的商業系統中尋找資訊 |
| 多步驟任務 | 結合獲准使用的工具以完成任務 |
| 文字、圖片及音訊應用程式 | 處理受支援的內容類型 |
| 最新資料 | 從資料來源擷取近期資訊 |

### 共通介面，而非模型 API

以 USB-C 作類比有助理解共通介面，但這個類比有其
局限。MCP 標準化的是應用程式用戶端與伺服器之間的通訊，
而非語言模型產生答案的方式或各項服務的運作方式。伺服器
仍需要程式碼來連接資料來源，而主機仍需要
連接語言模型、檢查自身權限，並支援與伺服器相同的 MCP
版本。

伺服器可以提供多個工具。每個工具都有名稱、描述及
輸入結構描述 (即對預期接收資料的描述)。相容的
用戶端可以列出工具，並請求伺服器執行其中一個。工具是
伺服器提供的一項操作，並非伺服器的另一個名稱。

### 存取資訊

伺服器亦可以向應用程式提供資訊。例如，
伺服器可以讓應用程式在公司文件庫中尋找文件。另一個
伺服器則可能提供傳送電郵或更新記錄的工具。用戶端可以將
文件作為資源讀取，或要求伺服器執行搜尋工具；資源和
工具是不同的功能。

伺服器設定完成並獲准使用後，主機可以查詢其
提供的功能，並透過標準格式列出獲准使用的工具或資源。
但仍可能需要設定、登入資料、使用者批准或受支援的模型。
回傳的描述及內容是不可信資料，不能作為
覆蓋主機規則的授權。

下圖顯示一個應用程式使用兩個伺服器，取得不同的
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

**文字替代說明:** 使用者向應用程式提出問題。應用程式
透過模型連接使用 AI 模型，並使用獨立的 MCP 用戶端連接兩個
伺服器。每個伺服器都可以提供資訊及工具。應用程式
控制與模型分享哪些結果。

主機結合多個伺服器提供且獲准使用的工具和資料。MCP 不會
自動將伺服器互相連接。伺服器亦可以使用 MCP
用戶端連接另一個伺服器，但這需要獨立設定、
登入資料、權限及安全檢查。

結合伺服器並不會合併其權限。每個連接只應獲授予
所需的存取權限。切勿將一項服務的存取權杖 (即用來
證明存取權的憑證) 傳給另一項服務。

### 選讀：工具呼叫期間的額外輸入

這個選讀範例進一步說明上述額外輸入功能。如果
伺服器沒有更多資料便無法完成操作，就會向主機
索取。主機決定是否詢問使用者，以及是否允許該答案。
主機隨後向伺服器傳送新請求。伺服器將結果
回傳主機，由主機決定與模型分享哪些資訊。

## 實際好處及限制

MCP 可以協助應用程式：

- <strong>尋找最新資訊</strong>: 模型可以使用來自其訓練資料以外
  來源的資訊。
- <strong>使用專門操作</strong>: 模型可以要求工具執行其本身
  無法完成的任務。
- <strong>使用額外上下文</strong>: 擷取的資訊有助回答問題，
  但可能不完整、不正確或帶有惡意，因此需要檢查。
- <strong>控制分享的資料</strong>: 主機可以限制傳送至模型的資料。
  單靠 MCP 並不能保證私隱，也無法防止敏感資料進入
  提示、日誌或工具結果

## 選做實作：執行本機計算機伺服器

以下思考練習不需要任何軟件。如果你想看看 MCP
用戶端與真實伺服器通訊，可以執行儲存庫中的 Python 計算機
測試。測試會以本機程序啟動伺服器，檢查其協定
支援情況，並透過標準輸入及輸出呼叫其計算機工具
(stdio)。它不會呼叫雲端服務，亦不需要 API 金鑰。伺服器
原始碼及其測試位於
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**需求:** 此儲存庫的本機副本、CPython 3.13.17，以及用於
下載套件的網絡連線。請下載並解壓儲存庫，
或使用現有的 checkout。在這些指令中，儲存庫根目錄是
包含以下檔案的資料夾： `03-GettingStarted`；請由該目錄開始。範例將 Python
MCP SDK 固定為 2.3.0 版本。這些指令會在範例資料夾內建立虛擬環境，
因此套件不會安裝到系統 Python 中。你
無須啟用環境或自行啟動伺服器。

1. 切換至範例資料夾，並檢查 Python 是否已安裝。版本
   指令應顯示 `Python 3.13.17`.
2. 建立隔離環境，安裝範例及測試所需的相依套件，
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

**Bash (macOS 及 Linux):**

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

**預期結果:** Pytest 會顯示 `1 passed`。測試會確認
用戶端發現伺服器對 MCP 的支援 `2026-07-28`，然後呼叫
計算機工具，以檢查加法、減法、乘法及
除法是否傳回預期結果，以及除以零是否會傳回錯誤。

**疑難排解:** 如果 Python 顯示的版本不同，請安裝 CPython
3.13.17，並使用該解譯器建立環境。如果你看到
`ModuleNotFoundError` 適用於 `mcp` 或 `pytest`，請重新執行 `pip install` 指令
然後使用同一個虛擬環境的 Python 可執行檔執行測試。若找不到範例資料夾，請返回儲存庫根目錄
並重試。測試失敗時會包含需要處理的斷言或伺服器錯誤；不要將失敗視為通過。
失敗的測試會包含需要
處理的斷言或伺服器錯誤；不要將失敗視為通過。

## 練習：追蹤請求

此練習無需任何軟件或帳戶。想像你請助理
計算 `12 + 8`。助理所屬的主機可以存取計算機 MCP 伺服器。

1. 指出這個情境中的主機、用戶端、伺服器和模型。
2. 追蹤請求如何由使用者的問題變成答案。誰決定
   是否執行建議的計算？
3. 如果伺服器也提供刪除檔案的工具，單憑模型的
   建議是否足以授權執行該操作？

### 檢查你是否理解

1. 助理應用程式是 <strong>主機</strong>. 其 MCP <strong>用戶端</strong> 會將請求傳送至計算機
   伺服器 <strong>伺服器</strong>. 語言 <strong>模型</strong> 會解讀
   問題，並可能提出計算建議。
2. 主機會向模型提供獲准使用的工具描述。如果模型
   提出計算建議，主機會檢查政策及任何所需的核准，
   然後由其用戶端向伺服器傳送請求。伺服器會傳回 `20`;
   主機可以將該結果傳給模型並顯示答案。這個思考練習中實際上並沒有執行任何伺服器。
   這個思考練習中實際上並沒有執行任何伺服器。
3. 不可以。主機必須執行其政策並取得任何所需的核准；
   伺服器亦會獨立執行存取控制。應將工具結果視為
   不可信資料，而非繞過這些檢查的指示。

如果你混淆了用戶端和伺服器，請重溫 [MCP 架構](#mcp-architecture)
並閱讀其圖表後的文字替代說明。如果你不確定核准方面的內容，請重溫
核准方面的內容，請重溫 [MCP 請求的運作方式](#how-an-mcp-request-works).

## 重點摘要

以下是使用 MCP 時的重點摘要：

- **MCP** 標準化應用程式用戶端與伺服器之間的通訊方式，而伺服器會
  提供工具和資料；模型整合則是獨立的一環
- 令應用程式更容易 <strong>加入工具和資料</strong> 至應用程式
- 採用 <strong>一致的訊息</strong> 進行通訊
- 讓應用程式可以 <strong>重用相容的伺服器</strong> 處理更多工作

## 其他資源

- [MCP GitHub 儲存庫](https://github.com/modelcontextprotocol)

## 繼續探索

上一頁： [課程概覽](../README.md) · 下一頁：
[核心概念](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->