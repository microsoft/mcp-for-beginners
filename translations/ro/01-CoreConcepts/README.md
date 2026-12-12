# Concepte de bază MCP: gazde, clienți și servere

**Precedentă:** [Introducere în MCP](../00-Introduction/README.md) ·
**Următoarea:** [Revizia din 2026-07-28](./mcp-2026-07-28.md)

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Concepte de bază MCP](../../../translated_images/ro/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Selectați imaginea de mai sus pentru a viziona videoclipul opțional al lecției. Acesta poate prezenta o
revizie anterioară a protocolului; folosiți această lecție pentru modelul actual de solicitare.

Modelul [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
oferă o modalitate standard prin care aplicațiile se conectează la instrumente externe și
date. Un model lingvistic de mari dimensiuni (LLM) poate sugera folosirea unui instrument, însă
aplicația decide dacă trimite solicitarea și ce informații partajează.

**Cerință preliminară:** Citiți [introducerea](../00-Introduction/README.md). Nu este necesar niciun
mediu de programare, cont sau experiență anterioară cu MCP pentru
exercițiul conceptual.

**Durată estimată:** 20–40 de minute, fără a include configurarea și descărcările. Citiți
arhitectura, primitivele serverului, fluxul de informații și concluziile principale, apoi
parcurgeți exercițiul. Detaliile protocolului și codul specific limbajelor sunt
materiale de referință opționale; reveniți la ele după prima lecție despre servere.

## Termeni de cunoscut

- **Protocol:** reguli convenite pentru schimbul de mesaje.
- **Gazdă:** aplicația pe care o folosiți. Clientul său **client** trimite mesaje MCP către un
  **server**, un program care oferă funcționalități.
- **Transport:** modul în care circulă mesajele. Intrarea standard/ieșirea (stdio) conectează
  procese locale; HTTP cu fluxuri transmite mesaje prin HTTP.
- **JSON-RPC:** un format pentru solicitări și răspunsuri scrise în JSON. O
  **schemă** descrie forma și constrângerile datelor, cum ar fi intrările instrumentelor.
- **Capacitate:** o funcționalitate acceptată. **Descoperire** permite unui client să afle ce acceptă un
  server; un **URI** este un identificator pentru o resursă.
- **Solicitare cu mai multe dus-întors (MRTR):** o solicitare la care serverul returnează un rezultat
  care necesită introducerea unor date, iar clientul poate reîncerca folosind datele solicitate.

## Obiective-cheie de învățare

La sfârșitul acestei lecții, veți putea:

- Să înțelegeți arhitectura client-server MCP.
- Să identificați rolurile și responsabilitățile gazdelor, clienților și serverelor.
- Să analizați funcționalitățile de bază care fac din MCP un nivel flexibil de integrare.
- Să aflați cum circulă informațiile în ecosistemul MCP.
- Să descrieți o solicitare sigură către un instrument și să vă verificați înțelegerea cu un exemplu.

## Arhitectura MCP: o analiză mai aprofundată

Ecosistemul MCP se bazează pe un model client-server. Această structură modulară permite aplicațiilor AI să interacționeze eficient cu instrumente, baze de date, API-uri și resurse contextuale. Să analizăm componentele de bază ale acestei arhitecturi.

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
  cu un server; solicitările MCP `2026-07-28` nu depind de o singură conexiune sau sesiune
  persistentă
- **Servere MCP**: Programe ușoare, fiecare dintre ele oferind capabilități specifice prin Model Context Protocol standardizat
- **Surse de date locale**: Fișierele, bazele de date și serviciile de pe computerul dvs. la care serverele MCP pot accesa în siguranță
- **Servicii la distanță**: Sisteme externe disponibile pe internet la care serverele MCP se pot conecta prin API-uri.

Specificația MCP este un standard în evoluție, cu versiuni datate în formatul
(AAAA-LL-ZZ). Versiunea stabilă actuală a protocolului este **2026-07-28**
(verificată la 3 decembrie 2026). Consultați
[specificația protocolului 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Versiunea actuală:** MCP `2026-07-28` face protocolul fără stare la nivelul
> transportului, eliminând `initialize` negocierea inițială și ID-urile de
> sesiune la nivel de protocol. De asemenea, formalizează un cadru Extensions și marchează drept învechite
> Roots, Sampling și Logging în favoarea unor modele mai noi. Consultați
> [Noutăți în MCP: specificația din 2026-07-28](./mcp-2026-07-28.md)
> pentru explicații și îndrumări privind migrarea. Exemplele de cod opționale de mai jos
> vizează `2026-07-28`; lecția despre versiune explică comparația istorică.

### 1. Gazde

În Model Context Protocol (MCP), **gazdele** sunt aplicații AI care servesc drept interfață principală prin care utilizatorii interacționează cu protocolul. Gazdele coordonează mai multe servere MCP prin clienți dedicați, câte o relație logică între client și server. Exemple de gazde:

- **Aplicații AI**: Claude Desktop, Visual Studio Code, Claude Code
- **Medii de dezvoltare**: IDE-uri și editoare de cod cu integrare MCP  
- **Aplicații personalizate**: Agenți și instrumente AI create special

**Gazdele** sunt aplicații care coordonează interacțiunile cu modelele AI. Acestea:

- **Coordonează modelele AI**: Execută modele LLM sau interacționează cu acestea pentru a genera răspunsuri și a coordona fluxuri de lucru AI
- **Gestionează relațiile cu clienții**: Creează și gestionează câte un client MCP pentru fiecare
  server folosit de gazdă
- **Controlează interfața cu utilizatorul**: Gestionează fluxul conversației, interacțiunile utilizatorului și prezentarea răspunsurilor  
- **Aplică măsurile de securitate**: Controlează permisiunile, constrângerile de securitate și autentificarea
- **Gestionează consimțământul utilizatorului**: Gestionează aprobarea utilizatorului pentru partajarea datelor și executarea instrumentelor

### 2. Clienți

**Clienții** sunt componente de protocol create de o gazdă pentru anumite
servere MCP. Aceasta este o relație logică unu-la-unu, nu o cerință pentru o
conexiune de rețea persistentă. În MCP `2026-07-28`fiecare solicitare este
autonomă și poate fi gestionată de orice instanță de server.

**Clienții** sunt componente de conectare din aplicația gazdă. Acestea:

- **Comunicarea prin protocol**: Trimit solicitări JSON-RPC 2.0, precum `tools/call`, `resources/read`, și `prompts/get`; mesajul de chat al utilizatorului nu este, în sine, o solicitare MCP
- **Descoperirea capabilităților**: Folosesc `server/discover` pentru a afla ce versiuni de protocol, capabilități și extensii acceptă un server
  și extensiile sale
- **Executarea instrumentelor**: Trimit apeluri către instrumente autorizate de gazdă și returnează rezultatele către gazdă
- **Actualizări în timp real**: Se abonează la notificările de modificare acceptate, folosind `subscriptions/listen`
- **Procesarea răspunsurilor**: Decodifică rezultatele protocolului; gazda decide ce ajunge la model și la interfața cu utilizatorul

### 3. Servere

**Serverele** sunt programe care oferă context, instrumente și capabilități clienților MCP. Acestea pot rula local (pe aceeași mașină ca gazda) sau la distanță (pe platforme externe)și au responsabilitatea de a gestiona solicitările clienților și de a furniza răspunsuri structurate. Serverele oferă funcționalități specifice prin Model Context Protocol standardizat.

**Serverele** sunt servicii care oferă context și capabilități. Acestea:

- **Înregistrarea funcționalităților**: Înregistrează și expun primitivele disponibile (resurse, prompturi, instrumente) clienților
- **Procesarea solicitărilor**: Primesc și execută apeluri către instrumente, solicitări de resurse și solicitări de prompturi de la clienți
- **Furnizarea contextului**: Furnizează informații contextuale și date pentru a îmbunătăți răspunsurile modelului
- **Gestionarea stării**: Mențin starea aplicației folosind identificatori expliciți transmiși
  în solicitări atunci când este necesar; MCP `2026-07-28` nu are sesiuni la nivel de protocol
- **Notificări în timp real**: Trimit notificări de modificare doar clienților care s-au abonat prin `subscriptions/listen`; progresul aferent unei solicitări rămâne în fluxul de răspuns al solicitării inițiale

Oricine poate dezvolta servere pentru a extinde capabilitățile modelelor cu funcționalități specializate, iar acestea acceptă atât implementarea locală, cât și pe cea la distanță.

### 4. Primitivele serverului

Serverele din Model Context Protocol (MCP) oferă trei primitive de bază **primitive** care definesc elementele fundamentale pentru interacțiuni complexe între clienți, gazde și modele lingvistice. Aceste primitive specifică tipurile de informații contextuale și acțiuni disponibile prin protocol.

Serverele MCP pot oferi orice combinație dintre următoarele trei primitive de bază:

#### Resurse

**Resursele** sunt surse de date care oferă informații contextuale aplicațiilor AI. Ele reprezintă conținut static sau dinamic care poate îmbunătăți înțelegerea și capacitatea de decizie a modelului:

- **Date contextuale**: Informații structurate și context destinate utilizării de către modelul AI
- **Baze de cunoștințe**: Depozite de documente, articole, manuale și lucrări de cercetare
- **Surse de date locale**: Fișiere, baze de date și informații despre sistemul local  
- **Date externe**: Răspunsuri API, servicii web și date din sisteme la distanță
- **Conținut dinamic**: Date în timp real care se actualizează în funcție de condițiile externe

Resursele sunt identificate prin URI-uri și acceptă descoperirea prin `resources/list` și preluarea prin metodele `resources/read` :

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Aceste URI-uri sunt identificatori ilustrativi, nu solicitări de accesare a acelor sisteme.
Resursele parametrizate sunt anunțate prin `resources/templates/list`.
Gazda alege ce conținut al resursei să includă în contextul modelului.

#### Prompturi

**Prompturile** sunt șabloane reutilizabile care ajută la structurarea interacțiunilor cu modelele lingvistice. Ele oferă tipare standardizate de interacțiune și fluxuri de lucru bazate pe șabloane:

- **Interacțiuni bazate pe șabloane**: Mesaje prestructurate și formule de început pentru conversații
- **Șabloane pentru fluxuri de lucru**: Secvențe standardizate pentru sarcini și interacțiuni obișnuite
- **Exemple few-shot**: Șabloane bazate pe exemple pentru instruirea modelului
- **Instrucțiuni selectate de gazdă**: Șabloane pe care gazda le poate include în contextul modelului; nu permit unui server să suprascrie instrucțiunile de sistem ale gazdei
- **Șabloane dinamice**: Prompturi parametrizate care se adaptează la contexte specifice

Prompturile acceptă substituirea variabilelor și pot fi descoperite prin `prompts/list` și preluate cu `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Acesta este un text de șablon ilustrativ, nu un mesaj transmis prin MCP și nici o sintaxă obligatorie de
interpolare. Serverul implementează substituirea argumentelor; utilizatorul
alege, de regulă, un prompt prin intermediul gazdei.

#### Instrumente

**Instrumentele** sunt funcții executabile pe care un model le poate propune spre utilizare. Gazda aplică verificări de politică și consimțământ, apoi clientul său MCP trimite apelul către server. Instrumentele reprezintă „verbele” ecosistemului MCP:

- **Funcții executabile**: Operații distincte pe care modelele le pot invoca folosind parametri specifici
- **Integrare cu sisteme externe**: Apeluri API, interogări ale bazelor de date, operații asupra fișierelor, calcule
- **Identitate unică**: Fiecare instrument are un nume, o descriere și o schemă de parametri distincte
- **I structurat/O**: Instrumentele acceptă parametri validați și returnează răspunsuri structurate și tipizate
- **Capacități de acțiune**: Permit modelelor să efectueze acțiuni în lumea reală și să preia date actualizate

Instrumentele sunt definite cu JSON Schema pentru validarea parametrilor și descoperite prin `tools/list` și executate prin `tools/call`. Instrumentele pot include și **pictograme** ca metadate suplimentare pentru o prezentare mai bună în interfața cu utilizatorul.

**Adnotările instrumentelor**: Instrumentele acceptă adnotări comportamentale (de exemplu, `readOnlyHint`, `destructiveHint`) care descriu comportamentul intenționat. Acestea sunt sugestii care nu sunt de încredere, nu acordări de permisiuni și nici dovezi de siguranță.

Această definiție conceptuală a unui instrument este o dată de protocol, nu un apel de înregistrare SDK:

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
La adaptarea instrumentelor MCP pentru un furnizor de modele, păstrați schema completă,
`inputSchema`inclusiv `$defs`, referințele și cuvintele-cheie de compunere. Nu o
reconstituiți doar din `properties` și `required`. Dacă furnizorul nu
acceptă o funcționalitate a schemei, semnalați această limitare în loc să eliminați constrângerile fără avertisment.
Păstrați validarea pe partea serverului chiar și atunci când gazda validează, la rândul ei.
Consultați regulile finale privind [schemele instrumentelor](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Primitivele clientului

În Model Context Protocol (MCP), **clienții** pot expune primitive care permit serverelor să solicite capabilități suplimentare de la aplicația gazdă. Aceste primitive de pe partea clientului permit implementări de servere mai complexe și interactive, care pot accesa capabilitățile modelelor AI și interacțiunile cu utilizatorul.

### Sampling

> **Depreciat în MCP `2026-07-28`:** Sampling rămâne disponibil pentru
> compatibilitate, dar implementările noi ar trebui să se integreze direct cu API-ul
> unui furnizor LLM. Poate fi eliminat în prima revizie a specificației
> publicată la sau după 28 iulie 2027. Consultați
> [Noutăți în MCP: specificația din 2026-07-28](./mcp-2026-07-28.md).

**Sampling** permite serverelor să solicite completări de la modelul lingvistic al aplicației AI a clientului. Această primitivă permite serverelor să acceseze capabilitățile LLM fără a integra propriile dependențe de model:

- **Acces independent de model**: Serverele pot solicita completări fără a include SDK-uri LLM sau a gestiona accesul la modele
- **AI limitată la solicitare**: Un server poate solicita o completare în timp ce gestionează o solicitare acceptată de client, în funcție de politica gazdei
- **Interacțiuni LLM recursive**: Acceptă scenarii complexe în care serverele au nevoie de asistență AI pentru procesare
- **Generare dinamică de conținut**: Permite serverelor să creeze răspunsuri contextuale folosind modelul gazdei
- **Accept pentru apelarea instrumentelor**: Serverele pot include `tools` și parametri `toolChoice` pentru a permite modelului clientului să invoce instrumente în timpul procesului de sampling

În această revizie, samplingul compatibil încorporează `sampling/createMessage` într-un
mesaj `InputRequiredResult`; nu este un apel RPC independent de la server către client.

### Roots

> **Depreciat în MCP `2026-07-28`:** Roots rămâne disponibil pentru
> compatibilitate, dar implementările noi ar trebui să transmită directoare sau fișiere prin
> parametrii instrumentelor, URI-uri de resurse sau configurația serverului. Roots pot fi eliminate
> în prima revizie a specificației publicată la sau după 28 iulie
> 2027. Consultă
> [Ce s-a schimbat în MCP: specificația din 2026-07-28](./mcp-2026-07-28.md).

**Roots** oferă clienților o modalitate standardizată de a identifica locațiile din
sistemul de fișiere relevante pentru servere:

- **Indicii despre sistemul de fișiere**: Identifică directoarele și fișierele relevante pentru solicitare
- **Autorizare separată**: Nu acordă acces și nu impun o limită de securitate
- **Capacitate per solicitare**: Clienții anunță suportul pentru Roots în metadatele solicitării
- **Identificare bazată pe URI**: Roots utilizează `file://` URI-uri pentru a identifica directoarele și fișierele accesibile

În MCP `2026-07-28`, un server solicită `roots/list` prin intermediul unui
`InputRequiredResult` în timp ce procesează o solicitare acceptată a clientului. Clientul
returnează roots atunci când reîncearcă solicitarea inițială.

### Elicitation

**Elicitation** permite serverelor să solicite informații suplimentare sau confirmarea utilizatorilor prin interfața clientului:

- **Solicitări de introducere a datelor de către utilizator**: Serverele pot cere informații suplimentare atunci când sunt necesare pentru executarea unui instrument
- **Dialoguri de confirmare**: Solicită aprobarea utilizatorului pentru operațiuni sensibile sau cu impact semnificativ
- **Fluxuri de lucru interactive**: Permite serverelor să creeze interacțiuni pas cu pas cu utilizatorul
- **Colectarea dinamică a parametrilor**: Colectează parametrii lipsă sau opționali în timpul executării unui instrument

Elicitation folosește metoda `elicitation/create` în cadrul unui
`InputRequiredResult` pentru a colecta date de la utilizator prin interfața clientului.
Gazda trebuie să anunțe capacitatea relevantă de elicitation. Poate refuza
sau anula, iar serverul nu trebuie să presupună că va avea loc o reîncercare. Elicitation prin formulare
nu trebuie să colecteze parole, tokenuri sau alte date de autentificare sensibile.

**Elicitation în modul URL**: Serverele pot solicita o interacțiune web în afara benzii.
Gazda prezintă destinația pentru examinarea utilizatorului; finalizarea acelei interacțiuni
nu constituie, prin ea însăși, o autorizare pentru efectuarea unei acțiuni neînrudite cu un instrument. În această
revizie, clientul află rezultatul reîncercând solicitarea inițială, nu
prin intermediul `notifications/elicitation/complete`.

### Logging

> **Depreciat în MCP `2026-07-28`:** Logging rămâne disponibil pentru
> compatibilitate, dar implementările noi ar trebui să folosească `stderr` cu stdio și
> OpenTelemetry pentru observabilitate structurată. Logging poate fi eliminat
> în prima revizie a specificației publicată la sau după 28 iulie 2027. Consultă
> [Ce s-a schimbat în MCP: specificația din 2026-07-28](./mcp-2026-07-28.md).

**Logging** permite serverelor să trimită mesaje de jurnal structurate către clienți pentru depanare, monitorizare și vizibilitate operațională:

- **Asistență pentru depanare**: Permite serverelor să furnizeze jurnale detaliate de execuție pentru depanare
- **Monitorizare operațională**: Trimite actualizări de stare și indicatori de performanță către clienți
- **Raportarea erorilor**: Furnizează context detaliat al erorilor și informații de diagnosticare
- **Jurnale de audit**: Creează jurnale cuprinzătoare ale operațiunilor și deciziilor serverului

Logging-ul pentru compatibilitate necesită `io.modelcontextprotocol/logLevel` în
solicitarea inițială `_meta`; în lipsa acesteia, serverul nu trebuie să emită
`notifications/message`. `logging/setLevel` a fost eliminat. Nu scrie niciodată jurnale de diagnosticare
în stdout-ul unui server stdio, rezervat mesajelor de protocol.

## Fluxul de informații în MCP

Model Context Protocol (MCP) definește un flux structurat de informații între gazde, clienți, servere și modele. Înțelegerea acestui flux ajută la clarificarea modului în care sunt procesate solicitările utilizatorilor și a modului în care instrumentele și datele externe sunt integrate în răspunsurile modelului.

- **Gazda creează un client**
  Gazda creează un client de protocol pentru un server, utilizând stdio sau Streamable HTTP, cele două transporturi standard. Transporturile personalizate necesită un acord explicit; WebSocket nu este un transport MCP standard.

- **Descoperirea versiunilor și capabilităților**
  Clientul poate apela `server/discover` pentru a afla versiunile și capabilitățile acceptate de server. Fiecare solicitare include versiunea și capabilitățile clientului în `_meta`; nicio negociere de inițializare nu stabilește o sesiune.

- **Solicitarea utilizatorului**  
  Utilizatorul interacționează cu gazda (de exemplu, introduce o solicitare sau o comandă). Gazda coordonează conversația cu modelul; clientul MCP nu înlocuiește gazda și nici nu apelează modelul în numele acesteia.

- **Utilizarea unei resurse sau a unui instrument**  
  - Clientul poate solicita context suplimentar sau resurse de la server (precum fișiere, înregistrări din baze de date sau articole din baze de cunoștințe) pentru a îmbogăți înțelegerea modelului.
  - Dacă modelul propune utilizarea unui instrument (de exemplu, pentru a prelua date sau a efectua un calcul), gazda verifică permisiunile și orice aprobare necesară înainte ca clientul să trimită serverului numele și argumentele.

- **Execuția serverului**  
  Serverul primește solicitarea de resursă sau de instrument, execută operațiunile necesare (precum rularea unei funcții, interogarea unei baze de date sau preluarea unui fișier)și returnează rezultatele clientului într-un format structurat.

- **Generarea răspunsului**  
  Clientul returnează rezultatul protocolului gazdei. Gazda tratează conținutul serverului ca date nefiabile și decide ce să includă în interacțiunea cu modelul.

- **Prezentarea rezultatului**  
  Gazda prezintă utilizatorului răspunsul modelului și rezultatele relevante ale instrumentelor sau resurselor. MCP nu standardizează API-ul furnizorului modelului și nici interfața cu utilizatorul a gazdei.

Acest flux permite MCP să susțină aplicații IA avansate, interactive și sensibile la context, conectând fără întreruperi modelele la instrumente și surse de date externe.

## Arhitectura și straturile protocolului

MCP este alcătuit din două straturi arhitecturale distincte, care lucrează împreună pentru a oferi un cadru complet de comunicare:

### Stratul de date

Stratul **de date** implementează protocolul MCP de bază folosind **JSON-RPC 2.0** ca fundament. Acest strat definește structura mesajelor, semantica și tiparele de interacțiune:

#### Componente de bază

- **Protocolul JSON-RPC 2.0**: Toată comunicarea folosește formatul standardizat de mesaje JSON-RPC 2.0 pentru apeluri de metode, răspunsuri și notificări
- **Versiuni și descoperire**: Declară versiunea protocolului și capabilitățile clientului pentru fiecare solicitare; `server/discover` expune suportul serverului
- **Primitivele serverului**: Permite serverelor să furnizeze funcționalități de bază prin instrumente, resurse și prompturi
- **Intrări ale clientului**: Utilizează MRTR pentru elicitation-ul utilizatorului (solicitarea de informații suplimentare); Sampling și Roots rămân funcții depreciate pentru compatibilitate
- **Notificări**: Separă abonamentele opționale la modificări de progresul asociat solicitărilor

#### Caracteristici cheie

- **Negocierea versiunii protocolului**: Folosește versiuni bazate pe dată (YYYY-MM-DD) pentru a asigura compatibilitatea
- **Descoperirea capabilităților**: Clienții pot descoperi capabilitățile serverului și le pot declara pe ale lor în fiecare solicitare
- **Stare explicită a aplicației**: Starea este adresată prin argumente obișnuite, precum un identificator de coș emis de server, nu prin sesiuni de protocol ascunse; un identificator nu înlocuiește niciodată autorizarea

### Stratul de transport

Stratul **de transport** gestionează canalele de comunicare, încadrarea mesajelor și autentificarea între participanții MCP:

#### Mecanisme de transport acceptate

1. **Transport STDIO**:
   - Folosește mesaje JSON-RPC delimitate prin linii noi în intrarea standard/și ieșirea standard pentru comunicarea directă între procese
   - Potrivit pentru procese locale pe aceeași mașină, fără un ascultător HTTP
   - Folosit frecvent pentru implementările locale de servere MCP

2. **Transport Streamable HTTP**:
   - Folosește HTTP POST pentru mesajele de la client la server  
   - Returnează fie JSON, fie evenimente trimise de server, cu domeniu limitat la solicitare (SSE) un flux de evenimente prin HTTP; clienții HTTP trebuie să le accepte pe ambele
   - Permite comunicarea cu servere la distanță prin rețele
   - Folosește specificația de autorizare OAuth a MCP pentru serverele la distanță protejate
   - Nu are un flux de evenimente GET independent; modificările la care s-a optat se folosesc de un flux de răspuns `subscriptions/listen` POST

#### Abstractizarea transportului

Stratul de transport abstractizează detaliile comunicării față de stratul de date, permițând folosirea aceluiași format de mesaj JSON-RPC 2.0 pentru toate mecanismele de transport. Această abstractizare permite aplicațiilor să comute fără întreruperi între servere locale și la distanță.

### Considerații privind securitatea

Implementările MCP trebuie să respecte câteva principii esențiale de securitate pentru a asigura interacțiuni sigure, fiabile și securizate în toate operațiunile protocolului:

- **Consimțământul și controlul utilizatorului**: Utilizatorii trebuie să-și dea consimțământul explicit înainte de accesarea datelor sau efectuarea operațiunilor. Ei ar trebui să aibă control clar asupra datelor partajate și acțiunilor autorizate, cu sprijinul unor interfețe intuitive pentru examinarea și aprobarea activităților.

- **Confidențialitatea datelor**: Datele utilizatorilor ar trebui expuse numai cu consimțământ explicit și trebuie protejate prin controale de acces adecvate. Implementările MCP trebuie să prevină transmiterea neautorizată a datelor și să asigure menținerea confidențialității în toate interacțiunile.

- **Siguranța instrumentelor**: Fă vizibile instrumentele disponibile și apelurile acestora, permite utilizatorilor să le refuze și confirmă operațiunile sensibile sau cu consecințe importante. MCP nu impune un dialog de confirmare separat pentru fiecare apel. Autorizarea la nivelul serverului rămâne obligatorie chiar dacă gazda a aprobat apelul.

Acestea sunt responsabilități de implementare, nu garanții oferite doar prin
utilizarea MCP. Pentru HTTP, validează `Origin`, leagă ascultătoarele locale de dezvoltare la
interfața loopback și autentifică solicitările protejate. Consultă
[cerințele de securitate pentru transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Exemple de cod: componente cheie

Aceste servere stdio complete expun un `add` instrument. Operațiile aritmetice păstrează exemplul
determinist: nu sunt necesare API-uri meteo, acreditări sau conturi la furnizori de modele.
Fiecare SDK gestionează încadrarea mesajelor, descoperirea, metadatele per solicitare și plicurile de rezultate.
Folosește un client configurat pentru MCP `2026-07-28`, nu un client `initialize`doar pentru
Acestea sunt implementări de referință, nu condiții preliminare pentru exercițiul
conceptual. Pentru o configurare ghidată, parcurge lecția
[primului server](../03-GettingStarted/01-first-server/README.md) în schimb;
aceasta furnizează mediul și fluxul de lucru pentru testare.

### .NET: atribute și injecția dependențelor

Cu .NET SDK 10, creează un proiect de consolă și adaugă pachetele fixate la versiuni:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Înlocuiește `Program.cs` cu:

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

Compilează cu `dotnet build`. Configurează clientul MCP să lanseze `dotnet` cu
calea către fișierul `ConceptsServer.dll` compilat ca argument. Folosește DLL-ul compilat
în loc de `dotnet run` pentru ca rezultatul compilării să nu polueze stdout.
Atributele descriu instrumentul; gazda generică .NET îl înregistrează și gestionează
oprirea procesului serverului. Această abstracție de găzduire .NET nu este gazda IA
descrisă mai devreme în lecție.
Versiunea explicită a protocolului respinge inițializarea moștenită.

Surse: [Pornire rapidă pentru SDK-ul# C v2.4.0](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
și [opțiunea versiunii protocolului](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: funcționalități moderne ale serverului

SDK-ul Java separă protocolul modern în
`io.modelcontextprotocol.modern`. O funcționalitate de instrument oferă atât o operațiune de listare
cât și o căutare după nume; transportul deservește protocolul fără o negociere de
inițializare.

Cu JDK 25 și Maven, creează un director de proiect gol și plasează acest
`pom.xml` fișier în el:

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

Creează directoarele `src/main/java` în proiect, apoi salvează acest fișier ca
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

Compilează clasa și copiază dependențele necesare la execuție:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Configurează clientul să lanseze `java` cu argumentele `-cp`,
`target/classes;target/dependency/*`și `AddServer`, folosind directorul
proiectului ca director de lucru. În Linux și macOS, folosește `:` în loc de
`;` ca separator pentru classpath. Funcționalitatea validează argumentele înainte ca
handlerul să ruleze. Menține procesul activ cu `start().block()` până când stdin se închide.

Pentru un proiect Java bazat pe un framework și instrucțiuni de compilare, folosește soluția
[Java pentru primul server](../03-GettingStarted/01-first-server/solution/java/README.md).
Surse: [fixture-ul modern de server stdio](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
și [funcționalitatea de instrument cu validare](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: adnotări de tip și decoratori

Folosește Python 3.13.17 și pachetul oficial `mcp` , nu pachetul separat
al unei terțe părți `fastmcp` :

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Rulează comanda de instalare cu o versiune recentă de pip care acceptă `--python`, sau
activează `.venv` și rulează `python -m pip install "mcp==2.3.0"`.
Salvează acest fișier ca `server.py`:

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

Configurează clientul să lanseze interpretorul Python din mediul virtual
cu calea absolută către `server.py` . Adnotările de tip generează schema argumentelor;
decoratorul înregistrează funcția. Acest server acceptă solicitări moderne;
SDK-ul acceptă și clienți moșteniți, așa că setează explicit clientul la
`2026-07-28` când parcurgi această lecție.

Sursă: [Serverul minimal Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
și [implementarea serverului](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: scheme și o fabrică de servere

Folosește Node.js 26.14.0. Într-un director gol, instalează pachetul modular pentru server
și Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Salvează acest fișier ca `server.mjs` (extensia `.mjs` activează modulele ES):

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

Configurează clientul să lanseze `node` cu calea absolută către `server.mjs` fișier.
`registerTool` asociază o schemă validată cu implementarea acesteia.
`serveStdio` selectează comportamentul modern de servire; conectarea directă a unui server la
`StdioServerTransport` este calea moștenită în acest SDK, chiar dacă este configurată o versiune
. `legacy: "reject"` previne revenirea accidentală.

Surse: [exemple de înregistrare pentru TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
și [punct de intrare modern pentru stdio](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Încercați aceeași operație în mai multe limbaje

Dacă ați configurat deja un client modern, trimiteți `server/discover`, apoi `tools/list`, și apelați `add`
cu `{"a": 2, "b": 3}`. Rezultatul ar trebui să reprezinte `5`. SDK-urile pot încadra un
rezultat primitiv în moduri diferite, așadar inspectați `content` și, dacă este prezent,
`structuredContent` în loc să presupuneți că toate SDK-urile returnează text identic.
Trimiteți și un argument nenumeric și confirmați că operația eșuează, în loc să producă o
sumă validă. Inspectați versiunile acceptate prin descoperire și metadatele reale ale
solicitării: un proces în execuție nu dovedește, de unul singur, ce protocol deservește.

Toate cele patru servere încorporate folosesc stdio și așteaptă date de la client; rularea unuia într-un
terminal obișnuit nu afișează un răspuns de chat. Păstrați stdout exclusiv
pentru mesaje MCP și folosiți stderr pentru diagnosticare. Dacă clientul nu poate porni
serverul, verificați executabilul, calea absolută către script sau DLL, directorul de
lucru și versiunea SDK instalată. Dacă descoperirea eșuează, verificați dacă
clientul folosește `2026-07-28` în locul vechiului handshake de inițializare.
Inspectați stderr-ul serverului în loc să presupuneți că un proces în execuție
răspunde. Pentru un client ghidat, consultați lecția despre
[clienți](../03-GettingStarted/02-client/README.md).

## Securitate și autorizare

MCP include mai multe concepte și mecanisme încorporate pentru gestionarea securității și autorizării pe tot parcursul protocolului:

1. **Controlul permisiunilor pentru instrumente**:  
  Clienții pot specifica ce instrumente poate folosi un model pentru fiecare solicitare sau flux de lucru.
  Acest lucru reduce expunerea accidentală a modelului, dar nu reprezintă un control al accesului
  la nivel de server. Serverul trebuie să autorizeze independent apelantul la fiecare solicitare.

2. **Autentificare**:  
  Serverele la distanță protejate respectă specificația de autorizare OAuth MCP.
  Validați tokenurile bearer pentru resursa vizată și distingeți între
  autentificare (cine efectuează apelul) și autorizare (ce are permisiunea să facă).

3. **Validare**:  
  Fiecare instrument definește tipurile și constrângerile așteptate, iar serverul trebuie să valideze
  argumentele înainte de executare. Validarea schemei nu previne singură injecțiile:
  folosiți interogări parametrizate în bazele de date, API-uri sigure pentru subprocese și limite explicite
  pentru căile de fișiere în implementare.

4. **Limitarea ratei**:  
  Pentru a preveni abuzurile și a asigura utilizarea echitabilă a resurselor serverului, serverele MCP pot
  implementa limitarea ratei pentru apelurile instrumentelor și accesul la resurse. Limitele de rată pot
  fi aplicate per utilizator, acreditare, operație sau la nivel global.

Prin combinarea acestor mecanisme, MCP oferă o bază sigură pentru integrarea modelelor lingvistice cu instrumente și surse de date externe, oferind totodată utilizatorilor și dezvoltatorilor un control granular asupra accesului și utilizării.

## Mesajele protocolului și fluxul de comunicare

Comunicarea MCP folosește mesaje structurate **JSON-RPC 2.0** pentru a facilita interacțiuni clare și fiabile între gazde, clienți și servere. Protocolul definește modele specifice de mesaje pentru diferite tipuri de operațiuni:

### Tipuri de mesaje de bază

#### Metadatele solicitărilor și descoperirea

- **Metadate per solicitare**: Fiecare `2026-07-28` solicitare este autonomă.
  Versiunea protocolului și capacitățile clientului din `_meta` sunt obligatorii. Identitatea
  clientului (`clientInfo`) este RECOMANDATĂ: exemplele din acest curs o trimit ca
  o convenție și acceptă solicitări fără ea. Toate trei sunt afirmații declarative
  ale clientului, nu autentificare; nu autorizați niciodată o solicitare pe baza
  lor. Pasul `identity-is-optional` din
  [transcrierea wire 3.17](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  testează acest lucru.
- **`server/discover` Solicitare**: Preia versiunile de protocol acceptate, identitatea, capacitățile și extensiile
  serverului atunci când clientul are nevoie de ele.
- **Antetele Streamable HTTP**: Solicitările HTTP includ `MCP-Protocol-Version` și
  `Mcp-Method`; `tools/call`, `resources/read`, precum și `prompts/get` includ și
  `Mcp-Name`, corespunzând valorii din corpului `name` sau resursei `uri`. Antetul protocolului
  trebuie să corespundă metadatelor versiunii din corpul mesajului.

ID-urile de sesiune pentru `initialize`/`notifications/initialized` handshake și la nivel de protocol aparțin
reviziilor anterioare ale protocolului și nu fac parte din MCP `2026-07-28`.

#### Mesaje de descoperire

- **`tools/list` Solicitare**: Descoperă instrumentele disponibile pe server
- **`resources/list` Solicitare**: Listează resursele disponibile (surse de date)
- **`prompts/list` Solicitare**: Preia șabloanele de prompt disponibile

#### Mesaje de execuție

- **`tools/call` Solicitare**: Execută un anumit instrument cu parametrii furnizați
- **`resources/read` Solicitare**: Preia conținutul unei anumite resurse
- **`prompts/get` Solicitare**: Preia un șablon de prompt cu parametri opționali

#### Solicitări de intrare inițiate de client

- **`elicitation/create`**: Serverul solicită intrări de la utilizator prin intermediul clientului
  în timp ce procesează o solicitare a clientului.
- **`sampling/createMessage`**: Solicitare de completare LLM inițiată de server, depreciată.
- **`roots/list`**: Solicitare pentru rădăcinile sistemului de fișiere al clientului, inițiată de server și depreciată.

Conform `2026-07-28`, solicitările de intrare de la server la client folosesc modelul cu mai multe mesaje dus-întors
`InputRequiredResult` în loc să se bazeze pe o sesiune persistentă.

#### Mesaje de notificare

Notificările privind modificările necesită o solicitare `subscriptions/listen` acceptată, cu
filtrul corespunzător de înscriere și o confirmare. Acestea nu sunt difuzate
către fiecare client conectat:

- **`notifications/tools/list_changed`**: Serverul notifică clientul despre modificările instrumentelor
- **`notifications/resources/list_changed`**: Serverul notifică clientul despre modificările resurselor  
- **`notifications/prompts/list_changed`**: Serverul notifică clientul despre modificările prompturilor

Progresul asociat unei solicitări `notifications/progress` necesită un token de progres de la
client și rămâne asociat solicitării inițiale, nu fluxului de
abonare la modificări. Rezultatele finalizate și memorabile în cache pentru descoperire, listare și
citire de resurse necesită `ttlMs` și `cacheScope`; folosiți prospețimea anunțată
și izolați cache-urile private în funcție de contextul de autorizare, nu doar de
utilizator. Nu memorați în cache rezultatele intermediare MRTR sau rezultatele reîncercărilor care conțin
`inputResponses` ori `requestState`. Consultați
[abonamentele](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
și [memorarea în cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Structura mesajelor

Toate mesajele MCP urmează formatul JSON-RPC 2.0 și includ:

- **Mesaje de solicitare**: Includ `id` și `method`; solicitările MCP moderne necesită și `params._meta`, deși JSON-RPC de bază face acest câmp `params` opțional
- **Mesaje de răspuns**: Includ `id` și fie `result` fie `error`  
- **Mesaje de notificare**: Includ `method` și, opțional, `params` (niciun `id` așteptat sau răspuns)

Obiectele de rezultat reușit necesită și `resultType`: `"complete"` pentru un rezultat final
sau `"input_required"` pentru un rezultat intermediar MRTR. Tratați lipsa câmpului
`resultType` ca `"complete"` fiind acceptabilă numai de la un server care folosește o revizie anterioară a protocolului
; un server din 2026-07-28 TREBUIE să-l trimită. Un client TREBUIE să considere
`resultType` invalidă orice valoare pe care nu o recunoaște. Erorile de protocol
folosesc un obiect JSON-RPC de `error`; în schimb, o eroare de executare a instrumentului poate fi un rezultat de instrument finalizat, cu
. Nu tratați niciunul dintre acestea ca rezultat reușit. `isError: true`output reușit.

Această comunicare structurată asigură interacțiuni fiabile, trasabile și extensibile, care permit scenarii avansate precum actualizări în timp real, înlănțuirea instrumentelor și gestionarea robustă a erorilor.

### Extensia Tasks

În MCP `2026-07-28`, Tasks este o extensie oficială, nu o funcționalitate experimentală de bază. Folosește un
redesenat `tasks/get`, `tasks/update`și un ciclu de viață;
`tasks/cancel` a fost eliminat. API-ul experimental `tasks/list` Tasks nu este compatibil cu versiunile anterioare ale acestei extensii. Consultați
`2025-11-25` Ce s-a schimbat în MCP: specificația din 2026-07-28
[Ce s-a schimbat în MCP: specificația din 2026-07-28](./mcp-2026-07-28.md).

**Tasks** oferă învelișuri de execuție durabile pentru preluarea amânată a rezultatelor și
urmărirea stării:

- **Operațiuni de lungă durată**: Urmăriți calculele costisitoare, automatizarea fluxurilor de lucru și procesarea în loturi
- **Rezultate amânate**: Interogați starea sarcinii și preluați rezultatele când operațiunile se încheie
- **Urmărirea stării**: Monitorizați progresul sarcinii prin stări definite ale ciclului de viață
- **Operațiuni în mai mulți pași**: Asigurați suportul pentru fluxuri de lucru complexe care se desfășoară pe parcursul mai multor interacțiuni

Tasks încadrează solicitările MCP standard pentru a permite modele de execuție asincronă pentru operațiuni care nu se pot încheia imediat.

## Idei-cheie

- **Arhitectură**: MCP folosește o arhitectură client-server în care gazdele gestionează mai multe conexiuni client la servere
- **Participanți**: Ecosistemul include gazde (aplicații AI), clienți (conectori de protocol)și servere (furnizori de capabilități)
- **Mecanisme de transport**: Comunicarea acceptă stdio (local) și Streamable
  HTTP (la distanță); `2026-07-28` elimină fluxul de evenimente GET independent
- **Primitive de bază**: Serverele expun instrumente (funcții executabile), resurse (surse de date)și prompturi (șabloane)
- **Primitive ale clientului**: Elicitation acceptă intrări de la utilizator, în timp ce Sampling și
  Roots sunt păstrate doar ca funcționalități de compatibilitate depreciate
- **Extensii**: Extensia oficială Tasks oferă execuție durabilă
  prin învelișuri pentru operațiuni de lungă durată
- **Baza protocolului**: Construit pe JSON-RPC 2.0, cu versiuni bazate pe date
  (actuală: `2026-07-28`)
- **Capacități în timp real**: Acceptă abonamente opționale la modificări și notificări de progres asociate solicitărilor
- **Securitate înainte de toate**: Consimțământul explicit al utilizatorului, protecția confidențialității datelor și transportul securizat sunt cerințe esențiale

## Exercițiu

Exersați fără să instalați nimic:

1. Un utilizator îi cere unui asistent să adune 2 și 3. Identificați gazda, clientul, serverul,
   instrumentul, intrarea și rezultatul în acest scenariu.
2. Numiți o acțiune pe care gazda ar trebui să o întreprindă înaintea unui apel de instrument cu consecințe importante.
3. Proiectați un instrument util în domeniul dvs. Scrieți-i numele, parametrii de intrare,
   rezultatul așteptat și o situație în care un model l-ar putea sugera.

**Verificați-vă răspunsurile:** Aplicația asistentului este gazda, componenta sa MCP
este clientul, iar programul calculatorului este serverul. Instrumentul său `add` primește
și `2` și returnează `3` . Gazda ar trebui să afișeze acțiunea și să ceară `5`confirmarea
când aceasta este sensibilă sau are consecințe importante; serverul trebuie
totuși să autorizeze solicitarea. Răspunsul pentru propriul instrument poate varia.

---

## Ce urmează

Continuați cu [revizia din 2026-07-28](./mcp-2026-07-28.md) pentru a înțelege
modelul actual de solicitare și a recunoaște exemplele mai vechi. Apoi construiți un
[prim server](../03-GettingStarted/01-first-server/README.md). Lecția despre
[securitate](../02-Security/README.md) urmează după secvența introductivă
cu activități practice.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->