# Soluzione di database e recupero per il commercio al dettaglio

Questa lezione ha come obiettivo [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa **CPython 3.13.17**, **mcp 2.3.0**, e opzionalmente **Inspector 2.18.0**.
Questa è l'app eseguibile condivisa per
[tutti i 13 laboratori del modulo 11](../README.md). Inizia con l'
[introduzione](../00-Introduction/README.md), quindi usa questa guida per la configurazione.
I laboratori durano 45–90 minuti ciascuno, esclusi configurazione, download e provisioning.

## Cosa realizzerai

L'app espone strumenti di sola lettura per lo stato, lo schema, il riepilogo delle vendite e la ricerca semantica/ibrida,
e i consigli. Il server usa il `MCPServer` router.
I client eseguono esplicitamente la scoperta con `mode="2026-07-28"`. Se non viene selezionato un negozio,
viene usata una richiesta con più round trip (MRTR): il server richiede un input e il client
ripete la richiesta con la risposta. I test esaminano i risultati completati e quelli che richiedono input
sul flusso stdio effettivo.

In produzione si usa PostgreSQL/pgvector e Azure OpenAI in Microsoft Foundry.
I test sostituiscono solo questi confini esterni tramite injection nel costruttore.
Non esiste un interruttore per i mock in produzione, un fallback vettoriale fittizio o uno strumento SQL arbitrario,
né un listener HTTP non autenticato.

## Esegui senza servizi esterni

Dalla radice del repository in PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Verifica che Python riporti `3.13.17`. Su macOS/e Linux, sostituisci con
`.venv/bin/python` e con la sintassi corrispondente della shell.

I requisiti di test includono quelli di runtime. Tutte le versioni dirette di runtime
sono bloccate in [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). I requisiti di test
installano anche un parser PostgreSQL per i controlli di sintassi SQL. Non servono un accesso cloud, un database, un daemon Docker, un servizio a pagamento o un host desktop.
Un

DSN `TEST_DATABASE_URL` assente
produce un singolo skip esplicito per il database live. Un'esecuzione offline riuscita non presenta test falliti; lo skip non verifica RLS.
I fake offline sono codice esclusivo dei test in `tests/fakes.py` e
`tests/stdio_server.py`; non avviarli come server di produzione.

## Configura l'app reale

Esamina [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Copialo localmente se ti è utile, ma tieni presente che
Python non carica `.env` automaticamente. Fornisci i valori tramite la shell
o l'host. Non eseguire mai il commit di stringhe di connessione o token con valori reali.

| Impostazione | Significato |
| --- | --- |
| `DATABASE_URL` | DSN PostgreSQL asyncpg con accesso limitato e protetto da password; non un accesso di provisioning/superuser |
| `ALLOWED_STORES` | ID dei negozi separati da virgole, selezionati dall'operatore locale attendibile, ad esempio `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Opzionale fino alla ricerca/ingestione: endpoint di risorsa HTTPS senza percorso del progetto |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Nome della distribuzione di embedding effettivamente compatibile |
| `EMBEDDING_DIMENSIONS` | `1536`, corrispondente allo schema e all'adapter |
| `INGEST_DATABASE_URL` | DSN di ingestion riservato agli operatori; mai fornito a un host MCP |
| `TEST_DATABASE_URL` | Database usa e getta con dati seed, attivabile esplicitamente, usando l'accesso runtime limitato |

Si tratta di un **confine di fiducia stdio locale**. Non accettare `ALLOWED_STORES` da
chiamanti degli strumenti, metadati del client o intestazioni HTTP non verificate. Per un servizio remoto/multiutente
completa [la progettazione aggiuntiva dell'autorizzazione](../02-Security/README.md)
prima di esporre un listener.

## Effettua il provisioning di PostgreSQL

Usa un nuovo database dedicato e usa e getta, con pgvector disponibile e una configurazione di
password/TLS/rete appropriata. In qualità di operatore del provisioning, applica
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) una volta, quindi [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Segui [il laboratorio sul database](../04-Database/README.md) per le procedure relative al ruolo e alla/password.

Lo schema crea un ruolo di sola SELECT `mcp_reader` e impone RLS su tutte le tabelle dei tenant. Fornisci all'app un accesso separato non proprietario che eredita questo ruolo. Non
concedergli mai superuser,
, autorizzazioni di scrittura o la creazione arbitraria di schemi. `BYPASSRLS`All'avvio vengono rifiutati i ruoli con evidenti possibilità di bypass; i grant del database
e la proprietà richiedono comunque una/revisione dell'operatore e una verifica live.
I dati seed sono sintetici e hanno totali noti: il ricavo dei giacconi antipioggia a Seattle è

per due unità; quello dei guanti da giardinaggio a Redmond è
`"160.00"` per tre. `"36.00"` Lo script seed non inventa embedding.
Esegui con dipendenze reali

## Con

e `DATABASE_URL` forniti, esegui: `ALLOWED_STORES=seattle` Inserisci il DSN runtime completo al prompt mascherato, ad esempio

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

usando la tua effettiva
`postgresql://zava_app:<password>@<host>:5432/zava_lab` password e host. Codifica in percentuale i caratteri riservati nella password, come
richiesto dagli URI di connessione PostgreSQL. Non incollare credenziali in un file tracciato
o in una segnalazione.
La variabile d'ambiente risultante è leggibile da questo processo e dai suoi
processi figli; usa un terminale attendibile e cancellala al termine con
Il client usa Python di questo ambiente per avviare
`Remove-Item Env:DATABASE_URL`.

, esegue esplicitamente la `server.py`scoperta e richiede il report delle vendite di Seattle. Il comando host per il
server stesso è
usando questo ambiente virtuale. `python server.py` Attende input MCP su stdio; non è un URL del browser.
Solo la ricerca e l'ingestion richiedono la configurazione di Foundry. Usa

il laboratorio di ricerca
[per concedere alla](../07-Semantic-Search/README.md) identità del provider separato l'accesso, generare vettori reali con
, e confrontare i risultati `python ingest.py`semantici
ibridi/e di raccomandazione. Una modifica del modello richiede una/nuova ingestion invece di mescolare spazi vettoriali.
Verifica l'isolamento PostgreSQL reale

## Imposta

sull'accesso runtime limitato per il database dedicato già popolato con dati seed. Poi esegui da `TEST_DATABASE_URL` Per prima cosa imposta
usando il prompt mascherato sopra. Il test live necessita dell' `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

autorizzazione ad accedere a entrambi i negozi con dati seed, quindi usa l'accesso al database limitato `DATABASE_URL` del laboratorio 04, non un accesso di provisioning. Cancella entrambe le variabili d'ambiente quando
hai terminato gli esercizi live.
Il test non effettua il provisioning né
elimina database, crea ruoli o distribuisce alcunché.

Il test verifica il rifiuto effettivo imposto da RLS senza contesto, l'accesso a entrambi i negozi su una connessione riutilizzata,/operazioni simultanee, la pulizia del rollback e il rifiuto delle scritture. Senza il DSN,
pytest salta questi controlli; i mock non dimostrano il comportamento effettivo di RLS.
Cosa hai imparato
Un'app coerente può insegnare l'instradamento del protocollo, l'accesso sicuro al database, il recupero

## e i confini operativi senza duplicare frammenti incompleti.

Torna alla
mappa della lezione
o inizia l' [introduzione](../README.md) Ritorna all'
[introduzione](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->