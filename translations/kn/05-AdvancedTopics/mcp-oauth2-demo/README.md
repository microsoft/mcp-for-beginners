# OAuth-ರಕ್ಷಿತ MCP ಶುಭಾಶಯ

ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Java 25 LTS ಬಳಸಿ (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
ಮತ್ತು MCP Java SDK 2.2.0. Spring Boot ಆವೃತ್ತಿಯನ್ನು ಇಲ್ಲಿ ಕಂಡುಹಿಡಿಯಿರಿ [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**ಹಂತ 3 · ಮಧ್ಯಂತರ · ಅಂದಾಜು 60–120 ನಿಮಿಷಗಳು**, ಸೆಟಪ್ ಸಮಯವನ್ನು ಹೊರತುಪಡಿಸಿ,
ಡೌನ್‌ಲೋಡ್‌ಗಳು ಮತ್ತು ಕ್ಲೌಡ್ ಒದಗಿಸುವಿಕೆಯನ್ನು ಹೊರತುಪಡಿಸಿ. ಮೊದಲು ಪೂರ್ಣಗೊಳಿಸಿ [ಮಾಡ್ಯೂಲ್ 02 ಭದ್ರತೆ](../../02-Security/README.md)
ಮತ್ತು [ಸರಳ ದೃಢೀಕರಣ](../../03-GettingStarted/11-simple-auth/README.md).

OAuth ಒಂದು ಸಂರಕ್ಷಿತ ಸಂಪನ್ಮೂಲಕ್ಕಾಗಿ ಪ್ರವೇಶ ಟೋಕನ್ ಪಡೆಯಲು ಕ್ಲೈಂಟ್‌ಗೆ ಅವಕಾಶ ನೀಡುತ್ತದೆ. ಇಲ್ಲಿ
ಸಂಪನ್ಮೂಲವು MCP ಎಂಡ್‌ಪಾಯಿಂಟ್ ಆಗಿದೆ, ಮತ್ತು ಟೋಕನ್‌ನ audience ಆ
ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಗುರುತಿಸುತ್ತದೆ. ಈ ಉದಾಹರಣೆಯು ತನ್ನ ಪರವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಪ್ರೋಗ್ರಾಂಗಾಗಿ
ಕ್ಲೈಂಟ್-ಕ್ರೆಡೆನ್ಶಿಯಲ್ಸ್ ಗ್ರಾಂಟ್ ಬಳಸುತ್ತದೆ; ಬಳಕೆದಾರರು ಸೈನ್ ಇನ್ ಮಾಡುವುದನ್ನು ಇದು ತೋರಿಸುವುದಿಲ್ಲ.
ಪ್ರವೇಶ ಟೋಕನ್ JSON Web Token (JWT)ಆಗಿದೆ: ಇದು ಸಹಿ ಮಾಡಲಾದ ಕ್ಲೇಮ್‌ಗಳ ಸಮೂಹವಾಗಿದ್ದು, ಇದರಲ್ಲಿ ಅದರ
issuer, ಉದ್ದೇಶಿತ audience ಮತ್ತು ಅನುಮತಿಗಳು ಸೇರಿವೆ. scope ಎಂದರೆ ಕ್ಲೈಂಟ್ ವಿನಂತಿಸುವ
ಅನುಮತಿಯನ್ನು ಹೆಸರಿಸುವುದು.

ಟೋಕನ್‌ನ **issuer** ಎಂದರೆ ಟೋಕನ್ ನೀಡುವ authorization server. ಒಂದು
**bearer token** ಅನ್ನು ಕ್ಲೈಂಟ್ ತನ್ನ ಉದ್ದೇಶಿತ ಸಂಪನ್ಮೂಲವನ್ನು ಪ್ರವೇಶಿಸಲು ಒದಗಿಸುತ್ತದೆ,
ಆದ್ದರಿಂದ ಅದನ್ನು ರಹಸ್ಯವಾಗಿಡಿ. ಸಂರಕ್ಷಿತ-ಸಂಪನ್ಮೂಲದ ಮೆಟಾಡೇಟಾ, ಯಾವ ಸಂಪನ್ಮೂಲವನ್ನು
ಸಂರಕ್ಷಿಸಲಾಗಿದೆ ಮತ್ತು ಅದರ authorization server ಎಲ್ಲಿದೆ ಎಂಬುದನ್ನು ಕ್ಲೈಂಟ್‌ಗೆ ತಿಳಿಸುತ್ತದೆ.

> [!WARNING]
> ಇದು ಸ್ಥಳೀಯ ಯಂತ್ರದಿಂದ ಯಂತ್ರಕ್ಕೆ ಕಲಿಯುವ ಮಾದರಿ; ಉತ್ಪಾದನಾ ಗುರುತು ಪೂರೈಕೆದಾರವಲ್ಲ.
> ಕ್ಲೈಂಟ್‌ಗಳು ಮತ್ತು ಟೋಕನ್‌ಗಳನ್ನು ಮೆಮೊರಿಯಲ್ಲಿ ಸಂಗ್ರಹಿಸಲಾಗುತ್ತದೆ, ಮತ್ತು ಸಹಿ ಕೀಗಳು
> ಪ್ರಾರಂಭದ ಸಮಯದಲ್ಲಿ ಬದಲಾಗುತ್ತವೆ. ಹಂಚಿಕೆಯ ಅಥವಾ ಮೂಲ-ನಿಯಂತ್ರಣದಲ್ಲಿರುವ ಕ್ಲೈಂಟ್ ರಹಸ್ಯವನ್ನು ಎಂದಿಗೂ ನಿಯೋಜಿಸಬೇಡಿ.

## ನೀವು ಕಲಿಯುವುದೇನು

- OAuth ಕ್ಲೈಂಟ್ ಕ್ರೆಡೆನ್ಶಿಯಲ್ಸ್ ಗ್ರಾಂಟ್ ಬಳಸಿ ಪ್ರವೇಶ ಟೋಕನ್ ನೀಡಿ.
- RFC 9728 ಬಳಸಿ ಸಂರಕ್ಷಿತ-ಸಂಪನ್ಮೂಲ ಮೆಟಾಡೇಟಾವನ್ನು ಅನ್ವೇಷಿಸಿ.
- RFC 8707 ರ `resource` ಪ್ಯಾರಾಮೀಟರ್ ಬಳಸಿ MCP ಸಂಪನ್ಮೂಲಕ್ಕಾಗಿ ಟೋಕನ್ ವಿನಂತಿಸಿ.
- MCP ವಿನಂತಿಗಳಲ್ಲಿ JWT issuer, audience ಮತ್ತು `mcp.access` scope ಅನ್ನು ಪರಿಶೀಲಿಸಿ.
- ಅಧಿಕೃತ SDK ಮತ್ತು bearer ದೃಢೀಕರಣ ಬಳಸಿ ನೈಜ MCP ಟೂಲ್‌ಗೆ ಕರೆ ಮಾಡಿ.

ಈ `hello` MCP ಟೂಲ್ ಇಲ್ಲಿ ಲಭ್ಯವಿದೆ `/mcp`. ಯಾವುದೇ ಸೆಷನ್ ಅಥವಾ ಪ್ರಾರಂಭದ
ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಇಲ್ಲ. SDK ಪ್ರತಿ ವಿನಂತಿಗೆ ಬೇಕಾದ ಮೆಟಾಡೇಟಾ ಮತ್ತು HTTP ಹೆಡರ್‌ಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ.

## ಸೆಟಪ್

ಇಲ್ಲಿ PowerShell ತೆರೆಯಿರಿ `05-AdvancedTopics\mcp-oauth2-demo`. ಇದನ್ನು ಹೊಂದಿಸಿ
`OAUTH_CLIENT_SECRET` ಮೂಲ ಫೈಲ್‌ಗಳು ಮತ್ತು ಶೆಲ್ ಇತಿಹಾಸದಲ್ಲಿ ಸೇರಿಸದೆ, ವಿಶಿಷ್ಟವಾದ ಸ್ಥಳೀಯ ಮೌಲ್ಯಕ್ಕೆ
ಹೊಂದಿಸಿ. ಪ್ರಾಂಪ್ಟ್‌ನಲ್ಲಿ ಆ ಮೌಲ್ಯವನ್ನು ನಮೂದಿಸಿ:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ;
Spring Boot ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಲೋಡ್ ಮಾಡುವುದಿಲ್ಲ `.env` ಫೈಲ್‌ಗಳನ್ನು.

```powershell
mvn clean verify
```

ಪರೀಕ್ಷೆಗಳು ತಾತ್ಕಾಲಿಕ ಸ್ಥಳೀಯ ರಹಸ್ಯವನ್ನು ಒದಗಿಸುತ್ತವೆ, ಯಾದೃಚ್ಛಿಕ ಸ್ಥಳೀಯ ಪೋರ್ಟ್ ಪ್ರಾರಂಭಿಸುತ್ತವೆ, ಟೋಕನ್ ಪಡೆಯುತ್ತವೆ,
ಮತ್ತು ಶುಭಾಶಯ ಟೂಲ್ ಅನ್ನು ಅನ್ವೇಷಿಸಿ ಕರೆ ಮಾಡಲು ಅಧಿಕೃತ SDK ಬಳಸುತ್ತವೆ.
Azure ಕ್ರೆಡೆನ್ಶಿಯಲ್‌ಗಳು ಅಥವಾ ಬಾಹ್ಯ authorization provider ಯಾವುದನ್ನೂ ಬಳಸುವುದಿಲ್ಲ.
ಬಿಲ್ಡ್‌ನ ಕೊನೆಯಲ್ಲಿ ಕಾಣಿಸಬೇಕಾದದ್ದು `BUILD SUCCESS`. Maven ಅಥವಾ Java ಕಂಡುಬರದಿದ್ದರೆ,
ಮೇಲೆ ಪಟ್ಟಿ ಮಾಡಿರುವ ಆವೃತ್ತಿಗಳನ್ನು ಸ್ಥಾಪಿಸಿ, ಟರ್ಮಿನಲ್ ಅನ್ನು ಮತ್ತೆ ತೆರೆಯಿರಿ; ಬಿಲ್ಡ್ ವಿಫಲವಾದರೆ,
ಸರ್ವರ್ ಕಮಾಂಡ್‌ಗೆ ಮುಂದುವರಿಯುವ ಬದಲು ಮೊದಲ Maven ದೋಷವನ್ನು ಓದಿ.

## ಸ್ಥಳೀಯವಾಗಿ ರನ್ ಮಾಡಿ

ಈ ಡೈರೆಕ್ಟರಿಯಿಂದ, `OAUTH_CLIENT_SECRET` ಹೊಂದಿಸಿರುವಾಗ:

```powershell
mvn spring-boot:run
```

ಸೇವೆಯು ಇದಕ್ಕೆ bind ಆಗುತ್ತದೆ `127.0.0.1:8081`. MCP transport loopback
Host ಮತ್ತು Origin ಹೆಡರ್‌ಗಳನ್ನು ಮಾತ್ರ ಅನುಮತಿಸುತ್ತದೆ. bearer ಟೋಕನ್ ಇಲ್ಲದಿದ್ದರೆ, ಸಂರಕ್ಷಿತ-ಸಂಪನ್ಮೂಲ ಮೆಟಾಡೇಟಾಕ್ಕೆ ಲಿಂಕ್ ಮಾಡುವ
`WWW-Authenticate` challenge ಜೊತೆಗೆ 401 ಹಿಂತಿರುಗುತ್ತದೆ:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

ಮತ್ತೊಂದು PowerShell ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ, ಅದೇ ಸ್ಥಳೀಯ `OAUTH_CLIENT_SECRET`,
ಅನ್ನು ಹೊಂದಿಸಿ; ನಂತರ ಟೋಕನ್ ಅನ್ನು ಫೈಲ್‌ಗೆ ಬರೆಯದೆ ವಿನಂತಿಸಿ:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

authorization server, ಸಂಪನ್ಮೂಲ ಸೂಚಕಗಳು ಇಲ್ಲದಿದ್ದರೆ ಅಥವಾ ಬೇರೆ ಇದ್ದರೆ ತಿರಸ್ಕರಿಸುತ್ತದೆ.
ಸಂಪನ್ಮೂಲ ಸರ್ವರ್ ಈ ಡೆಮೊದ ಕೀಯಿಂದ ಸಹಿ ಮಾಡಲಾದ JWTಗಳನ್ನು ಮಾತ್ರ ಸ್ವೀಕರಿಸುತ್ತದೆ; ಅವುಗಳಲ್ಲಿ
ಕಾನ್ಫಿಗರ್ ಮಾಡಿದ issuer, MCP ಸಂಪನ್ಮೂಲವನ್ನು audience ಆಗಿ ಮತ್ತು ಅಗತ್ಯ scope ಇರಬೇಕು.

`OAuthMcpProtocolTest.java` ಪ್ರತಿ ಅಧಿಕೃತ SDK ವಿನಂತಿಗೂ ಟೋಕನ್ ಜೋಡಿಸುವುದನ್ನು ತೋರಿಸುತ್ತದೆ:
SDK ವಿನಂತಿ:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

ಕರೆ ಮಾಡಿ `client.discover()`, `client.tools().list()`, ನಂತರ
`client.tool("hello").arguments(Map.of()).call()`. ಶುಭಾಶಯವು
`Hello from MCP OAuth2 Demo!`; ಟೂಲ್ ಫಲಿತಾಂಶದಲ್ಲಿ `resultType: "complete"`.
ಸಂಪನ್ಮೂಲಗಳು ಮತ್ತು ಪ್ರಾಂಪ್ಟ್‌ಗಳು ಖಾಲಿಯಾಗಿರುತ್ತವೆ.

ಅದೇ ಮೆಮೊರಿಯಲ್ಲಿರುವ `$token`ಬಳಸಿ, Inspector ಮೂಲಕ ಶುಭಾಶಯವನ್ನು ಪರಿಶೀಲಿಸಿ:
ಈ ಐಚ್ಛಿಕ ಹಂತಕ್ಕೆ Node.js **26.14.0** ಮತ್ತು ನಿರ್ದಿಷ್ಟ Inspector ಪ್ಯಾಕೇಜ್ ಪಡೆಯಲು ನೆಟ್‌ವರ್ಕ್ ಸಂಪರ್ಕದ ಅಗತ್ಯವಿದೆ.
ನಿರ್ದಿಷ್ಟಪಡಿಸಿದ Inspector ಪ್ಯಾಕೇಜ್.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

ಪ್ರೋಟೋಕಾಲ್ ಯುಗವನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ನೀಡಿ, ಟೋಕನ್ ಅನ್ನು ಫೈಲ್‌ಗಳು ಮತ್ತು ಮೂಲ
ನಿಯಂತ್ರಣದಿಂದ ಹೊರಗಿಡಿ. `--stored-auth-only` ಅನಿರೀಕ್ಷಿತ ಸಂವಾದಾತ್ಮಕ ಸೈನ್-ಇನ್ ಆಗುವುದನ್ನು ತಡೆಯುತ್ತದೆ; ಈ
ಕಮಾಂಡ್ ಬ್ರೌಸರ್ OAuth ಬಳಸುವ ಬದಲು bearer ಟೋಕನ್ ಅನ್ನು ನೇರವಾಗಿ ಒದಗಿಸುತ್ತದೆ.
ನಿರೀಕ್ಷಿಸಬೇಕಾದದ್ದು `Hello from MCP OAuth2 Demo!` ಪೂರ್ಣಗೊಂಡ ಟೂಲ್ ಫಲಿತಾಂಶದಲ್ಲಿ. ನಿಮಗೆ
401 ಬಂದರೆ, ಸರ್ವರ್ ಚಾಲನೆಯಲ್ಲಿದೆಯೇ, ಎರಡೂ ಟರ್ಮಿನಲ್‌ಗಳಲ್ಲಿ ಒಂದೇ ರಹಸ್ಯ ಬಳಸುತ್ತಿದ್ದೀರಾ,
ಮತ್ತು ಟೋಕನ್ ಅನ್ನು ಇದಕ್ಕಾಗಿ ವಿನಂತಿಸಿದ್ದೀರಾ ಎಂದು ಪರಿಶೀಲಿಸಿ `http://127.0.0.1:8081/mcp`. ಕೆಲಸ ಮುಗಿದಾಗ ಸರ್ವರ್ ಅನ್ನು ನಿಲ್ಲಿಸಿ
Ctrl+C ಬಳಸಿ.

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಬೇರೆ APIಗಾಗಿ ಪಡೆದ ಪ್ರವೇಶ ಟೋಕನ್ ಇಲ್ಲಿ ಏಕೆ ಸಾಕಾಗುವುದಿಲ್ಲ? ಸರ್ವರ್ ಟೋಕನ್‌ನ audience ಅನ್ನು ತನ್ನದೇ MCP ಸಂಪನ್ಮೂಲದೊಂದಿಗೆ
ಹೋಲಿಸಿ ಪರಿಶೀಲಿಸುತ್ತದೆ. ಈ ಸ್ಥಳೀಯ ಮಾದರಿಯು ಆ ಗಡಿಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ; ಆದರೆ ಉತ್ಪಾದನಾ ಗುರುತು ಸೇವೆಯನ್ನು
ಸ್ಥಾಪಿಸುವುದಿಲ್ಲ.

## ಕಂಟೇನರ್

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

ಕಂಟೇನರ್ Java 25 ಬಳಸುತ್ತದೆ. ಪ್ರಕಟಿತ host ಪೋರ್ಟ್ loopback-ಗೆ ಮಾತ್ರ ಲಭ್ಯವಿರುತ್ತದೆ.
ಕಂಟೇನರ್ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ Maven ಪರೀಕ್ಷೆಗಳಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿದೆ. ಇದನ್ನು ಆ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ರನ್ ಮಾಡಿ
ಅಲ್ಲಿ `OAUTH_CLIENT_SECRET` ಇನ್ನೂ ಹೊಂದಿಸಲಾಗಿರುತ್ತದೆ; Ctrl+C ಬಳಸಿ ನಿಲ್ಲಿಸಿ.

ಸ್ಥಳೀಯ ಅಥವಾ ಐಚ್ಛಿಕ ಕಂಟೇನರ್ ಅಭ್ಯಾಸದ ನಂತರ, ಪ್ರತಿ PowerShell ಟರ್ಮಿನಲ್‌ನಲ್ಲಿರುವ ವೇರಿಯೇಬಲ್‌ಗಳು ಮತ್ತು
ಪರಿಸರ ಸೆಟ್ಟಿಂಗ್ ಅನ್ನು ತೆರವುಗೊಳಿಸಿ:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## ಉತ್ಪಾದನೆ ಮತ್ತು ಸಂವಾದಾತ್ಮಕ ಸೈನ್-ಇನ್

ಸಂವಾದಾತ್ಮಕ ಕ್ಲೈಂಟ್‌ಗಳಿಗಾಗಿ ಬಾಹ್ಯ OAuth 2.1 authorization server ಬಳಸಿ; ಅದರಲ್ಲಿ
authorization code ಜೊತೆಗೆ PKCE, issuer ಪರಿಶೀಲನೆಗಳು, ಶಾಶ್ವತ ಕೀಗಳು, ಕಡಿಮೆ ಅವಧಿಯ
ಸಂಪನ್ಮೂಲಕ್ಕೆ ಬದ್ಧ ಟೋಕನ್‌ಗಳು ಮತ್ತು ನಿರ್ವಹಿತ ಕ್ರೆಡೆನ್ಶಿಯಲ್‌ಗಳು ಇರಲಿ. ಈ ಮಾದರಿಯ ಕ್ಲೈಂಟ್
ಕ್ರೆಡೆನ್ಶಿಯಲ್ಸ್ ಗ್ರಾಂಟ್ ಬ್ರೌಸರ್ ಸೈನ್-ಇನ್, PKCE, CIMD ಅಥವಾ DCR ಅನ್ನು ಅಳವಡಿಸುವುದಿಲ್ಲ.
ಡೈನಾಮಿಕ್ ಕ್ಲೈಂಟ್ ನೋಂದಣಿ (DCR) ಎಂದರೆ ಕ್ಲೈಂಟ್ ಅನ್ನು authorization
server ನಲ್ಲಿ ನೋಂದಾಯಿಸುವುದು. ಈ ಡೆಮೊವು model-provider ಟೋಕನ್‌ಗಳನ್ನು MCP ಸರ್ವರ್‌ಗೆ ಹಾದುಹೋಗಿಸುವುದಿಲ್ಲ.
PKCE, authorization code ಅನ್ನು ಅದನ್ನು ವಿನಂತಿಸಿದ ಕ್ಲೈಂಟ್‌ಗೆ ಬದ್ಧಗೊಳಿಸುತ್ತದೆ; ಅದರ S256
ವಿಧಾನವು SHA-256 ಹ್ಯಾಶ್ ಕಾರ್ಯವನ್ನು ಬಳಸಿ challenge ಸೃಷ್ಟಿಸುತ್ತದೆ. CIMD ಎಂದರೆ
(ಕ್ಲೈಂಟ್ ID ಮೆಟಾಡೇಟಾ ದಾಖಲೆಗಳು) ಪ್ರಕಟಿತ ಮೆಟಾಡೇಟಾ ಮೂಲಕ ಕ್ಲೈಂಟ್ ಅನ್ನು ವಿವರಿಸುವುದು.
ಇದರಲ್ಲಿ [Entra ಪಾಠವು](../mcp-security-entra/README.md) ಸಂವಾದಾತ್ಮಕ
ಪ್ರವಾಹವನ್ನು ಹೆಚ್ಚು ವಿವರವಾಗಿ ವಿವರಿಸುತ್ತದೆ.

ಸ್ಥಳೀಯ ವಿಳಾಸವನ್ನು ಬದಲಾಯಿಸಿದರೆ, ಕಾನ್ಫಿಗರ್ ಮಾಡಿ `DEMO_OAUTH_ISSUER` ಮತ್ತು
`DEMO_OAUTH_RESOURCE` ಟೋಕನ್ ವಿನಂತಿ ಹಾಗೂ ಮೆಟಾಡೇಟಾದೊಂದಿಗೆ ಹೊಂದಿಕೆಯಾಗುವಂತೆ; ಜೊತೆಗೆ
HTTP ಅನುಮತಿ ಪಟ್ಟಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಈ ಪ್ರಕ್ರಿಯೆಯೊಳಗಿನ authorization server ಅನ್ನು ಉತ್ಪಾದನಾ ಸೇವೆಯಾಗಿ ಬಹಿರಂಗಪಡಿಸಬೇಡಿ.
ನೈಜ Entra ID, ಬಾಹ್ಯ ಪೂರೈಕೆದಾರ, Azure ನಿಯೋಜನೆ
ಮತ್ತು ಕಂಟೇನರ್ ಕಾರ್ಯಪ್ರವಾಹಗಳಿಗೆ ಪ್ರತ್ಯೇಕ ಕ್ರೆಡೆನ್ಶಿಯಲ್-ಆಧಾರಿತ ಪರಿಶೀಲನೆ ಅಗತ್ಯವಿದೆ.

ನೋಡಿ [ಪ್ರಸ್ತುತ authorization ಅವಶ್ಯಕತೆಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## ಮುಂದೇನು

**ಹಿಂದಿನದು:** [ಸರಳ ದೃಢೀಕರಣ](../../03-GettingStarted/11-simple-auth/README.md) ·
**ಮುಂದಿನದು:** [Microsoft Entra ID ಮತ್ತು MCP authorization](../mcp-security-entra/README.md).
ಐಚ್ಛಿಕವಾಗಿ ಮುಂದುವರಿದು ನೋಡಲು [Azure ನಿಯೋಜನೆ ವಿನ್ಯಾಸ](./apimoauth.md) ಲಭ್ಯವಿದೆ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->