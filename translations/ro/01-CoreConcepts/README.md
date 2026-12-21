# Concepte de bază MCP: gazde, clienți și servere

**Anterior:** [Introducere în MCP](../00-Introduction/README.md) ·
**Următorul:** [Revizia din 2026-07-28](./mcp-2026-07-28.md)

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Concepte de bază MCP](../../../translated_images/ro/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Selectați imaginea de mai sus pentru a viziona videoclipul opțional al lecției. Este posibil să prezinte o
revizie anterioară a protocolului; folosiți această lecție pentru modelul actual de solicitări.

Protocolul [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
oferă o modalitate standard pentru ca aplicațiile să se conecteze la instrumente externe și la
date. Un model lingvistic de mari dimensiuni (LLM) poate sugera folosirea unui instrument, dar
aplicația decide dacă trimite solicitarea și ce informații partajează.

**Cerință preliminară:** Citiți [introducerea](../00-Introduction/README.md). Nu este necesar niciun
mediu de programare, cont sau experiență anterioară cu MCP pentru
exercițiul conceptual.

**Durată estimată:** 20–40 de minute, fără a include configurarea și descărcările. Citiți
arhitectura, primitivele serverului, fluxul de informații și concluziile, apoi
parcurgeți exercițiul. Detaliile protocolului și codul specific limbajelor sunt
materiale de referință opționale; reveniți la ele după prima lecție despre servere.

## Termeni de cunoscut

- **Protocol:** reguli convenite pentru schimbul de mesaje.
- **Gazdă:** aplicația pe care o folosiți. Clientul său **client** trimite mesaje MCP către un
  **server**, un program care oferă funcționalități.
- **Transport:** modul în care circulă mesajele. Intrarea standard/ieșirea (stdio) conectează
  procese locale; HTTP Streamable trimite mesaje prin HTTP.
- **JSON-RPC:** un format pentru solicitări și răspunsuri scrise în JSON. O
  **schemă** descrie structura și constrângerile datelor, cum ar fi intrările unui instrument.
- **Capacitate:** o funcționalitate acceptată. **Descoperire** permite unui client să afle ce acceptă un
  server; un **URI** este un identificator pentru o resursă.
- **Solicitare cu mai multe schimburi (MRTR):** o solicitare în care serverul returnează un rezultat care necesită
  date de intrare, iar clientul poate reîncerca folosind datele solicitate.

## Obiective-cheie de învățare

La finalul acestei lecții, veți putea:

- Înțelege arhitectura client-server MCP.
- Identifica rolurile și responsabilitățile gazdelor, clienților și serverelor.
- Analiza funcționalitățile de bază care fac din MCP un strat flexibil de integrare.
- Afla cum circulă informațiile în ecosistemul MCP.
- Descrie o solicitare sigură către un instrument și vă puteți verifica înțelegerea cu ajutorul unui exemplu.

## Arhitectura MCP: o analiză aprofundată

Ecosistemul MCP se bazează pe un model client-server. Această structură modulară permite aplicațiilor AI să interacționeze eficient cu instrumente, baze de date, API-uri și resurse contextuale. Să împărțim această arhitectură în componentele sale de bază.

În esență, MCP urmează o arhitectură client-server în care o aplicație gazdă se poate conecta la mai multe servere:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **Gazde MCP**: Programe precum VSCode, Claude Desktop, IDE-uri sau instrumente AI care doresc să acceseze date prin MCP
- **Clienți MCP**: Componente de protocol care mențin o relație logică
  cu un server; solicitările MCP `2026-07-28` nu depind de o singură
  conexiune sau sesiune persistentă
- **Servere MCP**: Programe ușoare, fiecare dintre acestea expunând anumite capacități prin Model Context Protocol standardizat
- **Surse de date locale**: Fișierele, bazele de date și serviciile de pe computerul dvs., la care serverele MCP pot accesa în siguranță
- **Servicii la distanță**: Sisteme externe disponibile pe internet, la care serverele MCP se pot conecta prin API-uri.

Specificația MCP este un standard în evoluție, cu versiuni datate
(formatul YYYY-MM-DD). Versiunea stabilă actuală a protocolului este **2026-07-28**
(verificată la 3 decembrie 2026). Consultați
[specificația protocolului 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Versiunea actuală:** MCP `2026-07-28` face ca protocolul să nu păstreze starea la
> nivelul de transport, eliminând `initialize` negocierea inițială și ID-urile de
> sesiune la nivelul protocolului. De asemenea, formalizează un cadru pentru extensii și marchează drept învechite
> Roots, Sampling și Logging în favoarea unor modele mai noi. Consultați
> [Ce s-a schimbat în MCP: Specificația 2026-07-28](./mcp-2026-07-28.md)
> pentru o explicație și îndrumări privind migrarea. Exemplele de cod opționale de mai jos
> vizează `2026-07-28`; lecția despre versiune prezintă comparația istorică.

### 1. Gazde

În Model Context Protocol (MCP), **gazdele** sunt aplicații AI care servesc drept interfață principală prin care utilizatorii interacționează cu protocolul. Gazdele coordonează mai multe servere MCP prin clienți dedicați, câte o relație logică de client pentru fiecare server. Exemple de gazde:

- **Aplicații AI**: Claude Desktop, Visual Studio Code, Claude Code
- **Medii de dezvoltare**: IDE-uri și editoare de cod cu integrare MCP  
- **Aplicații personalizate**: Agenți și instrumente AI create pentru scopuri specifice

**Gazdele** sunt aplicații care coordonează interacțiunile cu modelele AI. Acestea:

- **Orchestrează modelele AI**: Execută sau utilizează LLM-uri pentru a genera răspunsuri și a coordona fluxurile de lucru AI
- **Gestionează relațiile cu clienții**: Creează și gestionează un client MCP pentru fiecare
  server utilizat de gazdă
- **Controlează interfața utilizatorului**: Gestionează fluxul conversației, interacțiunile utilizatorilor și prezentarea răspunsurilor  
- **Aplică măsurile de securitate**: Controlează permisiunile, constrângerile de securitate și autentificarea
- **Gestionează consimțământul utilizatorului**: Gestionează aprobarea utilizatorului pentru partajarea datelor și executarea instrumentelor

### 2. Clienți

**Clienții** sunt componente de protocol create de o gazdă pentru anumite
servere. Este o relație logică unu-la-unu, nu o cerință pentru o
conexiune persistentă la rețea. În MCP `2026-07-28`, fiecare solicitare este
autonomă și poate fi gestionată de orice instanță de server.

**Clienții** sunt componente de conectare din aplicația gazdă. Acestea:

- **Comunicarea prin protocol**: Trimit solicitări JSON-RPC 2.0, precum `tools/call`, `resources/read`, și `prompts/get`; mesajul de chat al unui utilizator nu este în sine o solicitare MCP
- **Descoperirea capacităților**: Folosesc `server/discover` pentru a afla versiunile de protocol, capacitățile și extensiile
  acceptate de server
- **Executarea instrumentelor**: Trimit apeluri către instrumente autorizate de gazdă și returnează rezultatele acestora gazdei
- **Actualizări în timp real**: Se înscriu pentru notificările de modificare acceptate, folosind `subscriptions/listen`
- **Procesarea răspunsurilor**: Decodifică rezultatele protocolului; gazda decide ce ajunge la model și la interfața utilizatorului

### 3. Servere

**Serverele** sunt programe care furnizează context, instrumente și capacități clienților MCP. Acestea pot fi executate local (pe același computer cu gazda) sau la distanță (pe platforme externe), fiind responsabile de gestionarea solicitărilor clienților și de furnizarea de răspunsuri structurate. Serverele expun funcționalități specifice prin Model Context Protocol standardizat.

**Serverele** sunt servicii care furnizează context și capacități. Acestea:

- **Înregistrarea funcționalităților**: Înregistrează și expun primitivele disponibile (resurse, prompturi, instrumente) clienților
- **Procesarea solicitărilor**: Primesc și execută apeluri către instrumente, solicitări de resurse și solicitări de prompturi de la clienți
- **Furnizarea contextului**: Furnizează informații contextuale și date pentru a îmbunătăți răspunsurile modelului
- **Gestionarea stării**: Mențin starea aplicației prin identificatori expliciți transmiși
  în solicitări, când este necesar; MCP `2026-07-28` nu are sesiuni la nivelul protocolului
- **Notificări în timp real**: Trimit notificări de modificare numai clienților care s-au înscris prin `subscriptions/listen`; progresul asociat unei solicitări rămâne în fluxul de răspuns al solicitării inițiale

Oricine poate dezvolta servere pentru a extinde capacitățile modelelor cu funcționalități specializate, iar acestea acceptă atât implementări locale, cât și la distanță.

### 4. Primitivele serverului

Serverele din Model Context Protocol (MCP) oferă trei **primitive** de bază, care definesc elementele fundamentale pentru interacțiuni bogate între clienți, gazde și modele lingvistice. Aceste primitive specifică tipurile de informații contextuale și acțiuni disponibile prin protocol.

Serverele MCP pot expune orice combinație dintre următoarele trei primitive de bază:

#### Resurse

**Resursele** sunt surse de date care furnizează informații contextuale aplicațiilor AI. Acestea reprezintă conținut static sau dinamic care poate îmbunătăți înțelegerea și procesul decizional al modelului:

- **Date contextuale**: Informații structurate și context pentru utilizarea de către modelul AI
- **Baze de cunoștințe**: Depozite de documente, articole, manuale și lucrări de cercetare
- **Surse de date locale**: Fișiere, baze de date și informații despre sistemul local  
- **Date externe**: Răspunsuri API, servicii web și date de la sisteme la distanță
- **Conținut dinamic**: Date în timp real care se actualizează în funcție de condițiile externe

Resursele sunt identificate prin URI-uri și pot fi descoperite prin `resources/list` și preluate prin metodele `resources/read` :

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Aceste URI-uri sunt identificatori ilustrativi, nu solicitări de accesare a sistemelor respective.
Resursele parametrizate sunt anunțate prin `resources/templates/list`.
Gazda alege conținutul resursei pe care îl include în contextul modelului.

#### Prompturi

**Prompturile** sunt șabloane reutilizabile care ajută la structurarea interacțiunilor cu modelele lingvistice. Acestea oferă modele standardizate de interacțiune și fluxuri de lucru bazate pe șabloane:

- **Interacțiuni bazate pe șabloane**: Mesaje prestructurate și începuturi de conversație
- **Șabloane de flux de lucru**: Secvențe standardizate pentru sarcini și interacțiuni uzuale
- **Exemple few-shot**: Șabloane bazate pe exemple pentru instruirea modelului
- **Instrucțiuni selectate de gazdă**: Șabloane pe care gazda le poate include în contextul modelului; nu permit serverului să suprascrie instrucțiunile de sistem ale gazdei
- **Șabloane dinamice**: Prompturi parametrizate care se adaptează la anumite contexte

Prompturile acceptă înlocuirea variabilelor și pot fi descoperite prin `prompts/list` și preluate cu `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Acesta este un text ilustrativ de șablon, nu un mesaj MCP transmis prin protocol și nici o sintaxă de
interpolare obligatorie. Serverul implementează substituirea argumentelor; de regulă, utilizatorul
alege promptul prin intermediul gazdei.

#### Instrumente

**Instrumentele** sunt funcții executabile pe care un model le poate propune spre utilizare. Gazda aplică verificările de politică și consimțământ, apoi clientul său MCP trimite invocarea către server. Instrumentele reprezintă „verbele” ecosistemului MCP:

- **Funcții executabile**: Operații distincte pe care modelele le pot invoca cu parametri specifici
- **Integrarea cu sisteme externe**: Apeluri API, interogări de baze de date, operații asupra fișierelor, calcule
- **Identitate unică**: Fiecare instrument are un nume, o descriere și o schemă de parametri distincte
- **Intrări structurate/I**: Instrumentele acceptă parametri validați și returnează răspunsuri structurate și tipizate
- **Capacități de acțiune**: Permit modelelor să efectueze acțiuni în lumea reală și să preia date actualizate

Instrumentele sunt definite cu JSON Schema pentru validarea parametrilor și descoperite prin `tools/list` și executate prin `tools/call`. Instrumentele pot include și **pictograme** ca metadate suplimentare pentru o prezentare îmbunătățită în interfața utilizatorului.

**Adnotări ale instrumentelor**: Instrumentele acceptă adnotări comportamentale (de exemplu, `readOnlyHint`, `destructiveHint`) care descriu comportamentul intenționat. Acestea sunt indicii care nu sunt de încredere, nu acordă permisiuni și nu dovedesc că un instrument este sigur.

Această definiție conceptuală a unui instrument reprezintă date de protocol, nu un apel de înregistrare SDK:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

Serverul validează argumentele și aplică valorile implicite pentru argumentele omise în
implementarea sa; o adnotare JSON Schema `default` nu completează valorile.
Când adaptați instrumentele MCP pentru un furnizor de modele, păstrați schema completă,
`inputSchema`inclusiv `$defs`, referințele și cuvintele-cheie de compunere. Nu o
reconstruiți doar din `properties` și `required`. Dacă furnizorul nu
acceptă o funcționalitate a schemei, semnalați această limitare, în loc să eliminați tacit
constrângerile. Păstrați validarea pe server chiar și atunci când gazda validează și ea.
Consultați, în final, [regulile pentru schemele instrumentelor](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Primitivele clientului

În Model Context Protocol (MCP), **clienții** pot expune primitive care permit serverelor să solicite capabilități suplimentare de la aplicația gazdă. Aceste primitive de pe partea clientului permit implementări de server mai bogate și interactive, care pot accesa capabilitățile modelelor AI și interacțiunile cu utilizatorii.

### Sampling

> **Depreciat în MCP `2026-07-28`:** Sampling rămâne disponibil pentru
> compatibilitate, dar implementările noi ar trebui să se integreze direct cu API-ul unui furnizor
> LLM. Poate fi eliminat în prima revizie a specificației
> publicată la sau după 28 iulie 2027. Consultați
> [Ce s-a schimbat în MCP: Specificația 2026-07-28](./mcp-2026-07-28.md).

**Sampling** permite serverelor să solicite completări de la modelul lingvistic al aplicației AI a clientului. Această primitivă permite serverelor să acceseze capacitățile LLM fără a include propriile dependențe de model:

- **Acces independent de model**: Serverele pot solicita completări fără a include SDK-uri LLM sau a gestiona accesul la modele
- **AI cu domeniu de aplicare limitat la solicitare**: Un server poate solicita o completare în timp ce gestionează o solicitare acceptată de client, sub rezerva politicii gazdei
- **Interacțiuni LLM recursive**: Acceptă scenarii complexe în care serverele au nevoie de asistență AI pentru procesare
- **Generarea de conținut dinamic**: Permite serverelor să creeze răspunsuri contextuale folosind modelul gazdei
- **Acceptarea apelurilor către instrumente**: Serverele pot include `tools` și `toolChoice` parametri pentru a permite modelului clientului să invoce instrumente în timpul procesului de sampling

În această revizie, samplingul compatibil încorporează `sampling/createMessage` în
un `InputRequiredResult`; nu este un RPC independent de la server la client.

### Roots

> **Depreciat în MCP `2026-07-28`:** Roots rămâne disponibil pentru
> compatibilitate, dar implementările noi ar trebui să transmită directoare sau fișiere prin
> eligibile pentru eliminare în prima revizie a specificației lansată la data de
> 28 iulie 2027 sau ulterior. Consultați
> Ce s-a schimbat în MCP: specificația din 2026-07-28
> [Ce s-a schimbat în MCP: specificația din 2026-07-28](./mcp-2026-07-28.md).

**Roots** oferă o modalitate standardizată prin care clienții pot identifica locațiile din sistemul de fișiere
relevante pentru servere:

- **Indicii privind sistemul de fișiere**: Identifică directoarele și fișierele relevante pentru solicitare
- **Autorizare separată**: Nu acordă acces și nu impune o limită de securitate
- **Capacitate per solicitare**: Clienții anunță compatibilitatea cu Roots în metadatele solicitării
- **Identificare bazată pe URI**: Roots folosesc `file://` URI-uri pentru a identifica directoarele și fișierele accesibile

În MCP `2026-07-28`, un server solicită rădăcinile `roots/list` prin intermediul unui
`InputRequiredResult` în timp ce procesează o solicitare acceptată a clientului. Clientul
returnează rădăcinile atunci când reîncearcă solicitarea inițială.

### Solicitarea de informații

**Solicitarea de informații** le permite serverelor să ceară utilizatorilor informații suplimentare sau confirmarea acestora prin interfața clientului:

- **Solicitări de informații de la utilizator**: Serverele pot cere informații suplimentare atunci când sunt necesare pentru executarea unui instrument
- **Dialoguri de confirmare**: Solicită aprobarea utilizatorului pentru operațiuni sensibile sau cu impact semnificativ
- **Fluxuri de lucru interactive**: Le permit serverelor să creeze interacțiuni cu utilizatorul, pas cu pas
- **Colectarea dinamică a parametrilor**: Colectează parametrii lipsă sau opționali în timpul executării unui instrument

Solicitarea de informații folosește metoda `elicitation/create` în cadrul unui
`InputRequiredResult` pentru a colecta informații de la utilizator prin interfața clientului.
Gazda trebuie să anunțe capacitatea relevantă de solicitare a informațiilor. Poate refuza
sau anula, iar serverul nu trebuie să presupună că va avea loc o reîncercare. Solicitarea de informații prin formular
nu trebuie să colecteze parole, tokenuri sau alte date de autentificare sensibile.

**Solicitarea de informații în modul URL**: Serverele pot solicita o interacțiune web în afara benzii.
Gazda prezintă destinația pentru ca utilizatorul să o examineze; finalizarea interacțiunii
nu constituie, în sine, o autorizare pentru efectuarea unei acțiuni fără legătură printr-un instrument. În această
revizie, clientul află rezultatul reîncercând solicitarea inițială, nu
prin intermediul `notifications/elicitation/complete`.

### Jurnalizarea

> **Învechit în MCP `2026-07-28`:** Jurnalizarea rămâne disponibilă pentru
> compatibilitate, dar noile implementări ar trebui să folosească `stderr` cu stdio și
> OpenTelemetry pentru observabilitate structurată. Jurnalizarea este eligibilă pentru eliminare
> în prima revizie a specificației lansată la data de 28 iulie 2027 sau ulterior. Consultați
> [Ce s-a schimbat în MCP: specificația din 2026-07-28](./mcp-2026-07-28.md).

**Jurnalizarea** le permite serverelor să trimită clienților mesaje de jurnal structurate pentru depanare, monitorizare și vizibilitate operațională:

- **Asistență pentru depanare**: Le permite serverelor să furnizeze jurnale detaliate de execuție pentru depanare
- **Monitorizare operațională**: Trimite clienților actualizări de stare și indicatori de performanță
- **Raportarea erorilor**: Furnizează context detaliat despre erori și informații de diagnosticare
- **Jurnale de audit**: Creează jurnale complete privind operațiunile și deciziile serverului

Jurnalizarea pentru compatibilitate necesită `io.modelcontextprotocol/logLevel` în
solicitarea inițială; fără aceasta `_meta`; serverul nu trebuie să emită
`notifications/message`. `logging/setLevel` a fost eliminat. Nu scrieți niciodată jurnalele de diagnosticare
în stdout-ul unui server stdio, care este rezervat mesajelor de protocol.

## Fluxul de informații în MCP

Model Context Protocol (MCP) definește un flux structurat de informații între gazde, clienți, servere și modele. Înțelegerea acestui flux ajută la clarificarea modului în care sunt procesate solicitările utilizatorilor și a integrării instrumentelor și datelor externe în răspunsurile modelului.

- **Gazda creează un client**
  Gazda creează un client de protocol pentru un server folosind stdio sau Streamable HTTP, cele două transporturi standard. Transporturile personalizate necesită un acord explicit; WebSocket nu este un transport MCP standard.

- **Descoperirea versiunii și a capacităților**
  Clientul poate apela `server/discover` pentru a afla versiunile și capacitățile acceptate de server. Fiecare solicitare include versiunea și capacitățile clientului în `_meta`; nicio negociere de inițializare nu stabilește o sesiune.

- **Solicitarea utilizatorului**  
  Utilizatorul interacționează cu gazda (de exemplu, introducând un prompt sau o comandă). Gazda coordonează conversația cu modelul; clientul MCP nu înlocuiește gazda și nu apelează modelul în numele acesteia.

- **Utilizarea unei resurse sau a unui instrument**  
  - Clientul poate solicita serverului context sau resurse suplimentare (precum fișiere, înregistrări din baze de date sau articole din baze de cunoștințe) pentru a îmbogăți înțelegerea modelului.
  - Dacă modelul propune un instrument (de exemplu, pentru a prelua date sau a efectua un calcul), gazda verifică permisiunile și orice aprobare necesară înainte ca clientul să trimită serverului numele și argumentele.

- **Executarea pe server**  
  Serverul primește solicitarea privind resursa sau instrumentul, execută operațiunile necesare (precum rularea unei funcții, interogarea unei baze de date sau preluarea unui fișier), apoi returnează rezultatele clientului într-un format structurat.

- **Generarea răspunsului**  
  Clientul returnează rezultatul protocolului gazdei. Gazda tratează conținutul serverului ca date de neîncredere și decide ce să includă în interacțiunea cu modelul.

- **Prezentarea rezultatului**  
  Gazda prezintă utilizatorului răspunsul modelului și rezultatele relevante ale instrumentelor sau resurselor. MCP nu standardizează API-ul furnizorului modelului sau interfața de utilizator a gazdei.

Acest flux permite MCP să susțină aplicații IA avansate, interactive și sensibile la context, conectând fără probleme modelele la instrumente și surse de date externe.

## Arhitectura și straturile protocolului

MCP este alcătuit din două straturi arhitecturale distincte care funcționează împreună pentru a oferi un cadru complet de comunicare:

### Stratul de date

Stratul **de date** implementează protocolul MCP de bază folosind **JSON-RPC 2.0** drept fundament. Acest strat definește structura mesajelor, semantica și tiparele de interacțiune:

#### Componente de bază

- **Protocolul JSON-RPC 2.0**: Toată comunicarea folosește formatul standardizat de mesaje JSON-RPC 2.0 pentru apeluri de metode, răspunsuri și notificări
- **Gestionarea versiunilor și descoperirea**: Declară versiunea protocolului și capacitățile clientului pentru fiecare solicitare; `server/discover` expune compatibilitatea serverului
- **Primitive ale serverului**: Le permite serverelor să ofere funcționalități de bază prin instrumente, resurse și prompturi
- **Intrare de la client**: Folosește MRTR pentru solicitarea de informații de la utilizator (solicitând informații suplimentare); Sampling și Roots rămân funcții de compatibilitate învechite
- **Notificări**: Separă abonamentele opționale la modificări de progresul asociat solicitărilor

#### Caracteristici cheie

- **Negocierea versiunii protocolului**: Folosește versionarea bazată pe dată (AAAA-LL-ZZ) pentru a asigura compatibilitatea
- **Descoperirea capacităților**: Clienții pot descoperi capacitățile serverului și le pot declara pe ale lor în fiecare solicitare
- **Starea explicită a aplicației**: Starea este adresată prin argumente obișnuite, cum ar fi un identificator de coș emis de server, nu prin sesiuni de protocol ascunse; un identificator nu înlocuiește niciodată autorizarea

### Stratul de transport

Stratul **de transport** gestionează canalele de comunicare, încadrarea mesajelor și autentificarea între participanții MCP:

#### Mecanisme de transport acceptate

1. **Transport STDIO**:
   - Folosește mesaje JSON-RPC delimitate prin newline la intrarea standard/și la ieșirea standard pentru comunicarea directă între procese
   - Potrivit pentru procese locale de pe aceeași mașină, fără un ascultător HTTP
   - Folosit frecvent pentru implementările locale ale serverelor MCP

2. **Transport Streamable HTTP**:
   - Folosește HTTP POST pentru mesajele de la client la server  
   - Returnează fie JSON, fie evenimente trimise de server, cu domeniu de aplicare limitat la solicitare (SSE) ca răspuns, un flux de evenimente prin HTTP; clienții HTTP trebuie să le accepte pe ambele
   - Permite comunicarea cu servere la distanță prin rețele
   - Folosește specificația de autorizare OAuth a MCP pentru servere protejate la distanță
   - Nu are un flux de evenimente GET autonom; modificările opționale folosesc un flux de răspuns `subscriptions/listen` POST

#### Abstractizarea transportului

Stratul de transport abstractizează detaliile de comunicare față de stratul de date, permițând folosirea aceluiași format de mesaje JSON-RPC 2.0 pentru toate mecanismele de transport. Această abstractizare le permite aplicațiilor să treacă fără probleme de la servere locale la servere la distanță.

### Considerații privind securitatea

Implementările MCP trebuie să respecte mai multe principii esențiale de securitate pentru a asigura interacțiuni sigure și de încredere în toate operațiunile protocolului:

- **Consimțământul și controlul utilizatorului**: Utilizatorii trebuie să își dea consimțământul explicit înainte de accesarea datelor sau de efectuarea operațiunilor. Ei trebuie să aibă control clar asupra datelor partajate și acțiunilor autorizate, cu ajutorul unor interfețe intuitive pentru examinarea și aprobarea activităților.

- **Confidențialitatea datelor**: Datele utilizatorilor trebuie expuse numai cu consimțământ explicit și protejate prin controale de acces adecvate. Implementările MCP trebuie să prevină transmiterea neautorizată a datelor și să asigure păstrarea confidențialității pe parcursul tuturor interacțiunilor.

- **Siguranța instrumentelor**: Faceți vizibile instrumentele disponibile și invocările lor, permiteți utilizatorilor să le refuze și confirmați operațiunile sensibile sau cu consecințe importante. MCP nu impune un dialog separat de confirmare pentru fiecare apel. Autorizarea la nivelul serverului rămâne obligatorie chiar dacă gazda a aprobat apelul.

Acestea sunt responsabilități de implementare, nu garanții oferite doar prin
utilizarea MCP. Pentru HTTP, validați `Origin`, asociați ascultătorii locali de dezvoltare cu
interfața loopback și autentificați solicitările protejate. Consultați
[cerințele de securitate pentru transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Exemple de cod: componente cheie

Aceste servere stdio complete expun un `add` instrument. Exemplul de aritmetică rămâne
determinist: nu sunt necesare API meteo, acreditări sau un cont la un furnizor de modele.
Fiecare SDK gestionează încadrarea mesajelor, descoperirea, metadatele per solicitare și anvelopele rezultatelor.
Folosiți un client configurat pentru MCP `2026-07-28`, nu un client doar pentru `initialize`-
Acestea sunt implementări de referință, nu condiții prealabile pentru exercițiul conceptual. Pentru o configurare ghidată, rulați
în schimb
[lecția despre primul server](../03-GettingStarted/01-first-server/README.md) ;
aceasta oferă mediul și fluxul de lucru pentru testare.

### .NET: atribute și injecție de dependențe

Cu .NET SDK 10, creați un proiect de consolă și adăugați pachetele fixate la versiune:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Înlocuiți `Program.cs` cu:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Compilați cu `dotnet build`. Configurați clientul MCP să lanseze `dotnet` cu
calea compilată `ConceptsServer.dll` drept argument. Folosiți DLL-ul compilat
în loc de `dotnet run` pentru ca rezultatul compilării să nu poată corupe stdout.
Atributele descriu instrumentul; gazda generică .NET îl înregistrează și gestionează
oprirea procesului serverului. Această abstractizare de găzduire .NET nu este gazda IA
descrisă mai devreme în lecție.
Versiunea explicită a protocolului respinge inițializarea veche.

Surse: [Ghidul de pornire rapidă al SDK-ului C# SDK v2.4.0](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
și [opțiunea versiunii protocolului](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: funcționalități moderne ale serverului

SDK-ul Java separă protocolul modern în
`io.modelcontextprotocol.modern`. O funcționalitate de instrument furnizează atât o operație de listare
cât și o căutare după nume; transportul deservește protocolul fără o negociere de
inițializare.

Cu JDK 25 și Maven, creați un director de proiect gol și plasați în el
`pom.xml` următorul fișier:

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Creați directoarele `src/main/java` în proiect, apoi salvați acest fișier ca
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Compilați clasa și copiați dependențele de execuție:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Configurați clientul să lanseze `java` cu argumentele `-cp`,
`target/classes;target/dependency/*`și `AddServer`, folosind directorul proiectului
drept director de lucru. Pe Linux și macOS, folosiți `:` în loc de
`;` ca separator al căii de clasă. Funcționalitatea validează argumentele înainte de rularea
handlerului. Mențineți procesul activ cu `start().block()` până la închiderea stdin.

Pentru un proiect Java bazat pe un cadru și instrucțiuni de compilare, folosiți
[soluția Java pentru primul server](../03-GettingStarted/01-first-server/solution/java/README.md).
Surse: [implementarea de referință a serverului stdio modern](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
și [funcționalitatea de instrument validată](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: indicii de tip și decoratori

Folosiți Python 3.13.17 și pachetul oficial `mcp` în locul pachetului terț separat
care se numește `fastmcp` :

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Rulați comanda de instalare cu o versiune recentă de pip care acceptă `--python`, sau
activați `.venv` și rulați `python -m pip install "mcp==2.3.0"`.
Salvați acest fișier ca `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Configurați clientul să lanseze interpretul Python din mediul virtual
cu calea absolută `server.py` . Indiciile de tip generează schema argumentelor;
decoratorul înregistrează funcția. Acest server acceptă solicitări moderne;
SDK-ul acceptă și clienți vechi, așadar configurați explicit clientul pentru
`2026-07-28` atunci când parcurgeți această lecție.

Sursă: [server minimal Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
și [implementarea serverului](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: scheme și o fabrică de servere

Folosiți Node.js 26.14.0. Într-un director gol, instalați pachetul modular
pentru server și Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Salvați acest fișier ca `server.mjs` (extensia `.mjs` activează modulele ES):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

Configurați clientul să lanseze `node` cu calea absolută `server.mjs` .
`registerTool` asociază o schemă validată cu implementarea acesteia.
`serveStdio` selectează comportamentul modern de servire; conectarea directă a unui server la
`StdioServerTransport` reprezintă calea veche în acest SDK, chiar dacă este configurată o versiune
. `legacy: "reject"` previne revenirea accidentală.

Surse: [Exemple de înregistrare pentru TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
și [punct de intrare stdio modern](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Încercați aceeași operație în mai multe limbaje

Dacă ați configurat deja un client modern, trimiteți `server/discover`, apoi `tools/list`și apelați `add`
cu `{"a": 2, "b": 3}`. Rezultatul ar trebui să reprezinte `5`. SDK-urile pot încadra un rezultat
primitiv în mod diferit, așadar inspectați `content` și, dacă este prezent,
`structuredContent` în loc să presupuneți că fiecare SDK returnează text identic.
Trimiteți și un argument nenumeric și confirmați că operația eșuează, în loc să producă o
sumă validă. Inspectați versiunile acceptate la descoperire și metadatele
efective ale solicitării: simpla existență a unui proces în execuție nu dovedește ce protocol oferă.

Toate cele patru servere inline folosesc stdio și așteaptă intrarea clientului; rularea unuia într-un
terminal obișnuit nu afișează un răspuns de chat. Păstrați stdout exclusiv
pentru mesajele MCP și folosiți stderr pentru diagnosticare. Dacă clientul nu poate porni
serverul, verificați executabilul, calea absolută către script sau DLL, directorul
de lucru și versiunea SDK instalată. Dacă descoperirea eșuează, verificați dacă
clientul folosește `2026-07-28` în locul vechiului handshake de inițializare.
Inspectați stderr-ul serverului, în loc să presupuneți că un proces în execuție
răspunde. Pentru un client cu ghid pas cu pas, consultați
[lecția despre clienți](../03-GettingStarted/02-client/README.md).

## Securitate și autorizare

MCP include mai multe concepte și mecanisme încorporate pentru gestionarea securității și autorizării pe tot parcursul protocolului:

1. **Controlul permisiunilor pentru instrumente**:  
  Clienții pot specifica instrumentele pe care le poate folosi un model pentru fiecare solicitare sau flux de lucru.
  Acest lucru reduce expunerea accidentală a modelului, dar nu reprezintă un control al
  accesului la nivelul serverului. Serverul trebuie să autorizeze independent apelantul pentru fiecare solicitare.

2. **Autentificare**:  
  Serverele remote protejate respectă specificația de autorizare OAuth MCP.
  Validați tokenurile bearer pentru resursa vizată și distingeți
  autentificarea (cine efectuează apelul) de autorizare (ce are voie să facă).

3. **Validare**:  
  Fiecare instrument definește tipurile și constrângerile așteptate, iar serverul trebuie să valideze
  argumentele înainte de execuție. Validarea schemei singură nu previne injecțiile:
  folosiți interogări parametrizate pentru bazele de date, API-uri sigure pentru subprocese și limite explicite
  pentru căile din implementare.

4. **Limitarea ratei**:  
  Pentru a preveni abuzurile și a asigura o utilizare echitabilă a resurselor serverului, serverele MCP pot
  implementa limitarea ratei pentru apelurile instrumentelor și accesul la resurse. Limitele pot fi
  aplicate per utilizator, acreditare, operație sau la nivel global.

Prin combinarea acestor mecanisme, MCP oferă o bază sigură pentru integrarea modelelor lingvistice cu instrumente și surse de date externe, oferind în același timp utilizatorilor și dezvoltatorilor un control granular asupra accesului și utilizării.

## Mesaje de protocol și fluxul de comunicare

Comunicarea MCP folosește mesaje structurate **JSON-RPC 2.0** pentru a facilita interacțiuni clare și fiabile între gazde, clienți și servere. Protocolul definește modele specifice de mesaje pentru diferite tipuri de operații:

### Tipuri de mesaje de bază

#### Metadatele solicitării și descoperirea

- **Metadate per solicitare**: Fiecare `2026-07-28` solicitare este autonomă.
  Versiunea protocolului și capabilitățile clientului din `_meta` sunt obligatorii. Identitatea clientului
  identitatea (`clientInfo`) este RECOMANDATĂ: exemplele din acest curs o trimit ca
  convenție și acceptă solicitări fără ea. Toate trei sunt afirmații declarate de
  client, nu autentificare; nu autorizați niciodată o solicitare pe baza
  lor. Etapa `identity-is-optional` din
  [transcrierea wire 3.17](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  testează acest lucru.
- **`server/discover` Solicitare**: Obține versiunile de protocol acceptate, identitatea
  serverului, capabilitățile și extensiile atunci când clientul are nevoie de ele.
- **Antete Streamable HTTP**: Solicitările HTTP includ `MCP-Protocol-Version` și
  `Mcp-Method`; `tools/call`, `resources/read`, precum și `prompts/get` includ și
  `Mcp-Name`, corespunzând valorii din corp, `name` sau resursei `uri`. Antetul protocolului
  trebuie să corespundă metadatelor versiunii din corp.

Handshake-ul `initialize`/`notifications/initialized` și ID-urile de sesiune la nivel de protocol aparțin
reviziilor anterioare ale protocolului și nu fac parte din MCP `2026-07-28`.

#### Mesaje de descoperire

- **`tools/list` Solicitare**: Descoperă instrumentele disponibile pe server
- **`resources/list` Solicitare**: Enumeră resursele disponibile (surse de date)
- **`prompts/list` Solicitare**: Obține șabloanele de prompt disponibile

#### Mesaje de execuție

- **`tools/call` Solicitare**: Execută un anumit instrument cu parametrii furnizați
- **`resources/read` Solicitare**: Obține conținutul unei anumite resurse
- **`prompts/get` Solicitare**: Preia un șablon de prompt cu parametri opționali

#### Solicitări de intrare inițiate de client

- **`elicitation/create`**: Serverul solicită informații de la utilizator prin interfața clientului
  în timp ce procesează o solicitare a clientului.
- **`sampling/createMessage`**: Solicitare de server depreciată pentru completarea unui LLM.
- **`roots/list`**: Solicitare de server depreciată pentru rădăcinile sistemului de fișiere ale clientului.

În `2026-07-28`, solicitările de intrare de la server la client folosesc modelul
`InputRequiredResult` cu mai multe mesaje dus-întors, în loc să se bazeze pe o sesiune persistentă.

#### Mesaje de notificare

Notificările de modificare necesită o solicitare `subscriptions/listen` acceptată, cu
filtrul corespunzător activat explicit și o confirmare. Acestea nu sunt difuzate
către fiecare client conectat:

- **`notifications/tools/list_changed`**: Serverul notifică clientul despre modificările instrumentelor
- **`notifications/resources/list_changed`**: Serverul notifică clientul despre modificările resurselor  
- **`notifications/prompts/list_changed`**: Serverul notifică clientul despre modificările prompturilor

Progresul asociat solicitării `notifications/progress` necesită un token de progres de la
client și rămâne asociat solicitării inițiale, nu fluxului de
abonare la modificări. Rezultatele finalizate și memorabile în cache pentru descoperire, enumerare și
citirea resurselor necesită `ttlMs` și `cacheScope`; folosiți valorile de
prospețime anunțate și izolați cache-urile private în funcție de contextul de autorizare, nu doar de
utilizator. Nu memorați în cache rezultatele intermediare MRTR sau rezultatele reîncercărilor care conțin
`inputResponses` sau `requestState`. Consultați
[abonamentele](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
și [memorizarea în cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Structura mesajelor

Toate mesajele MCP respectă formatul JSON-RPC 2.0 și includ:

- **Mesaje de solicitare**: Includ `id` și `method`; solicitările MCP moderne necesită și `params._meta`, deși JSON-RPC de bază consideră acest câmp `params` opțional
- **Mesaje de răspuns**: Includ `id` și fie `result` fie `error`  
- **Mesaje de notificare**: Includ `method` și, opțional, `params` (niciun `id` răspuns așteptat)

Obiectele rezultatului unei operații reușite necesită și `resultType`: `"complete"` pentru un rezultat final
sau `"input_required"` pentru un rezultat intermediar MRTR. Tratați lipsa câmpului
`resultType` ca `"complete"` fiind acceptabilă numai pentru un server care folosește o revizie anterioară a protocolului; un server din 2026-07-28 TREBUIE să îl trimită. Un client TREBUIE să considere invalidă o
valoare pe care nu o recunoaște. Erorile de protocol
`resultType` folosesc o eroare JSON-RPC
; în schimb, o eroare de execuție a instrumentului poate fi un rezultat de `error`instrument finalizat, cu
. Nu tratați niciuna dintre situații ca rezultat reușit. `isError: true`Această comunicare structurată asigură interacțiuni fiabile, trasabile și extensibile, care permit scenarii avansate precum actualizări în timp real, înlănțuirea instrumentelor și gestionarea robustă a erorilor.

Extensia Tasks

### În MCP

, Tasks este o extensie oficială, nu o funcționalitate experimentală de `2026-07-28`bază. Folosește un
redesenat `tasks/get`, `tasks/update`ciclu de viață, iar
`tasks/cancel` a fost eliminat. API-ul experimental `tasks/list` Tasks nu este compatibil retroactiv cu această extensie. Consultați
`2025-11-25` Ce s-a schimbat în MCP: specificația din 2026-07-28
[Tasks](./mcp-2026-07-28.md).

**oferă învelișuri de execuție persistente pentru preluarea amânată a rezultatelor și** urmărirea stării:
Operații de lungă durată

- **Urmăriți calcule costisitoare, automatizarea fluxurilor de lucru și procesarea pe loturi**: Rezultate amânate
- **Interogați starea sarcinii și preluați rezultatele la finalizarea operațiilor**: Urmărirea stării
- **Monitorizați progresul sarcinii prin stări definite ale ciclului de viață**: Operații în mai mulți pași
- **Permiteți fluxuri de lucru complexe care se desfășoară pe parcursul mai multor interacțiuni**: Tasks încadrează solicitările MCP standard pentru a permite modele de execuție asincronă pentru operații care nu se pot finaliza imediat.

Idei-cheie

## Arhitectură

- **MCP folosește o arhitectură client-server în care gazdele gestionează mai multe conexiuni ale clienților la servere**: Participanți
- **Ecosistemul include gazde**: aplicații AI (, clienți)conectori de protocol (și servere)furnizori de capabilități (Mecanisme de transport)
- **Comunicarea acceptă stdio**: local (și Streamable) HTTP
  remote (elimină fluxul de evenimente GET independent); `2026-07-28` Primitive de bază
- **Serverele expun instrumente**: funcții executabile (, resurse)surse de date (și prompturi)șabloane (Primitive ale clientului)
- **Elicitation permite introducerea datelor de către utilizator, în timp ce Sampling și**: Roots sunt păstrate doar ca funcționalități depreciate pentru compatibilitate
  Extensii
- **Extensia oficială Tasks oferă execuție persistentă**: prin învelișuri pentru operații de lungă durată
  Baza protocolului
- **Bazat pe JSON-RPC 2.0, cu versionare bazată pe date**: curentă:
  (Capabilități în timp real `2026-07-28`)
- **Acceptă abonamente explicite la modificări și notificări de progres asociate solicitărilor**: Securitatea pe primul loc
- **Consimțământul explicit al utilizatorului, protecția confidențialității datelor și transportul securizat sunt cerințe de bază**: Exercițiu

## Exersați fără să instalați nimic:

Un utilizator îi cere unui asistent să adune 2 și 3. Identificați gazda, clientul, serverul,

1. instrumentul, intrarea și rezultatul în acest scenariu.
   Numiți o acțiune pe care gazda ar trebui să o întreprindă înaintea unui apel de instrument cu consecințe importante.
2. Proiectați un instrument util în domeniul dumneavoastră. Scrieți-i numele, parametrii de intrare,
3. rezultatul așteptat și o situație în care un model l-ar putea sugera.
   Verificați-vă răspunsurile

**Aplicația asistentului este gazda, componenta sa MCP:** este clientul, iar programul calculator este serverul. Instrumentul său
instrument `add` primește
și `2` și returnează `3` . Gazda ar trebui să prezinte acțiunea și să solicite `5`confirmarea atunci când este sensibilă sau are consecințe importante; serverul trebuie
totuși să autorizeze solicitarea. Răspunsul pentru propriul instrument poate varia.
Ce urmează

---

## Continuați cu

revizia din 2026-07-28 [pentru a înțelege](./mcp-2026-07-28.md) modelul actual al solicitărilor și a recunoaște exemplele mai vechi. Apoi creați un
prim server
[. Lecția despre](../03-GettingStarted/01-first-server/README.md)securitate
[urmează secvența introductivă de exerciții practice](../02-Security/README.md) .
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->