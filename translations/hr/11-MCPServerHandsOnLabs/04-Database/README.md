# Dizajn baze podataka i sheme

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Upotrijebite CPython **3.13.17**, **mcp 2.3.0**, i neobavezni Inspector **2.18.0**.
SQL u ovoj lekciji služi za postavljanje baze podataka, a ne za samostalni MCP poslužitelj.
Odvojite 45–90 minuta, ne računajući instalaciju i pripremu. Dovršite
[postavljanje](../03-Setup/README.md); za praktičnu vježbu potreban je i
privremeni PostgreSQL sustav, pgvector `psql`, te uloga za pripremu.

## Ciljevi učenja

- Dizajnirati shemu za maloprodaju s više klijenata.
- Upotrijebiti PostgreSQL s pgvectorom.
- Konfigurirati RLS za izolaciju podataka.
- Generirati sintetičke testne podatke.
- Optimizirati maloprodajne upite na temelju izmjerenih planova.
- Implementirati i provjeriti sigurnosno kopiranje/i postupke oporavka.

## Izradite usklađen model maloprodaje

Prije primjene pročitajte datoteku [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) od početka do kraja.
Ona stvara šest tablica s ključevima klijenta:

| Tablica | Namjena | Važna relacija |
| --- | --- | --- |
| `stores` | Registar klijenata | `store_id` primarni ključ |
| `products` | Katalog, cijene i zalihe | `(store_id, product_id)` |
| `customers` | Sintetički zapisi kupaca | `(store_id, customer_id)` |
| `sales` | Datirane kupnje kupaca | Složeni strani ključ kupca |
| `sale_items` | Količina i cijena proizvoda u trenutku prodaje | Složeni strani ključevi prodaje i proizvoda |
| `product_embeddings` | Vektori pretraživanja | Složeni strani ključ proizvoda |

Cijena u trenutku prodaje pripada stavci, pa se naknadnim promjenama kataloške cijene ne
prepisuju povijesni prihodi. Numerička ograničenja sprječavaju negativne cijene i
zalihe te nepozitivne količine prodaje. Složeni ključevi sprječavaju unakrsne reference među trgovinama
čak i kada trgovine ponovno upotrebljavaju iste brojčane ID-jeve proizvoda/i kupaca.

U svih šest tablica omogućuje se i nameće RLS. Pravilo SELECT uspoređuje `store_id`
s postavkom na razini transakcije i ne vraća nijedan redak ako ta postavka
nedostaje/ili je prazna. Uloga `mcp_reader` ima samo dopuštenje SELECT.

## Pripremite privremenu bazu za laboratorijsku vježbu

Upotrijebite izolirani PostgreSQL sustav s dostupnim pgvectorom i
zaštićenim poslužiteljem koji sluša samo na loopback sučelju ili odobrenom privatnom servisu. Nemojte omogućiti
provjeru autentičnosti trust, izlagati zajednički poslužitelj ni ponovno upotrijebiti produkcijsku bazu.

Kao administrator izradite **novu, praznu, namjensku bazu podataka** služeći se odobrenim
alatima za baze podataka. Na primjer, ako su instalirani PostgreSQLovi alati `createdb` i `psql` alati
prvo odaberite željeni poslužitelj i korisnika za pripremu putem
zaštićene konfiguracije libpq. Identitet za pripremu mora imati dopuštenje za
stvaranje baze podataka, uloga i proširenja. Na zajedničkom klasteru najprije provjerite
nazivi uloga `mcp_reader` i `mcp_ingest` nisu li već zauzeti: uloge su
na razini cijelog klastera.

Sljedeće se naredbe izvode iz `solution`. Upotrijebite upit za unos lozinke ili zaštićenu
datoteku vjerodajnica umjesto da lozinku ugradite u naredbu:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` u slučaju uspjeha obično ne ispisuje ništa; svaka `psql` naredba završava znakom
`COMMIT`. Zaustavite se ako bilo koja naredba ne uspije. Datoteke stvaraju objekte; ne brišu
postojeće baze podataka niti neprimjetno prepisuju prethodnu laboratorijsku vježbu. Za unos početnih podataka potreban je
superkorisnik za pripremu jer nametnuti RLS vrijedi i za obične vlasnike.

U tom namjenskom klasteru dodijelite prijavu koja nije vlasnik i koja nasljeđuje
`mcp_reader`. Upotrijebite interaktivni upit za lozinku, a ne lozinku u SQL-u koju biste mogli pohraniti u spremište:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

U psql-u pokrenite `\password zava_app`, a zatim dodijelite dopuštenje CONNECT za namjensku laboratorijsku
bazu prema potrebi i pravilima pristupa vašoj bazi. Ulogu za pripremu i ulogu
za unos podataka držite odvojenima od `zava_app`. Provjerite da se prijava za izvršavanje ne može
stvarati objekte u `public` ni u `retail`; opozovite dopuštenja za stvaranje u shemi public
ako ih zadane postavke klastera još dodjeljuju.

Za fazu ugradnje stvorite **drugu** prijavu koja nasljeđuje `mcp_ingest`
i interaktivno postavite njezinu lozinku:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Shema ovoj grupi dodjeljuje pristup za čitanje te INSERT/i UPDATE samo za ugradnje,
uz pravila pisanja ograničena na trgovinu. Ne dodjeljuje dopuštenja za pisanje u prodaju/ni kupce, niti
članstvo u ulozi za prijavu koja se koristi pri izvršavanju. Ovu prijavu upotrebljavajte samo za `INGEST_DATABASE_URL`.

Datoteka s početnim podacima sadrži dvije trgovine, tri proizvoda, sintetičke kupce i
prodaje s poznatim ukupnim iznosima. Ne sadrži **izmišljene ugradnje**. Pokrenite je kao
namjenski superkorisnik za pripremu; nametnuti RLS nije razlog za
dodjelu dopuštenja za pisanje ulozi za izvršavanje.

## Provjerite stvarnu izolaciju

Konfigurirajte `TEST_DATABASE_URL` s ograničenom prijavom za izvršavanje i pokrenite
[test RLS-a uživo](../solution/README.md#verify-real-postgresql-isolation).
Test provjerava nedostajući kontekst, obje trgovine u spremištu s jednim povezivanjem, istodobne
zahtjeve, čišćenje nakon vraćanja transakcije i odbijanje pisanja.

Izvanmrežni lažni objekti transakcija ne dokazuju da RLS radi. Raščlanjivač PostgreSQL-a ne dokazuje
da postoji proširenje pgvector ni da dopuštenja uloga i pravila funkcioniraju. Pokrenite
test uživo na vlastitoj bazi podataka da biste provjerili ta svojstva.

## Razumijevanje pohrane vektora i indeksa

Primjer upotrebljava `vector(1536)`, kosinusnu udaljenost i indeks HNSW. To je
izričit odabir sheme, a ne tvrdnja o izlazu svakog modela. Ugradnje pri unosu i
u upitu moraju upotrebljavati istu konfiguraciju implementiranog/modela i dimenziju.
Pregledajte [semantičko pretraživanje](../07-Semantic-Search/README.md) prije generiranja vektora.
Kosinusna udaljenost uspoređuje smjerove vektora. Hijerarhijski navigabilni svijet malih
(HNSW) indeks je za učinkovito pronalaženje obližnjih vektora.

Ograničeni upit za prodaju ima `(store_id, sold_on)` indeks. Opisi proizvoda
imaju generalizirani inverzni indeks (GIN) za pretraživanje cjelovitog teksta. Jednostavan
kombinirani upit za hibridno rangiranje možda neće
optimalno upotrijebiti ni tekstualni ni/vektorski indeks; za male laboratorijske baze zadržite točno rangiranje,
a zatim procijenite spajanje rezultata dohvaćanja kandidata/i planove koji uzimaju u obzir odabir klijenta na stvarnim podacima.

Upotrijebite `EXPLAIN (ANALYZE, BUFFERS)` na reprezentativnim upitima samo za čitanje u testnoj
bazi podataka. Usporedite planove i rezultate prije i/nakon indeksiranja. Nemojte nametati
`enable_seqscan=off`, postavljati privilegirane postavke poslužitelja na običnim vezama
u spremištu ni navoditi propusnost bez mjerenja.

## Vježba sigurnosnog kopiranja i oporavka

Uz odobrene `pg_dump`, sigurnosno kopirajte samo svoju namjensku laboratorijsku bazu podataka u prilagođenom
formatu. Vratite je u **drugu, praznu i privremenu bazu podataka** pomoću `pg_restore`
i prekinite postupak pri pogreškama. Uloge su objekti na razini klastera; ponovno pažljivo
stvorite članstvo ograničene uloge i nakon vraćanja pregledajte dodijeljena dopuštenja.

Provjerite broj redaka, poznate ukupne prihode, dimenzije vektora, odbijanje RLS-a bez
konteksta te rezultate za ovlaštenu trgovinu u odnosu na vraćenu bazu podataka. Sama prisutnost datoteke
na disku ne znači da je test oporavka uspješno proveden. Zaštitite sigurnosne kopije kao
osjetljive podatke i primjenjujte pravila čuvanja podataka svoje organizacije.

Provjerite razumijevanje: prijava za izvršavanje ne smije biti vlasnik tablica ni zaobilaziti
RLS. Početni podaci uključuju prihod od `"160.00"` za dvije kišne jakne u Seattleu;
test uživo to provjerava u stvarnoj bazi podataka.

## Što ste naučili

Cjelovitost sheme, najmanje potrebne ovlasti, RLS i opseg transakcija međusobno se
nadopunjuju. [Prethodno: postavljanje](../03-Setup/README.md) |
[Sljedeće: implementacija poslužitelja](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->