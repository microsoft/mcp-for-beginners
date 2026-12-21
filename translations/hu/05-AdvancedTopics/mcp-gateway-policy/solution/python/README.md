# Házirend-átjáró Pythonban

> Ez a lecke a következőt veszi alapul: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Futtass egy házirend-átjárót, egy MCP-kiszolgálót és egy szolgáltatói csonkot loopbacken, majd
figyeld meg, ahogy egy hostkliens tükrözi a fejléceket, magasabb szintű hatóköröket kér, nyomkövetést visz tovább, és biztonságosan újrapróbál egy
elveszett írási műveletet. Olvasd el a [lecke áttekintését](../../README.md) először.

## Előfeltételek és beállítás

Használd a Python 3.13.17-es verzióját. Ebben a könyvtárban:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-en/Linuxon az aktiváláshoz használd ezt: `source .venv/bin/activate` helyette.
Az egyetlen rögzített verziójú csomag az MCP SDK 2.3.0. A labor emellett importálja a `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`-t és a `opentelemetry-api`-t is, amelyeket
az SDK ezen kiadása telepít.

## Futtatás

```powershell
python -W error client.py
```

A kliens szabad loopback portokon indítja el a szolgáltatót, az MCP-kiszolgálót és az átjárót,
lefuttat egy bemutatót, és öt JSON-sort ír ki. Hasonlítsd össze őket
a [várt kimenettel](../../README.md#run-the-lab).

Ha azt szeretnéd, hogy a verem futva maradjon, és saját kéréseket küldhess, futtasd a
`python gateway.py --port 8765`parancsot. Kiírja az átjáró URL-jét és a labor kibocsátóját,
és addig fut, amíg le nem nyomod a Ctrl+C billentyűkombinációt. Egy másik terminálban, ebben a könyvtárban bocsáss ki egy labor tokent az átjáróhoz:
az átjáróhoz:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Küldd el ezt `Authorization: Bearer <token>` a lecke által ismertetett útválasztási fejlécekkel együtt. Az átjáró elutasít minden olyan kérést, amelynek van
fejléce, `Origin` ezért használj nem böngészős klienst, például a
klienst. `curl`.

## Fájlok

| Fájl | Tartalma |
| --- | --- |
| `gateway.py` | A házirend-átjáró, a `running_stack()` segéd és az eldobott válasz hibája. |
| `server.py` | `MCPServer` a `get_forecast` és a `book_slot`, az idempotens `BookingStore`és a `ProviderStub`. |
| `client.py` | `HostClient`: fejléc-tükrözés, korlátozott hatókör-emelés, trace-kontextus és biztonságos újrapróbálkozások. |
| `tokens.py` | A labor kibocsátója: HS256-tokenek, hatókör-hierarchia, hozzájárulás és kódcseréje a `iss`. |
| `tracing.py` | W3C `traceparent` feldolgozásával, baggage-szűréssel és memóriabeli span-naplóval. |
| `test_gateway.py` | 44 teszt, kritériumok szerint csoportosítva. |

## Ellenőrzés

```powershell
python -W error -m unittest -v test_gateway
```

44 sikeres tesztet várj. A tesztek offline futnak, és csak a `127.0.0.1` címen
ideiglenes portokra kötődnek. `python -m pytest -q` ugyanazokat a teszteket futtatja.

| Tesztosztály | Kritérium |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, és a protokollverzió egyezik a törzzsel; `tools/list` nélkül `Mcp-Name` sikeres. |
| `McpParamTests` | Egy érvényes `Region` annotáció, érvénytelen annotációk és fejléc/törzsének eltérései. |
| `AuthorizationTests` | A kibocsátó, a közönség, a lejárat és az aláírás hibái (401) különböznek a hatókörhibáktól (403); a fejlécek soha nem adnak jogosultságot. |
| `StepUpTests` | Kihívás, hozzájárulás, a hatókörök uniója, egy újrapróbálkozás, elutasítás, korlátozott újrapróbálkozások és RFC 9207 `iss`. |
| `TraceTests` | Azonos trace ID és szülőhivatkozások a szolgáltatón keresztül, miközben `tracestate`eldobja az érzékeny baggage-adatokat. |
| `DroppedResponseTests` | Egy új kérésazonosító ugyanazzal a műveletkulccsal egyetlen foglalást hoz létre. |
| `DemoTests` | `client.py` kiírja a leckében dokumentált kimenetet. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->