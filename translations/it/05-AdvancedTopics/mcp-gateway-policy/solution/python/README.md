# Gateway delle policy in Python

> Questa lezione fa riferimento alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esegui un gateway delle policy, un server MCP e uno stub del provider su loopback, poi
osserva un client host rispecchiare gli header, aumentare gli scope, trasportare una traccia e ritentare in sicurezza una
scrittura la cui risposta è andata persa. Leggi prima la [panoramica della lezione](../../README.md) prima.

## Prerequisiti e configurazione

Usa Python 3.13.17. In questa directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux, attiva con `source .venv/bin/activate` invece.
L'unico vincolo di versione è MCP SDK 2.3.0. Il lab importa anche `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`e `opentelemetry-api`, che
sono installati con questa versione dell'SDK.

## Esegui

```powershell
python -W error client.py
```

Il client avvia il provider, il server MCP e il gateway su porte loopback libere,
esegue una procedura guidata e stampa cinque righe JSON. Confrontale
con l' [output previsto](../../README.md#run-the-lab).

Per lasciare lo stack in esecuzione e poter inviare le tue richieste, esegui
`python gateway.py --port 8765`. Stampa l'URL del gateway e l'emittente del lab,
e continua a funzionare finché non premi Ctrl+C. In un altro terminale in questa directory, genera un
token del lab per quel gateway:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Invialo come `Authorization: Bearer <token>` con gli header di routing descritti dalla
lezione. Il gateway rifiuta qualsiasi richiesta che abbia un `Origin` header
quindi usa un client non browser come `curl`.

## File

| File | Contenuto |
| --- | --- |
| `gateway.py` | Il gateway delle policy, l' `running_stack()` helper e il guasto di risposta persa. |
| `server.py` | `MCPServer` con `get_forecast` e `book_slot`, l' `BookingStore`, e `ProviderStub`. |
| `client.py` | `HostClient`: rispecchiamento degli header, aumento limitato degli scope, contesto della traccia e nuovi tentativi sicuri. |
| `tokens.py` | L'emittente del lab: token HS256, gerarchia degli scope, consenso e scambio di codici con `iss`. |
| `tracing.py` | W3C `traceparent` analisi, filtraggio del baggage e registro degli span in memoria. |
| `test_gateway.py` | 44 test raggruppati per criterio. |

## Verifica

```powershell
python -W error -m unittest -v test_gateway
```

Aspettati 44 test superati. Sono offline e si associano solo a `127.0.0.1` su porte effimere.
esegue gli stessi test. `python -m pytest -q` Criterio

| Classe di test | Criterio |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, e la versione del protocollo corrispondono al corpo; `tools/list` senza `Mcp-Name` ha esito positivo. |
| `McpParamTests` | Una valida `Region` annotazione, annotazioni non valide e discrepanze tra header e/corpo. |
| `AuthorizationTests` | Gli errori relativi a emittente, destinatario, scadenza e firma (401) sono distinti dagli errori relativi agli scope (403); gli header non autorizzano mai. |
| `StepUpTests` | Sfida, consenso, unione degli scope, un nuovo tentativo, rifiuto, tentativi limitati e RFC 9207 `iss`. |
| `TraceTests` | Stesso ID di traccia e collegamenti ai parent attraverso il provider, mantenuti `tracestate`, baggage sensibile eliminato. |
| `DroppedResponseTests` | Un nuovo ID di richiesta con la stessa chiave operativa crea una sola prenotazione. |
| `DemoTests` | `client.py` stampa l'output documentato nella lezione. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->