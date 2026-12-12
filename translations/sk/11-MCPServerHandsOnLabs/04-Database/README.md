# Návrh databázy a schémy

Táto lekcia je zameraná na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
SQL v tejto lekcii slúži na nastavenie databázy, nejde o samostatný server MCP.
Vyhraďte si 45–90 minút bez inštalácie a prípravy prostredia. Dokončite
[nastavenie](../03-Setup/README.md); živé cvičenie navyše vyžaduje
dočasnú inštaláciu PostgreSQL, pgvector `psql`a rolu na prípravu prostredia.

## Ciele vzdelávania

- Navrhnúť schému maloobchodného systému s viacerými nájomníkmi.
- Používať PostgreSQL s pgvector.
- Nakonfigurovať RLS na izoláciu údajov.
- Generovať syntetické testovacie údaje.
- Optimalizovať maloobchodné dotazy na základe nameraných plánov.
- Implementovať a overiť postupy zálohovania/a obnovy.

## Vytvorte ucelený maloobchodný dátový model

Pred použitím si prečítajte súbor [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) od začiatku do konca.
Vytvára šesť tabuliek s kľúčmi nájomníkov:

| Tabuľka | Účel | Dôležitý vzťah |
| --- | --- | --- |
| `stores` | Register nájomníkov | `store_id` primárny kľúč |
| `products` | Katalóg, ceny a zásoby | `(store_id, product_id)` |
| `customers` | Syntetické záznamy zákazníkov | `(store_id, customer_id)` |
| `sales` | Nákupy zákazníkov s dátumom | Zložený cudzí kľúč zákazníka |
| `sale_items` | Množstvo produktu a cena v čase predaja | Zložené cudzie kľúče predaja a produktu |
| `product_embeddings` | Vektory na vyhľadávanie | Zložený cudzí kľúč produktu |

Cena pri predaji patrí do položky objednávky, aby neskoršie zmeny katalógovej ceny nemuseli
prepisovať historické tržby. Číselné obmedzenia zabraňujú záporným cenám a
zásobám a nekladným množstvám predaja. Zložené kľúče zabraňujú odkazom medzi predajňami,
aj keď predajne používajú rovnaké číselné identifikátory produktov/a zákazníkov.

Všetkých šesť tabuliek má zapnuté a vynútené RLS. Politika SELECT porovnáva `store_id`
s nastavením platným iba pre danú transakciu a nevracia žiadne riadky, ak toto nastavenie
chýba/alebo je `mcp_reader` prázdne. Rola má iba oprávnenie SELECT.

## Pripravte dočasnú databázu na cvičenie

Použite izolovanú inštaláciu PostgreSQL, v ktorej je dostupný pgvector, a
lokálny port chránený heslom alebo schválenú súkromnú službu. Nepovoľujte
dôveryhodné overovanie, nesprístupňujte zdieľaného hostiteľa ani nepoužívajte produkčnú databázu.

Ako operátor vytvorte **novú prázdnu vyhradenú databázu** pomocou schválených
nástrojov na správu databáz. Napríklad po nainštalovaní nástrojov `createdb` PostgreSQL, konkrétne `psql` a
najprv vyberte požadovaného hostiteľa a používateľa na prípravu prostredia prostredníctvom
chránenej konfigurácie libpq. Účet na prípravu prostredia musí mať oprávnenie
vytvárať databázu, roly a rozšírenie. V zdieľanom klastri najprv skontrolujte, či
názvy rolí `mcp_reader` a `mcp_ingest` sa už nepoužívajú: roly sú
platné pre celý klaster.

Nasledujúce príkazy spúšťajte z `solution`. Namiesto vloženia hesla do príkazu použite výzvu na zadanie hesla alebo chránený
súbor s povereniami:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` pri úspechu zvyčajne nič nevypíše; každý `psql` príkaz sa končí znakom
`COMMIT`. Akýkoľvek príkaz zlyhá, zastavte sa. Súbory vytvárajú objekty; neodstraňujú
existujúce databázy ani potichu neprepisujú predchádzajúce cvičenie. Na naplnenie údajov je potrebný
superpoužívateľ na prípravu prostredia, pretože vynútené RLS sa vzťahuje aj na bežných vlastníkov.

V tomto vyhradenom klastri vytvorte prihlasovaciu rolu, ktorá nie je vlastníkom a zdedí oprávnenia
`mcp_reader`. Použite interaktívnu výzvu na zadanie hesla, nie heslo v SQL, ktoré by sa uložilo do súboru:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

V psql spustite `\password zava_app`, potom podľa potreby udeľte oprávnenie CONNECT k vyhradenej databáze na cvičenie
v súlade s pravidlami prístupu k databáze. Rolu na prípravu prostredia
a rolu na príjem údajov oddeľte od `zava_app`. Overte, že prihlasovacia rola za behu nemôže
vytvárať objekty v `public` ani v `retail`; ak predvolené nastavenia klastra takéto oprávnenia stále udeľujú, odoberte oprávnenia na vytváranie objektov v schéme public.
Ak predvolené nastavenia vášho klastra stále udeľujú takéto oprávnenia, odoberte ich.

Pre fázu vkladania vektorov vytvorte **samostatnú** prihlasovaciu rolu, ktorá zdedí oprávnenia `mcp_ingest`
a interaktívne nastavte jej heslo:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Schéma udeľuje tejto skupine prístup na čítanie a tiež oprávnenie INSERT/a UPDATE iba pre vektory,
pričom politiky zápisu obmedzujú rozsah na konkrétnu predajňu. Neudeľuje oprávnenia na zápis do predajov/ani zákazníkov a nepridáva
prihlasovaciu rolu za behu do skupiny. Túto rolu používajte iba na `INGEST_DATABASE_URL`.

Súbor na naplnenie údajov obsahuje dve predajne, tri produkty, syntetických zákazníkov a
predaje so známymi súčtami. Neobsahuje **vymyslené vektory**. Spustite ho ako
vyhradený superpoužívateľ na prípravu prostredia; vynútené RLS zámerne nie je dôvodom
udeľovať oprávnenia na zápis role používanej za behu.

## Overte skutočnú izoláciu

Nakonfigurujte `TEST_DATABASE_URL` s obmedzenou prihlasovacou rolou používanou za behu a spustite
[živý test RLS](../solution/README.md#verify-real-postgresql-isolation).
Test kontroluje chýbajúci kontext, obe predajne v rámci jedného fondu pripojení, súbežné
požiadavky, vyčistenie po vrátení transakcie a zamietnuté zápisy.

Offline simulácie transakcií nedokazujú funkčnosť RLS. Analyzátor PostgreSQL nedokazuje,
že rozšírenie pgvector existuje ani že oprávnenia rolí a politiky fungujú. Spustite
živý test vo vlastnej databáze a overte tieto vlastnosti.

## Spoznajte ukladanie vektorov a indexy

Ukážka používa `vector(1536)`, kosínusovú vzdialenosť a index HNSW. Ide o
výslovnú voľbu schémy, nie o tvrdenie týkajúce sa výstupu každého modelu. Vektory pri príjme údajov a v
dotazoch musia používať rovnakú konfiguráciu nasadeného/modelu a rovnakú dimenziu.
Pred generovaním vektorov si prečítajte časť [sémantické vyhľadávanie](../07-Semantic-Search/README.md) .
Kosínusová vzdialenosť porovnáva smery vektorov. Hierarchický navigovateľný malý svet
((HNSW)) je index na efektívne vyhľadávanie blízkych vektorov.

Dotaz na predaje s obmedzeným počtom výsledkov má `(store_id, sold_on)` index. Opisy produktov
majú zovšeobecnený invertovaný index ((GIN)) na fulltextové vyhľadávanie. Jednoduchý
kombinovaný dotaz na hybridné hodnotenie nemusí
optimálne používať ani textový, ani/vektorový index; pri malých cvičeniach ponechajte presné hodnotenie,
potom vyhodnoťte získavanie kandidátov/a kombináciu výsledkov spolu s plánmi citlivými na výber nájomníka pri reálnych údajoch.

Použite `EXPLAIN (ANALYZE, BUFFERS)` na reprezentatívnych dotazoch iba na čítanie v testovacej
databáze. Pred indexovaním porovnajte plány a výsledky/a po ňom. Nevynucujte
`enable_seqscan=off`, nenastavujte privilegované nastavenia servera na bežných pripojeniach fondu
ani neuvádzajte údaje o priepustnosti bez meraní.

## Cvičenie so zálohovaním a obnovou

Pomocou schválených `pg_dump`nástrojov zálohujte iba svoju vyhradenú databázu na cvičenie vo vlastnom
formáte. Obnovte ju do **inej prázdnej dočasnej databázy** a pri chybách zastavte. Roly sú objekty na úrovni klastra; členstvo obmedzenej `pg_restore`
roly vytvorte znova zámerne a po obnove skontrolujte oprávnenia.
Roly sú objekty na úrovni klastra; členstvo obmedzenej roly vytvorte znova zámerne a po obnove skontrolujte oprávnenia.

V obnovenej databáze overte počty riadkov, známe súčty tržieb, dimenzie vektorov, zamietnutie RLS bez
kontextu a výsledky pre povolené predajne. Samotná existencia súboru
na disku neznamená úspešné otestovanie obnovy. Záložné súbory považujte za
citlivé údaje a dodržiavajte pravidlá uchovávania údajov svojej organizácie.

Overte si porozumenie: prihlasovacia rola používaná za behu nesmie vlastniť tabuľky ani obchádzať
RLS. Údaje na naplnenie zahŕňajú tržby v Seattli vo výške `"160.00"` za dve nepremokavé bundy;
živý test to overuje v skutočnej databáze.

## Čo ste sa naučili

Integrita schémy, princíp najmenších oprávnení, RLS a rozsah transakcií sa navzájom
dopĺňajú. [Predchádzajúce: nastavenie](../03-Setup/README.md) |
[Nasledujúce: implementácia servera](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->