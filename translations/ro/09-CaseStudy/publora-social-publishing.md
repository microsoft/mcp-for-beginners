# Studiu de Caz: Publicarea pe Rețelele Sociale de la un Agent cu un Server MCP Remote

> **Declinare de responsabilitate:** Mai multe servicii și proiecte open-source pot publica pe rețele sociale, iar o echipă ar putea integra și API-ul fiecărei rețele direct. Scenariul de mai jos este oferit ca un exemplu funcțional despre cum poate fi proiectat și consumat un **server MCP remote capabil să scrie**. Publora este un serviciu comercial cu un nivel gratuit; modelele descrise aici se aplică oricărui server MCP care efectuează acțiuni ireversibile în numele unui utilizator.

## Prezentare generală

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Durată:** 20–40 de minute, fără a include configurarea contului.
Completați [studiul de caz din documentație](./docs-mcp/README.md) și analizați
[securitatea](../02-Security/README.md). Acesta este un exercițiu pe hârtie; nu
necesită un cont Publora sau acces la o rețea socială.

Un instrument *cu capacitate de scriere* modifică datele sau efectuează o acțiune externă. O schiță este
distinctă de un prag de aprobare obligatoriu. *Idempotența* înseamnă că repetarea
aceleiași solicitări produce efectul dorit o singură dată, conform unui contract documentat.
OAuth este o modalitate prin care un utilizator poate acorda unei aplicații acces limitat fără
a partaja o parolă. PKCE (Proof Key for Code Exchange) ajută la protejarea unui cod de autorizare OAuth
împotriva interceptării.

## Obiective de învățare

- Distingeți o schiță de o limită de aprobare impusă de server.
- Identificați comportamentul sigur atunci când rezultatul unei solicitări de publicare este incert.

Capacitățile produsului de mai jos sunt atribuite furnizorului
[README la revizia baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Instantaneul sursei și serviciul găzduit diferă. Protocolul serviciului găzduit, publicarea,
reîncercarea și comportamentul de testare nu au fost verificate aici; niciuna dintre
versiuni nu este confirmată aici ca implementare MCP 2026-07-28.

Un agent ar putea redacta o postare pentru mai multe rețele, fiecare cu propriul API și
reguli privind conținutul media. Un instrument de publicare poate efectua pasul următor, însă un apel greșit
poate face conținutul public. Acest caz se concentrează pe măsurile de protecție pentru această operațiune de scriere.

## Scenariu

O echipă mică de relații cu dezvoltatorii redactează postări într-un agent (Claude, VS Code, Cursor — clientul nu contează). Ei doresc ca agentul să:

- vadă care conturi sociale are echipa conectate,
- schițeze o postare și să o păstreze ca schiță pentru aprobarea unui om,
- atașeze o imagine,
- programeze publicarea către mai multe rețele la un timp ales,
- și ulterior să raporteze cum s-a comportat.

Esențial, ei doresc ca agentul să *nu poată* publica accidental în timp ce încă experimentează.

## Unelte Folosite

- [Serverul MCP Publora](https://github.com/publora/mcp-server) — furnizorul
  documentează un serviciu Streamable HTTP găzduit, cu instrumente pentru publicare, programare,
  media și gestionarea contului. README-ul său actual afirmă că analizele LinkedIn
  sunt disponibile prin API-ul său REST, **nu** prin MCP-ul găzduit. Înregistrările din registre și
  numele instrumentelor nu constituie dovezi ale conformității cu protocolul sau ale siguranței autorizării.

## Flux de lucru conceptual

Secvența de mai jos descrie un flux de lucru intenționat, nu o execuție găzduită verificată
Verificați schemele și permisiunile actuale ale instrumentelor înainte de a vă baza pe
vreo operațiune. Pentru această lecție, nu conectați un cont și nu publicați o postare.

1. **Conectați serverul.** Furnizorul documentează autentificarea în browser pentru clienții
   OAuth acceptați și cheile API pentru alte medii. Executarea fără interfață nu
   implică în mod automat că OAuth nu este acceptat. Verificați clientul și
   capabilitățile reale ale serverului; nu includeți acreditările în configurația versionată.
2. **Listați conexiunile.** Agentul apelează `list_connections` și primește conturile conectate, împreună cu identificatorii acestora.
3. **Creați o ciornă.** Agentul apelează `create_post` *fără* un moment programat. Postarea este salvată ca ciornă — nu se publică nimic.
4. **Atașați conținut media.** URL-urile publice ale imaginilor sunt transmise în același apel; serverul le descarcă și le validează.
5. **Programați.** După aprobarea de către o persoană, `update_post` setează starea la programată, cu o oră în format ISO 8601.
6. **Măsurați.** Descoperiți instrumentele de statistici disponibile pentru rețeaua dvs.
   Furnizorul documentează `post_stats` pentru conturile Mastodon și Bluesky acceptate;
   folosiți documentația API-ului REST al acestuia pentru analizele LinkedIn, în loc să presupuneți
   că vechiul `linkedin_post_stats` instrument MCP mai există în serviciul găzduit.

## Exemplu de Prompt

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Diagrama Mermaid

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Implementare Tehnică

Lecțiile de mai jos sunt cerințe de proiectare care trebuie evaluate într-o integrare cu capacitate de
scriere, nu afirmații că a fost verificat comportamentul furnizorului fără ca acesta să fi fost executat.

### Descoperire deschisă, execuție autentificată

O implementare poate face publice schemele instrumentelor, solicitând totuși autorizare
pentru execuție, sau le poate proteja pe ambele. Nu presupuneți că Publora permite
accesul anonim `tools/list`: instantaneul sursei publicate verifică o cheie API înainte de a gestiona
solicitările MCP
([sursă](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Pentru o implementare a protocolului actual, utilizați metadate per solicitare și
`server/discover`, nu un `initialize` handshake. Pentru operațiunile protejate prin OAuth,
respectați cerințele specificației actuale privind `401` provocarea, metadatele resursei protejate,
și cerințele de descoperire a serverului de autorizare. Descoperirea deschisă ține de implementare
: o opțiune, nu o permisiune de a invoca un instrument.

### Înregistrare: înregistrare dinamică de client și ce o înlocuiește

Furnizorul documentează autentificarea OAuth în browser, însă metadatele găzduite, PKCE,
comportamentul tokenului de reîmprospătare și mecanismele de înregistrare nu au fost verificate aici.
Inspectați metadatele reale ale resursei protejate și serverul de autorizare asociat
înainte de a selecta un flux de înregistrare.

Înregistrarea dinamică a clientului (DCR) permite unui client să se înregistreze la un server de
autorizare. În MCP 2026-07-28, considerați-l un comportament de compatibilitate depreciat.
Alternativa recomandată este un Document de metadate pentru ID-ul clientului (CIMD): clientul
își găzduiește metadatele la o adresă URL HTTPS folosită drept `client_id`. Înregistrarea prealabilă este
de asemenea, acceptată. Clienții validează emitentul răspunsului de autorizare, folosesc PKCE,
și solicită tokenuri pentru resursa vizată. Verificați serverul real înainte de
a presupune că acceptă CIMD.

### Adnotările uneltelor nu sunt o decorare

Pentru implementarea ta, oferă instrumentelor titluri utile și indicii aplicabile:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, și `openWorldHint`.

Clienții pot folosi aceste indicii când prezintă opțiuni de confirmare. Acestea sunt
indicii care nu sunt de încredere, nu mecanisme de autorizare sau de impunere a aprobării; un server trebuie să aplice
propriile reguli. Verificați cerințele actuale de revizuire din directorul fiecărui conector
în loc să presupuneți existența unei politici universale.

### Faceți identificatorii neinventabili

Copiază identificatorii platformei din `list_connections` în loc să îi ghicești.
În serverul tău, validează acești identificatori și apartenența lor înainte de a modifica
sau de a publica o postare. Comportamentul de respingere din partea furnizorului nu a fost verificat aici.

Respinge identificatorii necunoscuți sau neautorizați, în loc să acționezi pe baza unei valori presupuse.

### Eșuați înainte de publicare, cu un mesaj acționabil

Unele rețele necesită conținut media. Validați cerințele specifice platformei înainte
de programare și returnați o eroare care identifică cerința lipsă.

De exemplu, „Instagram necesită conținut media — atașați o imagine sau un videoclip” este mai
utilă decât una generică `400` eroare.

### Faceți reîncercările sigure

Nu presupuneți că `create_post` sau `update_post` acceptă sau impune o
cheie de idempotență: comportamentul lor în mediul găzduit nu a fost verificat. Identificați actualele
scheme și citiți contractul furnizorului privind reîncercările. Dacă o expirare lasă rezultatul publicării
incert, inspectați postarea existentă înainte de a reîncerca, în loc să creați
încă una.

Pentru un server pe care îl controlați, acceptați o cheie de idempotență, asociați-o cu apelantul și
cu cererea, respingeți reutilizarea în caz de conflict și redați rezultatul înregistrat pentru identicele
reîncercări. Testați solicitările duplicate și concurente cu un furnizor de publicare injectat
înainte de a vă baza pe această garanție.

### Oferiți o metodă de test care nu publică nimic

Folosește un sandbox documentat de furnizor sau un publisher injectat când testezi operațiuni de scriere pe
căi. Un șir de destinație inventat nu este o măsură de siguranță; nu presupune că acesta
împiedică publicarea.

Pentru un server pe care îl controlați, izolați acreditările și destinațiile de test de
producție, testați aprobarea și gestionarea solicitărilor duplicate și verificați că
publisherul nu a primit nicio solicitare pentru un cont real. Nu executați probe de modificare doar
pentru a descoperi dacă există o operațiune fără efect nedocumentată.

## Exersează și verifică

Folosind scenariul de mai sus, redactați o propunere în trei pași: arătați proiectul și
destinația unei persoane, înregistrați aprobarea, apoi programați conținutul aprobat.
Acum să presupunem că apelul de programare expiră. Nu trimiteți orbește o a doua solicitare de scriere:
mai întâi inspectați postarea existentă și contractul de reîncercare al furnizorului. Un prompt
singur nu impune aprobarea; un nivel de politică sau acreditări separate trebuie
să o impună.

Dacă o solicitare de descoperire doar în citire eșuează, verificați autentificarea furnizorului și
documentația protocolului. Nu testați permisiunile publicând într-un cont real.
În lipsa unui sandbox documentat, păstrați acest exercițiu doar pe hârtie.

## Rezumat

- Pasul de publicare s-a mutat dintr-un browser în aceeași conversație în care este scris conținutul, iar obiceiul de a începe cu o ciornă menține un om implicat. Fiți preciși în privința acestui lucru: o ciornă este o convenție, nu o limită. Aceleași credențiale pot programa sau publica, așa că oricine are nevoie de o etapă reală de aprobare trebuie să o impună în afara interfeței instrumentului — prin credențiale separate sau printr-un nivel de politici în fața serverului.
- Diferențele dintre rețele — cerințele privind conținutul media, firele de discuție, controalele pentru răspunsuri — sunt gestionate o singură dată în server, nu în fiecare agent care comunică cu acesta.
- Furnizorul documentează mai multe integrări cu clienți. Dacă o anumită
  integrare acceptă descoperirea protocolului curent sau CIMD trebuie verificat
  independent; niciuna dintre acestea nu a fost verificată aici.

## Referințe

- [Serverul MCP Publora (sursă)](https://github.com/publora/mcp-server)
- [Documentația API-ului Publora și MCP](https://docs.publora.com)
- [Înregistrare în registrul MCP: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [Specificația MCP — Autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Specificația MCP — Instrumente și adnotări](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Ce Urmează

- Cazul opțional anterior: [Gestionarea API-urilor](./apimsample.md)
- Înapoi la: [Prezentare generală a studiilor de caz](./README.md)
- După cazuri: [Subiecte avansate](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->