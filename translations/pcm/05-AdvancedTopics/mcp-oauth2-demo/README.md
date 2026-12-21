# OAuth greeting wey MCP protect

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
and MCP Java SDK 2.2.0. Find di Spring Boot version inside [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Stage 3 · Intermediate · E go take about 60–120 minutes**, no include setup,
downloads, and cloud provisioning. First finish [Module 02 security](../../02-Security/README.md)
and [simple authentication](../../03-GettingStarted/11-simple-auth/README.md).

OAuth dey allow client get access token for resource wey dem protect. For dis example, di
resource na di MCP endpoint, and di token audience dey identify dat
endpoint. Dis example dey use client-credentials grant for program wey dey act
on im own behalf; e no dey show user wey dey sign in.
Di access token na JSON Web Token (JWT): set of claims wey dem sign, including
di issuer, intended audience, and permissions. Scope na name for permission
wey client dey request.

Di **issuer** na authorization server wey dey issue di token. A
**bearer token** na wetin client dey present to access di resource wey e suppose use,
so keep am secret. Protected-resource metadata dey tell client which
resource dem protect and where e fit find di authorization server.

> [!WARNING]
> Dis na local machine-to-machine learning sample, e no be production identity
> provider. Dem dey store clients and tokens for memory, and signing keys dey change
> when dem start am. No ever deploy client secret wey people share or store for source code.

## Wetin you go learn

- Issue access token with OAuth client credentials grant.
- Discover protected-resource metadata with RFC 9728.
- Request token for di MCP resource with RFC 8707 `resource` parameter.
- Check di JWT issuer, audience and `mcp.access` scope for MCP requests.
- Call real MCP tool with official SDK and bearer authentication.

Di `hello` MCP tool dey available for `/mcp`. No session or startup
handshake dey happen. Di SDK dey provide metadata and HTTP headers for each request.

## Setup

Open PowerShell for `05-AdvancedTopics\mcp-oauth2-demo`. Set
`OAUTH_CLIENT_SECRET` to unique local value, and no put am for source
files or shell history. Type di value when e prompt you:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` dey list di settings;
Spring Boot no dey load `.env` files by default.

```powershell
mvn clean verify
```

Di tests dey provide temporary local secret, start random local port, get
token, and use official SDK to find and call di greeting tool.
Dem no dey use any Azure credentials or external authorization provider.
Di build suppose finish with `BUILD SUCCESS`. If dem no find Maven or Java,
install di versions wey dey listed above and open di terminal again; if di build fail,
read di first Maven error instead of moving go di server command.

## Run am locally

From dis directory, when `OAUTH_CLIENT_SECRET` don set:

```powershell
mvn spring-boot:run
```

Di service dey bind to `127.0.0.1:8081`. Di MCP transport dey allow loopback
Host and Origin headers only. If bearer token no dey, e go return 401 with a
`WWW-Authenticate` challenge wey link to protected-resource metadata:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

For another PowerShell terminal, set di same local `OAUTH_CLIENT_SECRET`,
then request token without writing am to file:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Di authorization server dey reject resource indicators wey no dey there or different.
Di resource server dey accept only JWTs wey dis demo key sign, with di
configured issuer, di MCP resource as audience, and di required scope.

`OAuthMcpProtocolTest.java` dey show how to attach token to every official
SDK request:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Call `client.discover()`, `client.tools().list()`, then
`client.tool("hello").arguments(Map.of()).call()`. Di greeting na
`Hello from MCP OAuth2 Demo!`; di tool result get `resultType: "complete"`.
No resources or prompts dey.

With di same in-memory `$token`, check di greeting through Inspector:
Dis optional step need Node.js **26.14.0** and internet access to get
di Inspector package wey dem specify.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Set di protocol era clearly, and keep token out of files and source
control. `--stored-auth-only` dey prevent unexpected interactive sign-in; dis
command dey provide bearer token directly instead of using browser OAuth.
Expect `Hello from MCP OAuth2 Demo!` inside completed tool result. If you get
401, check say di server dey run, both terminals dey use di same secret,
and say dem request di token for `http://127.0.0.1:8081/mcp`. Stop di server
with Ctrl+C when you finish.

## Check wetin you understand

Why access token for another API no fit work here? Di server
dey check di token audience against im own MCP resource. Di local sample
dey check dat boundary; e no dey set up production identity service.

## Container

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Di container dey use Java 25. Di host port wey dem publish dey stay loopback-only.
Container execution dey separate from Maven tests. Run am for di terminal
where `OAUTH_CLIENT_SECRET` still dey set, then stop am with Ctrl+C.

After di local or optional container exercise, clear di variables and
environment setting for every PowerShell terminal:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Production and interactive sign-in

Use external OAuth 2.1 authorization server for interactive clients, with
authorization code plus PKCE, issuer checks, persistent keys, short-lived
resource-bound tokens, and managed credentials. Dis sample client
credentials grant no dey implement browser sign-in, PKCE, CIMD or DCR.
Dynamic Client Registration (DCR) dey register client with an authorization
server. Dis demo no dey pass model-provider tokens through to di MCP server.
PKCE dey bind authorization code to di client wey request am; im S256
method dey derive challenge with SHA-256 hash function. CIMD
(Client ID Metadata Documents) dey describe client through metadata wey dem publish.
Di [Entra lesson](../mcp-security-entra/README.md) dey explain di interactive
flow with more detail.

If you change di local address, set `DEMO_OAUTH_ISSUER` and
`DEMO_OAUTH_RESOURCE` the same way as di token request and metadata, and
check di HTTP allowlists. No expose dis in-process authorization server
as production service. Live Entra ID, external-provider, Azure deployment
and container flows still need separate validation wey depend on credentials.

See di [current authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Wetin go come next

**Previous:** [simple authentication](../../03-GettingStarted/11-simple-auth/README.md) ·
**Next:** [Microsoft Entra ID and MCP authorization](../mcp-security-entra/README.md).
Di [Azure deployment design](./apimoauth.md) na optional advanced revisit.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->