# 受 OAuth 保護的 MCP 問候

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Java 25 LTS (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring AI 2.1.0，
以及 MCP Java SDK 2.2.0。請在 [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**階段 3 · 中級 · 預計需時 60–120 分鐘**, 不包括設定、
下載及雲端資源配置。請先完成 [第 02 模組安全性](../../02-Security/README.md)
及 [簡單驗證](../../03-GettingStarted/11-simple-auth/README.md).

OAuth 讓用戶端取得存取權杖，以存取受保護的資源。此處的
資源是 MCP 端點，而權杖的受眾用來識別該
端點。此範例使用用戶端憑證授權，供程式代表自身
行事；不會示範使用者登入。
存取權杖是 JSON Web Token (JWT)：一組經簽署的聲明，包括
其簽發者、預期受眾及權限。範圍用來命名用戶端
要求的權限。

「 <strong>簽發者</strong> 」是簽發權杖的授權伺服器。「
<strong>持有人權杖</strong> 」由用戶端提供，以存取其指定的資源，
因此必須妥善保密。受保護資源中繼資料會告知用戶端哪些資源受到保護，以及如何找到其授權伺服器。
受保護資源中繼資料會告知用戶端哪些資源受到保護，以及如何找到其授權伺服器。

> [!WARNING]
> 這是供本機機器對機器學習使用的範例，並非正式環境的身分識別
> 提供者。用戶端及權杖會儲存在記憶體中，而簽署金鑰會在啟動時更改。
> 切勿部署共用或納入原始碼控制的用戶端密碼。

## 你將學到的內容

- 使用 OAuth 用戶端憑證授權簽發存取權杖。
- 使用 RFC 9728 探索受保護資源中繼資料。
- 使用 RFC 8707 的 `resource` 參數，為 MCP 資源要求權杖。
- 在 MCP 要求中驗證 JWT 簽發者、受眾及 `mcp.access` 範圍。
- 使用官方 SDK 及持有人驗證，呼叫實際的 MCP 工具。

此 `hello` MCP 工具可透過 `/mcp`存取。沒有工作階段或啟動
握手。SDK 會為每個要求提供中繼資料及 HTTP 標頭。

## 設定

在 PowerShell 中開啟 `05-AdvancedTopics\mcp-oauth2-demo`。設定
`OAUTH_CLIENT_SECRET` 為唯一的本機值，並避免將其放入原始碼
檔案及 shell 歷程記錄。在提示時輸入該值：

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
不會使用 Azure 憑證或外部授權提供者。
建置完成時應顯示 `BUILD SUCCESS`。如果找不到 Maven 或 Java，
請安裝上述版本並重新開啟終端機；如果建置失敗，
請先閱讀第一個 Maven 錯誤，再執行伺服器指令。

## 在本機執行

在此目錄中，並設定好 `OAUTH_CLIENT_SECRET` 後：

```powershell
mvn spring-boot:run
```

服務會繫結至 `127.0.0.1:8081`。MCP 傳輸只允許迴環
Host 及 Origin 標頭。缺少持有人權杖時，會傳回 401，並附上
`WWW-Authenticate` 連結至受保護資源中繼資料的挑戰：

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

在另一個 PowerShell 終端機中，設定相同的本機 `OAUTH_CLIENT_SECRET`,
然後要求權杖，且不將其寫入檔案：

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

授權伺服器會拒絕缺少資源指示項或資源指示項不同的要求。
資源伺服器只接受由此示範程式的金鑰簽署、具有
已設定簽發者、以 MCP 資源為受眾並包含所需範圍的 JWT。

`OAuthMcpProtocolTest.java` 示範如何將權杖附加至每個官方
SDK 要求：

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

呼叫 `client.discover()`, `client.tools().list()`，然後
`client.tool("hello").arguments(Map.of()).call()`。問候內容為
`Hello from MCP OAuth2 Demo!`；工具結果包含 `resultType: "complete"`.
資源及提示均為空。

使用相同的記憶體內 `$token`，透過 Inspector 檢查問候內容：
此可選步驟需要 Node.js **26.14.0** 及網絡連線，以取得
指定的 Inspector 套件。

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

明確指定協定世代，並避免將權杖放入檔案及原始碼
控制系統。 `--stored-auth-only` 可避免意外觸發互動式登入；此
指令會直接提供其持有人權杖，而非使用瀏覽器 OAuth。
預期會在已完成的工具結果中看到 `Hello from MCP OAuth2 Demo!` 。如果收到
401，請檢查伺服器是否正在執行、兩個終端機是否使用相同密碼，
以及要求權杖時是否指定了 `http://127.0.0.1:8081/mcp`。完成後，請使用 Ctrl+C
停止伺服器。

## 檢查你是否理解

為甚麼在此處使用面向其他 API 的存取權杖並不足夠？伺服器
會將權杖受眾與其自身的 MCP 資源作比較。本機範例會
驗證此界線，但不會建立正式環境的身分識別服務。

## 容器

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

容器使用 Java 25。發佈的主機連接埠仍只限迴環存取。
容器執行與 Maven 測試分開進行。請在仍設定了
的終端機中 `OAUTH_CLIENT_SECRET` 執行，並使用 Ctrl+C 停止。

完成本機或可選的容器練習後，請在每個 PowerShell 終端機中清除變數及
環境設定：

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## 正式環境及互動式登入

互動式用戶端應使用外部 OAuth 2.1 授權伺服器，並採用
授權碼加 PKCE、簽發者檢查、持久化金鑰、有效期較短且與資源繫結的權杖，以及受管理的憑證。此範例的用戶端
憑證授權不會實作瀏覽器登入、PKCE、CIMD 或 DCR。
憑證授權不會實作瀏覽器登入、PKCE、CIMD 或 DCR。
動態用戶端註冊 (DCR) 會向授權伺服器註冊用戶端。
此示範程式不會將模型提供者的權杖轉交給 MCP 伺服器。
PKCE 會將授權碼繫結至提出要求的用戶端；其 S256
方法會使用 SHA-256 雜湊函數產生挑戰。CIMD
(用戶端 ID 中繼資料文件) 透過已發佈的中繼資料描述用戶端。
「 [Entra 課程](../mcp-security-entra/README.md) 」會更詳細說明互動式
流程。

如要更改本機位址，請將 `DEMO_OAUTH_ISSUER` 及
`DEMO_OAUTH_RESOURCE` 設定為與權杖要求及中繼資料一致，並
檢查 HTTP 允許清單。切勿將此程序內授權伺服器公開為正式環境服務。即時 Entra ID、外部提供者、Azure 部署
及容器流程仍屬於需要憑證的獨立驗證項目。
及容器流程仍屬於需要憑證的獨立驗證項目。

請參閱 [現行授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 接下來

**上一課:** [簡單驗證](../../03-GettingStarted/11-simple-auth/README.md) ·
**下一課:** [Microsoft Entra ID 與 MCP 授權](../mcp-security-entra/README.md).
此 [Azure 部署設計](./apimoauth.md) 是可選的進階延伸內容。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->