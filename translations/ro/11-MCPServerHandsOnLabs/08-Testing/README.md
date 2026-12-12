# Testare și depanare

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilizați CPython **3.13.17**, **mcp 2.3.0**, și Inspector opțional **2.18.0**.
Directorul [de teste](../../../../11-MCPServerHandsOnLabs/solution/tests) conține cod executabil, nu pseudocod.
Alocați 45–90 de minute, fără a include configurarea. Parcurgeți
[dezvoltarea instrumentelor](../06-Tools/README.md) și
[configurarea offline](../solution/README.md#run-without-external-services).
Verificările bazei de date și ale furnizorului în timp real necesită serviciile opționale din laboratoarele 04
și 07; puteți parcurge în continuare fluxul offline fără acestea.

## Obiective de învățare

- Implementați suite de teste unitare și de integrare.
- Alegeți limite adecvate pentru testarea instrumentelor/și a bazei de date.
- Depanați erorile de protocol, de aplicație, de bază de date și de furnizor.
- Validați performanța în condiții de încărcare realiste.
- Monitorizați rezultatele folosind telemetrie utilă.
- Automatizați verificările deterministe în CI.

## Rulați suita offline

Din `solution`, după instalarea `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Fișier de test | Dovezi | Nu demonstrează |
| --- | --- | --- |
| `test_protocol.py` | Clientul oficial real/rutarea serverului, toate instrumentele, ordinea deterministă a listării, MRTR, validarea, magazinele refuzate, erorile de dependență | Executarea politicii bazei de date |
| `test_stdio.py` | Transportul real prin subprocess JSON-RPC, descoperirea, `resultType`, eroarea de versiune, eroarea de resursă lipsă, MRTR, înregistrarea în stderr fără notificări de jurnal de protocol | Autorizarea HTTP sau interoperabilitatea cu gazda |
| `test_database.py` | Setările locale tranzacției, legarea parametrilor, revenirea tranzacției/contractul de lansare | Aplicarea RLS de către PostgreSQL |
| `test_embeddings.py` | Client HTTP real cu transport injectat, implementarea/corpului/contractul pentru audiență, erorile furnizorului | O solicitare Foundry în timp real |
| `test_documents.py` | Instrucțiunile țintă actuale, Python/sintaxa SQL, structurile JSON, fragmentele sursă, linkurile locale | Comportamentul în execuție al configurării/Cloud |
| `test_live_database.py` | RLS cu rol restricționat real și reutilizarea pool-ului când sunt configurate | HA în cloud sau scalarea pentru producție |

Dublurile de test implementează interfețele depozitului/și ale furnizorului extern. Aplicația
nu conține un mod simulat sau un indicator de ocolire. Harness-ul de protocol rulează un
punct de compunere dedicat testelor, cu aceeași înregistrare a instrumentelor și SDK-ul real.

## Inspectați comportamentul cu mai multe schimburi

Testul manual MRTR inspectează rezultatul intermediar `InputRequiredResult`, confirmă
forma/schemei metodei și reîncearcă cu `ElicitResult`. Încearcă și un răspuns de magazin
neautorizat și rezultatele de refuzare/a anulării. Testul JSON-RPC
observă același flux printr-un canal stdio real.

Clientul de testare utilizează modul actual și trimite explicit `server/discover`,
validează și adoptă răspunsul și verifică versiunea de protocol selectată.
Un test de regresie rulează punctul de intrare al clientului demonstrativ prin rutarea reală a SDK-ului
și impune o solicitare de descoperire, în ciuda memoriei cache sintetice de descoperire din modul fix.
Nu inițializează o sesiune veche și nu deduce suportul pentru protocol doar din
versiunea pachetului.
`input_required` este un rezultat intermediar, nu un raport finalizat cu succes.

## Verificați separat PostgreSQL real

Configurați și populați o bază de date dedicată, conform descrierii din
[laboratorul 04](../04-Database/README.md). Setați `TEST_DATABASE_URL` la utilizatorul de autentificare
restricționat pentru execuție, apoi rulați:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Testul nu creează și nu șterge niciodată o bază de date. Refuză să considere acreditările de superutilizator sau
`BYPASSRLS` drept dovezi valide. Utilizează un pool cu o singură conexiune pentru a
testa reutilizarea contextului, verifică totalurile cunoscute pentru Seattle și/Redmond, verifică refuzul în lipsa contextului, forțează revenirea tranzacției și încearcă o scriere interzisă.
Fără acel DSN, pytest omite verificarea în timp real. Restul suitei nu

demonstrează că PostgreSQL a aplicat RLS. Utilizați o bază de date de test populată, nu
acreditări de producție.
Depanați pe limite

## Începeți cu

pentru comportamentul de business, apoi cu `test_protocol.py` pentru `test_stdio.py` serializare
și încadrarea mesajelor. Pentru erori în timp real, verificați conectivitatea la baza de date folosind/utilizatorul restricționat înainte de a lansa o gazdă MCP. Verificați independent configurarea furnizorului
folosind instrumente aprobate și jurnale anonimizate.
Utilizați puncte de întrerupere în

, tranzacția depozitului și adaptorul `operation`furnizorului. Înregistrați numele instrumentului, rezultatul și durata, nu valorile de intrare sau tokenurile de acces.
Lăsați stderr vizibil operatorului; nu adăugați apeluri de diagnosticare
la stdout-ul serverului `print` stdio.
Serverul înregistrează jurnalele prin modulul Python

în stderr. Înregistrarea jurnalelor de protocol MCP `logging` este depreciată în 2026-07-28, astfel că exemplul nu apelează funcția auxiliară de notificare a jurnalelor din SDK.
Testul de protocol verifică dacă o solicitare care furnizează cheia de metadate
primește în continuare un răspuns fără
și dacă linia din jurnalul operatorului apare în stderr, iar `io.modelcontextprotocol/logLevel` stdout rămâne JSON-RPC pur. Nu apelează metoda persistentă
`notifications/message`de nivel al jurnalului, eliminată. Rulați suita cu avertismentele tratate ca erori pentru a demonstra că aplicația nu utilizează
nicio funcție auxiliară depreciată din SDK:
Proiectați teste de încărcare relevante
Latența este timpul necesar unei solicitări. Latența p95 este valoarea sub care se încadrează 95% dintre latențele observate ale solicitărilor. O sarcină de integrare continuă

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## CI

rulează automat verificările la fiecare modificare.
Utilizați date sintetice și identități de încărcare separate. Măriți concurența în etape, (păstrând un corpus fix de relevanță pentru interogări. Măsurați latența p50,)
p95

și p99, rata de expirare a timpului de așteptare, timpul de așteptare pentru pool, utilizarea procesorului bazei de date,
I/O/rata de limitare a furnizorului și corectitudinea între magazine. Includeți anularea, răspunsurile 429/și 5xx ale furnizorului, cache-uri reci și o interogare lentă/în timp ce un alt magazin este activ.
Precizați dimensiunea setului de date, limitele pool-ului, configurația indexului, nivelul de serviciu/hardware/, mixul de solicitări și durata observată. O buclă rapidă de instrumente simulate este un microbenchmark de rutare,
nu o măsurare a debitului în producție sau a izolării între chiriași./Contractul CI
CI ar trebui să utilizeze CPython 3.13.17, să instaleze

și să ruleze/din
. Eșuați sarcina dacă codul de ieșire nu este zero.
Pentru verificările implicite nu sunt necesare acreditări reale. Limitați acreditările de integrare

## la o sarcină protejată, activată explicit; nu le expuneți codului nefiabil.

Compilările containerelor, implementarea în cloud și interacțiunea cu interfața utilizatorului sunt verificări separate, `solution/requirements-test.txt`nu condiții presupuse de un test unitar reușit.
`python -m pytest -q` Exersați `solution`Introduceți un magazin greșit într-o solicitare de test și un răspuns de furnizor malformat
în transportul simulat. Confirmați că fiecare eșuează la limita așteptată.
Apoi eliminați modificările și rulați din nou. Notați ce dovezi ar fi necesare

pentru a verifica fiecare dependență externă într-un mediu real.
Verificați-vă înțelegerea: trecerea testului

## demonstrează

contractul tranzacției simulate, nu aplicarea efectivă a RLS. Este necesar testul
configurat pentru baza de date în timp real pentru a verifica politica în sine.
Ce ați învățat
Testele stabilesc proprietăți numai la limitele pe care le execută.

Anterior: căutare semantică `test_database.py` Următorul: integrare cu VS Code
?
.

## .

.
[.](../07-Semantic-Search/README.md) |
[.](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->