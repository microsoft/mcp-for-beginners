# Gatewaybeleid in Python

> Deze les is gericht op [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Voer een beleidsgateway, een MCP-server en een providerstub uit op loopback, en
zie hoe een hostclient headers weerspiegelt, scopes opschaalt, een trace meeneemt en een
verloren schrijfactie veilig opnieuw probeert. Lees eerst het [lesoverzicht](../../README.md) eerst.

## Vereisten en installatie

Gebruik Python 3.13.17. Voer in deze map het volgende uit:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Op macOS/Linux, activeer met `source .venv/bin/activate` in plaats daarvan.
De enige vastgezette versie is MCP SDK 2.3.0. Het lab importeert ook `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, en `opentelemetry-api`, die
door die SDK-release worden geïnstalleerd.

## Uitvoeren

```powershell
python -W error client.py
```

De client start de provider, de MCP-server en de gateway op vrije
loopbackpoorten, voert één walkthrough uit en drukt vijf JSON-regels af. Vergelijk ze
met de [verwachte uitvoer](../../README.md#run-the-lab).

Om de stack actief te houden zodat je je eigen verzoeken kunt versturen, voer je uit
`python gateway.py --port 8765`. Dit drukt de gateway-URL en de lab-issuer af,
en blijft draaien totdat je op Ctrl+C drukt. Maak in een andere terminal in deze map een
labtoken voor die gateway aan:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Verzend dit als `Authorization: Bearer <token>` met de routeringsheaders die de
les beschrijft. De gateway weigert elk verzoek met een `Origin` header,
dus gebruik een niet-browserclient zoals `curl`.

## Bestanden

| Bestand | Inhoud |
| --- | --- |
| `gateway.py` | De beleidsgateway, de `running_stack()` helper en de fout met weggevallen response. |
| `server.py` | `MCPServer` met `get_forecast` en `book_slot`, de idempotente `BookingStore`, en `ProviderStub`. |
| `client.py` | `HostClient`: headers spiegelen, begrensde opschaling, tracecontext en veilige nieuwe pogingen. |
| `tokens.py` | De lab-issuer: HS256-tokens, scopehiërarchie, toestemming en code-uitwisseling met `iss`. |
| `tracing.py` | W3C `traceparent` parsing, baggage-filtering en een in-memory spanlog. |
| `test_gateway.py` | 44 tests, gegroepeerd per criterium. |

## Verifiëren

```powershell
python -W error -m unittest -v test_gateway
```

Verwacht 44 geslaagde tests. Ze zijn offline en binden alleen aan `127.0.0.1` op
dynamische poorten. `python -m pytest -q` voert dezelfde tests uit.

| Testklasse | Criterium |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, en de protocolversie komen overeen met de body; `tools/list` zonder `Mcp-Name` slaagt. |
| `McpParamTests` | Een geldige `Region` annotatie, ongeldige annotaties en header/body-mismatches. |
| `AuthorizationTests` | Fouten met issuer, audience, vervaldatum en handtekening (401) zijn gescheiden van scopefouten (403); headers geven nooit autorisatie. |
| `StepUpTests` | Challenge, toestemming, samenvoeging van scopes, één retry, weigering, begrensde retries en RFC 9207 `iss`. |
| `TraceTests` | Dezelfde trace-ID en parent-links door de provider, met behoud van `tracestate`, gevoelige baggage verwijderd. |
| `DroppedResponseTests` | Een nieuwe aanvraag-ID met dezelfde operatiecode maakt één boeking. |
| `DemoTests` | `client.py` drukt de uitvoer af die in de les is gedocumenteerd. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->