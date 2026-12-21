# Che cos'è Foundry Toolbox?

**Facoltativo: è richiesto il cloud.** Questa lezione non fa parte del percorso gratuito per principianti.

**Livello:** Intermedio; facoltativo. **Stima della durata:** 15 minuti per i
passaggi pratici se hai già una toolbox, 30–45 minuti includendo la
lettura. **Prerequisiti:** [Creare un client](../02-client/README.md),
[Ispezionare ed eseguire il debug di un server](../13-mcp-inspector/README.md), e
[Toolkit, Toolbox e bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Percorso facoltativo:** Dopo [aver ispezionato ed eseguito il debug di un server](../13-mcp-inspector/README.md);
torna al [percorso di apprendimento](../README.md#your-learning-path).

> [!WARNING]
> **Richiede Azure (e risorse a pagamento).** È necessario un abbonamento Azure, un progetto
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> con una toolbox e un modello distribuito. Queste risorse possono comportare costi
> finché esistono. Salta questa lezione se stai seguendo il percorso gratuito per
> principianti; nessun contenuto successivo del corso dipende da essa.

<!-- Separate callouts. -->

> Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nota sugli endpoint ospitati:** Questo riferimento si applica al codice locale e agli
strumenti di questo corso, non al servizio ospitato di Microsoft. Questa lezione non certifica quale revisione MCP utilizzi l'endpoint Foundry Toolbox ospitato, e il corso non ha
verificato tale endpoint rispetto a
. Prima di fare affidamento su un qualsiasi `2026-07-28`comportamento, consulta la `2026-07-28`
documentazione di Foundry Toolbox
[e la versione del protocollo effettivamente negoziata dal client; lo](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
script del passaggio 3
[la stampa. Tieni traccia dei progressi in](#step-3-list-tools-with-python) la
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Pulizia al termine

Questa lezione legge soltanto da una toolbox, quindi non crea risorse. Se hai
creato una toolbox o un progetto solo per questa lezione, eliminalo al termine per
smettere di pagarlo:

1. Cancella il token di accesso dalla shell (vedi [Passaggio 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` in PowerShell o `unset TOKEN` in bash.
2. Elimina la toolbox con
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` versione 1.25 o successive con l'estensione `microsoft.foundry` extension), oppure eliminala
   dalla scheda Toolboxes in Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Dopo aver eliminato una toolbox, il relativo endpoint smette di funzionare.
3. Se hai creato un gruppo di risorse solo per questa lezione, eliminalo dal
   portale Azure oppure esegui `azd down` dalla cartella del progetto che
   lo ha `azd down` creato. Il comando elimina definitivamente tutto il contenuto del gruppo di
   risorse, quindi non eseguirlo su un progetto condiviso o esistente. Vedi
   [Pulizia delle risorse](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Cosa imparerai

Al termine di questa lezione, sarai in grado di:

- Spiegare cos'è una toolbox di Foundry e quali tipi di strumenti può raggruppare.
- Descrivere come gli agenti si connettono a una toolbox.
- Accedere con Microsoft Entra ID ed elencare gli strumenti di una toolbox con MCP Inspector
  e con un client MCP Python.
- Spiegare perché `require_approval=always` da solo non interrompe una chiamata a uno strumento.

## Toolkit, Toolbox e bridge sono cose diverse

**Foundry Toolkit** è un'estensione di VS Code. **Foundry Toolbox** è un endpoint MCP gestito
in un progetto Foundry; è l'argomento di questa lezione. Il
**bridge MCP** della [lezione 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
è uno schema del corso in cui il tuo codice passa gli strumenti MCP a un agente. Consulta
la [tabella comparativa](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) e il
glossario [per maggiori informazioni.](../../00-Introduction/glossary.md#foundry-toolbox).

## Che cos'è una toolbox?

Una [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
è un insieme selezionato di strumenti che Foundry rende disponibili tramite **un unico endpoint compatibile con MCP
L'endpoint**. La crei una volta in un progetto Foundry e qualsiasi agente o client MCP
che vi ha accesso può individuare e usare i relativi strumenti. Le credenziali di ogni strumento si trovano
nelle connessioni del progetto, non nel codice dell'agente.

Ogni modifica a una toolbox crea una **versione immutabile**. La prima versione
diventa quella `default_version`; le versioni successive devono essere promosse prima che gli agenti
possano vederle.

### Tipi di strumenti raggruppabili in una toolbox

In base all'elenco degli [strumenti supportati](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
, una toolbox può combinare:

- [Server MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  inclusi [server MCP gestiti basati su spazi dei nomi dei connettori](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Anteprima**)
- [strumenti OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Strumenti (Agent-to-agent (A2A)) per agenti](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Ricerca sul Web](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), interprete di codice, ricerca file e browser
  automazione, Fabric IQ, Work IQ e lo strumento per i promemoria
- [Ricerca degli strumenti](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  che aggiunge `tool_search` e `call_tool` strumenti ausiliari per toolbox di grandi dimensioni
- [Competenze](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Anteprima**)

Alcuni strumenti degli agenti non possono essere inseriti in una toolbox, tra cui
[la chiamata di funzioni](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Non tutti i tipi di strumenti sono disponibili in ogni area geografica o con ogni modello.

## Come una toolbox si connette agli agenti

La toolbox è un server MCP raggiungibile tramite Streamable HTTP. I chiamanti inviano un
token bearer Microsoft Entra per l'ambito `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Descrizione testuale:* un agente o un client MCP invia richieste MCP con un token Entra a un unico endpoint
della toolbox. La toolbox inoltra ogni chiamata al server MCP, allo strumento OpenAPI, all'agente A2A o allo strumento integrato corrispondente, usando le credenziali
memorizzate nelle connessioni del progetto.
Modalità comuni di connessione:

Agenti ospitati

- **con le integrazioni** Python e .NET gestite da Microsoft
  [vedi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (gli [agenti ospitati](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** con [Usare Foundry Toolbox con LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Qualsiasi client MCP**, come MCP Inspector o il client Python usato in questa
  lezione, per verificare quali strumenti espone una toolbox.

Una toolbox ha due [modelli di endpoint](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Ruolo | Endpoint | Utilizzo |
| --- | --- | --- |
| Consumer | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Connette gli agenti; fornisce sempre la `default_version` |
| Developer | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Verifica una versione specifica prima di promuoverla |

`{project_endpoint}` ha questo aspetto
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### L'approvazione spetta al tuo agente

Una toolbox può contrassegnare uno strumento come `require_approval=always`. L'endpoint **non
blocca le chiamate** `tools/call` a quello strumento: un agente può comunque chiamarlo senza che nessuno
venga interpellato. Il codice dell'agente deve mostrare all'utente il nome dello strumento e gli
argomenti, attendere un sì e solo allora effettuare la chiamata. Un prompt di sistema da solo
non lo garantisce. Vedi
[Applicare l'approvazione degli strumenti](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
le indicazioni sull'approvazione in [Aggiungere un LLM al client](../03-llm-client/README.md),
e l'approvazione con tipi in`yes` la
[lezione 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Elencare gli strumenti non li esegue. Gli esempi di questa lezione si limitano a elencarli.

## Prima di iniziare

Ti occorrono:

- Un progetto Foundry esistente che abbia già una toolbox. Per crearne una, segui
  [Creare e gestire una toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  oppure la [guida rapida alle toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Il ruolo **Foundry User** nel progetto
  ([requisiti preliminari](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- L'interfaccia a riga di comando [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  con accesso effettuato `az login` al tenant proprietario del progetto.
- Node.js 26.14.0 LTS per MCP Inspector e Python 3.13 per il client Python.

### Recuperare l'endpoint della toolbox

Usa l'endpoint **consumer** . Puoi procedere in uno dei seguenti modi:

- In VS Code, seleziona **Foundry Toolkit** nella barra delle attività. In
  **Risorse personali**, espandi il progetto, quindi **Strumenti**. Nella scheda **Toolboxes**
  , copia il valore della colonna **Endpoint URL** .
- In alternativa, esegui `azd ai toolbox show <toolbox-name>` e componi l'URL usando il modello consumer riportato sopra.
  Salvalo in una variabile di ambiente. In PowerShell:

In bash:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

Passaggio 1: accedere e ottenere un token

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Inspector richiede un token bearer. Ottieni un token Entra di breve durata per Foundry e

conservalo in una variabile di ambiente. Non inserire mai un token nell'URL.
PowerShell:

bash:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

Considera il token come una password. Non stamparlo, condividerlo o inserirlo nel controllo del codice sorgente.

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> I token digitati nella riga di comando possono finire nella cronologia della shell o negli
> elenchi dei processi, quindi cancella la variabile al termine
> vedi (Pulizia
> [Passaggio 2: elencare gli strumenti con MCP Inspector](#clean-up-when-you-finish)).

## Esegui la versione fissata della CLI di Inspector sulla toolbox. Invia

e `tools/list` stampa il risultato.
PowerShell:

bash:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

Ogni strumento nel risultato ha un

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

, un `name`, un `description`e, `inputSchema`per gli strumenti della toolbox, un valore
. Inspector oscura `_meta.tool_configuration.require_approval` le intestazioni sensibili quando le stampa. Per altre opzioni di Inspector, consulta
Ispezionare ed eseguire il debug di un server
Passaggio 3: elencare gli strumenti con Python [Lo](../13-mcp-inspector/README.md).

## script accede con

che riutilizza la tua [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) sessione. Si connette alla toolbox, elenca tutti gli
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
strumenti e stampa il nome, l'impostazione di approvazione e la descrizione di ciascuno. Non `az login` chiama mai uno strumento e non stampa mai il token.
Dalla cartella
:

Lo script legge `16-foundry-toolbox/python` dall'ambiente. In alternativa, puoi copiare

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

in `TOOLBOX_ENDPOINT` e incollare lì l'endpoint;
`.env.example` viene ignorato da `.env` Git. Se la variabile non è impostata, lo script si interrompe prima di accedere. `.env` Il nucleo dello script invia il token come intestazione e richiede l'elenco degli strumenti:
consente al client di ripiegare sul precedente handshake di connessione quando

un server ne ha bisogno. Lo script stampa la versione del protocollo effettivamente

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` negoziata dal client, così puoi vedere quale versione ha usato la toolbox.
Esempio di output
solo a scopo illustrativo; i nomi, la versione e le descrizioni degli strumenti

saranno diversi (Se
fosse usato da un agente, il codice dell'agente dovrebbe chiedere all'utente):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

prima di chiamarlo. `send_email` Altri linguaggi
Microsoft gestisce integrazioni per toolbox solo per

## Python e .NET

, quindi questa **lezione non include esempi per TypeScript, Java o Rust. Per chiamare una toolbox da** un altro linguaggio, dovresti usare un client MCP Streamable HTTP standard, ottenere il tuo
token Entra per
e implementare autonomamente il contratto di runtime degli agenti ospitati
Usare una toolbox con un agente ospitato `https://ai.azure.com/.default`Gli esempi per altri linguaggi sono previsti quando sarà possibile mostrarli senza
codice di accesso personalizzato.
([Risoluzione dei problemi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Sintomo
Cosa verificare

## HTTP 401

| Il token è scaduto o ha usato l'ambito sbagliato. Ottieni un nuovo token per | HTTP 403 |
| --- | --- |
| Sono previsti due controlli di accesso: la tua identità che chiama la toolbox e la toolbox che chiama ogni strumento downstream. Verifica prima il progetto, la versione e il tuo ruolo; vedi | Autenticazione della toolbox `https://ai.azure.com/.default`. |
| Nessuno strumento, oppure meno del previsto | Verifica il nome della toolbox e che la versione predefinita contenga gli strumenti. Per gli strumenti MCP, A2A o OpenAPI, verifica le connessioni e le autorizzazioni. Gli strumenti integrati potrebbero essere ancora in fase di provisioning; attendi qualche secondo e riprova. [Controlla che](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| la toolbox | e i relativi strumenti siano configurati correttamente. |
| Gli strumenti di una nuova versione non vengono visualizzati | L’endpoint per i consumer serve solo la versione predefinita. [Promuovi la versione](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), oppure testala con l’endpoint per sviluppatori. |
| Altro | Segui [Risolvi i problemi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) e [diagnostica i problemi di individuazione](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Non includere mai token nelle richieste di assistenza. |

## Verifica la comprensione

1. Qual è l’endpoint MCP gestito: Foundry Toolkit o Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit è l’estensione per VS Code.*
2. Uno strumento è contrassegnato come `require_approval=always`. Il toolbox rifiuterà un
   `tools/call` che nessuno ha approvato? *No. Il codice del tuo agente deve chiedere all’utente
   prima.*
3. Perché usare l’endpoint per i consumer negli agenti? *Fornisce sempre la versione predefinita
   versione, così puoi promuovere una nuova versione senza modificare il codice dell’agente.*

## Riepilogo e passaggio successivo

Un Foundry toolbox riunisce molti tipi di strumenti dietro un unico endpoint MCP, con accesso effettuato
con Microsoft Entra ID. Hai elencato i suoi strumenti con Inspector e Python
senza eseguirne nessuno. Ricordati di [fare pulizia](#clean-up-when-you-finish),
e poi tornare al [percorso di apprendimento](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->