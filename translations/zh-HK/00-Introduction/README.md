# 模型上下文協定簡介 (MCP)

[![選擇觀看的影片：模型上下文協定簡介](../../../translated_images/zh-HK/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

影片並非必看；本書面課程已包含所需資訊。
影片提供英文自動字幕，但其準確度尚未
核實，內容亦可能描述較早期的協定版本。

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

AI 助理有時需要查閱文件或計算結果，才能
作答。應用程式如何連接這些功能，而毋須
為每項功能各自建立整合？MCP 提供共通方式，讓
應用程式與提供這些功能的軟件通訊。

**預計時間:** 概念部分需時 20–40 分鐘，不包括設定。毋須
安裝軟件、帳戶、API 金鑰或程式設計經驗，即可閱讀
本課程或完成思考練習。熟悉 AI 助理會有幫助，
但並非必須。最後的本機實作練習屬選擇性，需額外
45–90 分鐘，不包括下載套件的時間。

## 學習目標

完成本課程後，你將能夠：

- 解釋 MCP 連接甚麼，以及共通協定有何幫助。
- 在簡單互動中識別主機、用戶端、伺服器和模型。
- 區分工具、資源和提示。
- 描述權限和用戶批准在工具請求中的角色。

## 甚麼是模型上下文協定？

「 **模型上下文協定 (MCP)** 」是 <strong>開放協定</strong> ，AI
應用程式可透過此協定連接資料和操作。「 <strong>協定</strong> 」是一套
交換訊息的規則。「 **大型語言模型 (LLM)** 」是經訓練以
理解和生成語言的模型。「 <strong>工具</strong> 」是應用程式可
要求執行的操作，例如搜尋或計算。MCP <strong>伺服器</strong> 」是提供工具或資料的
程式。MCP <strong>用戶端</strong> 」是應用程式中
向伺服器發出請求的部分。「應用程式介面 (API) 」是
軟件向另一個元件要求功能的方式。LLM 可以
建議採取某項行動，但是否採取行動，以及要向模型分享甚麼
結果，則由應用程式決定。

---

## 共通協定的重要性

隨着 AI 應用程式不斷發展，共通協定可令整合工作更容易
建立、修改和重用。MCP 的幫助包括：

- 為應用程式用戶端和伺服器提供共通介面
- 減少脆弱且只適用於單一情況的自訂方案
- 讓相容的伺服器可在不同主機應用程式之間重用

請關注
[MCP 官方儲存庫](https://github.com/modelcontextprotocol/modelcontextprotocol)
以了解協定變更和治理情況。採用開放協定並不代表
所有實作都支援相同版本或選擇性功能。

## MCP 如何減少重複整合工作

若沒有共通協定，應用程式可能需要為每個工具或資料來源
各自建立整合。MCP 以共通訊息取代部分重複工作。每個伺服器仍須
自行整合其提供的服務，而相容性和維護工作依然重要。
因此相容性和維護仍不可忽視。

### 共通協定的好處

| 好處 | 說明 |
| --- | --- |
| 相容性 | 讓不同應用程式互相通訊的共通方式 |
| 一致性 | 共通訊息格式 |
| 重用 | 伺服器可與獲准使用它們的主機共用 |
| 加快開發 | 共用程式庫可減少重複整合工作 |

---

## MCP 架構

MCP 採用 **用戶端－伺服器模型**, ，其中：

- **MCP 主機** 是協調模型存取、用戶互動和權限的應用程式，例如程式碼編輯器或助理。
  主機可以使用本機模型，
  或遠端模型供應商提供的模型。
- **MCP 用戶端** 是主機內的協定元件，負責向
  MCP 伺服器發出請求。
- **MCP 伺服器** 提供工具、資源、提示和其他協定功能。

### 伺服器可提供甚麼

- <strong>資源</strong> – 用戶端可讀取的資料，例如文件。
- <strong>提示</strong> – 可重用的訊息範本，協助用戶或應用程式
  引導模型。
- <strong>工具</strong> – 用戶端可要求執行的操作，例如搜尋或計算。

以下選擇性協定細節並非完成練習所必需：

- <strong>額外輸入</strong> – 如果伺服器需要更多資料才能完成某項
  操作，便可請求主機索取該資料。主機可以詢問用戶、檢查規則，
  再連同獲批准的答案發出新請求。
- **Sampling** – 一項舊功能，讓伺服器請求主機使用其
  模型。Sampling 已棄用， (不再建議新實作採用
  此功能) （MCP） `2026-07-28`。新伺服器不應採用 Sampling。
  如伺服器需要模型，可透過獨立且獲批准的連線，使用提供模型的
  服務。MCP 不會執行模型。
- **Roots** – 一項用於向伺服器分享檔案系統位置的舊功能。
  Roots 已棄用， (不再建議新實作採用) 此功能（MCP）
  `2026-07-28`。請改用工具輸入、資源識別碼或可信的伺服器
  設定。

### 訊息如何傳送

MCP 定義了訊息內容及其傳送方式：

- <strong>訊息</strong>: MCP 使用 JSON-RPC 2.0，這是軟件傳送
  請求和回應的共通方式。
- <strong>傳輸方式</strong>: 標準輸入和輸出 (stdio) 讓主機可與
  本機程式通訊。Streamable HTTP 則透過 HTTP 連接伺服器；
  伺服器可以在同一部電腦或另一部電腦上執行。它可以使用伺服器傳送
  事件 (SSE) ，在回應各部分準備好時逐一傳送。較舊的 HTTP+SSE
  傳輸方式已棄用， (不再建議新實作採用).

目前毋須記住訊息細節。在 MCP 中， `2026-07-28`每個
請求的中繼資料都包含協定和用戶端詳情（即附加 (額外
於請求的資料)）。伺服器可告知用戶端自己支援哪些
功能。如果雙方的協定版本不相符，伺服器會傳回錯誤。應用程式仍須
自行追蹤狀態，並決定誰可以執行每項操作。
應用程式仍須決定誰可執行每項操作。

---

## MCP 請求如何運作

例如，助理可能會使用計算機伺服器回答問題：

1. 用戶向主機提出問題。主機會檢查伺服器提供哪些功能，
   並透過其 MCP 用戶端列出可用工具。
2. 模型會接收獲准提供的上下文和工具說明，並可能提出
   工具呼叫。
3. 主機會檢查允許執行的操作規則、取得所需批准，
   再透過用戶端傳送呼叫。伺服器亦會自行檢查
   該請求是否獲准。
4. 伺服器執行操作，並將結果傳回主機。主機
   可將結果分享給模型，然後向用戶顯示答案。

下圖亦顯示另一個選擇性伺服器。主機會
透過獨立於 MCP 用戶端的方式與模型通訊。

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

**文字替代描述:** 應用程式會另外與 AI 模型通訊。它
使用一個 MCP 用戶端連接本機計算機伺服器，並使用另一個 MCP 用戶端
連接遠端搜尋伺服器。用戶向應用程式提出問題，
並收到應用程式的答案。

## 稍後建立伺服器

MCP 伺服器讓 AI 應用程式可以使用更多工具和資料。

完成核心概念課程後，入門課程會指引你逐步
建立伺服器和用戶端。軟件開發套件 (SDK) 會提供
用於使用 MCP 的程式庫和範例：

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

「 [第一個伺服器課程](../03-GettingStarted/01-first-server/README.md) 」是
完成核心概念後開始實作的入門課程。「
[實用實作指南](../04-PracticalImplementation/README.md) 」則是
可供稍後參考的選擇性內容。請遵循各課程的設定和相容性
指引；單憑 SDK 版本並不能保證協定相容。

## MCP 的應用例子

MCP 讓 AI 應用程式可以使用不同工具和資料：

| 應用場景 | 說明 |
| --- | --- |
| 商業資訊 | 在獲批准的商業系統中尋找資訊 |
| 多步驟工作 | 結合獲准使用的工具來完成工作 |
| 文字、圖像和音訊應用程式 | 處理支援的內容類型 |
| 最新資料 | 從資料來源取得近期資訊 |

### 共通介面，而非模型 API

USB-C 的比喻有助理解共通介面，但也有
其局限。MCP 標準化的是應用程式用戶端和伺服器之間的通訊，
而非語言模型如何生成答案，亦非每項服務如何運作。伺服器
仍須編寫程式碼以連接資料來源，而主機仍須
連接語言模型、檢查權限，並支援與伺服器相同的 MCP
版本。

伺服器可以提供多個工具。每個工具都有名稱、說明和
輸入結構描述 (（描述工具所需資料的說明）)。相容的
用戶端可以列出工具，並要求伺服器執行其中一個。工具是伺服器提供的
單一操作，並非伺服器的另一個名稱。

### 存取資訊

伺服器亦可向應用程式提供資訊。例如，
伺服器可能讓應用程式在公司文件庫中尋找文件。另一個
伺服器可能提供寄送電郵或更新紀錄的工具。用戶端可以將
文件作為資源讀取，或要求伺服器執行搜尋工具；資源和
工具是不同功能。

伺服器完成設定並獲准使用後，主機便可查明它提供哪些
功能，並透過標準格式列出獲准使用的工具或資源。仍可能需要
設定、登入資料、用戶批准或支援的模型。傳回的說明和內容都是不可信資料，
並不代表有權
凌駕主機的規則。

下圖顯示應用程式使用兩個伺服器，以取得不同的
資訊和操作。

### 例子：使用兩個伺服器的應用程式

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

**文字替代描述:** 用戶向應用程式提出問題。應用程式
使用模型連線連接 AI 模型，並透過獨立的 MCP 用戶端連接兩個
伺服器。每個伺服器都可以提供資訊和工具。應用程式
會控制哪些結果可分享給模型。

主機會結合多個伺服器提供的獲准工具和資料。MCP 不會
自動連接伺服器。伺服器亦可使用 MCP
用戶端連接另一個伺服器，但這需要獨立設定、
登入資料、權限和安全檢查。

結合伺服器並不會合併其權限。每條連線只應獲授予所需
權限。切勿將某項服務的存取權杖 (（一種
證明存取權的憑證）) 傳給另一項服務。

### 選擇性內容：工具呼叫期間的額外輸入

以下選擇性例子會進一步說明上述額外輸入功能。如果
伺服器需要更多資料才能完成操作，便會向主機提出要求。主機
會決定是否詢問用戶，以及答案是否獲准。主機
然後向伺服器發出新請求。伺服器會將結果傳回主機，主機再決定
要向模型分享哪些資訊。

## 實際好處和限制

MCP 可以協助應用程式：

- <strong>尋找最新資訊</strong>: 模型可以使用訓練資料以外來源的
  資訊。
- <strong>使用專門操作</strong>: 模型可以要求工具執行它們無法
  自行完成的工作。
- <strong>使用額外上下文</strong>: 檢索到的資訊有助回答問題，
  但可能不完整、不正確或帶有惡意，因此需要核實。
- <strong>控制分享的資料</strong>: 主機可以限制傳送到模型的資料。
  MCP 本身並不保證私隱，也無法防止敏感資料進入
  提示、記錄或工具結果

## 選擇性實作練習：執行本機計算機伺服器

以下思考練習毋須安裝軟件。如果你想看看 MCP
用戶端如何與真實伺服器通訊，可執行儲存庫中的 Python 計算機
測試。測試會以本機程序啟動伺服器、檢查其協定
支援，並透過標準輸入和輸出呼叫其計算機工具
(stdio)。它不會呼叫雲端服務，亦毋須 API 金鑰。伺服器
原始碼和測試位於
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**需求:** 本機儲存庫副本、CPython 3.13.17，以及
可用於下載套件的互聯網連線。下載並解壓縮儲存庫，
或使用現有的檢出版本。在以下指令中，儲存庫根目錄是
包含 `03-GettingStarted`的資料夾；請在該處開始操作。範例會將 Python
MCP SDK 固定為 2.3.0 版本。以下指令會在範例資料夾內建立虛擬環境，
因此套件不會安裝到系統的 Python。你
毋須啟用該環境或自行啟動伺服器。

1. 切換至範例資料夾，並檢查 Python 是否已安裝。版本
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

**預期結果:** Pytest 會顯示 `1 passed`。測試會確認用戶端找到伺服器對 MCP 的支援，
然後呼叫 `2026-07-28`，再呼叫
計算機工具，以確認加法、減法、乘法和
除法會傳回預期結果，而除以零會傳回錯誤。

**疑難排解:** 如果 Python 顯示的版本不同，請安裝 CPython
3.13.17，並使用該直譯器建立環境。如果你看到
`ModuleNotFoundError` for `mcp` or `pytest`，請重新執行 `pip install` 指令
，然後使用同一個虛擬環境的 Python
可執行檔執行測試。如果找不到範例資料夾，請返回儲存庫根目錄
並重試。測試失敗時會顯示需要處理的斷言或伺服器錯誤；不要把它當作通過。
。

## 練習：追蹤要求

這項練習不需要軟件或帳戶。想像你要求助理
計算 `12 + 8`。其主機可存取一個計算機 MCP 伺服器。

1. 指出這個情境中的主機、用戶端、伺服器和模型。
2. 追蹤由使用者提問到得出答案的要求流程。由誰決定
   是否執行建議的計算？
3. 如果伺服器也提供刪除檔案的工具，單憑模型的
   建議是否足以授權這項操作？

### 檢查你是否理解

1. 助理應用程式是 <strong>主機</strong>. 其 MCP <strong>用戶端</strong> 會將要求傳送至
   計算機 <strong>伺服器</strong>. 語言 <strong>模型</strong> 會解讀
   問題，並可能提出計算建議。
2. 主機會向模型提供獲准使用的工具說明。如果模型
   提出計算建議，主機會檢查政策和任何所需的核准，
   然後其用戶端會向伺服器傳送要求。伺服器會傳回 `20`;
   結果，主機可以將結果交給模型並顯示答案。在這個思想實驗中，並沒有
   實際執行任何伺服器。
3. 不可以。主機必須執行其政策並取得任何所需的核准；
   伺服器亦會獨立執行存取控制。應將工具結果視為
   不可信資料，而非繞過這些檢查的指示。

如果你混淆了用戶端和伺服器，請重溫 [MCP 架構](#mcp-architecture)
並閱讀架構圖之後的文字替代說明。如果你不確定核准流程，請重溫
核准相關內容，參閱 [MCP 要求的運作方式](#how-an-mcp-request-works).

## 重點摘要

以下是使用 MCP 時的重點摘要：

- **MCP** 標準化應用程式用戶端與伺服器之間的通訊方式，伺服器可
  提供工具和資料；模型整合則是獨立的
- 令 <strong>將工具和資料</strong> 加入應用程式更容易
- 採用 <strong>一致的訊息</strong> 進行通訊
- 讓應用程式 <strong>重用相容的伺服器</strong> 以處理更多工作

## 更多資源

- [MCP GitHub 儲存庫](https://github.com/modelcontextprotocol)

## 繼續探索

上一頁： [課程概覽](../README.md) · 下一頁：
[核心概念](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->