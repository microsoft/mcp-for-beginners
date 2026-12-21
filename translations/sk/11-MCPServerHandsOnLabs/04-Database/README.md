# Návrh databázy a schémy

Táto lekcia je zameraná na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
SQL v tejto lekcii slúži na nastavenie databázy, nie na samostatný server MCP.
Vyhraďte si 45–90 minút bez času na inštaláciu a prípravu. Dokončite
[nastavenie](../03-Setup/README.md); cvičenie naživo navyše vyžaduje
jednorazovú inštaláciu PostgreSQL, pgvector, `psql`a rolu na prípravu.

## Ciele výučby

- Navrhnúť schému maloobchodného systému s viacerými nájomníkmi.
- Používať PostgreSQL s pgvector.
- Nakonfigurovať RLS na izoláciu údajov.
- Generovať syntetické testovacie údaje.
- Optimalizovať maloobchodné dotazy na základe nameraných plánov.
- Implementovať a overiť postupy zálohovania/a obnovy.

## Vytvorte ucelený model maloobchodného systému

Prečítajte si súbor [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) od začiatku do konca ešte pred jeho použitím.
Vytvára šesť tabuliek s kľúčmi nájomníka:

| Tabuľka | Účel | Dôležitá väzba |
| --- | --- | --- |
| `stores` | Register nájomníkov | `store_id` primárny kľúč |
| `products` | Katalóg, ceny a skladové zásoby | `(store_id, product_id)` |
| `customers` | Syntetické záznamy zákazníkov | `(store_id, customer_id)` |
| `sales` | Nákupy zákazníkov s dátumom | Zložený cudzí kľúč zákazníka |
| `sale_items` | Množstvo produktu a cena v čase predaja | Zložené cudzie kľúče predaja a produktu |
| `product_embeddings` | Vektory na vyhľadávanie | Zložený cudzí kľúč produktu |

Cena pri predaji patrí k položke objednávky, aby neskoršie zmeny katalógovej ceny
neprepísali historické tržby. Číselné obmedzenia zabraňujú záporným cenám,
záporným skladovým zásobám a nekladným množstvám predaja. Zložené kľúče zabraňujú odkazom medzi predajňami,
aj keď predajne používajú rovnaké číselné identifikátory produktov/a zákazníkov.

Pre všetkých šesť tabuliek je povolené a vynútené RLS. Politika SELECT porovnáva `store_id`
s lokálnym nastavením transakcie a nevracia žiadne riadky, ak toto nastavenie
chýba/je prázdne. Rola `mcp_reader` má iba oprávnenie SELECT.

## Pripravte jednorazovú testovaciu databázu

Použite izolovanú inštaláciu PostgreSQL s dostupným pgvector a
heslom chráneným rozhraním na lokálnej slučke alebo schválenou súkromnou službou. Nepovoľujte
overovanie typu trust, nesprístupňujte zdieľaného hostiteľa ani opakovane nepoužívajte produkčnú databázu.

Ako operátor vytvorte **novú prázdnu vyhradenú databázu** pomocou schválených
nástrojov na správu databázy. Napríklad pomocou nástrojov PostgreSQL `createdb` a `psql` nástrojov
najprv vyberte požadovaného hostiteľa a používateľa na prípravu prostredníctvom
chránenej konfigurácie libpq. Účet na prípravu potrebuje oprávnenie
na vytváranie databáz, rolí a rozšírení. V zdieľanom klastri najprv skontrolujte, či
sa názvy rolí `mcp_reader` a `mcp_ingest` už nepoužívajú: roly sú
platné v celom klastri.

Nasledujúce príkazy spúšťajte z adresára `solution`. Namiesto vloženia hesla priamo do príkazu použite výzvu na zadanie hesla alebo chránený
súbor s povereniami:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` pri úspechu zvyčajne nevypíše nič; každý `psql` príkaz sa končí znakom
`COMMIT`. Akýkoľvek neúspešný príkaz je dôvodom na zastavenie. Súbory vytvárajú objekty; nemažú
existujúce databázy ani potichu neprepisujú predchádzajúce testovacie prostredie. Seed vyžaduje
superpoužívateľa na prípravu, pretože vynútené RLS platí aj pre bežných vlastníkov.

V tomto vyhradenom klastri vytvorte prihlasovacie konto, ktoré nie je vlastníkom a dedí rolu
`mcp_reader`. Použite interaktívnu výzvu na zadanie hesla, nie heslo v SQL uložené v repozitári:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

V psql spustite `\password zava_app`, potom podľa potreby udeľte oprávnenie CONNECT k vyhradenej testovacej
databáze v súlade s pravidlami prístupu k databáze. Rolu na prípravu a rolu na príjem údajov
držte oddelene od `zava_app`. Overte, že prihlasovacie konto pre beh aplikácie nedokáže
vytvárať objekty v `public` ani v `retail`; ak predvolené nastavenia klastra stále udeľujú oprávnenia na vytváranie objektov vo verejnej schéme, odoberte ich
v prípade, že ich predvolené nastavenia vášho klastra stále udeľujú.

Pre fázu vkladania vektorov vytvorte **iné** prihlasovacie konto, ktoré dedí rolu `mcp_ingest`
a jeho heslo nastavte interaktívne:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Schéma tejto skupine udeľuje prístup na čítanie a tiež oprávnenie INSERT/a UPDATE, ale iba pre vektory,
s politikami zápisu obmedzenými na konkrétnu predajňu. Neudeľuje oprávnenia na zápis do predajov/ani zákazníkov, ani členstvo v roli
prihlasovacieho konta pre beh aplikácie. Toto konto používajte iba na `INGEST_DATABASE_URL`.

Súbor so seed údajmi obsahuje dve predajne, tri produkty, syntetických zákazníkov a
predaje so známymi súčtami. Neobsahuje **vymyslené vektory**. Spustite ho ako
vyhradený superpoužívateľ na prípravu; vynútené RLS zámerne nie je dôvodom
na udeľovanie oprávnení na zápis role používanej aplikáciou.

## Overte skutočnú izoláciu

Nakonfigurujte `TEST_DATABASE_URL` pomocou obmedzeného prihlasovacieho konta pre beh aplikácie a spustite
[živý test RLS](../solution/README.md#verify-real-postgresql-isolation).
Kontroluje chýbajúci kontext, obe predajne v poole s jedným pripojením, súbežné
požiadavky, vyčistenie po vrátení transakcie a zamietnutie zápisov.

Offline makety transakcií nedokazujú, že RLS funguje. Parser PostgreSQL nedokazuje,
že rozšírenie pgvector existuje ani že oprávnenia rolí a politiky fungujú. Spustite
živý test vo vlastnej databáze a overte tieto vlastnosti.

## Oboznámte sa s ukladaním vektorov a indexmi

Ukážka používa `vector(1536)`, kosínusovú vzdialenosť a index HNSW. Ide o
výslovnú voľbu schémy, nie o tvrdenie o výstupe každého modelu. Vektory pri prijímaní údajov aj
pri dotazoch musia používať rovnakú konfiguráciu nasadeného/modelu a rovnaký rozmer.
Prečítajte si časť o [sémantickom vyhľadávaní](../07-Semantic-Search/README.md) ešte pred generovaním vektorov.
Kosínusová vzdialenosť porovnáva smery vektorov. Hierarchical Navigable Small World
((HNSW)) je index na efektívne vyhľadávanie blízkych vektorov.

Obmedzený dotaz na predaje má `(store_id, sold_on)` index. Opisy produktov
majú index Generalized Inverted Index ((GIN)) na fulltextové vyhľadávanie. Jednoduchý
kombinovaný dotaz na hybridné hodnotenie nemusí
optimálne využívať textový ani/vektorový index; pri malých testovacích databázach ponechajte presné hodnotenie,
potom vyhodnoťte získavanie kandidátov,/kombinovanie výsledkov a plány zohľadňujúce konkrétnu predajňu na reálnych údajoch.

Použite `EXPLAIN (ANALYZE, BUFFERS)` na reprezentatívne dotazy iba na čítanie v testovacej
databáze. Pred vytvorením indexov porovnajte plány a výsledky/s tými po vytvorení indexov. Nenúťte používať
`enable_seqscan=off`, nenastavujte privilegované nastavenia servera na bežných pripojeniach z poolu
a netvrďte nič o priepustnosti bez meraní.

## Cvičenie zálohovania a obnovy

Pomocou schválených `pg_dump`nástrojov zálohujte iba svoju vyhradenú testovaciu databázu vo vlastnom
formáte. Obnovte ju do **inej prázdnej jednorazovej databázy** a pri chybách proces zastavte. `pg_restore`
Roly sú objekty na úrovni klastra; členstvo obmedzenej roly vytvorte
opatrne a po obnove skontrolujte oprávnenia.

V obnovenej databáze overte počty riadkov, známe súčty tržieb, rozmery vektorov, zamietnutie RLS bez
kontextu a výsledky pre povolené predajne. To, že súbor
existuje na disku, neznamená úspešne otestovanú obnovu. Záložné súbory chráňte ako
citlivé údaje a dodržiavajte pravidlá uchovávania svojej organizácie.

Overte si, čo ste sa naučili: prihlasovacie konto pre beh aplikácie nesmie vlastniť tabuľky ani obchádzať
RLS. Seed obsahuje tržby zo Seattlu vo výške `"160.00"` za dve nepremokavé bundy;
živý test to overuje v skutočnej databáze.

## Čo ste sa naučili

Integrita schémy, minimálne oprávnenia, RLS a rozsah transakcií sa navzájom
dopĺňajú. [Predchádzajúca lekcia: nastavenie](../03-Setup/README.md) |
[Nasledujúca lekcia: implementácia servera](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->