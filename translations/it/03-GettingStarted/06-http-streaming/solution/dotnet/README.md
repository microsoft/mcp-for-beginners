# .NET server Streamable HTTP

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) con l'SDK ufficiale C# SDK 2.4.1.

Esegui un server di calcolo locale tramite Streamable HTTP.

## Cosa imparerai

Scoprire e chiamare lo strumento di addizione di un server HTTP.

## Prerequisiti

Usa [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) e [Node.js 26.14.0 LTS](https://nodejs.org/) (per Inspector 2.18.0).
Esegui i comandi qui sotto da questa directory.
Consulta la [lezione su Streamable HTTP](../../README.md).

L'SDK gestisce richieste senza stato con `server/discover`, metadati di versione e funzionalità per richiesta, e `resultType` campi. Gli attuali client HTTP inviano `Mcp-Method` e, per le chiamate agli strumenti, `Mcp-Name`; non è previsto alcun handshake di inizializzazione né alcuna sessione di protocollo.

## -1- Installa le dipendenze

```bash
dotnet restore
```

## -2- Esegui l'esempio

```bash
dotnet run
```

Per impostazione predefinita, il server si associa a `127.0.0.1:3001` e fornisce MCP tramite Streamable
HTTP su `/mcp`. L'elenco di host consentiti predefinito ammette solo nomi di loopback e indirizzi
. Le richieste senza un'intestazione `Origin` vengono accettate; se fornita,
`Origin` deve corrispondere esattamente allo schema e all'autorità della richiesta. Questa
demo locale non prevede autenticazione. Aggiungi HTTPS e autorizzazione e configura
`AllowedHosts` per il nome host della tua distribuzione prima di esporla da remoto.

## -3- Prova l'esempio

Apri un terminale separato prima di eseguire il comando qui sotto (e assicurati che il server sia ancora in esecuzione).

Con il server in esecuzione in un terminale, aprine un altro ed esegui il comando seguente:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Dovrebbe avviarsi un server web con un'interfaccia visiva che ti consente di provare l'esempio.

> Seleziona **Streamable HTTP** come tipo di trasporto e imposta l'URL su `http://127.0.0.1:3001/mcp`.

Una volta connesso il server: 

- prova a elencare gli strumenti ed eseguire `add_numbers`, con gli argomenti 2 e 4, dovresti ottenere 6 come risultato.

> [!NOTE]
> Il C# metodo viene chiamato `AddNumbers`; l'SDK MCP C# lo pubblica in snake_case come `add_numbers`.

### Test in modalità CLI

Puoi avviarlo direttamente in modalità CLI eseguendo il comando seguente:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

L'elenco dovrebbe includere `add_numbers` con input interi `a` e `b`. Le
risposte complete includono anche `resultType`, `ttlMs`, e `cacheScope`.

Per richiamare uno strumento, digita:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Il risultato dello strumento dovrebbe contenere `3`.

> [!TIP]
> Scopri di più su [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Test automatizzato del protocollo

Da un clone completo del repository, segui [le istruzioni per i test .NET](../../../tests/dotnet/README.md). La suite verifica il rilevamento, l'elenco, `add_numbers`, gli errori per le versioni non supportate, le intestazioni dei metadati HTTP, l'assenza di sessioni di protocollo e il rifiuto di origini non attendibili, host non inclusi nell'elenco e flussi GET autonomi.

Se il tuo registro npm non contiene la versione bloccata di Inspector, le
istruzioni per i test spiegano come compilare il progetto dal codice sorgente. Mantieni
`--protocol-era modern` per evitare l'impostazione predefinita legacy della CLI.

## Risoluzione dei problemi

Se Inspector non riesce a connettersi, verifica che il server sia in esecuzione sulla porta 3001 e
che tu abbia selezionato Streamable HTTP con l'endpoint indicato sopra.

## Verifica la tua comprensione

Questa demo loopback autentica i chiamanti? No. Aggiungi un'autorizzazione adeguata
e controlli di distribuzione prima di renderla disponibile da remoto.

## Riepilogo

Il server locale gestisce le chiamate allo strumento di calcolo tramite Streamable HTTP.

## Prossimi passi

Continua con [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->