# Proiectarea bazei de date și a schemei

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
SQL-ul din această lecție este destinat configurării bazei de date, nu unui server MCP independent.
Rezervați 45–90 de minute, fără a include instalarea și provisionarea. Finalizați
[configurarea](../03-Setup/README.md); exercițiul practic necesită, de asemenea, o instalare
PostgreSQL de unică folosință, pgvector, `psql`și un rol de provisionare.

## Obiective de învățare

- Proiectați o schemă multi-tenant pentru retail.
- Folosiți PostgreSQL cu pgvector.
- Configurați RLS pentru izolarea datelor.
- Generați date sintetice de testare.
- Optimizați interogările de retail pe baza planurilor măsurate.
- Implementați și verificați procedurile de backup/și recuperare.

## Creați un model coerent pentru retail

Citiți [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) de la început până la sfârșit înainte de a-l aplica.
Acesta creează șase tabele cu chei de tenant:

| Tabel | Scop | Relație importantă |
| --- | --- | --- |
| `stores` | Registrul tenantului | `store_id` cheie primară |
| `products` | Catalog, preț și inventar | `(store_id, product_id)` |
| `customers` | Înregistrări sintetice ale clienților | `(store_id, customer_id)` |
| `sales` | Achiziții ale clienților, cu dată | Cheie străină compusă pentru client |
| `sale_items` | Cantitatea produsului și prețul la momentul vânzării | Chei străine compuse pentru vânzare și produs |
| `product_embeddings` | Vectori de căutare | Cheie străină compusă pentru produs |

Prețul la momentul vânzării trebuie să fie asociat cu articolul din vânzare, astfel încât modificările ulterioare ale prețului din catalog să nu
rescrie veniturile istorice. Constrângerile numerice previn prețurile negative și
stocurile negative, precum și cantitățile de vânzare care nu sunt pozitive. Cheile compuse previn referințele între magazine
chiar și atunci când magazinele reutilizează aceiași identificatori numerici pentru produse/și clienți.

Toate cele șase tabele activează și impun RLS. Politica SELECT compară `store_id`
cu o setare locală tranzacției și nu returnează niciun rând dacă setarea respectivă
lipsește sau este/goală. Rolul `mcp_reader` primește doar permisiunea SELECT.

## Provisionați o bază de date de laborator de unică folosință

Folosiți o instalare PostgreSQL izolată, cu pgvector disponibil, și un
ascultător protejat prin parolă pe loopback sau un serviciu privat aprobat. Nu activați
autentificarea trust, nu expuneți un gazdă partajată și nu reutilizați o bază de date de producție.

În calitate de operator, creați o **bază de date nouă, goală și dedicată** folosind instrumentele aprobate
pentru baza de date. De exemplu, cu instrumentele `createdb` PostgreSQL `psql` și
instalate, selectați mai întâi gazda și utilizatorul de provisionare potrivite prin intermediul unei
configurații libpq protejate. Identitatea de provisionare trebuie să aibă permisiunea de a
crea baza de date, rolurile și extensia. Într-un cluster partajat, verificați mai întâi dacă
numele rolurilor `mcp_reader` și `mcp_ingest` nu sunt deja folosite: rolurile sunt la nivel de
cluster.

Următoarele comenzi se execută din `solution`. Folosiți o solicitare interactivă a parolei sau un fișier de acreditări protejat, în loc să includeți parola într-o comandă:
în loc să includeți parola într-o comandă:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` de regulă nu afișează nimic la finalizarea cu succes; fiecare `psql` comandă se încheie cu
`COMMIT`. Opriți-vă dacă vreo comandă eșuează. Fișierele creează obiecte; nu șterg
bazele de date existente și nu suprascriu pe ascuns un laborator anterior. Datele inițiale necesită un
superutilizator de provisionare, deoarece RLS impusă se aplică proprietarilor obișnuiți.

În acel cluster dedicat, provisionați un utilizator de conectare fără drept de proprietar care moștenește rolul
`mcp_reader`. Folosiți o solicitare interactivă a parolei, nu o parolă SQL introdusă și salvată în cod:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

În psql, executați `\password zava_app`, apoi acordați permisiunea CONNECT asupra bazei de date dedicate de laborator,
după cum este necesar conform politicii de acces la baza de date. Păstrați rolurile de provisionare
și de ingestie separate de `zava_app`. Verificați că utilizatorul de execuție nu poate
crea obiecte în `public` sau în `retail`; revocați privilegiile de creare în schema publică
dacă valorile implicite ale clusterului încă le acordă.

Pentru etapa de încorporare, creați un **alt** utilizator de conectare care moștenește rolul `mcp_ingest`
și setați-i parola interactiv:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Schema acordă acestui grup acces de citire, precum și permisiunea INSERT/și UPDATE doar asupra încorporărilor,
cu politici de scriere limitate la magazin. Nu acordă permisiuni de scriere asupra vânzărilor/sau clienților și nici
apartenența la grup utilizatorului de execuție. Folosiți acest utilizator doar pentru `INGEST_DATABASE_URL`.

Fișierul cu date inițiale conține două magazine, trei produse, clienți sintetici și
vânzări cu totaluri cunoscute. Nu conține **încorporări inventate**. Rulați-l ca
superutilizatorul dedicat de provisionare; RLS impusă nu este în mod intenționat un motiv pentru
a acorda permisiuni de scriere rolului de execuție.

## Verificați izolarea reală

Configurați `TEST_DATABASE_URL` cu utilizatorul de execuție cu privilegii restricționate și rulați
[testul RLS practic](../solution/README.md#verify-real-postgresql-isolation).
Acesta verifică absența contextului, ambele magazine pe un pool cu o singură conexiune, solicitările concurente, curățarea la rollback și refuzul scrierilor.
Testele offline cu mock-uri ale tranzacțiilor nu dovedesc funcționarea RLS. Un parser PostgreSQL nu dovedește că extensia pgvector există sau că permisiunile rolurilor și politicile funcționează. Rulați

testul practic în propria bază de date pentru a verifica aceste proprietăți.
Testele offline cu mock-uri ale tranzacțiilor nu dovedesc funcționarea RLS. Un parser PostgreSQL nu dovedește
că extensia pgvector există sau că permisiunile rolurilor și politicile funcționează. Rulați testul practic în propria bază de date pentru a verifica aceste proprietăți.

## Înțelegeți stocarea vectorilor și indexurile

Exemplul folosește `vector(1536)`, distanța cosinus și un index HNSW. Aceasta este o
alegere explicită pentru schemă, nu o afirmație despre rezultatul fiecărui model. Încorporările pentru ingestie și
cele pentru interogare trebuie să folosească aceeași configurație a modelului/și aceeași dimensiune.
Consultați [căutarea semantică](../07-Semantic-Search/README.md) înainte de a genera vectori.
Distanța cosinus compară direcțiile vectorilor. Hierarchical Navigable Small World
((HNSW)) este un index care permite găsirea eficientă a vectorilor apropiați.

Interogarea limitată a vânzărilor are un index `(store_id, sold_on)` . Descrierile produselor
au un index Generalized Inverted Index ((GIN)) pentru căutarea full-text. Interogarea simplă
de clasificare hibridă combinată poate să nu
folosească optim nici indexul textual, nici pe cel/vectorial; păstrați clasificarea exactă pentru laboratoarele mici,
apoi evaluați recuperarea candidaților,/combinarea rezultatelor și planurile selective după tenant pe date reale.

Folosiți `EXPLAIN (ANALYZE, BUFFERS)` pentru interogări reprezentative, doar pentru citire, într-o bază de date
de testare. Comparați planurile și rezultatele înainte și/după indexare. Nu forțați utilizarea
`enable_seqscan=off`, nu setați parametri privilegiați ai serverului pe conexiuni obișnuite din pool
și nu afirmați valori de debit fără măsurători.

## Exercițiu de backup și recuperare

Folosind instrumentele aprobate `pg_dump`, faceți backup doar bazei de date dedicate de laborator, în format personalizat. Restaurați-o într-o
altă bază de date goală, de unică folosință, **diferită** și opriți-vă la erori. Rolurile sunt obiecte la nivel de cluster; recreați cu atenție apartenența rolului restricționat `pg_restore`
și verificați permisiunile după restaurare.
Verificați numărul de rânduri, totalurile cunoscute ale veniturilor, dimensiunile vectorilor, refuzul RLS în lipsa

contextului și rezultatele pentru magazinele autorizate, în baza de date restaurată. Faptul că un fișier
există pe disc nu înseamnă că testul de recuperare a reușit. Protejați fișierele de backup ca
date sensibile și respectați politica de păstrare a organizației.
Verificați-vă cunoștințele: utilizatorul de execuție nu trebuie să dețină tabelele și nici să ocolească

RLS. Datele inițiale includ venituri de
în Seattle pentru două jachete de ploaie; `"160.00"` testul practic verifică acest lucru în baza de date reală.
testul practic verifică acest lucru în baza de date reală.

## Ce ați învățat

Integritatea schemei, privilegiile minime, RLS și domeniul de aplicare al tranzacțiilor se consolidează reciproc.
reciproc. [Anterior: configurarea](../03-Setup/README.md) |
[Următorul: implementarea serverului](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->