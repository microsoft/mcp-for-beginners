# Ricerca nella documentazione e piani di studio con MCP

Usa l'SDK Python ufficiale di MCP per cercare nella documentazione e creare un piano di studio
settimana per settimana. Per impostazione predefinita, entrambi gli scenari da riga di comando si basano su un server MCP locale reale,
senza credenziali né accesso alla rete dopo l'installazione.
Gli stessi client supportano endpoint remoti Streamable HTTP.

Questa lezione è destinata alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questa soluzione supporta il [caso d'uso della documentazione](../../README.md), un
esercizio di livello intermedio, stimato in 45–90 minuti, esclusa la configurazione. Completa prima
l' [introduzione ai client](../../../../03-GettingStarted/02-client/README.md)
. Il client invia una richiesta di ricerca; il server locale fornisce un piccolo
insieme selezionato di riferimenti. La procedura dettagliata qui sotto si connette al server locale
tramite Streamable HTTP usando `--server`. Senza `--server` (oppure con
`--server demo`), il client avvia il server locale e comunica tramite
input e output standard (stdio) invece.

## Prerequisiti e installazione

Usa Python 3.10 o versioni successive. Questo esempio è stato verificato con Python 3.13.17 e
`mcp==2.3.0`. Da questa directory:

```shell
python -m venv .venv
```

Attiva l'ambiente:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Non sono necessari un modello Azure OpenAI, credenziali Azure o una distribuzione a pagamento.

## Avvia il server offline

Da questa directory, avvia la demo sull'interfaccia loopback in un terminale con l'ambiente attivato:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Lascialo in esecuzione durante gli esercizi e avvia i comandi client qui sotto in un
secondo terminale con l'ambiente attivato, nella stessa directory. Al termine, arresta il server con Ctrl+C.
L'interfaccia loopback accetta connessioni solo dalla tua macchina; questa demo
non prevede autenticazione e non è una distribuzione per ambienti di produzione.

## Scenario 1: cercare nella documentazione

Esegui una ricerca interattiva:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Inserisci `Azure Functions`, `Key Vault`, oppure `MCP`; inserisci `exit` oppure `quit` per interrompere.
Per eseguire una singola query riproducibile:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Il `demo_server.py` server espone lo strumento `microsoft_docs_search` tramite
`MCPServer`. Cerca in un piccolo insieme selezionato di riferimenti e contrassegna
ogni risposta `OFFLINE DEMO`; non finge di recuperare contenuti aggiornati da Learn.
Se l'argomento non trova corrispondenze, viene visualizzato il messaggio esplicito «Nessun riferimento locale corrispondente».
Per il comando a query singola, aspettati `MCP 2026-07-28: server discovery verified.`
e un risultato `OFFLINE DEMO` che contiene l'URL della panoramica di Azure Functions.

## Scenario 2: generare un piano di studio

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Ometti gli argomenti per inserire l'argomento e la durata in modo interattivo. La durata è
limitata a 1-12 settimane per contenere le richieste remote. Il client cerca
materiale fondamentale nella prima settimana, esercitazioni nelle settimane intermedie e una revisione del progetto/nella
settimana finale. Un piano di una settimana inizia con i fondamenti.

L'output include una sezione per ogni settimana e i contenuti della documentazione dello strumento,
compresi eventuali URL delle fonti. Si tratta di un piano deterministico basato sulla ricerca, **non**
di una risposta generata da un LLM né di un programma di certificazione verificato. I risultati possono sovrapporsi
tra le settimane; la demo offline include deliberatamente solo pochi riferimenti. Esamina
le fonti e adatta gli esercizi ai tuoi obiettivi di apprendimento.
Per il comando qui sopra, verifica la presenza di `# Study plan: Azure Functions` e di sezioni
`## Week 1` fino a `## Week 4`. Un valore di zero settimane viene rifiutato prima della connessione.

## Risoluzione dei problemi

- **`No module named mcp`:** Attiva l'ambiente virtuale e ripeti i
  comandi di installazione qui sopra usando lo stesso `python` eseguibile.
- **L'attivazione è bloccata in PowerShell:** Esegui direttamente l'interprete
  dell'ambiente virtuale con `-m pip` per l'installazione e per entrambi i comandi del server
  e del client indicati sopra, sostituendo `python` con `.\.venv\Scripts\python.exe`.
- **Nessun riferimento locale corrispondente:** Prova `Azure Functions`, `Key Vault`, oppure `MCP`.
  La demo offline non cerca argomenti arbitrari.
- **Individuazione remota non riuscita:** Verifica l'URL e la revisione supportata dal provider.
  Usa `--legacy-server` deliberatamente solo per un endpoint precedente; non
  dimostra il supporto del protocollo attuale.
- **Lo strumento di ricerca non è disponibile:** Verifica che il server selezionato esponga
  `microsoft_docs_search`; non tutti i server MCP forniscono questo strumento.
- **Timeout durante l'individuazione locale tramite stdio:** Su Windows con Python 3.13.14 e
  `mcp==2.3.0`, la demo predefinita è scaduta durante `server/discover` in un
  ambiente. L'impostazione di `$env:PYTHONUNBUFFERED = "1"` in PowerShell ha consentito ad alcune chiamate stdio di riuscire
  in quell'ambiente, ma non ha eliminato tutti i timeout. Se una chiamata continua a non riuscire, usa il
  server HTTP loopback [invece](#start-the-offline-server) . I risultati possono variare in base alla configurazione.
  Se una chiamata continua a non riuscire. I risultati possono variare in base alle altre configurazioni.

## Server remoti moderni

Seleziona il tuo endpoint moderno con `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Il [server offline](#start-the-offline-server) qui sopra è un esempio. Lascialo
associato all'interfaccia loopback; non dispone di autenticazione.

Il client usa esplicitamente **MCP 2026-07-28** . Trasmette `server/discover`,
convalida la `supportedVersions`del server, adotta il risultato, elenca gli strumenti e
poi richiama `microsoft_docs_search`. La modalità data dell'SDK può inizializzare l'individuazione
localmente, quindi è importante specificare esplicitamente `send_discover` quando si verifica un server.
Non c'è alcun handshake `initialize` moderno. L'SDK fornisce metadati per ogni richiesta
e intestazioni di routing HTTP, tra cui `Mcp-Method` e `Mcp-Name` per le chiamate agli strumenti.

Se l'individuazione viene rifiutata, il processo termina con un codice di uscita diverso da zero. Il client non
esegue mai il downgrade automatico. Il contenuto testuale non viene considerato JSON; i risultati costituiti solo da dati strutturati
vengono serializzati e gli errori degli strumenti, i risultati vuoti e i contenuti non testuali non supportati
generano errori espliciti anziché produrre un piano di studio apparentemente valido.

## Microsoft Learn: interoperabilità legacy esplicita

Il **3 dicembre 2026**, una richiesta reale dell'SDK a
`https://learn.microsoft.com/api/mcp` ha restituito
`Method 'server/discover' is not available.` La ricerca in tempo reale e un piano di due settimane
sono riusciti solo con l'interoperabilità legacy esplicita, negoziando **2025-06-18**.
. Questo non dimostra che il servizio esterno supporti MCP 2026-07-28.

Le [osservazioni sul protocollo del 5 dicembre](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
conservano l'errore di individuazione moderna e un catalogo separato dell'handshake legacy/degli strumenti
. Hanno nuovamente rilevato 2025-06-18, senza richiamare alcuno strumento. Queste acquisizioni datate
integrano, senza sostituirla, l'osservazione del 3 dicembre.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Si tratta di chiamate di rete di sola lettura. `--legacy-server` stampa su stderr la revisione effettivamente negoziata
e richiede un endpoint selezionato esplicitamente. Usalo solo quando
intendi provare un server esterno meno recente, non per certificare il supporto moderno.
Quando il provider effettua l'aggiornamento, rimuovi il flag e ripeti il controllo rigoroso dell'individuazione.
Per queste query di Learn non servono una chiave API né un account Azure.

## Convalida offline riproducibile

Dalla directory radice del repository, dopo aver installato i requisiti di questo esempio:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

I test avviano istanze reali di `MCPServer` , usano l' `Client`installato e
inseriscono esclusivamente l'output del provider della documentazione. I test HTTP esaminano le richieste effettivamente
inviate tramite loopback: individuazione, elenco degli strumenti,/chiamate, metadati di versione,
`Mcp-Method`, `Mcp-Name`e assenza di un handshake di inizializzazione o di un'intestazione di sessione.
Verificano anche i processi secondari della CLI, il comportamento predefinito di stdio, i contenuti settimanali,
i limiti di input e la propagazione degli errori. Non contattano servizi cloud.

I test offline non dimostrano che VS Code, i provider autenticati o le
distribuzioni cloud di terze parti supportino la revisione prevista.

## Scenario 3: documentazione nell'editor

Per la configurazione nativa di Copilot, consulta l' `mcpServers` esempio nella
[guida nell'editor](../scenario3/README.md). Il file di
[configurazione](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) usa il formato gestito dall'editor `servers`
solo per la compatibilità con gli harness Local esistenti; non usarlo come
configurazione `.mcp.json`nativa nella radice dell'area di lavoro. VS Code gestisce la compatibilità del proprio protocollo, quindi
la sola configurazione non conferma il supporto della revisione prevista.

## Fonti

- [SDK Python ufficiale, versione 2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Implementazione del client](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Implementazione dell'individuazione della sessione](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [Versionamento di MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Server MCP di Microsoft Learn](https://github.com/MicrosoftDocs/mcp)

## Prossimi passi

Torna al [caso di studio](../../README.md#check-your-understanding) per confrontare
le ricerche locali e remote, oppure prova il ramo facoltativo di [VS Code](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->