# Politika prehodnega strežnika v Pythonu

> Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zaženite prehodni strežnik pravil, strežnik MCP in nadomestni ponudnik na vmesniku loopback, nato pa
opazujte, kako odjemalec gostitelja posnema glave, zahteva višje ravni obsegov, prenaša sled in varno ponovi
izgubljeni zapis. Najprej preberite [pregled lekcije](../../README.md) .

## Predpogoji in nastavitev

Uporabite Python 3.13.17. V tem imeniku:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V sistemu macOS/Linuxu aktivirajte z `source .venv/bin/activate` namesto tega.
Edina zaklenjena odvisnost je MCP SDK 2.3.0. Laboratorijska vaja uvaža tudi `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, ter `opentelemetry-api`, ki
jih namesti ta izdaja SDK-ja.

## Zaženite

```powershell
python -W error client.py
```

Odjemalec zažene ponudnika, strežnik MCP in prehodni strežnik na prostih vratih vmesnika loopback, izvede en prikaz in izpiše pet vrstic JSON. Primerjajte jih
Primerjajte jih
s [pričakovanim izpisom](../../README.md#run-the-lab).

Če želite pustiti sklad delujoč, da lahko pošiljate lastne zahteve, zaženite
`python gateway.py --port 8765`. Izpiše URL prehodnega strežnika in izdajatelja laboratorijske vaje
ter deluje, dokler ne pritisnete Ctrl+C. V drugem terminalu v tem imeniku ustvarite
žeton laboratorijske vaje za ta prehodni strežnik:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Pošljite ga kot `Authorization: Bearer <token>` skupaj z glavami za usmerjanje, ki jih opisuje
lekcija. Prehodni strežnik zavrne vsako zahtevo, ki vsebuje glavo `Origin` ,
zato uporabite odjemalca, ki ni brskalnik, na primer `curl`.

## Datoteke

| Datoteka | Vsebina |
| --- | --- |
| `gateway.py` | Prehodni strežnik pravil, `running_stack()` pomočnik in napaka zaradi opuščenega odgovora. |
| `server.py` | `MCPServer` z `get_forecast` in `book_slot`, idempotentni `BookingStore`ter `ProviderStub`. |
| `client.py` | `HostClient`: posnemanje glav, omejeno zvišanje ravni dostopa, kontekst sledi in varni ponovni poskusi. |
| `tokens.py` | Izdajatelj laboratorijske vaje: žetoni HS256, hierarhija obsegov, soglasje in izmenjava kode z `iss`. |
| `tracing.py` | W3C `traceparent` razčlenjevanje, filtriranje prtljage in dnevnik razponov v pomnilniku. |
| `test_gateway.py` | 44 testov, razvrščenih po merilih. |

## Preverjanje

```powershell
python -W error -m unittest -v test_gateway
```

Pričakujte 44 uspešno opravljenih testov. Delujejo brez povezave in se vežejo samo na `127.0.0.1` na
dinamičnih vratih. `python -m pytest -q` izvede iste teste.

| Testni razred | Merilo |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, različica protokola pa se ujemata s telesom; `tools/list` brez `Mcp-Name` uspešno opravi test. |
| `McpParamTests` | Veljaven `Region` pripis, neveljavni pripisi in glava/se ne ujemajo s telesom. |
| `AuthorizationTests` | Napake pri izdajatelju, občinstvu, poteku veljavnosti in podpisu (401) so ločene od napak pri obsegih (403); glave nikoli ne zagotavljajo pooblastil. |
| `StepUpTests` | Izziv, soglasje, združitev obsegov, en ponovni poskus, zavrnitev, omejeni ponovni poskusi in RFC 9207 `iss`. |
| `TraceTests` | Isti ID sledi in povezave z nadrejenim skozi ponudnika, pri čemer se ohranijo `tracestate`, občutljiva prtljaga pa se zavrže. |
| `DroppedResponseTests` | Nov ID zahteve z istim ključem operacije ustvari eno rezervacijo. |
| `DemoTests` | `client.py` izpiše izhod, opisan v lekciji. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->