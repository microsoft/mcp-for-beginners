# 受 OAuth 保護的 MCP 問候服務

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Java 25 LTS (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring AI 2.1.0，
以及 MCP Java SDK 2.2.0。請在 [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**階段 3 · 中級 · 預估 60–120 分鐘**, 不含設定、
下載及雲端佈建。請先完成 [第 02 模組：安全性](../../02-Security/README.md)
和 [簡易驗證](../../03-GettingStarted/11-simple-auth/README.md).

OAuth 可讓用戶端取得存取權杖，以存取受保護的資源。此處的
資源是 MCP 端點，而權杖的受眾欄位會識別該
端點。此範例使用用戶端憑證授權流程，代表程式以自身名義
執行；它不會示範使用者登入。
存取權杖是 JSON Web Token (JWT)：一組經簽署的宣告，包括
其簽發者、預期受眾及權限。範圍名稱代表用戶端
要求的權限。

這個 <strong>簽發者</strong> 是簽發權杖的授權伺服器。
<strong>持有人權杖</strong> 由用戶端提供，以存取其預定資源，
因此請妥善保密。受保護資源中繼資料會告知用戶端受保護的是哪個
資源，以及如何找到其授權伺服器。

> [!WARNING]
> 這是本機的機器對機器學習範例，不是正式環境的身分識別
> 提供者。用戶端和權杖儲存在記憶體中，簽署金鑰會在
> 啟動時變更。請勿部署共用或納入原始碼控制的用戶端密碼。

## 您將學到的內容

- 使用 OAuth 用戶端憑證授權流程簽發存取權杖。
- 使用 RFC 9728 探索受保護資源中繼資料。
- 使用 RFC 8707 的 `resource` 參數，為 MCP 資源要求權杖。
- 驗證 JWT 的簽發者、受眾及 `mcp.access` MCP 請求上的範圍。
- 使用官方 SDK 和持有人驗證呼叫實際的 MCP 工具。

此 `hello` MCP 工具位於 `/mcp`。不會進行工作階段或啟動
交握。SDK 會提供每個請求所需的中繼資料和 HTTP 標頭。

## 設定

在 PowerShell 中開啟 `05-AdvancedTopics\mcp-oauth2-demo`。設定
`OAUTH_CLIENT_SECRET` 為唯一的本機值，且不要將其放入原始碼
檔案和 shell 歷程記錄。請在提示字元中輸入該值：

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` 會列出設定；
Spring Boot 不會自動載入 `.env` 檔案。

```powershell
mvn clean verify
```

測試會提供暫時性的本機密碼、啟動隨機本機連接埠、取得
權杖，並使用官方 SDK 探索和呼叫問候工具。
不會使用 Azure 憑證或外部授權提供者。
建置應以 `BUILD SUCCESS`結尾。如果找不到 Maven 或 Java，
請安裝上述版本並重新開啟終端機；如果建置失敗，
請閱讀第一個 Maven 錯誤，而不是繼續執行伺服器命令。

## 在本機執行

在此目錄中，並設定 `OAUTH_CLIENT_SECRET` ：

```powershell
mvn spring-boot:run
```

服務會繫結至 `127.0.0.1:8081`。MCP 傳輸僅允許迴送
Host 和 Origin 標頭。若缺少持有人權杖，會傳回 401，並附上
`WWW-Authenticate` 連結至受保護資源中繼資料的挑戰：

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

在另一個 PowerShell 終端機中，設定相同的本機 `OAUTH_CLIENT_SECRET`,
然後要求權杖，但不要將它寫入檔案：

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

授權伺服器會拒絕缺少或不同的資源指示器。
資源伺服器只接受由此示範金鑰簽署的 JWT，且須具有
已設定的簽發者、作為受眾的 MCP 資源，以及必要範圍。

`OAuthMcpProtocolTest.java` 示範如何在每個官方
SDK 請求中附加權杖：

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

呼叫 `client.discover()`, `client.tools().list()`，接著呼叫
`client.tool("hello").arguments(Map.of()).call()`。問候內容為
`Hello from MCP OAuth2 Demo!`；工具結果包含 `resultType: "complete"`.
資源和提示皆為空。

使用相同的記憶體內 `$token`，透過 Inspector 檢查問候內容：
此選擇性步驟需要 Node.js **26.14.0** 以及網路連線，以取得
指定的 Inspector 套件。

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

明確指定通訊協定版本，並確保權杖不會存入檔案或
原始碼控制。 `--stored-auth-only` 可避免意外觸發互動式登入；此
命令會直接提供持有人權杖，而不使用瀏覽器 OAuth。
請在已完成的工具結果中 `Hello from MCP OAuth2 Demo!` 預期會看到。如果收到
401，請確認伺服器正在執行、兩個終端機使用相同密碼，
而且要求的權杖是用於 `http://127.0.0.1:8081/mcp`。完成後，請以 Ctrl+C
停止伺服器。

## 檢查你的理解

為什麼此處不能使用發給其他 API 的存取權杖？伺服器會
將權杖受眾與自己的 MCP 資源比對。本機範例
會驗證此界線；但不會建立正式環境的身分識別服務。

## 容器

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

容器使用 Java 25。發布的主機連接埠僅限迴送位址。
容器執行與 Maven 測試分開進行。請在仍設定
的終端機中執行，並以 Ctrl+C 停止。 `OAUTH_CLIENT_SECRET` 之後，

完成本機或選擇性的容器練習後，請清除各個 PowerShell 終端機中的變數和
環境設定：

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## 正式環境與互動式登入

互動式用戶端應使用外部 OAuth 2.1 授權伺服器，並採用
含 PKCE 的授權碼流程、簽發者檢查、持久化金鑰、短效
資源綁定權杖，以及受管理的憑證。此範例的用戶端
憑證授權流程不會實作瀏覽器登入、PKCE、CIMD 或 DCR。
動態用戶端註冊 (DCR) 會向授權
伺服器註冊用戶端。此示範不會將模型提供者權杖轉送至 MCP 伺服器。
PKCE 會將授權碼綁定至提出請求的用戶端；其 S256
方法會使用 SHA-256 雜湊函式產生挑戰。CIMD
(用戶端 ID 中繼資料文件) 會透過已發布的中繼資料描述用戶端。
「 [Entra 課程](../mcp-security-entra/README.md) 會更詳細說明互動式
流程。

若要變更本機位址，請將 `DEMO_OAUTH_ISSUER` 和
`DEMO_OAUTH_RESOURCE` 設定為與權杖請求及中繼資料一致，並
檢查 HTTP 允許清單。請勿將此程序內授權伺服器
公開作為正式環境服務。即時 Entra ID、外部提供者、Azure 部署
和容器流程仍須另行進行需要憑證的驗證。

請參閱 [目前的授權需求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 接下來

**上一課:** [簡易驗證](../../03-GettingStarted/11-simple-auth/README.md) ·
**下一課:** [Microsoft Entra ID 和 MCP 授權](../mcp-security-entra/README.md).
「 [Azure 部署設計](./apimoauth.md) 是可選擇進階複習的內容。」

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->