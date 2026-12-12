# Aplicații MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Avansat; opțional. **Estimare de planificare:** 60–120 de minute, fără
configurare. **Cerință preliminară:** Construiește și testează un server în
[traseul de învățare de bază](../README.md#your-learning-path).

**Cale opțională:** Explorați
[elicitarea MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) sau
reveniți la [calea de învățare](../README.md#your-learning-path).

MCP Apps permite unui server să ofere o interfață interactivă alături de un instrument
și de rezultatul acestuia. O gazdă compatibilă poate afișa acea interfață, astfel încât un cursant să poată lucra
cu rezultatul fără să construiască un frontend separat.

## Prezentare generală

Această lecție prezintă extensia MCP Apps și arată cum să construiești și
să testezi o aplicație simplă într-o gazdă compatibilă.

## Obiective de învățare

Pentru exemplul complet TypeScript din `code/typescript/my-app`, executați
`npm ci` urmat de `npm test` din acel director. Testul construiește interfața UI
și folosește un client SDK oficial prin stdio pentru a apela fiecare instrument și a citi fiecare
resursă. Exemplele folosesc SDK modular 2.4.0, extensia MCP Apps 2.0.4,
și protocol `2026-07-28`.

La finalul acestei lecții, vei putea:

- Explica ce sunt Aplicațiile MCP.
- Când să folosești Aplicațiile MCP.
- Să construiești și integrezi propriile Aplicații MCP.

## Aplicațiile MCP - cum funcționează

Ideea din spatele MCP Apps este să ofere un răspuns care este, în esență, o componentă care poate fi afișată. O astfel de componentă poate include elemente vizuale și interactivitate, de exemplu clicuri pe butoane, introducerea de date de către utilizator și multe altele. Să începem cu partea de server și cu MCP Server-ul nostru. Pentru a crea o componentă MCP App, trebuie să creați un instrument, dar și resursa aplicației. Aceste două componente sunt conectate printr-un resourceUri. 
Fragmentele de mai jos ilustrează componentele; folosiți
[exemplul complet](./code/typescript/README.md) pentru toate importurile și înregistrările resurselor,
precum și instrucțiunile de pornire.

Iată un exemplu. Să încercăm să vizualizăm ce este implicat și ce părți ce fac:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```
  
Această reprezentare vizuală descrie arhitectura pentru crearea unui component și logica sa.

```mermaid
flowchart LR
  subgraph Backend[Backend: Server MCP]
    T["Înregistrează unelte: registerAppTool()"]
    C["Înregistrează resursă componentă: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Pagină web părinte]
    H[Aplicație gazdă]
    IFRAME[Container IFrame]
    H -->|Injectează UI aplicație MCP| IFRAME
  end

  subgraph Frontend[Frontend: Aplicație MCP în interiorul IFrame]
    UI["Interfață utilizator: mcp-app.html"]
    EH["Gestionari evenimente: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Click declanșează apel unealtă server| T
  T -->|Date rezultat unealtă| EH
  EH -->|Trimite mesaj către pagina părinte| H
```  
Să încercăm să descriem responsabilitățile backend-ului și frontend-ului respective.

### Backend-ul

Sunt două lucruri pe care trebuie să le realizăm aici:

- Înregistrarea instrumentelor cu care dorim să interacționăm.
- Definirea componentului.

**Înregistrarea instrumentului**

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

Codul de mai sus descrie comportamentul, unde expune un tool numit `get-time`. Nu primește intrări, dar returnează timpul curent. Avem posibilitatea să definim un `inputSchema` pentru instrumente când avem nevoie să acceptăm input de la utilizator.

**Înregistrarea componentului**

În același fișier, trebuie să înregistrăm și componentul:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Înregistrează resursa, care returnează HTML/JavaScript-ul împachetat pentru interfața utilizator.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```
  
Observă cum menționăm `resourceUri` pentru a conecta componentul cu instrumentele sale. De interes este și callback-ul unde încărcăm fișierul UI și returnăm componentul.

### Frontend-ul componentului

La fel ca backend-ul, sunt două părți aici:

- Un frontend scris în HTML pur.
- Cod care gestionează evenimentele și ce să facă, de exemplu, apelarea unor instrumente sau trimiterea de mesaje către fereastra părinte.

**Interfața cu utilizatorul**

Să aruncăm o privire la interfața cu utilizatorul.

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```
  
**Asocierea evenimentelor**

Ultima parte este asocierea evenimentelor. Aceasta înseamnă că identificăm ce parte din UI-ul nostru are nevoie de handler-e de evenimente și ce să facem când evenimentele sunt declanșate:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Obține referințe la elemente
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Creează o instanță a aplicației
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Procesează rezultatele uneltei de la server. Setează înainte de `app.connect()` pentru a evita
// pierderea rezultatului inițial al uneltei.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Leagă evenimentul de click al butonului
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` permite UI-ului să solicite date noi de la server
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Conectează-te la gazdă
app.connect();
```
  
După cum poți vedea mai sus, acesta este cod normal pentru legarea elementelor DOM la evenimente. Merită menționat apelul la `callServerTool` care apelează un instrument pe backend.

## Gazde cu și fără suport pentru MCP Apps

MCP Apps este o extensie opțională și stabilă numită `io.modelcontextprotocol/ui`.
O gazdă care o acceptă anunță extensia în
`io.modelcontextprotocol/clientCapabilities` la fiecare solicitare. În
[prezentarea generală a extensiilor](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
se recomandă tratarea unei extensii omise ca fiind neacceptată și se precizează că un server care oferă
instrumente cu interfață îmbunătățită ar trebui totuși să returneze conținut textual relevant pentru clienții care
nu acceptă extensia de interfață.

| Etapă | Gazdă care anunță `io.modelcontextprotocol/ui` | Gazdă fără extensie |
| --- | --- | --- |
| Enumerarea instrumentelor | Citește `_meta.ui.resourceUri` și poate preîncărca `ui://` resursa. | Vede un instrument obișnuit și nu are ce face cu metadatele UI. |
| Apelarea unui instrument | Redă resursa UI, de obicei într-un iframe izolat, care aplică `_meta.ui.csp`și îi transmite rezultatul. | Afișează doar câmpul `content`al instrumentului, precum șirul cu ora din `get-time`. |
| Acțiuni ulterioare | Aplicația apelează `callServerTool()` prin intermediul gazdei. | Modelul sau utilizatorul apelează instrumentele direct. |
| Ce poate presupune serverul | Doar că extensia a fost anunțată. Gazda poate totuși decide să nu o redea. | Nimic despre redare. Rezultatul textual trebuie să fie autonom. |

Fiecare instrument din exemplul acestei lecții returnează un rezultat text, așa că funcționează în continuare într-o
gazdă care nu poate reda interfața. Exemplul de
[testare a serverului](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) folosește un client SDK simplu
care nu anunță extensia UI, apelează toate instrumentele și verifică textul
din fiecare rezultat. Ca regulă practică, nu pune informații doar în interfață și
nu considera suportul pentru protocolul `2026-07-28` ca suport pentru MCP Apps; verifică
extensia anunțată, în schimb.

## Gestionarea inputului de la utilizator

Până acum, am văzut un component cu un buton care atunci când este apăsat apelează un instrument. Să vedem dacă putem adăuga mai multe elemente UI, cum ar fi un câmp de input și să vedem dacă putem trimite argumente către un instrument. Să implementăm o funcționalitate FAQ. Iată cum ar trebui să funcționeze:

- Ar trebui să existe un buton și un element input unde utilizatorul introduce un cuvânt cheie pentru căutare, de exemplu „Shipping”. Acesta ar trebui să apeleze un instrument pe backend care să efectueze o căutare în datele FAQ.
- Un instrument care să suporte căutarea FAQ descrisă.

Să adăugăm mai întâi suportul necesar pe backend:

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

Ce vedem aici este cum populăm `inputSchema` și îi oferim un schema `zod` astfel:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```
  
În schema de mai sus declarăm că avem un parametru de input numit `query` și că este opțional cu o valoare implicită „shipping”.

Ok, să trecem la *mcp-app.html* ca să vedem ce UI trebuie să creăm pentru asta:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Eticheta vizibilă identifică intrarea. Apoi, conectați evenimentele în
*mcp-app.ts*:

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

În codul de mai sus am:

- Creat referințe la elementele interactive din UI.
- Gestionat un click pe buton pentru a extrage valoarea din input și am apelat `app.callServerTool()` cu `name` și `arguments`, unde argumentele conțin `query` ca valoare.

Ce se întâmplă practic când apelezi `callServerTool` este că trimite un mesaj către fereastra părinte și acea fereastră apelează MCP Serverul.

### Încearcă singur

Încercând acest lucru, ar trebui să vedem acum următoarele:
Aceste imagini ilustrează exemplul; interfețele gazdă pot fi diferite.

![Câmp de interogare pentru întrebări frecvente, cu un răspuns în curs de încărcare și butonul Obține răspunsul](../../../../translated_images/ro/faq.f78abe6b2cc68c83.webp)

și aici încercăm cu input de exemplu „warranty”

![Solicitare privind garanția, care afișează un răspuns despre garanția de un an și ora serverului](../../../../translated_images/ro/faq-input.3e276f1c3d7e061e.webp)

Pentru a rula acest cod, mergi la [Secțiunea Cod](./code/README.md)

## Testarea în Visual Studio Code

Cu serverul exemplu în funcțiune, selectați **Copilot** drept țintă a sesiunii VS Code
țintă. Executați **MCP: Add Server**, selectați **HTTP**, și introduceți
`http://127.0.0.1:3001/mcp`. Denumiți serverul, apoi selectați **Global** >
**Copilot Global**. Examinați solicitările de încredere înainte de a le accepta. Consultați
[referința de configurare](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pentru alte destinații de configurare.

Cereți gazdei să folosească `get-faq` și să inspecteze detaliile apelului instrumentului. În privința modelului,
alegerea și interfața gazdei pot varia:

![VS Code solicită permisiunea de a rula instrumentul FAQ de căutare.](../../../../translated_images/ro/vscode-run.16cbab9436499f32.webp)

De exemplu, gazda poate reda interfața FAQ:

![Interfața FAQ din VS Code afișând un răspuns despre garanție.](../../../../translated_images/ro/vscode-ui.f2771dcfce25ca0f.webp)

## Tema

Creează un joc piatră-hârtie-foarfece. Ar trebui să constea în următoarele:

UI:

- o listă drop-down cu opțiuni
- un buton pentru a trimite o alegere
- o etichetă care arată cine a ales ce și cine a câștigat

Server:

- ar trebui să aibă un instrument piatră-hârtie-foarfece care primește „choice” ca input. Ar trebui să genereze și o alegere a calculatorului și să determine câștigătorul

## Soluție

[Soluție](./assignment/README.md)

## Rezumat

MCP Apps permite unui server să ofere o interfață împreună cu datele sale. O gazdă poate
afișa interfața într-un iframe și retransmite mesajele acesteia către server.
Bibliotecile pentru JavaScript și React ajută la gestionarea acestei comunicări.

## Puncte cheie

Iată ce ai învățat:

- MCP Apps este un nou standard care poate fi util când doriți să livrați atât date, cât și funcționalități de interfață.
- Gazdele pot izola interfețele aplicațiilor într-un iframe. Izolarea, în sine, nu
  înlocuiește evaluarea aplicației, a permisiunilor acesteia și a controalelor de securitate ale gazdei.

## Verificați-vă înțelegerea

Faptul că o aplicație este plasată într-un iframe o face, de unul singur, sigură pentru a fi de încredere? Nu. Examinați
aplicația, permisiunile, gestionarea mesajelor și controalele de securitate ale gazdei, de asemenea.

## Ce urmează

Reveniți la [traseul de învățare](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->