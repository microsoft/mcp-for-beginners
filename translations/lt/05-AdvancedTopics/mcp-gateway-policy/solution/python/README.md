# Šliuzo politika Python kalba

> Šioje pamokoje naudojama [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paleiskite politikos šliuzą, MCP serverį ir teikėjo imitatorių per loopback, tada
stebėkite, kaip pagrindinis klientas atspindi antraštes, padidina aprėptis, perduoda sekimo kontekstą ir saugiai pakartoja
prarastą įrašymo užklausą. Pirmiausia perskaitykite [pamokos apžvalgą](../../README.md) pirmiausia.

## Būtinosios sąlygos ir sąranka

Naudokite Python 3.13.17. Šiame kataloge:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS sistemoje/Linux sistemoje aktyvinkite naudodami `source .venv/bin/activate` vietoj to.
Vienintelė fiksuota priklausomybė yra MCP SDK 2.3.0. Laboratorijoje taip pat importuojami `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, ir `opentelemetry-api`, kuriuos
įdiegia ta SDK versija.

## Paleidimas

```powershell
python -W error client.py
```

Klientas paleidžia teikėją, MCP serverį ir šliuzą laisvuose
loopback prievaduose, atlieka vieną demonstraciją ir išveda penkias JSON eilutes. Palyginkite jas
su [tikėtina išvestimi](../../README.md#run-the-lab).

Kad stekas liktų veikti ir galėtumėte siųsti savo užklausas, paleiskite
`python gateway.py --port 8765`. Išvedamas šliuzo URL ir laboratorijos išdavėjas,
ir veikia, kol paspausite Ctrl+C. Kitame šio katalogo terminale išduokite
šliuzui skirtą laboratorijos prieigos raktą:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Siųskite jį kaip `Authorization: Bearer <token>` kartu su maršrutizavimo antraštėmis, kurias
aprašo pamoka. Šliuzas atmeta visas užklausas, kuriose yra `Origin` antraštė,
todėl naudokite ne naršyklės klientą, pvz., `curl`.

## Failai

| Failas | Turinys |
| --- | --- |
| `gateway.py` | Politikos šliuzas, `running_stack()` pagalbinė priemonė ir prarasto atsakymo gedimas. |
| `server.py` | `MCPServer` su `get_forecast` ir `book_slot`, idempotentinė `BookingStore`, ir `ProviderStub`. |
| `client.py` | `HostClient`: antraščių atspindėjimas, ribotas aprėpčių padidinimas, sekimo kontekstas ir saugūs pakartojimai. |
| `tokens.py` | Laboratorijos išdavėjas: HS256 žetonai, aprėpčių hierarchija, sutikimas ir kodo apsikeitimas su `iss`. |
| `tracing.py` | W3C `traceparent` analizavimas, bagažo filtravimas ir atmintyje saugomas span žurnalas. |
| `test_gateway.py` | 44 testai, suskirstyti pagal kriterijus. |

## Tikrinimas

```powershell
python -W error -m unittest -v test_gateway
```

Tikėkitės, kad praeis 44 testai. Jie veikia neprisijungę ir klausosi tik `127.0.0.1` adresu
atsitiktinai parinktuose prievaduose. `python -m pytest -q` vykdo tuos pačius testus.

| Testų klasė | Kriterijus |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, o protokolo versija sutampa su turiniu; `tools/list` be `Mcp-Name` praeina. |
| `McpParamTests` | Tinkama `Region` anotacija, netinkamos anotacijos ir antraštės/bei turinio neatitikimai. |
| `AuthorizationTests` | Išdavėjo, gavėjo, galiojimo pabaigos ir parašo klaidos (401) atskiriamos nuo aprėpties klaidų (403); antraštės niekada nesuteikia teisių. |
| `StepUpTests` | Iššūkis, sutikimas, aprėpčių sąjunga, vienas pakartojimas, atsisakymas, ribotas pakartojimų skaičius ir RFC 9207 `iss`. |
| `TraceTests` | Tas pats sekimo ID ir pirminės nuorodos per teikėją, išlaikant `tracestate`, pašalinamas jautrus bagažas. |
| `DroppedResponseTests` | Naujas užklausos ID su tuo pačiu operacijos raktu sukuria vieną rezervaciją. |
| `DemoTests` | `client.py` išveda pamokoje aprašytą rezultatą. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->