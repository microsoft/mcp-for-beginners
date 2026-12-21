# Caso di studio: esporre un'API REST in API Management come server MCP

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Intermedio. **Durata:** 20–40 minuti, esclusa la configurazione dell'account e il
provisioning del cloud. Completa il [caso nella documentazione](./docs-mcp/README.md)
e consulta prima [la sicurezza](../02-Security/README.md) . L'esercizio gratuito
qui sotto richiede solo lo scenario di esempio; la procedura facoltativa nel portale
richiede una sottoscrizione di Azure, un'istanza di API Management, un'API REST importata,
VS Code e l'accesso a Copilot. Le risorse di Azure possono comportare costi.

Un endpoint API è un indirizzo per un'operazione. Un gateway si trova davanti a un'
API e applica regole configurate alle richieste. Un JSON Web Token (JWT) può contenere
attestazioni usate per l'autorizzazione; un limite di frequenza limita le richieste in un intervallo di tempo.

## Obiettivi di apprendimento

- Spiegare come un'operazione API diventa uno strumento MCP tramite un gateway.
- Scegliere un'operazione di sola lettura e individuare i requisiti di accesso e di limitazione della frequenza.

Azure API Management posiziona un gateway davanti alle API. A seconda della
configurazione, può verificare le credenziali, limitare la frequenza delle richieste e instradare
le richieste agli endpoint back-end. Offre anche
[funzionalità di gateway AI](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Perché MCP + Azure API Management?

Uno strumento MCP può usare un'operazione API esistente. API Management espone le operazioni selezionate
tramite un server MCP, applicando al contempo i criteri del gateway configurati.

## Panoramica

Questo caso illustra come esporre operazioni API selezionate come strumenti MCP.

Il flusso di lavoro facoltativo nel portale segue le
[istruzioni di API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Il supporto della distribuzione per la revisione di destinazione deve essere verificato separatamente.
Per verificare il supporto MCP 2026-07-28 per l'endpoint Streamable HTTP,
usa un client SDK moderno e rigoroso
per inviare `server/discover`, esaminare `supportedVersions`e provare
`tools/list` e un'operazione di sola lettura `tools/call`. Il
[client della documentazione](./docs-mcp/solution/python/README.md) dimostra questo
limite di individuazione; una distribuzione APIM necessita anche di una propria configurazione di autenticazione.

## Funzionalità principali

- Selezionare quali operazioni esporre come strumenti.
- Configurare criteri, ad esempio un limite di frequenza, per tali operazioni.

## Fare pratica senza distribuire risorse

Immagina un'API con `GET /orders/{id}` e `DELETE /orders/{id}`. Scegli l'operazione
di sola lettura `GET` come primo strumento. Annota l'ID ordine richiesto,
l'autorizzazione necessaria per il chiamante e cosa dovrebbe accadere se l'ordine
non esiste. Un limite di frequenza protegge la capacità, ma non autorizza l'accesso; non
esporre l'operazione di eliminazione senza un'esigenza aziendale esplicita e un'approvazione.

## Facoltativo: importare un'API

Se l'istanza di API Management non contiene un'API, segui le istruzioni per
[importare e pubblicare un'API back-end](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Facoltativo: esporre un'API come server MCP

Per esporre gli endpoint API, seguiamo questi passaggi:

1. Vai al portale di Azure e all'indirizzo seguente <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Vai all'istanza di API Management.

1. Nel menu a sinistra, seleziona API > Server MCP > + Crea nuovo server MCP.

1. In API, seleziona un'API REST da esporre come server MCP.

1. Seleziona una o più operazioni API da esporre come strumenti. Puoi selezionare tutte le operazioni o solo alcune.

    ![Seleziona i metodi da esporre](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Seleziona **Crea**.

1. Vai all'opzione di menu **API** e **Server MCP**, dovresti vedere quanto segue:

    ![Visualizza il server MCP nel riquadro principale](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    Il server MCP è stato creato e le operazioni API sono esposte come strumenti. Il server MCP è elencato nel riquadro Server MCP. La colonna URL mostra l'endpoint del server MCP, che puoi chiamare per eseguire test o all'interno di un'applicazione client.

## Facoltativo: configurare i criteri

I criteri sono regole XML applicate alle richieste. L'esempio seguente limita le chiamate
in base all'indirizzo IP del client. Un limite di frequenza non sostituisce l'autenticazione né l'autorizzazione.

Ecco come configurare un criterio per limitare la frequenza delle richieste al server MCP:

1. Nel portale, sotto API, seleziona **Server MCP**.

1. Seleziona il server MCP creato.

1. Nel menu a sinistra, sotto MCP, seleziona **Criteri**.

1. Nell'editor dei criteri, aggiungi o modifica i criteri da applicare agli strumenti del server MCP. I criteri sono definiti in formato XML. Ad esempio, puoi aggiungere un criterio per limitare le chiamate agli strumenti del server MCP (in questo esempio, 5 chiamate ogni 30 secondi per indirizzo IP del client). Ecco il codice XML che applica il limite di frequenza:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Ecco un'immagine dell'editor dei criteri:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Prova

Verifichiamo che il server MCP funzioni come previsto.

> [!NOTE]
> Azure API Management espone attualmente questo server tramite l'endpoint
> HTTP `/mcp` Streamable. Il trasporto HTTP+SSE precedente `/sse` è deprecato e
> deve essere usato solo con i client legacy.

VS Code con GitHub Copilot è l'applicazione host; crea un client MCP
per ogni server configurato. Per la configurazione nativa, usa **MCP: Add Server** e salva
il server in **Copilot Global** o, se disponibile, in una cartella radice dell'area di lavoro `.mcp.json`.
Queste destinazioni native usano lo `mcpServers` schema:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

Non usare `.vscode/mcp.json` per una nuova configurazione di Copilot. Quel file gestito dall'editor
usa lo `servers` schema per il Local harness deprecato. Consulta
[la guida alla configurazione MCP di VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
per le destinazioni attuali e i dettagli sulla compatibilità.

Se il prodotto APIM richiede una chiave di sottoscrizione, configura
**Ocp-Apim-Subscription-Key**. Questo meccanismo di accesso specifico di APIM non è un
token bearer OAuth. Fornisci la chiave senza un `Bearer` prefisso e non salvarla
in un file di configurazione condiviso. La configurazione nativa può fare riferimento a una
variabile di ambiente:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

Imposta `APIM_KEY` nell'ambiente disponibile all'host di Copilot. Per una
distribuzione MCP protetta con OAuth, segui le indicazioni sulla sicurezza MCP di
[APIM](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
e le [specifiche di autorizzazione MCP attuali](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
una chiave di sottoscrizione non sostituisce l'autorizzazione dell'utente.

Le schermate APIM collegate mostrano una configurazione precedente gestita dall'editor e potrebbero non
corrispondere all'interfaccia utente attuale di Copilot. I passaggi nell'interfaccia di VS Code e l'endpoint remoto non sono
stati testati in questa lezione.

### Usa la modalità Agente

Dopo aver aggiunto il server tramite una destinazione nativa di Copilot, apri la modalità Agente
e controlla se i relativi strumenti sono elencati. L'interfaccia utente attuale potrebbe differire dalle
schermate collegate, che mostrano un flusso di configurazione precedente.

Dovrebbe essere presente un'icona Strumenti come quella qui sotto, che elenca gli strumenti esposti dal server:

![Strumenti del server](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Fai clic sull'icona degli strumenti: dovrebbe apparire un elenco come quello seguente:

    ![Strumenti](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Inserisci un prompt nella chat per richiamare lo strumento. Ad esempio, se hai selezionato uno strumento per ottenere informazioni su un ordine, puoi chiedere all'agente informazioni su un ordine. Ecco un esempio di prompt:

    ```text
    get information from order 2
    ```

    A questo punto verrà visualizzata un'icona degli strumenti che ti chiederà di procedere con la chiamata a uno strumento. Seleziona Continua per eseguire lo strumento; dovrebbe apparire un risultato come quello seguente:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Verifica e risoluzione dei problemi

Per uno strumento di sola lettura sugli ordini, aspettati una risposta per un ordine che il chiamante è
autorizzato a leggere oppure un errore esplicito se non esiste. La risposta esatta
dipende dal back-end; non è garantito che l'ID ordine di esempio esista.
Se il server non è elencato in VS Code, verifica che l'URL e la configurazione corrispondano a
[la guida alla configurazione MCP di VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
In caso di richiesta rifiutata, controlla la sottoscrizione APIM e i criteri di autorizzazione;
non inserire mai chiavi in file sotto controllo del codice sorgente. Se l'individuazione non riesce, verifica
la versione del protocollo supportata dal gateway distribuito, invece di presumere che un endpoint HTTP
sia aggiornato.

## Riepilogo

Il gateway espone le operazioni API selezionate come strumenti e applica i criteri
configurati. Selezione, autorizzazione e limitazione della frequenza sono decisioni separate.
Rimuovi le risorse create per questo esercizio quando non sono più necessarie, seguendo
i criteri di pulizia e conservazione della tua organizzazione.


## Riferimenti

Ecco altre risorse per approfondire:

- [Esercitazione su Azure API Management e MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Esempio Python: proteggere server MCP remoti con Azure API Management (sperimentale)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Laboratorio sull'autorizzazione dei client MCP](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Usare l'estensione di Azure API Management per VS Code per importare e gestire API](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Registrare e individuare server MCP remoti in Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [Gateway AI](https://github.com/Azure-Samples/AI-Gateway) Ottimo repository che mostra molte funzionalità AI con Azure API Management
- [Workshop sui gateway AI](https://azure-samples.github.io/AI-Gateway/)  Include workshop che usano il portale di Azure, un ottimo modo per iniziare a valutare le funzionalità AI.

## Prossimi passi

- Caso facoltativo precedente: [Azure DevOps e YouTube](./UpdateADOItemsFromYT.md)
- Caso facoltativo successivo: [Pubblicazione sui social](./publora-social-publishing.md)
- Torna a: [Panoramica dei casi di studio](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->