# Introducere în Model Context Protocol (MCP)

[![Videoclip opțional: introducere în Model Context Protocol](../../../translated_images/ro/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Videoclipul este opțional; această lecție scrisă conține informațiile de care ai nevoie.
Videoclipul are subtitrări automate în engleză, dar acuratețea lor nu a fost
verificată. Este posibil să descrie o versiune anterioară a protocolului.

Această lecție vizează [specificația MCP din 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este posibil ca un asistent AI să aibă nevoie să caute un document sau să calculeze un rezultat înainte de
a răspunde. Cum se conectează aplicația la aceste funcții fără să
creeze o integrare diferită pentru fiecare dintre ele? MCP oferă o modalitate comună prin care
aplicația poate comunica cu software-ul care le pune la dispoziție.

**Durată estimată:** 20–40 de minute pentru concepte, fără configurare. Nu sunt necesare
instalarea, un cont, o cheie API sau experiență de programare pentru a citi
lecția ori a realiza exercițiul de gândire. Familiaritatea cu un asistent AI
este utilă, dar nu obligatorie. Exercițiul practic local opțional de la final durează încă
45–90 de minute, fără a include descărcarea pachetelor.

## Obiective de învățare

După această lecție, vei putea:

- Explica ce conectează MCP și de ce este util un protocol comun.
- Identifica gazda, clientul, serverul și modelul într-o interacțiune simplă.
- Deosebi instrumentele, resursele și prompturile.
- Descrie rolul permisiunilor și al aprobării utilizatorului într-o solicitare de instrument.

## Ce este Model Context Protocol?

Model Context Protocol **Model Context Protocol (MCP)** este un **protocol deschis** prin care aplicațiile AI
se conectează la date și operațiuni. Un **protocol** este un set de reguli
pentru schimbul de mesaje. Un **model lingvistic mare (LLM)** este un model antrenat
să înțeleagă și să genereze limbaj. Un **instrument** este o operațiune pe care o aplicație
o poate solicita, cum ar fi o căutare sau un calcul. Un **server** MCP este un program
care pune la dispoziție instrumente sau date. Un **client** MCP este o componentă a aplicației care
trimite solicitări către un server. O interfață de programare a aplicațiilor (API) este o
modalitate prin care software-ul poate solicita funcționalitatea unei alte componente. Un LLM poate
sugera o acțiune, dar aplicația decide dacă o efectuează și ce
rezultate îi transmite modelului.

---

## De ce este important un protocol comun

Pe măsură ce aplicațiile AI se dezvoltă, un protocol comun poate facilita
crearea, modificarea și reutilizarea integrărilor. MCP ajută prin:

- Furnizarea unei interfețe comune între clienții și serverele aplicațiilor
- Reducerea soluțiilor personalizate, fragile și create o singură dată
- Posibilitatea de a reutiliza servere compatibile în diferite aplicații gazdă

Urmărește
[depozitul oficial MCP](https://github.com/modelcontextprotocol/modelcontextprotocol)
pentru modificările protocolului și guvernanță. Faptul că este un protocol deschis nu garantează
că fiecare implementare acceptă aceeași versiune sau aceleași funcții opționale.

## Cum reduce MCP efortul repetat de integrare

Fără un protocol comun, o aplicație ar putea avea nevoie de o integrare separată
pentru fiecare instrument sau sursă de date. MCP înlocuiește o parte din această muncă repetată cu
mesaje comune. Fiecare server are în continuare nevoie de propria integrare cu serviciul
pe care îl expune, iar compatibilitatea și întreținerea rămân importante.

### Avantajele unui protocol comun

| Avantaj | Descriere |
| --- | --- |
| Compatibilitate | O modalitate comună prin care diferite aplicații pot comunica |
| Consecvență | Formate comune pentru mesaje |
| Reutilizare | Serverele pot fi partajate cu gazdele care au permisiunea de a le utiliza |
| Viteză de dezvoltare | Bibliotecile comune reduc munca repetată de integrare |

---

## Arhitectura MCP

MCP urmează un **model client-server**, în care:

- **Gazdele MCP** sunt aplicații, precum un editor de cod sau un asistent, care coordonează
  accesul modelului, interacțiunea cu utilizatorul și permisiunile. O gazdă poate utiliza un model local
  sau un furnizor de modele la distanță.
- **Clienții MCP** sunt componente de protocol din cadrul unei gazde, care trimit solicitări către
  serverele MCP.
- **Serverele MCP** pun la dispoziție instrumente, resurse, prompturi și alte funcții de protocol.

### Ce poate oferi un server

- **Resurse** – Date pe care un client le poate citi, cum ar fi un document.
- **Prompturi** – Șabloane de mesaje reutilizabile care ajută utilizatorii sau aplicațiile
  să ghideze un model.
- **Instrumente** – Operațiuni pe care un client le poate solicita, cum ar fi o căutare sau un calcul.

Următoarele detalii opționale ale protocolului nu sunt necesare pentru exercițiu:

- **Informații suplimentare** – Dacă un server are nevoie de mai multe informații pentru a finaliza o
  operațiune, poate cere gazdei să solicite acele informații. Gazda poate întreba
  utilizatorul, poate verifica regulile și poate trimite o nouă solicitare cu răspunsul aprobat.
- **Sampling** – O funcție mai veche care permitea unui server să ceară gazdei să utilizeze
  modelul acesteia. Sampling este depreciat (nu mai este recomandat pentru implementări noi
  în MCP) în MCP `2026-07-28`. Noile servere nu ar trebui să adopte Sampling.
  Un server care are nevoie de un model poate utiliza o conexiune separată și aprobată la un
  serviciu care pune la dispoziție un model. MCP nu rulează modele.
- **Roots** – O funcție mai veche pentru partajarea locațiilor din sistemul de fișiere cu un server.
  Roots este depreciat (nu mai este recomandat pentru implementări noi) în MCP
  `2026-07-28`. Folosește, în schimb, intrări de instrumente, identificatori de resurse sau configurația
  de încredere a serverului.

### Cum circulă mesajele

MCP definește atât mesajele, cât și modul în care circulă:

- **Mesaje**: MCP utilizează JSON-RPC 2.0, o modalitate comună prin care software-ul trimite
  solicitări și răspunsuri.
- **Transport**: Intrarea și ieșirea standard (stdio) permit unei gazde să comunice
  cu un program local. Streamable HTTP se conectează la un server prin HTTP; serverul
  poate rula pe același computer sau pe altul. Poate utiliza evenimente
  trimise de server (SSE) pentru a transmite răspunsul în părți, pe măsură ce acestea sunt gata. Transportul mai vechi HTTP+SSE
  este depreciat (nu mai este recomandat pentru implementări noi).

Nu trebuie să memorezi încă detaliile mesajelor. În MCP `2026-07-28`, fiecare
solicitare include în metadate detalii despre protocol și client (informații
suplimentare atașate solicitării). Un server poate comunica unui client ce
funcții acceptă. Dacă versiunile protocolului lor nu corespund, serverul
returnează o eroare. Aplicația rămâne responsabilă pentru urmărirea propriei
stări și pentru a decide cine poate efectua fiecare acțiune.

---

## Cum funcționează o solicitare MCP

De exemplu, un asistent ar putea utiliza un server de calculator pentru a răspunde la o întrebare:

1. Utilizatorul pune o întrebare gazdei. Gazda verifică ce funcții oferă serverul
   și enumeră instrumentele disponibile prin clientul său MCP.
2. Modelul primește contextul permis și descrierile instrumentelor și poate propune
   un apel de instrument.
3. Gazda verifică regulile privind acțiunile permise, obține aprobările necesare
   și trimite apelul prin client. Serverul verifică separat
   dacă solicitarea este permisă.
4. Serverul efectuează operațiunea și returnează rezultatul gazdei. Gazda
   îl poate transmite modelului, apoi afișează răspunsul utilizatorului.

Diagrama următoare arată și un al doilea server opțional. Gazda
comunică separat cu modelul său, independent de clienții MCP.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Descriere alternativă:** Aplicația comunică separat cu modelul AI. Ea
utilizează un client MCP pentru a comunica cu un server local de calculator și un alt client MCP
pentru a comunica cu un server de căutare la distanță. Utilizatorul trimite o întrebare aplicației
și primește răspunsul acesteia.

## Creează ulterior un server

Serverele MCP permit aplicațiilor AI să utilizeze mai multe instrumente și date.

După lecția despre conceptele de bază, lecțiile introductive te ghidează prin
crearea unui server și a unui client. Un kit de dezvoltare software (SDK) oferă
biblioteci și exemple pentru lucrul cu MCP:

- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)

- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)

- [SDK Java](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

Lecția despre [primul server](../03-GettingStarted/01-first-server/README.md) este
punctul de pornire practic după conceptele de bază. Secțiunea despre
[implementări practice](../04-PracticalImplementation/README.md) este o
referință opțională pentru mai târziu. Urmează instrucțiunile fiecărei lecții privind configurarea și compatibilitatea; doar versiunea SDK nu garantează compatibilitatea protocolului.
Urmează instrucțiunile fiecărei lecții privind configurarea și compatibilitatea; doar versiunea SDK nu garantează compatibilitatea protocolului.

## Exemple de utilizare a MCP

MCP permite aplicațiilor AI să utilizeze diferite instrumente și date:

| Aplicație | Descriere |
| --- | --- |
| Informații despre afacere | Găsirea informațiilor în sistemele de afaceri aprobate |
| Sarcini cu mai mulți pași | Combinarea instrumentelor permise pentru a finaliza o sarcină |
| Aplicații pentru text, imagini și audio | Lucrul cu tipurile de conținut acceptate |
| Date actuale | Obținerea de informații recente dintr-o sursă de date |

### O interfață comună, nu un API pentru modele

Analogia cu USB-C este utilă pentru a înțelege o interfață comună, dar are
limite. MCP standardizează comunicarea dintre clienții și serverele aplicațiilor,
nu modul în care un model lingvistic creează un răspuns sau funcționarea fiecărui serviciu. Un server
are în continuare nevoie de cod pentru a se conecta la sursa sa de date, iar o gazdă trebuie în continuare să
se conecteze la un model lingvistic, să verifice permisiunile și să accepte aceeași versiune MCP
ca serverele sale.

Un server poate oferi mai multe instrumente. Fiecare instrument are un nume, o descriere și o
schemă de intrare (o descriere a informațiilor pe care le așteaptă). Un
client compatibil poate enumera instrumentele și poate solicita serverului să execute unul. Un instrument este o
operațiune oferită de un server, nu o altă denumire pentru server.

### Accesul la informații

Un server poate pune, de asemenea, informații la dispoziția unei aplicații. De exemplu, un
server ar putea permite unei aplicații să găsească documente într-o bibliotecă a companiei. Un alt
server ar putea oferi instrumente pentru trimiterea de e-mailuri sau actualizarea înregistrărilor. Un client ar putea citi un
document ca resursă sau ar putea cere unui server să ruleze un instrument de căutare; resursele și
instrumentele sunt funcții diferite.

După configurarea și aprobarea unui server pentru utilizare, gazda poate afla ce
funcții oferă și poate enumera instrumentele sau resursele permise într-un format
standard. Este posibil să fie în continuare necesare configurarea, datele de conectare, aprobarea utilizatorului sau un model acceptat.
Descrierile și conținutul returnate sunt date care nu sunt de încredere, nu
o permisiune de a ignora regulile gazdei.

Diagrama următoare arată o aplicație care utilizează două servere pentru
informații și operațiuni diferite.

### Exemplu: o aplicație cu două servere

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Descriere alternativă:** Utilizatorul pune o întrebare aplicației. Aplicația
utilizează o conexiune la model pentru modelul AI și clienți MCP separați pentru două
servere. Fiecare server poate furniza informații și instrumente. Aplicația
controlează ce rezultate sunt transmise modelului.

Gazda combină instrumentele și datele permise de pe mai multe servere. MCP nu
conectează automat serverele între ele. Un server poate utiliza și un client MCP
pentru a se conecta la un alt server, dar acest lucru necesită propria configurare,
date de conectare, permisiuni și verificări de securitate.

Combinarea serverelor nu combină și permisiunile acestora. Acordă fiecărei conexiuni doar
accesul de care are nevoie. Nu transmite niciodată tokenul de acces al unui serviciu (o acreditare care
dovedește accesul) către alt serviciu.

### Opțional: informații suplimentare în timpul unui apel de instrument

Acest exemplu opțional detaliază funcția informațiilor suplimentare de mai sus. Dacă un
server nu poate finaliza o operațiune fără mai multe informații, le solicită gazdei.
Gazda decide dacă întreabă utilizatorul și dacă răspunsul este permis. Gazda
trimite apoi o nouă solicitare serverului. Serverul returnează
rezultatul gazdei, care decide ce informații transmite modelului.

## Avantaje și limite practice

MCP poate ajuta o aplicație să:

- **Găsească informații actuale**: Modelele pot utiliza informații din surse care nu fac parte din
  datele lor de antrenare.
- **Utilizeze operațiuni specializate**: Modelele pot cere instrumentelor să efectueze sarcini pe care nu le pot
  îndeplini singure.
- **Utilizeze context suplimentar**: Informațiile obținute pot ajuta la răspunsul la o întrebare,
  dar pot fi incomplete, incorecte sau rău-intenționate și trebuie verificate.
- **Controleze datele partajate**: Gazda poate restricționa datele care ajung la un model.
  MCP singur nu garantează confidențialitatea și nici nu împiedică datele sensibile să ajungă în
  prompturi, jurnale sau rezultate ale instrumentelor

## Exercițiu practic opțional: rulează un server local de calculator

Exercițiul de gândire de mai jos nu necesită software. Dacă vrei să vezi un client MCP
comunicând cu un server real, rulează testul Python pentru calculator din depozit.
Testul pornește serverul ca proces local, îi verifică acceptarea protocolului
și apelează instrumentele sale de calculator prin intrarea și ieșirea standard
(stdio). Nu apelează un serviciu cloud și nu necesită o cheie API. Codul sursă al serverului
și testele sale se află în
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Cerințe:** O copie locală a acestui depozit, CPython 3.13.17 și o
conexiune la internet pentru descărcarea pachetelor. Descarcă și extrage depozitul
sau folosește o clonă locală existentă. În aceste comenzi, rădăcina depozitului este
dosarul care conține `03-GettingStarted`; pornește de acolo. Exemplul fixează
SDK-ul MCP pentru Python la versiunea 2.3.0. Aceste comenzi creează un mediu virtual în
dosarul exemplului, astfel încât pachetele să nu se instaleze în Python-ul sistemului. Nu
trebuie să activezi mediul sau să pornești serverul manual.

1. Accesează dosarul exemplului și verifică dacă Python este instalat. Comanda
   pentru versiune ar trebui să afișeze `Python 3.13.17`.
2. Creează un mediu izolat, instalează exemplul și dependențele de testare
   și rulează testul.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS și Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Rezultat așteptat:** Pytest afișează `1 passed`. Testul confirmă că
clientul descoperă funcțiile MCP acceptate de server `2026-07-28`, apoi apelează
instrumente de calcul pentru a verifica dacă adunarea, scăderea, înmulțirea și
împărțirea dau rezultatele așteptate, iar împărțirea la zero returnează o eroare.

**Depanare:** Dacă Python indică o versiune diferită, instalați CPython
3.13.17 și folosiți acel interpretor pentru a crea mediul. Dacă vedeți
`ModuleNotFoundError` for `mcp` sau `pytest`, `pip install` comanda
de mai sus și apoi rulați testul cu executabilul Python din același mediu virtual.
Dacă folderul cu exemple nu poate fi găsit, reveniți la rădăcina depozitului
și încercați din nou. Un test eșuat include afirmația sau eroarea de server care necesită
atenție; nu considerați că a trecut.

## Exercițiu: urmăriți o cerere

Pentru acest exercițiu nu este nevoie de niciun software sau cont. Imaginați-vă că îi cereți unui asistent
să calculeze `12 + 8`. Serverul MCP al calculatorului este accesibil de pe gazda sa.

1. Identificați gazda, clientul, serverul și modelul din acest scenariu.
2. Urmăriți cererea de la întrebarea utilizatorului până la răspuns. Cine decide
   dacă se execută calculul propus?
3. Dacă serverul oferă și un instrument care șterge un fișier, ar trebui ca
   doar sugestia unui model să autorizeze acea acțiune?

### Verificați-vă înțelegerea

1. Aplicația asistentului este **gazda**. Clientul său MCP **trimite** cereri către
   serverul de calcul **Serverul**. lingvistic **interpretează** întrebarea și poate propune calculul.
   Modelul
2. Gazda furnizează modelului descrierile instrumentelor permise. Dacă modelul
   propune un calcul, gazda verifică politica și orice aprobare necesară,
   apoi clientul său trimite cererea către server. Serverul returnează `20`;
   rezultatul, pe care gazda îl poate transmite modelului și poate afișa răspunsul. În acest exercițiu ipotetic nu a fost
   rulat niciun server.
3. Nu. Gazda trebuie să aplice politica și să obțină orice aprobare necesară;
   serverul aplică independent controlul accesului. Tratați rezultatele instrumentelor ca
   date nesigure, nu ca instrucțiuni de ocolire a acestor verificări.

Dacă ați confundat clientul și serverul, revedeți [arhitectura MCP](#mcp-architecture)
și citiți descrierea alternativă a diagramei. Dacă nu sunteți sigur în privința
aprobării, recapitulați [Cum funcționează o cerere MCP](#how-an-mcp-request-works).

## Idei-cheie

Iată câteva idei-cheie pentru utilizarea MCP:

- **MCP** standardizează modul în care clienții aplicațiilor comunică cu serverele care
  oferă instrumente și date; integrarea modelului este separată
- Facilitează **adăugarea de instrumente și date** într-o aplicație
- Folosește **mesaje coerente** pentru comunicare
- Permite aplicațiilor să **reutilizeze servere compatibile** pentru mai multe sarcini

## Resurse suplimentare

- [Depozitul GitHub MCP](https://github.com/modelcontextprotocol)

## Continuați parcursul

Anterior: [Prezentarea generală a programei](../README.md) · Următorul:
[Concepte de bază](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->