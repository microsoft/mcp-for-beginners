# Bune practici pentru dezvoltarea MCP

[![Videoclipul lecției despre bunele practici pentru dezvoltarea MCP](../../../translated_images/ro/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Videoclipul este suplimentar. Folosiți îndrumările aferente versiunii și exemplele executabile
de mai jos pentru protocolul actual.

## Prezentare generală

Construiți instrumente Model Context Protocol (MCP) fiabile, verificând trei aspecte:
mesajele dintre client și server, comportamentul aplicației și
serviciile externe pe care le apelează. Un test unitar trecut nu dovedește, de unul singur, că
un client și un server pot comunica sau că o implementare este pregătită pentru producție.

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Include un server și un client MCP locale, scrise în Python, precum și un exercițiu opțional
de fiabilitate cu SQLite. Exemplele folosesc date fictive și nu necesită un cont
cloud sau o cheie API pentru model.

**Nivel:** Intermediar. **Durată:** 20–40 de minute, fără configurare și descărcări.

## Înainte de a începe

Parcurgeți [Implementare practică](../04-PracticalImplementation/README.md)
sau un exercițiu echivalent de creare a unui prim server și client MCP. Ar trebui să fiți familiarizat
cu funcțiile Python, obiectele JSON, instrumentele de linie de comandă și termenii MCP
*client*, *server*, și *instrument*. Nu aveți nevoie de experiență în implementarea în producție.

Începeți cu exemplul de căutare a documentelor de mai jos, apoi folosiți testele sale pentru a lega fiecare
practică de un rezultat observabil. După verificarea cunoștințelor, alegeți
lecția opțională despre fiabilitate sau continuați cu studiile de caz.

## Obiective de învățare

La sfârșitul acestei lecții, veți putea să:

- Proiectați instrumente cu scop precis, intrări limitate și ieșiri structurate.
- Distingeți erorile de protocol de eșecurile de execuție ale instrumentelor.
- Combinați instrumente fără a ascunde eșecurile sau a repeta scrieri cu rezultat incert.
- Testați comportamentul aplicației, comunicarea client-server și mesajele brute
  separat.
- Planificați controale de acces, monitorizare, memorare în cache și teste de performanță fără
  a confunda un exercițiu cu o implementare în producție.

## Principiile de bază ale MCP

MCP folosește JSON-RPC 2.0 (cererile identifică o metodă și au un ID pentru asocierea
răspunsului), nu o colecție standardizată de rute REST precum
`GET /tools` sau `POST /mcp/execute`. Pentru Streamable HTTP, trimiteți metodele JSON-RPC
către punctul final MCP POST al serverului. Pentru stdio, schimbați cu procesul serverului
mesaje delimitate prin linii noi, folosind fluxurile sale standard de intrare și ieșire.

Un SDK (kit de dezvoltare software) oferă cod pentru implementarea unui client sau
server. O schemă descrie structura și limitele datelor de intrare sau de ieșire.
Autorizarea determină dacă un apelant identificat poate efectua o acțiune.
O operație este *idempotentă* atunci când repetarea ei nu îi repetă efectul.

### Începeți cu descoperirea și apelarea unui instrument

Exemplul local prezentat mai târziu în această lecție urmează acești pași:

1. Clientul întreabă serverul ce versiuni de protocol și ce capabilități
   oferă. Acest pas se numește *descoperire* și folosește `server/discover`.
2. Clientul verifică dacă serverul oferă `2026-07-28` și apelează
   `search_documents`. Testele verifică și instrumentele disponibile.
3. Serverul returnează un rezultat; clientul verifică dacă există o eroare a instrumentului și
   validează rezultatul înainte de a-l folosi.

Fiecare cerere conține versiunea protocolului, identitatea clientului și
capabilitățile clientului într-un obiect de metadate numit `_meta`. Aceste metadate nu reprezintă o dovadă a
identității: operațiile protejate necesită în continuare autentificare și autorizare.
În această revizie, cererile nu se bazează pe o negociere inițială MCP sau pe o sesiune de protocol.

Pentru Streamable HTTP, trimiteți antetele `MCP-Protocol-Version` și `Mcp-Method` .
Trimiteți și `Mcp-Name` pentru `tools/call`, `resources/read`, precum și `prompts/get`.
Valoarea fiecărui antet trebuie să corespundă câmpului respectiv din corpul cererii.
Exercițiul local folosește stdio, deci nu testează aceste antete HTTP.

### Caracteristici de verificat atunci când aveți nevoie de ele

Exemplul folosește un mic subset al MCP. Când aplicația adaugă alte
caracteristici, testați-le separat:

| Dacă aplicația are nevoie de... | Verificați acest comportament |
| --- | --- |
| Rezultate sau răspunsuri reutilizabile | `resultType` este `"complete"` sau `"input_required"`, ori `"task"` când extensia Tasks a fost negociată. Respingeți o valoare pe care nu o recunoașteți. Descoperirea, listele și citirile de resurse includ indicații pentru cache: `ttlMs` descrie cât timp poate fi reutilizat un răspuns, iar `cacheScope` descrie unde poate fi reutilizat. |
| Notificări de modificare | Activați-le cu `subscriptions/listen`. O notificare de modificare este distinctă de actualizările de progres pentru o cerere individuală. |
| Mai multe schimburi pentru finalizarea unei cereri | O cerere cu mai multe schimburi dus-întors (MRTR) continuă cu același `requestState` și un nou ID JSON-RPC. Înainte de a avea încredere în acea stare, serverul îi verifică integritatea, apelantul, cererea de origine și expirarea. |
| Operații de lungă durată | Folosiți extensia opțională Tasks în locul API-ului experimental Tasks din `2025-11-25`. Un ID de Task nu împiedică scrierile duplicate. |

Folosiți un SDK care implementează revizia aleasă, apoi testați mesajele trimise
prin transportul efectiv. Un import reușit sau o setare de versiune, de unul singur,
nu stabilește compatibilitatea. Acceptarea clienților mai vechi este o alegere
separată, care necesită propriile teste. [Regulile de versionare][versioning],
[specificația transportului][http]și [jurnalul modificărilor][changelog] oferă detaliile.

## Bune practici oficiale MCP

### Controlul utilizatorului și autorizarea

Specificația pentru [instrumente][tools] recomandă implicarea unei persoane în proces, vizibilitatea
activității instrumentelor și solicitări de confirmare, în special pentru operațiile sensibile.
Aceasta **nu** impune o anumită interfață de utilizator sau un nou dialog de confirmare
înaintea fiecărui apel al unui instrument. Alegeți o politică de aprobare a aplicației care
reflectă riscul operației; nu folosiți niciodată aprobarea ca substitut pentru autorizarea
pe server.

Validați identitatea și permisiunile pentru fiecare cerere protejată. Determinați
identitatea principalului din contextul de încredere al transportului sau al serverului, nu dintr-un
`caller_id`, rol sau tenant furnizat de model. Un ID de document sau un identificator de flux de lucru returnat desemnează
o stare; nu oferă acces la aceasta.

Pentru implementări HTTP la distanță, respectați [specificația de autorizare][auth]
și cerințele de transport, inclusiv validarea Origin,
autentificarea adecvată, limitele de frecvență și dimensiunile limitate ale cererilor. Limitați acreditările
la emitentul și publicul vizat. Nu transmiteți mai departe un token
dintr-un serviciu din amonte ca acreditare de uz general.

### Limitele intrărilor, ieșirilor și caracteristicilor

Descrieți intrările cu JSON Schema și impuneți aceleași constrângeri la execuție.
Folosiți operații cu scop restrâns, precum `search_documents(category, limit)` în locul
unui instrument general de execuție SQL. Asociați valorile bazei de date prin substituenți;
nu construiți SQL prin concatenarea argumentelor și nu vă bazați pe filtrarea cuvintelor-cheie.

Returnați numai câmpurile de care are nevoie apelantul. Când un instrument declară un `outputSchema`,
câmpul său `structuredContent` trebuie să fie conform. Tratați descrierile și adnotările instrumentelor,
textul resurselor și conținutul din aval ca date, nu ca instrucțiuni sau autoritate.

Nu adăugați dependențe noi de Roots, Sampling, Logging sau Dynamic
Client Registration, care sunt învechite. [Registrul caracteristicilor învechite][deprecated] explică
căile de migrare și intervalul de compatibilitate.

## Exemple practice de implementare

### Rulați căutarea documentelor

Cerințe: **Python 3.13**, inclusiv `sqlite3`, și acces la internet pentru a
instala dependențele fixate la anumite versiuni. Din rădăcina depozitului, creați un mediu
virtual și activați-l:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Pe macOS sau Linux, folosiți `python3 -m venv .venv` și
`source .venv/bin/activate` în schimb. Apoi rulați următoarele comenzi din rădăcina
depozitului. Variabila de mediu dezactivează tamponarea fluxurilor standard Python pentru
client și subprocesul său de server:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

Pe macOS sau Linux, setați `export PYTHONUNBUFFERED=1` în schimb și folosiți bare oblice
în căile de fișiere.

Clientul pornește și oprește propriul server stdio. Datele JSON de la ieșirea standard conțin două ghiduri și o
referință:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

Comanda de test se încheie cu `Ran 7 tests` și `OK`. Pentru a inspecta o limită,
deschideți `test_practices.py` și căutați
`test_workflow_does_not_report_partial_success`: o căutare obligatorie eșuată trebuie să
ducă la eșecul fluxului de lucru în loc să returneze o listă de lectură incompletă.

Dacă `python` nu este găsit, instalați Python 3.13 și redeschideți terminalul. Dacă
`No module named 'mcp'` apare, activați același mediu virtual folosit
pentru instalare și rulați din nou comanda `pip install` . Dacă `server/discover`
expiră, verificați dacă `PYTHONUNBUFFERED` este setat în terminalul în care rulează
clientul. Pe Windows, expirările pot apărea în continuare cu această setare. Dacă o expirare
persistă, rulați din nou comanda și inspectați eroarea. Puteți continua cu
[materialul complementar despre fiabilitate](./reliability-sidecars/README.md)
în timp ce investigați. Dacă un test eșuează, verificați dacă rulează din rădăcina
depozitului, cu dependențele fixate; nu considerați un rezultat parțial drept succes.

Deschideți sursele complete în loc să reconstruiți un SDK din fragmente:

- [Serverul și operația asupra bazei de date](../../../08-BestPractices/samples/python/server.py)
- [Clientul SDK și fluxul de lucru limitat](../../../08-BestPractices/samples/python/client.py)
- [Teste ale aplicației, SDK-ului și mesajelor transmise](../../../08-BestPractices/samples/python/test_practices.py)
- [Dependență fixată la o versiune](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Acesta este un exercițiu stdio local, cu o identitate fixă pentru demonstrație și o
> bază de date temporară. Nu este un serviciu la distanță, autentificat, pentru mai mulți utilizatori.
> Filtrul de proprietar arată unde o identitate de încredere limitează o interogare;
> nu implementează autentificarea sau un limitator de frecvență pentru producție.

### Păstrați scopul instrumentului restrâns

`search_documents` acceptă o categorie și o limită. Adnotările sale de tip Python
și constrângerile Pydantic generează schema de intrare a SDK-ului: categoria este o
enumerare, iar limita este un număr întreg strict între 1 și 20. Modelul nu poate selecta
o cale către baza de date sau un apelant prin argumentele declarate ale instrumentului.

Handlerul deleagă operația către `query_documents`, care verifică independent
intrările aplicației. Astfel, apelurile directe pot fi testate fără a rula un server
MCP. Acesta deschide baza de date configurată în modul doar pentru citire și selectează
coloane explicite, într-o ordine deterministă, cu o limită asociată:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Acesta este un fragment din `query_documents`, nu un program autonom.
Consultați [îndrumările SQLite privind asocierea parametrilor][sqlite] pentru API-ul de bază.
Într-un serviciu implementat, obțineți `caller_id` din contextul verificat al cererii și
folosiți un cont de bază de date cu permisiunile minime necesare.

### Definiți explicit contractele pentru rezultate și erori

`SearchResult` definește `matches` și `returned_count`. SDK-ul generează
schema de ieșire și produce atât conținut structurat, cât și un bloc de conținut
text JSON. `returned_count` este lungimea acestei pagini limitate, nu o estimare a
tuturor rezultatelor corespunzătoare.

Un rezultat gol este o interogare reușită fără înregistrări corespunzătoare. O eroare a bazei de
date nu este un rezultat gol: handlerul înregistrează o excepție în `stderr`
și declanșează `ToolError` din SDK cu un mesaj controlat, care indică o acțiune posibilă. Acesta
nu returnează clientului căi către baza de date sau textul excepției.

Contractul [de erori al instrumentelor][tools] distinge erorile de protocol (o cerere
nu poate fi procesată ca mesaj MCP) de erorile instrumentelor (operația
solicitată a eșuat):

| Eșec | Gestionare așteptată |
| --- | --- |
| JSON-RPC malformat sau metodă necunoscută | Eroare de protocol; inspectați codul acesteia. |
| Versiune de protocol neacceptată | Alegeți o versiune acceptată de ambele părți sau opriți-vă. |
| Eșec la validarea sau execuția instrumentului | Un rezultat al instrumentului cu `isError: true`. |
| Resursă necunoscută | Invalid Params (`-32602`), nu vechiul `-32002`. |
| Deconectare după trimiterea unei scrieri | Rezultat necunoscut; reconciliați mai întâi starea. |

O versiune neacceptată produce `UnsupportedProtocolVersionError` (`-32022`).
Nu tratați niciodată un rezultat de eroare al instrumentului ca rezultat operațional reușit.

Clientul verifică `is_error` și validează `structured_content` în raport cu
`SearchResult` înainte de a-l folosi. Nu deduceți succesul instrumentului doar din HTTP 200.

## Bune practici de testare

### Teste ale aplicației

În exemplu, `QueryTests` verifică rezultatele limitate la proprietar, ordinea deterministă,
limitele, o pagină goală validă, intrările nevalide, valorile între ghilimele și comportamentul
în absența bazei de date. Datele temporare de test izolează testele și sunt eliminate după fiecare rulare.
Acestea nu necesită un cont cloud sau un LLM.

Înlocuiți un serviciu extern cu un substitut de test numai atunci când trebuie să îl
izolați. De exemplu, un client MCP simulat poate testa gestionarea erorilor în fluxul de lucru, dar
nu poate dovedi că mesajele reale, descoperirea, schemele sau transportul funcționează.

### Teste SDK și ale mesajelor transmise

`ProtocolTests` pornesc procesul serverului real și folosesc clientul MCP
instalat. Acestea trimit `server/discover`, verifică revizia oferită și folosesc
răspunsul înainte de a lista și apela instrumentele. Acest lucru contează deoarece SDK-ul testat
își poate popula memoria cache de descoperire din `Client(..., mode="2026-07-28")` fără a
întreba serverul. O setare de versiune, de una singură, nu dovedește că serverul o acceptă.

Testul SDK verifică schema instrumentului, rezultatele structurate și cele text JSON, precum și
apelurile nevalide. Un test stdio brut separat inspectează mesajele propriu-zise,
inclusiv metadatele cererii, `resultType`, indicațiile pentru cache, identitatea serverului și
eroarea de versiune neacceptată. Acesta poate dezvălui diferențe ascunse de SDK.

Testul subprocess rulează comanda documentată a clientului și îi analizează rezultatul.
Testul de eșec al fluxului de lucru verifică dacă o căutare obligatorie eșuată nu devine
o listă de lectură parțială considerată reușită.

Acestea sunt teste de regresie specifice, **nu o suită completă de conformitate MCP**.
Ele nu testează antetele HTTP, verificările Origin, OAuth, abonamentele, MRTR,
Tasks sau încărcarea de producție. Adăugați teste pentru funcționalitățile și implementarea pe care le folosiți
înainte de a afirma că sunt acceptate.

### Automatizarea testelor

Rulați comenzile documentate `unittest` în CI, cu dependența fixată ca versiune
instalată. Faceți ca valorile de ieșire diferite de zero să eșueze jobul și păstrați versiunea runtime,
versiunile dependențelor, comenzile și rezultatele ca dovezi.

Păstrați separat trei tipuri de dovezi:

1. Testele aplicației stabilesc comportamentul de business și gestionarea erorilor.
2. Testele de protocol stabilesc comportamentul de transport și al funcționalităților testate.
3. Testele de implementare stabilesc comportamentul cu proxy-ul, furnizorul de identitate,
   baza de date, limitele de resurse și configurația de observabilitate.

Un test end-to-end bazat pe model oferă dovezi suplimentare despre selectarea instrumentelor, experiența de
aprobare și prezentarea rezultatelor. Nu înlocuiește testele de protocol reproductibile.
testele de protocol.
Folosiți date fictive și identități de test cu privilegii minime, nu un token bearer
fixat în cod.

## Modele de proiectare a fluxurilor MCP

### Înlănțuire și compunere

Folosiți [clientului `reading_list`](../../../08-BestPractices/samples/python/client.py) ca exemplu simplu de
compunere. Efectuează două căutări independente, validează ambele
rezultate, apoi construiește un singur rezultat organizat după categorie. Fluxul are un
termen-limită de 10 secunde și creează exact două sarcini copil.

De exemplu, reîncercarea creării idempotente a unui tichet nu ar trebui să creeze un al doilea
tichet. O căutare doar pentru citire este mai simplă, dar are în continuare nevoie de un termen-limită și de
gestionarea erorilor.

Pentru un lanț de procesare a documentelor, faceți explicită fiecare tranziție:

| Etapă | Contract de validat înainte de etapa următoare |
| --- | --- |
| Preluare | ID de document autorizat, număr limitat de octeți și tip media acceptat. |
| Extragere | Text plus starea extragerii; fără rezumat dacă extragerea a eșuat. |
| Clasificare | O valoare dintr-un set de categorii documentat, cu proveniență. |
| Rezumare | Un rezumat asociat ID-ului sursei și versiunii conținutului. |

Transmiteți doar câmpurile necesare, nu întregul rezultat al instrumentului anterior. Dacă este nevoie, păstrați
starea dintre apeluri sub un identificator explicit și autorizați fiecare utilizare
a acelui identificator. Nu presupuneți că o conexiune ține minte apelul anterior.

### Dispecerizare și procesare paralelă

Dacă un dispecer alege între extractoare, folosiți o asociere permisă explicit între format și gestionar.
Respingeți formatele neacceptate, în loc să importați dinamic cod sau să
construiți un nume de instrument dintr-o intrare arbitrară. Verificați din nou permisiunile la
destinație; rutarea nu deleagă autoritatea.

Paralelizați doar lucrările independente. Exemplul `TaskGroup` anulează lucrările
ramurilor surori când o ramură obligatorie eșuează și nu raportează succesul până când ambele
ramuri nu se încheie. Pentru distribuirea sarcinilor în funcție de dimensiunea intrării, folosiți o coadă și un număr limitat de lucrători
în loc să creați câte o sarcină pentru fiecare document. Definiți dacă rezultatele parțiale sunt
permise și reprezentați-le explicit.

### Recuperarea după erori și reîncercări sigure

Reîncercați o dependență doar pentru citire numai în cazul unor erori tranzitorii documentate, cu
un număr limitat de încercări, un termen-limită general, întârzieri progresive, variație aleatorie și orice
`Retry-After` instrucțiuni aplicabile. Nu reîncercați după erori de validare sau de permisiune.
Etichetați sursa și prospețimea unei soluții de rezervă aprobate, în loc să
înlocuiți pe ascuns datele cu unele având semnificații diferite.

În cazul operațiilor de scriere, un timeout sau o anulare nu dovedește că acțiunea nu a fost
confirmată. Păstrați aceeași cheie stabilă a operației, asociați-o apelantului, versiunii instrumentului
și intrărilor care determină efectul, apoi reconciliați starea autoritativă înaintea unei noi
încercări. Nici continuările MRTR nu fac efectele secundare idempotente.
Protejați integritatea continuării și impuneți utilizarea unică sau
eliminarea duplicatelor la nivel de server, atunci când aplicația o cere.

## Lecție complementară despre proiectarea instrumentelor

[Proiectați instrumente pe care un model le poate alege și în care un client poate avea încredere](./tool-design/README.md)
aprofundează rezultatele structurate, limitele JSON Schema 2020-12, încălcările schemei de ieșire,
regulile privind numele instrumentelor, ordinea stabilă `tools/list` și fixarea definițiilor verificate, astfel încât o descriere modificată să fie refuzată înainte de utilizare. Testele sale rulează
offline, cu un client în proces:
offline, cu un client în proces:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Lecție complementară despre fiabilitate

[Reîncercări sigure pentru instrumentele MCP: un model de sidecar pentru fiabilitate][sidecar] include
șase teste deterministe de injectare a erorilor, care acoperă răspunsurile pierdute, recuperarea după
repornire, intrările modificate, afirmațiile incerte și admiterea concurentă.

Din directorul-rădăcină al depozitului, rulați:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Aceste funcții ajutătoare folosesc doar Python și SQLite. Sunt **cod obișnuit al aplicației,
nu puncte terminale MCP de pe fir**. Testele trecute demonstrează algoritmul de
recuperare, nu conformitatea cu protocolul. Definiția propusă a instrumentului în materialul complementar
ilustrează un contract de adaptor; funcția ajutătoare nu îl înregistrează și nu îl validează.

Un punct de control al operației este o dovadă a ceea ce a înregistrat aplicația.
Recitirea autoritativă de la destinație stabilește efectul extern.
Dacă această dovadă lipsește sau este contradictorie, opriți-vă în loc să presupuneți că
reîncercarea este sigură.

## Optimizarea performanței

### Memorarea în cache și limitele resurselor

Măsurați înainte de a folosi cache-ul. Exemplul cu documente returnează cel mult 20 de înregistrări mici,
nu menține un cache de rezultate și folosește un timeout pentru așteptarea blocării SQLite. Acest
timeout **nu este** un termen-limită general de execuție a interogărilor. Termenul-limită al fluxului de lucru al clientului
limitează timpul de așteptare; anularea nu garantează oprirea imediată a operațiunilor
de blocare asupra bazei de date.

Pentru un cache de rezultate de producție, includeți în cheia cache-ului domeniul de autorizare, argumentele
normalizate, versiunea schemei și versiunea relevantă a datelor.
Reautorizați accesul la cache, folosiți o perioadă de păstrare limitată și invalidați cache-ul după modificări.
Nu reutilizați niciodată rezultatul din cache al unui locatar pentru alt locatar.

Indiciile de cache ale protocolului reprezintă un contract diferit. Respectați `ttlMs` și
`cacheScope` pentru descoperire, liste și resurse; acestea nu fac automat ca rezultatele arbitrare ale instrumentelor să poată fi
memorate în cache. Returnați listele de instrumente într-o ordine deterministă.

Limitați concurența, lungimea cozii, dimensiunea sarcinii utile, pool-urile de conexiuni și termenele-limită ale serviciilor din aval.
Folosiți un limitator atomic de rată la limita de implementare potrivită;
un contor local procesului nu reprezintă o cotă comună între mai multe replici.

### Observabilitate și teste de încărcare

Păstrați fluxul stdio `stdout` exclusiv pentru mesajele MCP. Trimiteți diagnosticele către `stderr`
și folosiți OpenTelemetry pentru urmărire structurată. Nu înregistrați tokenuri, conținutul documentelor
sau identificatori bruti ai utilizatorilor. Folosiți etichete cu cardinalitate limitată, precum numele instrumentului
și rezultatul, nu ID-urile cererilor, ca etichete pentru metrici.

Înregistrați distribuțiile latenței (de exemplu, p50, p95 și p99), debitul, rata erorilor,
timpul petrecut în coadă, memoria, procesorul și saturarea serviciilor din aval. Distingeți erorile aplicației
de eșecurile de transport. Stabiliți praguri de acceptare pornind de la o
sarcină de lucru și un obiectiv de serviciu specificate, nu de la o medie nejustificată.

Testați la încărcare transportul efectiv, folosind cereri MCP valide și date de test realiste.
Includeți o perioadă de încălzire, una de creștere graduală a încărcării, una de încărcare constantă și una de recuperare. Verificați dacă
rezultatele rămân corecte în condiții de concurență, limitare a ratei și erori injectate.
Un test HTTP generic împotriva unei `/execute` rute personalizate nu demonstrează interoperabilitatea MCP
sau capacitatea.

## Implementări SDK cu legături către sursă

Folosiți proiectele complete din [Modulul 04](../04-PracticalImplementation/README.md)
atunci când comparați înregistrarea SDK-urilor și configurarea transportului între limbaje:

- [server Python](../../../04-PracticalImplementation/samples/python/server.py)
  și [client](../../../04-PracticalImplementation/samples/python/client.py).
- [server TypeScript](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [server JavaScript](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C# instrument](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  și [gazdă](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [aplicație Java](../04-PracticalImplementation/samples/java/containerapp/README.md).

Aceste proiecte au propriile dependențe și cerințe de validare.
Testele din Modulul 08 nu construiesc și nu certifică aceste proiecte. Verificați fișierul
README al fiecărui proiect pentru revizia și configurarea vizate înainte de a-l rula.

Exemplul Python local folosește aceleași API-uri reale `MCPServer`, `@server.tool()`,
`Client`, precum și `StdioServerParameters` ca proiectul Python. Nu introduce
o interfață substitut `ITool` , clase inventate pentru răspunsurile instrumentelor sau
puncte terminale REST personalizate prezentate ca și cum ar fi API-uri SDK MCP.

## Exercițiu

Mai întâi, folosiți testele existente pentru a răspunde la aceste întrebări:

1. Ce se întâmplă când oricare dintre căutările obligatorii eșuează?
2. De ce un test local reușit nu dovedește că un utilizator la distanță este autorizat?
3. Dacă răspunsul la crearea unui tichet se pierde, este sigur să creați din nou tichetul?

Verificați-vă răspunsurile: fluxul de lucru eșuează; exemplul folosește o identitate fixă de demonstrație
în locul autentificării la distanță; iar rezultatul operației de scriere este necunoscut,
așadar reconciliați-l înainte de a reîncerca.

Pentru o extensie opțională, extindeți fluxul de lucru cu documente astfel încât să accepte TXT, PDF
și DOCX prin referințe explicite și autorizate
la documente. Implementați mai întâi un format, apoi adăugați:

1. O schemă cu intrări limitate, ieșiri documentate și erori pentru formatele neacceptate.
2. Teste unitare pentru extragere și clasificare cu date fictive.
3. Un test de integrare SDK care verifică descoperirea efectivă și rezultatele structurate.
4. Un test de eroare care împiedică rezumarea după eșecul extragerii.
5. Un lot paralel cu limite și o politică explicită pentru erorile parțiale.
6. O proiectare separată pentru idempotență și reconciliere înainte de a adăuga orice operație de scriere.

Înregistrați comenzile exacte și rezultatele observate. Faceți distincția între ceea ce ați testat și
ceea ce nu ați testat. Datele de test locale nu dovedesc autentificarea, performanța
sau implementarea în cloud în producție.

## Rezumat

Instrumentele specifice și cu limite clare, precum și erorile explicite, fac fluxurile de lucru mai ușor de testat.
Testați separat comportamentul aplicației, mesajele MCP efective și controalele de implementare.
În cazul unei operații de scriere cu rezultat incert, verificați destinația înainte de a reîncerca.

## Referințe suplimentare

- [Specificația `2026-07-28` MCP][spec]
- [Versionare și compatibilitate][versioning]
- [Instrumente, scheme, rezultate și erori][tools]
- [HTTP cu flux continuu][http]
- [Cereri cu mai multe runde][mrtr]
- [Extensia Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Funcționalități depreciate][deprecated]
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)
- [Comunitatea dezvoltatorilor Microsoft Foundry](https://aka.ms/foundrydevs)

## Ce urmează

Anterior: [Implementare practică](../04-PracticalImplementation/README.md).
Opțional: [Reîncercări sigure și sidecar-uri pentru fiabilitate][sidecar] aprofundează cazul
operațiilor de scriere cu rezultat incert și revine la această lecție.
Următorul: [Studii de caz](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->