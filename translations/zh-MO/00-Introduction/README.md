# Model Context Protocol 簡介 (MCP)

[![可選影片：Model Context Protocol 簡介](../../../translated_images/zh-MO/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

影片並非必看；本書面課程已包含所需資訊。
影片提供英文自動字幕，但其準確度尚未
核實，內容亦可能描述較早期的協定版本。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

AI 助理有時需要查閱文件或計算結果，才能
作答。應用程式如何連接這些功能，而無須
為每項功能分別建立整合？MCP 提供一種通用方式，讓
應用程式與提供這些功能的軟件通訊。

**預計時間:** 概念部分需時 20–40 分鐘，不包括設定。毋須
安裝軟件、建立帳戶、使用 API 金鑰或具備編程經驗，亦可閱讀
課程或完成思考練習。熟悉 AI 助理會有所幫助，
但並非必要。最後的可選本機實踐需另外 45–90 分鐘，
不包括下載套件的時間。

## 學習目標

完成本課程後，你將能夠：

- 解釋 MCP 連接甚麼，以及通用協定有何幫助。
- 在簡單互動中識別主機、客戶端、伺服器及模型。
- 區分工具、資源及提示詞。
- 說明權限及使用者核准在工具請求中的作用。

## 甚麼是 Model Context Protocol？

「 **Model Context Protocol (MCP)** 」是讓 AI <strong>應用程式連接資料及操作的</strong> 開放協定
。 <strong>協定</strong> 是一套訊息交換規則。
「 **大型語言模型 (LLM)** 」是經過訓練、
用以理解及生成語言的模型。「 <strong>工具</strong> 」是應用程式可請求執行的操作，
例如搜尋或計算。MCP <strong>伺服器</strong> 是提供工具或資料的
程式。MCP <strong>客戶端</strong> 是應用程式中向伺服器
發送請求的部分。應用程式介面 (API) 是
讓軟件請求另一個元件功能的方式。LLM 可以
建議採取某項操作，但是否執行，以及要向模型分享哪些
結果，均由應用程式決定。

---

## 通用協定為何重要

隨着 AI 應用程式日益普及，通用協定可令整合更容易
建立、修改及重用。MCP 的幫助包括：

- 為應用程式客戶端與伺服器提供通用介面
- 減少脆弱、只適用於單一情況的自訂方案
- 讓相容的伺服器可在不同主機應用程式中重用

關注
[MCP 官方儲存庫](https://github.com/modelcontextprotocol/modelcontextprotocol)
以了解協定變更及管治資訊。採用開放協定並不保證
所有實作都支援相同版本或可選功能。

## MCP 如何減少重複的整合工作

若沒有通用協定，應用程式可能需要為每項工具或資料來源
分別建立整合。MCP 以通用訊息取代部分重複工作。
每個伺服器仍須自行整合其提供的服務，
相容性及維護工作亦仍然重要。

### 通用協定的優點

| 優點 | 說明 |
| --- | --- |
| 相容性 | 讓不同應用程式通訊的通用方式 |
| 一致性 | 通用訊息格式 |
| 重用 | 伺服器可供獲准使用的主機共用 |
| 開發速度 | 共用程式庫可減少重複的整合工作 |

---

## MCP 架構

MCP 採用 **客戶端－伺服器模型**, 其中：

- **MCP 主機** 是程式碼編輯器或助理等應用程式，負責協調
  模型存取、使用者互動及權限。主機可使用本機模型
  或遠端模型供應商提供的模型。
- **MCP 客戶端** 是主機內的協定元件，負責向
  MCP 伺服器發送請求。
- **MCP 伺服器** 提供工具、資源、提示詞及其他協定功能。

### 伺服器可提供甚麼

- <strong>資源</strong> – 客戶端可讀取的資料，例如文件。
- <strong>提示詞</strong> – 可重用的訊息範本，協助使用者或應用程式
  引導模型。
- <strong>工具</strong> – 客戶端可請求執行的操作，例如搜尋或計算。

以下可選的協定細節並非完成練習所需：

- <strong>額外輸入</strong> – 若伺服器需要更多資料才能完成某項
  操作，可請求主機索取資料。主機可詢問使用者、檢查其規則，
  並在答案獲准後發送新的請求。
- **Sampling** – 一項較早期的功能，讓伺服器請求主機使用其
  模型。Sampling 已棄用， (不再建議在新的
  實作中使用) MCP `2026-07-28`。新的伺服器不應採用 Sampling。
  若伺服器需要模型，可使用另一個經核准的連線，連接至
  提供模型的服務。MCP 不會執行模型。
- **Roots** – 一項較早期的功能，用於與伺服器分享檔案系統位置。
  Roots 已棄用， (不再建議在新的實作中使用) MCP
  `2026-07-28`。請改用工具輸入、資源識別碼或受信任的伺服器
  設定。

### 訊息如何傳送

MCP 既定義訊息，也定義訊息的傳送方式：

- <strong>訊息</strong>: MCP 使用 JSON-RPC 2.0，這是一種常見的軟件訊息
  請求及回應方式。
- <strong>傳輸方式</strong>: 標準輸入及輸出 (stdio) 讓主機與本機程式通訊。
  Streamable HTTP 可透過 HTTP 連接至伺服器；伺服器可在同一部電腦
  或另一部電腦上執行。它可使用伺服器傳送事件
  （server-sent events） (SSE) 在回應準備就緒時分段傳送。較舊的 HTTP+SSE
  傳輸方式已棄用， (不再建議在新的實作中使用).

你暫時毋須記住訊息細節。在 MCP 中， `2026-07-28`每個
請求都會在中繼資料中包含協定及客戶端資料 (附加
在請求上的資訊)。伺服器可告知客戶端其支援哪些
功能。如果雙方的協定版本不符，伺服器會傳回錯誤。應用程式仍須負責追蹤自身
狀態，並決定誰可以執行每項操作。
應用程式仍須負責追蹤自身狀態，並決定誰可以執行每項操作。

---

## MCP 請求如何運作

例如，助理可能會使用計算機伺服器回答問題：

1. 使用者向主機提問。主機會查看伺服器提供哪些功能，
   並透過其 MCP 客戶端列出可用工具。
2. 模型會收到獲准提供的上下文及工具說明，並可能提出
   工具呼叫。
3. 主機會檢查其允許操作的規則、取得所需核准，
   再透過客戶端發送呼叫。伺服器亦會獨立檢查
   該請求是否獲准。
4. 伺服器執行操作並將結果傳回主機。主機
   可將結果提供給模型，然後向使用者顯示答案。

以下示意圖亦顯示一個可選的第二部伺服器。主機
會透過 MCP 客戶端以外的方式與模型通訊。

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
使用一個 MCP 客戶端連接本機計算機伺服器，並使用另一個 MCP 客戶端
連接遠端搜尋伺服器。使用者向應用程式提出問題，
並收到應用程式的答案。

## 稍後建立伺服器

MCP 伺服器讓 AI 應用程式可使用更多工具及資料。

完成核心概念課程後，入門課程會指引你
建立伺服器及客戶端。軟件開發套件 (SDK) 提供
用於使用 MCP 的程式庫及範例：

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

作為 [首個伺服器課程](../03-GettingStarted/01-first-server/README.md) ，是
學完核心概念後的實作入門課程。
[實用實作範例](../04-PracticalImplementation/README.md) 則是
之後可選用的參考資料。請遵循各課程的設定及相容性指引；單憑 SDK 版本並不能保證協定相容。
單憑 SDK 版本並不能保證協定相容。

## MCP 的應用範例

MCP 讓 AI 應用程式可使用不同工具及資料：

| 應用場景 | 說明 |
| --- | --- |
| 商業資訊 | 在獲准使用的商業系統中尋找資訊 |
| 多步驟任務 | 結合獲准使用的工具以完成任務 |
| 文字、圖像及音訊應用程式 | 處理受支援類型的內容 |
| 最新資料 | 從資料來源取得近期資訊 |

### 共用介面，而非模型 API

USB-C 的比喻有助理解共用介面，但也有
其局限。MCP 將應用程式客戶端與伺服器之間的通訊標準化，
但不會規定語言模型如何產生答案，也不會規定所有服務的運作方式。伺服器
仍須以程式碼連接其資料來源，而主機仍須
連接語言模型、檢查權限，並支援與伺服器相同的 MCP
版本。

伺服器可以提供多項工具。每項工具都有名稱、說明及
輸入結構描述 (即對預期輸入資料的說明)。相容的
客戶端可列出工具，並請求伺服器執行其中一項。工具是伺服器提供的單一
操作，並非伺服器的另一種稱呼。

### 存取資訊

伺服器亦可讓應用程式取得資訊。例如，
伺服器可能讓應用程式在公司資料庫中搜尋文件。另一部
伺服器可能提供寄送電郵或更新記錄的工具。客戶端可讀取
作為資源的文件，或請求伺服器執行搜尋工具；資源與
工具是不同的功能。

伺服器完成設定並獲准使用後，主機便可查明它提供哪些
功能，並透過標準格式列出獲准使用的工具或資源。可能仍需要
設定、登入資料、使用者核准或受支援的模型。傳回的說明及內容均屬不受信任的資料，
並不代表可以凌駕主機的規則。
並不代表可以凌駕主機的規則。

以下示意圖展示應用程式使用兩部伺服器，處理不同的
資訊及操作。

### 範例：使用兩部伺服器的應用程式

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
使用模型連線連接 AI 模型，並使用獨立的 MCP 客戶端連接兩部
伺服器。每部伺服器均可提供資訊及工具。應用程式
會控制哪些結果可以分享給模型。

主機會結合多部伺服器提供且獲准使用的工具及資料。MCP 不會
自動連接伺服器彼此。伺服器亦可使用 MCP
客戶端連接另一部伺服器，但這需要另外設定、
登入資料、權限及安全檢查。

結合伺服器不會合併其權限。每個連線只應獲授予
所需的存取權限。切勿將一項服務的存取權杖 (一種用以
證明存取權限的憑證) 傳給另一項服務。

### 可選：工具呼叫期間提供額外輸入

此可選範例會進一步說明上文的額外輸入功能。如果
伺服器缺少資料而無法完成操作，便會向主機索取資料。
主機會決定是否詢問使用者，以及答案是否獲准。
接着，主機會向伺服器發送新請求。伺服器將結果傳回主機，
再由主機決定要向模型分享哪些資訊。

## 實際效益及限制

MCP 可協助應用程式：

- <strong>尋找最新資訊</strong>: 模型可使用訓練資料以外的
  來源資訊。
- <strong>執行專門操作</strong>: 模型可請求工具執行其本身無法
  完成的任務。
- <strong>使用額外上下文</strong>: 取回的資訊有助回答問題，
  但可能不完整、有誤或帶有惡意，必須加以檢查。
- <strong>控制分享的資料</strong>: 主機可限制哪些資料會傳送給模型。
  MCP 本身並不保證私隱，也不能防止敏感資料進入
  提示詞、日誌或工具結果

## 可選實作：執行本機計算機伺服器

以下思考練習毋須安裝軟件。如果你想看看 MCP
客戶端如何與實際伺服器通訊，可執行儲存庫中的 Python 計算機
測試。測試會以本機程序啟動伺服器、檢查其協定
支援情況，並透過標準輸入及輸出呼叫其計算機工具
(stdio)。測試不會呼叫雲端服務，也毋須 API 金鑰。伺服器
原始碼及測試位於
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**必要條件:** 本機儲存庫副本、CPython 3.13.17，以及
可用於下載套件的互聯網連線。下載並解壓縮儲存庫，
或使用現有的檢出版本。在以下指令中，儲存庫根目錄是
包含 `03-GettingStarted`的資料夾；請在該處開始操作。範例會將 Python
MCP SDK 固定為 2.3.0 版本。這些指令會在範例資料夾內建立
虛擬環境，因此套件不會安裝到系統的 Python。你
毋須啟用環境或自行啟動伺服器。

1. 切換至範例資料夾並檢查是否已安裝 Python。版本
   指令應會顯示 `Python 3.13.17`.
2. 建立隔離環境、安裝範例及測試所需的依賴項，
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
客戶端已探索到伺服器支援 MCP `2026-07-28`，然後呼叫伺服器的
計算機工具，以檢查加法、減法、乘法和
除法是否會傳回預期結果，以及除以零是否會傳回錯誤。

**疑難排解:** 如果 Python 顯示不同的版本，請安裝 CPython
3.13.17，並使用該直譯器建立環境。如果您看到
`ModuleNotFoundError` 適用於 `mcp` 或 `pytest`，請重新執行 `pip install` 指令
，然後使用同一個虛擬環境中的 Python
可執行檔執行測試。如果找不到範例資料夾，請返回存放庫根目錄
並重試。測試失敗時會顯示需要處理的斷言或伺服器錯誤；不要
把它當成通過的結果。

## 練習：追蹤請求

此練習不需要軟件或帳戶。想像您請助理
計算 `12 + 8`。助理所在的主機可存取計算機 MCP 伺服器。

1. 找出此情境中的主機、客戶端、伺服器和模型。
2. 追蹤從使用者提問到得出答案的請求流程。由誰決定
   是否執行所提出的計算？
3. 如果伺服器還提供刪除檔案的工具，單憑模型的
   建議就應該授權該操作嗎？

### 檢查您是否理解

1. 助理應用程式是 <strong>主機</strong>. 其 MCP <strong>客戶端</strong> 會傳送
   計算機的請求至 <strong>伺服器</strong>. 語言 <strong>模型</strong> 會解讀
   問題，並可能提出計算建議。
2. 主機會向模型提供獲准使用的工具說明。如果模型
   提出計算建議，主機會檢查政策及任何必要的核准，
   然後由其客戶端將請求傳送至伺服器。伺服器會傳回 `20`;
   主機可以將該結果交給模型，並顯示答案。此思考練習中並沒有
   實際執行任何伺服器。
3. 不可以。主機必須執行其政策並取得任何必要的核准；
   伺服器亦會獨立執行存取控制。請將工具結果視為
   不可信資料，而非繞過這些檢查的指示。

如果您混淆了客戶端和伺服器，請重新閱讀 [MCP 架構](#mcp-architecture)
，並閱讀其圖表後的文字替代說明。如果您不確定核准方面的安排，請查閱
「MCP 請求的運作方式」 [。](#how-an-mcp-request-works).

## 重點摘要

以下是使用 MCP 時的重點摘要：

- **MCP** 標準化應用程式客戶端與伺服器之間的通訊方式，而伺服器
  提供工具和資料；模型整合則是另一回事
- 讓應用程式更容易 <strong>新增工具和資料</strong> 至應用程式
- 採用 <strong>一致的訊息</strong> 進行通訊
- 讓應用程式 <strong>重用相容的伺服器</strong> 以處理更多任務

## 其他資源

- [MCP GitHub 存放庫](https://github.com/modelcontextprotocol)

## 繼續探索

上一頁： [課程概覽](../README.md) · 下一頁：
[核心概念](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->