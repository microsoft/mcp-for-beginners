# 受 OAuth 保護的 MCP 問候語

本課程使用 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Java 25 LTS (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring AI 2.1.0，
以及 MCP Java SDK 2.2.0。Spring Boot 版本請查看 [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**階段 3 · 中級 · 預計需時 60–120 分鐘**, 不包括設定、
下載及雲端佈建。請先完成 [Module 02 安全性](../../02-Security/README.md)
及 [簡單驗證](../../03-GettingStarted/11-simple-auth/README.md).

OAuth 讓用戶端取得存取權杖，以存取受保護的資源。此處的
資源是 MCP 端點，而權杖的受眾會識別該
端點。此範例使用用戶端憑證授權，以供代表自身行事的程式
使用；不會示範使用者登入。
存取權杖是 JSON Web Token (JWT)：一組經簽署的聲明，包括
其簽發者、預定受眾和權限。範圍會指明用戶端
要求的權限。

「 <strong>簽發者</strong> 」是簽發權杖的授權伺服器。「
<strong>持有人權杖</strong> 」是用戶端用來存取其預定資源的權杖，
因此請妥善保密。受保護資源中繼資料會告知用戶端哪些
資源受到保護，以及在哪裏找到其授權伺服器。

> [!WARNING]
> 這是供本機機器對機器學習使用的範例，並非生產環境的身分識別
> 提供者。用戶端和權杖會儲存在記憶體中，而簽署金鑰會在
> 啟動時變更。切勿部署共用或受原始碼控制的用戶端密碼。

## 你將學到的內容

- 使用 OAuth 用戶端憑證授權簽發存取權杖。
- 使用 RFC 9728 探索受保護資源中繼資料。
- 使用 RFC 8707 的 `resource` 參數，為 MCP 資源要求權杖。
- 驗證 MCP 要求中的 JWT 簽發者、受眾和 `mcp.access` 範圍。
- 使用官方 SDK 和持有人驗證呼叫真正的 MCP 工具。

此 `hello` MCP 工具可於 `/mcp`使用。沒有工作階段或啟動
交握。SDK 會為每個要求提供中繼資料和 HTTP 標頭。

## 設定

在 `05-AdvancedTopics\mcp-oauth2-demo`中開啟 PowerShell。設定
`OAUTH_CLIENT_SECRET` 為一個獨特的本機值，並避免將其存入原始碼
檔案或 Shell 歷程記錄。在提示時輸入該值：

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` 會列出設定；
Spring Boot 不會自動載入 `.env` 檔案。

```powershell
mvn clean verify
```

測試會提供臨時本機密碼、啟動隨機本機連接埠、取得
權杖，並使用官方 SDK 探索及呼叫問候工具。
不會使用 Azure 認證或外部授權提供者。
建置應以 `BUILD SUCCESS`結束。如果找不到 Maven 或 Java，
請安裝上述版本並重新開啟終端機；如果建置失敗，
請先查看第一個 Maven 錯誤，再執行伺服器指令。

## 在本機執行

在此目錄中，並確保已設定 `OAUTH_CLIENT_SECRET` ：

```powershell
mvn spring-boot:run
```

服務會繫結至 `127.0.0.1:8081`。MCP 傳輸只允許迴圈本機
Host 和 Origin 標頭。缺少持有人權杖時會傳回 401，並附有一個
`WWW-Authenticate` 連結至受保護資源中繼資料的挑戰：

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

在另一個 PowerShell 終端機中，設定相同的本機 `OAUTH_CLIENT_SECRET`,
然後要求權杖，不要將其寫入檔案：

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

授權伺服器會拒絕缺少或不同的資源指示符。
資源伺服器只接受以此示範程式金鑰簽署的 JWT，並須符合
已設定的簽發者、作為受眾的 MCP 資源，以及必要範圍。

`OAuthMcpProtocolTest.java` 示範如何在每個官方
SDK 要求中附加權杖：

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

呼叫 `client.discover()`, `client.tools().list()`，然後呼叫
`client.tool("hello").arguments(Map.of()).call()`。問候語為
`Hello from MCP OAuth2 Demo!`；工具結果包含 `resultType: "complete"`.
資源和提示皆為空。

使用相同的記憶體內 `$token`，透過 Inspector 檢查問候語：
此可選步驟需要 Node.js **26.14.0** 和網絡連線，以取得
指定的 Inspector 套件。

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

明確指定通訊協定時代，並避免將權杖存入檔案或原始碼
控制系統。 `--stored-auth-only` 可避免意外觸發互動式登入；此
指令會直接提供其持有人權杖，而非使用瀏覽器 OAuth。
預期會 `Hello from MCP OAuth2 Demo!` 出現在已完成的工具結果中。如果收到
401，請檢查伺服器是否正在執行、兩個終端機是否使用相同密碼，
以及要求的權杖是否適用於 `http://127.0.0.1:8081/mcp`。完成後，請用 Ctrl+C
停止伺服器。

## 檢查你是否理解

為甚麼另一個 API 的存取權杖在此處並不足夠？伺服器
會將權杖受眾與其自身的 MCP 資源進行比對。本機範例
會驗證此界線，但不會建立生產環境的身分識別服務。

## 容器

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

容器使用 Java 25。已發佈的主機連接埠仍只供迴圈本機使用。
容器執行與 Maven 測試分開進行。請在仍設定了
的終端機中 `OAUTH_CLIENT_SECRET` 執行，並以 Ctrl+C 停止。

完成本機或可選的容器練習後，請清除各 PowerShell 終端機中的變數和
環境設定：

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## 生產環境和互動式登入

互動式用戶端請使用外部 OAuth 2.1 授權伺服器，並採用
授權碼加 PKCE、簽發者檢查、持久金鑰、短效
資源繫結權杖，以及受管理的認證。此範例的用戶端
憑證授權並未實作瀏覽器登入、PKCE、CIMD 或 DCR。
動態用戶端註冊 (DCR) 會向授權
伺服器註冊用戶端。此示範不會將模型提供者權杖傳遞至 MCP 伺服器。
PKCE 會將授權碼繫結至提出要求的用戶端；其 S256
方法會使用 SHA-256 雜湊函數衍生挑戰值。CIMD
(用戶端 ID 中繼資料文件) 透過已發佈的中繼資料描述用戶端。
「 [Entra 課程](../mcp-security-entra/README.md) 」會更詳細說明互動式
流程。

如要變更本機地址，請設定 `DEMO_OAUTH_ISSUER` 和
`DEMO_OAUTH_RESOURCE` ，確保與權杖要求及中繼資料一致，並
檢查 HTTP 允許清單。切勿將這個同一處理程序內的授權伺服器公開
為生產服務。即時 Entra ID、外部提供者、Azure 部署
和容器流程，仍須分開進行並依賴認證的驗證。

請參閱 [現行授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 接下來

**上一課:** [簡單驗證](../../03-GettingStarted/11-simple-auth/README.md) ·
**下一課:** [Microsoft Entra ID 和 MCP 授權](../mcp-security-entra/README.md).
「 [Azure 部署設計](./apimoauth.md) 」是可選的進階複習內容。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->