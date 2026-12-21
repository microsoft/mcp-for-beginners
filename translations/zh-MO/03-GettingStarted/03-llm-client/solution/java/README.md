# 計算機 LLM 用戶端

> [!NOTE]
> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> 本課程使用 LangChain4j 1.24.1 和 Spring Boot 4.1.2。用戶端會明確選用
> `2026-07-28`，因此絕不會在未提示的情況下退回使用舊版握手方式。
> 啟動第 1 章的伺服器，使用 Spring AI 2.1.0 的 `MODERN` 傳輸方式。

一個 Java 應用程式，示範如何使用 LangChain4j 連線至 MCP (模型上下文協定) 計算機服務，並透過 MiniMax 的 OpenAI 相容 API 使用該服務。
LLM 是大型語言模型。工具定義會告知模型有哪些
操作可用，以及這些操作接受哪些引數。

## 你將學到

將模型連線至計算機伺服器，並檢視其回應。

## 先決條件

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (或使用隨附的 Maven 包裝程式)
- MiniMax API 金鑰
- 正在執行的 [計算機伺服器](../../../01-first-server/solution/java/README.md)
  位於 `http://127.0.0.1:8080/mcp`

請在此目錄中執行指令。向服務供應商發出的請求可能會產生費用。
範例提示和工具定義會傳送至 MiniMax；如要修改，請使用
不含敏感資料的範例。

對於模型建議的每個工具呼叫，請檢查顯示的名稱和引數。
輸入 `y` 以批准；任何其他回覆，或在沒有互動式
主控台的情況下執行，都會拒絕該呼叫。批准並不代表工具是安全的。

## 取得 API 金鑰

此應用程式使用 MiniMax 的 OpenAI 相容 API。請按照以下步驟取得金鑰和端點：

### 1. 選擇端點
1. 使用 `https://api.minimax.io/v1` 作為全球端點
2. 使用 `https://api.minimaxi.com/v1` 作為中國端點

### 2. 建立 API 金鑰
1. 透過你的 MiniMax 帳戶建立 MiniMax API 金鑰
2. 將金鑰妥善保存在安全位置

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

1. <strong>複製或前往專案目錄</strong>

2. <strong>安裝依賴項</strong>:
   ```cmd
   mvnw clean install
   ```
   在 macOS 上/Linux：
   ```bash
   ./mvnw clean install
   ```
   或者，如果你已在全域安裝 Maven：
   ```cmd
   mvn clean install
   ```

3. <strong>設定環境變數</strong> (請參閱上文的「取得 API 金鑰」一節)

4. **啟動 MCP 計算機服務**:
   啟動用戶端前，先啟動連結的計算機伺服器。其 Streamable HTTP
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

此應用程式示範與計算機服務進行的三種主要互動：

1. <strong>加法</strong>: 計算 24.5 和 17.3 的總和
2. <strong>平方根</strong>: 計算 144 的平方根
3. <strong>說明</strong>: 顯示可用的計算機功能

## 預期輸出

成功執行時，你應會看到類似以下的輸出：
模型的措辭和工具選擇可能有所不同。

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## 疑難排解

### 常見問題

1. **"OPENAI_API_KEY 環境變數尚未設定"**
   - 請在執行應用程式的同一個終端機中設定 `OPENAI_API_KEY` 。
   - 如果你開啟新的終端機，請在執行應用程式前再次設定。

2. **連線遭拒： `127.0.0.1:8080`**
   - 請確保 MCP 計算機服務正在連接埠 8080 上執行
   - 檢查是否有其他服務正在使用連接埠 8080

3. **"驗證失敗"**
   - 請確認 API 金鑰有效
   - 請檢查 `OPENAI_BASE_URL` 是否與你打算使用的端點相符

4. **Maven 建置錯誤**
   - 請確保使用 Java 25 LTS： `java -version`
   - 嘗試清理建置： `mvnw clean`

### 偵錯

如要啟用偵錯記錄，執行時請加入以下 JVM 引數：
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

記錄可能包含請求資料；請使用不含敏感資料的範例，並在分享前
先檢查記錄內容。

## 設定

此應用程式的設定如下：

- 預設使用 `MiniMax-M3.1-Flash` ；設定 `MINIMAX_MODEL_ID=MiniMax-M3` 以使用
  其他目前可用的模型
- 保留明確設定的舊版或自訂 `MINIMAX_MODEL_ID` 值；
  是否可用取決於你的端點
- 連線至 `OPENAI_BASE_URL` （如已設定）；否則在 `https://api.minimaxi.com/v1` 時使用 `MINIMAX_REGION=cn_zh`，否則 `https://api.minimax.io/v1` 為預設值
- 連線至以下位置的 MCP 服務： `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- 請求逾時設為 60 秒

## 依賴項

此專案使用的主要依賴項：
- **LangChain4j**: 用於 AI 整合和工具管理
- **LangChain4j MCP**: 用於模型上下文協定支援
- **LangChain4j OpenAI 官方整合**: 用於整合 MiniMax OpenAI 相容 API
- **Spring Boot**: 用於應用程式框架和依賴注入

## 不使用雲端憑證進行測試

執行 `mvn clean verify` 以針對本機模擬物件執行模型請求測試，
以及一項使用目前協定的 MCP 測試裝置測試，該測試會執行正式環境用戶端
工廠。測試不會向 MiniMax 或 Azure 發出請求。即時模型呼叫需要你
自行提供憑證，而離線測試套件無法證明其有效。

## 授權條款

請參閱儲存庫中的 [授權條款](../../../../../../LICENSE) 以了解詳情。

## 測試你對內容的理解

離線測試能否證明你的服務供應商憑證有效？不能。即時呼叫
需要你自行提供憑證，並且要有可用的部署。

## 摘要

此用戶端會將模型連線至 MCP 伺服器提供的計算機工具。

## 下一步

繼續學習 [在 VS Code 中使用伺服器](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->