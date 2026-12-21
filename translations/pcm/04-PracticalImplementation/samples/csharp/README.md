# C# calculator over HTTP

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) wey get official C# SDK 2.4.1.

Use di [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) and full repository clone. SDK na set of tools and
libraries wey dem dey use build software. Di automated test dey share helper wit
Module 03, so e no go do make you copy only dis directory.

Dis na one option for di [practical implementation lesson](../../README.md),
wey dem estimate say e go take 60–120 minutes, no include setup and downloads. First complete di
[first server](../../../03-GettingStarted/01-first-server/README.md) lesson
and learn how to run .NET project.
You go run di calculator over HTTP, call im tools, and identify di
extra controls wey dem need for remote access.

Different from server wey dem start over standard input/output (`stdio`), dis example
dey listen locally over HTTP. Network transport no make server
safe to expose remotely by itself.

Di `src/Calculator` project dey reuse di arithmetic tools from di sample wey come before
and e add `next_five_prime_numbers`. E dey use `ModelContextProtocol.AspNetCore`
to handle HTTP requests. Im prime-checking helper na private, no be
tool wey dem expose. Di prime tool dey accept starting numbers up to 1,000,000;
bigger values go return tool error. Negative inputs go start di search from 2.
Each request dey check no more than 1,000 candidates and e support cancellation, so
extreme inputs no fit cause search wey no get end.

Di [Aspire](https://aspire.dev/get-started/what-is-aspire/) projects
dey organize di local server and provide dashboard. You no need Aspire
to run di calculator direct.

Discovery dey help client learn wetin di server fit do. SDK dey handle
discovery and separate requests: each request carry protocol details and
di HTTP `Mcp-Method`/`Mcp-Name` headers wey dem need. Header na information
wey dem attach to HTTP request. Di current protocol no establish
session for connection level.

## Build and test without Azure

From di repository root:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Di tests dey check arithmetic and use official SDK client over loopback HTTP,
wey dey stay for your machine. Dem dey discover di server, list and call every
tool, and check errors and HTTP headers. Dem dey check cache fields too, wey
dey describe whether client fit reuse result. Di server no dey expose
resources or prompts.

Di test suite dey start `Calculator` direct, then e dey start Aspire AppHost and
repeat di checks through di HTTP address wey dem assign am.

If you dey use portable SDK, set `DOTNET_HOST_PATH` make e point to di executable, `DOTNET_ROOT` set `PATH`to im installation directory, and put dat directory for front of di current process `dotnet`; `DOTNET_ROOT` . Aspire child processes dey run `PATH`.

by itself no dey select di SDK executable. No change di settings for di whole machine. Expected summary:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

To run only di calculator without Aspire, use dis command from dis directory:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Di default address na `http://127.0.0.1:5058/mcp`. Di server dey accept only
local Host names and addresses wey dem configure. An `Origin` header dey identify di
scheme, host, and port of di page wey start browser request. Request
fit leave out `Origin`; if e provide am, e gats match di request scheme and
address. Dis na local demo wey no get authentication. Before remote deployment, add
authorization and
origin policy wey suit am. Set `AllowedHosts` to di hostname of your deployment
instead of `*`.

Make di terminal stay open while you dey test, and press Ctrl+C to stop di server. If
another process don occupy di port, stop am or configure another
loopback port, then use dat same port for your client. If di build show
SDK error, check `dotnet --list-sdks` for di SDK wey dem need.

## Start di server locally

1. For terminal, go to di `04-PracticalImplementation/samples/csharp` directory.
1. Run dis command to start di server:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Di `http` profile no need HTTPS certificate. If you wan use di default `https` profile instead, first trust di .NET development certificate with `dotnet dev-certs https --trust`.

1. Open Aspire dashboard with di login link wey show for terminal.
   For di **Resources** list, note di endpoint URL for `calc-mcp`. Di port
   fit different from di standalone server port.

   ![Screenshot of di Aspire dashboard wey show di calculator running and im endpoint.](../../../../../translated_images/pcm/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Test Streamable HTTP with MCP Inspector

Use [Node.js 26.14.0](https://nodejs.org/) and di
[source-built Inspector CLI](../../README.md#inspector-cli-setup). While di
standalone calculator dey run, open second PowerShell terminal, set
`INSPECTOR_CLI` as dem describe for dat setup, then run:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Di listing get five tools; di prime call dey return `[11,13,17,19,23]`.
Use di real dashboard endpoint and add `/mcp` if you dey test Aspire
instead. If di connection no work, check say di server dey run and di
port match.

## Test with GitHub Copilot Chat for VS Code

While di standalone server dey run, select di Copilot harness for VS Code.
Run **Chat: Open Customizations**, select **MCP Servers**, then **Add Server**.
Choose HTTP server and enter `http://127.0.0.1:5058/mcp`. Choose di
workspace-root `.mcp.json` destination if dem offer am, or **Global** >
**Copilot Global** for your personal configuration.

Another option na to add dis entry to di `mcpServers` object for di workspace-root
`.mcp.json` or your Copilot user configuration. Keep any entries wey dey there already;
see di [configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for file locations and setup:

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

Di older `.vscode/mcp.json` dey use di editor-managed `servers` format for
Local compatibility; dem fit forward definitions wey qualify to Copilot, but
di Copilot harness no dey read dat file direct.

For chat, ask for 3 prime numbers after 6780 and approve di tool call if
dem ask you. Check di values wey e return: di tool dey return five primes, so di
assistant gats select di first three. If di tool no dey available, check say
di server dey run and check di server status for **MCP Servers**.
Adding configuration alone no confirm say tool call dey work.
You fit also ask for seven primes after 111, or ask how to share 24 lollies
equally among three children, then check which tools di assistant dey use.

## Consider Azure deployment

Di local tests no deploy to Azure or test live cloud calls. Deployment
fit cause charges. Configure authorization before you make dis demo public
for internet, and check cloud behavior separately.

Di included `azure.yaml` dey describe Azure Container Apps deployment, but
di local sample no provide remote authentication or authorization.
No publish am as e be or use example deployment URL like say na your own. Follow
di [remote deployment checklist](../../README.md#secure-a-remote-deployment),
to configure and check access controls, and arrange resource cleanup before
you provision am.

## Wetin next?

**Check:** Does HTTP address give caller permission to use these tools? No.
HTTP dey carry di requests; server wey people fit access remotely still need to
authenticate callers and authorize wetin dem fit do.

Di HTTP server dey expose arithmetic tools locally; HTTP alone no secure
dem for remote users. Go back to di [lesson exercise](../../README.md#exercise)
or continue to [best practices](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->