# 基本計算機 MCP 服務

> [!NOTE]
> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> 為目標。使用 Spring Boot 4.1.2、Spring AI 2.1.0、MCP Java SDK 2.2.0 和 Java 25 LTS。
> 此 `MODERN` 傳輸會在以下位址提供獨立的 POST 請求 `/mcp`.

此服務透過 Model Context Protocol 提供基本的計算機操作 (MCP) 並使用 Spring Boot 搭配 WebFlux Streamable HTTP 傳輸。這是為初學 MCP 實作的初學者設計的簡單範例。

## 您將學到什麼

建置本機 HTTP 伺服器，並探索或呼叫其計算機工具。

如需詳細資訊，請參閱 [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) 參考文件。


## 使用此服務

此服務透過 MCP 通訊協定提供下列工具：

- `add(a, b)`：將兩個數字相加
- `subtract(a, b)`：從第一個數字減去第二個數字
- `multiply(a, b)`：將兩個數字相乘
- `divide(a, b)`：將第一個數字除以第二個數字 (，並檢查是否為零)
- `power(base, exponent)`：計算數字的次方
- `squareRoot(number)`：計算平方根 (，並檢查是否為負數)
- `modulus(a, b)`：計算除法的餘數
- `absolute(number)`：計算絕對值
- `help()`：列出可用的計算機操作

## 先決條件

- Java 25 LTS (JDK)，例如 [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2)。內附的 Maven 包裝程式會下載 Maven 3.9.16。
- [Node.js 26.14.0 LTS](https://nodejs.org/) ，用於 `npx`，以測試伺服器
  並搭配 MCP Inspector 使用。

請在此目錄中執行以下命令。

## 相依性

此專案需要以下主要相依性：

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

傳輸方式是在 `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

伺服器會繫結至 `127.0.0.1`。其 SDK 標頭驗證器只允許迴路介面的
Host 和 Origin 值。它不需要工作階段或初始化
交握：每個請求都會帶上其版本和功能。
此本機範例不會驗證呼叫端；請勿公開對外提供。

## 建置專案

使用 Maven 包裝程式建置專案：

```bash
./mvnw clean verify
```

Windows 請使用 `.\mvnw.cmd clean verify`。測試會啟動一個隨機的本機連接埠，
使用官方 SDK 用戶端探索並呼叫全部九種工具，並檢查
線路層級的結果類型、快取原則、版本不符情況和 Origin 拒絕結果。

## 執行伺服器

### 使用 Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

伺服器會在 `127.0.0.1:8080`上接聽。測試期間請保持伺服器執行，
因為 Inspector 會透過 HTTP 連線。請使用
`curl http://127.0.0.1:8080/health`進行檢查；回應中包含 `"status":"UP"`.

### 使用 MCP Inspector

MCP Inspector 是與 MCP 服務互動的實用工具。若要將它用於此計算機服務：

1. **安裝並執行 MCP Inspector** 請在新的終端機視窗中執行：
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **開啟網頁 UI** 點選應用程式顯示的 URL (通常是 http://localhost:6274)

3. <strong>設定連線</strong>:
   - 將傳輸類型設為「Streamable HTTP」
   - 將 URL 設為執行中伺服器的 MCP 端點：
     `http://127.0.0.1:8080/mcp`
   - 點選「Connect」

4. <strong>使用工具</strong>:
   - 點選「List Tools」以查看可用的計算機操作
   - 選取工具並點選「Run Tool」以執行操作

此歷史版本的 Inspector 0.10.2 圖片示範了工具呼叫。畫面顯示的是
已棄用的 HTTP+SSE 傳輸，而非上方目前的連線設定。

![較早版本的 Inspector 畫面，顯示除法輸入值及成功得到的 0.50 結果。](../../../../../../translated_images/zh-TW/tool.40e180a7b0d0fe20.webp)

### 以 CLI 模式使用 MCP Inspector

伺服器執行時，您也可以從命令列進行測試：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

此 `add` 結果文字為 `5.00 + 3.00 = 8.00`。
Inspector 輸出中的其他欄位可能有所不同。

明確傳入 `--protocol-era modern` ：否則，臨時 Inspector 目標會預設使用較舊的通訊協定版本。Inspector 會正規化其 CLI 輸出；
原始伺服器回應也會帶有
，並由 `resultType: "complete"`涵蓋
自動化線路測試。

## 疑難排解

如果用戶端無法連線，請確認伺服器正在連接埠 8080 上執行。
如果您所使用的 npm registry 中沒有指定版本的 Inspector 套件，請參閱
[從原始碼建置的說明](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
以使用僅限 CLI 的替代方式。

## 確認您是否理解

使用 Inspector 時，為什麼要讓 Java 伺服器持續執行？Inspector 會連線至
伺服器現有的 HTTP 端點，而不是啟動伺服器。

## 摘要

本機伺服器透過 Streamable HTTP 提供計算機工具。

## 接下來

繼續閱讀 [您的第一個用戶端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->