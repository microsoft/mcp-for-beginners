# Testování a ladění

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použijte CPython **3.13.17**, **mcp 2.3.0**, a volitelný Inspector **2.18.0**.
Adresář [s testy](../../../../11-MCPServerHandsOnLabs/solution/tests) obsahuje spustitelný zdrojový kód, nikoli pseudokód.
Vyhraďte si 45–90 minut bez započítání přípravy. Dokončete
[vývoj nástrojů](../06-Tools/README.md) a
[offline přípravu](../solution/README.md#run-without-external-services).
Živé kontroly databáze a poskytovatele vyžadují volitelné služby z laboratoří 04
a 07; offline část můžete dokončit i bez nich.

## Výukové cíle

- Implementovat sady jednotkových a integračních testů.
- Zvolit vhodné hranice testování nástrojů/databází.
- Ladit chyby protokolu, aplikace, databáze a poskytovatele.
- Ověřit výkon při realistickém zatížení.
- Sledovat výsledky pomocí využitelné telemetrie.
- Automatizovat deterministické kontroly v CI.

## Spuštění offline sady testů

V adresáři `solution`, po instalaci `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Testovací soubor | Důkazy | Nedokazuje |
| --- | --- | --- |
| `test_protocol.py` | Skutečný oficiální klient/směrování serveru, všechny nástroje, deterministické pořadí seznamu, MRTR, validaci, zamítnutá úložiště, chyby závislostí | Vynucení zásad databází |
| `test_stdio.py` | Skutečný přenos JSON-RPC přes podproces, zjišťování, `resultType`, chybu verze, chybu chybějícího zdroje, MRTR, protokolování na stderr bez oznámení protokolového logování | Autorizaci HTTP ani interoperabilitu hostitele |
| `test_database.py` | Nastavení v rámci transakce, vazbu parametrů, vrácení změn/smlouvu vydání | Vynucování RLS systémem PostgreSQL |
| `test_embeddings.py` | Skutečného klienta HTTP s vloženým transportem, nasazení/těla/smlouvu cílové skupiny, chyby poskytovatele | Živý požadavek Foundry |
| `test_documents.py` | Aktuální cílové příkazy, Python/syntaxi SQL, tvary JSON, úryvky zdrojového kódu, místní odkazy | Chování konfigurace/cloudu za běhu |
| `test_live_database.py` | Skutečné RLS s omezenou rolí a opětovné použití fondu, jsou-li nakonfigurovány | Vysokou dostupnost cloudu ani produkční škálování |

Testovací náhražky implementují rozhraní externího úložiště/a poskytovatele. Aplikace
neobsahuje režim simulace ani příznak pro obcházení. Testovací rozhraní běží v testovacím
kořenu kompozice se stejnou registrací nástrojů a skutečnou sadou SDK.

## Kontrola chování při více kolech komunikace

Ruční test MRTR kontroluje průběžný výsledek `InputRequiredResult`, potvrzuje
tvar schématu metody/a opakuje pokus s `ElicitResult`. Zkouší také odpověď
o nepovoleném úložišti a výsledky odmítnutí/a zrušení. Test JSON-RPC
sleduje stejný průběh přes skutečnou rouru stdio.

Testovací klient používá aktuální režim a výslovně odesílá `server/discover`,
ověří a přijme odpověď a zkontroluje zvolenou verzi protokolu.
Regresní test spouští vstupní bod ukázkového klienta přes skutečné směrování SDK
a vyžaduje požadavek na zjištění i při syntetické mezipaměti zjišťování v režimu fixed.
Neinicializuje starší relaci ani neodvozuje podporu protokolu pouze z
verze balíčku.
`input_required` je průběžný výsledek, nikoli úspěšně dokončený protokol.

## Samostatně ověřte skutečný PostgreSQL

Zřiďte a naplňte vyhrazenou databázi podle pokynů v
[laboratoři 04](../04-Database/README.md). Nastavte `TEST_DATABASE_URL` omezené přihlašovací údaje pro
běhový účet a spusťte:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Test nikdy nevytváří ani nemaže databázi. Odmítá považovat přihlašovací údaje superuživatele nebo
`BYPASSRLS` za platný důkaz. Používá fond s jedním připojením k
ověření opětovného použití kontextu, kontroluje známé součty pro Seattle a/Redmond, zamítnutí bez kontextu
vynucené vrácení změn a pokus o zakázaný zápis.

Bez tohoto DSN pytest živou kontrolu přeskočí. Zbytek sady testů
nedokazuje, že PostgreSQL vynutil RLS. Použijte vyřaditelnou naplněnou databázi, nikoli
produkční přihlašovací údaje.

## Ladění podle hranic

Začněte pomocí `test_protocol.py` pro chování aplikace a pak `test_stdio.py` pomocí
sériování/a rámování. Při živých chybách zkontrolujte připojení k databázi pomocí
omezeného účtu před spuštěním hostitele MCP. Konfiguraci poskytovatele ověřte
nezávisle pomocí schválených nástrojů a anonymizovaných protokolů.

Použijte body přerušení v `operation`, transakci úložiště a adaptéru
poskytovatele. Zaznamenávejte název nástroje, výsledek a dobu trvání, nikoli vstupní hodnoty ani přístupové tokeny.
Výstup stderr ponechte viditelný operátorovi; nikdy nepřidávejte diagnostická `print` volání do
stdout serveru stdio.

Server zapisuje protokoly prostřednictvím modulu Pythonu `logging` na stderr. Protokolové logování MCP je v 2026-07-28 zastaralé, proto ukázka nevolá pomocnou funkci SDK pro
oznámení protokolového logování. Test rozhraní ověřuje, že požadavek obsahující
klíč
metadat `io.modelcontextprotocol/logLevel` stále nevyvolá žádné
`notifications/message`, že se řádek protokolu operátora objeví na stderr a
že stdout obsahuje pouze JSON-RPC. Nevolá odstraněnou trvalou metodu
nastavení úrovně protokolování. Spusťte sadu testů s varováními jako chybami a ověřte, že aplikace nepoužívá
žádnou zastaralou pomocnou funkci SDK:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Navrhování smysluplných zátěžových testů

Latence je doba, kterou trvá vyřízení požadavku. Latence p95 je hodnota, na které nebo pod kterou spadá 95 % naměřených latencí požadavků. Úloha průběžné integrace
automaticky spouští kontroly při změnách. (CI)
Úloha

Používejte syntetická data a oddělené identity pro zátěžové testy. Zvyšujte souběžnost po etapách,
přičemž zachovávejte pevný korpus dotazů/pro relevanci. Měřte latenci p50,/p95,/p99, míru časových limitů,
čekání na fond, využití procesoru databáze,/I/O, omezování požadavků poskytovatelem a správnost napříč
úložišti. Zahrňte zrušení, odpovědi poskytovatele 429/a 5xx, prázdné mezipaměti a jeden pomalý
dotaz, zatímco je aktivní jiné úložiště.

Uveďte velikost datové sady, limity fondu, konfiguraci indexů, hardware,/úroveň služby,
mix požadavků a naměřenou dobu trvání. Rychlá simulovaná smyčka nástroje je mikrobenchmark směrování,
nikoli výsledek produkční propustnosti nebo izolace mezi tenanty.

## Požadavky CI

CI by mělo používat CPython 3.13.17, nainstalovat `solution/requirements-test.txt`a spustit
`python -m pytest -q` z `solution`. Při nenulovém návratovém kódu úlohu označte jako neúspěšnou.
Výchozí kontroly nevyžadují živé přihlašovací údaje. Přihlašovací údaje pro integrační testy
omezujte na chráněnou úlohu spouštěnou na vyžádání; nezpřístupňujte je nedůvěryhodnému kódu.

Sestavení kontejneru, nasazení do cloudu a interakce s uživatelským rozhraním jsou samostatné kontroly,
nikoli předpoklady spojené s úspěšným jednotkovým testem.

## Ověřte

Do požadavku určeného pouze pro testy vložte nesprávné úložiště a do simulovaného transportu vložte chybnou odpověď poskytovatele.
Ověřte, že každá chyba nastane na očekávané hranici.
Poté změny odstraňte a test spusťte znovu. Sepište, jaké důkazy by byly potřeba
k ověření každé externí závislosti ve skutečném prostředí.

Ověřte si porozumění: úspěšné `test_database.py` potvrzuje simulovanou
smlouvu transakce, nikoli skutečné vynucování RLS. Ke kontrole samotné zásady je potřeba
nakonfigurovaný test se živou databází.

## Co jste se naučili

Testy ověřují pouze vlastnosti na hranicích, které skutečně procházejí.
[Předchozí: sémantické vyhledávání](../07-Semantic-Search/README.md) |
[Další: integrace s VS Code](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->