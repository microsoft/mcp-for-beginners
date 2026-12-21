# Richieste senza stato e handle espliciti

Questa lezione si basa sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Crea un carrello sul server A, quindi aggiungi un documento sul server B. Un
gateway round-robin semplice alterna le richieste senza routing persistente. Il carrello è
un dato applicativo, non una sessione di protocollo.

## Obiettivi di apprendimento

- Individua un server tramite STDIO e seleziona una revisione del protocollo supportata.
- Invia metadati indipendenti per ogni richiesta e le intestazioni HTTP di routing corrispondenti.
- Passa tra le chiamate un handle generato dal server e autorizzane ogni utilizzo.
- Sostituisci Roots con un argomento documento inserito in un elenco di elementi consentiti.
- Osserva `resultType`, gli hint di cache privati e gli errori di versione sul wire.

## Prerequisiti

Completa [il tuo primo server](../01-first-server/README.md) e
[il tuo primo client](../02-client/README.md). Scegli una delle implementazioni locali:

| Linguaggio | Runtime | SDK con versione bloccata | Istruzioni |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Soluzione Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Pacchetti modulari 2.4.0; adapter Node 2.1.2 | [Soluzione TypeScript](solution/typescript/README.md) |
| C# | SDK .NET 10.0.404, `net10.0` | `ModelContextProtocol` e integrazione ASP.NET Core 2.4.1 | [C# soluzione](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (API moderna) | [Soluzione Java](solution/java/README.md) |
| Rust | Rust 1.100.1, edizione 2024 | `rmcp` 3.12.1 | [Soluzione Rust](solution/rust/README.md) |

Non sono necessarie risorse cloud, API di modelli o credenziali private. Le prime
versioni stabili degli SDK che offrono il supporto sono documentate nella
[tabella delle versioni minime supportate](../../working/mcp-2026-07-28-migration.md#sdk-support).
Questi esempi bloccano le versioni di destinazione più recenti del repository, anziché retrocedere a quelle
minime. Tutti e cinque i server superano gli stessi `test_protocol.py` e
`test_transcript.py` controlli sul wire. Le versioni Java e Rust coprono solo lo scambio
: individuazione, metadati per richiesta `_meta`, `-32022`, ordinamento `tools/list`,
e l'handle del carrello. I rispettivi README elencano ciò che non coprono.

## Esegui l'esercizio

Nella cartella della soluzione scelta, segui i comandi di configurazione. Avvia prima il client:
avvia un vero server STDIO e verifica l'individuazione, invece di presumere che una versione bloccata del
pacchetto ne dimostri la compatibilità. In modalità HTTP, avvia il server in un terminale
ed esegui il client con `--url http://127.0.0.1:8017/mcp` in un altro.

Il programma HTTP avvia in un unico processo due listener MCP indipendenti e un gateway.
Entrambi i listener condividono un archivio applicativo con limiti definiti. Il programma stampa:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Il client crea un carrello e passa il suo valore imprevedibile `basket_id` a
`add_document` con `document: "guide"`. L'output include `guide`; anche Python
stampa `Created on A; continued on B` (l'ordine può essere invertito).
I test del protocollo verificano che la creazione e la continuazione raggiungano repliche diverse
in ogni linguaggio.

Ogni richiesta HTTP include `Mcp-Method`, `MCP-Protocol-Version`, e, per
`tools/call`, `Mcp-Name`. Il gateway conserva queste intestazioni; l'SDK le verifica
rispetto all'involucro JSON-RPC. I metadati contengono la versione del protocollo, le capacità del client
e le informazioni sul client in **ogni** chiamata.

## Aspetti fondamentali

> [!WARNING]
> Le stringhe pubbliche `Bearer local-alice` e `Bearer local-bob` sono identità didattiche, non credenziali
> di autenticazione per la produzione. Qualsiasi utente locale che le conosca può
> impersonare entrambe le identità. Tutti i listener si associano all'interfaccia loopback, limitano Host
> e accettano solo intestazioni `http` Origin per `localhost` oppure `127.0.0.1`.
> Vengono rifiutate le intestazioni Origin vuote, malformate e di altro tipo. Non esporre né creare tunnel verso
> questi endpoint.

Il confine del processo STDIO fornisce l'identità fissa `local-process`.
Né `clientInfo` né un argomento dello strumento stabiliscono l'identità. Una credenziale didattica HTTP
sconosciuta viene rifiutata prima del gestore dell'SDK.

Un carrello appartiene a chi lo ha creato, scade dopo cinque minuti e contiene solo
chiavi di documenti consentite. Un'altra identità non può usarlo. Considera
`basket_id` un biglietto di identificazione, non una chiave per il carrello altrui: indica
al server quale carrello intendi, ma non dimostra che tu abbia il permesso di usarlo. Il
server verifica a ogni chiamata che l'identità del chiamante corrisponda a quella del proprietario del carrello.
`../private.txt`
non è un percorso da aprire: è una chiave sconosciuta. Ripetere un'aggiunta non crea
duplicati. L'archivio contiene al massimo 100 carrelli attivi e scompare al riavvio.

Questo **non è** un esempio di persistenza distribuita: processi separati avrebbero
bisogno di un database condiviso con autorizzazione e aggiornamenti atomici. La creazione dell'handle
non è idempotente; non riprovare alla cieca dopo una risposta incerta.

## Osserva compatibilità, caching ed errori

I risultati normali includono `resultType: "complete"`. I risultati dell'elenco/di individuazione espongono
gli hint di cache dell'SDK; in questo esercizio gli elenchi degli strumenti sono mantenuti a `ttlMs: 0`,
`cacheScope: "private"`. Non implementa una cache né garantisce l'isolamento dei cache hit
. Non condividere mai dati memorizzati nella cache specifici del chiamante solo perché il nome del metodo
corrisponde.

I test inviano una revisione non supportata in un nuovo processo STDIO e si aspettano
`-32022`, quindi mostrano una richiesta HTTP valida dopo il rifiuto della versione.
Il client Python mostra inoltre direttamente questa procedura di recupero in sola lettura.
La negoziazione automatica di TypeScript consente solo `2026-07-28`; C# blocca quella revisione.
Nessuno ripiega silenziosamente su un handshake legacy.

Gli stessi test verificano l'ordinamento stabile degli strumenti, i metadati mancanti (`-32602`),
e le intestazioni denominate non corrispondenti (`-32020`), la proprietà privata, i documenti non consentiti
chiavi, aggiunte ripetute e i metadati HTTP dei client SDK effettivi. Un
registratore di test trasparente inoltra le richieste ai veri server SDK; non
sostituisce un server MCP simulato. Richieste separate suddivise in chunk passano direttamente
attraverso il gateway senza il registratore. Quando memorizza una richiesta nel buffer, il gateway
TypeScript rimuove le intestazioni di framing in ingresso, così `fetch` la richiesta viene suddivisa in frame nel passaggio successivo.

## Inspector e provenienza del codice sorgente

Usa i comandi Inspector 2.18.0 indicati nel README del linguaggio. Seleziona esplicitamente la modalità moderna
: l'impostazione predefinita di Inspector è quella legacy. `tools/list` dovrebbe mostrare
`create_basket` e `add_document`; `tools/call create_basket` restituisce un handle.
Un comando Inspector avvia un nuovo processo STDIO, quindi un handle non sopravvive
tra invocazioni CLI separate. Per questo flusso, usa il client SDK o i test.

Fonti API di riferimento:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` e
  `src/mcp/server/mcpserver/server.py`
  ([versione](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([codice sorgente](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([codice sorgente](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Consulta le [regole di versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
e il [registro delle funzionalità deprecate](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Le esecuzioni registrate e le limitazioni sono descritte nel [rapporto sulla migrazione](../../working/mcp-2026-07-28-migration.md).

## Prossimi passi

Continua con [l'input utente su più round trip](../18-multi-round-trip/README.md),
torna al [percorso di apprendimento del modulo](../README.md#your-learning-path), oppure approfondisci
[i client con provider diretto](../03-llm-client/README.md) per l'integrazione con i modelli.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->