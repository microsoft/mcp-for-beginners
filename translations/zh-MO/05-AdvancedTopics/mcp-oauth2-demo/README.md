# 受 OAuth 保護的 MCP 問候範例

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
請使用 Java 25 LTS (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring AI 2.1.0，
以及 MCP Java SDK 2.2.0。請在 [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**第 3 階段 · 中級 · 預計需時 60–120 分鐘**, 不包括設定、
下載及雲端佈建。請先完成 [模組 02 安全性](../../02-Security/README.md)
及 [簡易驗證](../../03-GettingStarted/11-simple-auth/README.md).

OAuth 讓用戶端取得存取令牌，以存取受保護的資源。此處的
資源是 MCP 端點，而令牌的受眾則識別該
端點。本範例使用用戶端憑證授權方式，供程式代表自身行事；
並未示範使用者登入。
存取令牌是 JSON Web Token (JWT)：一組經簽署的聲明，包括
其簽發者、預定受眾及權限。範圍代表用戶端
請求的權限。

「 <strong>簽發者</strong> 」是簽發令牌的授權伺服器。「
<strong>持有人令牌</strong> 」由用戶端出示，以存取其預定資源，
因此必須保密。受保護資源中繼資料會告知用戶端哪些資源受保護，並指出其授權伺服器的位置。
受保護資源中繼資料會告知用戶端哪些資源受保護，並指出其授權伺服器的位置。

> [!WARNING]
> 這是供本機機器對機器學習使用的範例，並非生產環境的身分識別
> 提供者。用戶端和令牌都儲存在記憶體中，而簽署金鑰會在
> 啟動時變更。切勿部署共用或納入原始碼控制的用戶端密碼。

## 你將學到

- 使用 OAuth 用戶端憑證授權方式簽發存取令牌。
- 使用 RFC 9728 探索受保護資源中繼資料。
- 使用 RFC 8707 的 `resource` 參數，為 MCP 資源請求令牌。
- 在 MCP 請求中驗證 JWT 的簽發者、受眾及 `mcp.access` 範圍。
- 使用官方 SDK 和持有人驗證，呼叫真正的 MCP 工具。

「 `hello` MCP 工具位於 `/mcp`。此處沒有工作階段或啟動握手。
SDK 會提供每個請求所需的中繼資料和 HTTP 標頭。

## 設定

在 `05-AdvancedTopics\mcp-oauth2-demo`中開啟 PowerShell。設定
`OAUTH_CLIENT_SECRET` 為獨一無二的本機值，並避免將其寫入原始碼
檔案或 Shell 記錄。請在提示時輸入該值：

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` 會列出設定；
Spring Boot 不會自動載入 `.env` 檔案。

```powershell
mvn clean verify
```

測試會提供暫時的本機密碼、啟動隨機本機連接埠、取得
令牌，並使用官方 SDK 探索及呼叫問候工具。
不會使用 Azure 憑證或外部授權提供者。
建置應以 `BUILD SUCCESS`結束。如果找不到 Maven 或 Java，
請安裝上述版本並重新開啟終端機；若建置失敗，
請先閱讀第一個 Maven 錯誤，不要繼續執行伺服器命令。

## 在本機執行

在此目錄中，並設定好 `OAUTH_CLIENT_SECRET` ：

```powershell
mvn spring-boot:run
```

服務會繫結至 `127.0.0.1:8081`。MCP 傳輸只允許迴路連接
Host 和 Origin 標頭。若未提供持有人令牌，便會傳回 401，並附上
`WWW-Authenticate` 連至受保護資源中繼資料的挑戰：

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

在另一個 PowerShell 終端機中設定相同的本機 `OAUTH_CLIENT_SECRET`,
值，然後在不將令牌寫入檔案的情況下提出請求：

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

授權伺服器會拒絕缺少或不同的資源指示參數。
資源伺服器只接受以此示範程式金鑰簽署的 JWT，且令牌必須具有
已設定的簽發者、作為受眾的 MCP 資源，以及所需的範圍。

`OAuthMcpProtocolTest.java` 示範如何將令牌附加至每個官方
SDK 請求：

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

呼叫 `client.discover()`, `client.tools().list()`，然後
`client.tool("hello").arguments(Map.of()).call()`。問候內容為
`Hello from MCP OAuth2 Demo!`；工具結果則有 `resultType: "complete"`.
資源和提示均為空。

使用相同的記憶體內 `$token`，透過 Inspector 檢查問候內容：
此可選步驟需要 Node.js **26.14.0** 和網絡連線，以取得
指定的 Inspector 套件。

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

請明確指定協定時代，並避免將令牌存入檔案或原始碼
控制系統。 `--stored-auth-only` 可避免意外觸發互動式登入；此
命令會直接提供持有人令牌，而非使用瀏覽器 OAuth。
預期會在已完成的工具結果中看到 `Hello from MCP OAuth2 Demo!` 。如果收到
401，請檢查伺服器是否正在執行、兩個終端機是否使用相同的密碼，
以及請求令牌時是否指定了 `http://127.0.0.1:8081/mcp`。完成後，請按 Ctrl+C
停止伺服器。

## 檢查你是否理解

為甚麼其他 API 的存取令牌在此處並不足夠？伺服器會將令牌受眾
與其自身的 MCP 資源作比較。本機範例會驗證這個界線，
但不會建立生產環境的身分識別服務。

## 容器

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

容器使用 Java 25。已發佈的主機連接埠只會繫結至迴路位址。
容器執行與 Maven 測試分開進行。請在
仍已設定的終端機中執行，並按 Ctrl+C 停止。 `OAUTH_CLIENT_SECRET` 仍已設定的終端機中執行，並按 Ctrl+C 停止。

完成本機或可選的容器練習後，請在每個 PowerShell 終端機中
清除變數和環境設定：

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## 生產環境及互動式登入

互動式用戶端應使用外部 OAuth 2.1 授權伺服器，並採用
授權碼加 PKCE、簽發者檢查、持久金鑰、有效期較短的
資源綁定令牌，以及受管理的憑證。本範例的用戶端
憑證授權方式並未實作瀏覽器登入、PKCE、CIMD 或 DCR。
動態用戶端註冊 (DCR) 會向授權伺服器
註冊用戶端。此示範不會將模型提供者的令牌轉交至 MCP 伺服器。
PKCE 會將授權碼與請求該碼的用戶端綁定；其 S256
方法會使用 SHA-256 雜湊函數產生挑戰。CIMD
(用戶端 ID 中繼資料文件) 透過已發佈的中繼資料描述用戶端。
請參閱 [Entra 課程](../mcp-security-entra/README.md) ，深入了解互動式
流程。

如要更改本機位址，請將 `DEMO_OAUTH_ISSUER` 和
`DEMO_OAUTH_RESOURCE` 與令牌請求及中繼資料中的設定保持一致，並
檢查 HTTP 允許清單。切勿將此進程內授權伺服器
公開為生產服務。即時 Entra ID、外部提供者、Azure 部署
及容器流程仍須分開進行，並依賴憑證驗證。

請參閱 [目前的授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 接下來

**上一課:** [簡易驗證](../../03-GettingStarted/11-simple-auth/README.md) ·
**下一課:** [Microsoft Entra ID 和 MCP 授權](../mcp-security-entra/README.md).
「 [Azure 部署設計](./apimoauth.md) 」是可選的進階複習內容。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->