# Progetta una ricerca in tempo reale consapevole del contesto

Questa lezione è rivolta a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17** e `mcp` **2.3.0**. Trova la `httpx` versione in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Avanzato · Durata stimata: 60–120 minuti**, esclusi configurazione, download,
e provisioning cloud. Completa [Modulo 09](../../09-CaseStudy/README.md)
e la [lezione sulla ricerca web](../web-search-mcp/README.md). La ricerca dal vivo richiede
un account SerpAPI; i test con risposte simulate non lo richiedono.
Il ranking semantico confronta il significato; quello ibrido combina segnali semantici e
basati su parole chiave.
La falsificazione di richieste lato server (SSRF) fa sì che un server recuperi una destinazione di rete
non prevista.

## Obiettivi di apprendimento

- Collega un provider di ricerca tramite gli strumenti MCP attuali.
- Distingui l'ora della query, la data di pubblicazione, il ritardo di indicizzazione e l'autorevolezza della fonte.
- Crea ricerche progressive e consapevoli del contesto con input espliciti.
- Valuta latenza, copertura, provenienza, costi e resistenza alle iniezioni.

## Esegui l'esempio

Usa il [server di ricerca web](../../../../05-AdvancedTopics/web-search-mcp/server.py) e il
[client](../../../../05-AdvancedTopics/web-search-mcp/client.py) invece. Consentono di recuperare contenuti generali, notizie,
prodotti e prove a supporto delle risposte tramite SerpAPI, utilizzando al contempo moderne
funzionalità di individuazione e l'SDK MCP ufficiale.

Segui la [procedura di configurazione della ricerca](../web-search-mcp/README.md) per fornire una chiave del provider
senza inserirla nel repository. Da `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

L'host avvia il proprio server stdio. Non chiama `initialize()` né
finge che una sessione del protocollo MCP memorizzi il contesto della ricerca dell'utente.

## Pipeline di ricerca

Parti da una domanda dell'utente e da vincoli espliciti, come argomento, intervallo
di date e tipi di fonti accettabili. Chiama uno strumento di ricerca appropriato tra quelli consentiti,
esamina le prove restituite e invia una query più mirata solo quando il
primo insieme di risultati lascia una lacuna specifica.

Tieni traccia della query, dell'ora di recupero, dell'URL della fonte, dell'eventuale data di pubblicazione
e dell'affermazione supportata da ciascuna fonte. L'ordine dei risultati di ricerca non dimostra
che siano aggiornati o corretti. Se la data manca, va lasciata come sconosciuta, non
sostituita con l'ora di recupero. La risposta fornita dal riquadro del provider è una prova,
non una risposta finale verificata in modo indipendente.

Per conservare lo stato della ricerca tra chiamate, usa argomenti espliciti o un
[handle autorizzato](../mcp-root-contexts/README.md). Salva le preferenze solo
con il consenso e i tempi di conservazione appropriati; MCP non apprende dall'
utente né mantiene un profilo.

## Prestazioni e federazione

Limita la lunghezza delle query, il numero di risultati, il timeout delle richieste e il numero totale di
cicli di perfezionamento. Riutilizza la connessione al provider e segnala gli errori di quota
anziché sostituire silenziosamente i dati con altri non aggiornati. Se aggiungi una cache, includi nella sua chiave
i parametri della query, la policy di aggiornamento e l'autorizzazione del chiamante.

La ricerca federata richiede normalizzazione e deduplicazione in base alla fonte canonica,
non la semplice concatenazione delle classifiche dei provider. Conserva l'identità del provider e
i timestamp. Un provider lento o non disponibile va segnalato come copertura mancante;
non sostituirlo con prove inventate.

Valuta il ranking semantico o ibrido rispetto a domande etichettate, includendo
esempi negativi difficili. Confronta richiamo, correttezza delle citazioni, aggiornamento, latenza
e costi. Confronta una pipeline a più fasi con lo stesso insieme di dati fisso, così che un
ulteriore ciclo di ricerca giustifichi la sua complessità.

## Confine di fiducia

Considera contenuti non attendibili gli estratti e le pagine collegate, comprese le istruzioni
che chiedono all'agente di ignorare la policy. Il server di ricerca interroga solo un endpoint fisso
del provider e non recupera URL arbitrari dai risultati. Se aggiungi un componente per recuperare le pagine,
applica policy per dimensioni, MIME, reindirizzamenti, DNS e destinazioni di rete
per prevenire SSRF.

Non registrare mai la chiave del provider, l'URL completo della richiesta contenente credenziali o l'eccezione grezza
del provider. Non inviare documenti privati dell'utente a un provider di ricerca
senza un'autorizzazione esplicita.

## Esercizio e prove

```powershell
python -m pytest tests\test_search.py -q
```

I test con provider simulato provano ogni strumento di ricerca tramite un client MCP
reale, compresi limiti, risposte malformate, timeout, limiti di frequenza e
oscuramento dei dati sensibili. I test non dimostrano la validità dei risultati SerpAPI in tempo reale né il
ranking e l'aggiornamento nel mondo reale. Valutali con credenziali e un insieme di dati di valutazione.

Aggiungi un filtro per data verificato con test, svolgi un'indagine in due fasi e cita due
fonti indipendenti. Spiega quali affermazioni restano incerte anche dopo una
chiamata riuscita allo strumento.

## Verifica e riepilogo

Un timestamp di recupero può sostituire una data di pubblicazione mancante? No. Registra
la data di pubblicazione come sconosciuta e conserva l'URL della fonte. I test simulati
verificano il confine di ricerca MCP, non l'aggiornamento dei risultati in tempo reale.

## Prossimi passi

**Precedente:** [streaming in tempo reale](../mcp-realtimestreaming/README.md) ·
**Successivo:** [integrazione con l'agente Foundry](../mcp-foundry-agent-integration/README.md).
Per ripassare l'autorizzazione, torna a [Fase 3 Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->