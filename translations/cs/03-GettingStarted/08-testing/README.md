# Testování a ladění

Tato lekce odpovídá [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Pokročilá. **Odhadovaná doba:** 45–90 minut bez přípravy.
**Předpoklad:** [Inspector](../13-mcp-inspector/README.md) a bezpečnostní
fázi popsané v [studijní cestě](../README.md#your-learning-path).

**Postup:**
[Předchozí: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Další: Nasazení](../09-deployment/README.md).

Než začnete testovat server MCP, je důležité se seznámit s dostupnými nástroji a osvědčenými postupy pro ladění. Efektivní testování zajišťuje, že se server chová podle očekávání, a pomáhá rychle identifikovat a řešit problémy. Následující část popisuje doporučené postupy pro ověření implementace MCP.

## Přehled

V této lekci se dozvíte, jak zvolit správný přístup k testování a nejúčinnější testovací nástroj.

Připnutá [brána upstreamu](../../.github/conformance/README.md) nyní testuje
obě role: 37 povinných scénářů serveru a 32 povinných scénářů klienta Python SDK
včetně negativních kontrol a uchovaných důkazů z přenosu. Úspěšná
úloha serveru zohledňující základní známé chyby je stále vykazuje; nejde o čistý
výsledek testu shody. Brána klienta nemá žádný základní seznam chyb a její zdokumentovaná
výjimka pro starší mocky není důkazem přenosu z července.

## Cíle výuky

Na konci této lekce budete umět:

- Popsat různé přístupy k testování.
- Efektivně testovat kód pomocí různých nástrojů.


## Testování serverů MCP

MCP nabízí nástroje, které vám pomohou testovat a ladit servery:

- **MCP Inspector**: Nástroj příkazového řádku, který lze spustit jako nástroj CLI i jako vizuální nástroj.
- **Ruční testování**: K provádění webových požadavků můžete použít nástroj, jako je curl, ale poslouží jakýkoli nástroj schopný pracovat s HTTP.
- **Testování jednotek**: Funkce serveru i klienta můžete testovat pomocí preferovaného testovacího frameworku.

### Použití nástroje MCP Inspector

Inspector je vytvořen pomocí Node.js. Příkaz `npx` může stáhnout balíček
pokud ještě není dostupný místně; npm může stažený balíček uložit do mezipaměti.

Nástroj [MCP Inspector](https://github.com/modelcontextprotocol/inspector) vám pomůže:

- **Zjistit možnosti serveru**: Automaticky detekovat dostupné prostředky, nástroje a výzvy
- **Testovat spouštění nástrojů**: Vyzkoušet různé parametry a zobrazit odpovědi v reálném čase
- **Zobrazit metadata serveru**: Prohlížet informace o serveru, schémata a konfigurace

Sestavte [první server TypeScript](../01-first-server/solution/typescript/README.md)
a z jeho adresáře spusťte následující příkaz:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Příkaz spustí nástroj Inspector a vybraný místní server. Otevřete
zobrazený odkaz na webové rozhraní, vyberte moderní éru protokolu a
připojte se, abyste mohli prohlédnout nástroje, prostředky a výzvy serveru.

Následující obrázek zobrazuje Inspector 0.10.2 před připojením místního serveru;
aktuální rozhraní se může lišit.

![Starší nástroj Inspector zobrazující nepřipojený server Node stdio.](../../../../translated_images/cs/connect.141db0b2bd05f096.webp)

Tento nástroj můžete spustit také v režimu CLI. V takovém případě přidejte `--cli` atribut. Zde je příklad spuštění nástroje v režimu „CLI“, který vypíše všechny nástroje na serveru:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Pokud registr npm nedokáže najít Inspector 2.18.0, použijte
[pokyny k sestavení ze zdrojového kódu](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
jako alternativu pouze pro CLI.

### Ruční testování

Kromě testování možností serveru pomocí nástroje Inspector můžete použít podobný přístup a spustit klienta schopného pracovat s HTTP, například curl.

Moderní požadavky HTTP jsou nezávislé. Neexistuje inicializační handshake ani
ID relace protokolu. Spusťte [základní server TypeScript s ověřováním](../11-simple-auth/code/basic/typescript/README.md)
na adrese `http://127.0.0.1:8000/mcp`, přičemž nastavte `MCP_TOKEN` na místně vygenerovaný tajný klíč v obou shellech. Následující příklad Bash používá curl; v PowerShellu
použijte
a odpovídající syntaxi proměnných prostředí. `curl.exe` Úspěšné výsledky přenosu obsahují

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

. Zjišťování a výpisy `resultType: "complete"`obsahují také metadata mezipaměti, například
a `ttlMs` . Pohodlné metody nástrojů Inspector a SDK `cacheScope`mohou tato pole normalizovat a odstranit: při ověřování smlouvy přenosu
proto kontrolujte nezpracované odpovědi. Nepodporované revize vracejí chybu
. Chybějící přihlašovací údaje vracejí HTTP 401; zamítnuté hlavičky Host a Origin
`-32022`vracejí HTTP 403. Ukázka nezpřístupňuje samostatný stream GET.
Pomocí

automatizované protokolové sady JS [TS/můžete](../tests/javascript/README.md) opakovatelně ověřovat tyto smlouvy bez přihlašovacích údajů ke cloudu.
Testování jednotek

### Vytvořte jednotkové testy nástrojů a prostředků, abyste ověřili, že fungují podle očekávání. Zde je ukázkový testovací kód.

Nainstalujte
sdílené požadavky pro testování Pythonu [uložte tento příklad jako](../tests/python/README.md),
, a spusťte jej ve stejném prostředí: `test_example.py`Úspěšné spuštění vypíše jeden test.

```sh
python -m pytest -q test_example.py
```

Předchozí kód provádí následující:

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

Využívá framework pytest, který umožňuje vytvářet testy jako funkce a používat příkazy assert.

- Vytvoří server MCP s nástrojem
- . `add` Používá příkaz
- assert `assert` k ověření splnění určitých podmínek.

Další příklady najdete v [testech metod seznamu Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Pomocí výše uvedeného souboru můžete otestovat vlastní server a ověřit, že se jeho možnosti vytvářejí podle očekávání.

Všechny hlavní SDK mají podobné části věnované testování, takže je můžete přizpůsobit zvolenému běhovému prostředí.

### Tři nástroje, tři otázky

Úspěšný výsledek jednoho nástroje neodpovídá na otázku jiného nástroje:

| Důkaz | Na jakou otázku odpovídá | Co nedokazuje |
| --- | --- | --- |
| Úspěšné volání v Inspector 2.18.0 | Dokáže se tento klient spojit s tímto serverem a jednou získat výsledek? | Která revize protokolu byla použita nebo jak server zpracovává nesprávný vstup |
| Obnovení balíčku | Nainstalovala se připnutá verze SDK? | Že kód používá moderní API nebo vyjednává `2026-07-28` |
| Úspěšný scénář testu shody upstreamu | Splňuje server jeden konkrétní požadavek specifikace? | Že jsou vaše nástroje správné nebo že projdou scénáře, které jste nespustili |

Toto úložiště spouští v CI připnutou bránu testů shody upstreamu. Průvodce
[branou testů shody](../../.github/conformance/README.md) uvádí přesnou
verzi balíčku, commit a scénáře a obsahuje záměrně rozbitý
server, jehož chybné fungování musí způsobit selhání úlohy. Použijte jej jako vzor pro vlastní CI: připněte
sadu, zaznamenejte spuštěné scénáře a ponechte jeden negativní testovací příklad.

## Ověřte si porozumění

Proč testovat neplatný argument nástroje? Ověříte tím, že neplatný vstup vyvolá
chybu, a nebude zaměněn za úspěšný výsledek.

## Shrnutí

K interaktivnímu prozkoumávání použijte Inspector, k podrobnostem přenosu surové HTTP a
k opakovatelným kontrolám automatizované testy.

## Ukázky 

- [Kalkulačka v jazyce Java](../samples/java/calculator/README.md)
- [Kalkulačka v .NET](../samples/csharp/README.md)
- [Kalkulačka v JavaScriptu](../samples/javascript/README.md)
- [Kalkulačka v TypeScriptu](../samples/typescript/README.md)
- [Kalkulačka v Pythonu](../samples/python/README.md)

## Další zdroje

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Co dál

- Další: [Nasazení](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->