# Riešenie na vyhľadávanie a prácu s maloobchodnou databázou

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite **CPython 3.13.17**, **mcp 2.3.0**, a voliteľne **Inspector 2.18.0**.
Toto je spoločná spustiteľná aplikácia pre
[všetkých 13 laboratórnych cvičení modulu 11](../README.md). Začnite
[úvodom](../00-Introduction/README.md), potom pri nastavovaní postupujte podľa tejto príručky.
Každé laboratórne cvičenie trvá 45–90 minút, bez započítania nastavenia, sťahovania a prípravy prostredia.

## Čo vytvoríte

Aplikácia poskytuje nástroje na zdravotný stav, schému, súhrn predaja, sémantické/hybridné vyhľadávanie
a odporúčania, pričom všetky umožňujú iba čítanie. Server používa oficiálny `MCPServer` smerovač.
Klienti výslovne vyhľadávajú pomocou `mode="2026-07-28"`. Ak chýba výber obchodu,
použije sa požiadavka s viacerými spiatočnými cestami (MRTR): server si vyžiada vstup a klient
pošle požiadavku znova s odpoveďou. Testy kontrolujú dokončené výsledky aj výsledky vyžadujúce vstup
na skutočnom rozhraní stdio.

V produkcii sa používa PostgreSQL/pgvector a Azure OpenAI v Microsoft Foundry.
Testy nahrádzajú iba tieto externé hranice pomocou vkladania závislostí cez konštruktor.
V produkcii nie je prepínač na použitie makiet, náhradný vektorový mechanizmus, nástroj na spúšťanie ľubovoľného SQL
ani neautentifikovaný HTTP listener.

## Spustenie bez externých služieb

V koreňovom adresári repozitára v PowerShelli:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Overte, že Python vypíše `3.13.17`. V systémoch macOS/a Linux nahraďte
`.venv/bin/python` a použite príslušnú syntax shellu.

Požiadavky na testovanie zahŕňajú požiadavky na beh aplikácie. Všetky priame závislosti aplikácie
majú pripnuté verzie v súbore [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Požiadavky na testovanie
nainštalujú aj parser PostgreSQL na kontrolu syntaxe SQL. Nie je potrebné prihlásenie do cloudu,
databáza, démon Docker, platená služba ani desktopový hostiteľ.

Ak chýba `TEST_DATABASE_URL` , jeden test sa výslovne preskočí, pretože vyžaduje živú databázu. Úspešné
offline spustenie nemá žiadne zlyhané testy; preskočenie však neoveruje RLS.
Falošné implementácie pre offline režim sú určené iba na testovanie a nachádzajú sa v `tests/fakes.py` a
`tests/stdio_server.py`; nespúšťajte ich ako produkčný server.

## Konfigurácia skutočnej aplikácie

Prezrite si súbor [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Ak chcete, skopírujte ho lokálne, no majte na pamäti, že
Python ho nenačíta `.env` automaticky. Hodnoty zadajte cez shell
alebo hostiteľa. Nikdy neukladajte do repozitára vyplnené pripájacie reťazce ani tokeny.

| Nastavenie | Význam |
| --- | --- |
| `DATABASE_URL` | Obmedzený DSN PostgreSQL pre asyncpg chránený heslom; nejde o prihlasovacie údaje/superpoužívateľa na prípravu prostredia |
| `ALLOWED_STORES` | Zoznam ID obchodov oddelených čiarkami, ktoré vybral dôveryhodný miestny operátor, napríklad `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Voliteľné až do vyhľadávania/a ingestie: koncový bod zdroja HTTPS bez cesty k projektu |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Názov skutočného nasadenia kompatibilného modelu na tvorbu embeddingov |
| `EMBEDDING_DIMENSIONS` | `1536`, zodpovedajúci schéme a adaptéru |
| `INGEST_DATABASE_URL` | DSN na ingestiu určený iba operátorovi; nikdy ho neposkytujte hostiteľovi MCP |
| `TEST_DATABASE_URL` | Databáza na jedno použitie s voliteľne vloženými testovacími údajmi, používajúca obmedzené prihlasovacie údaje na beh aplikácie |

Ide o **hranicu dôvery v lokálnom prostredí stdio**. Nepreberajte `ALLOWED_STORES` od
volajúcich nástroje, metadát klienta ani neoverených hlavičiek HTTP. Ak chcete obsluhovať vzdialených/viacerých používateľov
, dokončite [návrh dodatočného overovania oprávnení](../02-Security/README.md)
pred sprístupnením listenera.

## Príprava PostgreSQL

Použite novú vyhradenú databázu na jedno použitie s dostupným pgvector a vhodne nakonfigurovaným
heslom,/TLS/a sieťou. Ako operátor prípravy prostredia použite
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) raz a potom [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Postupujte podľa [laboratórneho cvičenia o databáze](../04-Database/README.md) a nastavte rolu a/heslo.

Schéma vytvorí rolu s oprávnením iba na príkaz SELECT `mcp_reader` a vynúti RLS pre všetky tabuľky nájomníkov. Aplikácii vytvorte samostatné prihlasovacie údaje, ktoré nie sú vlastníkom a dedia túto rolu. Nikdy jej
neudeľujte oprávnenia superpoužívateľa,
ani `BYPASSRLS`oprávnenia na zápis či vytváranie ľubovoľných schém.
Pri spustení sa odmietnu roly so zjavnými možnosťami obídenia ochrany; databázové oprávnenia/a vlastníctvo si stále vyžadujú
kontrolu operátora a overenie v reálnom prostredí.

Testovacie údaje sú syntetické a ich súčty sú známe: tržby za dažďové bundy v Seattli sú
`"160.00"` za dva kusy; tržby za záhradné rukavice v Redmonde sú `"36.00"` za tri kusy.
V skripte na vloženie testovacích údajov sa nevytvárajú žiadne embeddingy.

## Spustenie so skutočnými závislosťami

Po zadaní `DATABASE_URL` a `ALLOWED_STORES=seattle` spustite:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Na skrytej výzve zadajte celý DSN aplikácie, napríklad
`postgresql://zava_app:<password>@<host>:5432/zava_lab` a použite svoje skutočné
heslo a hostiteľa. Vyhradené znaky v hesle zakódujte percentovým kódovaním
podľa požiadaviek URI na pripojenie k PostgreSQL. Nevkladajte prihlasovacie údaje do sledovaného
súboru ani hlásenia.
Výsledná premenná prostredia je dostupná tomuto procesu aj jeho
potomkom; použite dôveryhodný terminál a po dokončení ju vymažte pomocou
`Remove-Item Env:DATABASE_URL`.

Klient na spustenie používa Python z tohto prostredia `server.py`a výslovne
vyhľadá nástroje a vyžiada správu o predaji v Seattli. Príkaz hostiteľa na spustenie
samotného servera je `python server.py` v tomto virtuálnom prostredí.
Čaká na vstup cez MCP stdio; nejde o URL prehliadača.

Konfiguráciu Foundry vyžaduje iba vyhľadávanie a ingestia. Podľa pokynov v
[laboratórnom cvičení o vyhľadávaní](../07-Semantic-Search/README.md) udeľte prístup samostatnej identite poskytovateľa,
vytvorte skutočné vektory pomocou `python ingest.py`a porovnajte výsledky
sémantického/hybridného/vyhľadávania a odporúčaní. Zmena modelu vyžaduje kompatibilnú
opätovnú ingestiu; nekombinujte rôzne vektorové priestory.

## Overenie izolácie v skutočnom PostgreSQL

Nastavte `TEST_DATABASE_URL` na obmedzené prihlasovacie údaje pre už naplnenú
vyhradenú databázu. Potom spustite z `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Najprv nastavte `DATABASE_URL` pomocou vyššie uvedenej skrytej výzvy. Živý test potrebuje
oprávnenie na prístup k obom naplneným obchodom, preto použite obmedzené prihlasovacie údaje databázy
z laboratórneho cvičenia 04, nie prihlasovacie údaje na prípravu prostredia. Po dokončení živých cvičení vymažte obe premenné prostredia.
keď skončíte so živými cvičeniami.

Test nevytvára ani neodstraňuje/databázy, nevytvára roly ani nič nenasadzuje.
Overuje skutočné zamietnutie prístupu RLS bez kontextu, prístup k obom obchodom pri opätovnom použití pripojenia,
súbežné operácie, vyčistenie po vrátení transakcie a zamietnutie zápisov. Bez DSN
pytest tieto kontroly preskočí; makety nedokazujú skutočné fungovanie RLS.

## Čo ste sa naučili

Jedna ucelená aplikácia dokáže ukázať smerovanie protokolu, bezpečný prístup k databáze, vyhľadávanie
a prevádzkové hranice bez opakovania neúplných úryvkov kódu.
Vráťte sa na [mapu lekcií](../README.md) alebo začnite
[úvodom](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->