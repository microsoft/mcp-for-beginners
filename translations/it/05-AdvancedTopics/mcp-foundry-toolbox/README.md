# Crea un agente ospitato con Foundry Toolbox

**Facoltativo – è necessario il cloud.** Questa lezione non fa parte del percorso gratuito per principianti.

**Fase 5 · Avanzato · Facoltativo.** **Tempo stimato:** 60–90 minuti,
esclusa la configurazione delle risorse cloud. **Prerequisito:**
[Che cos’è Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(lezione 3.16) e
[Integra MCP con gli agenti Foundry](../mcp-foundry-agent-integration/README.md)
(lezione 5.13).

> [!WARNING]
> **Richiede risorse Azure (a pagamento).** Ti servono una sottoscrizione Azure, un progetto
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> con un toolbox e un modello distribuito. Queste risorse possono comportare costi
> finché esistono. Se stai seguendo il percorso gratuito per principianti, salta
> questa lezione: nessuna lezione successiva del corso ne dipende. Al termine, segui la procedura
> [Esegui la pulizia al termine](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nota sull’endpoint ospitato:** Questo riferimento si applica al codice locale e agli
strumenti di questo corso, non al servizio ospitato di Microsoft. Questa lezione non certifica quale versione di MCP
utilizzi l’endpoint ospitato di Foundry Toolbox e il corso non ha
testato tale endpoint con `2026-07-28`. Gli esempi qui chiamano il toolbox
tramite le librerie di agenti Microsoft, quindi non stampano una versione del protocollo.
Prima di fare affidamento su qualsiasi `2026-07-28` comportamento, consulta la
[documentazione di Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ed esegui lo
[script di elenco della lezione 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
che stampa la versione negoziata dal toolbox. Tieni traccia dei progressi in
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Cosa imparerai

Al termine di questa lezione, saprai:

- Eseguire in Python o .NET un agente ospitato che ottiene gli strumenti da un
  toolbox.
- Dimostrare che `require_approval=always` non blocca di per sé una chiamata a uno strumento e
  aggiungere un controllo di approvazione lato chiamante che chieda prima all’utente.
- Associare un agente a una singola versione del toolbox e spiegare come funziona la promozione.
- Spiegare quando attivare la ricerca degli strumenti per un toolbox di grandi dimensioni.
- Descrivere come un toolbox autentica un utente presso uno strumento downstream per conto suo.

## Toolkit, Toolbox e bridge sono cose diverse

**Foundry Toolkit** è un’estensione di VS Code che può generare codice iniziale per un
toolbox. **Foundry Toolbox** è l’endpoint MCP gestito utilizzato in questa lezione. Il
**bridge MCP** della [lezione 5.13](../mcp-foundry-agent-integration/README.md) è
un modello didattico in cui il tuo codice passa gli strumenti MCP a un agente. Consulta la
[tabella di confronto](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
e le voci del glossario relative a
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) e al
[bridge MCP](../../00-Introduction/glossary.md#mcp-bridge).

## Come si integra l’esempio

Ogni esempio contiene due programmi:

- Un **agente ospitato** che espone il protocollo Responses su
  `http://localhost:8088`. Si connette al tuo toolbox tramite MCP con un token Microsoft Entra e lascia che sia il modello a scegliere gli strumenti.
  e lascia che sia il modello a scegliere gli strumenti.
- Un piccolo **chiamante** che invia una domanda all’agente. Quando l’agente vuole
  eseguire uno strumento che richiede approvazione, il chiamante mostra il nome e gli
  argomenti dello strumento e ti chiede conferma `y/N` prima di eseguire qualsiasi operazione.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*Descrizione testuale:* fai una domanda al chiamante, che la invia
all’agente ospitato. L’agente elenca gli strumenti del toolbox. Quando il modello seleziona uno
strumento che richiede approvazione, l’agente restituisce una richiesta di approvazione invece di
chiamarlo. Il chiamante mostra il nome e gli argomenti dello strumento e ti chiede `y`.
Invia la tua risposta nella stessa conversazione. L’agente chiama lo strumento
solo se hai approvato; altrimenti risponde senza usarlo.

| Linguaggio | Agente ospitato | Chiamante | Controllo di approvazione |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Le istruzioni per la configurazione e l’esecuzione sono nel [README di Python](python/README.md) e nel
[README di .NET](dotnet/README.md).

## L’approvazione spetta al tuo codice

In un toolbox puoi contrassegnare uno strumento come `require_approval=always`
([Configura require_approval su uno strumento](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Questa impostazione è **metadati**. L’endpoint MCP del toolbox **non blocca le chiamate**
`tools/call` per quello strumento, quindi un agente può comunque chiamarlo senza che nessuno venga
interpellato. Nemmeno una frase nel prompt di sistema come «chiedi sempre prima»
impone davvero il controllo. Il codice che esegue l’agente deve fermarsi, chiedere all’utente e riprendere solo dopo aver ricevuto un sì. Consulta
Imponi l’approvazione degli strumenti
[Imponi l’approvazione degli strumenti](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

I framework per agenti sono utili, ma non costituiscono il controllo:

- In Python, `FoundryToolbox` legge i `require_approval` metadati
  quando non imposti `approval_mode`, e trasforma la chiamata a quello strumento in una
  `mcp_approval_request`.
- In .NET, `AddFoundryToolboxes` avvolge gli `always` strumenti in modo che generino una richiesta di
  approvazione invece di essere eseguiti.

Entrambi si limitano a **creare** la richiesta. Qualcuno deve comunque mostrarla a una persona
e inviare una risposta. In questi esempi se ne occupa il chiamante, e la decisione
viene presa da una piccola funzione che puoi testare:

- Approva solo se digiti `y` oppure `yes`.
- Rifiuta **qualsiasi altra cosa, anche una riga vuota.** Rifiuta qualsiasi altra cosa, anche una riga vuota.
- Rifiuta **qualsiasi altra cosa, anche una riga vuota.** quando non c’è nessuno a cui chiedere (per esempio, se l’input è reindirizzato o se il
  programma viene eseguito in CI).
- Rifiuta **qualsiasi altra cosa, anche una riga vuota.** una richiesta che non ha ricevuto, oppure una richiesta con il nome dello strumento mancante o
  con argomenti che non sono un oggetto JSON.
- Invia la risposta come `mcp_approval_response` con il corrispondente
  `approval_request_id`, nella stessa conversazione (`previous_response_id`).

Python (`approval.py`, versione abbreviata; quella completa stampa anche il motivo del rifiuto):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) segue le stesse regole in `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Non disattivare l’archiviazione delle risposte.** L’agente ospitato conserva ogni richiesta di approvazione
> in sospeso per poterla associare alla tua risposta. Se il chiamante invia
> `"store": false`, l’host Python non salva quello stato e il tuo
> `mcp_approval_response` non può essere associato. Gli esempi non impostano mai `store`.

Learn consiglia di usare `require_approval: never` a meno che il runtime non possa sospendersi,
raccogliere una risposta e riprendere l’esecuzione. Questi esempi possono farlo, perciò mantengono
`always`. Confronta questo approccio con gli altri contenuti del corso sull’approvazione:

- Le indicazioni sull’approvazione in [Aggiungi un LLM al tuo client](../../03-GettingStarted/03-llm-client/README.md).
- L’approvazione tipizzata in`yes` nella [lezione 5.13](../mcp-foundry-agent-integration/README.md).
- [L’approvazione è responsabilità del tuo agente](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  nella lezione 3.16.
- Il [modulo sulla sicurezza](../../02-Security/README.md).

## Associa una versione del toolbox

Ogni modifica a un toolbox crea una nuova versione **immutabile**
([Gestisci le versioni del toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
La prima versione diventa quella `default_version`del toolbox. Le versioni successive non
raggiungono gli agenti finché non
[ne promuovi una come predefinita](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Un toolbox ha due endpoint
([Ottieni l’endpoint MCP del toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Ruolo | Endpoint | Comportamento |
| --- | --- | --- |
| Utilizzatore | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Fornisce sempre la versione `default_version` |
| Sviluppatore | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Fornisce esattamente quella versione |

Scegli quello più adatto
([Scegli l’endpoint del toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Segui la versione predefinita** (endpoint dell’utilizzatore). La promozione di una nuova versione modifica
  gli strumenti del tuo agente senza ridistribuirlo. Per impostazione predefinita, entrambi gli esempi funzionano così.
- **Associa una versione** (endpoint dello sviluppatore). Il tuo agente mantiene gli stessi strumenti
  finché non ne modifichi la configurazione. Usalo per testare una versione prima di
  promuoverla o per distribuire le modifiche a un agente alla volta.

Nell’esempio Python, associa una versione impostando `TOOLBOX_ENDPOINT` sull’endpoint dello
sviluppatore; ha la precedenza su `TOOLBOX_NAME`. L’esempio .NET
usa `AddFoundryToolboxes` con il nome di un toolbox, che si connette all’endpoint dell’utilizzatore
e segue la versione predefinita.

## Trovare strumenti in un toolbox di grandi dimensioni

Quando un toolbox contiene molti strumenti, inviare al modello tutte le relative descrizioni
spreca contesto e aumenta la probabilità di scelte errate.
[La ricerca degli strumenti](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
risolve il problema. Aggiungi `{"type": "toolbox_search"}` al toolbox oppure seleziona **Ricerca
degli strumenti** in Foundry Toolkit. In questo modo `tools/list` nasconde gli strumenti del toolbox e
restituisce invece due strumenti di supporto
([Come funziona la ricerca degli strumenti](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` accetta un testo in linguaggio naturale `query` e un valore `limit`
  (predefinito 5, massimo 10) e restituisce le definizioni degli strumenti più pertinenti,
  ordinate con BM25.
- `call_tool` esegue uno strumento individuato in base al nome.

Learn consiglia la ricerca degli strumenti quando un toolbox ne contiene più di 10–15. Per rendere più facile trovare gli strumenti
importanti, imposta `pin` oppure `additional_search_text` su uno strumento
([Ottimizza l’individuazione degli strumenti](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

L’approvazione resta necessaria: il controllo del chiamante vede il nome **effettivo** dello strumento e gli
argomenti nella richiesta di approvazione, quindi leggili attentamente prima di approvare una
`call_tool` richiesta. Gli esempi non richiedono modifiche al codice per usare la ricerca degli strumenti.

## Accedi per conto dell’utente

Il tuo agente accede sempre al toolbox con la propria identità Entra (le tue
credenziali di sviluppo quando esegui il programma in locale). Anche alcuni strumenti downstream devono
sapere **quale utente** sta effettuando la richiesta, per esempio per leggere solo la posta o i
file di quell’utente. Configura questa impostazione nella **connessione del progetto**, dello strumento, non nel
codice dell’agente ([Configura la delega utente Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Scegli un tipo di autenticazione per la connessione
([Scegli un tipo di autenticazione](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Tipo di autenticazione | Chi agisce | Note |
| --- | --- | --- |
| `UserEntraToken` | Foundry o l’identità dell’agente, per conto dell’utente | Usa il contesto dell’utente dalla richiesta dell’agente in ingresso |
| `AgentOnBehalfOfUser` (**Anteprima**) | L’identità dell’agente, per conto dell’utente | Richiede lo schema dell’endpoint `AgentBlueprint` dell’endpoint |
| `OAuth2` | L’utente accede allo strumento durante la conversazione | L’utente completa una procedura OAuth di consenso separata |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*Descrizione testuale:* l’utente accede all’app client, che invia la
richiesta all’agente ospitato. L’agente chiama il toolbox con il proprio token e
l’ID di chiamata della richiesta. Il toolbox cerca la connessione dello strumento, ottiene un
token delegato per quell’utente e chiama lo strumento downstream. Lo strumento restituisce
solo i dati che l’utente è autorizzato a vedere.

Tieni presenti queste regole:

- Le integrazioni con l’agente ospitato passano al toolbox l’ID di chiamata della richiesta per
  l’intestazione (della `x-agent-foundry-call-id` richiesta). Non codificarlo mai direttamente né riutilizzarne uno
  proveniente da un’altra richiesta.
- [Gli strumenti OpenAPI non supportano il passthrough dell’identità OAuth](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  nemmeno in un toolbox. Per questi strumenti, usa l’autenticazione anonima, basata su chiave o con identità gestita.
  Testa con due utenti diversi e verifica che ciascuno veda solo i propri dati.
- Non registrare token o link di consenso.
  Per approfondire i concetti, consulta

Opzioni di delega utente
[Opzioni di delega utente](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
e
[Connetti l’agente al toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Funzionalità in anteprima

Queste funzionalità del toolbox sono in **anteprima**. . Possono cambiare e potrebbero non
essere disponibili in tutte le aree geografiche:

- **Competenze** (**Anteprima**):
  [Competenze](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Connettori gestiti** (**Anteprima**): server MCP gestiti basati su
  [spazi dei nomi dei connettori](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Attività di lunga durata** (**Anteprima**):
  [Operazioni di lunga durata](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn collega questa funzionalità alla specifica MCP `2025-11-25`Questo corso
  non l'ha testata rispetto a `2026-07-28`; vedi
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** autenticazione (**Anteprima**): vedi
  [Accedi per conto dell'utente](#sign-in-on-the-users-behalf).

Gli esempi non dipendono da alcuna funzionalità in Anteprima.

## Esegui gli esempi

1. Crea o riutilizza una toolbox con almeno uno strumento. Per vedere il controllo di approvazione
   funzionare, contrassegna uno strumento `require_approval=always`.
   [Ottieni l'endpoint della toolbox](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   nella lezione 3.16.
2. Segui il [README di Python](python/README.md) oppure il
   [README di .NET](dotnet/README.md) per configurare `.env`, avvia l'agente ed esegui
   il chiamante.
3. Fai una domanda che richiede lo strumento di approvazione. Rispondi `n` per primo e conferma che lo
   strumento non venga eseguito. Poi chiedi di nuovo e rispondi `y`.
4. Esegui i test offline. Verificano le regole di approvazione senza Azure.

## Altre lingue

Microsoft gestisce integrazioni toolbox per **Python e .NET** soltanto, quindi questa
lezione non include esempi in TypeScript, Java o Rust. Un'altra lingua
richiederebbe un client MCP Streamable HTTP semplice, un proprio accesso Entra per
`https://ai.azure.com/.default`e una propria implementazione del contratto di runtime dell'agente ospitato
runtime
([Usa una toolbox con un agente ospitato](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Sono previsti esempi per altre lingue. Sono in attesa di test rispetto alla
specifica MCP `2026-07-28`; segui i progressi in
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Pulizia al termine

Elimina ciò che hai creato per smettere di pagarlo. Usa
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` versione 1.25 o successive con l' `microsoft.foundry` estensione):

1. Arresta l'agente locale (Ctrl+C) ed elimina il tuo `.env`
   file. Se hai eseguito l'host Python, puoi anche eliminare la sua cartella di stato locale
   (`~/.agentserver/state_stores`, oppure la cartella in `AGENTSERVER_STATE_ROOT`).
2. Elimina la toolbox. Il suo endpoint smetterà di funzionare:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Se la toolbox è dichiarata nel tuo `azure.yaml`, `azd deploy --all`
   la ricrea; rimuovila anche da `azure.yaml` anche.
3. Elimina eventuali connessioni create solo per questa lezione:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Se `azd` hai creato il progetto Foundry per questa lezione, esegui `azd down` da
   quella cartella. Elimina definitivamente il gruppo di risorse del progetto e
   tutto ciò che contiene, quindi non eseguirlo su un progetto condiviso. Se hai selezionato
   un **esistente** progetto, `azd down` lascia il progetto, il relativo gruppo di risorse
   e qualsiasi agente ospitato distribuito al loro posto; elimina separatamente quelli che non ti servono più
   separatamente (ad esempio, nel portale Foundry).
5. Se hai creato un gruppo di risorse appositamente per questa lezione, puoi eliminarlo nel
   portale di Azure.

Vedi [Pulire le risorse](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Risoluzione dei problemi

| Sintomo | Cosa verificare |
| --- | --- |
| L'agente termina con un errore di impostazione mancante | Copia `.env.example` in `.env` e compila ogni valore. |
| HTTP 401 o 403 dalla toolbox | Accedi di nuovo con `az login`e verifica il tuo ruolo nel progetto. Vedi [Autenticare l'agente alla toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| L'agente si avvia ma non ha strumenti | Verifica `TOOLBOX_NAME` e che la versione predefinita abbia strumenti. Vedi [Risolvere i problemi di connessione](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Non viene visualizzata alcuna richiesta di approvazione | Lo strumento non è contrassegnato come `require_approval=always` nella versione usata dall'agente. Verifica la versione o fissala. |
| La risposta di approvazione viene rifiutata | Il chiamante ha inviato la risposta in una nuova conversazione oppure l'archiviazione era disattivata. Inviala con `previous_response_id` e non impostare `store` su `false`. |
| Il chiamante rifiuta senza chiedere | L'input non è interattivo (pipe o CI). Esegui il chiamante in un terminale. |
| Altro | Vedi [la risoluzione dei problemi della lezione 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) e [Risoluzione dei problemi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Non includere mai token nelle richieste di supporto. |

## Verifica la comprensione

1. Uno strumento è contrassegnato come `require_approval=always`. Che cosa impedisce una chiamata non approvata?
   *Il tuo codice: il chiamante chiede all'utente e solo un sì esplicito autorizza la chiamata.
   L'endpoint della toolbox non blocca la chiamata.*
2. Il chiamante viene eseguito in CI senza terminale. Cosa dovrebbe fare il controllo di approvazione?
   *Rifiutare la chiamata.*
3. Hai creato la versione 3 di una toolbox, ma gli agenti usano ancora la versione 2. Perché?
   *La versione 3 non è promossa a predefinita. Promuovila oppure configura gli agenti affinché usino l'
   endpoint per sviluppatori della versione 3.*
4. Quando dovresti attivare la ricerca degli strumenti? *Quando una toolbox ha molti strumenti (Learn
   consiglia più di 10–15).*

## Riepilogo e passaggio successivo

Hai eseguito un agente ospitato che ottiene gli strumenti da una toolbox Foundry e
hai aggiunto un controllo di approvazione nel tuo codice perché la toolbox non lo applica
`require_approval`. Hai anche visto come fissare le versioni, cercare in toolbox di grandi dimensioni,
e accedere per conto di un utente. Ricordati di [pulire le risorse](#clean-up-when-you-finish),
, quindi torna alla panoramica degli [Argomenti avanzati](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->