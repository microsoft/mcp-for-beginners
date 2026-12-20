# Monitoraggio e osservabilità

Questa lezione si basa su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0**, e Inspector facoltativo **2.18.0**.
Inizia con la telemetria già emessa da
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) e [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Dedica 45–90 minuti, esclusi configurazione e provisioning. Completa
[i test](../08-Testing/README.md); l'esercizio cloud facoltativo richiede anche
una risorsa Azure Monitor approvata e un exporter configurato separatamente.

## Obiettivi di apprendimento

- Pianificare l'integrazione con Application Insights.
- Progettare log strutturati e attenti alla privacy.
- Raccogliere metriche delle prestazioni significative.
- Configurare avvisi utili.
- Creare dashboard operative.
- Predisporre procedure operative per la risoluzione degli incidenti.

## Osservare il percorso locale implementato

Il wrapper dell'operazione dello strumento misura il tempo trascorso usando un orologio monotono e
registra su stderr un nome stabile dello strumento e la durata. Gli errori previsti registrano un
tipo; database/gli adapter del provider oscurano i dettagli privati della risposta nell'errore mostrato
allo strumento. Il processo non stampa mai diagnostica sul canale stdout di MCP
.

`tool_finished` significa che l'operazione è terminata, **non** che abbia avuto successo. Correlare
con `tool_failed` e il risultato dello strumento; non usare il conteggio degli eventi completati
come metrica di successo. Un exporter di produzione dovrebbe registrare un'etichetta di esito esplicita e limitata
e la correlazione della richiesta in un unico evento/span.

Anche lo strumento di report scrive su stderr un conteggio di righe sanificato (`sales_summary row_count=N`)
tramite lo stesso logger operativo. Non invia notifiche di log del protocollo,
perché la funzionalità di logging MCP è deprecata nella versione 2026-07-28.
Una richiesta che fornisce la `io.modelcontextprotocol/logLevel` chiave di metadati
non riceve comunque nulla, e non cambia il logging operativo né stabilisce uno
stato di logging persistente.

Esegui il test del protocollo per osservare questo comportamento. Acquisisce stderr del server
e verifica che stdout contenga solo JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Questi sono segnali operativi, non un archivio di eventi persistente di livello probatorio né una
prova indipendente dell'autorizzazione. Non includere mai nella telemetria valori SQL, prompt grezzi,
vettori, token, DSN, dati dei clienti o risultati sensibili degli strumenti.

## Aggiungi Application Insights come esercizio esplicito

Un **exporter** invia la telemetria da un'applicazione a un servizio di osservabilità.
Application Insights è il servizio Azure usato in questo esercizio facoltativo.
Un **istogramma** raggruppa le misurazioni in intervalli, aiutando a visualizzarne la distribuzione.

Per un ambiente Azure approvato, segui le indicazioni aggiornate di
[Azure Monitor OpenTelemetry per Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Scegli e blocca una distribuzione Azure Monitor compatibile in una modifica separata e sottoposta a revisione
delle dipendenze, poi configúrala una sola volta all'avvio del processo. Questa app locale
non installa un exporter cloud né finge di aver trasmesso telemetria.

1. Individua la risorsa Application Insights approvata e i criteri di accesso/e conservazione
   . Fornisci la configurazione dell'exporter tramite impostazioni di processo protette.
1. Strumenta l'ingresso e l'uscita dello strumento/, l'acquisizione dal pool, l'esecuzione SQL e le
   chiamate del provider con span/figlio. Non registrare istruzioni del database o corpi delle richieste
   contenenti valori sensibili.
1. Associa gli eventi locali di esito/e durata a contatori e istogrammi con etichette limitate di
   strumento,/stato. Tieni gli ID del/cliente del negozio e del/prodotto fuori dalle etichette delle metriche.
1. Verifica la propagazione del contesto tra richieste concorrenti e in caso di annullamento; nessun contesto utente
   o tenant deve restare associato a un'attività di connessione riutilizzata/.
1. Genera un caso sintetico di successo, un negozio con accesso negato, un timeout e un errore del provider.
   Conferma la ricezione, l'oscuramento, il campionamento e il comportamento di/flush e arresto.

Questo esercizio richiede di installare e configurare un exporter e verificare
che Application Insights riceva gli eventi. Segui le API aggiornate dell'
SDK/dell'exporter installato anziché copiare strumentazione ipotetica.

## Scegli metriche che rispondano a domande operative

| Domanda | Segnale | Verifica prima di generare un avviso |
| --- | --- | --- |
| Gli utenti ricevono i report? | Chiamate per strumento,/esito e percentuale di errori | Numero minimo di richieste e telemetria mancante |
| Il database è saturo? | Attesa del pool e durata dei comandi | Numero di repliche, massimo del pool e limite di connessioni al DB |
| La ricerca sta rallentando? | Latenza del provider/Errori 429 e durata delle query | Quota, dimensione del corpus vettoriale e piano dell'indice |
| Si sta sondando un confine? | Eventi di negozio/negato/e di origine | Correlazione e falsi positivi senza esporre segreti |
| Una release ha introdotto una regressione? | Confronto della latenza/e degli errori per revisione | Mix di richieste, finestra temporale e dimensione del campione simili |

Una dashboard dovrebbe mostrare il volume delle richieste, gli errori, i percentili di latenza, l'attesa
del database, la limitazione del provider e la revisione della distribuzione. Distingui l'assenza di attività
dalla telemetria mancante. Usa baseline misurate e obiettivi di livello del servizio,
non soglie percentuali di/latenza inventate e copiate da un esempio.

## Crea un manuale operativo utilizzabile

Per ogni avviso, registra il servizio interessato, la gravità, il responsabile, la query di triage,
la mitigazione sicura, il percorso di escalation e la verifica del ripristino.

Per gli errori elevati degli strumenti, confronta gli esiti degli strumenti con gli errori del pool/e del provider.
Per le risposte lente, distingui l'acquisizione dal pool, il tempo del database, quello dell'embedding
e quello del gateway/. Per un problema di isolamento, limita l'accesso tramite il processo
approvato e conserva prove sanificate; non disabilitare mai RLS per ripristinare
la disponibilità.

Un errore dell'exporter non deve apparire silenziosamente come inattività normale. Monitora
l'esportazione/e gli errori di flush in modo indipendente e definisci una politica limitata di/scarto dei dati in buffer.
Le credenziali di audit e monitoraggio devono rispettare il principio del privilegio minimo e avere una conservazione limitata.

## Esercizio

Acquisisci un report locale riuscito, un negozio con accesso negato e un errore di dipendenza
senza registrare argomenti privati. Prepara una dashboard e una regola di avviso basate su
questi campi degli eventi. Per l'esercizio cloud, osserva gli stessi casi sintetici
nella risorsa prevista.

Verifica la tua comprensione: `tool_finished` include sia le operazioni riuscite che quelle non riuscite
. Non può fungere da solo da contatore dei successi.

## Cosa hai imparato

La telemetria è utile quando preserva i confini delle richieste, la privacy e il significato
dell'esito. [Precedente: distribuzione](../10-Deployment/README.md) |
[Successivo: buone pratiche](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->