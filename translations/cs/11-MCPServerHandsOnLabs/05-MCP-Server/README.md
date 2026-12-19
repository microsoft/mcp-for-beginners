# Implementace MCP serveru

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použijte CPython **3.13.17**, **mcp 2.3.0**, a volitelný Inspector **2.18.0**.
Sdílený [zdrojový kód](../../../../11-MCPServerHandsOnLabs/solution/server.py) používá oficiální SDK a jeho
vysokoúrovňovou `MCPServer` třídu.
Vyhraďte si 45–90 minut, bez času potřebného na přípravu. Dokončete [lab 04](../04-Database/README.md)
a nakonfigurujte omezené přihlášení k databázi, abyste mohli spustit skutečného klienta. K
offline testům protokolu stačí pouze [místní nastavení](../solution/README.md#run-without-external-services).

## Cíle učení

- Vytvořit přehledně uspořádaný MCP server s aktuálním oficiálním SDK.
- Integrovat sdružování připojení a explicitní ošetřování chyb.
- Vytvořit nástroje pro introspekci schématu a provádění dotazů.
- Omezit kontext RLS na jedinou operaci.
- Přidat kontroly stavu a observabilitu.
- Testovat místně a připojit kompatibilního hostitele VS Code.

## Projděte si kořenové body skládání

Továrna serveru [server factory](../../../../11-MCPServerHandsOnLabs/solution/server.py) přijímá `Repository`,
`Embedder`a důvěryhodný `Principal`. Registruje pět nástrojů v pevně daném pořadí.
Produkční `main` vytváří tyto závislosti během životního cyklu SDK;
testy vkládají externí hranice, ale stále používají skutečný směrovač SDK.

Dva klíčové importy převzaté z testovaného zdrojového kódu jsou:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` má rozsah jednoho požadavku. Poskytuje aktuální metadata protokolu a MRTR
vstupní odpovědi. Neslouží k uchovávání uživatelského/výběru obchodu pro budoucí
volání a její pomocné funkce pro oznamování protokolových záznamů jsou zastaralé od
2026-07-28; místo toho zapisujte záznamy pomocí Pythonova `logging` modulu na stderr.

`dependencies` V souboru [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) se otevírá a zavírá fond asyncpg,
přihlašovací údaje Entra a klient HTTP. Při spuštění se odmítají role superuživatele a
`BYPASSRLS` běhové role. Postupujte podle [lab 04](../04-Database/README.md) a ověřte, že
daná role také není vlastníkem a má pouze zamýšlená oprávnění.

## Než zavoláte nástroje, proveďte zjištění

Spusťte [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), nikoli zastaralou inicializační posloupnost.
Používá `Client(..., mode="2026-07-28")` a explicitně odesílá
`client.session.send_discover("2026-07-28")` před `client.call_tool`.
Ověří odpověď pomocí `types.DiscoverResult.model_validate`, použije
tento výsledek a ověří, zda `client.session.protocol_version` je `2026-07-28`.
V režimu fixed SDK 2.3.0 předem načítá syntetická data pro zjištění: volání
`client.session.discover()` samotné může vrátit tuto mezipaměť, aniž by kontaktovalo
server. Odeslání požadavku výslovně ověřuje skutečnou podporu serveru.

SDK vytváří vyhrazená metadata pro každý požadavek a serializuje Python
snake_case pole na názvy protokolu. Úspěšné odpovědi protokolu obsahují
`resultType: "complete"`; odpovědi MRTR obsahují `resultType: "input_required"`.
Nepodporované verze selžou s chybou `-32022`, jak ukazuje test komunikace.

Nepřidávejte možnosti inicializace/relace připojení. Argumenty obchodu a data
patří ke každému požadavku. Aplikace záměrně používá pro místní cvičení stdio;
vzdálené Streamable HTTP vyžaduje samostatnou
[hranici autorizace](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Spuštění aplikace

Nejprve dokončete [nastavení](../solution/README.md) a zřiďte databázi.
Ze souboru `solution`, se zadanými důvěryhodnými hodnotami prostředí:

```powershell
.\.venv\Scripts\python.exe client.py
```

Tím se spustí server jako podřízený proces, provede se zjištění a vyžádá se
zpráva pro Seattle za `[2026-01-01, 2027-01-01)`. Při použití syntetických testovacích dat
zpráva obsahuje Rain jacket, dva kusy a tržby ve výši `"160.00"`. Chyby způsobí, že
klient skončí chybou, místo aby vypsal prázdný „úspěšný“ výsledek.

Chcete-li umožnit jinému hostiteli spustit proces, nakonfigurujte jej tak, aby spouštěl `server.py`
ve stejném virtuálním prostředí. Nevypisujte ručně bannery ani diagnostická
data na stdout; výstup stdout řídí přenos stdio. Záznamy se zapisují na stderr.

## Kontrola stavu a chyb

`health(store_id)` autorizuje obchod a kontroluje databázi stejnou
cestou v rámci transakce jako nástroje pro práci s daty. Nejde o veřejný neautentizovaný
administrační koncový bod. `schema(store_id)` vrací metadata tabulek/a sloupců
viditelná pro omezenou roli, nikoli obsah zákaznických záznamů.

Před připojením externích služeb spusťte offline testy protokolu:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Testy spouštějí všechny nástroje prostřednictvím oficiálního směrování SDK a nezávisle kontrolují nezpracovaný
protokol stdio. Nepotvrzují připravenost živé databáze.

## Procvičení

Sledujte `sales_summary` dekorátor, schéma, ověření argumentů a kontrolu hlavního subjektu
oprávnění, volání úložiště a serializovaný výsledek. V souboru `solution`spusťte
existující test neplatného požadavku:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Prohlédněte si případ rozsahu dat a ověřte, že test potvrzuje, že nedošlo k volání žádné závislosti.
Porovnejte chybu nástroje s chybou protokolu při nepodporované revizi.

Ověřte si porozumění: neplatný rozsah dat je chybou nástroje; nepodporovaná
verze protokolu je odmítnuta na hranici protokolu chybou `-32022`.

## Co jste se naučili

SDK zajišťuje mechaniku protokolu; aplikační kód poskytuje omezené
operace a autorizaci. [Předchozí: návrh databáze](../04-Database/README.md) |
[Další: vývoj nástrojů](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->