# Nucleo senza stato in TypeScript

Questa lezione è rivolta alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Scopri la negoziazione moderna, i metadati per chiamata, gli handle espliciti e il round-robin
routing. Leggi la [lezione e l'avviso sull'identità solo locale](../../README.md)
prima di eseguire la modalità HTTP.

## Prerequisiti e configurazione

Usa Node.js 26.14.0 e Python 3.13.17 per il runner di test della libreria standard.
In questa directory:

```powershell
npm ci
npm run build
```

pacchetti modulari lato client/server/core sono fissati alla versione 2.4.0, l'adattatore Node alla
2.1.2, Zod alla 4.6.7 e TypeScript alla 6.0.3. Il livello minimo di supporto dell'SDK modulare
è 2.0.0; l'esempio usa il target più recente del repository.

L' `cross-spawn` override fissa il commit della release upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, seguendo la convenzione del repository
per la dipendenza patchata di generazione dei processi Windows. npm verifica l'integrità dell'archivio nel
file di lock; non è necessario aggirare TLS.

## Esecuzione

```powershell
npm run client
```

Il client verifica un vero server STDIO con la negoziazione automatica riservata alle versioni moderne.
Aspettati la discovery, i due nomi degli strumenti e un risultato contenente `guide`.

Per HTTP, lascia in esecuzione questo server:

```powershell
npm start -- --http
```

In un altro terminale:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Aspettati `guide` nel risultato. I test verificano che la replica restituita sia diversa
dalla replica di creazione. Arresta il server con Ctrl+C.

## Verifica

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Aspettati cinque test superati da `test_protocol.py`, poi un test superato da
condivisa `test_transcript.py`, e due strumenti elencati. I test avviano e arrestano
i propri server. La provenienza dell'API e i limiti delle prove sono descritti nella [lezione](../../README.md#inspector-and-source-provenance).

## Perché il server racchiude il trasporto stdio

La specifica stabilisce che un server **DEVE** rispondere a una richiesta la cui versione del protocollo
non implementa con `UnsupportedProtocolVersionError` (`-32022`), e che
accetta o rifiuta ogni richiesta in modo indipendente
([Negoziazione della versione del protocollo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
Il `serveStdio` dell'SDK 2.4.0 controlla la versione solo all'apertura della connessione.
Dopo la prima richiesta moderna, inoltra le richieste successive senza controllarle.

`server.ts` passa quindi un piccolo `VersionCheckedStdio` trasporto a
`serveStdio`restituisce `-32022` per qualsiasi richiesta che dichiari una versione non supportata. La trascrizione condivisa
fallisce senza di esso. Il gestore HTTP controlla già ogni
`unsupported-version` richiesta, quindi non ha bisogno di un wrapper. La
scheda di migrazione a TypeScript
[contiene tutti i dettagli.](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
ha tutti i dettagli.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->