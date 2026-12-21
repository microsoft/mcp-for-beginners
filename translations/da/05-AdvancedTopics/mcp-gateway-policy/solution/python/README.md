# Gatewaypolitik i Python

> Denne lektion følger [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kør en politikgateway, en MCP-server og en providermock på loopback, og
se derefter en værtsklient spejle headers, optrappe scopes, videreføre et trace og sikkert prøve en
mistet skrivning igen. Læs [lektionens oversigt](../../README.md) først.

## Forudsætninger og opsætning

Brug Python 3.13.17. I denne mappe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux skal du aktivere med `source .venv/bin/activate` i stedet.
Den eneste fastlåste version er MCP SDK 2.3.0. Laboratoriet importerer også `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, og `opentelemetry-api`, som
installeres med den SDK-version.

## Kør

```powershell
python -W error client.py
```

Klienten starter provideren, MCP-serveren og gatewayen på ledige
loopback-porte, gennemfører én gennemgang og udskriver fem JSON-linjer. Sammenlign dem
med det [forventede output](../../README.md#run-the-lab).

Kør følgende for at holde stakken kørende, så du kan sende dine egne anmodninger:
`python gateway.py --port 8765`. Den udskriver gatewayens URL og laboratoriets udsteder,
og kører, indtil du trykker på Ctrl+C. Opret et
laboratorietoken til gatewayen i en anden terminal i denne mappe:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Send det som `Authorization: Bearer <token>` med de routingheaders, som
lektionen beskriver. Gatewayen afviser alle anmodninger, der har en `Origin` header
så brug en klient, der ikke er en browser, f.eks. `curl`.

## Filer

| Fil | Indhold |
| --- | --- |
| `gateway.py` | Politikgatewayen, `running_stack()` hjælpefunktionen og fejlen med det tabte svar. |
| `server.py` | `MCPServer` med `get_forecast` og `book_slot`, den idempotente `BookingStore`, og `ProviderStub`. |
| `client.py` | `HostClient`: headerspejling, begrænset optrapning, trace-kontekst og sikre gentagelser. |
| `tokens.py` | Laboratoriets udsteder: HS256-tokens, scope-hierarki, samtykke og kodeudveksling med `iss`. |
| `tracing.py` | W3C `traceparent` fortolkning, filtrering af baggage og en log over spans i hukommelsen. |
| `test_gateway.py` | 44 tests grupperet efter kriterium. |

## Verificering

```powershell
python -W error -m unittest -v test_gateway
```

Forvent 44 beståede tests. De er offline og binder kun til `127.0.0.1` på
dynamiske porte. `python -m pytest -q` kører de samme tests.

| Testklasse | Kriterium |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, og protokolversionen stemmer overens med brødteksten; `tools/list` uden `Mcp-Name` består. |
| `McpParamTests` | En gyldig `Region` annotation, ugyldige annotationer og uoverensstemmelser mellem header og/brødtekst. |
| `AuthorizationTests` | Fejl i udsteder, målgruppe, udløbstid og signatur (401) er adskilt fra scope-fejl (403); headers giver aldrig adgang. |
| `StepUpTests` | Udfordring, samtykke, samling af scopes, ét forsøg mere, afvisning, begrænsede gentagelser og RFC 9207 `iss`. |
| `TraceTests` | Samme trace-ID og forældrelinks gennem provideren, med `tracestate`, følsom baggage fjernet. |
| `DroppedResponseTests` | Et nyt anmodnings-ID med samme operationsnøgle opretter én booking. |
| `DemoTests` | `client.py` udskriver det output, der er dokumenteret i lektionen. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->