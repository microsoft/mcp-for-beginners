# Testovanie a ladenie

Táto lekcia sa zameriava na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Odhadovaný čas:** 45–90 minút, bez času na nastavenie.
**Predpoklad:** [Inspector](../13-mcp-inspector/README.md) a bezpečnostná
fáza opísaná vo [vzdelávacej ceste](../README.md#your-learning-path).

**Cesta:**
[Predchádzajúce: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Nasledujúce: Nasadenie](../09-deployment/README.md).

Skôr než začnete testovať svoj server MCP, je dôležité oboznámiť sa s dostupnými nástrojmi a osvedčenými postupmi ladenia. Účinné testovanie overí, či sa server správa podľa očakávaní, a pomôže vám rýchlo identifikovať a vyriešiť problémy. Nasledujúca časť opisuje odporúčané prístupy na overenie implementácie MCP.

## Prehľad

V tejto lekcii sa dozviete, ako vybrať správny prístup k testovaniu a najúčinnejší testovací nástroj.

Pripnutá [kontrolná brána upstream projektu](../../.github/conformance/README.md) teraz testuje
obe roly: 37 povinných scenárov servera a 32 povinných scenárov klienta Python SDK,
vrátane negatívnych kontrol a zachovaných dôkazov na úrovni prenosu. Úspešná
úloha servera zohľadňujúca základnú líniu stále uvádza známe zlyhania; nejde o úspešné
overenie zhody. Kontrola klienta nemá základnú líniu zlyhaní a jej zdokumentovaná
výnimka pre staré mocky nie je dôkazom o prenose z júla.

## Ciele vzdelávania

Na konci tejto lekcie budete vedieť:

- Opísať rôzne prístupy k testovaniu.
- Efektívne testovať svoj kód pomocou rôznych nástrojov.


## Testovanie serverov MCP

MCP poskytuje nástroje, ktoré vám pomôžu testovať a ladiť servery:

- **MCP Inspector**: Nástroj príkazového riadka, ktorý možno spustiť ako nástroj CLI aj ako vizuálny nástroj.
- **Manuálne testovanie**: Na odosielanie webových požiadaviek môžete použiť napríklad curl, no poslúži akýkoľvek nástroj, ktorý podporuje HTTP.
- **Testovanie jednotiek**: Na testovanie funkcií servera aj klienta môžete použiť preferovaný testovací rámec.

### Používanie MCP Inspector

Inspector je vytvorený pomocou Node.js. Príkaz `npx` môže stiahnuť balík
ak ešte nie je dostupný lokálne; npm môže stiahnutý balík uložiť do vyrovnávacej pamäte.

Nástroj [MCP Inspector](https://github.com/modelcontextprotocol/inspector) vám pomôže:

- **Zisťovať možnosti servera**: Automaticky rozpoznať dostupné zdroje, nástroje a výzvy
- **Testovať spúšťanie nástrojov**: Vyskúšať rôzne parametre a sledovať odpovede v reálnom čase
- **Zobrazovať metadáta servera**: Preskúmať informácie, schémy a konfigurácie servera

Vytvorte [prvý server v TypeScripte](../01-first-server/solution/typescript/README.md)
a v jeho priečinku spustite nasledujúci príkaz:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Príkaz spustí Inspector a vybraný lokálny server. Postupujte podľa
zobrazeného odkazu do webového rozhrania, vyberte modernú éru protokolu a
pripojte sa, aby ste si prezreli nástroje, zdroje a výzvy servera.

Nasledujúci obrázok zobrazuje Inspector 0.10.2 pred pripojením lokálneho servera;
aktuálne rozhranie sa môže líšiť.

![Staršia verzia Inspectora zobrazujúca odpojený server Node stdio.](../../../../translated_images/sk/connect.141db0b2bd05f096.webp)

Tento nástroj môžete spustiť aj v režime CLI; v takom prípade pridajte `--cli` atribút. Tu je príklad spustenia nástroja v režime „CLI“, ktorý vypíše všetky nástroje na serveri:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Ak váš register npm nedokáže nájsť Inspector 2.18.0, použite
[pokyny na zostavenie zo zdrojového kódu](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ako alternatívu, ktorá podporuje iba CLI.

### Manuálne testovanie

Okrem testovania možností servera pomocou nástroja Inspector môžete podobne spustiť klienta, ktorý podporuje HTTP, napríklad curl.

Moderné požiadavky HTTP sú nezávislé. Neexistuje inicializačné nadviazanie spojenia ani
ID relácie protokolu. Spustite [základný autentifikovaný server TypeScript](../11-simple-auth/code/basic/typescript/README.md)
pomocou `http://127.0.0.1:8000/mcp`, pričom nastavte `MCP_TOKEN` na lokálne vygenerovaný
tajný kľúč v oboch shelloch. Nasledujúci príklad Bash používa curl; v PowerShelli
použite `curl.exe` a zodpovedajúcu syntax premenných prostredia.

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

Úspešné výsledky na úrovni prenosu obsahujú `resultType: "complete"`. Zisťovanie a zoznamy
obsahujú aj metadáta vyrovnávacej pamäte, napríklad `ttlMs` a `cacheScope`. Pomocné metódy Inspectora a SDK
môžu tieto polia normalizovať a odstrániť: pri overovaní zmluvy prenosu
skontrolujte nespracované odpovede. Nepodporované revízie vracajú chybu
`-32022`. Chýbajúce prihlasovacie údaje vracajú HTTP 401; odmietnuté hlavičky Host a Origin
vracajú stav 403. Ukážka nesprístupňuje samostatný prúd GET.

Použite [automatizovanú sadu protokolových testov/JS/TS](../tests/javascript/README.md) na
opakované overenie týchto zmlúv bez cloudových prihlasovacích údajov.

### Testovanie jednotiek

Vytvorte jednotkové testy pre svoje nástroje a zdroje, aby ste overili, že fungujú podľa očakávaní. Tu je ukážkový testovací kód.
Nainštalujte [zdieľané požiadavky na testovanie Pythonu](../tests/python/README.md),
uložte tento príklad ako `test_example.py`a spustite ho v tom istom prostredí:

```sh
python -m pytest -q test_example.py
```

Úspešné spustenie oznámi jeden test.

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

Predchádzajúci kód vykonáva tieto činnosti:

- Využíva testovací rámec pytest, ktorý umožňuje vytvárať testy ako funkcie a používať príkazy assert.
- Vytvára server MCP s nástrojom `add` .
- Používa príkaz `assert` na overenie, či sú splnené určité podmienky.

Ďalšie príklady nájdete v [testoch metód zoznamov Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Pomocou uvedeného súboru môžete otestovať vlastný server a overiť, či sa jeho možnosti vytvárajú podľa očakávaní.

Všetky hlavné SDK majú podobné časti venované testovaniu, takže ich môžete prispôsobiť zvolenému prostrediu.

### Tri nástroje, tri otázky

Úspešný výsledok jedného nástroja neodpovedá na otázku iného nástroja:

| Dôkaz | Na akú otázku odpovedá | Čo nedokazuje |
| --- | --- | --- |
| Úspešné volanie v Inspector 2.18.0 | Dokáže sa tento klient spojiť s týmto serverom a aspoň raz získať výsledok? | Ktorá revízia protokolu sa použila alebo ako server spracúva nesprávny vstup |
| Obnovenie balíka | Nainštalovala sa pripnutá verzia SDK? | Že kód používa moderné API alebo vyjednáva `2026-07-28` |
| Úspešný scenár overenia zhody upstream projektu | Spĺňa server jednu konkrétnu požiadavku špecifikácie? | Že sú vaše nástroje správne alebo že uspejú scenáre, ktoré ste nespustili |

Tento repozitár spúšťa v CI pripnutú kontrolnú bránu overenia zhody upstream projektu. Sprievodca
[kontrolnou bránou overenia zhody](../../.github/conformance/README.md) uvádza presnú
verziu balíka, revíziu a scenáre a obsahuje zámerne chybný
server, ktorý musí spôsobiť zlyhanie úlohy. Použite ho ako vzor pre vlastné CI: pripnite
sadu, zaznamenajte spustené scenáre a ponechajte jednu negatívnu testovaciu vzorku.

## Overte si, čo ste sa naučili

Prečo testovať neplatný argument nástroja? Tým sa overí, že neplatný vstup vyvolá
chybu, namiesto toho, aby sa považoval za úspešný výsledok.

## Zhrnutie

Na interaktívne skúmanie použite Inspector, na podrobnosti o prenose nespracované HTTP požiadavky a
na opakovateľné kontroly automatizované testy.

## Ukážky 

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../samples/csharp/README.md)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../samples/python/README.md)

## Ďalšie zdroje

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Čo ďalej

- Nasledujúce: [Nasadenie](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->