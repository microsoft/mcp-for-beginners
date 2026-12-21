# Gatewaypolicy i Python

> Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kör en policygateway, en MCP-server och en leverantörsstub på loopback, och
se hur en värdklient speglar headers, höjer behörighetsomfång, bär med sig ett spår och försöker igen efter en
förlorad skrivning på ett säkert sätt. Läs [lektionsöversikten](../../README.md) först.

## Förkunskaper och konfiguration

Använd Python 3.13.17. I den här katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux aktiverar du med `source .venv/bin/activate` i stället.
Den enda versionslåsningen är MCP SDK 2.3.0. Laboratoriet importerar också `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, och `opentelemetry-api`, som
den SDK-versionen installerar.

## Kör

```powershell
python -W error client.py
```

Klienten startar leverantören, MCP-servern och gatewayen på lediga
loopback-portar, kör en genomgång och skriver ut fem JSON-rader. Jämför dem
med det [förväntade resultatet](../../README.md#run-the-lab).

Om du vill låta stacken fortsätta köras så att du kan skicka egna förfrågningar kör du
`python gateway.py --port 8765`. Den skriver ut gatewayens URL och laboratoriets utfärdare,
och kör tills du trycker på Ctrl+C. Öppna en annan terminal i den här katalogen och skapa en
lab-token för den gatewayen:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Skicka den som `Authorization: Bearer <token>` med routningsheaders som
beskriver lektionen. Gatewayen avvisar alla förfrågningar som har en `Origin` header
så använd en klient som inte är en webbläsare, till exempel `curl`.

## Filer

| Fil | Innehåll |
| --- | --- |
| `gateway.py` | Policygatewayen, den `running_stack()` hjälparen och felet med det bortkastade svaret. |
| `server.py` | `MCPServer` med `get_forecast` och `book_slot`, den idempotenta `BookingStore`och `ProviderStub`. |
| `client.py` | `HostClient`: spegling av headers, begränsad höjning av behörighetsomfång, spårkontext och säkra återförsök. |
| `tokens.py` | Laboratoriets utfärdare: HS256-token, omfångshierarki, samtycke och kodutbyte med `iss`. |
| `tracing.py` | W3C- `traceparent` tolkning, baggage-filtrering och en spanlogg i minnet. |
| `test_gateway.py` | 44 tester grupperade efter kriterium. |

## Verifiera

```powershell
python -W error -m unittest -v test_gateway
```

Förvänta dig 44 godkända tester. De körs offline och binder endast till `127.0.0.1` på
tillfälliga portar. `python -m pytest -q` kör samma tester.

| Testklass | Kriterium |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, och protokollversionen överensstämmer med innehållet; `tools/list` utan `Mcp-Name` godkänns. |
| `McpParamTests` | En giltig `Region` annotering, ogiltiga annoteringar och avvikelser mellan header och/body. |
| `AuthorizationTests` | Fel i utfärdare, målgrupp, utgångstid och signatur (401) är separata från omfångsfel (403); headers ger aldrig behörighet. |
| `StepUpTests` | Utmaning, samtycke, sammanslagning av omfång, ett återförsök, avslag, begränsade återförsök och RFC 9207 `iss`. |
| `TraceTests` | Samma spår-ID och föräldralänkar genom leverantören, med `tracestate`känslig baggage bortfiltrerad. |
| `DroppedResponseTests` | Ett nytt förfrågnings-ID med samma operationsnyckel skapar en bokning. |
| `DemoTests` | `client.py` skriver ut resultatet som dokumenteras i lektionen. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->