# Introducere în Model Context Protocol (MCP)

[![Videoclip opțional: introducere în Model Context Protocol](../../../translated_images/ro/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Videoclipul este opțional; această lecție scrisă conține informațiile de care ai nevoie.
Videoclipul are subtitrări automate în engleză, dar acuratețea lor nu a fost
verificată. Este posibil să descrie o versiune anterioară a protocolului.

Această lecție se referă la [specificația MCP din 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este posibil ca un asistent AI să aibă nevoie să caute un document sau să calculeze un rezultat înainte de
a răspunde. Cum se conectează aplicația sa la aceste funcții fără să
creeze o integrare diferită pentru fiecare dintre ele? MCP oferă o modalitate comună prin care
aplicația poate comunica cu software-ul care le furnizează.

**Durată estimată:** 20–40 de minute pentru concepte, fără a include configurarea. Nu este
necesară instalarea, crearea unui cont, o cheie API sau experiența în programare pentru a citi
lecția ori a face exercițiul de reflecție. Familiarizarea cu un asistent AI
este utilă, dar nu obligatorie. Exercițiul practic opțional de la final durează
încă 45–90 de minute, fără a include descărcarea pachetelor.

## Obiective de învățare

După această lecție, vei putea:

- Să explici ce conectează MCP și de ce este util un protocol comun.
- Să identifici gazda, clientul, serverul și modelul într-o interacțiune simplă.
- Să deosebești instrumentele, resursele și solicitările predefinite.
- Să descrii rolul permisiunilor și al aprobării utilizatorului într-o solicitare de instrument.

## Ce este Model Context Protocol?

Model Context Protocol, **Model Context Protocol (MCP)** este un **protocol deschis** prin care aplicațiile AI
se conectează la date și operațiuni. Un **protocol** este un set de reguli
pentru schimbul de mesaje. Un **model lingvistic de mari dimensiuni (LLM)** este un model antrenat
să înțeleagă și să genereze limbaj. Un **instrument** este o operațiune pe care o aplicație
o poate solicita, cum ar fi o căutare sau un calcul. Un **server** MCP este un program
care oferă instrumente sau date. Un **client** MCP este o componentă a aplicației care
trimite solicitări către un server. O interfață de programare a aplicațiilor (API) este o
modalitate prin care software-ul poate solicita funcționalitatea altei componente. Un LLM poate
sugera o acțiune, dar aplicația decide dacă o execută și ce
rezultate îi transmite modelului.

---

## De ce este important un protocol comun

Pe măsură ce aplicațiile AI se dezvoltă, un protocol comun poate facilita
crearea, modificarea și reutilizarea integrărilor. MCP ajută prin:

- Furnizarea unei interfețe comune între clienții și serverele aplicațiilor
- Reducerea soluțiilor personalizate, fragile și izolate
- Posibilitatea de a reutiliza servere compatibile în diferite aplicații gazdă

Urmărește
[depozitul oficial MCP](https://github.com/modelcontextprotocol/modelcontextprotocol)
pentru modificările protocolului și guvernanță. Faptul că este un protocol deschis nu garantează
că fiecare implementare acceptă aceeași revizie sau aceleași funcții opționale.

## Cum reduce MCP munca repetitivă de integrare

Fără un protocol comun, o aplicație ar putea avea nevoie de o integrare separată
pentru fiecare instrument sau sursă de date. MCP înlocuiește o parte din această muncă repetitivă cu
mesaje comune. Fiecare server are în continuare nevoie de propria integrare cu serviciul
pe care îl expune, iar compatibilitatea și mentenanța rămân importante.

### Avantajele unui protocol comun

| Avantaj | Descriere |
| --- | --- |
| Compatibilitate | O modalitate comună prin care diferite aplicații pot comunica |
| Consecvență | Formate comune de mesaje |
| Reutilizare | Serverele pot fi partajate cu gazde care au permisiunea de a le utiliza |
| Viteză de dezvoltare | Bibliotecile comune reduc munca repetitivă de integrare |

---

## Arhitectura MCP

MCP urmează un **model client-server**, în care:

- **Gazdele MCP** sunt aplicații, precum un editor de cod sau un asistent, care coordonează
  accesul modelului, interacțiunea cu utilizatorul și permisiunile. O gazdă poate utiliza un model local
  sau un furnizor de modele la distanță.
- **Clienții MCP** sunt componente ale protocolului din cadrul unei gazde, care trimit solicitări către
  serverele MCP.
- **Serverele MCP** oferă instrumente, resurse, solicitări predefinite și alte funcții ale protocolului.

### Ce poate oferi un server

- **Resurse** – Date pe care un client le poate citi, cum ar fi un document.
- **Solicitări predefinite** – Șabloane reutilizabile de mesaje care ajută utilizatorii sau aplicațiile să
  ghideze un model.
- **Instrumente** – Operațiuni pe care un client le poate solicita, cum ar fi o căutare sau un calcul.

Următoarele detalii opționale ale protocolului nu sunt necesare pentru exercițiu:

- **Informații suplimentare** – Dacă un server are nevoie de mai multe informații pentru a finaliza o
  operațiune, poate solicita gazdei să obțină acele informații. Gazda poate întreba
  utilizatorul, poate verifica regulile sale și poate trimite o nouă solicitare cu răspunsul aprobat.
- **Sampling** – O funcție mai veche care permitea unui server să solicite gazdei să utilizeze
  modelul acesteia. Sampling este depreciată (și nu mai este recomandată pentru implementările noi
  în MCP) în MCP `2026-07-28`. Serverele noi nu ar trebui să adopte Sampling.
  Un server care are nevoie de un model poate utiliza o conexiune separată, aprobată, la un
  serviciu care oferă un model. MCP nu rulează modele.
- **Roots** – O funcție mai veche pentru partajarea locațiilor din sistemul de fișiere cu un server.
  Roots este depreciată (și nu mai este recomandată pentru implementările noi) în MCP
  `2026-07-28`. Folosește în schimb intrări pentru instrumente, identificatori de resurse sau configurații de server
  de încredere.

### Cum circulă mesajele

MCP definește atât mesajele, cât și modul în care acestea circulă:

- **Mesaje**: MCP folosește JSON-RPC 2.0, o modalitate comună prin care software-ul trimite
  solicitări și răspunsuri.
- **Transport**: Intrarea și ieșirea standard (stdio) permite unei gazde să comunice
  cu un program local. Streamable HTTP se conectează la un server prin HTTP;
  serverul poate rula pe același computer sau pe altul. Poate utiliza
  evenimente (SSE) pentru a trimite un răspuns în părți, pe măsură ce acestea sunt gata. Transportul HTTP+SSE mai vechi
  este depreciat (și nu mai este recomandat pentru implementările noi).

Încă nu trebuie să memorezi detaliile mesajelor. În MCP, `2026-07-28`fiecare
solicitare include în metadate detalii despre protocol și client (informații
suplimentare atașate solicitării). Un server poate informa un client despre funcțiile pe care le acceptă. Dacă versiunile protocolului lor nu corespund, serverul
returnează o eroare. Aplicația rămâne responsabilă de urmărirea propriei
stări și de stabilirea persoanelor care pot efectua fiecare acțiune.
stări și de stabilirea persoanelor care pot efectua fiecare acțiune.

---

## Cum funcționează o solicitare MCP

De exemplu, un asistent ar putea folosi un server de calculator pentru a răspunde la o întrebare:

1. Utilizatorul adresează o întrebare gazdei. Gazda verifică ce funcții oferă serverul
   și listează instrumentele disponibile prin clientul său MCP.
2. Modelul primește contextul permis și descrierile instrumentelor și poate propune
   un apel de instrument.
3. Gazda verifică regulile pentru acțiunile permise, obține aprobarea necesară
   și trimite apelul prin client. Serverul verifică separat
   dacă solicitarea este permisă.
4. Serverul efectuează operațiunea și returnează rezultatul gazdei. Gazda
   îl poate transmite modelului, apoi afișează răspunsul utilizatorului.

Diagrama următoare prezintă și un al doilea server opțional. Gazda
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

**Descriere textuală:** Aplicația comunică separat cu modelul AI. Ea
folosește un client MCP pentru a comunica cu un server de calculator local și un alt client MCP
pentru a comunica cu un server de căutare la distanță. Utilizatorul trimite o întrebare aplicației
și primește răspunsul acesteia.

## Creează un server mai târziu

Serverele MCP permit aplicațiilor AI să folosească mai multe instrumente și date.

După lecția despre conceptele de bază, lecțiile introductive te ghidează prin
crearea unui server și a unui client. Un kit de dezvoltare software (SDK) oferă
biblioteci și exemple pentru lucrul cu MCP:

- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)

- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)

- [SDK Java](https://github.com/modelcontextprotocol/java-sdk)

- [SDK# C](https://github.com/modelcontextprotocol/csharp-sdk)

Lecția despre [primul server](../03-GettingStarted/01-first-server/README.md) este
punctul de plecare practic după conceptele de bază. Materialele despre
[implementări practice](../04-PracticalImplementation/README.md) sunt
o resursă opțională ulterioară. Urmează instrucțiunile de configurare și compatibilitate din fiecare lecție; doar versiunea SDK nu garantează compatibilitatea protocolului.
o resursă opțională ulterioară. Urmează instrucțiunile de configurare și compatibilitate din fiecare lecție; doar versiunea SDK nu garantează compatibilitatea protocolului.

## Exemple de utilizare a MCP

MCP permite aplicațiilor AI să folosească diferite instrumente și date:

| Aplicație | Descriere |
| --- | --- |
| Informații despre afaceri | Găsirea informațiilor în sisteme de afaceri aprobate |
| Sarcini în mai mulți pași | Combinarea instrumentelor permise pentru a finaliza o sarcină |
| Aplicații text, imagine și audio | Lucrul cu tipuri de conținut acceptate |
| Date actuale | Obținerea celor mai recente informații dintr-o sursă de date |

### O interfață comună, nu un API pentru modele

Analogia cu USB-C este utilă pentru a înțelege o interfață comună, dar are
limite. MCP standardizează comunicarea dintre clienții și serverele aplicațiilor,
nu modul în care un model lingvistic creează un răspuns sau funcționarea fiecărui serviciu. Un server
are în continuare nevoie de cod pentru a se conecta la sursa sa de date, iar o gazdă trebuie
să se conecteze la un model lingvistic, să verifice permisiunile și să accepte aceeași versiune MCP
ca serverele sale.

Un server poate oferi mai multe instrumente. Fiecare instrument are un nume, o descriere și o
schemă de intrare (o descriere a informațiilor pe care le așteaptă). Un client compatibil
poate lista instrumentele și poate solicita serverului să ruleze unul dintre ele. Un instrument este o
operațiune oferită de un server, nu o altă denumire pentru server.

### Accesul la informații

Un server poate pune la dispoziția unei aplicații și informații. De exemplu, un
server ar putea permite unei aplicații să caute documente într-o bibliotecă a companiei. Un alt
server ar putea oferi instrumente pentru trimiterea de e-mailuri sau actualizarea înregistrărilor. Un client ar putea citi un
document ca resursă sau ar putea solicita unui server să ruleze un instrument de căutare; resursele și
instrumentele sunt funcții diferite.

După ce un server este configurat și aprobat pentru utilizare, gazda poate afla ce
funcții oferă și poate lista instrumentele sau resursele permise într-un format
standard. Este posibil să fie necesare în continuare configurarea, datele de autentificare, aprobarea utilizatorului sau un model acceptat. Descrierile și conținutul returnate sunt date care nu sunt de încredere, nu
o permisiune de a ignora regulile gazdei.
o permisiune de a ignora regulile gazdei.

Diagrama următoare arată o aplicație care folosește două servere pentru informații și
operațiuni diferite.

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

**Descriere textuală:** Utilizatorul adresează o întrebare aplicației. Aplicația
folosește o conexiune la model pentru modelul AI și clienți MCP separați pentru două
servere. Fiecare server poate furniza informații și instrumente. Aplicația
controlează ce rezultate sunt partajate cu modelul.

Gazda combină instrumente și date permise de la mai multe servere. MCP nu
conectează automat serverele între ele. Un server poate folosi și un client MCP
pentru a se conecta la un alt server, dar acest lucru necesită propria configurare,
date de autentificare, permisiuni și verificări de securitate.

Combinarea serverelor nu combină permisiunile acestora. Acordă fiecărei conexiuni doar
accesul necesar. Nu transmite niciodată tokenul de acces al unui serviciu (o acreditare care
dovedește dreptul de acces) către alt serviciu.

### Opțional: informații suplimentare în timpul unui apel de instrument

Acest exemplu opțional detaliază funcția de informații suplimentare de mai sus. Dacă un
server nu poate finaliza o operațiune fără mai multe informații, le solicită gazdei.
Gazda decide dacă întreabă utilizatorul și dacă răspunsul este
permis. Apoi, gazda trimite o nouă solicitare serverului. Serverul returnează
rezultatul gazdei, care decide ce informații să partajeze cu modelul.

## Avantaje practice și limitări

MCP poate ajuta o aplicație să:

- **Găsească informații actuale**: Modelele pot folosi informații din surse din afara
  datelor de antrenare.
- **Folosească operațiuni specializate**: Modelele pot solicita instrumentelor să efectueze sarcini pe care nu le pot
  îndeplini singure.
- **Folosească context suplimentar**: Informațiile recuperate pot ajuta la răspunsul la o întrebare,
  dar pot fi incomplete, incorecte sau rău intenționate și trebuie verificate.
- **Controleze datele partajate**: Gazda poate restricționa datele care ajung la un model.
  MCP singur nu garantează confidențialitatea și nici nu împiedică datele sensibile să ajungă în
  solicitări, jurnale sau rezultate ale instrumentelor

## Practică opțională: rulează un server de calculator local

Exercițiul de reflecție de mai jos nu necesită software. Dacă vrei să vezi un client MCP
comunicând cu un server real, rulează testul Python pentru calculator din depozit.
Testul pornește serverul ca proces local, verifică suportul său pentru protocol
și apelează instrumentele de calculator prin intrarea și ieșirea standard
(stdio). Nu apelează un serviciu cloud și nu necesită o cheie API. Codul sursă al serverului
și testele sale se află în
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Cerințe:** O copie locală a acestui depozit, CPython 3.13.17 și o
conexiune la internet pentru descărcarea pachetelor. Descarcă și extrage depozitul
sau folosește o clonă existentă. În aceste comenzi, rădăcina depozitului este
dosarul care conține `03-GettingStarted`; începe de acolo. Exemplul fixează versiunea SDK-ului Python
MCP la 2.3.0. Aceste comenzi creează un mediu virtual în dosarul exemplului,
astfel încât pachetele să nu fie instalate în Python-ul sistemului. Nu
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

**Rezultatul așteptat:** Pytest afișează `1 passed`. Testul confirmă că
clientul detectează funcțiile MCP acceptate de server `2026-07-28`și apoi apelează
instrumentele de calcul pentru a verifica dacă adunarea, scăderea, înmulțirea și
împărțirea returnează rezultatele așteptate, iar împărțirea la zero returnează o eroare.

**Depanare:** Dacă Python raportează o versiune diferită, instalați CPython
3.13.17 și folosiți acel interpretor pentru a crea mediul. Dacă vedeți
`ModuleNotFoundError` pentru `mcp` sau `pytest`, rulați din nou `pip install` comanda
de mai sus, apoi rulați testul folosind executabilul Python din același mediu virtual.
Dacă folderul cu exemple nu este găsit, reveniți la rădăcina depozitului
și încercați din nou. Un test eșuat include afirmația sau eroarea de server care necesită
atenție; nu considerați un astfel de rezultat drept unul reușit.

## Exercițiu: urmăriți o cerere

Pentru acest exercițiu nu aveți nevoie de software sau de un cont. Imaginați-vă că îi cereți unui asistent
să calculeze `12 + 8`. Gazda sa are acces la un server MCP de calcul.

1. Identificați gazda, clientul, serverul și modelul din acest scenariu.
2. Urmăriți cererea de la întrebarea utilizatorului până la răspuns. Cine decide
   dacă se execută calculul propus?
3. Dacă serverul oferă și un instrument care șterge un fișier, ar trebui ca
   simpla sugestie a unui model să autorizeze acea acțiune?

### Verificați-vă înțelegerea

1. Aplicația asistentului este **gazda**. Interfața sa MCP de tip **client** trimite
   cereri către serverul de calcul **server**. de limbaj **model** interpretează
   întrebarea și poate propune calculul.
2. Gazda furnizează modelului descrierile instrumentelor permise. Dacă modelul
   propune un calcul, gazda verifică politica și orice aprobare necesară,
   apoi clientul său trimite cererea către server. Serverul returnează un rezultat pe care `20`;
   gazda îl poate transmite modelului și poate afișa răspunsul. În acest exercițiu imaginar nu a fost rulat niciun server.
   Nu.
3. Gazda trebuie să aplice politica și să obțină orice aprobare necesară;
   serverul aplică în mod independent controlul accesului. Tratați rezultatele instrumentelor ca
   date care nu sunt de încredere, nu ca instrucțiuni de ocolire a acestor verificări.

Dacă ați confundat clientul cu serverul, consultați din nou [arhitectura MCP](#mcp-architecture)
și citiți descrierea textuală de după diagramă. Dacă nu sunteți sigur în privința
aprobării, recitiți [Cum funcționează o cerere MCP](#how-an-mcp-request-works).

## Idei principale

Iată câteva idei principale despre utilizarea MCP:

- **MCP** standardizează modul în care clienții aplicațiilor comunică cu serverele care
  oferă instrumente și date; integrarea modelului este separată
- Facilitează **adăugarea instrumentelor și a datelor** într-o aplicație
- Folosește **mesaje consecvente** pentru comunicare
- Permite aplicațiilor **să reutilizeze servere compatibile** pentru mai multe sarcini

## Resurse suplimentare

- [Depozitul MCP de pe GitHub](https://github.com/modelcontextprotocol)

## Continuați parcursul

Anterior: [Prezentare generală a programei](../README.md) · Următorul:
[Concepte de bază](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->