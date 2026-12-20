# Soluție de baze de date și recuperare pentru retail

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți **CPython 3.13.17**, **mcp 2.3.0**, și, opțional, **Inspector 2.18.0**.
Aceasta este aplicația comună executabilă pentru
[toate cele 13 laboratoare ale modulului 11](../README.md). Începeți cu
[introducerea](../00-Introduction/README.md), apoi folosiți acest ghid pentru configurare.
Laboratoarele durează 45–90 de minute fiecare, fără a include configurarea, descărcările și pregătirea resurselor.

## Ce veți construi

Aplicația expune instrumente numai pentru citire pentru verificarea stării, schemă, rezumatul vânzărilor, căutare semantică/hibridă,
și de recomandare. Serverul folosește oficialul `MCPServer` router.
Clienții descoperă explicit folosind `mode="2026-07-28"`. Dacă nu este selectat niciun magazin, se
utilizează o solicitare cu mai multe runde de schimb (MRTR): serverul solicită date de intrare, iar clientul
reîncearcă folosind răspunsul. Testele examinează rezultatele finalizate și pe cele care necesită date de intrare
pe fluxul stdio real.

În producție se utilizează PostgreSQL/pgvector și Azure OpenAI în Microsoft Foundry.
Testele înlocuiesc numai aceste limite externe prin injectarea constructorului.
Nu există un comutator de simulare în producție, o rezervă cu vectori fictivi, un instrument SQL arbitrar
sau un listener HTTP neautentificat.

## Rulați fără servicii externe

Din rădăcina depozitului, în PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Confirmați că Python raportează `3.13.17`. Pe macOS/și Linux, înlocuiți
`.venv/bin/python` cu sintaxa corespunzătoare shell-ului.

Cerințele pentru teste includ cerințele de execuție. Toate versiunile directe pentru execuție
sunt fixate în [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Cerințele pentru teste
instalează și un analizor PostgreSQL pentru verificarea sintaxei SQL. Nu este necesară autentificarea în cloud,
o bază de date, un daemon Docker, un serviciu contra cost sau o gazdă desktop.

Un `TEST_DATABASE_URL` absent
produce un singur test omis explicit pentru baza de date live. O
rulare offline reușită nu are teste eșuate; omiterea nu verifică RLS. `tests/fakes.py` Simulările offline sunt cod destinat exclusiv testelor în
`tests/stdio_server.py`și

## ; nu le porniți ca server de producție.

Configurați aplicația reală [Consultați](../../../../11-MCPServerHandsOnLabs/solution/.env.example).env.example
. Copiați-l local dacă este util, dar rețineți că `.env` Python nu încarcă
automat. Furnizați valorile prin shell-ul

| sau prin gazdă. Nu introduceți niciodată în commit șiruri de conexiune sau tokenuri completate. | Setare |
| --- | --- |
| `DATABASE_URL` | Semnificație/DSN PostgreSQL asyncpg restricționat, protejat prin parolă; nu este o autentificare de superutilizator pentru pregătirea resurselor |
| `ALLOWED_STORES` | ID-uri de magazin separate prin virgulă, selectate de operatorul local de încredere, de exemplu `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Opțional până la etapa de căutare/a ingestiei: endpoint de resurse HTTPS fără o cale de proiect |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Numele implementării reale de embedding compatibile |
| `EMBEDDING_DIMENSIONS` | `1536`, corespunzător schemei și adaptorului |
| `INGEST_DATABASE_URL` | DSN de ingestie doar pentru operator; nu se furnizează unei gazde MCP |
| `TEST_DATABASE_URL` | Bază de date temporară cu date inițiale, activată opțional, folosind autentificarea runtime restricționată |

Acesta este un **perimetru de încredere stdio local**. Nu acceptați `ALLOWED_STORES` de la
apelanții instrumentelor, metadatele clientului sau antetele HTTP neverificate. Pentru utilizare la distanță/cu mai mulți utilizatori
, finalizați [proiectarea suplimentară a autorizării](../02-Security/README.md)
înainte de a expune un listener.

## Pregătiți PostgreSQL

Folosiți o bază de date temporară dedicată, nouă, cu pgvector disponibil și cu o configurație adecvată pentru
parolă,/TLS/și rețea. În calitate de operator de pregătire, aplicați
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) o singură dată, apoi [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Urmați [laboratorul despre baza de date](../04-Database/README.md) pentru pașii privind rolul și/parola.

Schema creează un rol cu permisiuni numai de SELECT `mcp_reader` și impune RLS pentru toate tabelele
tenantului. Oferiți aplicației o autentificare separată, care nu este de tip owner și moștenește acest rol. Nu
îi acordați drepturi de superutilizator, `BYPASSRLS`permisiuni de scriere sau dreptul de a crea scheme arbitrare.
La pornire, aplicația refuză rolurile care permit în mod evident ocolirea controalelor; permisiunile bazei de date și/proprietatea necesită în continuare
examinarea operatorului și verificarea în direct.

Datele inițiale sunt sintetice și au totaluri cunoscute: veniturile din jachete de ploaie din Seattle sunt de
`"160.00"` pentru două unități; veniturile din mănuși de grădină din Redmond sunt de `"36.00"` pentru trei.
Scriptul pentru datele inițiale nu inventează embeddings.

## Rulați cu dependențele reale

Cu `DATABASE_URL` și `ALLOWED_STORES=seattle` configurate, rulați:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Introduceți DSN-ul runtime complet la promptul mascat, de exemplu
`postgresql://zava_app:<password>@<host>:5432/zava_lab` folosind parola și gazda
reale. Codificați caracterele rezervate din parolă în format procentual
după cum este necesar pentru URI-urile de conexiune PostgreSQL. Nu lipiți acreditările într-un fișier urmărit
sau într-un tichet.
Variabila de mediu rezultată poate fi citită de acest proces și de procesele sale
copil; folosiți un terminal de încredere și ștergeți-o când ați terminat, folosind
`Remove-Item Env:DATABASE_URL`.

Clientul folosește Python-ul acestui mediu pentru a lansa `server.py`, face explicit
descoperirea și solicită raportul de vânzări din Seattle. Comanda gazdă pentru
serverul în sine este `python server.py` folosind acest mediu virtual.
Așteaptă intrarea MCP stdio; nu este un URL de browser.

Numai căutarea și ingestia necesită configurarea Foundry. Folosiți
[laboratorul de căutare](../07-Semantic-Search/README.md) pentru a acorda acces identității separate a furnizorului,
a genera vectori reali cu `python ingest.py`, și a compara rezultatele
semantice,/hibride și/de recomandare. O schimbare de model necesită o
reingestie compatibilă, nu amestecarea spațiilor vectoriale.

## Verificați izolarea reală în PostgreSQL

Setați `TEST_DATABASE_URL` la autentificarea runtime restricționată pentru baza de date dedicată
care are deja date inițiale. Apoi rulați din `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Mai întâi setați `DATABASE_URL` folosind promptul mascat de mai sus. Testul live necesită
permisiunea de a accesa ambele magazine cu date inițiale, așadar folosiți autentificarea restricționată a bazei de date
din laboratorul 04, nu o autentificare de pregătire. Ștergeți ambele variabile de mediu după ce
ați terminat exercițiile live.

Testul nu pregătește/, nu elimină baze de date, nu creează roluri și nu implementează nimic.
Verifică refuzul RLS real fără context, accesul la ambele magazine pe o conexiune reutilizată,
operațiunile concurente, curățarea rollback-ului și refuzarea scrierilor. Fără DSN,
pytest omite aceste verificări; simulările nu dovedesc comportamentul RLS real.

## Ce ați învățat

O aplicație coerentă poate preda rutarea protocolului, accesul sigur la baza de date, recuperarea
și limitele operaționale, fără a duplica fragmente incomplete.
Reveniți la [harta lecției](../README.md) sau începeți
[introducerea](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->