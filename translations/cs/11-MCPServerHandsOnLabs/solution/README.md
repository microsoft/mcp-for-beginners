# Řešení pro maloobchodní databázi a vyhledávání

Tato lekce cílí na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použijte **CPython 3.13.17**, **mcp 2.3.0**, a volitelně **Inspector 2.18.0**.
Toto je společná spustitelná aplikace pro
[všech 13 cvičení modulu 11](../README.md). Začněte
[úvodem](../00-Introduction/README.md)a pak použijte tohoto průvodce k nastavení.
Každé cvičení zabere 45–90 minut, bez započítání nastavení, stahování a zřizování.

## Co vytvoříte

Aplikace zpřístupňuje nástroje pouze pro čtení: kontrolu stavu, schéma, souhrn prodejů, sémantické/hybridní vyhledávání
a doporučení. Server používá oficiální `MCPServer` router.
Klienti výslovně zjišťují dostupné nástroje pomocí `mode="2026-07-28"`. Pokud není vybrán obchod,
použije se požadavek s více koly (MRTR): server si vyžádá vstup a klient
odešle další požadavek s odpovědí. Testy kontrolují dokončené výsledky i výsledky vyžadující vstup
přímo na skutečném stdio přenosu.

Produkční prostředí používá PostgreSQL/pgvector a Azure OpenAI v Microsoft Foundry.
Testy nahrazují pouze tyto externí hranice pomocí injektování závislostí v konstruktoru.
Produkční prostředí nemá přepínač pro mockování, náhradní vektorovou implementaci, nástroj pro libovolné SQL
ani neověřený HTTP listener.

## Spuštění bez externích služeb

V kořenovém adresáři repozitáře v PowerShellu spusťte:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Ověřte, že Python hlásí verzi `3.13.17`. V systému macOS/nebo Linuxu použijte
`.venv/bin/python` a odpovídající syntaxi shellu.

Testovací požadavky zahrnují i požadavky běhového prostředí. Všechny přímé běhové
verze jsou připnuté v [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Testovací požadavky
také instalují parser PostgreSQL pro kontrolu syntaxe SQL. Není potřeba přihlášení ke cloudu,
databáze, démon Dockeru, placená služba ani desktopový hostitel.

Pokud chybí `TEST_DATABASE_URL` , zobrazí se jednoznačné upozornění, že se živý test databáze přeskočil. Úspěšné
offline spuštění neobsahuje žádné neúspěšné testy; přeskočený test ale neověřuje RLS.
Offline náhražky jsou kód určený pouze pro testy v souborech `tests/fakes.py` a
`tests/stdio_server.py`; nespouštějte je jako produkční server.

## Konfigurace skutečné aplikace

Prohlédněte si [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). V případě potřeby si soubor zkopírujte lokálně, ale mějte na paměti, že
Python jej nenačítá `.env` automaticky. Hodnoty zadejte prostřednictvím shellu
nebo hostitelského prostředí. Nikdy neukládejte do repozitáře připojovací řetězce ani tokeny.

| Nastavení | Význam |
| --- | --- |
| `DATABASE_URL` | Omezený DSN pro PostgreSQL asyncpg chráněný heslem; nejde o přihlašovací údaje superuživatele/pro zřizování |
| `ALLOWED_STORES` | ID obchodů oddělená čárkami, která vybral důvěryhodný místní operátor, například `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Volitelné až do zahájení vyhledávání/příjmu dat: koncový bod prostředku HTTPS bez cesty k projektu |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Název skutečného kompatibilního nasazení embeddingového modelu |
| `EMBEDDING_DIMENSIONS` | `1536`, odpovídající schématu a adaptéru |
| `INGEST_DATABASE_URL` | DSN pro příjem dat určený pouze operátorovi; nikdy jej nepředávejte hostiteli MCP |
| `TEST_DATABASE_URL` | Volitelně zapínaná naplněná dočasná databáze používající omezené přihlašovací údaje pro běhové prostředí |

Jde o **hranici důvěry místního stdio**. Nepřijímejte `ALLOWED_STORES` od
volajících nástrojů, metadat klienta ani neověřených HTTP hlaviček. Pro vzdálené/obsluhování více uživatelů
dokončete [návrh dalšího ověřování oprávnění](../02-Security/README.md)
ještě před zpřístupněním listeneru.

## Zřízení PostgreSQL

Použijte novou vyhrazenou dočasnou databázi s dostupným pgvector a vhodným nastavením
hesla,/TLS/a sítě. Jako operátor zřizování použijte
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) jednou a pak [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Postupujte podle [cvičení s databází](../04-Database/README.md) pro nastavení role a/hesla.

Schéma vytváří roli pouze pro SELECT a vynucuje RLS ve všech `mcp_reader` tabulkách tenantů. Aplikaci poskytněte samostatné přihlašovací údaje nevlastníka, které tuto roli zdědí. Nikdy jí
nepřidělujte oprávnění superuživatele,
oprávnění k zápisu `BYPASSRLS`ani oprávnění k libovolnému vytváření schémat.
Při spuštění se odmítnou zjevné role obcházející omezení; oprávnění databáze a/vlastnictví je stále třeba
zkontrolovat operátorem a ověřit v živém prostředí.

Testovací data jsou syntetická a mají známé součty: tržby za pláštěnky v Seattlu činí
`"160.00"` za dva kusy; tržby za zahradní rukavice v Redmondu činí `"36.00"` za tři kusy.
Skript seed nevymýšlí žádné embeddingy.

## Spuštění se skutečnými závislostmi

Po zadání hodnot `DATABASE_URL` a `ALLOWED_STORES=seattle` spusťte:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Na skrytou výzvu zadejte úplný DSN běhového prostředí, například
`postgresql://zava_app:<password>@<host>:5432/zava_lab` s použitím skutečného
hesla a hostitele. Rezervované znaky v hesle zakódujte procenty
podle požadavků URI pro připojení k PostgreSQL. Nevkládejte přihlašovací údaje do sledovaného
souboru ani hlášení problému.
Výsledná proměnná prostředí je přístupná tomuto procesu i jeho potomkům;
použijte důvěryhodný terminál a po skončení ji vymažte pomocí
`Remove-Item Env:DATABASE_URL`.

Klient ke spuštění používá Python z tohoto prostředí a `server.py`výslovně zjistí dostupné nástroje a vyžádá si přehled prodejů v Seattlu. Příkaz hostitele pro
samotný server je
který používá toto virtuální prostředí. `python server.py` a pomocí tohoto virtuálního prostředí.
Čeká na vstup přes MCP stdio; nejde o adresu URL v prohlížeči.

Konfiguraci Foundry vyžadují pouze vyhledávání a příjem dat. Použijte
[cvičení s vyhledáváním](../07-Semantic-Search/README.md) k udělení přístupu samostatné identitě
poskytovatele, vygenerujte skutečné vektory pomocí `python ingest.py`a porovnejte výsledky
sémantického/hybridního vyhledávání/a doporučování. Změna modelu vyžaduje kompatibilní
nové přijetí dat; vektorové prostory nemíchejte.

## Ověření izolace ve skutečném PostgreSQL

Nastavte `TEST_DATABASE_URL` na omezené přihlašovací údaje pro běhové prostředí již naplněné
vyhrazené databáze. Pak spusťte z `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Nejprve nastavte `DATABASE_URL` pomocí výše uvedené skryté výzvy. Živý test potřebuje
oprávnění k přístupu k oběma naplněným obchodům, proto použijte omezené přihlašovací údaje k databázi
z cvičení 04, nikoli přihlašovací údaje pro zřizování. Po dokončení živých cvičení
vymažte obě proměnné prostředí.

Test nic nezřizuje,/neodstraňuje databáze, nevytváří role ani nic nenasazuje.
Ověřuje skutečné zamítnutí RLS bez kontextu, přístup k oběma obchodům při opětovném použití připojení,
souběžné operace, úklid po vrácení transakce a zamítnutí zápisů. Bez DSN
pytest tyto kontroly přeskočí; mocky nepotvrzují skutečné chování RLS.

## Co jste se naučili

Jedna ucelená aplikace může ukázat směrování protokolu, bezpečný přístup k databázi, vyhledávání
i provozní hranice, aniž by bylo nutné duplikovat neúplné ukázky.
Vraťte se na [mapu lekcí](../README.md) nebo začněte
[úvodem](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->