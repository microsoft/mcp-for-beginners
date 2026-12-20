# Testare și depanare

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
Directorul [de teste](../../../../11-MCPServerHandsOnLabs/solution/tests) este cod sursă executabil, nu pseudocod.
Rezervați 45–90 de minute, fără a include configurarea. Parcurgeți
[dezvoltarea instrumentelor](../06-Tools/README.md) și
[configurarea offline](../solution/README.md#run-without-external-services).
Verificările bazei de date active și ale furnizorului necesită serviciile opționale din laboratoarele 04
și 07; puteți parcurge în continuare traseul offline fără acestea.

## Obiective de învățare

- Implementați suite de teste unitare și de integrare.
- Alegeți limite adecvate pentru testele instrumentelor/și ale bazei de date.
- Depanați erorile de protocol, aplicație, bază de date și furnizor.
- Validați performanța în condiții de încărcare realiste.
- Monitorizați rezultatele folosind telemetrie utilă.
- Automatizați verificările deterministe în CI.

## Rulați suita offline

Din `solution`, după instalarea `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Fișier de testare | Dovezi | Nu demonstrează |
| --- | --- | --- |
| `test_protocol.py` | Clientul oficial real/rutarea serverului, toate instrumentele, ordinea deterministă a listei, MRTR, validarea, depozitele refuzate, erorile de dependență | Executarea politicilor bazei de date |
| `test_stdio.py` | Transportul real prin subproces JSON-RPC, descoperirea, `resultType`, eroarea de versiune, eroarea de resursă lipsă, MRTR, înregistrarea în stderr fără notificări de jurnal de protocol | Autorizarea HTTP sau interoperabilitatea gazdei |
| `test_database.py` | Setări locale tranzacției, legarea parametrilor, rollback/contractul de lansare | Aplicarea RLS de către PostgreSQL |
| `test_embeddings.py` | Client HTTP real cu transport injectat, implementare/corpul/contractul audienței, erorile furnizorului | O solicitare Foundry activă |
| `test_documents.py` | Instrucțiunile țintă curente, Python/sintaxa SQL, structurile JSON, fragmentele sursă, legăturile locale | Comportamentul în timpul execuției al configurării/Cloud |
| `test_live_database.py` | RLS cu rol restricționat și reutilizarea pool-ului, atunci când sunt configurate | HA în cloud sau scalarea în producție |

Dublurile de test implementează interfețele externe ale depozitului/și ale furnizorului. Aplicația
nu conține un mod de simulare sau un indicator de ocolire. Harness-ul de protocol rulează un
punct de compunere destinat doar testelor, cu aceeași înregistrare a instrumentelor și același SDK real.

## Inspectați comportamentul cu mai multe schimburi

Testul MRTR manual inspectează rezultatul intermediar `InputRequiredResult`, confirmă
forma schemei metodei/și reîncearcă folosind `ElicitResult`. De asemenea, testează un răspuns de depozit
neautorizat și rezultatele de refuzare/și anulare. Testul JSON-RPC
observă același flux printr-o conductă stdio reală.

Clientul de testare folosește modul curent și trimite explicit `server/discover`,
validează și adoptă răspunsul și verifică versiunea de protocol selectată.
Un test de regresie execută punctul de intrare al clientului exemplu prin rutarea SDK reală
și impune o solicitare de descoperire chiar și în modul fix, al cărui cache de descoperire este sintetic.
Nu inițializează o sesiune moștenită și nu deduce suportul de protocol doar pe baza
versiunii unui pachet.
`input_required` este un rezultat intermediar, nu un raport finalizat cu succes.

## Verificați separat PostgreSQL real

Configurați și populați o bază de date dedicată, conform descrierii din
[laboratorul 04](../04-Database/README.md). Setați `TEST_DATABASE_URL` la utilizatorul restricționat pentru
autentificarea de execuție, apoi rulați:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Testul nu creează și nu șterge niciodată o bază de date. Refuză să considere valide dovezile de la superutilizator sau
`BYPASSRLS` acreditările. Folosește un pool cu o singură conexiune pentru a
testa reutilizarea contextului, verifică totalurile cunoscute pentru Seattle și/Redmond, verifică refuzul fără context,
forțează rollback și încearcă o scriere interzisă.

Fără acel DSN, pytest omite verificarea activă. Restul suitei nu
demonstrează că PostgreSQL a aplicat RLS. Folosiți o bază de date de test populată, nu
acreditări de producție.

## Depanați la nivelul limitelor

Începeți cu `test_protocol.py` pentru comportamentul de business, apoi cu `test_stdio.py` pentru
serializare/și încadrare. În cazul erorilor active, verificați conectivitatea bazei de date cu
autentificarea restricționată înainte de a lansa o gazdă MCP. Verificați separat configurarea furnizorului
folosind instrumente aprobate și jurnale cu date sensibile eliminate.

Folosiți puncte de întrerupere în `operation`, tranzacția depozitului și adaptorul
furnizorului. Înregistrați numele instrumentului, rezultatul și durata, nu valorile de intrare sau tokenurile de acces.
Păstrați stderr vizibil pentru operator; nu adăugați apeluri de diagnosticare `print` la
stdout-ul serverului stdio.

Serverul înregistrează jurnalele prin modulul Python `logging` în stderr. Înregistrarea prin protocolul MCP este depreciată în 2026-07-28, așadar exemplul nu apelează funcția SDK de notificare a
jurnalelor. Testul de protocol verifică dacă o solicitare care furnizează
cheia de metadate
primește totuși nicio `io.modelcontextprotocol/logLevel` notificare, dacă linia de jurnal a operatorului apare pe stderr și
`notifications/message`dacă stdout rămâne JSON-RPC pur. Nu apelează metoda persistentă de
setare a nivelului de jurnal, eliminată. Rulați suita cu avertismentele tratate ca erori pentru a demonstra că aplicația nu folosește
niciun ajutor SDK depreciat:
niciun ajutor SDK depreciat:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Proiectați teste de încărcare relevante

Latența este timpul necesar unei solicitări. Latența p95 este valoarea sub care se încadrează sau este egală cu
95% din latențele solicitărilor observate. O sarcină de integrare continuă (CI)
rulează automat verificări la modificări.

Folosiți date sintetice și identități distincte pentru încărcare. Creșteți concurența în etape,
păstrând fix corpusul de interogări și/relevanță. Măsurați latența p50,/p95,/p99, rata de expirare a timpului
de așteptare în pool, utilizarea CPU a bazei de date,/I/O, limitarea de trafic a furnizorului și corectitudinea între depozite. Includeți
anulări, răspunsuri 429 și 5xx ale furnizorului, cache-uri reci și o/interogare lentă în timp ce un alt depozit este activ.
interogare lentă în timp ce un alt depozit este activ.

Specificați dimensiunea setului de date, limitele pool-ului, configurația indexului, hardware-ul/și nivelul serviciului,
mixul de solicitări și durata observată. O buclă rapidă cu instrumente simulate este un microbenchmark de rutare,
nu un rezultat privind debitul în producție sau izolarea între chiriași.

## Contractul CI

CI ar trebui să folosească CPython 3.13.17, să instaleze `solution/requirements-test.txt`și să ruleze
`python -m pytest -q` din `solution`. Eșuați sarcina la un cod de ieșire diferit de zero.
Verificările implicite nu necesită acreditări active. Limitați acreditările de integrare
la o sarcină protejată cu înscriere opțională; nu le expuneți codului care nu este de încredere.

Crearea de containere, implementarea în cloud și interacțiunea cu interfața sunt verificări distincte,
nu presupuneri asociate unui test unitar trecut cu succes.

## Testați

Introduceți un depozit greșit într-o solicitare destinată exclusiv testării și un răspuns de furnizor malformat
în transportul simulat. Confirmați că fiecare eșuează la limita așteptată.
Apoi eliminați modificările și rulați din nou. Notați ce dovezi ar fi necesare
pentru a verifica fiecare dependență externă într-un mediu real.

Verificați-vă înțelegerea: trecerea testului `test_database.py` demonstrează contractul de tranzacție simulat,
nu aplicarea efectivă a RLS. Testul configurat pentru baza de date activă
este necesar pentru a verifica politica în sine.

## Ce ați învățat

Testele stabilesc proprietăți doar la limitele pe care le execută.
[Anterior: căutare semantică](../07-Semantic-Search/README.md) |
[Următorul: integrarea cu VS Code](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->