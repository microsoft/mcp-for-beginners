# Příklad příspěvku s lokálním CSV

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Středně pokročilá. **Předpokládaná doba:** 45–90 minut, bez započtení nastavení a
stahování závislostí.

Tento server vytvořený v rámci kurikula používá oficiální Python SDK a demonstruje
užitečný příspěvek bez databáze, modelu, klíče API nebo síťové služby.
Používá `mcp==2.3.0` a CPython `3.13.17`.
je 3.10; ostatní běhová prostředí nebyla pro tento příklad plně ověřena.

## Co budete dělat

Spusťte klienta, který spustí lokální server, vyhledá jeho nástroj a požádá ho, aby
shrnoval, filtroval a převáděl CSV (hodnot oddělených čárkami) text. Potom změňte
filtr klienta a předpovězte výsledek. Budete potřebovat základní znalosti Pythonu, JSONu,
terminálu a volání nástrojů MCP z
[komunitní lekce](../../README.md).

Budete potřebovat místní kopii tohoto repozitáře, CPython `3.13.17`, terminál
a přístup k síti pro instalaci připnutých balíčků. Nepotřebujete účet ani klíč API.
Nepotřebujete. Používejte syntetická data: nevkládejte osobní ani důvěrná data CSV do
ukázkového kódu, veřejných problémů ani protokolů.

## Nastavení a spuštění

V kořenovém adresáři repozitáře přejděte do adresáře ukázky a vytvořte izolované
prostředí Pythonu. Instalace balíčků vyžaduje přístup k síti; spuštění
ukázky nikoli.

Ve Windows PowerShellu s vybranou instalací CPythonu na `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

V systému macOS nebo Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Než budete pokračovat, zkontrolujte výstup s verzí. Testy a klient byly spuštěny v
Linuxu s CPythonem `3.13.17`. Přesné kroky pro vytvoření čistého virtuálního prostředí a
CPython `3.13.17` v systémech macOS a Windows jsou **NEOVĚŘENÉ** protože nebyly
spuštěny. Ve Windows s CPythonem `3.13.14`docházelo k občasným časovým limitům při vyhledávání a ukončování; nemusí to nutně znamenat chybu v nastavení.
docházelo k občasným časovým limitům při vyhledávání a ukončování; nemusí to nutně znamenat chybu v nastavení.
Chcete-li pouze spouštět prostředí, nainstalujte `requirements.txt` místo toho; příkaz pro testy
vyžaduje `requirements-test.txt`.

Klient spustí `csv_server.py` pomocí stejného interpretu, odešle skutečné
`server/discover`, ověří a použije jeho výsledek, vypíše nástroj a zavolá všechny
tři operace. Používá moderní připnutou revizi; nepřechází na
starší inicializační handshake. Chyby se předávají dál, místo aby se vypisovaly
jako úspěšné výsledky. Server zapisuje zprávy protokolu pouze na stdout;
diagnostika SDK se zapisuje na stderr.

Výstup JSON obsahuje `protocol: "2026-07-28"`, nástroj s názvem
`csv_processor`, souhrn s `rowCount: 2`, filtr vracející Grace v
New Yorku a dva převedené záznamy. `supported_versions` je skutečný
inzerovaný seznam serveru, nikoli natvrdo zadaný předpoklad, že podporuje
pouze jednu revizi.

## Vyzkoušejte jiný filtr

1. Otevřete `client.py` v textovém editoru. Najděte `filter_value="York"` a změňte
   `York` na `London`. Soubor uložte.
2. V adresáři ukázky znovu spusťte klienta pomocí stejného interpretu:
   `.\.venv\Scripts\python.exe client.py` v PowerShellu nebo
   `.venv/bin/python client.py` v systému macOS/Linuxu.
3. V `results.filter`očekávejte, že `filteredRowCount` bude `1` a `data` bude
   obsahovat Adu v Londýně namísto Grace v New Yorku. Souhrn i
   převod budou stále obsahovat oba záznamy.
4. Změňte `London` zpět na `York` a uložte. Znovu spusťte klienta a testy, abyste
   obnovili a ověřili původní ukázku.

Proč filtr odpovídal Londýnu? Ověřuje, zda se hodnota filtru vyskytuje
jako doslovný řetězec rozlišující malá a velká písmena v poli `city` .

## Řešení potíží

- **Verze Pythonu se liší nebo příkaz nebyl nalezen:** nainstalujte CPython
  `3.13.17` a ujistěte se, že je interpret s uvedenou verzí dostupný v cestě terminálu.
  Znovu vytvořte virtuální prostředí pomocí tohoto interpretu.
- **Instalace balíčků selže:** zkontrolujte přístup k síti a znovu spusťte instalační
  příkaz z tohoto adresáře. Požadavky pro testy také nainstalují SDK.
- **`No module named mcp` nebo `pytest`:** použijte Python z virtuálního prostředí
  uvedeného výše a nainstalujte `requirements-test.txt` do tohoto prostředí.
- **`server/discover` vyprší časový limit:** ověřte, že virtuální prostředí používá
  zdokumentovanou verzi Pythonu a závislosti, a poté pokus zopakujte. Klient čeká
  na odpověď deset sekund; pomalé spuštění serveru může tento limit překročit.
- **Chyba týkající se záhlaví CSV nebo šířky řádků:** použijte jedinečná neprázdná záhlaví
  a stejný počet polí v každém řádku. Viz níže uvedené limity.
- **Klient nebo testy po pokusu s filtrem selžou:** obnovte `York` v
  `client.py`; test zdokumentovaného klienta očekává původní ukázku.

## Kontrakt nástroje

Všechna volání vyžadují `csv_data` (text CSV) a `operation`.

| Operace | Další argumenty | Strukturovaný výsledek |
| --- | --- | --- |
| `summary` | Žádné | Sloupce, počty, prvních pět ukázkových řádků |
| `filter` | `filter_column`, `filter_value` | Počty a odpovídající záznamy |
| `convert` | Žádné | `columns`, `rowCount`, všechny řádky v `data` |

Pole souhrnu jsou `columns`, `columnCount`, `rowCount`a `sampleRows`.
Pole filtru jsou `originalRowCount`, `filteredRowCount`a `data`.

Filtrování používá rozlišování malých a velkých písmen a hledá **doslovný podřetězec** shodu, nikoli regulární
výraz. Prázdná hodnota filtru odpovídá všem řádkům. Argumenty filtru u jiné
operace způsobí chybu. Převod zachovává hodnoty jako řetězce,
včetně identifikátorů, jako je `"001"`. CSV obsahující pouze záhlaví je platné a vrací
žádné datové řádky.

Server přijímá nejvýše 16 384 bajtů UTF-8, 100 datových řádků a 32 sloupců.
Záhlaví musí být neprázdná a jedinečná a každý záznam musí odpovídat šířce
záhlaví. Uvozované čárky a nové řádky jsou podporovány. Prázdné záznamy bez polí
jsou odmítnuty jako neshoda šířky. Chybějící vstupy, nepodporované operace,
nesprávně formátované CSV a překročení limitů vedou k viditelným chybovým výsledkům nástroje.

Server nepřijímá adresy URL, neotevírá soubory, nevyhodnocuje vzorce ani neurčuje
číselné datové typy. Převod vrací záznamy kompatibilní s JSON; ne
exportuje tabulku. Jde o aplikační limity, nikoli o limity velikosti zprávy nebo četnosti
na úrovni přenosu. Hostitel by přesto měl omezovat příchozí zprávy,
souběžnost a celkové prostředky procesu. Toto lokální cvičení
neukazuje nasazení vzdáleného HTTP, ověřování, publikování v registru
ani integraci s uživatelským rozhraním hostitele.

## Testy

`python -m pytest -q` testuje nainstalované oficiální SDK pomocí skutečného podprocesu
stdio, nikoli simulovaného přenosu. Pokrývá vyhledávání, generované vstupní
schéma, všechny tři operace, doslovné filtrování, uvozovaná pole, zachování
řetězcových hodnot, prázdné výsledky, nesprávný vstup, přesné limity a jejich
překročení i zdokumentovaného klienta. Test surového přenosu ověřuje moderní
metadata, úplné obálky výsledků a odmítnutí nepodporovaných verzí
bez odesílání `initialize`.

Pro tyto zdrojové soubory Pythonu není k dispozici žádný krok kompilace ani/sestavení. Instalace,
importy, testy a spuštění klienta od začátku do konce jsou příslušné spustitelné
kontroly; nejde o sestavení distribučního balíčku.

## Odkazy

Chování CSV je kód vytvořený v rámci kurikula, nikoli vestavěná standardní knihovna MCP.
Informace o použitých rozhraních SDK najdete zde:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, schémata odvozená z typů a oficiální název balíčku.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  registrace nástrojů a obsluha stdio.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` pro viditelné chyby aplikace.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  režim klienta s připnutou verzí a typované vyhledávání/výsledky výpisu/a volání.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` a `adopt`.

Odkaz na protokol:
[Verzování MCP a kompatibilita](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Klíčová shrnutí

Klient vyhledá lokální nástroj a zavolá ho s textem CSV. Server
vrací strukturované výsledky, zachovává řetězce a odmítá neplatné vstupy.

## Co dál

Vraťte se k [komunitní lekci](../../README.md), nebo pokračujte na
[Lekce z počátků adopce](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->