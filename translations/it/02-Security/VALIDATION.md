# Evidenze della migrazione del Modulo 02

Osservato il **3 dicembre 2026 (UTC)**. Questo rapporto riguarda le lezioni in inglese del
Modulo 02 e `samples/cimd-dcr-auth`, non l'intero curriculum.
La migrazione si basa sull'aggiornamento separato delle dipendenze in
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Non unisce, modifica né sostituisce quella pull request.

## Obiettivo e provenienza

- Protocollo: [MCP `2026-07-28`][spec], l'ultima revisione stabile ufficiale
  osservata alla data di convalida.
- Runtime: Node.js **26.14.0**, npm **11.21.3**.
- SDK TypeScript ufficiale: server/client/core **2.4.0**, adattatore Node
  **2.1.2**, adattatore Express **2.0.2**.
- Inspector: **2.17.0**, compilato dal sorgente ufficiale della release al commit
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  CLI compilato `--version` restituisce `2.17.0`.

L'esempio segue le dichiarazioni SDK verificate e queste fonti upstream:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([factory moderna per il serving][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([registrazione delle primitive e challenge degli scope][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([orchestrazione OAuth e associazione dell'issuer][oauth]).

Questi sono riferimenti ai sorgenti, non affermazioni che l'esempio del corso sia copiato
da un esempio upstream. I test del corso sono codice di integrazione originale.

## Risultati dei comandi nativi

Eseguiti da `02-Security/samples/cimd-dcr-auth` con il runtime sopra indicato:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Verifica | Risultato osservato |
| --- | --- |
| Installazione da lockfile pulito | Superata |
| Compilazione TypeScript strict | Superata |
| Test nativi | 21 superati, inclusi i 12 test originali |
| Integrazione reale con la CLI Inspector | 1 superato: elenca gli strumenti e li chiama entrambi |
| npm audit nativo precedente | Codice di uscita 0; nessuna vulnerabilità rilevata |
| Aggiornamento finale dell'audit | NON VERIFICATO: HTTP 429; errore TLS diretto del registry |

`test:inspector` richiede `INSPECTOR_CLI` per indicare il punto di ingresso della CLI 2.17.0 installata o
compilata dai sorgenti. Esegue quel file con lo stesso eseguibile Node
del runner dei test. Non installa Inspector globalmente né
usa le credenziali OAuth salvate da una persona.

L'artefatto npm di Inspector non è stato convalidato: il registry configurato
non ha fornito l'artefatto 2.17.0 durante la preparazione dell'audit. L'esecuzione
riuscita qui è una prova della **compilazione dai sorgenti**, non la prova
che `npx` quella release sia disponibile in ogni registry.

L'aggiornamento finale degli advisory sul registry configurato ha restituito HTTP
`429 Too Many Requests`. Una richiesta separata a `registry.npmjs.org` non è riuscita
a completare l'handshake TLS; la verifica TLS non è stata disabilitata. Un audit precedente riuscito
ha restituito zero vulnerabilità, ma nessuno dei due aggiornamenti non riusciti costituisce un audit senza errori.

## Cosa verificano i test

Il server delle risorse usa la stessa factory applicativa e lo stesso verificatore JWT nei
test e nell'avvio normale. Non esiste alcuna esclusione dell'autenticazione in produzione.
L'issuer isolato esiste solo sotto `test/` e genera chiavi di firma nuove
per ogni fixture.

- Chiamate HTTP effettive `server/discover`, `tools/list`, ed entrambe le `tools/call`
  operazioni; metadati moderni delle richieste e intestazioni replicate.
- `resultType: "complete"`, discovery privata/indicazioni di cache per l'elenco, rifiuto della
  versione `-32022`, rifiuto dell'inizializzazione legacy e `405` per
  operazioni GET di tipo sessione/DELETE.
- Verifica JWT, autorizzazione mancante e malformata, scadenza, issuer,
  audience, identità client, scope e comportamento di Host e Origin.
- `403 insufficient_scope` con una challenge di scope rilevabile prima che
  `greet` venga eseguito; `registration-info` rimane disponibile ai chiamanti verificati.
- Scambio del codice di autorizzazione S256 dell'SDK ufficiale con indicatori di risorsa.
  L'issuer di test associa il codice alla challenge, al client, all'URI di reindirizzamento
  e alla risorsa, quindi emette un JWT reale accettato dal server delle risorse.
- Controlli dell'issuer RFC 9207 prima dello scambio, confronto esatto dell'issuer e
  registrazione associata all'issuer quando si seleziona un altro server di autorizzazione.
- Richiesta DCR/compatibilità della risposta, identificatore CIMD/struttura del documento e
  conservazione degli errori del servizio come errori anziché come esiti positivi
  dell'autenticazione o fallback per token utente non valido.

Questo esempio non pubblicizza risorse, prompt, sottoscrizioni, handle di stato dell'applicazione o
interazioni MRTR. I relativi requisiti di sicurezza
sono spiegati nelle lezioni, non presentati come copertura di test implementata.

## Documentazione e limiti della copertura

Tutte e sei le lezioni di sicurezza in inglese e il README dell'esempio identificano la
revisione di destinazione e le attuali fonti di sicurezza/per l'autorizzazione. Sono incluse le correzioni ai link di riferimento
forniti. Le traduzioni e le immagini tradotte non sono state modificate;
il flusso di lavoro di traduzione deve rigenerarle a partire da queste fonti inglesi.

Fonti di traduzione, relative a `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Il lint standard di Markdown con ambito limitato continua a **fallire** per problemi di formattazione preesistenti:
659 segnalazioni contro 666 nella baseline di sicurezza non modificata, nei
sette documenti originali. Un confronto separato che esclude la lunghezza delle righe
rileva 272 contro 278 segnalazioni. La migrazione non dichiara un risultato lint
pulito né disattiva le regole lint a livello di repository.

L'audit dei link Markdown con ambito limitato ha risolto tutti i 37 link a file locali e verificato
le ancore del nuovo modello di richiesta. Dei 77 URL esterni distinti, 75 hanno risposto
correttamente. La pagina ISO 27001 ha restituito HTTP 403 e l'articolo collegato di Microsoft
Tech Community API Management ha restituito HTTP 400; entrambi sono
**non verificati**, e non confermati come non funzionanti né conteggiati tacitamente come validi.
I link HTML grezzi, gli URL nei blocchi di codice e le ancore non pertinenti non
rientravano in questa verifica.

I test OAuth simulano il consenso e i reindirizzamenti con un issuer loopback.
Non sono test in browser con un vero provider di identità. L'hosting CIMD/pubblico via HTTPS
e il recupero, il consenso reale dell'utente e le impostazioni del dashboard del provider,
i criteri dei token di aggiornamento, la distribuzione cloud e l'applicazione in produzione dei controlli sul traffico di/uscita SSRF
restano **non verificati**. Usa un provider di autorizzazione sottoposto a manutenzione
e applica le [attuali indicazioni sull'autorizzazione][auth] e le [indicazioni sulla sicurezza][security]
prima della distribuzione.

L'audit delle dipendenze è un risultato del gestore di pacchetti riferito a un momento preciso, non un
nulla osta di sicurezza, una risoluzione degli avvisi GitHub o un audit del comportamento di ogni
strumento. I record grezzi degli avvisi e i dati privati dell'audit non sono inclusi
in questo rapporto pubblico.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->