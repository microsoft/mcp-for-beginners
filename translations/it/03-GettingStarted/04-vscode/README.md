# Utilizzare un server dalla modalità Agent di GitHub Copilot

Questa lezione fa riferimento alla specifica [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Principiante. **Durata stimata:** 45–90 minuti, esclusa la configurazione.
**Prerequisito:** [Creare un client](../02-client/README.md), un server MCP
locale, Visual Studio Code e l’estensione GitHub Copilot.
L’esercizio utilizza Node.js 26.14.0 LTS e un clone completo del repository.

**Percorso:** [Precedente: Client con un LLM](../03-llm-client/README.md) |
[Successivo: trasporto stdio](../05-stdio-server/README.md).

Visual Studio Code con GitHub Copilot è un host MCP. L’host crea un
client MCP per ogni server, rendendo disponibili gli strumenti di quel server nel tuo
editor. Per esempio, un server GitHub MCP può consentirti di lavorare con GitHub tramite
prompt, invece di digitare ogni comando in un terminale.

## Panoramica

Questa lezione spiega come connettere un server MCP a una sessione Copilot in
Visual Studio Code.

## Obiettivi di apprendimento

Al termine di questa lezione, sarai in grado di:

- Utilizzare un server MCP tramite Visual Studio Code.
- Eseguire funzionalità come gli strumenti tramite GitHub Copilot.
- Configurare Visual Studio Code per trovare e gestire il tuo server MCP.

## Utilizzo

Usa l’interfaccia di VS Code per aggiungere il server a una sessione Copilot. Esamina il
comando e le autorizzazioni del server prima di avviarlo.

### Esempi della vecchia interfaccia

Queste schermate illustrano una versione precedente dell’interfaccia. Per le sessioni Copilot, segui i passaggi
attuali riportati di seguito.

![Menu della modalità chat precedente, con Agent selezionato.](../../../../translated_images/it/chat-mode-agent.729a22473f822216.webp)
![Selettore degli strumenti precedente, con gli strumenti dei server fetch e memory elencati.](../../../../translated_images/it/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Elenco dei server precedente, con i server fetch e memory arrestati.](../../../../translated_images/it/mcp-list-servers.fce89eefe3f30032.webp)

Nelle sezioni successive vedremo più nel dettaglio come usare l’interfaccia grafica.

## Approccio

Ecco a grandi linee l’approccio da seguire:

- Configurare un file per trovare il nostro server MCP.
- Avviare/e connettersi al server in questione per visualizzarne le funzionalità.
- Usare tali funzionalità tramite l’interfaccia di GitHub Copilot Chat.

Bene, ora che abbiamo capito il flusso, proviamo a usare un server MCP tramite Visual Studio Code con un esercizio.

## Esercizio: utilizzare un server

In questo esercizio configureremo Visual Studio Code per trovare il tuo server MCP, così da poterlo usare tramite l’interfaccia di GitHub Copilot Chat.

### -1- Creare il server

Questo esempio presuppone che tu abbia aperto questo repository in VS Code e inizi dal
[primo server TypeScript](../01-first-server/solution/typescript/README.md).
Crea prima il server nella cartella del progetto dedicata:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Aggiungere il server a Copilot

1. In una sessione di chat di VS Code, seleziona **Copilot** come destinazione della sessione.
1. Apri la tavolozza dei comandi, esegui **MCP: Add Server**, e scegli **Command
   (stdio)**.
1. Inserisci `node` seguito dal percorso assoluto del file compilato
   `01-first-server/solution/typescript/build/index.js` nel tuo checkout.
   Racchiudi il percorso tra virgolette se contiene spazi.
1. Assegna un nome al server `hello-mcp`e scegli **Global** > **Copilot Global**.
   Esamina la richiesta di conferma dell’affidabilità del server prima di accettarla.

La configurazione guidata usa la configurazione nativa di Copilot. Il formato
`.vscode/mcp.json` `servers` precedente è gestito dall’editor e fa parte del
harness Local deprecato; le voci esistenti idonee possono essere inoltrate, ma
non dovrebbero essere usate come impostazione predefinita per una nuova configurazione di Copilot. Consulta la
[documentazione di riferimento sulla configurazione](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
per la condivisione nell’area di lavoro e la compatibilità.

### -3- Eseguire uno strumento

1. Chiedi a Copilot di usare lo strumento `hello-mcp` addition per sommare 22 e 1.
1. Esamina e approva la chiamata allo strumento, se richiesto. Controlla i dettagli della chiamata
   per confermare che sia stato usato lo strumento `add` e che abbia restituito 23.

Se il server non si avvia, controlla il percorso assoluto e verifica che `node` si trovi nel
tuo PATH; quindi esamina l’output del server tramite **MCP: List Servers**. Per
ulteriore assistenza, consulta la [guida alla risoluzione dei problemi MCP](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Esercizio

Aggiungi il server a Copilot, richiama il suo strumento `add` e controlla il risultato.
Poi disabilita il server quando non ti serve più.

## Soluzione

[Soluzione](./solution/README.md)

## Concetti chiave

Ecco i concetti chiave di questo capitolo:

- Visual Studio Code con GitHub Copilot è un host che crea un client per
  ogni server MCP a cui si connette.
- L’interfaccia di GitHub Copilot Chat consente di interagire con i server.
- La configurazione nativa di Copilot è diversa dal formato precedente gestito dall’editor.
  Non inserire chiavi API nei file di configurazione condivisi.

## Verifica la tua comprensione

Perché controllare la chiamata allo strumento oltre alla risposta della chat? I dettagli della chiamata
mostrano quale strumento MCP è stato invocato e cosa ha restituito.

## Esempi

- [Calcolatrice Java](../samples/java/calculator/README.md)
- [Calcolatrice .NET](../samples/csharp/README.md)
- [Calcolatrice JavaScript](../samples/javascript/README.md)
- [Calcolatrice TypeScript](../samples/typescript/README.md)
- [Calcolatrice Python](../samples/python/README.md)

## Risorse aggiuntive

- [Documentazione di Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Prossimi passi

- Successivo: [Creare un server stdio](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->