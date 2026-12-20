# Configurazione dell'ambiente

Questa lezione si basa sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0**, e Inspector opzionale **2.18.0**.
La [configurazione della soluzione](../solution/README.md) è il runbook di riferimento.
Dedica al laboratorio 45–90 minuti, esclusi i download e il provisioning del cloud.
Leggi prima [la sicurezza](../02-Security/README.md) e assicurati di avere Python, Git e un
editor a disposizione. Un database e Azure sono facoltativi per l'esercitazione offline.

## Obiettivi di apprendimento

- Installare e configurare gli strumenti di sviluppo.
- Effettuare il provisioning delle risorse Azure necessarie per gli esercizi facoltativi con il provider.
- Configurare PostgreSQL e i container facoltativi.
- Verificare la connettività prima di usare MCP.
- Risolvere i problemi di configurazione e le dipendenze mancanti.
- Comprendere la struttura dei file e il flusso di lavoro di sviluppo.

## Inizia offline

Installa la versione supportata di CPython da
[Download di Python](https://www.python.org/downloads/release/python-31317/).
Usa Git e un editor. Dalla radice del repository, in PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Verifica che l'interprete indichi `3.13.17`. La suite offline usa dipendenze esterne solo per i test, insieme all'SDK MCP effettivo. Non richiede credenziali del database o del
database o/cloud
. In assenza di
`TEST_DATABASE_URL`; non equivale a un test RLS superato.

Su macOS/e Linux, usa gli stessi comandi con `.venv/bin/python` al posto dell'eseguibile
di Windows e la sintassi delle directory/del tuo ambiente shell.
Non disabilitare la verifica dei certificati per risolvere un problema di download di un pacchetto.

## Configura un database reale

Usa un **database PostgreSQL dedicato e temporaneo** con pgvector installato.
La disponibilità delle versioni di PostgreSQL e pgvector varia a seconda del provider e dell'
installazione. Usa il
[laboratorio sul database](../04-Database/README.md) per creare lo schema, inserirvi i dati iniziali e
creare un utente di accesso con privilegi limitati. Transport Layer Security (TLS) protegge il traffico di rete
tra l'app e un servizio database.

Copia `.env.example` in `.env` come riferimento per la tua configurazione. Python
non carica automaticamente questo file. Fornisci i valori tramite la shell o il
meccanismo per i segreti/del tuo host. `.env` viene ignorato da Git ed escluso dal contesto di build
del container. Una variabile d'ambiente è un valore denominato fornito
a un processo; un data source name (DSN) è una stringa di connessione che identifica il
database e l'utente di accesso.

Imposta `DATABASE_URL` sul DSN dell'utente runtime con privilegi limitati e imposta
`ALLOWED_STORES=seattle` nella configurazione attendibile del processo. Non inserire le password
nella cronologia dei comandi o in un file tracciato. In VS Code, usa la configurazione basata su prompt nel
laboratorio [09](../09-VS-Code/README.md).

## Aggiungi Microsoft Foundry solo quando serve

Lo schema/delle vendite/e gli strumenti di integrità non richiedono una distribuzione di embedding. La ricerca e
l'ingestione sì. Segui il processo di provisioning approvato dalla tua organizzazione:

1. Seleziona la sottoscrizione Azure, l'area, il gruppo di risorse e il budget previsti.
1. Effettua il provisioning di una risorsa Azure OpenAI in Microsoft Foundry e distribuisci un
   modello di embedding che supporti le 1536 dimensioni richieste dall'esempio.
1. Concedi all'identità runtime/di ingestione i privilegi minimi necessari, ad esempio
   `Cognitive Services OpenAI User`, limitati a quella risorsa.
1. Imposta `AZURE_OPENAI_ENDPOINT` sull'endpoint della risorsa e
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` su **il nome della tua distribuzione**.
1. Accedi localmente con l'identità approvata di Azure CLI oppure usa l'identità gestita in un ambiente Azure approvato.
   Usa l'identità gestita in un ambiente Azure approvato.

L'endpoint della risorsa non è un URL di progetto Foundry. Non dedurre da un esempio il nome, la disponibilità, i limiti di token o il costo di una
distribuzione di un modello.
Segui [la guida aggiornata sugli embedding](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Il provisioning del cloud e le chiamate a pagamento sono esercizi facoltativi, non fanno parte
del comando di test predefinito.

## Flusso di lavoro facoltativo con container

Usa [il Dockerfile fornito](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) come esercizio di packaging stdio locale. Leggi
i vincoli di distribuzione [prima di eseguirlo. Non è necessario installare Docker, abilitare la virtualizzazione o distribuire](../10-Deployment/README.md)
un'infrastruttura cloud
per seguire il percorso offline.

## Risolvi i problemi un livello alla volta

| Sintomo | Verifica |
| --- | --- |
| Errore di importazione dell'SDK | Conferma l'interprete selezionato e `mcp==2.3.0` in quell'ambiente. |
| Variabile d'ambiente mancante | Fornisci valori attendibili per `DATABASE_URL` e `ALLOWED_STORES`; non aggiungere valori predefiniti permissivi. |
| Problemi di accesso al database | Verifica separatamente la password, TLS, il percorso di rete, l'appartenenza ai ruoli, lo schema e l'installazione di pgvector. |
| Report vuoto | Verifica i dati sintetici iniziali, le date e il negozio autorizzato. Non disabilitare RLS. |
| Errore 401 del provider/403 | Controlla separatamente l'audience del token del provider e il ruolo dell'identità limitato alla risorsa. |
| Errore 404 del provider | Controlla l'endpoint della risorsa e il nome effettivo della distribuzione. |
| Errore di dimensione del vettore | Fai corrispondere schema, vettori di ingestione, vettori di query e configurazione della distribuzione. Ripeti l'ingestione dopo una modifica del modello. |
| L'host usa un protocollo obsoleto | Aggiorna l'host o usa il client ufficiale; non ripristinare un handshake in questo esempio. |

## Esercitazione

Esegui il percorso offline in un nuovo ambiente virtuale. Registra l'interprete,
la versione dell'SDK, l'esito del comando e gli elementi esplicitamente ignorati. Poi decidi se
effettuare il provisioning di servizi esterni; tieni separati questi risultati dalle prove offline.

Verifica il risultato: pytest dovrebbe terminare senza errori. In assenza di
`TEST_DATABASE_URL`, il test del database live viene ignorato; tale salto non dimostra
che l'isolamento di PostgreSQL funzioni.

## Cosa hai imparato

Una configurazione utile inizia con un controllo locale riproducibile, non con una distribuzione cloud.
[Precedente: sicurezza](../02-Security/README.md) |
[Successivo: progettazione del database](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->