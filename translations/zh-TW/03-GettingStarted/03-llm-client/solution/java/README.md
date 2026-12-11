# 計算機 LLM 用戶端

> [!NOTE]
> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> 它使用 LangChain4j 1.24.1 和 Spring Boot 4.1.2。用戶端會明確選擇
> `2026-07-28`，因此絕不會在未告知的情況下退回舊版交握方式。
> 請使用 Spring AI 2.1.0 的 `MODERN` 傳輸方式啟動第 1 章的伺服器。

一個 Java 應用程式，示範如何使用 LangChain4j 連接至 MCP (（模型脈絡協定）) 計算機服務，並透過 MiniMax OpenAI 相容 API 進行操作。
LLM 是大型語言模型。工具定義會告訴模型有哪些
可用的操作，以及這些操作接受哪些引數。

## 學習目標

將模型連接至計算機伺服器，並檢視其回應。

## 先決條件

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (或使用隨附的 Maven 包裝程式)
- MiniMax API 金鑰
- 正在執行的 [計算機伺服器](../../../01-first-server/solution/java/README.md)
  位於 `http://127.0.0.1:8080/mcp`

請在此目錄中執行指令。向服務提供者送出的請求可能會產生費用。
範例提示和工具定義會傳送至 MiniMax；若要變更內容，請使用
非敏感範例。

對於模型建議的每個工具呼叫，請檢查顯示的名稱和引數。
輸入 `y` 以核准該呼叫；輸入其他任何內容，或在沒有互動式
主控台的情況下執行，都會拒絕該呼叫。核准並不代表工具是安全的。

## 取得 API 金鑰

此應用程式使用 MiniMax OpenAI 相容 API。請依照下列步驟取得金鑰和端點：

### 1. 選擇端點
1. 使用 `https://api.minimax.io/v1` 作為全球端點
2. 使用 `https://api.minimaxi.com/v1` 作為中國端點

### 2. 建立 API 金鑰
1. 從你的 MiniMax 帳戶建立 MiniMax API 金鑰
2. 將金鑰妥善保存在安全的地方

### 3. 設定環境變數

#### 在 Windows 上 (命令提示字元):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### 在 Windows 上 (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### 在 macOS/Linux 上：
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## 設定與安裝

1. <strong>複製專案或切換至專案目錄</strong>

2. <strong>安裝相依項目</strong>:
   ```cmd
   mvnw clean install
   ```
   在 macOS/Linux 上：
   ```bash
   ./mvnw clean install
   ```
   或者，如果已全域安裝 Maven：
   ```cmd
   mvn clean install
   ```

3. <strong>設定環境變數</strong> (請參閱上方的「取得 API 金鑰」一節)

4. **啟動 MCP 計算機服務**:
   請先啟動連結的計算機伺服器，再啟動用戶端。其 Streamable HTTP
   端點為 `http://127.0.0.1:8080/mcp`.

## 執行應用程式

在 Windows 上：

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

在 macOS/Linux 上：

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## 應用程式的功能

此應用程式示範與計算機服務的三種主要互動：

1. <strong>加法</strong>: 計算 24.5 和 17.3 的總和
2. <strong>平方根</strong>: 計算 144 的平方根
3. <strong>說明</strong>: 顯示可用的計算機函式

## 預期輸出

成功執行時，應會看到類似以下的輸出：
模型使用的措辭和選擇的工具可能會有所不同。

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## 疑難排解

### 常見問題

1. **"OPENAI_API_KEY 環境變數未設定"**
   - 請在執行應用程式的同一個終端機中設定 `OPENAI_API_KEY` 。
   - 如果開啟新的終端機，請在執行應用程式前再次設定。

2. **連線遭拒： `127.0.0.1:8080`**
   - 確認 MCP 計算機服務正在連接埠 8080 上執行
   - 檢查是否有其他服務正在使用連接埠 8080

3. **"驗證失敗"**
   - 確認你的 API 金鑰有效
   - 確認 `OPENAI_BASE_URL` 符合你預計使用的端點

4. **Maven 建置錯誤**
   - 確認你使用的是 Java 25 LTS： `java -version`
   - 嘗試清除建置結果： `mvnw clean`

### 偵錯

若要啟用偵錯記錄，請在執行時加入下列 JVM 引數：
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

記錄可能包含請求資料；請使用非敏感範例，並在分享前
檢查記錄內容。

## 組態

此應用程式的設定如下：

- 預設使用 `MiniMax-M3.1-Flash` ；設定 `MINIMAX_MODEL_ID=MiniMax-M3` 以使用
  其他目前可用的模型
- 保留明確設定的舊版或自訂 `MINIMAX_MODEL_ID` 值；
  是否可用取決於你的端點
- 連線至 `OPENAI_BASE_URL` （若已設定）；否則使用 `https://api.minimaxi.com/v1` （若有設定），或 `MINIMAX_REGION=cn_zh`；若未設定 `https://api.minimax.io/v1` 則使用預設值
- 連線至位於 `http://127.0.0.1:8080/mcp` (的 MCP 服務（Streamable HTTP）)
- 請求逾時設為 60 秒

## 相依項目

本專案使用的主要相依項目：
- **LangChain4j**: 用於 AI 整合和工具管理
- **LangChain4j MCP**: 提供模型脈絡協定支援
- **LangChain4j OpenAI official**: 用於整合 MiniMax OpenAI 相容 API
- **Spring Boot**: 用作應用程式架構並提供相依性注入

## 在沒有雲端憑證的情況下進行測試

執行 `mvn clean verify` 以使用本機模擬項目執行模型請求測試，
以及一項目前協定的 MCP 測試替身測試，用來測試正式環境用戶端
工廠。測試不會呼叫 MiniMax 或 Azure。即時模型呼叫需要你自己的
憑證，且離線測試套件無法證明其可正常運作。

## 授權條款

請參閱儲存庫中的 [授權條款](../../../../../../LICENSE) 以瞭解詳細資訊。

## 確認你是否理解

離線測試能證明你的服務提供者憑證可正常運作嗎？不能。即時呼叫
需要你自己的憑證，以及可用的部署。

## 摘要

此用戶端會將模型連接至 MCP 伺服器提供的計算機工具。

## 下一步

繼續閱讀 [使用 VS Code 中的伺服器](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->