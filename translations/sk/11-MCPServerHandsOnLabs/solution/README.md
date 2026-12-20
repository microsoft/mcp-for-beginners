# Riešenie na prácu s maloobchodnou databázou a vyhľadávanie v nej

Táto lekcia vychádza zo špecifikácie [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite **CPython 3.13.17**, **mcp 2.3.0**, a voliteľne **Inspector 2.18.0**.
Toto je spoločná spustiteľná aplikácia pre
[všetkých 13 laboratórnych cvičení modulu 11](../README.md). Začnite
[úvodom](../00-Introduction/README.md), potom pri nastavovaní použite túto príručku.
Každé laboratórne cvičenie trvá 45–90 minút, bez započítania nastavenia, sťahovania a prípravy zdrojov.

## Čo vytvoríte

Aplikácia sprístupňuje nástroje iba na čítanie na kontrolu stavu, prácu so schémou, súhrn predaja, sémantické/hybridné vyhľadávanie
a odporúčacie nástroje. Server používa oficiálny `MCPServer` router.
Klienti explicitne vykonajú zisťovanie pomocou `mode="2026-07-28"`. Ak nie je vybraté úložisko,
použije sa požiadavka s viacerými spiatočnými cestami (MRTR): server si vyžiada vstup a klient
po prijatí odpovede požiadavku zopakuje. Testy kontrolujú dokončené výsledky aj výsledky vyžadujúce vstup
na skutočnom rozhraní stdio.

Produkčné prostredie používa PostgreSQL/pgvector a Azure OpenAI v Microsoft Foundry.
Testy nahrádzajú iba tieto externé hranice pomocou injektovania závislostí cez konštruktor.
Neexistuje prepínač na zapnutie simulácie v produkčnom prostredí, náhradná falošná vektorová implementácia, nástroj na ľubovoľné SQL
ani neautentifikovaný HTTP listener.

## Spustenie bez externých služieb

V koreňovom adresári úložiska v PowerShelli:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Overte, že Python zobrazuje `3.13.17`. V systémoch macOS/a Linux nahraďte
`.venv/bin/python` a použite zodpovedajúcu syntax shellu.

Požiadavky na testovanie zahŕňajú aj požiadavky na beh aplikácie. Všetky priame závislosti aplikácie za behu
sú pripnuté vo verziách v [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt)Požiadavky na testovanie
nainštalujú aj analyzátor PostgreSQL na kontrolu syntaxe SQL. Nie je potrebné cloudové prihlásenie,
databáza, démon Docker, platená služba ani desktopový hostiteľ.

Ak chýba `TEST_DATABASE_URL` zobrazí sa jednoznačné preskočenie testu, ktorý vyžaduje živú databázu. Úspešné
offline spustenie nemá žiadne neúspešné testy; preskočenie však neoveruje RLS.
Falošné implementácie pre offline testy sú iba testovacím kódom v `tests/fakes.py` a
`tests/stdio_server.py`; nespúšťajte ich ako produkčný server.

## Nastavenie skutočnej aplikácie

Pozrite si súbor [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Ak chcete, skopírujte ho lokálne, no pamätajte, že
Python ho nenačíta `.env` automaticky. Hodnoty zadajte cez shell
alebo hostiteľské prostredie. Nikdy neukladajte do systému naplnené pripájacie reťazce ani tokeny.

| Nastavenie | Význam |
| --- | --- |
| `DATABASE_URL` | Obmedzený, heslom chránený asynchrónny DSN pre PostgreSQL; nejde o prihlasovacie údaje superpoužívateľa na prípravu databázy/superpoužívateľa na prípravu databázy |
| `ALLOWED_STORES` | Zoznam ID úložísk oddelených čiarkami, ktoré vybral dôveryhodný miestny operátor, napríklad `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Voliteľné až do vyhľadávania/a ingestie: HTTPS koncový bod zdroja bez cesty k projektu |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Názov vášho skutočného kompatibilného nasadenia modelu vkladania |
| `EMBEDDING_DIMENSIONS` | `1536`, zodpovedajúci schéme a adaptéru |
| `INGEST_DATABASE_URL` | DSN na ingestiu určený iba operátorovi; neposkytujte ho hostiteľovi MCP |
| `TEST_DATABASE_URL` | Databáza na jedno použitie s voliteľne vloženými údajmi, prístupná pomocou obmedzených prihlasovacích údajov pre beh aplikácie |

Ide o **hranicu dôvery pri lokálnom stdio**. Neprijímajte `ALLOWED_STORES` od
volajúcich nástrojov, metadát klienta ani neoverených hlavičiek HTTP. Pri vzdialenom/obsluhovaní viacerých používateľov
dokončite [návrh dodatočnej autorizácie](../02-Security/README.md)
skôr, než sprístupníte listener.

## Príprava PostgreSQL

Použite novú vyhradenú databázu na jedno použitie, v ktorej je dostupný pgvector a ktorá má správne nastavené
heslo,/TLS a/sieť. Ako operátor zodpovedný za prípravu databázy použite
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) raz a potom [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Postupujte podľa pokynov v [laboratórnom cvičení o databáze](../04-Database/README.md) pre nastavenie roly a/hesla.

Schéma vytvorí rolu s oprávnením iba na SELECT `mcp_reader` a vynúti RLS pre všetky tabuľky nájomníkov. Poskytnite aplikácii samostatné prihlásenie, ktoré nie je vlastníkom a dedí túto rolu. Nikdy
jej neudeľujte oprávnenia superpoužívateľa,
práva na zápis `BYPASSRLS`, ani možnosť ľubovoľne vytvárať schémy.
Pri štarte sa odmietnu roly, pri ktorých je zjavne možné obísť ochranu; databázové oprávnenia a/vlastníctvo si aj tak vyžadujú
kontrolu operátora a overenie v živom prostredí.

Údaje vo vzorovej sade sú syntetické a majú známe súčty: tržby za nepremokavé bundy v Seattli sú
`"160.00"` za dva kusy; tržby za záhradné rukavice v Redmonde sú `"36.00"` za tri kusy.
Skript na vloženie vzorových údajov nevymýšľa žiadne vektory vkladania.

## Spustenie so skutočnými závislosťami

Po zadaní `DATABASE_URL` a `ALLOWED_STORES=seattle` spustite:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Na skrytej výzve zadajte celý DSN pre beh aplikácie, napríklad
`postgresql://zava_app:<password>@<host>:5432/zava_lab` s vaším skutočným
heslom a hostiteľom. Rezervované znaky v hesle zakódujte percentovým kódovaním
podľa požiadaviek URI na pripojenie k PostgreSQL. Nevkladajte prihlasovacie údaje do sledovaného
súboru ani hlásenia.
Výsledná premenná prostredia je prístupná tomuto procesu aj jeho
podriadeným procesom; použite dôveryhodný terminál a po dokončení ju vymažte pomocou
`Remove-Item Env:DATABASE_URL`.

Klient použije Python z tohto prostredia na spustenie `server.py`a explicitne
vykoná zisťovanie a požiada o správu predaja za Seattle. Príkaz hostiteľa na spustenie
samotného servera je `python server.py` pomocou tohto virtuálneho prostredia.
Čaká na vstup cez MCP stdio; nejde o URL adresu prehliadača.

Konfiguráciu Foundry vyžaduje iba vyhľadávanie a ingestia. Použite
[laboratórne cvičenie o vyhľadávaní](../07-Semantic-Search/README.md) na udelenie prístupu samostatnej identite
poskytovateľa, vygenerovanie skutočných vektorov pomocou `python ingest.py`a porovnanie výsledkov
sémantického/hybridného vyhľadávania a/odporúčaní. Zmena modelu vyžaduje kompatibilné
opätovné spracovanie údajov na ingestiu, nie miešanie vektorových priestorov.

## Overenie izolácie v skutočnom PostgreSQL

Nastavte `TEST_DATABASE_URL` na obmedzené prihlasovacie údaje pre beh aplikácie v už naplnenej
vyhradenej databáze. Potom spustite z `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Najprv nastavte `DATABASE_URL` pomocou skrytej výzvy uvedenej vyššie. Živý test potrebuje
oprávnenie na prístup k obom úložiskám so vzorovými údajmi, preto použite obmedzené prihlasovacie údaje k databáze
z laboratórneho cvičenia 04, nie prihlasovacie údaje na prípravu databázy. Po dokončení živých cvičení vymažte obe premenné prostredia.
po dokončení živých cvičení.

Test nevytvára databázy ani ich neodstraňuje,/nevytvára roly ani nič nenasadzuje.
Overuje skutočné odmietnutie prístupu pomocou RLS bez kontextu, prístup k obom úložiskám cez opätovne použité pripojenie, súbežné operácie, vyčistenie po vrátení transakcie a odmietnutie zápisov.
Bez DSN pytest tieto kontroly preskočí; simulácie nepotvrdzujú skutočné fungovanie RLS.
Čo ste sa naučili

## Jedna ucelená aplikácia môže názorne ukázať smerovanie protokolu, bezpečný prístup k databáze, získavanie relevantných údajov

a prevádzkové hranice bez opakovania neúplných úryvkov kódu.
Vráťte sa na
mapu lekcií [alebo začnite](../README.md) úvodom
[úvodom](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->