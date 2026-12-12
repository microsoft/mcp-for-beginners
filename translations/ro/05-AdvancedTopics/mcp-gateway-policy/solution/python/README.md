# Gateway de politici în Python

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Porniți un gateway de politici, un server MCP și un stub de furnizor pe loopback, apoi
urmăriți cum un client gazdă oglindește antetele, extinde treptat domeniile de acces, propagă o urmă și reîncearcă în siguranță o
scriere eșuată. Citiți [prezentarea generală a lecției](../../README.md) mai întâi.

## Cerințe preliminare și configurare

Utilizați Python 3.13.17. În acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pe macOS/Linux, activați cu `source .venv/bin/activate` în schimb.
Singura versiune fixată este MCP SDK 2.3.0. Laboratorul importă și `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, precum și `opentelemetry-api`, pe care le instalează această versiune a SDK-ului.
Această versiune a SDK-ului le instalează.

## Rulare

```powershell
python -W error client.py
```

Clientul pornește furnizorul, serverul MCP și gateway-ul pe porturi libere de
loopback, execută un tur ghidat și afișează cinci linii JSON. Comparați-le
cu [ieșirea așteptată](../../README.md#run-the-lab).

Pentru a menține stiva în funcțiune ca să puteți trimite propriile cereri, rulați
`python gateway.py --port 8765`. Afișează URL-ul gateway-ului și emitentul laboratorului,
și rulează până când apăsați Ctrl+C. Într-un alt terminal din acest director, generați un
token de laborator pentru gateway-ul respectiv:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Trimiteți-l ca `Authorization: Bearer <token>` cu antetele de rutare descrise în lecție. Gateway-ul respinge orice cerere care are un
antet `Origin` , așadar utilizați un client care nu este de tip browser, cum ar fi
Fișiere `curl`.

## Fișiere

| Conținut | Gateway-ul de politici, |
| --- | --- |
| `gateway.py` | asistentul `running_stack()` și simularea erorii de răspuns abandonat. |
| `server.py` | `MCPServer` cu `get_forecast` și `book_slot`, elementul idempotent `BookingStore`și `ProviderStub`. |
| `client.py` | `HostClient`: oglindirea antetelor, extinderea limitată a domeniilor de acces, contextul urmei și reîncercări sigure. |
| `tokens.py` | Emitentul de laborator: tokenuri HS256, ierarhie a domeniilor de acces, consimțământ și schimb de coduri cu `iss`. |
| `tracing.py` | W3C `traceparent` analizare, filtrarea bagajului și un jurnal de span-uri în memorie. |
| `test_gateway.py` | 44 de teste grupate după criteriu. |

## Verificare

```powershell
python -W error -m unittest -v test_gateway
```

Așteptați-vă la 44 de teste reușite. Acestea rulează offline și se leagă doar la `127.0.0.1` pe
porturi efemere. `python -m pytest -q` rulează aceleași teste.

| Clasa de testare | Criteriu |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, iar versiunea protocolului corespunde corpului; `tools/list` fără `Mcp-Name` reușește. |
| `McpParamTests` | O adnotare validă `Region` adnotare, adnotări nevalide și antet/neconcordanțe cu corpul. |
| `AuthorizationTests` | Erorile de emitent, audiență, expirare și semnătură (401) sunt distincte de erorile privind domeniile de acces (403); antetele nu autorizează niciodată. |
| `StepUpTests` | Provocare, consimțământ, reuniunea domeniilor de acces, o reîncercare, refuz, reîncercări limitate și RFC 9207 `iss`. |
| `TraceTests` | Același ID de urmă și aceleași legături părinte prin furnizor, păstrate `tracestate`, cu date sensibile din bagaj eliminate. |
| `DroppedResponseTests` | Un ID de cerere nou cu aceeași cheie de operație creează o singură rezervare. |
| `DemoTests` | `client.py` afișează rezultatul documentat în lecție. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->