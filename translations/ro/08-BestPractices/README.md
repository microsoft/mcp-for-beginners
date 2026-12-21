# Cele mai bune practici pentru dezvoltarea MCP

[![Videoclipul lecției despre cele mai bune practici pentru dezvoltarea MCP](../../../translated_images/ro/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Videoclipul este suplimentar. Pentru protocolul actual, folosiți îndrumările cu versiuni și exemplele executabile
de mai jos.

## Prezentare generală

Construiți instrumente fiabile pentru Model Context Protocol (MCP) verificând trei aspecte:
mesajele dintre client și server, comportamentul aplicației și
serviciile externe pe care le apelează. Un test unitar reușit nu dovedește, de unul singur, că
un client și un server pot comunica sau că o implementare este pregătită pentru producție.

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Include un server și un client MCP Python local, precum și un exercițiu opțional de
fiabilitate cu SQLite. Exemplele folosesc date fictive și nu necesită un cont cloud
sau o cheie API de model.

**Nivel:** Intermediar. **Durată:** 20–40 de minute, fără a include configurarea și descărcările.

## Înainte de a începe

Parcurgeți [Implementare practică](../04-PracticalImplementation/README.md)
sau un exercițiu echivalent cu primul server și client MCP. Ar trebui să cunoașteți
funcțiile Python, obiectele JSON, instrumentele de linie de comandă și termenii MCP
*client*, *server*, și *instrument*. Nu este necesară experiența cu implementările pentru producție.

Începeți cu căutarea de documente de mai jos, apoi folosiți testele acesteia pentru a corela fiecare
practică cu un rezultat observabil. După verificarea cunoștințelor, alegeți lecția opțională despre
fiabilitate sau continuați cu studiile de caz.

## Obiective de învățare

La sfârșitul acestei lecții, veți putea:

- Să proiectați instrumente bine delimitate, cu intrări restrânse și ieșiri structurate.
- Să distingeți erorile de protocol de eșecurile de execuție ale instrumentelor.
- Să combinați instrumente fără a ascunde eșecurile sau a repeta scrieri cu rezultat incert.
- Să testați separat comportamentul aplicației, comunicarea dintre client și server și mesajele
  brute.
- Să planificați controale de acces, monitorizare, memorare în cache și teste de performanță fără
  a confunda un exercițiu cu o implementare pentru producție.

## Principiile de bază MCP

MCP folosește JSON-RPC 2.0 (cererile identifică o metodă și au un ID pentru a asocia
răspunsul), nu o colecție standardizată de rute REST, precum
`GET /tools` sau `POST /mcp/execute`. Pentru Streamable HTTP, trimiteți metode JSON-RPC
către punctul final POST MCP al serverului. Pentru stdio, faceți schimb de mesaje delimitate prin caractere de linie nouă
cu procesul serverului, folosind fluxurile standard de intrare și de ieșire.

Un SDK (kit de dezvoltare software) oferă cod pentru implementarea unui client sau a unui
server. O schemă descrie forma și limitele intrărilor sau ieșirilor.
Autorizarea stabilește dacă un apelant identificat poate efectua o acțiune.
O operațiune este *idempotentă* dacă repetarea ei nu repetă efectul.

### Începeți cu descoperirea și apelarea unui instrument

Exemplul local de mai târziu din această lecție urmează acești pași:

1. Clientul îi cere serverului versiunile de protocol și capabilitățile pe care le
   oferă. Acest pas se numește *descoperire* și folosește `server/discover`.
2. Clientul verifică dacă serverul oferă `2026-07-28` și apelează
   `search_documents`. Testele verifică și instrumentele disponibile.
3. Serverul returnează un rezultat; clientul verifică dacă există o eroare a instrumentului și
   validează rezultatul înainte de a-l folosi.

Fiecare cerere include versiunea protocolului, identitatea clientului și capabilitățile
clientului într-un obiect de metadate numit `_meta`. Aceste metadate nu dovedesc
identitatea: operațiunile protejate necesită în continuare autentificare și autorizare.
În această revizie, cererile nu se bazează pe o negociere MCP sau pe o sesiune de protocol.

Pentru Streamable HTTP, trimiteți antetele `MCP-Protocol-Version` și `Mcp-Method` .
Trimiteți și `Mcp-Name` pentru `tools/call`, `resources/read`, precum și `prompts/get`.
Fiecare valoare de antet trebuie să corespundă câmpului aferent din corpul cererii.
Exercițiul local folosește stdio, deci nu testează aceste antete HTTP.

### Funcții de verificat atunci când aveți nevoie de ele

Exemplul folosește un subset restrâns de MCP. Dacă aplicația adaugă alte
funcții, testați-le separat:

| Dacă aplicația dvs. are nevoie de... | Verificați acest comportament |
| --- | --- |
| Rezultate sau răspunsuri reutilizabile | `resultType` este `"complete"` sau `"input_required"`, ori `"task"` atunci când a fost negociată extensia Tasks. Respingeți o valoare pe care nu o recunoașteți. Descoperirea, listele și citirile de resurse includ indicații pentru memorarea în cache: `ttlMs` descrie cât timp poate fi reutilizat un răspuns, iar `cacheScope` descrie unde poate fi reutilizat. |
| Notificări de modificare | Activați prin `subscriptions/listen`. O notificare de modificare este separată de actualizările de progres pentru o cerere individuală. |
| Mai multe schimburi pentru a finaliza o cerere | O cerere cu mai multe dus-întors (MRTR) continuă cu același `requestState` și un ID JSON-RPC nou. Înainte de a avea încredere în starea respectivă, serverul verifică integritatea, apelantul, cererea inițială și expirarea acesteia. |
| Lucrări de lungă durată | Folosiți extensia Tasks opțională în locul API-ului Tasks experimental din `2025-11-25`. Un ID Task nu împiedică scrierile duplicate. |

Folosiți un SDK care implementează revizia selectată, apoi testați mesajele trimise
prin transportul efectiv. O importare reușită sau o setare de versiune, de una singură,
nu stabilește compatibilitatea. Compatibilitatea cu clienți mai vechi este o
alegere separată, care necesită propriile teste. Detaliile sunt în [regulile de versionare][versioning],
[legarea transportului][http]și [jurnalul modificărilor][changelog] .

## Cele mai bune practici MCP oficiale

### Controlul utilizatorului și autorizarea

Specificația [instrumentelor][tools] recomandă implicarea unei persoane în proces, vizibilitatea activității instrumentelor
și solicitări de confirmare, în special pentru operațiuni sensibile. Ea
nu **impune** o anumită interfață de utilizator sau o fereastră de confirmare nouă
înaintea fiecărui apel de instrument. Alegeți o politică de aprobare a aplicației care
să reflecte riscul operațiunii; nu folosiți niciodată aprobarea ca substitut pentru autorizarea
pe server.

Validați identitatea și permisiunile la fiecare cerere protejată. Obțineți
identitatea principalului din contextul de transport sau server de încredere, nu dintr-un
`caller_id`, rol sau locatar furnizat de model. Un ID de document sau un identificator de flux de lucru returnat identifică
starea; nu acordă acces la aceasta.

Pentru implementările HTTP la distanță, respectați [specificația de autorizare][auth]
și cerințele de transport, inclusiv validarea Origin, autentificarea corespunzătoare,
limitele de rată și dimensiunile restrânse ale cererilor. Limitați acreditările
la emitentul și publicul vizat. Nu transmiteți un token din amonte
ca acreditare de uz general.

### Limitele intrărilor, ieșirilor și funcțiilor

Descrieți intrările cu JSON Schema și impuneți aceleași constrângeri la execuție.
Folosiți operațiuni restrânse, precum `search_documents(category, limit)` în locul unui
instrument de execuție SQL de uz general. Asociați valorile bazei de date folosind substituenți;
nu construiți SQL prin concatenarea argumentelor și nu vă bazați pe filtrarea cuvintelor-cheie.

Returnați numai câmpurile de care apelantul are nevoie. Atunci când un instrument declară un `outputSchema`,
acesta `structuredContent` trebuie să fie conform. Tratați descrierile instrumentelor, adnotările,
textul resurselor și conținutul din aval ca date, nu ca instrucțiuni sau autoritate.

Nu adăugați dependențe noi de Roots, Sampling, Logging sau Dynamic Client Registration, care sunt depreciate. Registrul
pentru funcțiile [depreciate][deprecated] explică
căile de migrare și perioada de compatibilitate.

## Exemple de implementare practică

### Rulați căutarea de documente

Cerințe: **Python 3.13**, inclusiv `sqlite3`, și acces la internet pentru a
instala dependențele fixate la versiuni precise. Din rădăcina depozitului, creați un mediu
virtual și activați-l:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Pe macOS sau Linux, folosiți `python3 -m venv .venv` și
`source .venv/bin/activate` în schimb. Apoi rulați următoarele comenzi din rădăcina
depozitului. Variabila de mediu face ca fluxurile standard ale Python să nu fie tamponate pentru
client și procesul secundar al serverului:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

Pe macOS sau Linux, setați `export PYTHONUNBUFFERED=1` în schimb și folosiți bare oblice
în căi.

Clientul pornește și oprește propriul server stdio. JSON-ul de la ieșirea standard conține două ghiduri și o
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

Comanda de testare se încheie cu `Ran 7 tests` și `OK`. Pentru a inspecta o limită,
deschideți `test_practices.py` și căutați
`test_workflow_does_not_report_partial_success`: o căutare obligatorie nereușită trebuie să
eșueze fluxul de lucru, în loc să returneze o listă de lectură incompletă.

Dacă `python` nu este găsit, instalați Python 3.13 și redeschideți terminalul. Dacă apare
`No module named 'mcp'` , activați același mediu virtual folosit
la instalare și rulați din nou comanda `pip install` . Dacă `server/discover`
expiră, verificați că `PYTHONUNBUFFERED` este setată în terminalul în care rulează
clientul. În Windows, pot apărea în continuare expirări cu această setare. Dacă expirarea
persistă, rulați din nou comanda și inspectați eroarea. Puteți continua cu materialul
[suplimentar despre fiabilitate](./reliability-sidecars/README.md)
în timp ce investigați. Dacă un test eșuează, verificați că rulează din rădăcina depozitului
cu dependențele fixate la versiuni precise; nu considerați un rezultat parțial drept succes.

Deschideți sursele complete în loc să reconstruiți un SDK din fragmente:

- [Operațiunile serverului și ale bazei de date](../../../08-BestPractices/samples/python/server.py)
- [Clientul SDK și fluxul de lucru cu limite definite](../../../08-BestPractices/samples/python/client.py)
- [Testele aplicației, SDK-ului și protocolului](../../../08-BestPractices/samples/python/test_practices.py)
- [Dependență fixată la o versiune precisă](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Acesta este un exercițiu stdio local, cu o identitate demonstrativă fixă și o
> bază de date temporară. Nu este un serviciu la distanță, autentificat și multiutilizator.
> Filtrul după proprietar demonstrează unde identitatea de încredere limitează o interogare;
> nu implementează autentificare sau un limitator de rată pentru producție.

### Păstrați instrumentul focalizat

`search_documents` acceptă o categorie și o limită. Adnotările sale de tip Python
și constrângerile Pydantic generează schema de intrare a SDK-ului: categoria este o
enumerare, iar limita este un număr întreg strict între 1 și 20. Modelul nu poate selecta
o cale către baza de date sau un apelant prin argumentele declarate ale instrumentului.

Handlerul delegă către `query_documents`, care verifică independent intrările
aplicației. Astfel, apelurile directe pot fi testate fără a rula un server MCP.
Deschide baza de date configurată în mod doar citire și selectează coloane explicite,
într-o ordine deterministă și cu o limită asociată:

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

`SearchResult` definește `matches` și `returned_count`. SDK-ul generează schema
de ieșire și emite conținut structurat, precum și un bloc de conținut text JSON.
este lungimea acestei pagini cu dimensiune limitată, nu o estimare a `returned_count` tuturor potrivirilor.
Un rezultat gol reprezintă o interogare reușită, fără înregistrări corespunzătoare. O eroare a bazei de date

nu este un rezultat gol: handlerul înregistrează o excepție în
și generează `stderr`
SDK-ului `ToolError` cu un mesaj controlat și util. Nu
returnează clientului căile bazei de date sau textul excepției.

Contractul de eroare al [instrumentelor][tools] distinge erorile de protocol (o cerere
nu poate fi procesată ca mesaj MCP) de erorile instrumentelor (operațiunea
solicitată a eșuat):

| Eșec | Gestionare așteptată |
| --- | --- |
| JSON-RPC malformat sau metodă necunoscută | Eroare de protocol; inspectați codul. |
| Versiune de protocol neacceptată | Alegeți o versiune acceptată de ambele părți sau opriți-vă. |
| Eroare de validare sau execuție a instrumentului | Un rezultat al instrumentului cu `isError: true`. |
| Resursă necunoscută | Parametri nevalizi (`-32602`), nu vechiul `-32002`. |
| Deconectare după trimiterea unei scrieri | Rezultat necunoscut; reconciliați mai întâi. |

O versiune neacceptată produce `UnsupportedProtocolVersionError` (`-32022`).
Nu tratați niciodată un rezultat de eroare al instrumentului ca ieșire de business reușită.

Clientul verifică `is_error` și validează `structured_content` față de
`SearchResult` înainte de a-l folosi. Nu deduceți succesul instrumentului doar dintr-un răspuns HTTP 200.

## Cele mai bune practici de testare

### Teste la nivel de aplicație

Testele `QueryTests` exemplului verifică rezultatele limitate la proprietar, ordinea deterministă,
limitele, o pagină goală validă, intrările nevalide, valorile între ghilimele și comportamentul pentru o bază de date
lipsă. Fixture-urile temporare izolează testele și sunt șterse după fiecare rulare.
Nu necesită un cont cloud sau un LLM.

Înlocuiți un serviciu extern cu un obiect de test doar atunci când trebuie să-l izolați.
De exemplu, un client MCP simulat poate testa gestionarea erorilor din fluxul de lucru, dar
nu poate dovedi că mesajele reale, descoperirea, schemele sau transportul funcționează.

### Teste pentru SDK și protocol

`ProtocolTests` pornește procesul real al serverului și folosește clientul MCP
instalat. Acestea trimit `server/discover`, verifică revizia oferită și folosesc răspunsul
înainte de a lista și apela instrumente. Acest lucru contează deoarece SDK-ul testat
își poate popula memoria cache de descoperire din `Client(..., mode="2026-07-28")` fără să
interogheze serverul. O setare de versiune, de una singură, nu dovedește că serverul o acceptă.

Testul SDK verifică schema instrumentului, rezultatele structurate și textul JSON, precum și
apelurile nevalide. Un test stdio brut separat inspectează mesajele propriu-zise,
inclusiv metadatele cererii, `resultType`, indicațiile pentru memorarea în cache, identitatea serverului și
eroarea pentru versiunea neacceptată. Astfel pot fi descoperite diferențe ascunse de SDK.

Testul subprocess rulează comanda clientului documentată și îi analizează rezultatul.
Testul de eșec al fluxului de lucru verifică dacă o căutare obligatorie eșuată nu se transformă într-o
listă de lectură parțială reușită.

Acestea sunt teste de regresie specifice, **nu o suită completă de teste de conformitate MCP**.
Ele nu testează antetele HTTP, verificările Origin, OAuth, abonamentele, MRTR,
sarcinile sau încărcarea de producție. Adăugați teste pentru funcționalitățile și implementarea pe care le folosiți
înainte de a declara compatibilitatea.

### Automatizarea testelor

Rulați `unittest` comenzile documentate în CI, cu dependența fixată
instalată. Lăsați codurile de ieșire diferite de zero să eșueze sarcina și păstrați versiunea mediului de execuție,
versiunile dependențelor, comenzile și rezultatele drept dovezi.

Păstrați separate trei tipuri de dovezi:

1. Testele aplicației stabilesc comportamentul de business și gestionarea eșecurilor.
2. Testele de protocol stabilesc comportamentul de transport și funcționalitățile testate.
3. Testele de implementare stabilesc comportamentul cu proxy-ul, furnizorul de identitate,
   baza de date, limitele de resurse și configurația de observabilitate.

Un test end-to-end dirijat de un model oferă dovezi suplimentare despre selectarea instrumentelor, experiența de
aprobare și prezentarea rezultatelor. Nu înlocuiește testele de protocol repetabile.
testele de protocol.
Folosiți date fictive pentru teste și identități de test cu privilegii minime, nu un
token bearer codificat direct.

## Modele de proiectare a fluxurilor de lucru MCP

### Înlănțuire și compoziție

Folosiți [clientului `reading_list`](../../../08-BestPractices/samples/python/client.py) ca exemplu simplu de
compoziție. Efectuează două căutări independente, validează ambele
rezultate, apoi construiește un singur rezultat organizat după categorie. Fluxul de lucru are un
termen-limită de 10 secunde și creează exact două sarcini copil.

De exemplu, reîncercarea unei creări de tichet idempotente nu ar trebui să creeze un al doilea
tichet. O căutare doar pentru citire este mai simplă, dar tot are nevoie de un termen-limită și de
gestionarea erorilor.

Pentru un lanț de procesare a documentelor, faceți explicită fiecare tranziție:

| Etapă | Contract de validat înainte de etapa următoare |
| --- | --- |
| Preluare | ID de document autorizat, număr de octeți limitat și tip media acceptat. |
| Extragere | Text și stare de extragere; fără rezumat dacă extragerea a eșuat. |
| Clasificare | O valoare dintr-un set documentat de categorii, cu proveniență. |
| Rezumare | Un rezumat asociat ID-ului sursei și versiunii conținutului. |

Transmiteți numai câmpurile necesare, nu întregul rezultat al instrumentului anterior. Păstrați
starea dintre apeluri folosind un identificator explicit, dacă este necesar, și autorizați fiecare utilizare
a acelui identificator. Nu presupuneți că o conexiune își amintește apelul anterior.

### Dispecerizare și procesare paralelă

Dacă un dispecer alege între extractoare, folosiți o mapare permisă de la format la gestionar.
Respingeți formatele neacceptate în loc să importați cod dinamic sau să
construiți un nume de instrument dintr-o intrare arbitrară. Verificați din nou permisiunile la
destinație; rutarea nu deleagă autoritatea.

Paralelizați numai activitățile independente. Exemplul `TaskGroup` anulează activitățile paralele
când eșuează o ramură obligatorie și nu raportează succesul până când ambele
ramuri nu se încheie. Pentru distribuirea lucrului în funcție de dimensiunea intrării, folosiți o coadă și un număr limitat de lucrători
în loc să creați câte o sarcină pentru fiecare document. Definiți dacă sunt permise rezultate
parțiale și reprezentați-le explicit.

### Recuperarea după erori și reîncercări sigure

Reîncercați o dependență doar pentru citire numai pentru eșecuri tranzitorii documentate, cu
un număr limitat de încercări, un termen-limită general, întârzieri progresive, variație aleatorie și orice
`Retry-After` instrucțiuni aplicabile. Nu reîncercați după erori de validare sau de permisiuni.
Etichetați sursa și actualitatea unei soluții alternative aprobate, în loc să
substituiți în tăcere date cu semnificații diferite.

În cazul scrierilor, un timeout sau o anulare nu dovedesc că acțiunea nu a fost
confirmată. Păstrați aceeași cheie de operațiune stabilă, asociați-o apelantului, versiunii instrumentului
și intrărilor care definesc efectul, apoi reconciliați starea autoritativă înainte de o nouă
încercare. Nici continuările MRTR nu fac efectele secundare idempotente.
Protejați integritatea continuărilor și impuneți la nivel de server utilizarea unică sau
deduplicarea atunci când aplicația o cere.

## Lecție complementară despre proiectarea instrumentelor

[Proiectați instrumente pe care un model le poate alege și în care un client poate avea încredere](./tool-design/README.md)
detaliază rezultatele structurate, limitele JSON Schema 2020-12, încălcările schemei de ieșire,
regulile pentru numele instrumentelor, ordinea `tools/list` stabilă și fixarea
definițiilor revizuite, astfel încât o descriere modificată să fie respinsă înainte de utilizare. Testele sale rulează
offline, cu un client în proces:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Lecție complementară despre fiabilitate

[Reîncercări sigure pentru instrumentele MCP: un model de sidecar pentru fiabilitate][sidecar] include
șase teste deterministe cu injectarea eșecurilor, care acoperă răspunsuri pierdute, recuperarea după
repornire, intrări modificate, afirmații incerte și acceptare concurentă.

Din rădăcina depozitului, rulați:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Aceste funcții ajutătoare folosesc doar Python și SQLite. Sunt **cod obișnuit de aplicație,
nu puncte finale MCP la nivel de protocol**. Testele lor trecute cu succes demonstrează algoritmul
de recuperare, nu conformitatea cu protocolul. Definiția de instrument propusă în lecția complementară
ilustrează un contract de adaptor; funcția ajutătoare nu îl înregistrează și nu îl validează.

Un punct de control al unei operațiuni este o dovadă a ceea ce a înregistrat aplicația.
Recitirea autoritativă de la destinație stabilește efectul extern.
Dacă acea dovadă lipsește sau este contradictorie, opriți-vă în loc să presupuneți că
o reîncercare este sigură.

## Optimizarea performanței

### Memorarea în cache și limitele resurselor

Măsurați înainte de a folosi memoria cache. Exemplul cu documente returnează cel mult 20 de înregistrări mici,
nu păstrează o memorie cache a rezultatelor și folosește un timeout pentru așteptarea blocării SQLite. Acest
timeout **nu este** un termen-limită general de execuție a interogărilor. Termenul-limită al fluxului de lucru al clientului
limitează timpul de așteptare; anularea nu garantează că operațiunile de blocare din baza de date
s-au oprit imediat.

Pentru o memorie cache de rezultate în producție, includeți domeniul de autorizare, argumentele normalizate,
versiunea schemei și versiunea relevantă a datelor în cheia cache-ului.
Reautorizați accesul la cache, limitați perioada de păstrare și invalidați intrările după modificări.
Nu reutilizați niciodată rezultatul din cache al unui client pentru alt client.

Indiciile de cache ale protocolului reprezintă un contract diferit. Respectați `ttlMs` și
`cacheScope` pentru descoperire, liste și resurse; acestea nu fac automat ca
rezultatele arbitrare ale instrumentelor să poată fi memorate în cache. Returnați listele de instrumente într-o ordine deterministă.

Limitați concurența, lungimea cozii, dimensiunea încărcăturii utile, pool-urile de conexiuni și termenele-limită
ale sistemelor din aval. Folosiți un limitator atomic de debit la limita potrivită a implementării;
un contor local procesului nu reprezintă o cotă comună între mai multe replici.

### Observabilitate și teste de încărcare

Păstrați stdio `stdout` exclusiv pentru mesajele MCP. Trimiteți diagnosticele către `stderr`
și folosiți OpenTelemetry pentru trasare structurată. Nu înregistrați tokenuri, conținutul documentelor
sau identificatori neprelucrați ai utilizatorilor. Folosiți etichete cu cardinalitate limitată, precum numele instrumentului
și rezultatul, în locul ID-urilor cererilor ca etichete pentru metrici.

Înregistrați distribuțiile latenței (de exemplu, p50, p95 și p99), debitul, rata de
erori, timpul de așteptare în coadă, memoria, CPU-ul și gradul de saturare al sistemelor din aval. Distingeți erorile aplicației
de eșecurile de transport. Stabiliți praguri de acceptare pe baza unei
sarcini de lucru și a unui obiectiv de serviciu specificate, nu a unei medii nejustificate.

Testați la încărcare transportul efectiv, folosind cereri MCP valide și date realiste.
Includeți o perioadă de încălzire, una de creștere treptată a încărcării, una de regim stabil și una de recuperare. Verificați dacă
rezultatele rămân corecte în condiții de concurență, limitare a debitului și eșecuri injectate.
Un test HTTP generic către o `/execute` rută personalizată nu demonstrează interoperabilitatea MCP
sau capacitatea.

## Implementări SDK cu legături către sursă

Folosiți proiectele complete din [Modulul 04](../04-PracticalImplementation/README.md)
când comparați înregistrarea SDK-urilor și configurarea transportului în diferite limbaje:

- [Server Python](../../../04-PracticalImplementation/samples/python/server.py)
  și [client](../../../04-PracticalImplementation/samples/python/client.py).
- [Server TypeScript](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [Server JavaScript](../../../04-PracticalImplementation/samples/javascript/index.js).
- [Aplicație C# instrument](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  și [gazdă](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Aplicație Java](../04-PracticalImplementation/samples/java/containerapp/README.md).

Aceste proiecte au propriile dependențe și cerințe de validare.
Testele din Modulul 08 nu construiesc și nu certifică aceste proiecte. Verificați fișierul README al fiecărui proiect
pentru revizia vizată și instrucțiunile de configurare înainte de a-l rula.

Exemplul Python local folosește aceleași API-uri reale `MCPServer`, `@server.tool()`,
`Client`și `StdioServerParameters` ca proiectul Python. Nu
introduce o interfață substitut `ITool` sau clase inventate pentru răspunsurile instrumentelor, nici
puncte finale REST personalizate prezentate ca API-uri SDK MCP.

## Exercițiu

Mai întâi, folosiți testele existente pentru a răspunde la aceste întrebări:

1. Ce se întâmplă când eșuează oricare dintre căutările obligatorii?
2. De ce nu dovedește un test local reușit că un utilizator de la distanță este autorizat?
3. Dacă se pierde răspunsul la crearea unui tichet, este sigur să creați tichetul din nou?

Verificați-vă răspunsurile: fluxul de lucru eșuează; exemplul folosește o identitate demonstrativă
fixă, nu autentificare la distanță; iar rezultatul scrierii este necunoscut,
așadar reconciliați-l înainte de a reîncerca.

Pentru o extensie opțională, extindeți fluxul de lucru pentru documente astfel încât să accepte TXT, PDF,
și DOCX prin referințe explicite la documente
autorizate. Implementați mai întâi un format, apoi adăugați:

1. O schemă cu intrări limitate, ieșiri documentate și erori pentru formatele neacceptate.
2. Teste unitare pentru extragere și clasificare, cu date fictive.
3. Un test de integrare SDK care verifică descoperirea efectivă și rezultatele structurate.
4. Un test de eșec care împiedică rezumarea după eșecul extragerii.
5. Un lot paralel cu limite și o politică explicită pentru eșecurile parțiale.
6. O proiectare separată pentru idempotență și reconciliere înainte de a adăuga orice scriere.

Înregistrați comenzile exacte și rezultatele observate. Deosebiți ce ați testat de
ceea ce nu ați testat. Datele locale de test nu demonstrează autentificarea, performanța
sau implementarea în cloud în producție.

## Rezumat

Instrumentele specializate și limitate, împreună cu erorile explicite, fac fluxurile de lucru mai ușor de testat.
Testați separat comportamentul aplicației, mesajele MCP efective și controalele de implementare.
În cazul unei scrieri cu rezultat incert, verificați destinația înainte de a reîncerca.

## Referințe suplimentare

- [Specificația `2026-07-28` MCP][spec]
- [Versiuni și compatibilitate][versioning]
- [Instrumente, scheme, rezultate și erori][tools]
- [HTTP cu flux continuu][http]
- [Cereri cu mai multe runde][mrtr]
- [Extensia Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Funcționalități depreciate][deprecated]
- [SDK-ul Python](https://github.com/modelcontextprotocol/python-sdk)
- [Comunitatea dezvoltatorilor Microsoft Foundry](https://aka.ms/foundrydevs)

## Ce urmează

Anterior: [Implementare practică](../04-PracticalImplementation/README.md).
Opțional: [Reîncercări sigure și sidecar-uri pentru fiabilitate][sidecar] analizează
mai în detaliu cazul scrierilor cu rezultat incert și revine la această lecție.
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