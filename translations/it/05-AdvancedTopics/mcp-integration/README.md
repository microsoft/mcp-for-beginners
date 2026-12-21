# Integrare MCP con i servizi IA aziendali

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, e
`azure-ai-ml` **1.35.2**, fissati in [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Avanzato · Durata stimata: 60–120 minuti**, esclusi configurazione, download
e provisioning del cloud. Completa [Modulo 09](../../09-CaseStudy/README.md)
prima di tornare a questa lezione. Per l'ambiente di test locale, segui la
[configurazione del modulo](../README.md#run-and-validate).
Il controllo degli accessi basato sui ruoli (RBAC) concede autorizzazioni tramite ruoli assegnati.
Microsoft Foundry fornisce servizi per creare applicazioni IA. Azure
Machine Learning (Azure ML) fornisce servizi per gestire job e modelli ML.

## Obiettivi di apprendimento

- Richiamare un modello Azure OpenAI//Foundry da uno strumento MCP.
- Connettere un agente Microsoft Foundry agli strumenti tramite il client MCP ufficiale.
- Inviare una pipeline Azure ML configurata dall'operatore ed esporre i metadati del modello.
- Mantenere le credenziali cloud e la selezione delle risorse fuori dagli input controllati dal modello.

## Scegliere un esempio

Questi file sorgente usano SDK aggiornati. I test utilizzano provider simulati e
client MCP ufficiali:

| Integrazione | Sorgente | Confine |
| --- | --- | --- |
| Generazione diretta del modello | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Lo strumento MCP richiama una distribuzione Responses API configurata |
| Orchestrazione di un agente Foundry | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | L'host associa le chiamate alle funzioni approvate a MCP moderno |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Il server locale espone un job verificato e la versione esatta del modello registrato |

MCP trasporta richieste, schemi e risultati. L'inferenza del modello, lo stato della conversazione dell'agente e il calcolo ML restano servizi esterni al protocollo.
Né l'individuazione né un'annotazione dello strumento concedono l'autorizzazione a usarli.
Né l'individuazione né un'annotazione dello strumento concedono l'autorizzazione a usarli.

## Configurazione diretta del modello e dell'agente

Segui [la generazione tramite provider diretto](../mcp-sampling/README.md) per l'
endpoint compatibile con OpenAI e l' [integrazione Foundry](../mcp-foundry-agent-integration/README.md)
per l'endpoint del progetto. Usa il nome di distribuzione effettivo della tua risorsa,
non un nome di modello copiato da un tutorial. I tipi di endpoint non sono intercambiabili.

`DefaultAzureCredential` usa la tua identità di sviluppo autorizzata o l'identità gestita di una
distribuzione. Concedi solo i ruoli richiesti da ciascun servizio.
Il token bearer del servizio modello non è un token di accesso MCP; non inoltrarlo
a un'altra risorsa.

## Configurazione Azure ML

L'esempio ML non accetta argomenti arbitrari per sottoscrizione, modello, percorso del filesystem
o job eseguibile. L'operatore imposta:

| Variabile | Valore |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Sottoscrizione contenente l'area di lavoro |
| `AZURE_RESOURCE_GROUP` | Gruppo di risorse dell'area di lavoro |
| `AZURE_ML_WORKSPACE` | Area di lavoro esistente |
| `AZURE_ML_JOB_FILE` | Percorso assoluto al job verificato/YAML della pipeline |
| `AZURE_ML_MODEL_NAME` | Nome del modello registrato esistente |
| `AZURE_ML_MODEL_VERSION` | Versione esatta del modello registrato |

Da `05-AdvancedTopics`, con i requisiti fissati installati e un'identità
autorizzata:

```powershell
python samples\ml_server.py
```

Configura l'host MCP in modo che avvii quel comando stdio. `model_metadata` legge
l'identità e la versione del modello configurato. `submit_pipeline` invoca
`MLClient.jobs.create_or_update` con il job caricato da `load_job`; lo strumento
restituisce il nome, l'ID e lo stato dell'invio, senza dichiarare che sia stato completato.
Lo YAML verificato deve fare riferimento a risorse di calcolo, ambienti e input autorizzati.

**L'invio della pipeline è un effetto collaterale e può comportare costi.** Richiedi l'
approvazione dell'host e RBAC di Azure prima dell'esecuzione. Le annotazioni distruttive/non idempotenti
sono suggerimenti, non un meccanismo di applicazione. Non esporre questo processo locale
come servizio remoto non autenticato e non riprovare automaticamente un invio
dall'esito incerto. La distribuzione di un nuovo endpoint del modello online è deliberatamente
un'attività dell'operatore, non un effetto collaterale nascosto nell'individuazione del modello.

## Convalida ed esercitazione

```powershell
python -m pytest tests\test_providers.py -q
```

I test utilizzano tipi di modello SDK aggiornati e mock per operazioni cloud/a pagamento.
Non verificano la generazione live di Foundry, la creazione di agenti, l'invio Azure ML,
l'accesso al modello o la distribuzione. Verificali con credenziali e
risorse predisposte; il comportamento simulato non dimostra le autorizzazioni effettive o la
disponibilità del modello.

Scegli un'integrazione e traccia i confini relativi a identità, consenso, conservazione dei dati e
costi. Verifica un errore del provider e un'operazione negata prima di eseguire
l'esercitazione live. Conserva gli ID dei job restituiti, così che un operatore possa ispezionare o
annullare il lavoro senza inviarlo di nuovo.

## Verifica e riepilogo

Se `submit_pipeline` restituisce un ID job, l'addestramento è terminato? No. L'ID
conferma l'invio, non il completamento; controlla separatamente lo stato del job. L'
host deve approvare l'effetto collaterale e le credenziali cloud restano separate dall'
autorizzazione MCP.

## Riferimenti

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Chiamata di funzioni Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Supporto Azure OpenAI SDK](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Prossimamente

**Precedente:** [Caso di studio del Modulo 09](../../09-CaseStudy/README.md) ·
**Successivo:** [contenuti multimodali](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->