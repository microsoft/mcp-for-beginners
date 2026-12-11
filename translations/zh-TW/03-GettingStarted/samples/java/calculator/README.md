# 基本計算機 MCP 服務

> [!NOTE]
> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> 使用 Java 25 LTS (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring Boot 4.1.2、
> Spring AI 2.1.0、MCP Java SDK 2.2.0 和 LangChain4j 1.24.1。
> 此 `MODERN` 傳輸會以獨立的 POST 請求提供服務，端點位於 `/mcp`.

此服務透過 Model Context Protocol 提供基本計算機運算 (MCP) ，並使用 Spring Boot 搭配 WebFlux Streamable HTTP 傳輸。這是為了讓初學者了解 MCP 實作而設計的簡易範例。

如需詳細資訊，請參閱 [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) 參考文件。

## 您將學到的內容

建置本機計算機伺服器、探索其工具，並區分
離線通訊協定測試與模型支援用戶端。

## 必要條件

請先閱讀 [第一個伺服器課程](../../../01-first-server/README.md) 並
安裝 Java 25。必要時，隨附的 Maven wrapper 會下載 Maven。
Inspector 需要 Node.js 26.14.0；選用的模型用戶端也需要
Microsoft Foundry 部署和認證資訊。

## 概觀

此服務展示以下功能：
- 支援 Streamable HTTP 傳輸 (`/mcp` 端點)
- 使用 Spring AI 的 `@Tool` 註解自動註冊工具
- 基本計算機功能：
  - 加法、減法、乘法、除法
  - 次方計算和平方根
  - 取模 (餘數) 和絕對值
  - 提供運算說明的說明函式

## 使用此服務

此服務透過 MCP 通訊協定公開以下 API 端點：

- `add(a, b)`：將兩個數字相加
- `subtract(a, b)`：以第一個數字減去第二個數字
- `multiply(a, b)`：將兩個數字相乘
- `divide(a, b)`：以第一個數字除以第二個數字 (，並檢查除數是否為零)
- `power(base, exponent)`：計算數字的次方
- `squareRoot(number)`：計算平方根 (，並檢查是否為負數)
- `modulus(a, b)`：計算除法的餘數
- `absolute(number)`：計算絕對值
- `help()`：取得可用運算的資訊

## 測試用戶端

專案的 `com.microsoft.mcp.sample.client` 套件中包含簡易測試用戶端。此 `SDKClient` 類別會示範計算機服務提供的運算。

## 使用 LangChain4j 用戶端

專案在
`com.microsoft.mcp.sample.client.LangChain4jClient` 中包含 LangChain4j 範例用戶端，示範如何
將計算機服務與 Microsoft Foundry 模型整合。

### 必要條件

1. 建立 Microsoft Foundry 資源，並部署使用中的模型，例如
   `gpt-5.1`.
2. 設定模型端點、API 金鑰和部署名稱：

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   在 PowerShell 中使用：

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. 選擇部署之前，請先查看
   [Microsoft Foundry 模型退役時程](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   。
4. 確認計算機伺服器正在以下位址執行： `localhost:8080`.

### 執行 LangChain4j 用戶端

此範例示範：
- 透過 Streamable HTTP 傳輸連線至計算機 MCP 伺服器 (`http://localhost:8080/mcp`)
- 使用 LangChain4j 建立能運用計算機運算的聊天機器人
- 與已部署的 Microsoft Foundry 模型整合

用戶端會傳送以下範例查詢來展示功能：
1. 計算兩個數字的總和
2. 計算數字的平方根
3. 取得可用計算機運算的說明資訊

伺服器執行期間，請在此專案目錄中開啟第二個終端機，並
執行用戶端。用戶端位於測試原始碼中，因此需要測試
類別路徑：

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

在 PowerShell 中使用：

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

查看主控台輸出，了解模型如何使用計算機工具。
回應會依部署的模型而有所不同。用戶端會記錄請求和
回應，因此請勿分享包含敏感資訊的記錄。

### Microsoft Foundry 模型設定

LangChain4j 用戶端使用 Microsoft Foundry 提供的 Azure OpenAI v1 相容端點：
Microsoft Foundry：

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` 必須與模型
部署時指定的名稱相符；此名稱可能與底層模型名稱不同。

## 相依性

此專案需要以下重要相依性：

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

伺服器會在 `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## 建置專案

使用 Maven 建置專案：
```bash
./mvnw clean verify
```

在 Windows 上執行 `.\mvnw.cmd clean verify`。測試會啟動隨機的迴圈位址
連接埠，並使用 MCP Java SDK 2.2.0 和 LangChain4j 1.24.1 探索並呼叫
所有計算機工具。
不需要雲端認證資訊。Microsoft Foundry 即時呼叫是
獨立且需要認證資訊的步驟。

伺服器會繫結至 `127.0.0.1` 並根據允許清單驗證 Host 和 Origin 標頭。每個請求都會帶有自己的版本和功能。
。

## 執行伺服器

### 使用 Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### 使用 MCP Inspector

MCP Inspector 是與 MCP 服務互動的實用工具。若要搭配此計算機服務使用：

1. **安裝並執行 MCP Inspector** ：請在新的終端機視窗中執行
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **開啟 Web UI** ：點選應用程式顯示的 URL (通常為 http://localhost:6274)

3. <strong>設定連線</strong>:
   - 將傳輸類型設為「Streamable HTTP」
   - 將 URL 設為執行中伺服器的 MCP 端點： `http://127.0.0.1:8080/mcp`
   - 點選「Connect」

4. <strong>使用工具</strong>:
   - 點選「List Tools」以查看可用的計算機運算
   - 選取工具並點選「Run Tool」以執行運算

以下 Inspector v0.10.2 舊版截圖僅展示 `divide`
結果。其 SSE 傳輸和 `/sse` URL 並非上述目前設定。

![舊版 Inspector 顯示以 1 除以 2，並成功得到 0.50 的結果。](../../../../../../translated_images/zh-TW/tool.c75a0b2380efcf1a.webp)

若要透過確定性的目前通訊協定 CLI 檢查，請明確指定通訊協定年代：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

此工具會傳回 `5.00 + 3.00 = 8.00`。其他臨時的 Inspector 目標則會
預設使用較舊的通訊協定年代。

### 使用 Docker

此專案包含用於容器化部署的 Dockerfile：

1. **建置 Docker 映像檔**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **執行 Docker 容器**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

這會：
- 使用 Maven 3.9.16 和 Eclipse Temurin 25 建置多階段 Docker 映像檔
- 建立最佳化的容器映像檔
- 在連接埠 8080 公開服務
- 在容器內啟動 MCP 計算機服務

容器啟動後，您可以透過 `http://localhost:8080` 存取此服務。
`SERVER_ADDRESS` 允許容器連接埠轉送；已發布的主機連接埠
仍僅限迴圈位址存取。若要部署至非本機環境，請檢查允許清單和授權設定。
容器執行與 Maven 測試彼此獨立。

## 疑難排解

### 常見的模型連線問題

1. <strong>驗證錯誤</strong>: 請確認 `AZURE_OPENAI_API_KEY` 屬於由
   識別的資源。 `AZURE_OPENAI_ENDPOINT`.
2. <strong>找不到部署</strong>: 請確認 `AZURE_OPENAI_DEPLOYMENT` 完全符合
   Microsoft Foundry 中的部署名稱。
3. <strong>速率限制</strong>: 請查看部署配額，並在服務傳回的
   間隔後重試。
4. <strong>無法連線至計算機</strong>: 請確認伺服器正在連接埠
   8080. LangChain4j 用戶端使用 `localhost`，而伺服器則在
   IPv4 迴圈位址 (`127.0.0.1`)上接聽。如果 `localhost` 在您的電腦上
   解析為 IPv6，請在啟動 Maven 用戶端前，設定 Java 優先使用 IPv4：

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   在 POSIX shell 中使用
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` 取代。

如需更多協助，請參閱
[LangChain4j 文件](https://github.com/langchain4j/langchain4j) 和
[Microsoft Foundry 文件](https://learn.microsoft.com/azure/ai-foundry/).

## 確認您是否了解

本機測試通過是否需要即時模型部署？不需要。Maven 測試
使用本機測試資料；即時模型呼叫則需要另外提供認證資訊並部署模型。

## 摘要

計算機透過本機 Streamable HTTP 公開算術工具。離線
測試會將 MCP 服務與選用的模型用戶端分開測試。

## 接下來

接著閱讀 [您的第一個用戶端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->