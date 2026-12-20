# Osservare un endpoint ospitato senza presupporne la revisione

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Il laboratorio di migrazione locale dimostra il comportamento di luglio del corso. Un servizio ospitato è
un'osservazione separata, non una garanzia. Queste acquisizioni datate mostrano l'endpoint pubblico
[endpoint MCP di Microsoft Learn](https://github.com/MicrosoftDocs/mcp) che risponde a
un client SDK. Non è stato chiamato alcuno strumento, non sono state fornite credenziali e non è stata usata alcuna risorsa a pagamento
.

## Osservato il 5 dicembre 2026

Client: Python 3.13.14, `mcp==2.3.0`, Windows. Endpoint:
`https://learn.microsoft.com/api/mcp`.

| Inizio UTC | Modalità ed evidenze | Risultato | Cosa dimostra |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Modalità moderna obbligatoria](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), una `server/discover` con luglio `_meta` | HTTP 200 con JSON-RPC `-32601`: `Method 'server/discover' is not available.` Il client esce con codice 1 e non invia alcuna `initialize`. | Questa sonda non ha dimostrato il supporto a luglio. Il successo HTTP da solo non è un successo RPC. Il solo errore non identifica una revisione precedente. |
| 01:47:56.823829 | [Legacy esplicito](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), una connessione separata con `initialize`, `notifications/initialized`, e `tools/list` | L'handshake ha richiesto 2025-11-25 e il server ha selezionato **2025-06-18**. L'unica pagina del catalogo elencava `microsoft_docs_search`, `microsoft_code_sample_search`, e `microsoft_docs_fetch`, senza cursore successivo. | La connessione acquisita ha usato 2025-06-18. Elencare gli strumenti non dimostra la loro esecuzione, il comportamento di luglio, la consegna delle sottoscrizioni o il supporto delle estensioni. |

Il fallimento moderno è un caso non supportato previsto per questa osservazione datata,
non un'autorizzazione a effettuare un downgrade in modo silenzioso. Il secondo comando qui sotto è una scelta di compatibilità separata ed esplicita. Un HTTP 401 o 403 è un errore di autorizzazione,
non la prova di un protocollo precedente; l'osservatore solleva un'eccezione
invece di registrare un'osservazione legacy
riuscita.

Si tratta di frame JSON-RPC decodificati e osservazioni dello stato HTTP, non di una
cattura di pacchetti. `event` I record sono note del registratore. L'SDK legacy ha anche tentato le operazioni di
manutenzione del trasporto; due record di stato HTTP 405 non hanno un metodo RPC e
non identificano una revisione del protocollo. Nessuna delle due tracce registra credenziali HTTP,
cookie o handle di sessione.
Le istruzioni del server e le descrizioni degli strumenti nell'acquisizione sono dati non attendibili,
non istruzioni per il lettore né autorizzazione a chiamare strumenti.

## Riprodurre intenzionalmente

Il normale laboratorio e la CI restano offline. Dopo la
[configurazione di Python](../solution/python/README.md#prerequisites-and-setup), eseguire da
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Per l'osservazione sopra, aspettarsi il codice di uscita **1**, `Wire evidence: unproven`,
e l'errore di individuazione. Non riprovare automaticamente in modalità legacy. Per effettuare deliberatamente un'osservazione legacy
indipendente:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Aspettarsi il codice di uscita **0** e
`Wire evidence: legacy (initialize negotiated 2025-06-18)` per la versione del servizio acquisita.
Le risposte future possono differire. Entrambi i comandi hanno un limite complessivo di 45 secondi e salvano timestamp UTC, versioni del client e frame. L'osservatore
ha un endpoint pubblico fisso, non offre opzioni per le credenziali e non ha un
percorso `tools/call` .
Senza `--live`, fallisce prima di connettersi o salvare un'osservazione.

Conserva un nuovo file datato quando effettui un nuovo controllo; non sovrascrivere le acquisizioni storiche per far passare un test.
Classifica un risultato modificato in base alle evidenze sul filo.

## Verifica offline

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` usa peer loopback per verificare il rifiuto, l'elenco legacy esplicito,
i fallimenti di autorizzazione e l'opt-in live. Legge anche le
acquisizioni archiviate nel repository e dimostra che **nessuno dei due** soddisfa `require_modern`. Questi controlli vengono eseguiti
nella CI di esempio senza inviare richieste a Microsoft Learn. Proteggono l'interpretazione
delle evidenze datate, non la disponibilità continua del servizio live.

## Limiti

- I due esempi ospitati di Foundry Toolbox restano **NON VERIFICATI**: non è stato usato alcun endpoint di progetto
  né credenziali reali. Vedi [lezione 3.16](../../16-foundry-toolbox/README.md)
  e la [lezione avanzata di Foundry](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Si tratta del client Python con un solo server remoto pubblico, non di Inspector,
  VS Code, un browser, un tenant autenticato o una certificazione cross-host.
- La pubblicizzazione di `listChanged` non è prova che una notifica sia stata consegnata.
  Task, Apps, autorizzazione ed esecuzione degli strumenti non sono stati testati da remoto.
- L' [osservazione del 3 dicembre](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  è conservata come dato storico; queste acquisizioni aggiungono evidenze riproducibili senza
  modificare l'obiettivo di luglio del corso.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->