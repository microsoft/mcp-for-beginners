# Chiamare direttamente un modello

Questa lezione è rivolta a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usare Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, e
`azure-identity` **1.27.1**, fissato in [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Livello 5 · Avanzato · Durata stimata: 60–120 minuti**, esclusi configurazione, download,
e provisioning del cloud. Completare [il Modulo 09](../../09-CaseStudy/README.md)
e preparare l' [ambiente di test locale](../README.md#run-and-validate).
Un provider di modelli fornisce il servizio che genera le risposte del modello.
Qui si usa l'interfaccia Responses API del provider per richiedere la generazione.

## Obiettivi di apprendimento

- Selezionare i parametri di generazione per estrazione, spiegazione e brainstorming.
- Limitare la dimensione dell'input, dell'output, la latenza e i costi.
- Integrare direttamente un provider invece di usare MCP Sampling, ormai deprecato.
- Distinguere gli obiettivi di riproducibilità dalle garanzie che un servizio di modelli non offre.
- Tenere l'approvazione umana e le credenziali del provider al di fuori dell'input non attendibile del modello.

## Architettura

Il [server di generazione](../../../../05-AdvancedTopics/samples/generation_server.py) espone uno `generate`
strumento tramite l'SDK ufficiale MCP. Chiama una distribuzione di modelli Microsoft Foundry
configurata tramite la Responses API compatibile con OpenAI. MCP trasporta
la richiesta e il risultato dello strumento; non sceglie né esegue il modello.

| Attività | Impegno di ragionamento | Numero massimo di token in output |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Queste sono preimpostazioni dell'applicazione, non campi MCP né parametri del modello
supportati universalmente. Questo esempio usa l'impegno di ragionamento GPT-5 tramite Responses API;
selezionare una distribuzione che supporti entrambi. Un impegno maggiore può aumentare la latenza e
l'uso di token di `max_output_tokens` ragionamento. Il limite
include i token di ragionamento e l'output visibile, quindi una risposta può essere incompleta se il budget è troppo basso.
I parametri non supportati devono generare un errore esplicito; non riprovare silenziosamente con un altro
modello né rimuovere i controlli.

L'impegno di ragionamento controlla quanto il modello ragiona; non è un
controllo della casualità e **non garantisce un output deterministico**. Le modifiche alla versione del provider,
all'infrastruttura e alle operazioni non deterministiche possono modificare le risposte.
Fissare la versione della distribuzione, se supportato, registrare gli input di valutazione e gli identificatori del provider,
e confrontare le metriche di qualità anziché promettere una
riproduzione identica byte per byte.

## Eseguire con la propria distribuzione

Invocare il modello configurato può comportare costi; usare una distribuzione autorizzata
e un budget.

Da `05-AdvancedTopics`, installare le dipendenze fissate, accedere con
`az login`e impostare l'endpoint e il **nome effettivo della distribuzione**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

L'endpoint deve usare HTTPS e terminare con `/openai/v1/`. `DefaultAzureCredential`
ottiene un token per il servizio Foundry; non si inseriscono chiavi API o token di accesso utente
nell'argomento di uno strumento. Concedere solo il ruolo necessario per invocare i modelli.
Eseguire questo processo stdio da un host MCP oppure configurare l'host affinché lo avvii.
Non inviare prompt in testo libero contenenti credenziali o dati personali.

Il server convalida la lunghezza dell'input e l'enumerazione delle attività, inoltra una distribuzione esplicita
e una preimpostazione con limiti, e rifiuta risposte del provider incomplete o
vuote. Gli errori del provider diventano errori dello strumento MCP, anziché risposte
inventate. Esaminare i criteri di gestione degli errori e dei nuovi tentativi prima di aggiungere tentativi automatici a
un'operazione a pagamento.

## Eseguire test senza accesso al cloud

```powershell
python -m pytest tests\test_providers.py -q
```

I test iniettano un provider simulato e verificano i parametri effettivi della richiesta SDK,
la gestione delle risposte incomplete e la propagazione degli errori. Non verificano la generazione
reale di Foundry, che richiede una distribuzione configurata e credenziali.
I test simulati non accertano la disponibilità nelle diverse aree geografiche, il supporto dei modelli né
l'autorizzazione effettiva.

## Controllo umano

Le impostazioni di generazione non costituiscono consenso e una chiamata al modello non è gratuita. Mantenere separati tre
aspetti:

| Aspetto | Dove viene trattato |
| --- | --- |
| **Costi**: limitare token, latenza, concorrenza e spesa presso il provider | [Scalabilità: limiti di costo del provider](../mcp-scaling/README.md) e le preimpostazioni qui sopra |
| **Consenso**: approvare prima che uno strumento invii messaggi, spenda denaro o modifichi dati | [Pratiche di sicurezza: valutare una richiesta dello strumento](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Input mancante**: il server necessita di un valore non sensibile fornito dall'utente | [richieste 3.18 con più round trip](../../03-GettingStarted/18-multi-round-trip/README.md) |

Usare 3.18 solo per raccogliere gli input mancanti. Il server restituisce
`resultType: "input_required"` con una richiesta di acquisizione, e il client
ripete la chiamata originale con la risposta dell'utente. Tale risposta è un input, non un'
approvazione a spendere denaro, e non è MCP Sampling: in questa lezione si chiama direttamente il
provider del modello.
Usare stderr o OpenTelemetry per i log operativi; se si gestisce la registrazione
a livello di protocollo, rispettare il valore
`io.modelcontextprotocol/logLevel` per la singola richiesta del chiamante e non emettere log di protocollo in sua assenza.

## Esercizio

Aggiungere una preimpostazione testata per la sintesi, con un budget di output inferiore. Valutarla
sugli stessi input di `explain`, misurare la latenza e la qualità delle risposte, e
registrare la versione della distribuzione. Spiegare perché modificare l'impegno di ragionamento non garantisce
la correttezza né il determinismo.

## Nota sulle funzionalità legacy

MCP Sampling è deprecato in `2026-07-28`; le nuove implementazioni dovrebbero chiamare
direttamente le API del provider. Durante la manutenzione della compatibilità, le richieste di sampling
usano MRTR invece di chiamate `sampling/createMessage` non richieste. Non aggiungere una funzionalità di
sampling all'esempio.

## Verifica e riepilogo

Impostare l'impegno di ragionamento su `none` garantisce la stessa risposta ogni volta?
No. La distribuzione e il provider possono comunque produrre variazioni. MCP trasporta la
richiesta dello strumento; il provider configurato esegue la generazione e deve applicare i propri
controlli di accesso e dei costi.

## Riferimenti

- [Funzionalità deprecate](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Endpoint Foundry compatibile con OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Prossimi passi

**Precedente:** [instradamento](../mcp-routing/README.md) ·
**Successivo:** [scalabilità](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->