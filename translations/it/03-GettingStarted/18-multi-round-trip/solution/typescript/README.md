# Input multi-round-trip in TypeScript

Questa lezione ha come riferimento la [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Impara a usare helper tipizzati per l'elicitation, uno stato firmato, input esplicito dell'utente e un nuovo tentativo
con un nuovo ID. Leggi i [confini di identità e replay](../../README.md#protect-continuation-state).

## Prerequisiti e configurazione

Usa Node.js 26.14.0 e Python 3.13.17 per il runner di test della libreria standard.
In questa directory:

```powershell
npm ci
npm run build
```

pacchetti client modulari/server/core sono fissati alla versione 2.4.0, l'adattatore Node alla
2.1.2, Zod alla 4.6.7 e TypeScript alla 6.0.3. La versione minima supportata dall'SDK modulare
è 2.0.0; questo esempio usa il target più recente del repository.

La `cross-spawn` sovrascrittura fissa il commit della release upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, secondo la convenzione del repository
per la dipendenza corretta di generazione dei processi Windows. npm verifica l'
integrità dell'archivio del lockfile; non è necessario aggirare TLS.

## Esegui

```powershell
npm run client
```

Aspettati `input_required: original request has ended`. Digita `brief` quando
richiesto. L'array `complete:` di contenuti contiene `brief note about MCP`.
Ripeti con `decline` oppure `cancel`; attenditi un risultato di errore senza nota.

Per HTTP, mantieni questo server in esecuzione:

```powershell
npm start -- --http
```

In un altro terminale:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

L'interazione è la stessa. Arresta il server con Ctrl+C.

## Verifica

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Aspettati cinque test superati e lo `preview_note` strumento. I test avviano e arrestano
i propri server. Inspector verifica l'individuazione; i test del client SDK esercitano
l'intero round trip. Consulta [fonti API e riscontri](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->