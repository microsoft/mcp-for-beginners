# Osvědčené postupy při vývoji MCP

[![Video lekce o osvědčených postupech při vývoji MCP](../../../translated_images/cs/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Video je doplňkové. Aktuální informace najdete ve verzovaných pokynech a spustitelných příkladech
níže.

## Přehled

Vytvářejte spolehlivé nástroje Model Context Protocol (MCP) kontrolou tří věcí:
zpráv mezi klientem a serverem, chování aplikace a
externích služeb, které volá. Úspěšný jednotkový test sám o sobě nedokazuje, že
klient a server spolu komunikují nebo že je nasazení připravené pro produkci.

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Zahrnuje místní server a klient MCP v Pythonu a také volitelné cvičení
zaměřené na spolehlivost se SQLite. Příklady používají fiktivní data a nevyžadují
cloudový účet ani klíč k API modelu.

**Úroveň:** Středně pokročilá. **Doba:** 20–40 minut bez započítání instalace a stahování.

## Než začnete

Dokončete lekci [Praktická implementace](../04-PracticalImplementation/README.md)
nebo odpovídající cvičení, v němž vytvoříte první server a klienta MCP. Měli byste znát
funkce Pythonu, objekty JSON, nástroje příkazového řádku a pojmy MCP
*klient*, *server*, a *nástroj*. Zkušenosti s produkčním nasazením nepotřebujete.

Začněte níže uvedeným vyhledáváním dokumentů a pomocí jeho testů propojte každou
praktickou činnost s pozorovatelným výsledkem. Po ověření znalostí si zvolte
volitelnou lekci o spolehlivosti nebo pokračujte případovými studiemi.

## Cíle výuky

Na konci této lekce budete umět:

- Navrhovat cílené nástroje s omezenými vstupy a strukturovanými výstupy.
- Rozlišovat chyby protokolu od selhání při provádění nástroje.
- Kombinovat nástroje, aniž byste skrývali chyby nebo opakovali nejisté zápisy.
- Testovat chování aplikace, komunikaci klienta se serverem a nezpracované zprávy
  odděleně.
- Plánovat řízení přístupu, monitorování, ukládání do mezipaměti a testy výkonu, aniž byste
  zaměňovali cvičení za produkční nasazení.

## Základní principy MCP

MCP používá JSON-RPC 2.0 (požadavky určují metodu a mají ID pro přiřazení
odpovědi), nikoli standardizovanou sadu tras REST, jako jsou například
`GET /tools` nebo `POST /mcp/execute`. V případě Streamable HTTP posílejte metody JSON-RPC
na koncový bod MCP POST serveru. Při použití stdio vyměňujte zprávy oddělené novým řádkem
s procesem serveru prostřednictvím jeho standardních vstupních a výstupních proudů.

SDK (sada pro vývoj softwaru) poskytuje kód pro implementaci klienta nebo
serveru. Schéma popisuje podobu a omezení vstupu či výstupu.
Autorizace určuje, zda může identifikovaný volající provést určitou akci.
Operace je *idempotentní* tehdy, když její opakování nezopakuje její účinek.

### Začněte zjišťováním a voláním nástroje

Místní příklad v další části této lekce postupuje následovně:

1. Klient se serveru zeptá, které verze protokolu a funkce podporuje.
   Tento krok se nazývá *zjišťování* a používá `server/discover`.
2. Klient ověří, že server podporuje `2026-07-28` a zavolá
   `search_documents`. Testy také kontrolují dostupné nástroje.
3. Server vrátí výsledek; klient ověří, zda nástroj nevrátil chybu, a
   před použitím výsledek zkontroluje.

Každý požadavek nese verzi protokolu, identitu klienta a jeho
funkce v objektu metadat nazvaném `_meta`. Tato metadata nejsou důkazem
totožnosti: chráněné operace stále vyžadují ověření a autorizaci.
V této revizi se požadavky neopírají o navázání spojení MCP ani o relaci protokolu.

Při použití Streamable HTTP posílejte hlavičky `MCP-Protocol-Version` a `Mcp-Method` .
Posílejte také `Mcp-Name` pro `tools/call`, `resources/read`a `prompts/get`.
Hodnota každé hlavičky musí odpovídat příslušnému poli v těle požadavku.
Místní cvičení používá stdio, a proto tyto hlavičky HTTP netestuje.

### Funkce, které je třeba ověřit podle potřeby

Ukázka používá jen malou podmnožinu MCP. Pokud vaše aplikace přidá další
funkce, testujte je samostatně:

| Pokud vaše aplikace potřebuje… | Ověřte toto chování |
| --- | --- |
| Výsledky nebo opakovaně použitelné odpovědi | `resultType` je `"complete"` nebo `"input_required"`, případně `"task"` , pokud byla dohodnuta rozšířená funkce Tasks. Odmítněte neznámou hodnotu. Zjišťování, seznamy a čtení prostředků obsahují informace o ukládání do mezipaměti: `ttlMs` popisuje, jak dlouho lze odpověď znovu použít, a `cacheScope` popisuje, kde ji lze znovu použít. |
| Oznámení změn | Přihlaste se k odběru pomocí `subscriptions/listen`. Oznámení změny je oddělené od aktualizací průběhu konkrétního požadavku. |
| Více výměn zpráv k dokončení požadavku | Požadavek s více koly komunikace (MRTR) pokračuje se stejným `requestState` a novým ID JSON-RPC. Než server tomuto stavu důvěřuje, ověří jeho integritu, volajícího, původní požadavek a dobu platnosti. |
| Dlouhotrvající úlohy | Použijte volitelné rozšíření Tasks namísto experimentálního API Tasks z `2025-11-25`. ID úlohy nezabrání duplicitním zápisům. |

Použijte SDK implementující zvolenou revizi a poté otestujte zprávy odesílané
přes skutečný transport. Úspěšný import ani samotné nastavení verze
kompatibilitu nezaručují. Podpora starších klientů je samostatnou
volbou, která vyžaduje vlastní testy. Podrobnosti uvádějí [pravidla verzování][versioning],
[vazba na transport][http]a [protokol změn][changelog] .

## Oficiální osvědčené postupy MCP

### Kontrola uživatelem a autorizace

Specifikace [nástrojů][tools] doporučuje, aby byl člověk součástí procesu, aby byla činnost nástrojů viditelná
a aby se zobrazovaly výzvy k potvrzení, zejména u citlivých operací. Nestanovuje
však **žádné** konkrétní uživatelské rozhraní ani nové potvrzovací
dialogové okno před každým voláním nástroje. Zvolte zásady schvalování aplikace
podle rizikovosti operace; schválení nikdy nepoužívejte jako náhradu za autorizaci
na serveru.

U každého chráněného požadavku ověřujte identitu a oprávnění. Odvoďte
hlavní identitu z důvěryhodného transportu nebo kontextu serveru, nikoli z hodnoty
`caller_id`, role nebo tenanta dodané modelem. Vrácené ID dokumentu nebo identifikátor pracovního postupu označuje
stav, ale samo o sobě k němu neposkytuje přístup.

U vzdálených nasazení HTTP dodržujte [specifikaci autorizace][auth]
a požadavky na transport, včetně ověřování Origin, odpovídajícího
ověřování, limitů rychlosti a omezení velikosti požadavků. Přihlašovací údaje
omezujte na zamýšleného vydavatele a příjemce. Nepředávejte dál nadřazený
token jako univerzální přihlašovací údaj.

### Vstupy, výstupy a hranice funkcí

Popište vstupy pomocí JSON Schema a při provádění vynucujte stejná omezení.
Používejte úzce zaměřené operace, například `search_documents(category, limit)` místo
univerzálního nástroje pro spouštění SQL. Hodnoty databáze předávejte pomocí zástupných symbolů;
SQL nesestavujte spojováním argumentů ani se nespoléhejte na filtrování klíčových slov.

Vracejte pouze pole potřebná volajícímu. Pokud nástroj deklaruje `outputSchema`,
jeho `structuredContent` musí odpovídat. Popisy nástrojů, anotace,
texty prostředků a obsah z navazujících systémů považujte za data, nikoli za pokyny nebo autoritu.

Nevytvářejte nové závislosti na zastaralých Roots, Sampling, Logging ani Dynamic
Client Registration. Registr [zastaralých funkcí][deprecated] vysvětluje
cesty migrace a období kompatibility.

## Příklady praktické implementace

### Spuštění vyhledávání dokumentů

Požadavky: **Python 3.13**, včetně `sqlite3`, a přístup k internetu pro
instalaci připnutých závislostí. V kořenovém adresáři repozitáře vytvořte virtuální
prostředí a aktivujte ho:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

V systému macOS nebo Linux použijte `python3 -m venv .venv` a
`source .venv/bin/activate` místo toho. Následující příkazy pak spusťte z kořenového adresáře
repozitáře. Proměnná prostředí nastaví nebuffrované standardní proudy Pythonu pro
klienta a jeho podřízený proces serveru:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

V systému macOS nebo Linux nastavte `export PYTHONUNBUFFERED=1` místo toho a v cestách použijte lomítka
.

Klient sám spustí a zastaví svůj server stdio. Výstup JSON na standardním výstupu obsahuje dva průvodce a jednu
referenční příručku:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

Příkaz testování končí řetězcem `Ran 7 tests` a `OK`. Chcete-li prověřit jednu hranici,
otevřete `test_practices.py` a vyhledejte
`test_workflow_does_not_report_partial_success`: selhání povinného vyhledávání musí
způsobit selhání pracovního postupu, nikoli vrátit neúplný seznam četby.

Pokud `python` není nalezen, nainstalujte Python 3.13 a znovu otevřete terminál. Pokud se zobrazí
`No module named 'mcp'` , aktivujte stejné virtuální prostředí, které jste použili
při instalaci, a znovu spusťte příkaz `pip install` . Pokud `server/discover`
vyprší časový limit, ověřte, že je `PYTHONUNBUFFERED` nastaven v terminálu, v němž běží
klient. V systému Windows může při tomto nastavení přesto dojít k vypršení časového limitu. Pokud přetrvá,
spusťte příkaz znovu a prohlédněte si chybu. Během vyšetřování můžete pokračovat s
[doprovodným cvičením zaměřeným na spolehlivost](./reliability-sidecars/README.md)
. Pokud test selže, ověřte, že se spouští z kořenového adresáře repozitáře
s připnutými závislostmi; částečný výsledek nepovažujte za úspěch.

Otevřete úplné zdrojové soubory, místo abyste skládali SDK z útržků:

- [Operace serveru a databáze](../../../08-BestPractices/samples/python/server.py)
- [Klient SDK a omezený pracovní postup](../../../08-BestPractices/samples/python/client.py)
- [Testy aplikace, SDK a komunikace na úrovni protokolu](../../../08-BestPractices/samples/python/test_practices.py)
- [Připnutá závislost](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Jde o místní cvičení se stdio, pevně danou demonstrační identitou a
> dočasnou databází. Nejde o vzdálenou službu s ověřováním pro více uživatelů.
> Filtr podle vlastníka ukazuje, jak důvěryhodná identita omezuje dotaz;
> neimplementuje však ověřování ani produkční omezování rychlosti.

### Udržujte nástroj úzce zaměřený

`search_documents` přijímá kategorii a limit. Jeho typové anotace Pythonu
a omezení Pydantic vytvářejí vstupní schéma SDK: kategorie je
výčet a limit je striktní celé číslo od 1 do 20. Model nemůže zvolit
cestu k databázi ani volajícího pomocí deklarovaných argumentů nástroje.

Obslužná funkce předává práci funkci `query_documents`, která nezávisle ověřuje své
vstupy aplikace. Díky tomu lze přímá volání testovat bez spuštění serveru MCP.
Databázi otevírá pouze pro čtení a vybírá konkrétní
sloupce v deterministickém pořadí s omezením předaným jako parametr:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Toto je úryvek z `query_documents`, nikoli samostatný program.
Pokyny k předávání parametrů pro [SQLite][sqlite] najdete v dokumentaci příslušného API.
V nasazené službě získávejte `caller_id` z ověřeného kontextu požadavku a
používejte databázový účet s minimálními potřebnými oprávněními.

### Jasně definujte smlouvy pro výsledky a chyby

`SearchResult` definuje `matches` a `returned_count`. SDK generuje své
výstupní schéma a kromě strukturovaného obsahu vytváří také textový blok obsahu ve formátu JSON.
je délka této omezené stránky, nikoli odhad počtu `returned_count` všech shod.
Prázdný výsledek znamená úspěšný dotaz bez odpovídajících záznamů. Chyba databáze

není prázdný výsledek: obslužná funkce zaznamená výjimku u
a vyvolá chybu SDK `stderr`
s řízenou a užitečnou zprávou. Klientovi `ToolError` nevrací cestu k databázi ani text výjimky.
Smlouva

chyb nástrojů [rozlišuje chyby protokolu][tools] (požadavek (nelze zpracovat jako zprávu MCP)
od chyb nástroje) (požadovaná (operace selhala)
Selhání):

| Očekávané zpracování | Chybně formátovaný JSON-RPC nebo neznámá metoda |
| --- | --- |
| Chyba protokolu; zkontrolujte její kód. | Nepodporovaná verze protokolu |
| Zvolte vzájemně podporovanou verzi nebo operaci ukončete. | Chyba ověření nebo provedení nástroje |
| Výsledek nástroje s | Neznámý prostředek `isError: true`. |
| Neplatné parametry | , nikoli starší (`-32602`)Odpojení po odeslání zápisu `-32002`. |
| Výsledek není znám; nejprve ho ověřte. | Nepodporovaná verze vrací |

Výsledek nástroje obsahující chybu nikdy nepovažujte za úspěšný obchodní výstup. `UnsupportedProtocolVersionError` (`-32022`).
Klient kontroluje

a ověřuje `is_error` oproti `structured_content` před použitím. Úspěch nástroje neodvozujte pouze z kódu HTTP 200.
`SearchResult` Osvědčené postupy testování

## Testy aplikace

### Ukázkové testy

ověřují výsledky omezené podle vlastníka, deterministické pořadí, `QueryTests` limity, platnou prázdnou stránku, neplatné vstupy, hodnoty v uvozovkách a chování při chybějící databázi.
Dočasná testovací data izolují testy a po každém spuštění se odstraní.
Nepotřebují cloudový účet ani LLM.
Externí službu nahraďte testovacím dvojníkem pouze tehdy, když ji potřebujete izolovat.

Například falešný klient MCP může ověřit zpracování chyb pracovního postupu, ale
nedokáže prokázat, že fungují skutečné zprávy, zjišťování, schémata ani transport.
Testy SDK a komunikace na úrovni protokolu

### spouštějí skutečný proces serveru a používají nainstalovaného klienta MCP

`ProtocolTests` . Odesílají
, kontrolují nabízenou revizi a před výpisem a voláním nástrojů používají `server/discover`odpověď. Je to důležité, protože testované SDK může naplnit svou mezipaměť zjišťování pomocí
aniž by
se dotázalo serveru. Samotné nastavení verze nedokazuje, že ji server podporuje. `Client(..., mode="2026-07-28")` Test SDK kontroluje schéma nástroje, strukturované i textové výsledky JSON a
neplatná volání. Samostatný test nezpracovaných zpráv stdio kontroluje samotné zprávy,

včetně metadat požadavku,
, informací o mezipaměti, identity serveru a
chyby nepodporované verze. Tím lze odhalit rozdíly, které SDK skrývá. `resultType`; informace o mezipaměti, identitu serveru a
chybu nepodporované verze. Tím lze odhalit rozdíly, které SDK skrývá.

Test podprocesu spustí zdokumentovaný příkaz klienta a analyzuje jeho výstup.
Test selhání pracovního postupu ověřuje, že neúspěšné povinné vyhledání nevede k
úspěšnému, ale neúplnému seznamu četby.

Jde o cílené regresní testy, **nikoli o úplnou sadu testů shody s MCP**.
Neověřují hlavičky HTTP, kontroly Origin, OAuth, odběry, MRTR,
úlohy ani produkční zátěž. Před deklarováním podpory přidejte testy funkcí a nasazení, které používáte.
které používáte.

### Automatizace testování

Spouštějte zdokumentované `unittest` příkazy v CI s nainstalovanou připnutou závislostí
a nechte neúspěšné návratové kódy selhat úlohu. Jako důkazy uchovávejte verzi běhového prostředí,
verze závislostí, příkazy a výstupy.

Udržujte oddělené tři druhy důkazů:

1. Testy aplikace potvrzují obchodní chování a zpracování chyb.
2. Testy protokolu potvrzují ověřené chování přenosu a funkcí.
3. Testy nasazení potvrzují chování s vaším proxy serverem, poskytovatelem identity,
   databází, limity prostředků a konfigurací monitorovatelnosti.

Modelově řízený test od začátku do konce poskytuje další důkazy o výběru nástrojů,
zkušenosti se schvalováním a prezentaci výsledků. Nenahrazuje opakovatelné
testy protokolu.
Používejte fiktivní testovací data a testovací identity s nejnižšími potřebnými oprávněními, nikoli
natvrdo zadaný bearer token.

## Vzory návrhu pracovních postupů MCP

### Řetězení a kompozice

Použijte [klienta `reading_list`](../../../08-BestPractices/samples/python/client.py) jako malý
příklad kompozice. Provede dvě nezávislá vyhledání, ověří oba
výsledky a pak sestaví jeden výstup uspořádaný podle kategorie. Pracovní postup má
limit 10 sekund a vytvoří přesně dvě podřízené úlohy.

Například opakování idempotentního vytvoření požadavku by nemělo vytvořit druhý
požadavek. Vyhledání pouze pro čtení je jednodušší, ale stále vyžaduje časový limit a
zpracování chyb.

V řetězci zpracování dokumentu výslovně definujte každý přechod:

| Fáze | Kontrakt k ověření před další fází |
| --- | --- |
| Načtení | Autorizované ID dokumentu, omezený počet bajtů a podporovaný typ média. |
| Extrakce | Text a stav extrakce; při neúspěšné extrakci žádné shrnutí. |
| Klasifikace | Hodnota z dokumentované množiny kategorií včetně původu. |
| Shrnutí | Shrnutí propojené se zdrojovým ID a verzí obsahu. |

Předávejte pouze potřebná pole, nikoli celý výsledek předchozího nástroje. Ukládejte
stav mezi voláními pod výslovným identifikátorem, je-li to potřeba, a při každém použití tohoto
identifikátoru ověřte oprávnění. Nespoléhejte na to, že si spojení pamatuje předchozí volání.

### Dispečer a paralelní zpracování

Pokud dispečer vybírá mezi extraktory, použijte mapování formátu na obslužnou rutinu
z výslovného seznamu povolených možností. Nepodporované formáty odmítněte místo dynamického importu kódu nebo
sestavování názvu nástroje z libovolného vstupu. Oprávnění znovu ověřte v
cíli; směrování nepředává oprávnění.

Paralelizujte pouze nezávislou práci. Ukázka `TaskGroup` ruší sourozenecké
úlohy, když povinná větev selže, a nehlásí úspěch, dokud nejsou dokončeny obě
větve. Pro rozvětvení podle počtu vstupů použijte omezenou frontu a počet pracovníků
místo vytváření jedné úlohy na každý dokument. Určete, zda jsou povoleny částečné výsledky, a
reprezentujte je výslovně.

### Obnova po chybě a bezpečné opakování

Závislost určenou pouze pro čtení opakujte jen při zdokumentovaných přechodných selháních, s
omezeným počtem pokusů, celkovým časovým limitem, prodlevou, náhodným rozptylem a případnými příslušnými
`Retry-After` pokyny. Neopakujte chyby validace ani oprávnění.
Zdroj a aktuálnost schválené náhradní varianty označte, místo abyste tiše
nahrazovali data daty s odlišným významem.

U zápisů není vypršení časového limitu ani zrušení důkazem, že se akce neprovedla.
Zachovejte stejný stabilní klíč operace, svažte jej s volajícím, verzí nástroje
a vstupy určujícími účinek a před dalším pokusem ověřte autoritativní stav.
Ani pokračování MRTR nezajišťují idempotenci vedlejších účinků.
Zajistěte integritu pokračování a vynucujte jednorázové použití na straně serveru nebo
deduplikaci, pokud to aplikace vyžaduje.

## Doplňující lekce o návrhu nástrojů

[Navrhujte nástroje, které si model může vybrat a kterým může klient důvěřovat](./tool-design/README.md)
podrobněji rozebírá strukturované výsledky, omezení JSON Schema 2020-12, porušení výstupního schématu,
pravidla pro názvy nástrojů, stabilní `tools/list` pořadí a připínání zkontrolovaných
definic, aby se změněný popis před použitím odmítl. Její testy se spouštějí
offline s klientem v rámci procesu:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Doplňující lekce o spolehlivosti

[Bezpečné opakování volání nástrojů MCP: vzor pomocné komponenty pro spolehlivost][sidecar] obsahuje
šest deterministických testů vkládajících selhání, které pokrývají ztracené odpovědi, obnovu po
restartu, změněné vstupy, nejistá tvrzení a souběžné přijímání požadavků.

Z kořenového adresáře repozitáře spusťte:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Tyto pomocné nástroje používají pouze Python a SQLite. Jde o **běžný aplikační
kód, nikoli o koncové body protokolu MCP**. Úspěšné testy prokazují algoritmus
obnovy, nikoli shodu s protokolem. Návrh definice nástroje v doprovodném materiálu
ilustruje kontrakt adaptéru; pomocný nástroj jej neregistruje ani neověřuje.

Kontrolní bod operace je důkazem toho, co vaše aplikace zaznamenala.
Externí účinek potvrzuje autoritativní zpětné načtení z cílového systému.
Pokud tento důkaz chybí nebo si odporuje, zastavte se a neodhadujte, zda je
opakování bezpečné.

## Optimalizace výkonu

### Ukládání do mezipaměti a limity prostředků

Než začnete používat mezipaměť, měřte. Ukázka dokumentu vrací nejvýše 20 malých záznamů,
neudržuje mezipaměť výsledků a používá časový limit čekání na zámek SQLite. Tento
časový limit **není** obecným časovým limitem provádění dotazů. Časový limit pracovního postupu klienta
omezuje dobu čekání; zrušení nezaručuje, že se blokující
databázová operace okamžitě zastavila.

Do klíče mezipaměti produkčních výsledků zahrňte rozsah autorizace, normalizované
argumenty, verzi schématu a příslušnou verzi dat.
Přístup k mezipaměti znovu autorizujte, používejte omezenou dobu uchovávání a po změnách mezipaměť zneplatněte.
Nikdy znovu nepoužívejte výsledek z mezipaměti jednoho tenanta pro jiného tenanta.

Nápovědy protokolu k mezipaměti představují odlišný kontrakt. Respektujte `ttlMs` a
`cacheScope` při zjišťování, výpisech a prostředcích; automaticky tím ale
neumožníte ukládání libovolných výsledků nástrojů do mezipaměti. Seznamy nástrojů vracejte v deterministickém pořadí.

Omezte souběžnost, délku fronty, velikost datových částí, fondy připojení a časové limity
závislých služeb. Používejte atomický omezovač rychlosti na vhodné hranici nasazení;
počítadlo lokální pro proces nesdílí kvótu mezi více replikami.

### Monitorovatelnost a zátěžové testy

Ponechte stdio `stdout` výhradně pro zprávy MCP. Diagnostiku posílejte do `stderr`
a pro strukturované trasování používejte OpenTelemetry. Nezaznamenávejte tokeny, obsah dokumentů
ani nezpracované identifikátory uživatelů. Používejte štítky s omezenou kardinalitou, například název nástroje
a výsledek, nikoli ID požadavků jako štítky metrik.

Zaznamenávejte rozložení latence (například p50, p95 a p99), propustnost, chybovost
míru, dobu čekání ve frontě, paměť, CPU a vytížení závislých služeb. Rozlišujte chyby aplikace
od selhání přenosu. Stanovte prahové hodnoty přijatelnosti podle definované
zátěže a cíle služby, nikoli podle nevysvětleného průměru.

Zátěžově testujte skutečný přenos pomocí platných požadavků MCP a realistických testovacích dat.
Zahrňte zahřívací fázi, náběh zátěže, ustálenou zátěž a dobu zotavení. Ověřte, že
výsledky zůstávají správné při souběhu, omezení rychlosti a simulovaných selháních.
Obecný test HTTP vůči vlastní `/execute` cestě neprokazuje interoperabilitu MCP
ani kapacitu.

## Implementace SDK s odkazy na zdrojový kód

Při porovnávání registrace SDK a nastavení přenosu napříč jazyky použijte úplné projekty z [modulu 04](../04-PracticalImplementation/README.md)
:

- [server v Pythonu](../../../04-PracticalImplementation/samples/python/server.py)
  a [klient](../../../04-PracticalImplementation/samples/python/client.py).
- [server v TypeScriptu](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [server v JavaScriptu](../../../04-PracticalImplementation/samples/javascript/index.js).
- [nástroj v C# nástroj](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  a [hostitel](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [aplikace v Javě](../04-PracticalImplementation/samples/java/containerapp/README.md).

Tyto projekty mají vlastní závislosti a požadavky na ověření.
Testy modulu 08 tyto projekty nesestavují ani necertifikují. Před spuštěním si v souboru
README každého projektu ověřte cílovou revizi a postup nastavení.

Lokální ukázka v Pythonu používá stejné skutečné `MCPServer`, `@server.tool()`,
`Client`a `StdioServerParameters` rozhraní jako projekt v Pythonu. Nezavádí
náhradní `ITool` rozhraní, vymyšlené třídy odpovědí nástrojů ani
vlastní koncové body REST, jako by šlo o rozhraní API SDK MCP.

## Procvičení

Nejprve pomocí stávajících testů odpovězte na tyto otázky:

1. Co se stane, když selže kterékoli z povinných vyhledání?
2. Proč úspěšný lokální test nedokazuje, že je vzdálený uživatel autorizován?
3. Pokud se odpověď na vytvoření požadavku ztratí, je bezpečné vytvořit požadavek znovu?

Kontrola odpovědí: pracovní postup selže; ukázka používá pevně danou demonstrační
identitu namísto vzdáleného ověřování; a výsledek zápisu není znám,
proto jej před opakováním ověřte.

Jako volitelné rozšíření upravte pracovní postup s dokumenty tak, aby přijímal TXT, PDF
a DOCX prostřednictvím výslovně definovaných,
autorizovaných odkazů na dokumenty. Nejprve implementujte jeden formát a pak přidejte:

1. Schéma s omezenými vstupy, zdokumentovanými výstupy a chybami pro nepodporované formáty.
2. Jednotkové testy extrakce a klasifikace s fiktivními testovacími daty.
3. Integrační test SDK, který ověří skutečné zjišťování a strukturované výsledky.
4. Test selhání, který zabrání shrnutí po neúspěšné extrakci.
5. Omezenou dávku zpracovávanou paralelně s výslovnými pravidly pro částečné selhání.
6. Samostatný návrh idempotence a ověřování výsledku před přidáním jakéhokoli zápisu.

Zaznamenejte přesné příkazy a pozorované výsledky. Rozlišujte, co jste otestovali, od
toho, co jste netestovali. Lokální testovací data nedokazují produkční
ověřování, výkon ani nasazení v cloudu.

## Shrnutí

Cílené nástroje s omezeným rozsahem a výslovné chyby usnadňují testování pracovních postupů.
Chování aplikace, skutečné zprávy MCP a kontroly nasazení testujte
odděleně. U nejistého zápisu před opakováním ověřte cílový systém.

## Další reference

- [Specifikace `2026-07-28` MCP][spec]
- [Verzování a kompatibilita][versioning]
- [Nástroje, schémata, výsledky a chyby][tools]
- [Streamable HTTP][http]
- [Požadavky s více koly komunikace][mrtr]
- [Rozšíření Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Zastaralé funkce][deprecated]
- [SDK pro Python](https://github.com/modelcontextprotocol/python-sdk)
- [Komunita vývojářů Microsoft Foundry](https://aka.ms/foundrydevs)

## Co dál

Předchozí: [Praktická implementace](../04-PracticalImplementation/README.md).
Volitelné: [Bezpečné opakování a pomocné komponenty pro spolehlivost][sidecar] podrobněji se věnuje
případu nejistého zápisu a vrací se k této lekci.
Další: [Případové studie](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->