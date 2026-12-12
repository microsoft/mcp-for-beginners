# Compararea Skills, Server Cards și Events

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards și Events sunt extensii MCP oficiale. Toate trei sunt
în **Beta**: "Utilizarea reală este binevenită. Modificările care pot întrerupe compatibilitatea sunt documentate." Fiecare
dintre ele poate fi ușor confundată cu ceva ce nu este, iar niciuna nu reprezintă permisiunea
de a face ceva. Această pagină explică ce standardizează fiecare, cum funcționează
fluxul său și ce nu demonstrează.

Imaginați-vă un hotel. Un Skill este o procedură tipărită pe care recepția vi-o înmânează,
ștampilată cu recepția care v-a dat-o. Un Server Card este indicatorul de la intrare.
Un Event este recepția care vă sună în cameră când sosește un colet. Ați
citi procedura înainte să o urmați, ați verifica indicatorul cu persoana de la
recepție și tot ați decide singuri dacă să coborâți după colet.

Extensiile sunt dezactivate implicit. Un server anunță o extensie în
`server/discover`, iar un client o folosește numai după ce se înscrie pentru ea și vede acel
SDK-ul Python pe care îl fixează acest laborator, `mcp==2.3.0`, nu are suport încorporat
pentru niciuna dintre cele trei: o căutare în sursa sa nu găsește `skills/list`,
`skills/get`, `events/list`, `events/poll`sau `server-card`. De aceea,
singura parte executabilă a acestei pagini este opțiunea experimentală Server Card, pe care laboratorul
o implementează manual.

## Pe scurt

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Extensie** | `io.modelcontextprotocol/skills` | MCP Server Card, tipul media `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Etapă** | Beta, destinația nu a fost încă indicată | Beta, destinația nu a fost încă indicată | Beta, destinația nu a fost încă indicată |
| **Eticheta Beta în prezentarea generală a extensiilor începând din** | 2026-10-29 (specificația a trecut și la `specification/beta/` în acea zi) | 2026-10-29 | 2026-11-20 (specificația a fost adăugată în etapa Beta la 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), Final. Deschis la 2026-04-23, integrat la 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), Final. Deschis la 2026-01-21, integrat la 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), Final. Deschis la 2026-10-05, integrat la 2026-11-19. |
| **Ce standardizează** | Furnizarea de Agent Skills prin MCP: `skills/list`, `skills/get`, opțional `resources/directory/read`, și o intrare de skill cu frontmatter plus un manifest cu rezumatele fișierelor. Fișierele sunt citite cu `resources/read`. | Un document JSON care descrie identitatea și detaliile de conectare ale unui server înainte de conectare, găsit printr-un catalog AI la `/.well-known/ai-catalog.json` | Abonarea la evenimente dintr-un sistem din amonte cu argumente: `events/list`, apoi interogare periodică (`events/poll`), livrare push (`events/stream`)sau prin webhook (`events/subscribe`) cu un cursor care permite reluarea |
| **Cine îl furnizează** | Un server MCP conectat, prin conexiunea MCP | Operatorul serverului, la o origine HTTP. Un catalog poate indica carduri de pe alte domenii. | Un server MCP conectat care face legătura cu un sistem din amonte, precum e-mailul sau incidentele |
| **Când îl citiți** | După ce `server/discover` anunță extensia, când gazda alcătuiește lista de skills sau când modelul ori utilizatorul selectează un skill | Înainte de conectarea la un server HTTP la distanță, de exemplu pentru configurarea conexiunii | După ce `server/discover` anunță extensia, când vă abonați și de fiecare dată când sosește un eveniment |
| **Ce nu demonstrează** | Că skill-ul este sigur sau că a fost scris de cine credeți. Rezumatele demonstrează că fișierul corespunde intrării, nu că vreunul dintre ele este de încredere. Numele unui skill nu indică autorul și nu reprezintă o aprobare. | Nimic cu autoritate. Clienții NU TREBUIE să trateze conținutul cardului ca fiind autoritar pentru deciziile de securitate sau de control al accesului. Suportul extensiilor poate varia de la un utilizator la altul. Un card nu enumeră instrumente. | Că datele utile sunt adevărate sau sigure. Datele utile nu sunt de încredere, la fel ca rezultatele instrumentelor. Primirea unui eveniment nu autorizează niciodată agentul să acționeze. |
| **Nu este același lucru cu** | Skills furnizate de un anumit furnizor, precum [skills din agenții Microsoft Foundry (previzualizare)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), pe care le creați și gestionați ca versiuni în acel produs. Skills din sistemul local de fișiere, pe care gazdele NU TREBUIE să permită unui skill furnizat prin MCP să le imite. Un instrument, care rulează pe server, în loc să ofere instrucțiuni modelului. | Un registru `server.json`, în care un editor trimite o înregistrare în MCP Registry printr-un spațiu de nume autentificat. `server/discover`, care este actuală și specifică fiecărei conexiuni. Un catalog per utilizator al instrumentelor pe care aveți permisiunea să le apelați. | `notifications/tools/list_changed` și restul familiei `list_changed` , care indică doar că o listă s-a modificat și nu includ argumente, date utile sau un cursor. `notifications/resources/updated`. Tasks, care urmăresc o operațiune inițiată chiar de client. |
| **Suport în `mcp==2.3.0`** | Niciunul | Niciunul. Acest laborator preia și validează cardurile cu propriul cod. | Niciunul |
| **În acest laborator** | Comparat aici, nu este executat | Opțiunea [Beta](README.md#elective-check-a-server-card-against-serverdiscover) | Comparat aici, nu este executat |

Pentru a vedea alăturate înregistrarea din registry, Server Card, `server/discover`și `tools/list`
, consultați
[Patru moduri de a afla despre un server](README.md#four-ways-to-learn-about-a-server).

## Descoperirea Skills limitată la origine

Identitatea unui skill este formată din perechea etichetei atribuite de gazdă serverului care l-a furnizat
și URI-ul skill-ului. Două servere pot furniza ambele
`skill://refunds/SKILL.md`, dar acestea sunt două skill-uri fără legătură între ele.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. Serverul declară `resources` și `io.modelcontextprotocol/skills` în
   `server/discover`. Clienții apelează `skills/list` și `skills/get` numai după ce
   văd acea declarație.
2. `skills/list` returnează frontmatter-ul fiecărui skill și un manifest complet al
   fișierelor sale, cu rezumate SHA-256 și dimensiuni. Când gazda are doar un URI,
   `skills/get` returnează acea singură intrare. Un URI necunoscut returnează `-32602`.
3. Când gazda citește un fișier listat, TREBUIE să verifice dimensiunea și rezumatul și
   NU TREBUIE să folosească un conținut care nu corespunde. De asemenea, TREBUIE să compare
   `SKILL.md` frontmatter-ul cu intrarea.
4. Gazdele TREBUIE să eticheteze conținutul skill-ului cu serverul de origine în momentul în care acesta
   intră în contextul modelului și TREBUIE să identifice serverele printr-o etichetă atribuită de gazdă,
   nu prin `serverInfo.name`.
5. Dacă o gazdă persistă o aprobare, TREBUIE să o asocieze cu fiecare `uri` și
   `digest` din intrare. O altă combinație înseamnă că aprobarea este revocată, iar
   gazda TREBUIE să solicite din nou aprobarea înainte de încărcare sau executare.

Descoperirea nu este o permisiune. Gazdele TREBUIE să trateze conținutul skill-urilor ca intrare de neîncredere
și NU TREBUIE să îi acorde o autoritate mai mare decât celorlalte elemente din context. Executarea codului pe partea gazdei
și câmpul `allowed-tools` necesită o aprobare explicită pentru fiecare skill. Specificația
permite gazdelor să condiționeze încărcarea de obținerea aprobării; practica acestui laborator este
să procedeze astfel și să solicite din nou aprobarea ori de câte ori se modifică manifestul.

Opțiunea [Skills](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
verifică fiecare pas numerotat în raport cu instantanee înregistrate în
`SkillsElectiveTests` în
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
În acest laborator nu există un server `skills/list` activ.

## Preluarea publică a Server Card

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. Clienții care efectuează descoperirea la nivel de domeniu AR TREBUI să încerce
   `/.well-known/ai-catalog.json`.
2. O intrare Server Card are un `identifier`, un `type` de
   `application/mcp-server-card+json`, și exact unul dintre `url` sau `data`.
3. Un client AR TREBUI să trimită `Accept: application/mcp-server-card+json` atunci când
   primește cardul. Un server POATE găzdui cardul la
   `<streamable-http-url>/server-card`.
4. În mediul de producție, cardurile găzduite TREBUIE să folosească HTTPS. HTTP este doar pentru dezvoltarea locală,
   motiv pentru care opțiunea experimentală rămâne doar pe `127.0.0.1`.
5. Clienții AR TREBUI să verifice afirmațiile unui card în raport cu conexiunea activă și
   să prefere valorile din timpul execuției atunci când acestea diferă. Clienții NU TREBUIE să trateze conținutul cardului
   ca fiind autoritar pentru deciziile de securitate sau de control al accesului.

Descoperirea nu este o permisiune. Un card este o descriere publică, furnizată în avans. El
nu enumeră instrumente, nu este specific unui utilizator, iar suportul extensiilor este
negociat în `server/discover`.

## Livrarea Upstream Events

Această secvență prezintă livrarea prin interogare periodică. Livrarea push și prin webhook folosește aceeași
structură a apariției.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. Un client NU TREBUIE să trimită cereri `events/*` către un server care nu a
   anunțat extensia.
2. `events/list` descrie fiecare tip de eveniment. Clientul se abonează cu un nume
   și argumente, iar un cursor `null` înseamnă „începe de acum”.
3. Fiecare apariție este `{eventId, name, timestamp, data, cursor}`. Clientul
   stochează cursorul și reia de la acesta.
4. `truncated: true` înseamnă că este posibil ca unele evenimente să fi fost omise. Clienții AR TREBUI să trateze
   acest lucru ca pe o lacună și să persiste cursorul actualizat.
5. Datele utile TREBUIE tratate cu aceeași precauție ca rezultatele instrumentelor, iar
   clienții AR TREBUI să le curețe sau să le izoleze într-un sandbox înainte să ajungă la un model.

Descoperirea nu este o permisiune. Primirea unui eveniment nu autorizează agentul să
acționeze. Apelurile ulterioare către instrumente trec prin autorizarea MCP obișnuită și, într-o
gazdă ca cea din acest laborator, prin aceeași etapă de aprobare a instrumentelor.

> [!NOTE]
> Aceste trei fluxuri sunt în etapa Beta și sunt opționale. Nu aveți nevoie de ele pentru a termina
> laboratorul. Consultați [prezentarea generală a extensiilor](https://modelcontextprotocol.io/extensions/overview)
> pentru etapa curentă înainte de a vă baza pe oricare dintre ele.

## Proveniența surselor

Etapele și datele etapelor:

- [Prezentarea generală a extensiilor](https://modelcontextprotocol.io/extensions/overview),
  sursa fiecărei etichete de etapă și a descrierii Beta. Istoricul său din
  `modelcontextprotocol/modelcontextprotocol` indică datele etichetelor:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills și Server
  Cards) și `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  „Mutarea specificației Skills la etapa de specificație/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  „Adăugarea specificației extensiei Events în etapa Beta”, 2026-11-19.
- Datele solicitărilor de integrare SEP provin de la GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  și [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Fluxuri și reguli:

- Skills:
  [prezentare generală](https://modelcontextprotocol.io/extensions/skills/overview) și
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (negocierea capabilităților L35-67, URI-urile skill-urilor L196-205, integritatea L476-512,
  considerații de securitate L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) și
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (URI-ul well-known L20-31, intrările catalogului L33-43, fluxul clientului L102-126,
  consecvența L146-179, locația găzduită L181-200, securitatea transportului
  L287-290).
- Events:
  [prezentare generală](https://modelcontextprotocol.io/extensions/events/overview) și
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (introducere L11-17, rezervă L78, cursorul de interogare L281, lacune L689,
  date utile de neîncredere L823-831, autorizare L837-843).
- Skills ale furnizorilor:
  [Utilizarea skills cu agenții Microsoft Foundry (previzualizare)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Dacă acea funcționalitate poate utiliza skills furnizate prin MCP este NEVERIFICAT.
- Suport SDK: o căutare în pachetul `mcp==2.3.0` instalat pentru numele metodelor
  și identificatorii extensiilor de mai sus nu a găsit nicio potrivire.

Reveniți la [laborator](README.md) sau la [Contribuții ale comunității](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->