# Soluție de baze de date și regăsire pentru retail

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți **CPython 3.13.17**, **mcp 2.3.0**, și, opțional, **Inspector 2.18.0**.
Aceasta este aplicația executabilă comună pentru
[toate cele 13 laboratoare din modulul 11](../README.md). Începeți cu
[introducerea](../00-Introduction/README.md), apoi folosiți acest ghid pentru configurare.
Laboratoarele durează 45–90 de minute fiecare, fără a include configurarea, descărcările și provizionarea.

## Ce veți construi

Aplicația expune instrumente doar pentru citire pentru starea de sănătate, schema, rezumatul vânzărilor, căutarea semantică/hibridă,
și instrumente de recomandare. Serverul folosește routerul oficial `MCPServer` router.
Clienții descoperă explicit folosind `mode="2026-07-28"`. Dacă nu este selectat un magazin
se folosește o solicitare cu mai multe dus-întorsuri (MRTR): serverul solicită date, iar clientul
reîncearcă folosind răspunsul. Testele inspectează rezultatele finalizate și pe cele care necesită date de intrare
pe fluxul stdio propriu-zis.

În producție se folosește PostgreSQL/pgvector și Azure OpenAI în Microsoft Foundry.
Testele înlocuiesc doar aceste limite externe prin injectarea constructorului.
Nu există un comutator pentru simulări în producție, o soluție de rezervă cu vectori fictivi, un instrument SQL arbitrar
sau un ascultător HTTP neautentificat.

## Rulați fără servicii externe

Din rădăcina depozitului, în PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Confirmați că Python raportează `3.13.17`. Pe macOS/și Linux, înlocuiți cu
`.venv/bin/python` și sintaxa corespunzătoare a shellului.

Cerințele pentru teste includ cerințele de execuție. Toate versiunile directe pentru execuție
sunt fixate în [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Cerințele pentru teste
instalează și un parser PostgreSQL pentru verificările de sintaxă SQL. Nu este necesară autentificarea în cloud, o bază de date,
un daemon Docker, un serviciu cu plată sau o gazdă desktop.

Lipsa unui `TEST_DATABASE_URL` generează un singur test de conectare la baza de date reală, marcat explicit ca omis. O
execuție offline reușită nu are teste eșuate; testul omis nu verifică RLS.
Simulările offline sunt cod destinat exclusiv testelor din `tests/fakes.py` și
`tests/stdio_server.py`; nu le lansați ca server de producție.

## Configurați aplicația reală

Consultați [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Copiați-l local dacă este util, dar rețineți că
Python nu îl încarcă `.env` automat. Furnizați valorile prin shellul
sau gazda dvs. Nu trimiteți niciodată șiruri de conexiune sau tokenuri completate în depozit.

| Setare | Semnificație |
| --- | --- |
| `DATABASE_URL` | DSN PostgreSQL asyncpg restricționat, protejat prin parolă; nu este o autentificare de/superutilizator pentru provizionare |
| `ALLOWED_STORES` | ID-uri de magazine, separate prin virgule, selectate de operatorul local de încredere, de exemplu `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Opțional până la ingestia pentru căutare/: endpoint HTTPS al resursei, fără o cale de proiect |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Numele implementării reale de embedding compatibile |
| `EMBEDDING_DIMENSIONS` | `1536`, care corespunde schemei și adaptorului |
| `INGEST_DATABASE_URL` | DSN de ingestie doar pentru operator; nu se furnizează unei gazde MCP |
| `TEST_DATABASE_URL` | Bază de date temporară opțională, populată cu date inițiale folosind autentificarea restricționată de execuție |

Aceasta este o **limită de încredere pentru stdio local**. Nu acceptați `ALLOWED_STORES` de la
apelanții instrumentelor, metadatele clientului sau antetele HTTP neverificate. Pentru servire la distanță/cu mai mulți utilizatori
finalizați [proiectarea suplimentară a autorizării](../02-Security/README.md)
înainte de a expune un ascultător.

## Provizionați PostgreSQL

Folosiți o bază de date nouă, dedicată și temporară, cu pgvector disponibil și cu o configurație adecvată pentru
parolă,/TLS și/rețea. În calitate de operator de provizionare, aplicați
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) o singură dată, apoi [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Urmați [laboratorul despre baze de date](../04-Database/README.md) pentru pașii privind rolul și/parola.

Schema creează un rol cu permisiuni doar SELECT `mcp_reader` și impune RLS tuturor tabelelor de client. Acordați aplicației o autentificare separată, care nu este proprietar și moștenește acest rol. Nu-i
acordați niciodată privilegii de
superutilizator, `BYPASSRLS`permisiuni de scriere sau dreptul de a crea scheme arbitrare.
La pornire sunt refuzate rolurile cu ocoliri evidente; privilegiile bazei de date și/dreptul de proprietate necesită în continuare
verificarea operatorului și verificarea în timp real.

Datele inițiale sunt sintetice, cu totaluri cunoscute: veniturile din jachetele de ploaie din Seattle sunt
`"160.00"` pentru două unități; veniturile din mănușile de grădinărit din Redmond sunt `"36.00"` pentru trei.
Scriptul cu date inițiale nu inventează embeddinguri.

## Rulați folosind dependențele reale

Cu `DATABASE_URL` și `ALLOWED_STORES=seattle` furnizate, rulați:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Introduceți DSN-ul complet de execuție la solicitarea mascată, de exemplu
`postgresql://zava_app:<password>@<host>:5432/zava_lab` folosind parola și gazda dvs. reale. Codificați caracterele rezervate din parolă cu procente,
după cum este necesar pentru URI-urile de conexiune PostgreSQL. Nu lipiți acreditările într-un fișier urmărit de controlul versiunilor
sau într-un tichet.
sau într-un tichet.
Variabila de mediu rezultată poate fi citită de acest proces și de procesele sale
copil; folosiți un terminal de încredere și ștergeți-o când ați terminat folosind
`Remove-Item Env:DATABASE_URL`.

Clientul folosește Python din acest mediu pentru a lansa `server.py`, descoperă explicit
instrumentele și solicită raportul de vânzări din Seattle. Comanda gazdei pentru
serverul propriu-zis este `python server.py` folosind acest mediu virtual.
Așteaptă intrarea MCP prin stdio; nu este un URL de browser.

Doar căutarea și ingestia necesită configurarea Foundry. Folosiți
[laboratorul de căutare](../07-Semantic-Search/README.md) pentru a acorda identității separate a furnizorului
acces, a genera vectori reali cu `python ingest.py`și a compara rezultatele
semantice,/hibride și de/recomandare. O schimbare de model necesită o
reingestie compatibilă, nu combinarea spațiilor vectoriale.

## Verificați izolarea reală în PostgreSQL

Setați `TEST_DATABASE_URL` la autentificarea restricționată de execuție pentru baza de date dedicată, deja populată cu date inițiale. Apoi rulați din
baza de date dedicată. Apoi rulați din `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Mai întâi setați `DATABASE_URL` folosind solicitarea mascată de mai sus. Testul live are nevoie de
permisiunea de a accesa ambele magazine populate cu date inițiale, deci folosiți autentificarea restricționată a bazei de date
din laboratorul 04, nu o autentificare de provizionare. Ștergeți ambele variabile de mediu când
ați terminat exercițiile live.

Testul nu provizionează/și nu șterge baze de date, nu creează roluri și nu implementează nimic.
Verifică refuzul RLS real fără context, ambele magazine pe o conexiune reutilizată, operațiunile concurente, curățarea după anularea tranzacției și refuzul scrierilor.
Fără DSN, pytest omite aceste verificări; simulările nu dovedesc comportamentul real al RLS.
Fără DSN, pytest omite aceste verificări; simulările nu dovedesc comportamentul real al RLS.

## Ce ați învățat

O singură aplicație coerentă poate preda rutarea protocolului, accesul sigur la baze de date, regăsirea
și limitele operaționale, fără a duplica fragmente incomplete.
Reveniți la [harta lecției](../README.md) sau începeți cu
[introducerea](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->