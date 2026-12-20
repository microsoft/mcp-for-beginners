# Connettere gli agenti di Microsoft Foundry all'MCP attuale

Questa lezione usa [la specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, e `openai` **3.44.0**, fissato in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Avanzato · Durata stimata: 60–120 minuti**, esclusi configurazione, download
e provisioning cloud. Completa [il Modulo 09](../../09-CaseStudy/README.md)
e la [lezione Entra della Fase 3](../mcp-security-entra/README.md). I
test offline non richiedono un progetto Foundry; il bridge live sì.
Il controllo degli accessi basato sui ruoli (RBAC) concede autorizzazioni tramite ruoli assegnati.

## Obiettivi di apprendimento

- Individuare un server MCP reale e rendere disponibili i suoi strumenti a un agente Foundry.
- Configurare un endpoint di progetto e una distribuzione di modelli esistente.
- Instradare le chiamate di funzione dell'agente tramite un client MCP ufficiale con versione bloccata.
- Richiedere l'approvazione, preservare i dati di origine e segnalare gli errori degli strumenti.
- Eliminare le conversazioni e le versioni dell'agente create dall'applicazione.

## Perché usare un bridge lato host

Questo esempio usa **gli strumenti di funzione Foundry e il client MCP ufficiale**
per orchestrare gli strumenti, richiedere l'approvazione e gestire le risposte. Non
presuppone che un connettore MCP nativo ospitato supporti la revisione di destinazione.

Il [bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) crea un `PromptAgentDefinition` con
`FunctionTool` schemi individuati sul server MCP. L'host locale esegue
le chiamate di funzione approvate usando `Client(..., mode="2026-07-28")`, quindi invia
`function_call_output` gli elementi tramite l'API Foundry Responses. La
lista consentita contiene solo lo strumento `route_query` di sola lettura.

Microsoft Foundry è il nome del prodotto; il pacchetto Python rimane
`azure-ai-projects`. `agents.create_version` L'SDK installato usa
`get_openai_client()`, non threads/e runs dell'API Persistent Agents precedente.
Ogni richiesta Responses include un `AgentReference` bloccato sulla
versione creata. Il bridge non usa l'endpoint agente disponibile solo in anteprima né passa silenziosamente alla versione più recente creata da un altro processo.
Il bridge non usa l'endpoint agente disponibile solo in anteprima né passa silenziosamente alla versione più recente creata da un altro processo.

## Bridge, Toolkit e Toolbox a confronto

Il bridge di questa lezione è uno schema didattico, non un prodotto Microsoft: il codice host
offre gli strumenti MCP a un agente Foundry come strumenti di funzione e approva ogni
chiamata. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
è diverso: un endpoint MCP gestito in un progetto Foundry. Uno strumento Toolbox
contrassegnato come `require_approval=always` non blocca `tools/call`, quindi il codice dell'agente
deve comunque chiedere prima all'utente, come fa questo bridge. La compatibilità di Toolbox con
MCP 2026-07-28 **non è stata verificata**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) è l'estensione
per VS Code. Confronta tutti e tre in
[Toolkit, Toolbox e bridge a confronto](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Eseguire il bridge

La creazione di un agente e l'invocazione di un modello possono comportare costi; usa un
progetto autorizzato con un budget.

Da `05-AdvancedTopics`, installa i requisiti fissati, accedi con
`az login`e usa l'endpoint mostrato dal **tuo** progetto Foundry:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Concedi alla tua identità le autorizzazioni richieste per il progetto e il modello. La disponibilità di modelli,
strumenti e aree geografiche varia; verificala nel tuo progetto invece di
basarti su un elenco fisso di aree geografiche o su un nome di modello hardcoded.

Il bridge avvia [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) come sottoprocesso locale stdio.
Per ogni strumento richiesto, esamina gli argomenti esatti
e digita `yes` per approvare. Qualsiasi altro input nega l'operazione. L'agente
non può ampliare la lista consentita. Il ciclo si interrompe dopo al massimo sei risposte.

I risultati degli strumenti conservano un campo `source` per la provenienza. Un'etichetta di origine non è
una citazione esterna; quando usi invece la ricerca web, conserva URL e date
e verifica le affermazioni in modo indipendente. L'output degli strumenti non è un'istruzione attendibile.

## Notebook

Usa il [notebook Python](./mcp_support_python.ipynb) per eseguire lo stesso bridge.
Il [notebook offline](./mcp_support_local.ipynb) esercita individuazione, strumenti,
risorse, prompt e MRTR senza credenziali Azure.

Il notebook locale insegna il confine tra connessione e orchestrazione degli strumenti
prima di invocare Foundry.

## Verificare i confini

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

I test istanziano i tipi di modello dell'SDK Foundry attuale, simulano il client cloud
e si connettono a un client MCP moderno reale con il server della lezione. Verificano
approvazione e rifiuto, invio dei risultati, rifiuto degli strumenti sconosciuti e pulizia.
Il programma elimina solo la conversazione e la versione dell'agente che ha creato.
Gli errori restano visibili, compresi quelli di pulizia.

I test offline non verificano la creazione live di agenti Foundry, l'invocazione di modelli,
la fatturazione o l'autorizzazione Entra; queste richiedono risorse e
credenziali configurate. Inoltre, i test non dimostrano la compatibilità degli adattatori MCP nativi ospitati.
Non sostituire il bridge
con uno strumento MCP ospitato finché non ne verifichi l'individuazione, la negoziazione delle versioni,
l'instradamento HTTP, [le richieste con più round trip](../mcp-protocol-features/README.md#mrtr)
(MRTR), e il comportamento di autorizzazione. Un MRTR consente a un server di richiedere input
prima che il client riprovi un'operazione con la risposta.

## Sicurezza della distribuzione

Per stdio, recupera le credenziali del provider dall'ambiente o da un'identità gestita.
Non inviare mai il token Foundry come token MCP. Una risorsa MCP remota
richiede credenziali associate al proprio audience, metadati delle risorse protette e
controlli di autorizzazione; vedi [Entra ID](../mcp-security-entra/README.md).
Non usare intestazioni Authorization personalizzate senza restrizioni o approvazioni automatiche come
scorciatoia.

## Esercizio

Sostituisci lo strumento fixture nella lista consentita con uno degli strumenti di ricerca
[verificati](../web-search-mcp/README.md). Mantieni lo schema e gli URL di origine
, richiedi l'approvazione e aggiungi test per le chiamate rifiutate e gli errori di limitazione della frequenza.
Esegui l'esercizio cloud solo con un progetto autorizzato e un budget.

## Verifica e riepilogo

La richiesta di uno strumento da parte di un modello avvia automaticamente lo strumento? No. Il bridge controlla
la lista consentita e chiede all'utente di approvare gli argomenti esatti. Invia un
risultato separato a Foundry ed elimina le risorse che ha creato.

## Riferimenti

- [Chiamate di funzione Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Agenti Foundry basati su prompt](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Prossimi passi

**Precedente:** [ricerca web in tempo reale](../mcp-realtimesearch/README.md) ·
**Successivo:** [progettazione del contesto](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->