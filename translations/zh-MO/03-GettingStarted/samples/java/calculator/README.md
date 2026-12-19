# 基本計算器 MCP 服務

> [!NOTE]
> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> 使用 Java 25 LTS (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring Boot 4.1.2、
> Spring AI 2.1.0、MCP Java SDK 2.2.0 及 LangChain4j 1.24.1。
> 此 `MODERN` 傳輸會在以下位置提供獨立的 POST 請求： `/mcp`.

此服務透過 Model Context Protocol 提供基本計算器運算 (MCP) 並使用 Spring Boot 及 WebFlux Streamable HTTP 傳輸。此服務是為初學者學習 MCP 實作而設計的簡單範例。

如需更多資訊，請參閱 [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) 參考文件。

## 您將學到的內容

建立本機計算器伺服器、探索其工具，並區分
離線協定測試與由模型支援的用戶端。

## 先決條件

請先閱讀 [第一個伺服器課程](../../../01-first-server/README.md) 並
安裝 Java 25。需要時，隨附的 Maven wrapper 會下載 Maven。
Inspector 需要 Node.js 26.14.0；可選用的模型用戶端亦需要
Microsoft Foundry 部署及認證資料。

## 概覽

此服務展示：
- 支援 Streamable HTTP 傳輸 (`/mcp` 端點)
- 使用 Spring AI 的 `@Tool` 註解
- 基本計算器功能：
  - 加法、減法、乘法、除法
  - 乘方計算及平方根
  - 取模 (餘數) 及絕對值
  - 用於說明運算的說明功能

## 使用服務

此服務透過 MCP 協定公開以下 API 端點：

- `add(a, b)`：將兩個數字相加
- `subtract(a, b)`：從第一個數字中減去第二個數字
- `multiply(a, b)`：將兩個數字相乘
- `divide(a, b)`：將第一個數字除以第二個數字 (，並檢查除數是否為零)
- `power(base, exponent)`：計算數字的乘方
- `squareRoot(number)`：計算平方根 (，並檢查數字是否為負數)
- `modulus(a, b)`：計算除法的餘數
- `absolute(number)`：計算絕對值
- `help()`：取得可用運算的相關資訊

## 測試用戶端

此範例包含一個簡單的測試用戶端，位於 `com.microsoft.mcp.sample.client` 套件中。 `SDKClient` 類別會示範計算器服務提供的運算。

## 使用 LangChain4j 用戶端

專案在
`com.microsoft.mcp.sample.client.LangChain4jClient` 中包含一個 LangChain4j 範例用戶端，示範如何
將計算器服務與 Microsoft Foundry 模型整合。

### 先決條件

1. 建立 Microsoft Foundry 資源，並部署一個啟用中的模型，例如
   `gpt-5.1`.
2. 設定模型端點、API 金鑰及部署名稱：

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

3. 選擇部署項目前，請查閱
   [Microsoft Foundry 模型退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   。
4. 確保計算器伺服器正在以下位置執行： `localhost:8080`.

### 執行 LangChain4j 用戶端

此範例展示：
- 透過 Streamable HTTP 傳輸連接至計算器 MCP 伺服器 (`http://localhost:8080/mcp`)
- 使用 LangChain4j 建立可運用計算器運算的聊天機械人
- 與已部署的 Microsoft Foundry 模型整合

用戶端會傳送以下範例查詢以展示功能：
1. 計算兩個數字的總和
2. 求出一個數字的平方根
3. 取得有關可用計算器運算的說明資訊

伺服器執行期間，請在此專案目錄中開啟第二個終端機，然後
執行用戶端。用戶端位於測試來源中，因此需要測試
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

查看主控台輸出，了解模型如何使用計算器工具。
回應會因已部署的模型而異。用戶端會記錄請求及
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

`AZURE_OPENAI_DEPLOYMENT` 必須與模型部署時指定的名稱一致，
該名稱可能與底層模型名稱不同。

## 相依項目

此專案需要以下主要相依項目：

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

伺服器會在此處切換至 Streamable HTTP 傳輸： `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## 建置專案

使用 Maven 建置專案：
```bash
./mvnw clean verify
```

在 Windows 上執行 `.\mvnw.cmd clean verify`。測試會啟動一個隨機的迴環
連接埠，並使用 MCP Java SDK 2.2.0 及 LangChain4j 1.24.1 探索並呼叫
每一個計算器工具。
無需雲端認證資料。Microsoft Foundry 即時呼叫是
另一個需要認證資料的步驟。

伺服器會繫結至 `127.0.0.1` 並根據迴環允許清單驗證 Host 和 Origin 標頭。每個請求都會帶有自己的版本及功能。
。

## 執行伺服器

### 使用 Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### 使用 MCP Inspector

MCP Inspector 是與 MCP 服務互動的實用工具。若要搭配此計算器服務使用：

1. **安裝並執行 MCP Inspector** 請在新的終端機視窗中執行：
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. <strong>開啟網頁介面</strong> 方法是按一下應用程式顯示的 URL (通常是 http://localhost:6274)

3. <strong>設定連線</strong>:
   - 將傳輸類型設定為「Streamable HTTP」
   - 將 URL 設定為正在執行的伺服器 MCP 端點： `http://127.0.0.1:8080/mcp`
   - 按一下「Connect」

4. <strong>使用工具</strong>:
   - 按一下「List Tools」以查看可用的計算器運算
   - 選取工具並按一下「Run Tool」以執行運算

以下是 Inspector v0.10.2 的歷史截圖，僅展示 `divide`
結果。其 SSE 傳輸及 `/sse` URL 並非上述目前使用的設定。

![舊版 Inspector 顯示以 1 除以 2，並成功得出 0.50 的結果。](../../../../../../translated_images/zh-MO/tool.c75a0b2380efcf1a.webp)

如要使用目前協定進行確定性的 CLI 檢查，請明確指定協定時代：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

此工具會傳回 `5.00 + 3.00 = 8.00`。其他臨時 Inspector 目標則會
預設使用較舊的協定時代。

### 使用 Docker

此專案包含一個用於容器化部署的 Dockerfile：

1. **建置 Docker 映像檔**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **執行 Docker 容器**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

這將會：
- 使用 Maven 3.9.16 及 Eclipse Temurin 25 建置多階段 Docker 映像檔
- 建立經最佳化的容器映像檔
- 在連接埠 8080 公開服務
- 在容器內啟動 MCP 計算器服務

容器執行後，您可以透過以下位置存取服務： `http://localhost:8080` 。
`SERVER_ADDRESS` 允許轉送容器連接埠；已發布的主機連接埠
仍僅限迴環介面。若要部署至非本機環境，請檢查允許清單及授權設定。
。容器執行與 Maven 測試分開進行。

## 疑難排解

### 常見的模型連線問題

1. <strong>認證錯誤</strong>: 請確認 `AZURE_OPENAI_API_KEY` 屬於由以下項目識別的
   資源： `AZURE_OPENAI_ENDPOINT`.
2. <strong>找不到部署項目</strong>: 請確認 `AZURE_OPENAI_DEPLOYMENT` 完全符合
   Microsoft Foundry 中的部署名稱。
3. <strong>速率限制</strong>: 請檢查部署配額，並在服務傳回的間隔
   之後重試。
4. <strong>計算器連線遭拒</strong>: 請確認伺服器正在連接埠
   8080. LangChain4j 用戶端使用 `localhost`，而伺服器則在以下位置接聽：
   IPv4 迴環介面 (`127.0.0.1`)。如果 `localhost` 在您的電腦上解析為 IPv6，請在啟動 Maven 用戶端之前設定 Java 優先使用 IPv4：
   。

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   在 POSIX shell 中使用
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` 代替。

如需更多協助，請參閱
[LangChain4j 文件](https://github.com/langchain4j/langchain4j) 及
[Microsoft Foundry 文件](https://learn.microsoft.com/azure/ai-foundry/).

## 檢查您的理解

本機測試通過是否需要即時模型部署？不需要。Maven 測試
使用本機測試資料；即時模型呼叫則需要另外提供認證資料並部署模型。

## 摘要

計算器透過本機 Streamable HTTP 公開算術工具。離線
測試會將 MCP 服務與可選用的模型用戶端分開測試。

## 下一步

繼續學習 [您的第一個用戶端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->