# Usare i server MCP nell’app GitHub Copilot

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Precedente:** [panoramica del modulo 12](../README.md)

**Livello:** Intermedio. **Durata:** 45–90 minuti, esclusi installazione,
download delle dipendenze e provisioning cloud.

Connetti un server di documentazione e una calcolatrice locale all’
[app GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
L’app è l’ **host**: e il suo client MCP si connette a ciascun server e rende selezionati gli
strumenti disponibili all’agente. Uno **strumento** è un’operazione offerta da un server, come
l’addizione di due numeri. Un prompt da solo non dimostra che uno strumento sia stato eseguito; esamina la
chiamata dello strumento e il relativo risultato.

Gli esercizi usano due modalità di comunicazione, dette **trasporti**. HTTP si connette
a un endpoint di rete, o URL. Con **stdio**, l’app avvia un processo
server locale e scambia messaggi tramite input e output standard.

## Obiettivi di apprendimento

- Individuare e gestire i server MCP nell’app.
- Connettere un server di documentazione ospitato e controllarne i risultati degli strumenti.
- Registrare un server stdio locale con un eseguibile e argomenti.
- Distinguere le impostazioni di trasporto, l’autenticazione e la compatibilità del protocollo.

## Prima di iniziare

È necessario disporre dell’ [app GitHub Copilot](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
di un account connesso autorizzato a usarla e del permesso di aggiungere server MCP.
L’esercizio Microsoft Learn richiede l’accesso a Internet. L’esercizio della calcolatrice
richiede una sessione locale, un clone di questo repository e CPython 3.13.17.
Non sono necessarie risorse cloud né chiavi API.

Per l’esercizio locale, crea un ambiente virtuale e installa le
[dipendenze dell’esempio della calcolatrice](../../03-GettingStarted/samples/python/README.md).
È possibile che l’app non erediti l’ambiente attivato o la directory di lavoro
del terminale, quindi annota i percorsi assoluti dell’eseguibile Python e di
`mcp_calculator_server.py`.

I passaggi seguono le [istruzioni per la personalizzazione dell’app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Le schermate mostrano un layout precedente. Qui non sono stati verificati l’interfaccia attuale dell’app né il suo collegamento
a questi server, quindi le etichette e le richieste potrebbero essere diverse.
Se le policy dell’organizzazione ti impediscono di procedere, rivolgiti all’amministratore.

## Passaggio 1: trova i controlli MCP

1. Nella barra laterale dell’app, seleziona **Personalizza**, quindi **MCP**.
2. Esplora i server disponibili oppure scegli l’opzione per aggiungere un server personalizzato.
3. Per gestire un server già installato, apri **Installati**.

Secondo le istruzioni ufficiali, anche i server MCP configurati tramite repository e CLI sono disponibili nell’app.
Prima di modificare la configurazione, controllane l’ambito:
un’installazione personale e un server definito nel repository non sono la
stessa impostazione. Non copiare le impostazioni di VS Code nell’app e non presumere che tutti i client
usino lo stesso schema di configurazione.

Prima dell’installazione, controlla l’editore, l’origine, gli accessi richiesti e il comando di avvio del server.
Un server locale esegue codice sul computer da cui viene avviato.
Abilita solo gli strumenti necessari per l’esercizio e controlla le relative autorizzazioni prima
di consentirne l’esecuzione. Non presumere che l’aggiunta di un server conceda accesso illimitato
o che ogni versione dell’app richieda un riavvio; controlla lo stato e le eventuali istruzioni
di ricaricamento.

## Passaggio 2: connetti Microsoft Learn

Il [server MCP di Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp)
cerca nella documentazione ufficiale e recupera articoli ed esempi di codice. Il suo
endpoint pubblicato usa Streamable HTTP e non richiede autenticazione.
Streamable HTTP può restituire una risposta come flusso di eventi. Server-Sent Events
((SSE)) è il formato usato per questo tipo di flusso; il trasporto SSE precedente è un’opzione
distinta.

1. In **Personalizza** > **MCP**, cerca Microsoft Learn. Se è nell’elenco, selezionalo
   e controlla le richieste di installazione. Se non è nell’elenco, aggiungi un server
   personalizzato usando questi valori:

   | Impostazione | Valore |
   | --- | --- |
   | Nome | `Microsoft Learn` |
   | Trasporto | HTTP (Streamable HTTP), non il trasporto SSE legacy |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Autenticazione | Nessuna; non aggiungere credenziali |

2. Conferma l’endpoint e completa l’installazione. In **Installati**, controlla
   lo stato della connessione e gli eventuali errori segnalati.
3. In una chat in cui il server è disponibile, invia:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Esamina la chiamata dello strumento, i suoi argomenti e i link alla documentazione restituiti.
   Una risposta del modello senza il risultato di uno strumento non dimostra che
   la connessione abbia funzionato. Se lo strumento non è disponibile, controlla lo stato del server,
   le restrizioni delle policy e gli errori, invece di considerare corretta la risposta.

L’endpoint ha restituito risultati usando la `2025-03-26` revisione legacy.
Il supporto per `2026-07-28` non è stato accertato; una ricerca riuscita
non permette di stabilire quale revisione abbia usato la tua app.

Aprire l’endpoint in un browser non è un test MCP. La documentazione di Learn
segnala che l’accesso tramite browser può restituire HTTP 405. Una connessione non riuscita non è nemmeno un
motivo per disabilitare la verifica TLS o aggiungere credenziali a questo endpoint pubblico.

## Passaggio 3: connetti il tuo server stdio

Usa l’ [esempio Python della calcolatrice](../../03-GettingStarted/samples/python/README.md).
Espone `add`, `subtract`, `multiply`e `divide`e non richiede chiavi API
né database.

1. In un terminale, spostati in `03-GettingStarted/samples/python` nel tuo clone,
   attiva l’ambiente virtuale descritto nel README dell’esempio ed esegui:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Gli stessi comandi funzionano su macOS e Linux dopo aver attivato l’ambiente.
   È previsto `1 passed`. Il test avvia la calcolatrice con l’opzione Python `-u` per
   l’output senza buffer. Verifica la calcolatrice tramite stdio, non la sua connessione
   all’app. Risolvi eventuali problemi con le dipendenze o i test prima di continuare.
2. In **Personalizza** > **MCP**, aggiungi un server personalizzato con le seguenti impostazioni.
   I nomi esatti dei campi dipendono dalla versione dell’app; nella schermata più vecchia qui sotto
   il trasporto stdio è denominato **Locale**.

   | Impostazione | Valore |
   | --- | --- |
   | Nome | `Calculator` |
   | Trasporto | stdio (Locale), non HTTP né SSE legacy |
   | Comando | Percorso assoluto dell’eseguibile Python del tuo ambiente virtuale |
   | Argomenti | `-u`, seguito dal percorso assoluto di `mcp_calculator_server.py`, come due argomenti |
   | Variabili di ambiente | Nessuna richiesta da questo esempio |

   Per esempio, su Windows il comando potrebbe essere
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   e l’argomento dello script potrebbe essere
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Sostituiscili entrambi con i tuoi percorsi effettivi. Se un percorso contiene spazi, tieni
   l’eseguibile separato dai suoi argomenti. Inserisci `-u` prima del percorso dello script
   e mantieni il percorso dello script come un unico argomento, seguendo le regole
   del modulo per l’inserimento degli argomenti. Questa configurazione imposta il processo server dell’app, separatamente dal test.

   ![Schermata di un vecchio modulo per server personalizzati, con trasporto Local, comando, argomenti e variabili di ambiente.](../../../../translated_images/it/config-stdio.7f605ca4d41a23a1.webp)

   I segnaposto relativi al server del file system presenti nella schermata non sono valori da usare per questo
   esercizio della calcolatrice. L’host avvia il processo stdio; non avviare un
   listener HTTP separato né inserire un URL. Sui sistemi diversi da Windows, seleziona l’eseguibile Python
   dell’ambiente virtuale per quel sistema operativo.

3. Salva la configurazione e controlla lo stato del server e gli strumenti esposti.
4. In una chat in cui il server è disponibile, invia:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Conferma che la `add` chiamata sia stata effettivamente eseguita con quegli argomenti e
   restituito `8`. Facoltativamente, ripeti con `divide`, usando `a=10` e `b=0`, per
   esaminare l’errore dello strumento invece di interpretarlo come un risultato valido.

Con stdio, stdout trasporta i messaggi MCP. Le diagnostiche del server vanno invece su stderr.
Un processo in attesa di input MCP in un terminale non dimostra né un errore né
il successo; usa un client MCP per verificare la scoperta, l’elenco e l’invocazione.

Qui non sono stati verificati il collegamento tra l’app e la calcolatrice né il modo in cui vengono presentati gli errori.
Il test autonomo non permette di stabilire quale revisione userà
l’app installata.

## Passaggio 4: configura l’autenticazione e le variabili di ambiente

Per un server HTTP che richiede l’autenticazione, segui le istruzioni del relativo provider.
Se il provider richiede OAuth, preferisci il flusso di accesso OAuth supportato dall’host,
un protocollo per concedere a un servizio un accesso limitato. Un ID client OAuth
identifica un client; non è un
token di accesso e inserirlo da solo non completa l’autorizzazione.

Se un provider richiede esplicitamente un’intestazione con una chiave API, inseriscila solo nella
configurazione del server prevista e verifica come l’host la memorizza. Non incollare
token nei prompt, nelle schermate, nel codice sorgente o in configurazioni condivise. Usa
HTTPS per gli endpoint remoti; mantieni qualsiasi listener HTTP di sviluppo associato
all’interfaccia loopback del computer che esegue il client.

![Schermata di un vecchio modulo per server HTTP, con URL, intestazioni e un campo facoltativo per l’ID client OAuth.](../../../../translated_images/it/config-http.b30537274d2c549a.webp)

Questo vecchio modulo illustra campi specifici del trasporto, non il supporto verificato
per il flusso OAuth di ogni provider. Qui non sono stati verificati la memorizzazione delle credenziali,
la registrazione OAuth, il rinnovo dei token e le connessioni autenticate.

Per stdio, fornisci le variabili di ambiente richieste al processo figlio
anziché inserirle negli argomenti del comando. Non presumere che vengano ereditate variabili
arbitrarie da una shell interattiva. La calcolatrice non richiede segreti.
Controlla le autorizzazioni del server anche quando non sono necessarie credenziali.

## Verifica separatamente la compatibilità del protocollo

La [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
è il riferimento di base, non un’affermazione generale su ogni host e servizio esterno.

- [Versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  ogni richiesta moderna include metadati del protocollo; non esiste un `initialize`
  handshake. I server implementano `server/discover`, che i client possono usare per
  rilevare le versioni e le funzionalità supportate.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  le richieste usano POST, intestazioni di versione e metodo e metadati corrispondenti nella richiesta.
  `tools/call` richiede inoltre `Mcp-Name`. Le sessioni di protocollo e il vecchio flusso SSE GET
  sono stati rimossi. La risposta a una richiesta può comunque essere un flusso SSE.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  un processo figlio locale comunica tramite stdin e stdout. Selezionare stdio
  non seleziona di per sé il protocollo moderno.

L’opzione di trasporto **SSE** legacy non equivale a una risposta SSE a una richiesta
Streamable HTTP. Usala solo quando ti connetti intenzionalmente a un servizio
legacy con un client compatibile. Registra qualsiasi connessione legacy come legacy,
non come prova di compatibilità moderna.

Il test autonomo della calcolatrice verifica la scoperta moderna e le chiamate; non
dimostra quale revisione abbia selezionato l’app. Per la tua connessione, annota la build dell’host,
la versione del server, il trasporto, la revisione del protocollo osservata, gli argomenti dello strumento
e il risultato o l’errore. Le versioni degli SDK e un indicatore di connessione verde non sono
prove a livello di protocollo.

## Risoluzione dei problemi

| Sintomo | Cosa controllare |
| --- | --- |
| Microsoft Learn non è nell’elenco | Aggiungilo come server HTTP personalizzato usando l’URL qui sopra; controlla le policy dell’organizzazione e l’accesso alla rete. |
| La calcolatrice non si avvia | Controlla i percorsi assoluti di Python e dello script, che sia selezionato il trasporto stdio e che le dipendenze siano installate in quell’ambiente Python. Esegui di nuovo il comando pytest. |
| Il test della calcolatrice va in timeout su `server/discover` | Controlla le versioni di Python e dell’SDK e ripeti il test. Il test avvia il server con `-u`; se il problema persiste, registra l’errore invece di presumere che la connessione funzioni. |
| La connessione dell’app alla calcolatrice va in timeout | Controlla che `-u` preceda il percorso dello script negli argomenti del server dell’app. Se la connessione continua a non funzionare, esamina lo stato del server e l’errore. |
| Lo strumento non è disponibile nella chat | Controlla lo stato del server e gli strumenti abilitati in **Installati**, quindi esamina eventuali richieste di autorizzazione o errori. Verifica che la chat usi l’ambiente in cui il server è disponibile. |
| Una risposta non contiene chiamate a strumenti | Chiedi esplicitamente di usare lo strumento indicato ed esamina l’invocazione. Non considerare una risposta senza strumenti una connessione riuscita. |
| La divisione per zero restituisce un errore | È previsto: l’esempio rifiuta un divisore pari a zero. Prova con un divisore diverso da zero per ottenere un risultato valido. |

Non disabilitare la verifica TLS né condividere credenziali per aggirare un errore.

## Riepilogo

Hai imparato a configurare un server HTTP ospitato e un server stdio locale,
e a distinguere una chiamata effettiva a uno strumento da una risposta non verificata. Considera
l’autenticazione, le autorizzazioni degli strumenti e la compatibilità del protocollo come verifiche distinte
quando connetti i tuoi servizi.

Come verifica finale, spiega perché un risultato `add` riuscito non dimostra che l’app
abbia usato `2026-07-28`: una connessione legacy compatibile potrebbe produrre lo stesso risultato.
Quando hai finito, disabilita o rimuovi il server della calcolatrice da **Personalizza** >
**Installati** se non ti serve più.

Torna alla [panoramica del modulo](../README.md#finish-the-journey) per scegliere un
progetto successivo o condividere ciò che hai imparato.

## Risorse aggiuntive

- [Personalizzare l’app GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Riferimento alla configurazione dei repository dell’app](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Usa `.github/github-app.yml` per le impostazioni dei repository dell’app; non presumere che sia uno
  schema di configurazione di un server MCP.
- [Server MCP di Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp)
- [Canali di comunicazione della community MCP](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->