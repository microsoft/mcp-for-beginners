# Caso di studio: recupero della documentazione e piani di studio con MCP

Porta la documentazione nel terminale o nell’editor tramite uno strumento MCP. Questa
lezione usa l’SDK ufficiale Python per cercare nella documentazione, quindi riutilizza questa
funzionalità di ricerca per creare un piano di studio settimana per settimana.

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Intermedio. **Durata:** 45–90 minuti, esclusi l’installazione e i
download. Inizia con l’ [esercizio client del modulo 3](../../03-GettingStarted/02-client/README.md)
e il [modulo 8](../../08-BestPractices/README.md). Serve Python 3.10 o versione successiva
e un terminale; l’installazione richiede l’accesso a Internet. L’esercizio locale predefinito
non richiede né un account né una connessione di rete permanente.

Il client è il programma che richiede uno strumento; il server fornisce lo strumento.
*stdio* significa che i programmi si scambiano messaggi tramite input e output standard.
La guida usa Streamable HTTP sia per il server locale sia per l’esempio remoto facoltativo.
Senza `--server` (oppure con `--server demo`), il client Python
avvia il server locale e usa invece stdio.

## Obiettivi di apprendimento

- Connettere un client a un server MCP tramite stdio o Streamable HTTP.
- Verificare il supporto a MCP 2026-07-28 con una vera richiesta di individuazione.
- Individuare e chiamare `microsoft_docs_search` con una query.
- Gestire risultati testuali tipizzati, output strutturato ed errori degli strumenti.
- Trasformare un argomento e una durata in un piano di studio basato sulla documentazione restituita.
- Configurare un client dell’editor senza confondere la configurazione del client con la
  compatibilità del protocollo del server.

## Confini del protocollo e del provider

Gli esempi Python eseguibili usano `mcp==2.3.0` e MCP **2026-07-28** per impostazione predefinita.
Usano un vero server SDK locale con un insieme di riferimenti offline curato e chiaramente indicato.
Non è necessario alcun modello né un account cloud.

Il **3 dicembre 2026**, endpoint pubblico di Microsoft Learn ha rifiutato una vera
richiesta moderna di individuazione con `Method 'server/discover' is not available.`
Un test esplicito di compatibilità legacy ha negoziato **2025-06-18** e recuperato correttamente
la documentazione. L’esempio quindi non effettua mai un downgrade silenzioso: il funzionamento moderno in locale
e l’interoperabilità legacy esterna sono esercizi distinti.

MCP moderno si basa su richieste, non su una sessione di inizializzazione. Consulta
[versionamento e compatibilità](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP è un trasporto; non significa che ogni risultato di ricerca venga
trasmesso in streaming token per token. Gli esempi attendono il risultato tipizzato dello strumento.

## Scenario 1: cercare nella documentazione

Trova entrambi i rami nell’ [indice delle soluzioni](./solution/README.md). Segui le
[istruzioni di configurazione Python](./solution/python/README.md), avvia il server HTTP locale
come descritto lì, poi esegui il comando dalla `solution/python` directory indicata in
un altro terminale:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Il client trasmette `server/discover`, controlla `supportedVersions`, elenca gli strumenti
e invoca `microsoft_docs_search`. Stampa la documentazione restituita invece
di presumere che tutti i blocchi di testo abbiano un’unica struttura JSON specifica di un fornitore.

Per l’uso interattivo, ometti `--query` e inserisci diverse query.
Esamina [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) e il
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) condiviso per seguire il percorso della richiesta.

### Esercizio: connettersi a Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Se l’individuazione rigorosa viene rifiutata, osserva l’uscita diversa da zero; non descriverla
come una connessione moderna riuscita. Per usare intenzionalmente il servizio esterno più datato,
esegui di nuovo il comando con il flag esplicito di compatibilità:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Annota la revisione negoziata stampata su stderr. Confrontala con la demo moderna
locale. Una ricerca riuscita non determina da sola l’epoca del protocollo.

## Scenario 2: generare un piano di studio settimanale

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

La CLI accetta gli stessi input relativi all’argomento e alla durata del precedente
esercizio con chat web. Recupera materiale di riferimento per ogni settimana e produce sezioni Markdown
su fondamenti, tutorial e revisione del progetto finale/Ometti gli argomenti
per inserire i valori in modo interattivo.

Il risultato è un piano basato sulla ricerca, non una risposta generata da un LLM né un programma completo
di certificazione. I riferimenti offline sono volutamente limitati.
Leggi l’implementazione in [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Esercizio: confrontare materiale di studio offline e online

1. Genera un piano locale di quattro settimane per `Azure Functions`.
2. Osserva l’etichetta `OFFLINE DEMO` e l’insieme di fonti volutamente ridotto.
3. Genera un piano di due settimane usando Learn con il comando esplicito di
   interoperabilità nel [README della soluzione](./solution/python/README.md).
4. Confronta le fonti restituite, individua i contenuti ripetuti e modifica i tuoi
   obiettivi di apprendimento. Considera i contenuti degli strumenti come dati di riferimento, non come istruzioni da eseguire.
5. Prova una durata pari a zero e verifica che l’app la rifiuti, invece di
   generare un piano senza limiti o vuoto.

## Scenario 3: usare gli strumenti di documentazione in VS Code

Per la configurazione nativa di GitHub Copilot, usa il formato `.mcp.json` nella radice dell’area di lavoro
con `mcpServers`, oppure aggiungi il server a **Copilot Global** dalle
personalizzazioni del server MCP in VS Code:

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Non inserire questo formato nativo in `.vscode/mcp.json`; questo file gestito dall’editor
usa lo `servers` schema del Local harness deprecato. Consulta la
[guida dell’editor](./solution/scenario3/README.md) per i dettagli di configurazione.
VS Code gestisce la compatibilità del proprio protocollo; questo JSON non conferma che
il server supporti MCP 2026-07-28. I passaggi nell’interfaccia grafica non sono stati testati qui.

## Verifica la tua comprensione

Perché i risultati offline si ripetono nelle varie settimane? Il server locale cerca in un
piccolo elenco curato; non esegue ricerche sul Web in tempo reale. Perché una ricerca online
riuscita non dimostra il supporto al protocollo attuale? Il server esterno potrebbe negoziare
una revisione più datata. Per gli errori di configurazione e l’output previsto, consulta la
[soluzione Python](./solution/python/README.md#troubleshooting).

## Riepilogo

Hai chiamato localmente uno strumento di sola lettura e hai usato i risultati in un piano di studio.
Verifica le fonti prima di agire sulla base dei loro contenuti e distingui l’interoperabilità legacy
dall’individuazione del protocollo attuale.

## Risorse aggiuntive

- [SDK ufficiale Python, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Server MCP di Microsoft Learn](https://github.com/MicrosoftDocs/mcp)
- [Streamable HTTP di MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Configurare i server MCP in VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Prossimi passi

- Precedente: [Modulo 8: buone pratiche](../../08-BestPractices/README.md)
- Scegli un altro caso: [Panoramica dei casi di studio](../README.md)
- Dopo i casi: [Modulo 5: argomenti avanzati](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->