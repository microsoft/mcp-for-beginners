# Politica gateway-ului în Python

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulați un gateway de politici, un server MCP și un stub de furnizor pe loopback, apoi
urmăriți cum un client gazdă oglindește antetele, escaladează domeniile de acces, transmite o urmă și reîncearcă o
scriere pierdută în siguranță. Citiți [prezentarea lecției](../../README.md) mai întâi.

## Cerințe preliminare și configurare

Utilizați Python 3.13.17. În acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pe macOS/Linux, activați cu `source .venv/bin/activate` în schimb.
Singura versiune fixată este MCP SDK 2.3.0. Laboratorul importă și `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, precum și `opentelemetry-api`, pe care
le instalează acea versiune a SDK-ului.

## Rulare

```powershell
python -W error client.py
```

Clientul pornește furnizorul, serverul MCP și gateway-ul pe porturi libere
de loopback, parcurge o demonstrație și afișează cinci linii JSON. Comparați-le
cu [rezultatul așteptat](../../README.md#run-the-lab).

Pentru a menține stiva în execuție, astfel încât să puteți trimite propriile solicitări, executați
`python gateway.py --port 8765`. Afișează URL-ul gateway-ului și emitentul de laborator,
și rulează până când apăsați Ctrl+C. Într-un alt terminal din acest director, generați un
token de laborator pentru acel gateway:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Trimiteți-l ca `Authorization: Bearer <token>` împreună cu antetele de rutare pe care
le descrie lecția. Gateway-ul respinge orice solicitare care are un `Origin` antet
așadar utilizați un client care nu este browser, cum ar fi `curl`.

## Fișiere

| Fișier | Ce conține |
| --- | --- |
| `gateway.py` | Gateway-ul de politici, `running_stack()` precum și eroarea de răspuns pierdut. |
| `server.py` | `MCPServer` cu `get_forecast` și `book_slot`, cel idempotent `BookingStore`, și `ProviderStub`. |
| `client.py` | `HostClient`: oglindirea antetelor, escaladare limitată, contextul urmei și reîncercări sigure. |
| `tokens.py` | Emitentul de laborator: tokenuri HS256, ierarhia domeniilor de acces, consimțământ și schimb de cod cu `iss`. |
| `tracing.py` | parsare `traceparent` , filtrarea baggage și un jurnal de span-uri în memorie. |
| `test_gateway.py` | 44 de teste grupate după criteriu. |

## Verificare

```powershell
python -W error -m unittest -v test_gateway
```

Așteptați-vă la 44 de teste reușite. Acestea nu necesită conexiune și se leagă doar de `127.0.0.1` pe
porturi efemere; `python -m pytest -q` rulează aceleași teste.

| Clasa de testare | Criteriu |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, iar versiunea protocolului corespund corpului; `tools/list` fără `Mcp-Name` trece. |
| `McpParamTests` | O `Region` valabilă, nevalide și neconcordanțe între antet și/corp |
| `AuthorizationTests` | Erorile privind emitentul, publicul-țintă, expirarea și semnătura (401) sunt distincte de erorile privind domeniile de acces (403); antetele nu autorizează niciodată. |
| `StepUpTests` | Provocare, consimțământ, reuniunea domeniilor de acces, o reîncercare, refuz, reîncercări limitate și RFC 9207 `iss`. |
| `TraceTests` | Același ID de urmă și aceleași legături către părinte de-a lungul furnizorului, păstrând `tracestate`, cu baggage sensibil eliminat. |
| `DroppedResponseTests` | Un ID de solicitare nou, cu aceeași cheie de operație, creează o singură rezervare. |
| `DemoTests` | `client.py` afișează rezultatul documentat în lecție. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->