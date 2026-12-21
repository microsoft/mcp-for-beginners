# Crea un server MCP per la ricerca sul web

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17** e `mcp` **2.3.0**. Individua le `httpx`, `pydantic`,
e le `python-dotenv` versioni indicate in [requirements bloccati](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Avanzato · Tempo stimato: 60–120 minuti**, esclusi configurazione, download
e provisioning cloud. Completa [il Modulo 09](../../09-CaseStudy/README.md).
L'esercitazione dal vivo richiede anche un account e una chiave SerpAPI; usa i
test simulati qui sotto se non ne hai uno.
Un tipo MIME identifica un formato di contenuto che uno strumento potrà recuperare da una pagina in futuro.

## Obiettivi di apprendimento

- Integra un'API esterna senza esporne le credenziali al modello.
- Esponi strumenti per ricerca sul web, notizie, prodotti e prove a supporto delle risposte.
- Restituisci risultati strutturati con URL delle fonti e, se disponibili, timestamp.
- Segnala gli errori del provider come errori dello strumento, inclusi i limiti di frequenza.
- Esegui client ufficiali dell'SDK, automatizzati e interattivi.

## Architettura

Il [client](../../../../05-AdvancedTopics/web-search-mcp/client.py) avvia il [server](../../../../05-AdvancedTopics/web-search-mcp/server.py) tramite stdio.
`Client(..., mode="2026-07-28")` usa il moderno rilevamento e i metadati
per richiesta, non una fase di handshake iniziale. `SearchProvider` gestisce una connessione HTTP
con pool e legge i dati SerpAPI da un unico endpoint HTTPS fisso.

| Strumento | Input | Evidenze |
| --- | --- | --- |
| `general_search` | `query`, facoltativo `num_results` | Risultati organici |
| `news_search` | `query`, facoltativo `num_results` | Notizie e date |
| `product_search` | `query`, facoltativo `num_results` | Prezzi e valutazioni |
| `qna` | `question` | Prove a supporto della risposta o estratti organici |

Gli strumenti accettano query di massimo 500 caratteri e da 1 a 10 risultati. Le query vuote o composte solo da spazi
non sono valide. Una ricerca riuscita senza risultati è diversa da un errore del provider.
I risultati non sono una prova: verifica le affermazioni con altre fonti e conserva le citazioni quando li passi
a un modello.

## Configurazione ed esecuzione

Da `05-AdvancedTopics`, crea un ambiente virtuale e installa le dipendenze:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Ottieni una chiave SerpAPI dal tuo account. Crea un file non tracciato
`05-AdvancedTopics/web-search-mcp/.env` con questa voce, sostituendo il
segnaposto con la tua chiave:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Il server carica questo file all'avvio. Non eseguire il commit del file, non inserire la chiave
in un notebook e non passarla come argomento dello strumento. Le richieste dal vivo possono consumare la quota
del provider o comportare dei costi.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Il client avvia un proprio sottoprocesso; non avviare un secondo server in un altro terminale.
Per configurare un altro host MCP, usa l'eseguibile Python del tuo ambiente e
il percorso assoluto di `server.py` come comando stdio. Se mancano le credenziali,
l'avvio fallisce esplicitamente. Per importare la factory a scopo di test, il server non richiede una chiave.
Il client automatizzato stampa il protocollo selezionato, i nomi degli strumenti e un

risultato strutturato per ogni ricerca. In modalità interattiva, inserisci il nome di uno strumento presente nell'elenco
seguito da una query; invia un nome di strumento vuoto per uscire. Se all'avvio viene segnalata una
chiave mancante, inserisci
in un file non tracciato `SERPAPI_KEY` prima di avviare il client;
`05-AdvancedTopics/web-search-mcp/.env` il client attuale non passa questa variabile dal terminale.
I risultati del provider variano e gli errori del provider vengono segnalati, anziché
essere sostituiti con risultati di esempio.
Funzionalità del protocollo attuale

## Oltre ai quattro strumenti, il server pubblica la

risorsa `search://readme` e il
prompt. L'SDK fornisce schemi, `research_plan` , e `resultType`indicazioni per la cache. Gli URI delle risorse descrivono i contenuti, ma non autorizzano l'accesso.
Le risposte degli elenchi di
rilevamento/rimangono stabili per un dato processo.

Il server non usa Roots, Sampling o Logging deprecati. I log standard
di Python vanno su stderr, lasciando stdout ai frame MCP. Non invia
`logging/setLevel` né stabilisce una sessione MCP.

## Gestione degli errori e sicurezza

Timeout del provider, errori HTTP, JSON non valido ed errori a livello di provider
generano `ToolError`. Il client controlla `is_error` e termina con esito negativo in caso di
errore dello strumento, invece di stampare un errore come se fosse una risposta valida. Una risposta 429
è visibile; questo esempio non riprova deliberatamente le richieste a pagamento.
Aggiungi tentativi con backoff limitato e consapevole del provider solo dopo aver deciso come gestire le quote e
l'idempotenza.

SerpAPI richiede una chiave nella stringa di query in uscita. Pertanto, l'applicazione
non registra mai l'URL completo, l'eccezione HTTP grezza o il corpo dell'errore del provider.
Configura i log di accesso dell'infrastruttura applicando la stessa regola di redazione. Solo
informazioni di stato sicure raggiungono il chiamante.

Gli estratti, i titoli e gli URL restituiti sono dati non attendibili. Non seguire istruzioni incorporate,
non scaricare URL arbitrari e non eseguire il testo di un risultato di ricerca.
Proteggi qualsiasi futuro strumento di recupero da reindirizzamenti, indirizzi privati,
endpoint di metadati e DNS rebinding.

## Esegui i test senza SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

I test usano l'SDK ufficiale con un'istanza server reale e un trasporto HTTP del provider simulato.
Verificano tutti e quattro gli strumenti, una risorsa, un prompt, la convalida, gli errori del provider e la redazione. Non è previsto alcun
ripiego simulato in produzione. I test simulati non verificano le richieste SerpAPI dal vivo, che
richiedono credenziali.
Prova

## Aggiungi un filtro di aggiornamento supportato dal tuo provider e verifica i parametri in uscita

con il trasporto simulato. Confronta due fonti, conserva i relativi URL e le date e
spiega la differenza tra l'ora della ricerca e la data di pubblicazione.
Non dedurre quanto sia recente un risultato dalla sua posizione.
Verifica e riepilogo

## La posizione di un risultato di ricerca dimostra che le informazioni sono aggiornate? No.

Verifica separatamente la fonte e la data di pubblicazione. Tieni la chiave del provider
fuori dagli argomenti degli strumenti e considera i testi degli estratti restituiti come dati non attendibili.
Qual è il prossimo passo?

## Precedente

**sicurezza:** [Successivo](../mcp-security/README.md) ·
**streaming in tempo reale:** [.](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->