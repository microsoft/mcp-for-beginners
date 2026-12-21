# Policygateway i Python

> Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kjør en policygateway, en MCP-server og en leverandørstub på loopback, og
se en vertsklient speile headere, trappe opp omfang, føre med seg et spor og prøve på nytt etter en
tapt skriveoperasjon på en trygg måte. Les [leksjonsoversikten](../../README.md) først.

## Forutsetninger og oppsett

Bruk Python 3.13.17. I denne katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS//Linux, aktiver med `source .venv/bin/activate` i stedet.
Den eneste låste avhengigheten er MCP SDK 2.3.0. Laben importerer også `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`og `opentelemetry-api`som
den SDK-utgivelsen installerer.

## Kjør

```powershell
python -W error client.py
```

Klienten starter leverandøren, MCP-serveren og gatewayen på ledige
loopback-porter, kjører én gjennomgang og skriver ut fem JSON-linjer. Sammenlign dem
med [forventet utdata](../../README.md#run-the-lab).

For å holde stakken i gang slik at du kan sende egne forespørsler, kjør
`python gateway.py --port 8765`. Den skriver ut gateway-URL-en og labens utsteder,
og kjører til du trykker Ctrl+C. I en annen terminal i denne katalogen lager du et
labtoken for denne gatewayen:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Send det som `Authorization: Bearer <token>` med rutingheaderne som
leksjonen beskriver. Gatewayen avviser alle forespørsler som har en `Origin` header,
så bruk en klient som ikke er en nettleser, for eksempel `curl`.

## Filer

| Fil | Innhold |
| --- | --- |
| `gateway.py` | Policygatewayen, den `running_stack()` hjelperen og feilen med droppet svar. |
| `server.py` | `MCPServer` med `get_forecast` og `book_slot`, den idempotente `BookingStore`og `ProviderStub`. |
| `client.py` | `HostClient`: speiling av headere, begrenset opptrapping, sporkontekst og trygge forsøk på nytt. |
| `tokens.py` | Labens utsteder: HS256-tokener, omfangshierarki, samtykke og kodeutveksling med `iss`. |
| `tracing.py` | W3C `traceparent` parsing, filtrering av baggage og en minnebasert spannlogg. |
| `test_gateway.py` | 44 tester gruppert etter kriterium. |

## Verifisering

```powershell
python -W error -m unittest -v test_gateway
```

Forvent 44 beståtte tester. De er frakoblet og binder bare til `127.0.0.1` på
midlertidige porter. `python -m pytest -q` kjører de samme testene.

| Testklasse | Kriterium |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, og protokollversjonen samsvarer med brødteksten; `tools/list` uten `Mcp-Name` består. |
| `McpParamTests` | En gyldig `Region` annotering, ugyldige annoteringer og header-/body-avvik. |
| `AuthorizationTests` | Feil med utsteder, målgruppe, utløp og signatur (401) er separate fra feil med omfang (403); headere autoriserer aldri. |
| `StepUpTests` | Utfordring, samtykke, union av omfang, ett nytt forsøk, avslag, begrensede nye forsøk og RFC 9207 `iss`. |
| `TraceTests` | Samme spor-ID og forelderlenker gjennom leverandøren, bevart `tracestate`, sensitiv baggage droppet. |
| `DroppedResponseTests` | En ny forespørsels-ID med samme operasjonsnøkkel oppretter én bestilling. |
| `DemoTests` | `client.py` skriver ut utdataene som er dokumentert i leksjonen. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->