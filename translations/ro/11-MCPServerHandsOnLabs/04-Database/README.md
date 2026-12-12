# Proiectarea bazei de date și a schemei

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
SQL-ul din această lecție este destinat configurării bazei de date, nu unui server MCP independent.
Alocați 45–90 de minute, fără a include instalarea și pregătirea. Finalizați
[configurarea](../03-Setup/README.md); exercițiul practic necesită în plus o instalare PostgreSQL
de unică folosință, pgvector, `psql`și un rol de pregătire.

## Obiective de învățare

- Proiectați o schemă de retail cu mai mulți locatari.
- Folosiți PostgreSQL cu pgvector.
- Configurați RLS pentru izolarea datelor.
- Generați date de test sintetice.
- Optimizați interogările de retail pe baza planurilor măsurate.
- Implementați și verificați procedurile de backup/și recuperare.

## Creați un model de retail coerent

Citiți [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) de la început până la sfârșit înainte de a-l aplica.
Acesta creează șase tabele cu chei de locatar:

| Tabel | Scop | Relație importantă |
| --- | --- | --- |
| `stores` | Registrul locatarilor | `store_id` cheie primară |
| `products` | Catalog, preț și inventar | `(store_id, product_id)` |
| `customers` | Înregistrări sintetice ale clienților | `(store_id, customer_id)` |
| `sales` | Achiziții datate ale clienților | Cheie străină compusă pentru client |
| `sale_items` | Cantitatea și prețul produsului la momentul vânzării | Chei străine compuse pentru vânzare și produs |
| `product_embeddings` | Vectori de căutare | Cheie străină compusă pentru produs |

Prețul la momentul vânzării aparține elementului de vânzare, astfel încât modificările ulterioare ale prețului din catalog să nu
rescrie veniturile istorice. Constrângerile numerice împiedică prețurile negative și
cantitățile din inventar, precum și cantitățile de vânzare care nu sunt pozitive. Cheile compuse împiedică referințele între magazine
chiar și atunci când magazinele reutilizează aceiași identificatori numerici de produs/și client.

Toate cele șase tabele activează și impun RLS. Politica SELECT compară `store_id`
cu o setare locală tranzacției și nu returnează niciun rând dacă setarea respectivă este
absentă/sau goală. Rolul `mcp_reader` primește numai permisiunea SELECT.

## Pregătiți o bază de date de laborator de unică folosință

Folosiți o instalare PostgreSQL izolată, cu pgvector disponibil și cu un
ascultător loopback protejat prin parolă sau un serviciu privat aprobat. Nu activați
autentificarea trust, nu expuneți o gazdă partajată și nu reutilizați o bază de date de producție.

În calitate de operator, creați o **bază de date nouă, goală și dedicată** folosind
instrumentele de bază de date aprobate. De exemplu, dacă instrumentele `createdb` și `psql` sunt instalate
alegeți mai întâi gazda și utilizatorul de pregătire dorite prin intermediul
configurației libpq protejate. Identitatea de pregătire trebuie să aibă permisiunea de a
crea baza de date, rolurile și extensia. Într-un cluster partajat, verificați mai întâi că
numele rolurilor `mcp_reader` și `mcp_ingest` nu sunt deja folosite: rolurile sunt la nivelul întregului
cluster.

Următoarele comenzi se execută din `solution`. Folosiți o solicitare de parolă sau un
fișier de acreditări protejat, în loc să includeți o parolă într-o comandă:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` în mod normal, nu afișează nimic la reușită; fiecare `psql` comandă se încheie cu
`COMMIT`. Opriți-vă dacă vreo comandă eșuează. Fișierele creează obiecte; nu șterg
bazele de date existente și nu suprascriu în tăcere un laborator anterior. Datele inițiale necesită un
superutilizator de pregătire, deoarece RLS impusă se aplică și proprietarilor obișnuiți.

În acel cluster dedicat, creați un utilizator de autentificare fără drept de proprietar, care moștenește
`mcp_reader`. Folosiți o solicitare interactivă de parolă, nu o parolă SQL comisă în cod:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

În psql, executați `\password zava_app`, apoi acordați CONNECT la baza de date dedicată laboratorului
după cum este necesar conform politicii de acces la baza de date. Păstrați rolul de pregătire
și rolul de ingestie separate de `zava_app`. Verificați că utilizatorul de execuție nu poate
crea obiecte în `public` sau în `retail`; revocați privilegiile de creare în schema public
dacă valorile implicite ale clusterului încă le acordă.

Pentru etapa de încorporare, creați un utilizator de autentificare **diferit** care moștenește `mcp_ingest`
și setați-i parola interactiv:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Schema acordă acestui grup acces de citire, plus INSERT/și UPDATE doar pentru încorporări,
cu politici de scriere limitate la magazin. Nu acordă drepturi de scriere pentru vânzări,/clienți sau
apartenență utilizatorului de execuție. Folosiți acest utilizator numai pentru `INGEST_DATABASE_URL`.

Fișierul cu date inițiale conține două magazine, trei produse, clienți sintetici și
vânzări cu totaluri cunoscute. Nu conține **încorporări fabricate**. Rulați-l ca
superutilizatorul de pregătire dedicat; RLS impusă nu justifică în niciun caz
acordarea de permisiuni de scriere rolului de execuție.

## Verificați izolarea reală

Configurați `TEST_DATABASE_URL` cu utilizatorul de execuție cu acces restricționat și rulați
[testul RLS practic](../solution/README.md#verify-real-postgresql-isolation).
Acesta verifică lipsa contextului, ambele magazine într-un pool cu o singură conexiune, cererile concurente,
curățarea la rollback și refuzul scrierilor.

Simulările offline ale tranzacțiilor nu demonstrează funcționarea RLS. Un parser PostgreSQL nu demonstrează
că extensia pgvector există sau că permisiunile și politicile rolurilor funcționează. Rulați
testul practic pe propria bază de date pentru a verifica aceste proprietăți.

## Înțelegeți stocarea vectorilor și indicii

Exemplul folosește `vector(1536)`, distanța cosinus și un index HNSW. Aceasta este o
alegere explicită de schemă, nu o afirmație despre rezultatele tuturor modelelor. Încorporările de ingerare și
cele de interogare trebuie să utilizeze aceeași configurație de/model și aceeași dimensiune.
Consultați [căutarea semantică](../07-Semantic-Search/README.md) înainte de a genera vectori.
Distanța cosinus compară direcțiile vectorilor. Hierarchical Navigable Small World
(HNSW) este un index pentru găsirea eficientă a vectorilor apropiați.

Interogarea limitată a vânzărilor are un index `(store_id, sold_on)` . Descrierile produselor
au un index inversat generalizat (GIN) pentru căutarea în text integral. Interogarea simplă de
clasare hibridă combinată s-ar putea să nu
folosească în mod optim nici indexul textual, nici pe cel/vectorial; păstrați clasarea exactă pentru laboratoarele mici,
apoi evaluați recuperarea candidaților,/fuziunea și planurile selective pentru locatari pe date reale.

Folosiți `EXPLAIN (ANALYZE, BUFFERS)` pentru interogări reprezentative, doar pentru citire, într-o bază de date
de test. Comparați planurile și rezultatele înainte și/după indexare. Nu forțați
`enable_seqscan=off`, nu setați parametri privilegiați ai serverului pe conexiunile obișnuite ale pool-ului
și nu afirmați valori de debit fără măsurători.

## Exercițiu de backup și recuperare

Folosind instrumentele aprobate `pg_dump`, faceți backup doar pentru baza de date dedicată laboratorului, în format
custom. Restaurați-o într-o **altă bază de date goală, de unică folosință,** și opriți-vă la erori. Rolurile sunt obiecte la nivel de cluster; recreați cu atenție apartenența `pg_restore`
rolului cu acces restricționat și verificați permisiunile după restaurare.
Verificați numărul de rânduri, totalurile cunoscute ale veniturilor, dimensiunile vectorilor, refuzul RLS în absența

contextului și rezultatele pentru magazinele autorizate în baza de date restaurată. Un fișier
aflat pe disc nu înseamnă că testul de recuperare a reușit. Protejați fișierele de backup ca
date sensibile și aplicați politica de păstrare a organizației.
Verificați-vă înțelegerea: utilizatorul de execuție nu trebuie să dețină tabelele sau să ocolească

RLS. Datele inițiale includ venituri de
în Seattle pentru două jachete de ploaie; `"160.00"` testul practic verifică acest lucru în baza de date reală.
Ce ați învățat

## Integritatea schemei, privilegiile minime, RLS și sfera tranzacțiilor se susțin reciproc.

Anterior: configurare
Următorul: implementarea serverului [Anterior: configurare](../03-Setup/README.md) |
[Următorul: implementarea serverului](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->