# OAuth-ਸੁਰੱਖਿਅਤ MCP ਗ੍ਰੀਟਿੰਗ

ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Java 25 LTS ਵਰਤੋ (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
ਅਤੇ MCP Java SDK 2.2.0। Spring Boot ਦਾ ਵਰਜਨ [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**ਪੜਾਅ 3 · ਦਰਮਿਆਨਾ · ਅੰਦਾਜ਼ਨ 60–120 ਮਿੰਟ**, ਸੈੱਟਅੱਪ ਤੋਂ ਇਲਾਵਾ,
ਡਾਊਨਲੋਡਾਂ ਅਤੇ ਕਲਾਉਡ ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ ਲਈ। ਪਹਿਲਾਂ ਪੂਰਾ ਕਰੋ [ਮੋਡੀਊਲ 02 ਸੁਰੱਖਿਆ](../../02-Security/README.md)
ਅਤੇ [ਸਧਾਰਨ ਪ੍ਰਮਾਣੀਕਰਨ](../../03-GettingStarted/11-simple-auth/README.md).

OAuth, ਕਲਾਇੰਟ ਨੂੰ ਸੁਰੱਖਿਅਤ ਸਰੋਤ ਲਈ ਐਕਸੈੱਸ ਟੋਕਨ ਪ੍ਰਾਪਤ ਕਰਨ ਦਿੰਦਾ ਹੈ। ਇੱਥੇ
ਸਰੋਤ MCP ਐਂਡਪੌਇੰਟ ਹੈ, ਅਤੇ ਟੋਕਨ ਦਾ audience ਉਸ
ਐਂਡਪੌਇੰਟ ਦੀ ਪਛਾਣ ਕਰਦਾ ਹੈ। ਇਸ ਉਦਾਹਰਨ ਵਿੱਚ ਆਪਣੇ ਵੱਲੋਂ ਕੰਮ ਕਰਨ ਵਾਲੇ ਪ੍ਰੋਗਰਾਮ ਲਈ
client-credentials grant ਵਰਤਿਆ ਗਿਆ ਹੈ; ਇਹ ਵਰਤੋਂਕਾਰ ਵੱਲੋਂ ਸਾਈਨ ਇਨ ਕਰਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਨਹੀਂ ਦਿਖਾਉਂਦੀ।
ਐਕਸੈੱਸ ਟੋਕਨ ਇੱਕ JSON Web Token (JWT)ਹੈ: claims ਦਾ ਦਸਤਖ਼ਤ ਕੀਤਾ ਸਮੂਹ, ਜਿਸ ਵਿੱਚ
ਇਸਦਾ ਜਾਰੀਕਰਤਾ, ਮਨਚਾਹਿਆ audience ਅਤੇ ਅਨੁਮਤੀਆਂ ਸ਼ਾਮਲ ਹਨ। ਇੱਕ scope ਉਸ ਅਨੁਮਤੀ ਦਾ ਨਾਮ ਹੈ
ਜਿਸਦੀ ਕਲਾਇੰਟ ਬੇਨਤੀ ਕਰਦਾ ਹੈ।

ਇੱਥੇ **ਜਾਰੀਕਰਤਾ** ਉਹ authorization server ਹੈ ਜੋ ਟੋਕਨ ਜਾਰੀ ਕਰਦਾ ਹੈ। ਇੱਕ
**ਬੇਅਰਰ ਟੋਕਨ** ਕਲਾਇੰਟ ਵੱਲੋਂ ਮਨਚਾਹੇ ਸਰੋਤ ਤੱਕ ਪਹੁੰਚ ਕਰਨ ਲਈ ਪੇਸ਼ ਕੀਤਾ ਜਾਂਦਾ ਹੈ,
ਇਸ ਲਈ ਇਸਨੂੰ ਗੁਪਤ ਰੱਖੋ। ਸੁਰੱਖਿਅਤ-ਸਰੋਤ ਮੈਟਾਡਾਟਾ ਕਲਾਇੰਟ ਨੂੰ ਦੱਸਦਾ ਹੈ ਕਿ ਕਿਹੜਾ
ਸਰੋਤ ਸੁਰੱਖਿਅਤ ਹੈ ਅਤੇ ਇਸਦੇ authorization server ਨੂੰ ਕਿੱਥੇ ਲੱਭਣਾ ਹੈ।

> [!WARNING]
> ਇਹ ਸਥਾਨਕ ਮਸ਼ੀਨ-ਤੋਂ-ਮਸ਼ੀਨ ਸਿੱਖਣ ਲਈ ਨਮੂਨਾ ਹੈ, ਉਤਪਾਦਨ-ਵਰਤੋਂ ਵਾਲਾ ਪਛਾਣ
> ਪ੍ਰਦਾਤਾ ਨਹੀਂ। ਕਲਾਇੰਟ ਅਤੇ ਟੋਕਨ ਮੈਮੋਰੀ ਵਿੱਚ ਰੱਖੇ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਦਸਤਖ਼ਤ ਕਰਨ ਵਾਲੀਆਂ ਕੁੰਜੀਆਂ
> ਸ਼ੁਰੂਆਤ ਵੇਲੇ ਬਦਲ ਜਾਂਦੀਆਂ ਹਨ। ਸਾਂਝਾ ਜਾਂ ਸਰੋਤ-ਨਿਯੰਤਰਣ ਵਿੱਚ ਰੱਖਿਆ ਕਲਾਇੰਟ ਸੀਕ੍ਰੇਟ ਕਦੇ ਵੀ ਡਿਪਲੌਇ ਨਾ ਕਰੋ।

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

- OAuth client credentials grant ਨਾਲ ਐਕਸੈੱਸ ਟੋਕਨ ਜਾਰੀ ਕਰਨਾ।
- RFC 9728 ਵਰਤ ਕੇ ਸੁਰੱਖਿਅਤ-ਸਰੋਤ ਮੈਟਾਡਾਟਾ ਖੋਜਣਾ।
- RFC 8707 ਦੇ `resource` ਪੈਰਾਮੀਟਰ ਦੀ ਵਰਤੋਂ ਕਰਕੇ MCP ਸਰੋਤ ਲਈ ਟੋਕਨ ਦੀ ਬੇਨਤੀ ਕਰਨਾ।
- MCP ਬੇਨਤੀਆਂ ਉੱਤੇ JWT ਜਾਰੀਕਰਤਾ, audience ਅਤੇ `mcp.access` scope ਦੀ ਜਾਂਚ ਕਰਨੀ।
- ਅਧਿਕਾਰਤ SDK ਅਤੇ ਬੇਅਰਰ ਪ੍ਰਮਾਣੀਕਰਨ ਵਰਤ ਕੇ ਅਸਲ MCP ਟੂਲ ਚਲਾਉਣਾ।

ਇਹ `hello` MCP ਟੂਲ ਇੱਥੇ ਉਪਲਬਧ ਹੈ `/mcp`। ਕੋਈ session ਜਾਂ ਸ਼ੁਰੂਆਤੀ
handshake ਨਹੀਂ ਹੈ। SDK ਹਰ ਬੇਨਤੀ ਲਈ ਮੈਟਾਡਾਟਾ ਅਤੇ HTTP ਹੈਡਰ ਦਿੰਦਾ ਹੈ।

## ਸੈੱਟਅੱਪ

ਵਿੱਚ PowerShell ਖੋਲ੍ਹੋ `05-AdvancedTopics\mcp-oauth2-demo`।
`OAUTH_CLIENT_SECRET` ਨੂੰ ਇੱਕ ਵਿਲੱਖਣ ਸਥਾਨਕ ਮੁੱਲ ਦਿਓ ਅਤੇ ਇਸਨੂੰ ਸਰੋਤ
ਫਾਈਲਾਂ ਅਤੇ shell history ਵਿੱਚ ਨਾ ਰੱਖੋ। ਪ੍ਰੌੰਪਟ ਉੱਤੇ ਮੁੱਲ ਦਾਖ਼ਲ ਕਰੋ:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` ਸੈਟਿੰਗਾਂ ਦੀ ਸੂਚੀ ਦਿੰਦਾ ਹੈ;
Spring Boot ਆਪਣੇ ਆਪ `.env` ਫਾਈਲਾਂ ਲੋਡ ਨਹੀਂ ਕਰਦਾ।

```powershell
mvn clean verify
```

ਟੈਸਟ ਇੱਕ ਅਸਥਾਈ ਸਥਾਨਕ ਸੀਕ੍ਰੇਟ ਦਿੰਦੇ ਹਨ, ਬੇਤਰਤੀਬ ਸਥਾਨਕ ਪੋਰਟ ਸ਼ੁਰੂ ਕਰਦੇ ਹਨ, ਟੋਕਨ ਪ੍ਰਾਪਤ ਕਰਦੇ ਹਨ,
ਅਤੇ ਗ੍ਰੀਟਿੰਗ ਟੂਲ ਖੋਜਣ ਤੇ ਚਲਾਉਣ ਲਈ ਅਧਿਕਾਰਤ SDK ਵਰਤਦੇ ਹਨ।
ਕੋਈ Azure credentials ਜਾਂ ਬਾਹਰੀ authorization provider ਨਹੀਂ ਵਰਤੇ ਜਾਂਦੇ।
ਬਿਲਡ ਦੇ ਅੰਤ ਵਿੱਚ ਇਹ ਦਿਖਣਾ ਚਾਹੀਦਾ ਹੈ `BUILD SUCCESS`। ਜੇ Maven ਜਾਂ Java ਨਹੀਂ ਮਿਲਦਾ, ਤਾਂ
ਉੱਪਰ ਦਿੱਤੇ ਵਰਜਨ ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ ਟਰਮੀਨਲ ਮੁੜ ਖੋਲ੍ਹੋ; ਜੇ ਬਿਲਡ ਅਸਫਲ ਹੋਵੇ, ਤਾਂ
ਸਰਵਰ ਕਮਾਂਡ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ Maven ਦੀ ਪਹਿਲੀ ਗਲਤੀ ਪੜ੍ਹੋ।

## ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਓ

ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚੋਂ, `OAUTH_CLIENT_SECRET` ਸੈੱਟ ਕਰਕੇ:

```powershell
mvn spring-boot:run
```

ਸੇਵਾ ਇਸ ਪਤੇ ਨਾਲ ਜੁੜਦੀ ਹੈ `127.0.0.1:8081`। MCP ਟ੍ਰਾਂਸਪੋਰਟ ਸਿਰਫ਼ loopback
Host ਅਤੇ Origin ਹੈਡਰਾਂ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦਾ ਹੈ। ਬੇਅਰਰ ਟੋਕਨ ਨਾ ਹੋਣ 'ਤੇ 401 ਮਿਲਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ
`WWW-Authenticate` ਸੁਰੱਖਿਅਤ-ਸਰੋਤ ਮੈਟਾਡਾਟਾ ਵੱਲ ਲਿੰਕ ਕਰਨ ਵਾਲੀ ਚੁਣੌਤੀ ਹੁੰਦੀ ਹੈ:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

ਕਿਸੇ ਹੋਰ PowerShell ਟਰਮੀਨਲ ਵਿੱਚ ਉਹੀ ਸਥਾਨਕ `OAUTH_CLIENT_SECRET`,
ਸੈੱਟ ਕਰੋ, ਫਿਰ ਟੋਕਨ ਨੂੰ ਫਾਈਲ ਵਿੱਚ ਲਿਖੇ ਬਿਨਾਂ ਬੇਨਤੀ ਕਰੋ:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

authorization server ਗੁੰਮ ਜਾਂ ਵੱਖਰੇ resource indicators ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ।
resource server ਸਿਰਫ਼ ਇਸ ਡੈਮੋ ਦੀ ਕੁੰਜੀ ਨਾਲ ਦਸਤਖ਼ਤ ਕੀਤੇ JWT ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ
ਸੰਰਚਿਤ ਜਾਰੀਕਰਤਾ, MCP ਸਰੋਤ audience ਵਜੋਂ ਅਤੇ ਲੋੜੀਂਦਾ scope ਹੋਵੇ।

`OAuthMcpProtocolTest.java` ਹਰ ਅਧਿਕਾਰਤ SDK
ਬੇਨਤੀ ਨਾਲ ਟੋਕਨ ਜੋੜਨ ਦਾ ਤਰੀਕਾ ਦਿਖਾਉਂਦਾ ਹੈ:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

ਚਲਾਓ `client.discover()`, `client.tools().list()`, ਫਿਰ
`client.tool("hello").arguments(Map.of()).call()`। ਗ੍ਰੀਟਿੰਗ
`Hello from MCP OAuth2 Demo!`ਹੈ; ਟੂਲ ਨਤੀਜੇ ਵਿੱਚ `resultType: "complete"`.
ਸਰੋਤ ਅਤੇ prompts ਖਾਲੀ ਹਨ।

ਉਸੇ ਮੈਮੋਰੀ ਵਿੱਚ ਮੌਜੂਦ `$token`ਨਾਲ Inspector ਰਾਹੀਂ ਗ੍ਰੀਟਿੰਗ ਦੀ ਜਾਂਚ ਕਰੋ:
ਇਸ ਵਿਕਲਪਿਕ ਕਦਮ ਲਈ Node.js **26.14.0** ਅਤੇ ਨਿਰਧਾਰਤ Inspector ਪੈਕੇਜ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ
ਨੈੱਟਵਰਕ ਪਹੁੰਚ ਲੋੜੀਂਦੀ ਹੈ।

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

ਪ੍ਰੋਟੋਕੋਲ ਯੁੱਗ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਦਿਓ ਅਤੇ ਟੋਕਨ ਨੂੰ ਫਾਈਲਾਂ ਅਤੇ ਸਰੋਤ
ਨਿਯੰਤਰਣ ਤੋਂ ਬਾਹਰ ਰੱਖੋ। `--stored-auth-only` ਅਣਚਾਹੇ ਇੰਟਰਐਕਟਿਵ ਸਾਈਨ-ਇਨ ਨੂੰ ਰੋਕਦਾ ਹੈ; ਇਹ
ਕਮਾਂਡ ਬ੍ਰਾਊਜ਼ਰ OAuth ਵਰਤਣ ਦੀ ਬਜਾਏ ਬੇਅਰਰ ਟੋਕਨ ਸਿੱਧਾ ਦਿੰਦੀ ਹੈ।
ਉਮੀਦ ਕਰੋ ਕਿ `Hello from MCP OAuth2 Demo!` ਪੂਰੇ ਹੋਏ ਟੂਲ ਨਤੀਜੇ ਵਿੱਚ ਦਿਖੇ। ਜੇ ਤੁਹਾਨੂੰ
401 ਮਿਲੇ, ਤਾਂ ਜਾਂਚੋ ਕਿ ਸਰਵਰ ਚੱਲ ਰਿਹਾ ਹੈ, ਦੋਵੇਂ ਟਰਮੀਨਲਾਂ ਵਿੱਚ ਇੱਕੋ ਸੀਕ੍ਰੇਟ ਹੈ,
ਅਤੇ ਟੋਕਨ ਦੀ ਬੇਨਤੀ `http://127.0.0.1:8081/mcp`ਲਈ ਕੀਤੀ ਗਈ ਸੀ। ਕੰਮ ਮੁਕਣ 'ਤੇ ਸਰਵਰ ਨੂੰ
Ctrl+C ਨਾਲ ਰੋਕੋ।

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

ਇੱਥੇ ਕਿਸੇ ਹੋਰ API ਲਈ ਐਕਸੈੱਸ ਟੋਕਨ ਕਾਫ਼ੀ ਕਿਉਂ ਨਹੀਂ ਹੈ? ਸਰਵਰ
ਟੋਕਨ ਦੇ audience ਦੀ ਤੁਲਨਾ ਆਪਣੇ MCP ਸਰੋਤ ਨਾਲ ਕਰਦਾ ਹੈ। ਸਥਾਨਕ ਨਮੂਨਾ
ਇਸ ਹੱਦ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ; ਇਹ ਉਤਪਾਦਨ-ਵਰਤੋਂ ਵਾਲੀ ਪਛਾਣ ਸੇਵਾ ਨਹੀਂ ਬਣਾਉਂਦਾ।

## ਕੰਟੇਨਰ

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

ਕੰਟੇਨਰ Java 25 ਵਰਤਦਾ ਹੈ। ਪ੍ਰਕਾਸ਼ਿਤ ਹੋਸਟ ਪੋਰਟ ਸਿਰਫ਼ loopback ਤੱਕ ਸੀਮਿਤ ਰਹਿੰਦਾ ਹੈ।
ਕੰਟੇਨਰ ਵਿੱਚ ਚਲਾਉਣਾ Maven ਟੈਸਟਾਂ ਤੋਂ ਵੱਖਰਾ ਹੈ। ਇਸਨੂੰ ਉਸ ਟਰਮੀਨਲ ਵਿੱਚ ਚਲਾਓ
ਜਿੱਥੇ `OAUTH_CLIENT_SECRET` ਹਾਲੇ ਵੀ ਸੈੱਟ ਹੈ, ਅਤੇ Ctrl+C ਨਾਲ ਰੋਕੋ।

ਸਥਾਨਕ ਜਾਂ ਵਿਕਲਪਿਕ ਕੰਟੇਨਰ ਅਭਿਆਸ ਤੋਂ ਬਾਅਦ, ਹਰ PowerShell ਟਰਮੀਨਲ ਵਿੱਚ
ਵੇਰੀਏਬਲ ਅਤੇ ਵਾਤਾਵਰਣ ਸੈਟਿੰਗ ਸਾਫ਼ ਕਰੋ:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## ਉਤਪਾਦਨ ਅਤੇ ਇੰਟਰਐਕਟਿਵ ਸਾਈਨ-ਇਨ

ਇੰਟਰਐਕਟਿਵ ਕਲਾਇੰਟਾਂ ਲਈ ਬਾਹਰੀ OAuth 2.1 authorization server ਵਰਤੋ, ਜਿਸ ਵਿੱਚ
PKCE ਨਾਲ authorization code, ਜਾਰੀਕਰਤਾ ਦੀ ਜਾਂਚ, ਸਥਾਈ ਕੁੰਜੀਆਂ, ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ
ਸਰੋਤ-ਬੱਝੇ ਟੋਕਨ ਅਤੇ ਪ੍ਰਬੰਧਿਤ credentials ਹੋਣ। ਇਸ ਨਮੂਨੇ ਦਾ client
credentials grant ਬ੍ਰਾਊਜ਼ਰ ਸਾਈਨ-ਇਨ, PKCE, CIMD ਜਾਂ DCR ਲਾਗੂ ਨਹੀਂ ਕਰਦਾ।
ਡਾਇਨਾਮਿਕ ਕਲਾਇੰਟ ਰਜਿਸਟ੍ਰੇਸ਼ਨ (DCR) ਇੱਕ ਕਲਾਇੰਟ ਨੂੰ authorization
server ਨਾਲ ਰਜਿਸਟਰ ਕਰਦਾ ਹੈ। ਇਹ ਡੈਮੋ ਮਾਡਲ-ਪ੍ਰਦਾਤਾ ਦੇ ਟੋਕਨ MCP ਸਰਵਰ ਤੱਕ ਅੱਗੇ ਨਹੀਂ ਭੇਜਦਾ।
PKCE authorization code ਨੂੰ ਉਸ ਕਲਾਇੰਟ ਨਾਲ ਜੋੜਦਾ ਹੈ ਜਿਸਨੇ ਇਸਦੀ ਬੇਨਤੀ ਕੀਤੀ ਸੀ; ਇਸਦਾ S256
ਤਰੀਕਾ SHA-256 ਹੈਸ਼ ਫੰਕਸ਼ਨ ਨਾਲ ਇੱਕ challenge ਬਣਾਉਂਦਾ ਹੈ। CIMD ਦਾ ਅਰਥ ਹੈ
(ਕਲਾਇੰਟ ID ਮੈਟਾਡਾਟਾ ਦਸਤਾਵੇਜ਼) ਜੋ ਪ੍ਰਕਾਸ਼ਿਤ ਮੈਟਾਡਾਟਾ ਰਾਹੀਂ ਕਲਾਇੰਟ ਦਾ ਵੇਰਵਾ ਦਿੰਦੇ ਹਨ।
ਇਹ [Entra ਪਾਠ](../mcp-security-entra/README.md) ਇੰਟਰਐਕਟਿਵ
ਪ੍ਰਵਾਹ ਨੂੰ ਹੋਰ ਵਿਸਥਾਰ ਨਾਲ ਸਮਝਾਉਂਦਾ ਹੈ।

ਜੇ ਸਥਾਨਕ ਪਤਾ ਬਦਲਣਾ ਹੋਵੇ, ਤਾਂ ਸੰਰਚਿਤ ਕਰੋ `DEMO_OAUTH_ISSUER` ਅਤੇ
`DEMO_OAUTH_RESOURCE` ਨੂੰ ਟੋਕਨ ਬੇਨਤੀ ਅਤੇ ਮੈਟਾਡਾਟਾ ਨਾਲ ਇਕਸਾਰ ਰੱਖੋ, ਅਤੇ
HTTP allowlists ਦੀ ਸਮੀਖਿਆ ਕਰੋ। ਇਸ ਪ੍ਰਕਿਰਿਆ ਦੇ ਅੰਦਰਲੇ authorization server ਨੂੰ
ਉਤਪਾਦਨ ਸੇਵਾ ਵਜੋਂ ਉਪਲਬਧ ਨਾ ਕਰੋ। ਲਾਈਵ Entra ID, ਬਾਹਰੀ-ਪ੍ਰਦਾਤਾ, Azure ਡਿਪਲੌਇਮੈਂਟ
ਅਤੇ ਕੰਟੇਨਰ ਪ੍ਰਵਾਹ credentials ਉੱਤੇ ਨਿਰਭਰ ਵੱਖਰੀ ਜਾਂਚ ਵਜੋਂ ਰਹਿੰਦੇ ਹਨ।

ਵੇਖੋ [ਮੌਜੂਦਾ authorization ਲੋੜਾਂ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## ਅੱਗੇ ਕੀ ਹੈ

**ਪਿਛਲਾ:** [ਸਧਾਰਨ ਪ੍ਰਮਾਣੀਕਰਨ](../../03-GettingStarted/11-simple-auth/README.md) ·
**ਅਗਲਾ:** [Microsoft Entra ID ਅਤੇ MCP authorization](../mcp-security-entra/README.md).
ਇਹ [Azure ਡਿਪਲੌਇਮੈਂਟ ਡਿਜ਼ਾਈਨ](./apimoauth.md) ਇੱਕ ਵਿਕਲਪਿਕ ਉੱਨਤ ਦੁਹਰਾਈ ਹੈ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->