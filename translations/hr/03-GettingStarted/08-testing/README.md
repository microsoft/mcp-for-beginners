# Testiranje i otklanjanje pogrešaka

Ova je lekcija usklađena sa specifikacijom [MCP-a od 28. 7. 2026.](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Srednja. **Procijenjeno trajanje:** 45–90 minuta, ne uključujući postavljanje.
**Preduvjet:** [Inspector](../13-mcp-inspector/README.md) i sigurnosnom
fazom opisanom u [putu učenja](../README.md#your-learning-path).

**Put učenja:**
[Prethodno: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Sljedeće: Implementacija](../09-deployment/README.md).

Prije nego što počnete testirati svoj MCP poslužitelj, važno je razumjeti dostupne alate i najbolje prakse za otklanjanje pogrešaka. Učinkovito testiranje osigurava da se poslužitelj ponaša očekivano te vam pomaže brzo prepoznati i riješiti probleme. Sljedeći odjeljak opisuje preporučene pristupe provjeri vaše implementacije MCP-a.

## Pregled

U ovoj ćete lekciji naučiti kako odabrati odgovarajući pristup testiranju i najučinkovitiji alat za testiranje.

Priključeni [uzvodni skup provjera](../../.github/conformance/README.md) sada obuhvaća
obje uloge: 37 obveznih scenarija poslužitelja i 32 obvezna scenarija klijenta Python SDK-a
s negativnim kontrolama i sačuvanim dokazima na razini protokola. Prolazni
zadatak poslužitelja koji uzima u obzir početnu vrijednost i dalje prikazuje poznate pogreške; to nije čisti
rezultat provjere sukladnosti. Provjera klijenta nema početnu vrijednost pogrešaka, a njezina dokumentirana
iznimka za naslijeđeni lažni objekt nije dokaz na razini protokola iz srpnja.

## Ciljevi učenja

Po završetku ove lekcije moći ćete:

- Opisati različite pristupe testiranju.
- Učinkovito testirati svoj kod različitim alatima.


## Testiranje MCP poslužitelja

MCP nudi alate za testiranje poslužitelja i otklanjanje pogrešaka u njemu:

- **MCP Inspector**: Alat naredbenog retka koji se može pokretati kao alat CLI i kao vizualni alat.
- **Ručno testiranje**: Za slanje web-zahtjeva možete upotrijebiti alat kao što je curl, ali poslužit će bilo koji alat koji može slati HTTP zahtjeve.
- **Testiranje jedinica**: Za testiranje značajki poslužitelja i klijenta možete upotrijebiti željeni okvir za testiranje.

### Upotreba alata MCP Inspector

Inspector je izrađen pomoću Node.js-a. Naredba `npx` može preuzeti paket
ako već nije dostupan lokalno; npm može predmemorirati preuzeti paket.

Alat [MCP Inspector](https://github.com/modelcontextprotocol/inspector) pomaže vam da:

- **Otkrijete mogućnosti poslužitelja**: Automatski otkrijete dostupne resurse, alate i upite
- **Testirate izvođenje alata**: Isprobate različite parametre i vidite odgovore u stvarnom vremenu
- **Pregledate metapodatke poslužitelja**: Pregledate informacije o poslužitelju, sheme i konfiguracije

Izradite [prvi poslužitelj u TypeScriptu](../01-first-server/solution/typescript/README.md)
i pokrenete sljedeću naredbu iz njegova direktorija:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Naredba pokreće Inspector i odabrani lokalni poslužitelj. Slijedite
prikazanu poveznicu do web-sučelja, odaberite modernu eru protokola i
povežite se da biste pregledali alate, resurse i upite poslužitelja.

Sljedeća slika prikazuje Inspector 0.10.2 prije povezivanja s lokalnim poslužiteljem;
trenutačno sučelje može se razlikovati.

![Stariji Inspector s nepovezanim Node stdio poslužiteljem.](../../../../translated_images/hr/connect.141db0b2bd05f096.webp)

Ovaj alat možete pokrenuti i u načinu rada CLI; u tom slučaju dodajte `--cli` atribut. Evo primjera pokretanja alata u načinu rada „CLI”, koji prikazuje sve alate na poslužitelju:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Ako vaš npm registar ne može pronaći Inspector 2.18.0, poslužite se
[uputama za izgradnju iz izvornog koda](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
kao alternativom samo za CLI.

### Ručno testiranje

Osim pokretanja alata Inspector radi testiranja mogućnosti poslužitelja, možete primijeniti sličan pristup i pokrenuti klijent koji podržava HTTP, primjerice curl.

Moderni HTTP zahtjevi neovisni su jedan o drugome. Ne postoji rukovanje pri inicijalizaciji ni
ID sesije protokola. Pokrenite [osnovni autentificirani poslužitelj TypeScript](../11-simple-auth/code/basic/typescript/README.md)
na adresi `http://127.0.0.1:8000/mcp`, postavljajući `MCP_TOKEN` na lokalno generiranu
tajnu u obje ljuske. Sljedeći primjer za Bash koristi curl; u PowerShellu
upotrijebite `curl.exe` i odgovarajuću sintaksu varijable okruženja.

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

Uspješni rezultati na razini protokola sadrže `resultType: "complete"`. Otkriće i popisi
sadrže i metapodatke predmemorije, kao što su `ttlMs` i `cacheScope`. Inspector i praktične metode SDK-a
mogu ukloniti ta polja tijekom normalizacije: pri provjeri ugovora protokola
pregledajte neobrađene odgovore. Nepodržane revizije vraćaju pogrešku
`-32022`. Nedostajući vjerodajnički podaci vraćaju HTTP 401; odbijeni Hostovi i Origin vrijednosti
vraćaju 403. Primjer ne izlaže samostalni GET tok.

Upotrijebite [automatizirani JS/TS skup testova protokola](../tests/javascript/README.md) da biste
ponovljivo provjerili te ugovore bez vjerodajnica za oblak.

### Testiranje jedinica

Izradite testove jedinica za alate i resurse kako biste bili sigurni da rade očekivano. Evo primjera koda za testiranje.
Instalirajte [zajedničke preduvjete za testiranje u Pythonu](../tests/python/README.md),
spremite ovaj primjer kao `test_example.py`, a zatim ga pokrenite u istom okruženju:

```sh
python -m pytest -q test_example.py
```

Uspješno pokretanje prikazuje jedan test.

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

Prethodni kod čini sljedeće:

- Upotrebljava okvir pytest koji vam omogućuje izradu testova u obliku funkcija i upotrebu naredbi assert.
- Izrađuje MCP poslužitelj s `add` alatom.
- Upotrebljava `assert` naredbu za provjeru jesu li ispunjeni određeni uvjeti.

Više primjera potražite u testovima popisnih metoda za [Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Uz prethodnu datoteku možete testirati vlastiti poslužitelj kako biste provjerili stvaraju li se mogućnosti kako je predviđeno.

Svi glavni SDK-ovi imaju slične odjeljke za testiranje, pa ih možete prilagoditi odabranom okruženju izvođenja.

### Tri alata, tri pitanja

Uspješan rezultat jednog alata ne odgovara na pitanje drugog alata:

| Dokaz | Na koje pitanje odgovara | Što ne dokazuje |
| --- | --- | --- |
| Uspješan poziv u Inspectoru 2.18.0 | Može li ovaj klijent jednom pristupiti ovom poslužitelju i dobiti rezultat? | Koja je revizija protokola pokrenuta ili kako poslužitelj obrađuje neispravan unos |
| Vraćanje paketa | Je li instalirana prikvačena verzija SDK-a? | Upotrebljava li kod moderni API ili dogovara `2026-07-28` |
| Uspješan scenarij uzvodne provjere sukladnosti | Zadovoljava li poslužitelj jedan navedeni zahtjev specifikacije? | Jesu li vaši alati ispravni ili prolaze li scenariji koje niste pokrenuli |

Ovo spremište pokreće prikvačeni uzvodni skup provjera sukladnosti u CI-ju. Vodič za
[skup provjera sukladnosti](../../.github/conformance/README.md) navodi točnu
verziju paketa, predaju i scenarije te uključuje namjerno neispravan
poslužitelj zbog kojeg zadatak mora pasti. Uzmite ga kao predložak za vlastiti CI: prikvačite
skup, zabilježite koji su scenariji pokrenuti i zadržite jednu negativnu probnu datoteku.

## Provjerite svoje razumijevanje

Zašto testirati nevažeći argument alata? Time se provjerava proizvodi li nevažeći unos
pogrešku, umjesto da se pogrešno protumači kao uspješan rezultat.

## Sažetak

Za interaktivno istraživanje upotrijebite Inspector, za pojedinosti protokola neobrađeni HTTP, a
za ponovljive provjere automatizirane testove.

## Primjeri 

- [Kalkulator u Javi](../samples/java/calculator/README.md)
- [Kalkulator u .NET-u](../samples/csharp/README.md)
- [Kalkulator u JavaScriptu](../samples/javascript/README.md)
- [Kalkulator u TypeScriptu](../samples/typescript/README.md)
- [Kalkulator u Pythonu](../samples/python/README.md)

## Dodatni resursi

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Što slijedi

- Sljedeće: [Implementacija](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->