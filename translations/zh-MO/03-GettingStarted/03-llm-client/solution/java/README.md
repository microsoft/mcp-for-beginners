# 計算機 LLM 用戶端

> [!NOTE]
> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> 它使用 LangChain4j 1.24.1 和 Spring Boot 4.1.2。用戶端會明確選擇
> `2026-07-28`，因此不會在沒有提示的情況下退回使用舊版交握方式。
> 使用 Spring AI 2.1.0 的 `MODERN` 傳輸方式。

一個示範如何使用 LangChain4j 連接至 MCP (模型上下文協定) 計算機服務，並透過 MiniMax OpenAI 相容 API 進行連線的 Java 應用程式。
LLM 是大型語言模型。工具定義會告訴模型有哪些操作可用，以及這些操作接受哪些
引數。

## 你將學到的內容

將模型連接至計算機伺服器，並檢視其回應。

## 先決條件

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (或使用隨附的 Maven wrapper)
- MiniMax API 金鑰
- 正在執行的 [計算機伺服器](../../../01-first-server/solution/java/README.md)
  位於 `http://127.0.0.1:8080/mcp`

請在此目錄執行命令。向供應商發出的請求可能會產生費用。
範例提示和工具定義會傳送至 MiniMax；如要修改，請使用
非敏感範例。

對於模型建議的每個工具呼叫，請檢視顯示的名稱和引數。
輸入 `y` 以批准該呼叫；輸入任何其他答案，或在沒有互動式
主控台的情況下執行，均會拒絕該呼叫。批准並不代表工具是安全的。

## 取得 API 金鑰

本應用程式使用 MiniMax OpenAI 相容 API。請按照以下步驟取得金鑰和端點：

### 1. 選擇端點
1. 使用 `https://api.minimax.io/v1` 作為全球端點
2. 使用 `https://api.minimaxi.com/v1` 作為中國端點

### 2. 建立 API 金鑰
1. 從你的 MiniMax 帳戶建立 MiniMax API 金鑰
2. 將金鑰保存在安全位置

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

#### 在 macOS 上/Linux：
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## 設定及安裝

1. **複製專案，或切換至專案目錄**

2. <strong>安裝相依項</strong>:
   ```cmd
   mvnw clean install
   ```
   在 macOS 上/Linux：
   ```bash
   ./mvnw clean install
   ```
   或者，如果你已全域安裝 Maven：
   ```cmd
   mvn clean install
   ```

3. <strong>設定環境變數</strong> (請參閱上方的「取得 API 金鑰」一節)

4. **啟動 MCP 計算機服務**:
   在用戶端之前，先啟動已連結的計算機伺服器。其 Streamable HTTP
   端點為 `http://127.0.0.1:8080/mcp`.

## 執行應用程式

在 Windows 上：

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

在 macOS 上/Linux：

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## 應用程式的功能

本應用程式示範與計算機服務進行的三種主要互動：

1. <strong>加法</strong>: 計算 24.5 和 17.3 的總和
2. <strong>平方根</strong>: 計算 144 的平方根
3. <strong>說明</strong>: 顯示可用的計算機函式

## 預期輸出

成功執行時，你應會看到類似以下的輸出：
模型使用的措辭和工具選擇可能有所不同。

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## 疑難排解

### 常見問題

1. **"OPENAI_API_KEY 環境變數未設定"**
   - 設定 `OPENAI_API_KEY` 於執行應用程式的同一個終端機中。
   - 如開啟新的終端機，請在執行應用程式前重新設定。

2. **無法連線至 `127.0.0.1:8080`**
   - 確保 MCP 計算機服務正在 8080 埠上執行
   - 檢查是否有其他服務正在使用 8080 埠

3. **"驗證失敗"**
   - 確認你的 API 金鑰有效
   - 確認 `OPENAI_BASE_URL` 與你打算使用的端點相符

4. **Maven 建置錯誤**
   - 確保使用 Java 25 LTS： `java -version`
   - 嘗試清理建置： `mvnw clean`

### 除錯

如要啟用除錯記錄，執行時請加入以下 JVM 引數：
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

記錄可能包含請求資料；請使用非敏感範例，並在
分享前先檢視。

## 設定

本應用程式的設定如下：

- 使用 `MiniMax-M3.1-Flash` 作為預設值；設定 `MINIMAX_MODEL_ID=MiniMax-M3` 以使用
  其他現行模型
- 保留明確設定的舊版或自訂 `MINIMAX_MODEL_ID` 值；
  可用性視乎你的端點而定
- 連接至 `OPENAI_BASE_URL` （若有設定）；否則使用 `https://api.minimaxi.com/v1` 當 `MINIMAX_REGION=cn_zh`時，或 `https://api.minimax.io/v1` 作為預設值
- 連接至位於 `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- 請求逾時設為 60 秒

## 相依項

本專案使用的主要相依項：
- **LangChain4j**: 用於 AI 整合及工具管理
- **LangChain4j MCP**: 用於 Model Context Protocol 支援
- **LangChain4j OpenAI official**: 用於 MiniMax OpenAI 相容 API 整合
- **Spring Boot**: 用於應用程式框架及相依性注入

## 無雲端憑證的情況下測試

執行 `mvn clean verify` 以針對本機模擬物件執行模型請求測試，
以及一項目前協定 MCP fixture 測試，該測試會執行正式用戶端
工廠。此過程不會發出任何 MiniMax 或 Azure 請求。即時模型呼叫需要你自己的
憑證，且離線測試套件不會驗證這些呼叫。

## 授權

請參閱儲存庫的 [授權條款](../../../../../../LICENSE) 了解詳情。

## 檢查你對內容的理解

離線測試能否證明你的供應商憑證有效？不能。即時呼叫
需要你自己的憑證和可用的部署。

## 摘要

用戶端會將模型連接至 MCP 伺服器提供的計算機工具。

## 下一步

繼續閱讀 [在 VS Code 中使用伺服器](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->