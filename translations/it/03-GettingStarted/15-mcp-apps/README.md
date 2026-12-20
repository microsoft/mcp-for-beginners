# MCP Apps

Questa lezione si basa sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Avanzato; facoltativo. **Stima dei tempi:** 60–120 minuti, escluso
il tempo di configurazione. **Prerequisito:** Crea e testa un server nel
[percorso di apprendimento principale](../README.md#your-learning-path).

**Percorso facoltativo:** Esplora
[l'elicitation MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) oppure
torna al [percorso di apprendimento](../README.md#your-learning-path).

MCP Apps consente a un server di fornire un'interfaccia interattiva insieme al risultato di uno strumento
. Un host compatibile può visualizzare quell'interfaccia, consentendo a chi apprende di lavorare
con il risultato senza creare un frontend separato.

## Panoramica

Questa lezione presenta l'estensione MCP Apps e mostra come creare e
provare una semplice app in un host compatibile.

## Obiettivi di apprendimento

Per l'esempio completo in TypeScript contenuto in `code/typescript/my-app`esegui
`npm ci` seguito da `npm test` da quella directory. Il test crea l'interfaccia utente
e usa un client SDK ufficiale tramite stdio per chiamare ogni strumento e leggere ogni
risorsa. Gli esempi usano l'SDK modulare 2.4.0, l'estensione MCP Apps 2.0.4
e il protocollo `2026-07-28`.

Al termine di questa lezione, sarai in grado di:

- Spiegare cosa sono le MCP Apps.
- Spiegare quando usare le MCP Apps.
- Creare e integrare le tue MCP Apps.

## MCP Apps: come funziona

L'idea alla base di MCP Apps è fornire una risposta che sia essenzialmente un componente da visualizzare. Un componente di questo tipo può avere sia elementi visivi sia interattività, ad esempio clic sui pulsanti, input dell'utente e altro. Iniziamo dal lato server e dal nostro server MCP. Per creare un componente MCP App devi creare uno strumento e anche la risorsa dell'applicazione. Queste due parti sono collegate da un resourceUri. 
I frammenti seguenti illustrano i vari elementi; usa l'
[esempio completo](./code/typescript/README.md) per tutti gli import, le registrazioni delle risorse
e le istruzioni di avvio.

Ecco un esempio. Proviamo a visualizzare cosa è coinvolto e a capire a cosa servono le diverse parti:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Questo diagramma illustra l'architettura per creare un componente e la sua logica.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Register tools: registerAppTool()"]
    C["Register component resource: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Parent Web Page]
    H[Host application]
    IFRAME[IFrame container]
    H -->|Inject MCP App UI| IFRAME
  end

  subgraph Frontend[Frontend: MCP App inside IFrame]
    UI["User interface: mcp-app.html"]
    EH["Event handlers: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Click triggers server tool call| T
  T -->|Tool result data| EH
  EH -->|Send message to parent page| H
```

Descriviamo ora le responsabilità rispettivamente del backend e del frontend.

### Il backend

Dobbiamo fare due cose:

- Registrare gli strumenti con cui vogliamo interagire.
- Definire il componente. 

**Registrazione dello strumento**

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

Il codice precedente descrive il comportamento e rende disponibile uno strumento chiamato `get-time`. Non accetta input, ma produce l'ora corrente. Possiamo anche definire uno `inputSchema` per gli strumenti per cui dobbiamo poter accettare input dell'utente. 

**Registrazione del componente**

Nello stesso file dobbiamo anche registrare il componente:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Register the resource, which returns the bundled HTML/JavaScript for the UI.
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

Nota che indichiamo `resourceUri` per collegare il componente ai suoi strumenti. È interessante anche il callback, in cui carichiamo il file dell'interfaccia utente e restituiamo il componente.

### Il frontend del componente

Come per il backend, anche qui ci sono due elementi:

- Un frontend scritto in puro HTML.
- Codice che gestisce gli eventi e le azioni da eseguire, ad esempio chiamare gli strumenti o inviare messaggi alla finestra padre.

**Interfaccia utente**

Diamo un'occhiata all'interfaccia utente.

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

**Collegamento degli eventi**

L'ultimo elemento è il collegamento degli eventi. Ciò significa individuare quali parti dell'interfaccia utente necessitano di gestori di eventi e cosa fare quando vengono generati gli eventi:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Get element references
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Create app instance
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Handle tool results from the server. Set before `app.connect()` to avoid
// missing the initial tool result.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Wire up button click
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` lets the UI request fresh data from the server
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Connect to host
app.connect();
```

Come puoi vedere sopra, si tratta del normale codice per collegare gli elementi del DOM agli eventi. Vale la pena evidenziare la chiamata a `callServerTool` che finisce per chiamare uno strumento sul backend.

## Host con e senza supporto per MCP Apps

MCP Apps è un'estensione stabile e facoltativa chiamata `io.modelcontextprotocol/ui`.
Un host che la supporta annuncia l'estensione in
`io.modelcontextprotocol/clientCapabilities` a ogni richiesta. La panoramica delle
[estensioni](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
indica che un'estensione non specificata va considerata non supportata e che un server che offre
strumenti con interfaccia utente dovrebbe comunque restituire contenuti testuali significativi ai client che
non supportano l'estensione dell'interfaccia utente.

| Fase | Host che annuncia `io.modelcontextprotocol/ui` | Host senza l'estensione |
| --- | --- | --- |
| Elenco degli strumenti | Legge `_meta.ui.resourceUri` e può precaricare la `ui://` risorsa. | Vede un normale strumento e non può utilizzare i metadati dell'interfaccia utente. |
| Chiamata di uno strumento | Visualizza la risorsa dell'interfaccia utente, in genere in un iframe sandbox che applica `_meta.ui.csp`, e le passa il risultato. | Mostra solo il `content`dello strumento, ad esempio la stringa dell'ora restituita da `get-time`. |
| Azioni successive | L'app chiama `callServerTool()` tramite l'host. | Il modello o l'utente chiamano direttamente gli strumenti. |
| Cosa può presumere il server | Solo che l'estensione è stata annunciata. L'host può comunque decidere di non visualizzarla. | Nulla sulla visualizzazione. Il risultato testuale deve essere autosufficiente. |

Ogni strumento nell'esempio di questa lezione restituisce un risultato testuale, quindi funziona anche in
un host che non può visualizzare l'interfaccia. Il
[test del server](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) dell'esempio usa un client SDK semplice
che non annuncia l'estensione dell'interfaccia utente, chiama ogni strumento e controlla il testo
in ciascun risultato. Come buona pratica, non inserire informazioni solo nell'interfaccia e
non considerare il supporto per il protocollo `2026-07-28` come supporto per MCP Apps; controlla invece l'estensione
annunciata.

## Gestione dell'input dell'utente

Finora abbiamo visto un componente con un pulsante che, quando viene cliccato, chiama uno strumento. Vediamo se possiamo aggiungere altri elementi dell'interfaccia, come un campo di input, e inviare argomenti a uno strumento. Implementiamo una funzionalità FAQ. Ecco come dovrebbe funzionare:

- Dovrebbero esserci un pulsante e un campo di input in cui l'utente possa digitare una parola chiave, ad esempio "Shipping", da cercare. Questo dovrebbe chiamare uno strumento sul backend che esegue una ricerca nei dati delle FAQ.
- Uno strumento che supporta la ricerca nelle FAQ descritta sopra.

Aggiungiamo prima il supporto necessario al backend:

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

Qui vediamo come popolare `inputSchema` e assegnargli uno `zod` schema come il seguente:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

Nello schema precedente dichiariamo un parametro di input chiamato `query` e lo rendiamo facoltativo, con il valore predefinito "shipping". 

Bene, passiamo a *mcp-app.html* per vedere quale interfaccia utente dobbiamo creare:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

L'etichetta visibile identifica il campo di input. Collega poi gli eventi in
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

Nel codice precedente:

- Creiamo riferimenti agli elementi interattivi dell'interfaccia utente.
- Gestiamo il clic sul pulsante per estrarre il valore dal campo di input e chiamiamo anche `app.callServerTool()` con `name` e `arguments` dove quest'ultimo passa `query` come valore. 

Quando chiami `callServerTool` viene inviato un messaggio alla finestra padre, che finisce per chiamare il server MCP.

### Provalo

Provando il codice, dovremmo vedere quanto segue:
Queste immagini illustrano l'esempio; le interfacce degli host possono variare.

![Campo di ricerca FAQ con risposta in caricamento e pulsante Get FAQ Response](../../../../translated_images/it/faq.f78abe6b2cc68c83.webp)

ed ecco cosa succede provando un input come "warranty"

![Ricerca di garanzia con risposta di un anno e ora del server](../../../../translated_images/it/faq-input.3e276f1c3d7e061e.webp)

Per eseguire questo codice, vai alla [sezione del codice](./code/README.md)

## Test in Visual Studio Code

Con il server di esempio in esecuzione, seleziona **Copilot** come sessione di VS Code
di destinazione. Esegui **MCP: Add Server**, scegli **HTTP**, e inserisci
`http://127.0.0.1:3001/mcp`. Assegna un nome al server, quindi scegli **Global** >
**Copilot Global**. Esamina eventuali richieste di attendibilità prima di accettarle. Consulta il
[riferimento di configurazione](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
per altre destinazioni di configurazione.

Chiedi all'host di usare `get-faq` e controlla i dettagli della chiamata allo strumento. La
scelta del modello e l'interfaccia dell'host possono variare:

![VS Code chiede l'autorizzazione per eseguire lo strumento Search FAQ.](../../../../translated_images/it/vscode-run.16cbab9436499f32.webp)

Ad esempio, l'host potrebbe visualizzare l'interfaccia FAQ:

![Interfaccia FAQ in VS Code con una risposta sulla garanzia.](../../../../translated_images/it/vscode-ui.f2771dcfce25ca0f.webp)

## Esercizio

Crea un gioco sasso, carta, forbici. Deve includere quanto segue:

Interfaccia utente:

- un menu a discesa con le opzioni
- un pulsante per inviare una scelta
- un'etichetta che mostri chi ha scelto cosa e chi ha vinto

Server:

- deve includere uno strumento sasso, carta, forbici che accetti "choice" come input. Deve anche generare una scelta del computer e determinare il vincitore

## Soluzione

[Soluzione](./assignment/README.md)

## Riepilogo

MCP Apps consente a un server di offrire un'interfaccia insieme ai suoi dati. Un host può
visualizzare l'interfaccia in un iframe e inoltrarne i messaggi al server.
Le librerie per JavaScript e React aiutano a gestire questa comunicazione.

## Punti chiave

Ecco cosa hai imparato:

- MCP Apps è un nuovo standard che può essere utile quando vuoi distribuire sia dati sia funzionalità dell'interfaccia utente.
- Gli host possono isolare le interfacce delle app in un iframe. Il solo isolamento non
  sostituisce la verifica dell'app, delle sue autorizzazioni e dei controlli di sicurezza dell'host.

## Verifica la tua comprensione

Inserire un'app in un iframe la rende sicura e affidabile di per sé? No. Esamina anche
l'app, le autorizzazioni, la gestione dei messaggi e i controlli di sicurezza dell'host.

## Prossimi passi

Torna al [percorso di apprendimento](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->