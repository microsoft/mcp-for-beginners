# 基本計算器 MCP 服務

> [!NOTE]
> 本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> 為目標。此服務使用 Spring Boot 4.1.2、Spring AI 2.1.0、MCP Java SDK 2.2.0 及 Java 25 LTS。
> 此 `MODERN` 傳輸會在以下位置提供獨立的 POST 請求服務 `/mcp`.

此服務透過 Model Context Protocol 提供基本計算器運算 (MCP) ，並使用 Spring Boot 和 WebFlux Streamable HTTP 傳輸。這是一個簡單範例，適合初學 MCP 實作的初學者。

## 你將學到的內容

建置本機 HTTP 伺服器，並探索或呼叫其計算器工具。

如需更多資訊，請參閱 [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) 參考文件。


## 使用此服務

此服務透過 MCP 協定提供以下工具：

- `add(a, b)`：將兩個數字相加
- `subtract(a, b)`：以第一個數字減去第二個數字
- `multiply(a, b)`：將兩個數字相乘
- `divide(a, b)`：將第一個數字除以第二個數字 (，並檢查除數是否為零)
- `power(base, exponent)`：計算數字的次方
- `squareRoot(number)`：計算平方根 (，並檢查是否為負數)
- `modulus(a, b)`：計算除法的餘數
- `absolute(number)`：計算絕對值
- `help()`：列出可用的計算器運算

## 先決條件

- Java 25 LTS (JDK)，例如 [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2)。隨附的 Maven 包裝程式會下載 Maven 3.9.16。
- [Node.js 26.14.0 LTS](https://nodejs.org/) 用於 `npx`，以測試伺服器
  及 MCP Inspector。

請在此目錄中執行以下指令。

## 相依項目

此專案需要以下主要相依項目：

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

傳輸方式在 `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

伺服器會繫結至 `127.0.0.1`。其 SDK 標頭驗證器只允許迴圈位址
Host 和 Origin 值。它不需要工作階段或初始化
交握：每個請求都會附帶其版本和功能。
此本機範例不會驗證呼叫者；請勿將其公開至網際網絡。

## 建置專案

使用 Maven 包裝程式建置專案：

```bash
./mvnw clean verify
```

在 Windows 上使用 `.\mvnw.cmd clean verify`。測試會啟動一個隨機本機連接埠，
使用官方 SDK 用戶端探索並呼叫全部九個工具，並檢查
線上結果類型、快取政策、版本不符及 Origin 拒絕情況。

## 執行伺服器

### 使用 Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

伺服器會在 `127.0.0.1:8080`上接聽。測試期間請保持伺服器執行，
因為 Inspector 會透過 HTTP 連線至伺服器。請使用
`curl http://127.0.0.1:8080/health`檢查；回應會包含 `"status":"UP"`.

### 使用 MCP Inspector

MCP Inspector 是一個方便與 MCP 服務互動的工具。若要將它用於此計算器服務：

1. **安裝並執行 MCP Inspector** ，並在新的終端機視窗中操作：
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. <strong>開啟網頁使用者介面</strong> ，方法是按一下應用程式顯示的網址 (通常為 http://localhost:6274)

3. <strong>設定連線</strong>:
   - 將傳輸類型設為「Streamable HTTP」
   - 將網址設為正在執行的伺服器 MCP 端點：
     `http://127.0.0.1:8080/mcp`
   - 按一下「Connect」

4. <strong>使用工具</strong>:
   - 按一下「List Tools」以查看可用的計算器運算
   - 選取一項工具，然後按一下「Run Tool」以執行運算

此歷史版本的 Inspector 0.10.2 圖片示範了一次工具呼叫。圖片顯示的是
已棄用的 HTTP+SSE 傳輸，而非上述目前的連線設定。

![較早期的 Inspector 畫面，顯示除法輸入值及成功得出的 0.50 結果。](../../../../../../translated_images/zh-MO/tool.40e180a7b0d0fe20.webp)

### 以 CLI 模式使用 MCP Inspector

伺服器執行時，你也可以從命令列進行測試：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

此 `add` 結果文字為 `5.00 + 3.00 = 8.00`。
Inspector 輸出的其他欄位可能有所不同。

明確傳入 `--protocol-era modern` ：否則，臨時 Inspector 目標會使用較舊的協定版本。Inspector 會正規化其 CLI 輸出；
原始伺服器回應亦會包含
，並由 `resultType: "complete"`自動線上測試涵蓋。
自動線上測試。

## 疑難排解

如果用戶端無法連線，請確認伺服器正在連接埠 8080 上執行。
如果你的 npm 登錄中沒有指定版本的 Inspector 套件，請使用
[原始碼建置指示](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
作為僅限 CLI 的替代方案。

## 檢查你是否理解

使用 Inspector 時，為何要讓 Java 伺服器保持執行？Inspector 會連線至
伺服器現有的 HTTP 端點，而不是啟動伺服器。

## 摘要

本機伺服器透過 Streamable HTTP 提供計算器工具。

## 下一步

繼續閱讀 [你的第一個用戶端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->