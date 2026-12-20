# Usare un server con Microsoft Foundry Toolkit per Visual Studio Code

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Principiante; facoltativo. **Durata stimata:** 45–90 minuti, esclusa la
configurazione. **Prerequisito:** [Il tuo primo server](../01-first-server/README.md).

**Percorso facoltativo:** Inizia da [il tuo primo server](../01-first-server/README.md);
poi torna al [percorso di apprendimento](../README.md#your-learning-path).

Quando crei un agente IA, non si tratta solo di generare risposte intelligenti: devi anche consentire al tuo agente di agire. È qui che entra in gioco il Model Context Protocol (MCP) . MCP consente agli agenti di accedere facilmente a strumenti e servizi esterni in modo coerente. Immaginalo come un collegamento che connette il tuo agente a una cassetta degli attrezzi che può *davvero* usare.
È solo un’analogia, non il prodotto Microsoft Foundry Toolbox; vedi
[Toolkit, Toolbox e bridge a confronto](#toolkit-vs-toolbox-vs-bridge).

Immagina di connettere un agente al tuo server MCP per calcolatrice. Improvvisamente, il tuo agente può eseguire operazioni matematiche semplicemente ricevendo un prompt come «Quanto fa 47 per 89?»; senza dover codificare la logica o creare API personalizzate.

## Panoramica

Questa lezione spiega come connettere un server MCP per calcolatrice a un agente con
[Microsoft Foundry Toolkit per Visual Studio Code](https://aka.ms/AIToolkit),
consentendo all’agente di eseguire operazioni matematiche usando il linguaggio naturale.

Microsoft Foundry Toolkit semplifica lo sviluppo e il test di applicazioni di IA
generativa con modelli locali e ospitati nel cloud.

*Nota*: Attualmente, Toolkit supporta i modelli MCP per Python e TypeScript.

## Toolkit, Toolbox e bridge a confronto

Tre nomi simili indicano cose diverse
([glossario](../../00-Introduction/glossary.md#foundry-toolkit)).

| Nome | Che cos’è | Quando usarlo | Altre informazioni |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Un’estensione di VS Code, usata in questa lezione | Sviluppi agenti e server MCP nell’editor | [Panoramica di Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Un endpoint MCP gestito in un progetto Foundry per molti strumenti: server MCP, OpenAPI, A2A, ricerca sul Web e altro | A più agenti serve un endpoint governato; richiede Azure (risorse a pagamento) | [Panoramica di Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **Bridge MCP** | Un approccio usato nel corso: il codice host offre strumenti MCP a un agente Foundry come strumenti di funzione | Vuoi che il tuo codice approvi ed esegua ogni chiamata | [Lezione 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) e [chiamata di funzione](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit può generare codice iniziale per un toolbox. Uno strumento Toolbox contrassegnato come
`require_approval=always` non blocca `tools/call`, quindi il codice dell’agente deve
[chiedere prima all’utente](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Nota sul protocollo:** La compatibilità di Toolbox con MCP 2026-07-28 non è stata
> testata; questo corso non dichiara alcuna compatibilità. Segui gli aggiornamenti in
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Obiettivi di apprendimento

Al termine di questa lezione, sarai in grado di:

- Usare un server MCP con Microsoft Foundry Toolkit.
- Configurare un agente affinché individui e utilizzi gli strumenti forniti dal server MCP.
- Usare gli strumenti MCP tramite il linguaggio naturale.

## Approccio

Ecco, a grandi linee, i passaggi da seguire:

- Creare un agente e definirne il prompt di sistema.
- Creare un server MCP con strumenti per la calcolatrice.
- Connettere Agent Builder al server MCP.
- Testare la chiamata degli strumenti dell’agente tramite il linguaggio naturale.

Bene, ora che abbiamo compreso il flusso, configuriamo un agente IA affinché sfrutti strumenti esterni tramite MCP e ne migliori le capacità!

## Prerequisiti

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit per Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 e un progetto Microsoft Foundry con una distribuzione di un modello.
  Le richieste ai modelli possono comportare costi.

## Esercitazione: usare un server

In questa esercitazione creerai, eseguirai e migliorerai un agente IA con strumenti forniti da
un server MCP in Visual Studio Code, usando Microsoft Foundry Toolkit.

### -0- Passaggio preliminare: aggiungere una distribuzione di Microsoft Foundry GPT-5.1

Crea una risorsa Microsoft Foundry, distribuisci **GPT-5.1**, e aggiungi la distribuzione
a **My Models**. Consulta il
[piano di ritiro dei modelli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
quando scegli una distribuzione.

1. Apri **Microsoft Foundry Toolkit** dalla **barra delle attività**.
1. Nella sezione **Catalogo** seleziona **Modelli** per aprire il **Catalogo modelli**. Selezionando **Modelli** si apre il **Catalogo modelli** in una nuova scheda dell’editor.
1. Connetti il progetto Microsoft Foundry e seleziona la tua distribuzione **GPT-5.1** .
1. Fai clic su **+ Aggiungi** per aggiungere la distribuzione all’elenco **My Models** .
1. Nella **barra delle attività**, verifica che la distribuzione compaia nell’elenco.

### -1- Creare un agente

Agent **Prompt (Builder) consente di creare e personalizzare i tuoi agenti basati sull’IA. In questa sezione creerai un nuovo agente e gli assegnerai un modello che gestirà la conversazione.** Nel

1. Apri **Microsoft Foundry Toolkit** dalla **barra delle attività**.
1. Nella sezione **Strumenti** seleziona **Agent (Prompt) Builder**. Selezionando **Agent (Prompt) Builder** si apre **Agent (Prompt) Builder** in una nuova scheda dell’editor.
1. Fai clic sul pulsante **+ Nuovo agente** . L’estensione avvierà una procedura guidata di configurazione tramite la **tavolozza dei comandi**.
1. Inserisci il nome **Calculator Agent** e premi **Invio**.
1. In **Agent (Prompt) Builder**, seleziona la tua distribuzione Foundry **GPT-5.1** .

### -2- Creare un prompt di sistema per l’agente

Dopo aver creato lo scheletro dell’agente, è il momento di definirne personalità e scopo. In questa sezione userai la funzionalità **Genera prompt di sistema** per descrivere il comportamento previsto dell’agente, in questo caso un agente calcolatrice, e chiedere al modello di scrivere il prompt di sistema.

1. Nella sezione **Prompt** fai clic sul pulsante **Genera prompt di sistema** . Si apre il generatore di prompt, che usa l’IA per generare un prompt di sistema per l’agente.
1. Nella finestra **Genera un prompt** inserisci quanto segue: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Fai clic sul pulsante **Genera** . Nell’angolo inferiore destro apparirà una notifica che conferma la generazione del prompt di sistema. Al termine della generazione, il prompt apparirà nel campo **Prompt di sistema** di **Agent (Prompt) Builder**.
1. Controlla il **Prompt di sistema** e, se necessario, modificalo.

### -3- Creare un server MCP

Ora che hai definito il prompt di sistema dell’agente, che ne guida il comportamento e le risposte, è il momento di dotarlo di funzionalità pratiche. In questa sezione creerai un server MCP per calcolatrice con strumenti che eseguono addizioni, sottrazioni, moltiplicazioni e divisioni. Il server consentirà all’agente di eseguire operazioni matematiche in tempo reale in risposta a prompt in linguaggio naturale.

![Screenshot della sezione inferiore dell’interfaccia Calculator Agent in Microsoft Foundry Toolkit per Visual Studio Code.](../../../../translated_images/it/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit include modelli per creare server MCP. Useremo
il modello Python per il server MCP della calcolatrice.

Per questa esercitazione locale, mantieni il server associato all’interfaccia di loopback. Non inviare informazioni sensibili
nei prompt né condividere credenziali; il provider del modello riceve i prompt.

*Nota*: Attualmente, Toolkit supporta i modelli MCP per Python e TypeScript.

1. Nella sezione **Strumenti** di **Agent (Prompt) Builder**, fai clic sul pulsante **+ Server MCP** . L’estensione avvierà una procedura guidata di configurazione tramite la **tavolozza dei comandi**.
1. Seleziona **+ Aggiungi server**.
1. Seleziona **Crea un nuovo server MCP**.
1. Seleziona **python-weather** come modello.
1. Seleziona **Cartella predefinita** per salvare il modello del server MCP.
1. Inserisci il seguente nome per il server: **Calculator**
1. Si aprirà una nuova finestra di Visual Studio Code. Seleziona **Sì, considero attendibili gli autori**.
1. Usando il terminale (**Terminale** > **Nuovo terminale**), crea un ambiente virtuale: `python -m venv .venv`
1. Usando il terminale, attiva l’ambiente virtuale:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Apri **pyproject.toml** e verifica che la `mcp` dipendenza sia fissata alla versione 2.x dell’SDK Python usata in questa lezione: `"mcp[cli]>=2.3.0,<3"`.
1. Usando il terminale, installa le dipendenze: `pip install -e .[dev]`
1. Nella visualizzazione **Esplora risorse** della **barra delle attività**, espandi la directory **src** e seleziona **server.py** per aprire il file nell’editor.
1. Sostituisci il codice nel file **server.py** con il seguente e salvalo:

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. Apri **src/\_\_init\_\_.py**. In mcp 2.x, `host` e `port` vengono passati a `server.run()` anziché essere impostati su `server.settings`. Se il modello contiene `server.settings.port = port` e `server.settings.host = "127.0.0.1"`, rimuovi queste due righe e modifica la chiamata `server.run(...)` nello stesso ramo, in modo che il server usi il trasporto Streamable HTTP (endpoint `/mcp`) anziché il trasporto SSE deprecato:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Apri **.aitk/mcp.json**. Se la voce del server usa `"type": "sse"` con un URL che termina in `/sse`, modifica la configurazione affinché Agent Builder si connetta all’endpoint Streamable HTTP (mantieni il nome del server e la porta generati dal modello):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Eseguire l’agente con il server MCP per calcolatrice

Ora che l’agente dispone di strumenti, è il momento di usarli! In questa sezione invierai prompt all’agente per verificare che utilizzi lo strumento appropriato del server MCP per calcolatrice.

![Screenshot di Calculator Agent che richiama gli strumenti MCP per calcolatrice in Microsoft Foundry Toolkit.](../../../../translated_images/it/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Eseguirai il server MCP per calcolatrice sul tuo computer locale. Il **Agent
Builder** ospita un client MCP che vi si connette.

1. Premi `F5` per avviare il debug del server MCP. Si aprirà **Agent (Prompt) Builder** in una nuova scheda dell’editor. Lo stato del server è visibile nel terminale.
1. Nel campo **Prompt dell’utente** di **Agent (Prompt) Builder**, inserisci il seguente prompt: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Fai clic sul pulsante **Esegui** per generare la risposta dell’agente.
1. Esamina l’output dell’agente. Il risultato aritmetico corretto è **$55**.
1. Controlla i dettagli delle chiamate agli strumenti. Il modello potrebbe scegliere strumenti diversi o rispondere
   senza usarne uno. Un’esecuzione basata su strumenti potrebbe seguire questi passaggi:
    - L’agente seleziona gli strumenti **moltiplicazione** e **sottrazione** .
    - I rispettivi valori `a` e `b` vengono assegnati allo strumento **moltiplicazione** .
    - I rispettivi valori `a` e `b` vengono assegnati allo strumento **sottrazione** .
    - La risposta di ciascuno strumento viene fornita nella rispettiva **Risposta dello strumento**.
    - L’output finale del modello viene fornito nella **Risposta del modello**.
1. Invia altri prompt per testare ulteriormente l’agente. Puoi modificare il prompt esistente nel campo **Prompt dell’utente** facendo clic nel campo e sostituendo il prompt esistente.
1. Al termine del test dell’agente, puoi arrestare il server dal **terminale** inserendo **CTRL/CMD+C** per uscire.

## Risoluzione dei problemi

Se l’installazione delle dipendenze non riesce, controlla la versione di Python e l’output
del terminale, poi riprova dopo aver attivato l’ambiente virtuale. Se l’agente
non riesce a connettersi, controlla la porta generata e l’output del terminale del server.

## Esercizio

Prova ad aggiungere una voce per un altro strumento al file **server.py** ad esempio: restituisci la radice quadrata di un numero (file). Invia altri prompt che richiedano all’agente di usare il nuovo strumento (o quelli esistenti). Ricordati di riavviare il server per caricare i nuovi strumenti.

## Soluzione

[Soluzione](./solution/README.md)

## Concetti chiave

Ecco i concetti principali di questo capitolo:

- Microsoft Foundry Toolkit può usare server MCP e i relativi strumenti.
- Puoi aggiungere nuovi strumenti ai server MCP, ampliando le capacità dell’agente per soddisfare esigenze in evoluzione.
- Microsoft Foundry Toolkit include modelli di server MCP per creare strumenti personalizzati.

## Verifica la comprensione

Dopo aver aggiunto uno strumento a un server in esecuzione, cosa dovresti fare? Riavvia il
server, quindi verifica che l’host individui e richiami il nuovo strumento.

## Risorse aggiuntive

- [Documentazione di Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## Prossimi passi

Torna a [percorso di apprendimento](../README.md#your-learning-path) per continuare il
lezioni fondamentali e fase di sicurezza.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->