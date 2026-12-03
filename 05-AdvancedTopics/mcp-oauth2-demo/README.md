# OAuth-protected MCP greeting

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 and MCP Java SDK 2.2.0.

> [!WARNING]
> This is a local machine-to-machine learning sample, not a production identity
> provider. Clients and tokens are stored in memory, and signing keys change
> at startup. Never deploy a shared or source-controlled client secret.

## What you'll learn

- Issue an access token with the OAuth client credentials grant.
- Discover protected-resource metadata using RFC 9728.
- Request a token for the MCP resource using RFC 8707's `resource` parameter.
- Validate the JWT issuer, audience and `mcp.access` scope on MCP requests.
- Call a real MCP tool using the official SDK and bearer authentication.

The former REST-only `/hello` example is now a `hello` MCP tool at `/mcp`.
There is no session or startup handshake. The SDK supplies per-request
metadata and HTTP headers.

## Setup

Set `OAUTH_CLIENT_SECRET` to a unique local value in your terminal, keeping it
out of source files and shell history. `.env.example` lists the settings;
Spring Boot doesn't automatically load `.env` files.

```powershell
mvn clean verify
```

The tests supply an ephemeral local secret, start a random local port, obtain
a token, and use the official SDK to discover and call the greeting tool.
No Azure credentials or external authorization provider are used.

## Run locally

From this directory, with `OAUTH_CLIENT_SECRET` set:

```powershell
mvn spring-boot:run
```

The service binds to `127.0.0.1:8081`. The MCP transport allows only loopback
Host and Origin headers. A missing bearer token returns 401 with a
`WWW-Authenticate` challenge linking to protected-resource metadata:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

In another PowerShell terminal, set the same local `OAUTH_CLIENT_SECRET`,
then request a token without writing it to a file:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

The authorization server rejects missing or different resource indicators.
The resource server accepts only JWTs signed by this demo's key with the
configured issuer, the MCP resource as audience, and the required scope.

`OAuthMcpProtocolTest.java` demonstrates attaching the token to every official
SDK request:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Call `client.discover()`, `client.tools().list()`, then
`client.tool("hello").arguments(Map.of()).call()`. The greeting is
`Hello from MCP OAuth2 Demo!`; the tool result has `resultType: "complete"`.
Resources and prompts are empty.

With the same in-memory `$token`, check the greeting through Inspector:

```powershell
npx @modelcontextprotocol/inspector@2.17.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Pass the protocol era explicitly and keep the token out of files and source
control. `--stored-auth-only` prevents an unexpected interactive sign-in; this
command supplies its bearer token directly rather than using browser OAuth.

## Container

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

The container uses Java 25. The published host port stays loopback-only.
Container execution is separate from the Maven tests.

## Production and interactive sign-in

Use an external OAuth 2.1 authorization server for interactive clients, with
authorization code plus PKCE, issuer checks, persistent keys, short-lived
resource-bound tokens, and managed credentials. This sample's client
credentials grant doesn't implement browser sign-in, PKCE, CIMD or DCR.
It doesn't pass model-provider tokens through to the MCP server.

If changing the local address, configure `DEMO_OAUTH_ISSUER` and
`DEMO_OAUTH_RESOURCE` consistently with the token request and metadata, and
review the HTTP allowlists. Don't expose this in-process authorization server
as a production service. Live Entra ID, external-provider, Azure deployment
and container flows remain separate credential-dependent validation.

See the [current authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
