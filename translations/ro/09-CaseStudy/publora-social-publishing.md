# Studiu de Caz: Publicarea pe Rețelele Sociale de la un Agent cu un Server MCP Remote

> **Declinare de responsabilitate:** Mai multe servicii și proiecte open-source pot publica pe rețele sociale, iar o echipă ar putea integra și API-ul fiecărei rețele direct. Scenariul de mai jos este oferit ca un exemplu funcțional despre cum poate fi proiectat și consumat un **server MCP remote capabil să scrie**. Publora este un serviciu comercial cu un nivel gratuit; modelele descrise aici se aplică oricărui server MCP care efectuează acțiuni ireversibile în numele unui utilizator.

## Prezentare generală

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Timp:** 20–40 de minute, fără configurarea contului.
Completați [studiul de caz privind documentația](./docs-mcp/README.md) și analizați
[securitatea](../02-Security/README.md). Este un exercițiu pe hârtie; acesta
nu necesită un cont Publora sau acces la o rețea socială.

Un *cu capacitate de scriere* instrument modifică datele sau efectuează o acțiune externă. O schiță nu este
echivalentă cu o etapă de aprobare impusă. *Idempotența* înseamnă că repetarea
aceleiași solicitări produce efectul dorit o singură dată, conform unui contract documentat.
OAuth este o modalitate prin care un utilizator poate acorda unei aplicații acces limitat fără
a partaja o parolă. PKCE (Proof Key for Code Exchange) ajută la protejarea unui cod de autorizare OAuth
împotriva interceptării.

## Obiective de învățare

- Distingeți o ciornă de o limită de aprobare impusă de server.
- Identificați comportamentul sigur atunci când rezultatul unei solicitări de publicare este incert.

Capacitățile produsului de mai jos sunt atribuite
[README-ului furnizorului la revizia baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Instantaneul sursă și serviciul găzduit diferă. Protocolul serviciului găzduit, publicarea,
reîncercările și testarea nu au fost verificate aici; nici
una dintre versiuni nu este confirmată aici ca implementare MCP 2026-07-28.

Un agent ar putea redacta o postare pentru mai multe rețele, fiecare cu propriul API și
reguli privind conținutul media. Un instrument de publicare poate efectua pasul următor, dar un apel greșit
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
  documentează un serviciu HTTP Streamable găzduit, cu instrumente pentru publicare, programare,
  media și cont. README-ul său actual afirmă că analizele LinkedIn
  sunt disponibile prin API-ul său REST, **nu** prin MCP-ul găzduit. Listările din registre și numele
  instrumentelor nu constituie dovezi ale conformității cu protocolul sau ale siguranței autorizării.

## Flux de lucru conceptual

Secvența de mai jos descrie un flux de lucru intenționat, nu o execuție găzduită verificată
Verificați schemele actuale ale instrumentelor și permisiunile înainte de a vă baza pe
vreo operațiune. Pentru această lecție, nu conectați un cont și nu publicați o postare.

1. **Conectează serverul.** Furnizorul documentează autentificarea prin browser pentru clienții OAuth acceptați
   și cheile API pentru alte medii. Executarea fără interfață nu
   implică în sine că OAuth nu este acceptat. Verificați clientul și
   capabilitățile reale ale serverului; păstrați acreditările în afara configurației versionate.
2. **Listează conexiunile.** Agentul apelează `list_connections` și primește conturile conectate împreună cu identificatorii acestora.
3. **Ciornă.** Agentul apelează `create_post` *fără* o oră programată. Postarea este salvată ca ciornă — nu se publică nimic.
4. **Atașează fișiere media.** URL-urile publice ale imaginilor sunt transmise în același apel; serverul le descarcă și le validează.
5. **Programează.** După ce o persoană aprobă, `update_post` setează starea la programată, cu o oră în format ISO 8601.
6. **Măsoară.** Descoperă instrumentele statistice disponibile pentru rețeaua ta.
   Furnizorul documentează `post_stats` pentru conturile Mastodon și Bluesky acceptate;
   folosiți documentația REST API pentru analizele LinkedIn în loc să presupuneți
   că vechiul `linkedin_post_stats` instrument MCP încă există în serviciul găzduit.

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

Lecțiile de mai jos sunt cerințe de proiectare de evaluat într-o integrare capabilă să scrie
nu afirmații că a fost verificat un comportament al furnizorului care nu a fost executat.

### Descoperire deschisă, execuție autentificată

O implementare poate face publice schemele instrumentelor, solicitând totuși autorizare
pentru execuție sau le poate proteja pe ambele. Nu presupuneți că Publora permite
accesul anonim `tools/list`: instantaneul publicat al codului sursă verifică o cheie API înainte de a procesa
solicitările MCP
([sursă](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Pentru o implementare a protocolului actual, utilizați metadate per solicitare și
`server/discover`, nu o `initialize` negociere inițială. Pentru operațiunile protejate prin OAuth,
respectați cerințele specificației actuale privind `401` provocarea, metadatele resursei protejate,
și cerințele de descoperire a serverului de autorizare. Descoperirea deschisă este o decizie de
implementare, nu o permisiune de a invoca un instrument.

### Înregistrare: înregistrare dinamică de client și ce o înlocuiește

Furnizorul documentează autentificarea OAuth în browser, însă metadatele găzduite, PKCE,
comportamentul tokenurilor de reîmprospătare și mecanismele de înregistrare nu au fost verificate aici.
Inspectați metadatele reale ale resursei protejate și serverul de autorizare asociat
înainte de a selecta un flux de înregistrare.

Înregistrarea dinamică a clientului (DCR) permite unui client să se înregistreze la un server de autorizare
În MCP 2026-07-28, considerați-o un comportament de compatibilitate depreciat.
Alternativa recomandată este un document de metadate al clientului (CIMD): clientul
își găzduiește metadatele la un URL HTTPS utilizat drept `client_id`identificator de client
Înregistrarea prealabilă este
de asemenea acceptată. Clienții validează emitentul răspunsului de autorizare, folosesc PKCE,
și solicită tokenuri pentru resursa vizată. Verificați serverul propriu-zis înainte de a presupune că acceptă CIMD.

### Adnotările uneltelor nu sunt o decorare

Pentru implementarea dvs., atribuiți instrumentelor titluri utile și indicii relevante:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, și `openWorldHint`.

Clienții pot folosi aceste indicii când prezintă opțiunile de confirmare. Acestea sunt
indicii care nu trebuie considerate de încredere, nu mecanisme de autorizare sau de aplicare a aprobărilor; un server trebuie să aplice
propriile reguli. Verificați cerințele actuale de revizuire din fiecare director al conectorului
în loc să presupuneți existența unei politici universale.

### Faceți identificatorii neinventabili

Copiați identificatorii platformei din `list_connections` în loc să îi ghiciți.
Pe serverul dvs., validați acești identificatori și faptul că vă aparțin înainte de a modifica
sau de a publica o postare. Comportamentul de respingere din partea furnizorului nu a fost verificat aici.

Respinge identificatorii necunoscuți sau neautorizați în loc să acționezi pe baza unei valori presupuse.

### Eșuați înainte de publicare, cu un mesaj acționabil

Unele rețele necesită materiale media. Verificați cerințele specifice platformei înainte de
programare și returnați o eroare care identifică cerința lipsă.

De exemplu, „Instagram necesită conținut media — atașați o imagine sau un videoclip” este mai
utilă decât un mesaj generic de `400` eroare.

### Faceți reîncercările sigure

Nu presupuneți că `create_post` sau `update_post` acceptă sau impune o
cheie de idempotență: comportamentul lor în mediul găzduit nu a fost verificat. Descoperiți actualele
scheme și citiți contractul furnizorului privind reîncercările. Dacă o expirare a timpului lasă o publicare cu
rezultat incert, verificați postarea existentă înainte de a reîncerca, în loc să creați
alta.

Pentru un server pe care îl controlați, acceptați o cheie de idempotentă, asociați-o apelantului și
cererii, respingeți reutilizarea conflictuală și reproduceți rezultatul înregistrat pentru solicitările identice
reîncercate. Testați solicitările duplicate și concurente cu un furnizor de publicare injectat
înainte de a vă baza pe această garanție.

### Oferiți o metodă de test care nu publică nimic

Folosiți un sandbox documentat de furnizor sau un publisher injectat atunci când testați fluxurile de
scriere. Un șir-țintă inventat nu este o limită de siguranță; nu presupuneți că acesta
împiedică publicarea.

Pentru un server pe care îl controlați, izolați acreditările și destinațiile de test de
producție, testați aprobarea și gestionarea solicitărilor duplicate și verificați că
componenta de publicare nu a primit nicio solicitare pentru un cont real. Nu rulați teste de mutație doar
pentru a descoperi dacă există un no-op nedocumentat.

## Exersează și verifică

Folosind scenariul de mai sus, redactați o propunere în trei pași: afișați ciorna și
destinația unei persoane, înregistrați aprobarea, apoi programați conținutul aprobat.
Acum presupuneți că apelul de programare expiră. Nu efectuați orbește o a doua operație de scriere:
mai întâi inspectați postarea existentă și contractul furnizorului privind reîncercările. Un prompt
singur nu impune aprobarea; un strat de politici sau acreditări separate trebuie să
o impună.

Dacă o solicitare de descoperire cu acces doar în citire eșuează, verificați autentificarea furnizorului și
documentația protocolului. Nu testați permisiunile publicând într-un
cont real. În lipsa unui mediu sandbox documentat, limitați acest exercițiu la teorie.

## Rezumat

- Etapa de publicare s-a mutat din browser în aceeași conversație în care este scris conținutul, iar obiceiul de a începe cu o ciornă menține un om implicat. Precizați exact ce înseamnă asta: ciorna este o convenție, nu o limită. Aceleași date de autentificare pot programa sau publica, așa că oricine are nevoie de o etapă reală de aprobare trebuie să o impună în afara interfeței instrumentului — prin date de autentificare separate sau printr-un nivel de politici în fața serverului.
- Diferențele dintre rețele — cerințele pentru media, firele de discuție, controalele pentru răspunsuri — sunt gestionate o singură dată pe server, în loc să fie gestionate de fiecare agent care comunică cu acesta.
- Furnizorul documentează mai multe integrări pentru clienți. Dacă o anumită
  integrare acceptă descoperirea protocolului curent sau CIMD trebuie verificat
  independent; niciuna dintre acestea nu a fost verificată aici.

## Referințe

- [Serverul MCP Publora (sursă)](https://github.com/publora/mcp-server)
- [Documentația API și MCP Publora](https://docs.publora.com)
- [Înregistrarea în registrul MCP: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [Specificația MCP — Autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Specificația MCP — Instrumente și adnotări](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Ce Urmează

- Caz opțional anterior: [Managementul API-urilor](./apimsample.md)
- Înapoi la: [Prezentare generală a studiilor de caz](./README.md)
- După cazuri: [Subiecte avansate](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->