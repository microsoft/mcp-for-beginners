# Stránkování a velké výsledkové sady

Tato lekce vychází z [specifikace MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Středně pokročilá. **Odhadovaný čas:** 45–90 minut bez času na nastavení
a stahování. Použijte CPython `3.13.17` a oficiální `mcp` SDK `2.3.0`.

Než začnete, dokončete [praktickou implementaci](../README.md) nebo se
vyznáte ve spouštění klienta a serveru Pythonu přes standardní vstup/a výstup
(`stdio`). Kurzor je záložka poskytovaná serverem pro další stránku;
neprůhledný kurzor je takový, který klient považuje za neinterpretovanou hodnotu.

Naučte se vracet omezené stránky, předávat neprůhledný kurzor, zachovat stabilní řazení
a odmítat neplatné kurzory. Spustitelný
[server](../../../../04-PracticalImplementation/pagination/server.py) a [klient](../../../../04-PracticalImplementation/pagination/client.py) používají oficiální SDK.

## Proč stránkovat?

Vrácení celé databáze nebo adresáře může vyčerpat paměť, oddálit první
užitečnou odpověď a překročit limit kontextu nebo požadavků klienta. Načítejte a
zpracovávejte vždy jen omezenou stránku.

MCP podporuje stránkování pomocí kurzorů v `tools/list`, `resources/list`,
`prompts/list`, a `resources/templates/list`. Stránka obsahuje položky a,
pokud existuje další stránka, `nextCursor`. Klient odešle přesně tuto hodnotu jako
`cursor` v následujícím požadavku. Chybějící nebo null `nextCursor` ukončuje procházení.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Spusťte kompletní příklad

V tomto adresáři použijte Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klient spustí vlastní podproces a vypíše názvy všech dvanácti položek ve formátu JSON.
Testovací sada pokrývá tento katalog, přípravek s prázdným kurzorem, laboratorní úlohu s ukládáním do mezipaměti
a praktický příklad v Pythonu.
Vyhledejte `"items": ["Item 001", ... "Item 012"]` a
`"supported_versions"` obsahující `2026-07-28`. Přesný JSON se vypíše na
jeden řádek. Chcete-li skončit dříve, stiskněte Ctrl+C.

Pokud PowerShell blokuje aktivaci, použijte přímo interpret:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
poté `.\.venv\Scripts\python.exe client.py` a
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` po
instalaci. Pokud se import nezdaří, ověřte, že se příkaz k instalaci úspěšně dokončil
v aktivním prostředí.

**Řešení problémů ve Windows:** Zjišťování může vypršet i při použití
`PYTHONUNBUFFERED=1`. Pokud klient nebo testy při čekání na
`server/discover`vyprší, zkontrolujte verze Pythonu a `mcp` , zaznamenejte chybu
a nepředpokládejte, že byl katalog celý projit.

Katalog je veřejný, neměnný a záměrně malý: obsahuje dvanáct zdrojů
poskytovaných po čtyřech na stránku. Nejde o ukázku výkonu databáze ani
autorizace. Oba koncové body jsou místní procesy stdio, nikoli vzdálené služby.

## Porozumění implementaci

### Zpětná volání serveru

[server.py](../../../../04-PracticalImplementation/pagination/server.py) používá nízkoúrovňové `on_list_resources` zpětné volání
SDK, protože potřebuje stránkování výslovně řídit. Zpětné volání je funkce, kterou
SDK zavolá při příchodu požadavku. Toto zpětné volání přijímá parametry stránkování
a vrací `ListResourcesResult`. SDK doplní
údaje serveru a nápovědu pro mezipaměť: private znamená, že výsledek není určen pro sdílenou mezipaměť,
a nulová doba platnosti znamená, že by se neměl znovu použít jako nový výsledek.

Server rozpozná pouze přesné záložky, které může vydat pro verzi katalogu
verze `v1`. Nikdy nepřevádí libovolný vstup na nekontrolovaný posun v seznamu.
Prázdný, nesprávně utvořený, mimo rozsah nebo zastaralý kurzor vrátí `-32602`
(`Invalid Params`), místo aby tiše znovu začal od první stránky. Tento
server nikdy nevydává `""`, takže zde je prázdný kurzor prostě takový, který
nevydal. Jiný server může vydávat `""` jako skutečný kurzor; viz
[Rozlišení prázdného kurzoru od chybějícího](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` vyhledává pouze URI obsažená ve stejném katalogu; neznámá
položka také vrátí `-32602`.

Řetězcová reprezentace těchto záložek není klientským API. Klienti
ji nesmějí parsovat, zvyšovat ani vytvářet vlastní záložky.

### Procházení klientem

[client.py](../../../../04-PracticalImplementation/pagination/client.py) vybere aktuální protokol a odešle
`server/discover` s dotazem na podporované funkce serveru. SDK také obsahuje
předvyplněný výsledek zjišťování při výběru verze. Tento místní výsledek
sám o sobě nedokazuje, že server požadavek obdržel, proto klient kontroluje a
používá skutečnou odpověď.

Procházení pak postupuje takto:

1. Vyžádá první stránku bez kurzoru.
2. Zpracuje vrácené položky a načte jejich zdroje.
3. Předá `next_cursor` beze změny.
4. Skončí pouze tehdy, když neexistuje další kurzor. Kontrola je `cursor is None`, takže
   kurzor s prázdným řetězcem pokračuje v procházení.
5. Odmítne opakovaný kurzor, aby se nezacyklil.

Pomocná funkce `iter_pages(client)` v [client.py](../../../../04-PracticalImplementation/pagination/client.py) implementuje kroky 1,
3, 4 a 5 a postupně vrací jednotlivé stránky.

Tato drobná ukázka shromažďuje názvy dvanácti položek, aby byl výstup přehledný.
U velkých datových sad každou stránku zpracujte nebo poskytujte uvnitř smyčky, místo abyste
uchovávali všechny položky. Omezte také celkový počet stránek, dobu běhu a následná
načítání zdrojů podle rozpočtu své aplikace.

## Rozlišení prázdného kurzoru od chybějícího

Požadavek bez `cursor` žádá o první stránku. Požadavek s
`cursor: ""` žádá o stránku určenou serverem prázdným řetězcem.
Jde o různé požadavky, proto s nimi zacházejte odlišně.

Specifikace [stránkování](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
uvádí:

- Klienti **MUSÍ** považovat kurzory za neprůhledné tokeny.
- Prázdný řetězec je platný kurzor, a proto **NESMÍ** být považován za
  konec výsledků.
- Klienti **MĚLI BY** považovat chybějící `nextCursor` za konec výsledků.
- Neplatné kurzory **BY MĚLY** vést k chybě s kódem `-32602`.
- Klienti **NESMĚJÍ** předpokládat pevnou velikost stránky.

Specifikace [ukládání do mezipaměti](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
doplňuje, že servery **MUSÍ** používat stejné `cacheScope` pro všechny stránky odpovědi
v rámci jednoho požadavku na seznam.

Procvičení: v Pythonu porovnejte kurzor s `None`. `if not cursor` a
`if cursor:` obojí považuje `""` za „žádné další stránky“, takže se procházení předčasně zastaví
a zbytek seznamu se tiše zahodí. V TypeScriptu porovnávejte s
`undefined` místo kontroly pravdivostní hodnoty.

Testy [stránkování](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) používají malý
testovací server, jehož první `nextCursor` je `""`. Každý případ kontrolují
samostatně:

| Test | Požadavek | Co ověřuje |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Bez kurzoru | Server vrátí první stránku a její `nextCursor` je `""`, což znamená, že následují další výsledky. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Server vrátí druhou stránku, nikoli první. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Procházení odešle požadavek bez kurzoru, poté `""`, pak `page-3`, vrátí všech pět položek a každá stránka má stejné `ttlMs` a `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | První stránka z mezipaměti, poté `cursor: ""` | Klient SDK uložil do mezipaměti pouze stránku bez kurzoru. Požadavek s `""` se přesto dostal na server. |

Chcete-li si testy ověřit sami, změňte `if cursor is None` v `iter_pages` na
`if not cursor` a spusťte je. Test procházení selže, protože se načte pouze první
stránka. Poté změnu vraťte zpět.

## Zvolte strategii kurzorů

| Data | Vhodný přístup | Důležité omezení |
| --- | --- | --- |
| Neměnný katalog | Přesné verzované záložky | Odmítnout zastaralé verze |
| Měnící se tabulka | Stabilní klíč a pomocné řadicí kritérium | Definovat chování při vkládání/a mazání |
| Snímek sestavy pořízený v jednom konkrétním okamžiku | ID snímku a poslední klíč | Zneplatňovat uchovávané snímky |
| Soukromý dotaz | Chráněný stav svázaný s volajícím | Znovu autorizovat každou stránku |

Pokud mají řádky stejnou řadicí hodnotu, pomocné řadicí kritérium je další jedinečná hodnota,
například ID položky, které jim zajistí konzistentní pořadí.

Neprůhlednost neznamená šifrování ani nemožnost uhodnutí. Kurzory nejsou autentizací
ani oprávněním ke čtení položky. Base64 reprezentuje data jako text a lze je snadno
dekódovat; nejde o šifrování. Samotné Base64 nezajišťuje integritu ani
důvěrnost. U citlivých dat svažte stav kurzoru s ověřeným
volajícím, dotazem, pořadím řazení, verzí datové sady a dobou platnosti. Odmítněte pozměněný nebo
prošlý stav a do kurzorů nevkládejte tajné údaje.

U databází provádějte řazení, filtrování a omezení stránky přímo u zdroje dat.
Načtení všech řádků a jejich následné rozdělení neřeší nedostatek paměti.
Nepředpokládejte, že pořadí procházení adresáře bude mezi požadavky na stránky stabilní.

## Ověření chování

Testy [protokolu](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) používají skutečné klienty
SDK a podprocesy. Ověřují:

- Všechny tři stránky mají omezenou velikost, jsou seřazené, úplné a nepřekrývají se.
- Poslední stránka nemá kurzor pro pokračování.
- Opakovaný požadavek na první stránku je deterministický.
- Neplatné a zastaralé kurzory selžou místo toho, aby vrátily stránku vypadající jako úspěšná odpověď.
- Uvedené zdroje lze číst; neznámé zdroje selžou.
- Jsou přítomny aktuální typy výsledků a pole mezipaměti.

Testy [stránkování](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) kontrolují
samostatně vynechaný kurzor a kurzor s prázdným řetězcem, jak je popsáno v části
[Rozlišení prázdného kurzoru od chybějícího](#tell-an-empty-cursor-from-an-omitted-one).
V tomto adresáři spusťte oba soubory:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Po [nastavení Inspector CLI](../README.md#inspector-cli-setup), spusťte:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Příkaz Inspectoru pro výpis může automaticky následovat kurzory a zobrazit všech
dvanáct položek. Jednotlivé stránky po čtyřech položkách si prohlédněte pomocí testů SDK.

## Pokračujte ve studiu

**Zamyslete se:** Proč musí klient předat `nextCursor` beze změny? Server
určuje význam záložky; její vytvoření nebo úprava může vybrat
nesprávnou stránku nebo způsobit chybu neplatného kurzoru.

Prošli jste tři omezené stránky a zjistili, že kurzor není
oprávněním k přístupu. Vraťte se k části [praktická implementace](../README.md), nebo
pokračujte k [osvědčeným postupům](../../08-BestPractices/README.md) a
[případovým studiím](../../09-CaseStudy/README.md). Podrobnější informace o správě kontextu
najdete v nepovinné lekci [o správě kontextu](../../05-AdvancedTopics/mcp-contextengineering/README.md) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->