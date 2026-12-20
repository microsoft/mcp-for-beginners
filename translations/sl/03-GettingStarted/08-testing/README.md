# Testiranje in odpravljanje napak

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Srednja. **Predvideno trajanje:** 45–90 minut, brez časa za pripravo.
**Predpogoj:** [Inspector](../13-mcp-inspector/README.md) in varnostni
fazi, opisani v [učni poti](../README.md#your-learning-path).

**Pot:**
[Prejšnje: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Naslednje: uvedba](../09-deployment/README.md).

Preden začnete testirati strežnik MCP, je pomembno, da razumete razpoložljiva orodja in najboljše prakse za odpravljanje napak. Učinkovito testiranje zagotavlja, da se strežnik obnaša po pričakovanjih, ter vam pomaga hitro prepoznati in odpraviti težave. V naslednjem razdelku so opisani priporočeni pristopi za preverjanje vaše implementacije MCP.

## Pregled

V tej lekciji boste izvedeli, kako izbrati ustrezen pristop k testiranju in najučinkovitejše orodje za testiranje.

Pripeti [prehod za preverjanje skladnosti v upstreamu](../../.github/conformance/README.md) zdaj preizkuša
obe vlogi: 37 obveznih scenarijev strežnika in 32 obveznih scenarijev odjemalca Python SDK,
vključno z negativnimi kontrolami in shranjenimi dokazi na ravni prenosa. Uspešna
naloga strežnika, ki upošteva izhodiščno stanje, še vedno poroča o znanih napakah; ne gre za uspešno
preverjanje skladnosti. Prehod odjemalca nima izhodiščnega seznama napak, njegova dokumentirana
izjema za starejši lažni objekt pa ni dokaz o prenosu iz julija.

## Učni cilji

Ob koncu te lekcije boste znali:

- Opisati različne pristope k testiranju.
- Učinkovito testirati kodo z različnimi orodji.


## Testiranje strežnikov MCP

MCP ponuja orodja za testiranje strežnikov in odpravljanje napak v njih:

- **MCP Inspector**: Orodje ukazne vrstice, ki ga lahko uporabljate tako kot CLI kot tudi v grafičnem načinu.
- **Ročno testiranje**: Za pošiljanje spletnih zahtev lahko uporabite orodje, kot je curl, primerna pa je katera koli zmožnost pošiljanja zahtev HTTP.
- **Testiranje enot**: Za testiranje funkcij strežnika in odjemalca lahko uporabite poljubno ogrodje za testiranje.

### Uporaba MCP Inspectorja

Inspector je zgrajen z Node.js. Ukaz `npx` lahko prenese paket
če ta še ni na voljo lokalno; npm lahko preneseni paket shrani v predpomnilnik.

Orodje [MCP Inspector](https://github.com/modelcontextprotocol/inspector) vam pomaga pri naslednjem:

- **Odkrivanje zmogljivosti strežnika**: Samodejno zaznavanje razpoložljivih virov, orodij in pozivov
- **Preizkušanje izvajanja orodij**: Preizkusite različne parametre in si v realnem času oglejte odzive
- **Ogled metapodatkov strežnika**: Preglejte informacije o strežniku, sheme in konfiguracije

Zgradite strežnik [TypeScript first](../01-first-server/solution/typescript/README.md)
in v njegovem imeniku zaženite naslednji ukaz:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Ukaz zažene Inspector in izbrani lokalni strežnik. Sledite
prikazani povezavi do spletnega vmesnika, izberite sodobno obdobje protokola in
vzpostavite povezavo za pregled orodij, virov in pozivov strežnika.

Spodnja slika prikazuje Inspector 0.10.2 pred vzpostavitvijo povezave z lokalnim strežnikom;
trenutni vmesnik je lahko drugačen.

![Starejši Inspector, ki prikazuje nepovezan strežnik Node stdio.](../../../../translated_images/sl/connect.141db0b2bd05f096.webp)

To orodje lahko zaženete tudi v načinu CLI; v tem primeru dodate `--cli` atribut. Tukaj je primer zagona orodja v načinu »CLI«, ki izpiše vsa orodja na strežniku:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Če vaš register npm ne najde Inspectorja 2.18.0, uporabite
[navodila za gradnjo iz izvorne kode](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
kot alternativo, ki uporablja samo CLI.

### Ročno testiranje

Poleg uporabe orodja Inspector za preizkušanje zmogljivosti strežnika lahko uporabite tudi podoben pristop: zaženete odjemalca, ki podpira HTTP, na primer curl.

Sodobne zahteve HTTP so neodvisne. Ni začetnega rokovanja za vzpostavitev povezave ali
ID-ja seje protokola. Zaženite [osnovni strežnik TypeScript z avtentikacijo](../11-simple-auth/code/basic/typescript/README.md)
pri `http://127.0.0.1:8000/mcp`, pri čemer nastavite `MCP_TOKEN` skrivnost, ustvarjeno lokalno,
v obeh lupinah. Spodnji primer Bash uporablja curl; v PowerShellu
uporabite `curl.exe` in ustrezno sintakso za okoljske spremenljivke.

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

Uspešni rezultati na ravni prenosa vsebujejo `resultType: "complete"`in seznami vključujejo tudi metapodatke predpomnilnika, kot sta
in `ttlMs` ter `cacheScope`. Priročne metode Inspectorja in SDK-ja
lahko ta polja normalizirajo in odstranijo: pri preverjanju pogodbe prenosa
preglejte neobdelane odzive. Nepodprte revizije vrnejo napako
`-32022`. Manjkajoče poverilnice vrnejo HTTP 401; zavrnjeni gostitelji in izvori
vrnejo 403. Primer ne razkriva samostojnega toka GET.

Uporabite [avtomatizirano zbirko protokolnih testov za JS/in TS](../tests/javascript/README.md) za
ponovljivo preverjanje teh pogodb brez poverilnic za oblak.

### Testiranje enot

Ustvarite teste enot za svoja orodja in vire ter se prepričajte, da delujejo po pričakovanjih. Spodaj je primer testne kode.
Namestite [skupne zahteve za testiranje Pythona,](../tests/python/README.md),
ta primer shranite kot `test_example.py`in ga zaženite v istem okolju:

```sh
python -m pytest -q test_example.py
```

Uspešen zagon poroča o enem testu.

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

Zgornja koda naredi naslednje:

- Uporabi ogrodje pytest, ki omogoča ustvarjanje testov kot funkcij in uporabo trditev assert.
- Ustvari strežnik MCP z `add` orodjem.
- Uporabi stavek `assert` za preverjanje, ali so izpolnjeni določeni pogoji.

Več primerov najdete v [testih metod seznamov Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Z zgornjo datoteko lahko preizkusite svoj strežnik in preverite, ali so zmogljivosti ustvarjene po pričakovanjih.

Vsi glavni SDK-ji imajo podobne razdelke o testiranju, zato jih lahko prilagodite izbranemu izvajalnemu okolju.

### Tri orodja, tri vprašanja

Uspešen rezultat v enem orodju ne odgovori na vprašanje, ki ga zastavi drugo orodje:

| Dokaz | Na katero vprašanje odgovarja | Česa ne dokazuje |
| --- | --- | --- |
| Uspešen klic v Inspectorju 2.18.0 | Ali lahko ta odjemalec vzpostavi povezavo s tem strežnikom in enkrat pridobi rezultat? | Katera revizija protokola se je uporabila ali kako strežnik obravnava neveljavne vnose |
| Obnovitev paketa | Ali se je namestila določena različica SDK-ja? | Da koda uporablja sodobni API ali se pogaja o njem `2026-07-28` |
| Uspešen scenarij preverjanja skladnosti v upstreamu | Ali strežnik izpolnjuje določeno zahtevo specifikacije? | Da so vaša orodja pravilna ali da uspešno prestanejo neizvedeni scenariji |

To skladišče v CI izvaja pripeti prehod za preverjanje skladnosti v upstreamu. Vodnik za
[prehod za preverjanje skladnosti](../../.github/conformance/README.md) navaja natančno
različico paketa, commit in scenarije ter vključuje namerno pokvarjen
strežnik, zaradi katerega mora naloga spodleteti. Uporabite ga kot vzorec za lasten CI: pripnite
zbirko testov, zabeležite izvedene scenarije in ohranite en negativen testni primer.

## Preverite svoje razumevanje

Zakaj preizkusiti neveljaven argument orodja? S tem preverite, ali neveljaven vnos povzroči
napako, namesto da bi ga sistem obravnaval kot uspešen rezultat.

## Povzetek

Za interaktivno raziskovanje uporabite Inspector, za podrobnosti na ravni prenosa surovi HTTP, za ponovljive preglede pa
avtomatizirane teste.

## Primeri 

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../samples/csharp/README.md)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../samples/python/README.md)

## Dodatni viri

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Kaj sledi

- Naslednje: [uvedba](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->