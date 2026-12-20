# Esempio Python: agente ospitato con Foundry Toolbox

**Facoltativo – richiede il cloud.** Questo esempio fa parte della
[lezione 5.18](../README.md), che non rientra nel percorso gratuito per principianti.

> [!WARNING]
> **Richiede risorse Azure (a pagamento).** È necessario un abbonamento Azure e un
> progetto Microsoft Foundry con un toolbox e un modello distribuito. Queste
> risorse possono comportare costi finché esistono. Segui
> [la procedura di pulizia](#clean-up) al termine.

<!-- Separate callouts. -->

> Questa lezione si basa sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Avvertenza sull'endpoint ospitato:** Questo obiettivo si applica al codice locale del corso
e agli strumenti, non all'endpoint Foundry Toolbox ospitato. Questo esempio non
certifica quale revisione MCP è supportata dall'endpoint. Leggi l'avvertenza nella
[lezione 5.18](../README.md) prima di fare affidamento su qualsiasi `2026-07-28` comportamento e
tieni traccia dei progressi in [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Contenuto di questa sezione

| File | Scopo |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Agente ospitato su `http://localhost:8088`. Ottiene gli strumenti da un toolbox con `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Invia una domanda all'agente e ti chiede conferma prima di eseguire qualsiasi strumento che richieda approvazione. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Il controllo dell'approvazione: usa solo la libreria standard, quindi è facile da testare. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Test offline del controllo dell'approvazione. Non serve Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Modello per le impostazioni. Copialo in `.env`; non eseguire mai il commit di `.env`. |

## Prerequisiti

- Python 3.13 o versioni successive.
- Un abbonamento Azure, un progetto Foundry, un modello di chat distribuito e un
  toolbox. Per la demo di approvazione, contrassegna uno strumento del toolbox
  `require_approval=always`. Vedi
  [Ottieni l'endpoint del toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- L' [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  connessa con `az login`, con accesso al progetto.

## Configurazione

Esegui questi comandi da questa `python` cartella:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Modifica `.env` e imposta:

- `FOUNDRY_PROJECT_ENDPOINT`: l'endpoint del progetto,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: il nome della distribuzione del modello.
- `TOOLBOX_NAME`: il nome del toolbox. L'agente segue la versione predefinita del toolbox
  versione.
- Facoltativo `TOOLBOX_ENDPOINT`: impostalo su un endpoint con versione
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) per fissarne una
  versione. Ha la precedenza su `TOOLBOX_NAME`.

## Esegui i test offline

Questi test verificano le regole di approvazione senza Azure:

```bash
python -m pytest -q
```

## Esegui l'agente e il client

1. Avvia l'agente ospitato in un terminale:

   ```bash
   python main.py
   ```

2. In un secondo terminale (con lo stesso ambiente virtuale attivo), poni una
   domanda che richieda l'uso dello strumento di approvazione:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Quando l'agente vuole usare uno strumento che richiede approvazione, il client mostra il
   nome e gli argomenti e chiede `Approve this MCP tool call? (y/N):`. Digita `n`
   (oppure premi Invio) e conferma che lo strumento non venga eseguito. Esegui di nuovo il client
   e digita `y` per consentirne l'esecuzione.

Se reindirizzi l'input al client o lo esegui senza un terminale, rifiuta ogni
richiesta di approvazione senza chiedere. Il client non invia `"store": false`,
perché l'host deve disporre di uno stato memorizzato per associare la tua risposta alla richiesta. Vedi
[L'approvazione è compito del tuo codice](../README.md#approval-is-your-codes-job).

## Pulizia

1. Arresta l'agente con Ctrl+C, elimina `.env`, e
   disattiva ed elimina `.venv` se non ne hai bisogno.
2. Elimina il toolbox e tutte le altre risorse che hai creato. Segui
   [la procedura di pulizia al termine.](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->