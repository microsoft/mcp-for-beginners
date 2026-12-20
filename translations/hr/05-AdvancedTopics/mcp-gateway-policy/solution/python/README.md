# Pravila pristupnika u Pythonu

> Ova lekcija prati [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pokrenite pristupnik pravila, MCP poslužitelj i zamjenskog pružatelja na loopback sučelju, a zatim
pratite kako klijentski program domaćin zrcali zaglavlja, podiže razinu opsega, prenosi trag i sigurno ponavlja izgubljeni
zapis. Pročitajte [pregled lekcije](../../README.md) najprije.

## Preduvjeti i postavljanje

Upotrijebite Python 3.13.17. U ovom direktoriju:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Na macOS-u/Linuxu aktivirajte pomoću `source .venv/bin/activate` umjesto toga.
Jedina zaključana verzija je MCP SDK 2.3.0. Laboratorij također uvozi `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`i `opentelemetry-api`, koje
instalira to izdanje SDK-a.

## Pokretanje

```powershell
python -W error client.py
```

Klijent pokreće pružatelja, MCP poslužitelj i pristupnik na slobodnim
loopback priključcima, izvodi jedan vodič i ispisuje pet JSON redaka. Usporedite ih
s [očekivanim izlazom](../../README.md#run-the-lab).

Da bi stog ostao pokrenut kako biste mogli slati vlastite zahtjeve, pokrenite
`python gateway.py --port 8765`. Ispisuje URL pristupnika i izdavatelja laboratorija,
i radi sve dok ne pritisnete Ctrl+C. U drugom terminalu u ovom direktoriju izdajte
laboratorijski token za taj pristupnik:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Pošaljite ga kao `Authorization: Bearer <token>` sa zaglavljima za usmjeravanje koja
opisuje lekcija. Pristupnik odbacuje svaki zahtjev koji ima `Origin` zaglavlje,
stoga upotrijebite klijent koji nije preglednik, kao što je `curl`.

## Datoteke

| Datoteka | Sadržaj |
| --- | --- |
| `gateway.py` | Pristupnik pravila, `running_stack()` pomoćnik i kvar zbog odbačenog odgovora. |
| `server.py` | `MCPServer` s `get_forecast` i `book_slot`, idempotentni `BookingStore`, i `ProviderStub`. |
| `client.py` | `HostClient`: zrcaljenje zaglavlja, ograničeno podizanje razine, kontekst traga i sigurna ponavljanja zahtjeva. |
| `tokens.py` | Izdavatelj laboratorija: tokeni HS256, hijerarhija opsega, pristanak i razmjena koda s `iss`. |
| `tracing.py` | W3C `traceparent` parsiranjem, filtriranjem baggage podataka i zapisnikom raspona u memoriji. |
| `test_gateway.py` | 44 testa grupirana prema kriteriju. |

## Provjera

```powershell
python -W error -m unittest -v test_gateway
```

Očekujte 44 prolazna testa. Izvanmrežni su i vežu se samo na `127.0.0.1` na
privremenim priključcima. `python -m pytest -q` izvodi iste testove.

| Klasa testa | Kriterij |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, a verzija protokola odgovara tijelu; `tools/list` bez `Mcp-Name` prolazi. |
| `McpParamTests` | Valjana `Region` anotacija, nevaljane anotacije i zaglavlje/ne podudaraju se s tijelom. |
| `AuthorizationTests` | Pogreške izdavatelja, publike, isteka i potpisa (401) odvojene su od pogrešaka opsega (403); zaglavlja nikad ne daju ovlasti. |
| `StepUpTests` | Izazov, pristanak, unija opsega, jedan pokušaj ponavljanja, odbijanje, ograničeni broj ponovnih pokušaja i RFC 9207 `iss`. |
| `TraceTests` | Isti ID traga i roditeljske veze kroz pružatelja, uz zadržavanje `tracestate`, odbacivanje osjetljivih baggage podataka. |
| `DroppedResponseTests` | Novi ID zahtjeva s istim ključem operacije stvara jednu rezervaciju. |
| `DemoTests` | `client.py` ispisuje izlaz opisan u lekciji. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->