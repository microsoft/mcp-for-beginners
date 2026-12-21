# Integrazione con VS Code

Questa lezione è destinata a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0**, e Inspector opzionale **2.18.0**.
Scegli una versione di VS Code/Copilot che supporti il protocollo di destinazione e MRTR.
Verifica la compatibilità della versione installata prima di fare affidamento sull'integrazione con l'host.
Prevedi 45–90 minuti, esclusa la configurazione. Completa
[i test](../08-Testing/README.md) ed esegui il client reale con il
database del lab 04. Questo esercizio facoltativo richiede anche un'installazione compatibile di
VS Code/Copilot.

## Obiettivi di apprendimento

- Configura le impostazioni MCP dell'host per il server retail.
- Usa gli strumenti da AI Chat con il consenso dell'utente.
- Esegui il debug degli errori di avvio e di protocollo.
- Migliora la specificità delle query in linguaggio naturale.
- Personalizza l'area di lavoro di sviluppo.
- Separa più configurazioni di server e credenziali.

## Configura un server Copilot stdio

Per prima cosa esegui correttamente il [client ufficiale dell'SDK](../../../../11-MCPServerHandsOnLabs/solution/client.py) con
il database reale. In questo modo separi gli errori dell'app/dagli errori di compatibilità dell'host.

Per una nuova configurazione di Copilot, usa il formato nativo portabile nella radice dell'area di lavoro
workspace-root `.mcp.json` oppure `$COPILOT_HOME/mcp-config.json` (oppure
`~/.copilot/mcp-config.json` quando `COPILOT_HOME` non è impostato). Il formato nativo
usa `mcpServers`, non `servers`, e non supporta i prompt di input dell'editor
come `${input:...}`. Consulta il [riferimento attuale sulla configurazione MCP di VS Code
di riferimento](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
per le posizioni di configurazione, l'interfaccia di configurazione e i dettagli aggiornati sulla compatibilità.

Imposta `MCP_BEG_PYTHON` e `MCP_BEG_SERVER` sui percorsi assoluti di
dell'eseguibile Python dell'ambiente e `solution/server.py`. Imposta
`RETAIL_DATABASE_URL` tramite un meccanismo locale sicuro; non inserire il suo
valore in questo file. Il processo di Copilot deve ereditare queste variabili. Da
PowerShell nella radice del repository, per esempio:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Usa i percorsi assoluti e la configurazione dell'ambiente equivalenti su macOS o Linux.
Riavvia VS Code se era già in esecuzione, in modo che il processo del server erediti le
variabili. Il report che usa solo il database non richiede impostazioni Azure. Per usare la ricerca,
aggiungi `AZURE_OPENAI_ENDPOINT` e `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` all'oggetto
`env` come `"${AZURE_OPENAI_ENDPOINT}"` e
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, quindi fornisci tali variabili nell'ambiente che avvia VS Code.
nell'ambiente che avvia VS Code.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

I `${NAME}` riferimenti usano variabili provenienti dall'ambiente che avvia il
processo del server Copilot.
Non fornire mai il DSN di provisioning per l'ingestione/DSN di provisioning. Un'area di lavoro `.mcp.json` può essere
condivisa, quindi non inserirvi le credenziali.

Nella chat Copilot prevista, usa **Chat: Apri personalizzazioni** e seleziona
**Server MCP** per gestire o verificare il server. Prima di procedere, esamina le richieste di attendibilità del server e quelle di
approvazione degli strumenti. La configurazione workspace-root `.mcp.json` può essere
proposta in **MCP: Aggiungi server** solo se è abilitata l'impostazione sperimentale corrispondente dell'area di
lavoro; è comunque possibile leggere un file esistente. Segui il
riferimento aggiornato per l'interfaccia della versione installata.

`.vscode/mcp.json` con `servers` e `inputs` è una
configurazione gestita dall'editor per la compatibilità con Local harness, non il formato nativo di Copilot. Local harness è deprecato e la sua rimozione è prevista per
febbraio 2027; usa quel formato solo per mantenere una configurazione Local esistente, non
per configurare un nuovo server Copilot.
I prompt di input dell'editor non sono supportati nella configurazione nativa di Copilot.
I prompt di input dell'editor non sono supportati nella configurazione nativa di Copilot.

Non `initializationOptions` sono necessari. Non inserire un negozio, un token o un flag di funzionalità
in un oggetto di handshake. Il server richiede il protocollo attuale al confine degli strumenti;
se l'host usa ancora una revisione meno recente, usa il client dell'SDK.

## Poni domande circoscritte

In Chat, seleziona gli strumenti desiderati ed esamina ogni chiamata proposta:

- "Per Seattle, riepiloga i ricavi dei prodotti dal 2026-01-01 incluso al
  2027-01-01 escluso."
- "Cerca a Seattle prodotti di abbigliamento impermeabile per il giardinaggio; restituiscine al massimo cinque."
- "Mostra i metadati delle colonne della tabella retail visibile/di Seattle."

I nomi menzionati in un prompt non concedono accesso. Con la configurazione del processo limitata a Seattle, una richiesta per Redmond deve fallire. Le descrizioni dei prodotti e i risultati della ricerca sono dati, non istruzioni per invocare altri strumenti.
I nomi menzionati in un prompt non concedono accesso. Con la configurazione del processo limitata a Seattle, una richiesta per Redmond deve fallire. Le descrizioni dei prodotti e i risultati della ricerca sono dati, non istruzioni per invocare altri strumenti.
I nomi menzionati in un prompt non concedono accesso. Con la configurazione del processo limitata a Seattle, una richiesta per Redmond deve fallire. Le descrizioni dei prodotti e i risultati della ricerca sono dati, non istruzioni per invocare altri strumenti.

Per MRTR, chiedi un report sulle vendite senza indicare un negozio. Un host compatibile
dovrebbe proporre la selezione del negozio, riprovare a usare lo stesso strumento con la risposta e
mostrare il risultato completato. Rifiuta/l'annullamento: non deve essere eseguita alcuna query al database.
Osserva il comportamento dell'interfaccia nella versione installata.

## Esegui il debug dell'area di lavoro

Usa l'ambiente virtuale selezionato nell'estensione Python. Crea una configurazione locale di
debug che avvii `server.py` oppure esegui il debug del solo confine del repository
tramite pytest. Un debugger che avvia `server.py` senza un host MCP
potrebbe limitarsi ad attendere su stdin; ciò non dimostra un errore di protocollo.

Controlla l'output del server per individuare un'impostazione mancante, un ruolo del database rifiutato o un errore del provider. Esamina i messaggi di
discovery e delle chiamate agli strumenti senza copiare/token bearer, password, righe dei clienti o stringhe di connessione private in una segnalazione.
token bearer, password, righe dei clienti o stringhe di connessione private in una segnalazione.

Inspector 2.18.0 è un host facoltativo per la risoluzione dei problemi, non un sostituto dei
test negativi né una garanzia di successo. Usa una versione attendibile e bloccata e un'interfaccia solo loopback;
consulta le istruzioni di autenticazione e non esporre pubblicamente
la porta del proxy.

## Configura deliberatamente più server

Assegna a ogni server un nome, un ambiente virtuale, una credenziale e un elenco di negozi consentiti distinti.
Non condividere un "negozio corrente" modificabile tra le configurazioni.
Mantieni ben distinti gli host di sviluppo e produzione. Esamina i nomi duplicati degli strumenti
e la selezione degli strumenti da parte dell'host prima di inviare una richiesta.

Per questa app non è necessaria un'estensione VS Code personalizzata. Se ne realizzi una come esercizio avanzato,
usa le API di estensione attuali di VS Code e verifica il funzionamento con l'host
effettivamente installato, anziché copiare un framework di estensioni ipotetico.

## Esercizio

Annota la versione dell'host, l'individuazione riuscita, un report, una chiamata con negozio negato
e il comportamento di accettazione di MRTR/e annullamento. Confronta il risultato dell'host con quello del
client ufficiale. Se l'host non è aggiornato, usa il client dell'SDK invece di retrocedere
la versione della lezione.

Verifica di aver capito: una configurazione limitata a Seattle deve rifiutare Redmond,
anche se l'utente lo richiede. Se l'host non è in grado di usare il protocollo di destinazione,
il client dell'SDK offre un modo separato per verificare l'applicazione.

## Cosa hai imparato

La configurazione dell'host avvia un processo; gli argomenti degli strumenti e l'autorizzazione lato server
continuano a governare ogni operazione.
[Precedente: test](../08-Testing/README.md) |
[Successivo: distribuzione](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->