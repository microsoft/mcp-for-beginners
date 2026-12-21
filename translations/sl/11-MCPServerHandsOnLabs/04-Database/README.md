# Načrtovanje podatkovne zbirke in sheme

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uporabite CPython **3.13.17**, **mcp 2.3.0**, in izbirni Inspector **2.18.0**.
SQL v tej lekciji je namenjen nastavitvi podatkovne zbirke, ne samostojnemu strežniku MCP.
Predvidite 45–90 minut, brez namestitve in priprave. Dokončajte
[namestitev](../03-Setup/README.md); vaja v živo dodatno zahteva
izolirano namestitev PostgreSQL, pgvector, `psql`in vlogo za pripravo.

## Cilji učenja

- Načrtovati večnajemniško maloprodajno shemo.
- Uporabljati PostgreSQL s pgvector.
- Nastaviti RLS za izolacijo podatkov.
- Ustvariti sintetične testne podatke.
- Optimizirati maloprodajne poizvedbe na podlagi izmerjenih načrtov.
- Izvesti in preveriti postopke varnostnega kopiranja/in obnovitve.

## Ustvarite skladen maloprodajni podatkovni model

Pred uporabo preberite [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) od začetka do konca.
Ustvari šest tabel s ključi najemnikov:

| Tabela | Namen | Pomembna relacija |
| --- | --- | --- |
| `stores` | Register najemnikov | `store_id` primarni ključ |
| `products` | Katalog, cene in zaloga | `(store_id, product_id)` |
| `customers` | Sintetični zapisi strank | `(store_id, customer_id)` |
| `sales` | Datirani nakupi strank | Sestavljeni tuji ključ stranke |
| `sale_items` | Količina izdelka in njegova cena ob prodaji | Sestavljena tuja ključa prodaje in izdelka |
| `product_embeddings` | Iskalni vektorji | Sestavljeni tuji ključ izdelka |

Cena ob prodaji sodi na postavko, zato poznejše spremembe kataloških cen ne
prepišejo zgodovinskih prihodkov. Numerične omejitve preprečujejo negativne cene in
zalogo ter nenegativne količine prodaje. Sestavljeni ključi preprečujejo sklicevanje med trgovinami,
tudi kadar trgovine ponovno uporabijo enake številčne ID-je izdelkov ali/strank.

Vseh šest tabel omogoča RLS in ga uveljavlja. Pravilnik SELECT primerja `store_id`
z lokalno nastavitvijo transakcije in ne vrne nobene vrstice, če ta nastavitev manjka ali je
manjkajoča/prazna. Vloga `mcp_reader` ima samo pravico SELECT.

## Pripravite izolirano laboratorijsko podatkovno zbirko

Uporabite izolirano namestitev PostgreSQL, ki ima na voljo pgvector, in
poslušalnik na povratni zanki, zaščiten z geslom, ali odobreno zasebno storitev. Ne omogočite
preverjanja pristnosti trust, ne izpostavljajte skupnega gostitelja in ne uporabite produkcijske podatkovne zbirke.

Kot operater ustvarite **novo prazno namensko podatkovno zbirko** z odobrenimi
orodji za podatkovno zbirko. Če imate na primer nameščena orodja `createdb` in `psql` PostgreSQL
najprej izberite želeni gostitelj in uporabnika za pripravo prek
zaščitene konfiguracije libpq. Identiteta za pripravo mora imeti dovoljenje za
ustvarjanje podatkovne zbirke, vlog in razširitve. V skupnem gruči najprej preverite, ali
imena vlog `mcp_reader` in `mcp_ingest` še niso v uporabi: vloge so
skupne za celotno gručo.

Naslednji ukazi se izvajajo iz `solution`. Namesto da geslo vdelate v ukaz, uporabite poziv za vnos gesla ali zaščiteno
datoteko s poverilnicami:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` ob uspehu običajno ne izpiše ničesar; vsak `psql` ukaz se konča z
`COMMIT`. Če kateri koli ukaz spodleti, ustavite postopek. Datoteke ustvarijo objekte; ne izbrišejo
obstoječih podatkovnih zbirk in ne prepišejo tiho prejšnjega laboratorija. Za vstavljanje podatkov je potreben
superuporabnik za pripravo, ker se uveljavitev RLS nanaša tudi na običajne lastnike.

V tej namenski gruči ustvarite prijavo brez lastniških pravic, ki podeduje
`mcp_reader`. Geslo vnesite prek interaktivnega poziva, ne shranjujte ga v objavljenem SQL-u:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

V psql zaženite `\password zava_app`, nato po potrebi dodelite pravico CONNECT do namenske laboratorijske
podatkovne zbirke v skladu s pravilnikom za dostop do podatkovnih zbirk. Vlogo za pripravo in vlogo za vnos podatkov
ločite od vloge `zava_app`. Preverite, ali lahko prijava med izvajanjem ustvarja
objekte v `public` ali `retail`; če privzete nastavitve gruče še vedno dovoljujejo ustvarjanje v shemi public, prekličite te pravice
.

Za fazo vstavljanja vektorjev ustvarite **drugo** prijavo, ki podeduje vlogo `mcp_ingest`
in ji interaktivno nastavite geslo:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Shema tej skupini podeli dostop za branje ter pravico INSERT/in UPDATE samo za vektorje,
s pravilniki za pisanje, omejenimi na trgovino. Ne podeli pravic za pisanje v prodajne podatke/ali podatke strank in ne dodeli
članstva prijavi med izvajanjem. To prijavo uporabite samo za `INGEST_DATABASE_URL`.

Datoteka s testnimi podatki vsebuje dve trgovini, tri izdelke, sintetične stranke in
prodaje z znanimi vsotami. Ne vsebuje **izmišljenih vektorjev**. Zaženite jo kot
namenskega superuporabnika za pripravo; uveljavitev RLS ni razlog za dodelitev
pravic za pisanje vlogi med izvajanjem.

## Preverite resnično izolacijo

Nastavite `TEST_DATABASE_URL` z omejeno prijavo med izvajanjem in zaženite
[test RLS v živo](../solution/README.md#verify-real-postgresql-isolation).
Preveri manjkajoči kontekst, obe trgovini v povezovalnem bazenu z eno povezavo, sočasne
zahteve, čiščenje po povrnitvi transakcije in zavrnjene poskuse pisanja.

Navidezne transakcije brez povezave ne dokazujejo delovanja RLS. Razčlenjevalnik PostgreSQL ne dokazuje,
da razširitev pgvector obstaja ali da pravice vlog in pravilniki delujejo. Za preverjanje teh lastnosti
zaženite test v živo v svoji podatkovni zbirki.

## Razumite shranjevanje vektorjev in indekse

Primer uporablja `vector(1536)`, kosinusno razdaljo in indeks HNSW. To je
izrecna izbira sheme, ne trditev o izhodu vsakega modela. Vektorji pri vstavljanju in
poizvedovanju morajo uporabljati enako konfiguracijo nameščenega/modela in dimenzijo.
Pred ustvarjanjem vektorjev preglejte [semantično iskanje](../07-Semantic-Search/README.md) .
Kosinusna razdalja primerja smeri vektorjev. Hierarhično navigabilno majhno-svetovno
(omrežje HNSW) je indeks za učinkovito iskanje bližnjih vektorjev.

Omejena poizvedba za prodajo uporablja indeks `(store_id, sold_on)` . Opisi izdelkov
imajo indeks Generalized Inverted Index (GIN) za iskanje po celotnem besedilu. Preprosta
kombinirana poizvedba za hibridno razvrščanje morda ne bo
optimalno uporabila niti besedilnega niti/vektorskega indeksa; za majhne laboratorijske zbirke ohranite natančno razvrščanje,
nato pa na resničnih podatkih ovrednotite pridobivanje kandidatov,/združevanje rezultatov in načrte, ki upoštevajo izbiro najemnika.

Uporabite `EXPLAIN (ANALYZE, BUFFERS)` pri reprezentativnih poizvedbah samo za branje v testni
podatkovni zbirki. Pred in po indeksiranju primerjajte načrte in rezultate./Ne vsiljujte
`enable_seqscan=off`, ne nastavljajte privilegiranih nastavitev strežnika na običajnih povezavah povezovalnega bazena
in ne navajajte prepustnosti brez meritev.

## Vaja varnostnega kopiranja in obnovitve

Z odobrenimi orodji `pg_dump`varnostno kopirajte samo namensko laboratorijsko podatkovno zbirko v obliki po meri.
Obnovite jo v **drugo prazno začasno podatkovno zbirko** in ob napakah ustavite postopek. `pg_restore`
Vloge so objekti na ravni gruče; članstvo omejene vloge ustvarite znova
premišljeno in po obnovitvi preglejte dodeljene pravice.

V obnovljeni podatkovni zbirki preverite število vrstic, znane vsote prihodkov, dimenzije vektorjev,
zavrnitev RLS brez konteksta in rezultate za pooblaščeno trgovino. Datoteka, ki
obstaja na disku, še ne pomeni uspešnega preizkusa obnovitve. Varnostne kopije zaščitite kot
občutljive podatke in upoštevajte pravilnik organizacije o hrambi.

Preverite razumevanje: prijava med izvajanjem ne sme biti lastnik tabel ali obiti
RLS. Testni podatki vključujejo prihodke v Seattlu v višini `"160.00"` za dve dežni jakni;
test v živo to preveri v pravi podatkovni zbirki.

## Kaj ste se naučili

Celovitost sheme, najmanjše potrebne pravice, RLS in obseg transakcij se medsebojno
krepijo. [Prejšnje: namestitev](../03-Setup/README.md) |
[Naprej: implementacija strežnika](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->