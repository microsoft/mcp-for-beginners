# Laboratorio di autenticazione enterprise: soluzione TypeScript

> Questa lezione si basa sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questa versione esegue il contratto principale del laboratorio in-process, con gli stessi issuer locali,
audience e ID client della [soluzione Python](../python/README.md). Non
richiede l'SDK MCP, perché tratta l'emissione e i controlli dei token anziché un
trasporto MCP. Ogni esecuzione genera le proprie chiavi di firma, quindi il repository non contiene
chiavi.

## Prerequisiti

- Node.js 26.14.0
- Nessuna risorsa cloud, account o connessione di rete

## Esecuzione

Da questa cartella, esegui:

```powershell
npm ci
npm run build
npm test
```

Aspettati `tests 13`, `pass 13`e `fail 0`. Per stampare il riepilogo senza token di ogni scenario, esegui
Per stampare il riepilogo senza token di ogni scenario, esegui `npm start`.

## Cosa dimostrano i test

Ogni test termina con un audit, in `src/audit.ts`che verifica ogni token
emesso o accettato e genera un errore se un qualsiasi flusso amplia l'accesso. Un flusso che deve
fermarsi non restituisce neanche una risposta con token né un risultato dello strumento.

| Criterio | Test |
| --- | --- |
| Tre audience distinte nello scambio ID-JAG, e il server MCP rifiuta un token ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Un token client credentials non ha un soggetto utente e non può chiamare uno strumento delegato all'utente | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Un token con audience errata viene rifiutato, con un controllo con audience corretta | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Fallback alla delega utente quando EMA non è pubblicizzato | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Un errore netto quando EMA è obbligatorio o non esiste un fallback | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Una discrepanza RFC 9207 `iss` interrompe il client prima di qualsiasi richiesta di token | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Un token di refresh rifiutato comporta una nuova autorizzazione con gli stessi scope | `handles a declined refresh token by re-authorizing with the same scopes` |
| Nessuna `offline_access` richiesta quando l'AS non la elenca | `doesn't ask for offline_access when the AS doesn't list it` |
| Un refresh non aggiunge mai scope | `never lets a refresh add scopes` |
| URL dei metadati con percorso nell'ordine SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Le credenziali sono associate all'issuer | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Delega utente con PKCE, `resource`, e step-up | `user delegation steps up to notes:write and acts for Alice` |

Se rimuovi il `iss` confronto da `checkAuthorizationResponse` in
`src/client.ts`, i due test RFC 9207 falliscono.

## Cosa non ripete questa versione

Il laboratorio Python tratta anche questi aspetti, che questa versione non include:

- I provider di autenticazione dell'SDK MCP Python rispetto ai fixture
- La registrazione CIMD e DCR dopo lo spostamento del server, e DCR `application_type`
- Le tabelle delle violazioni delle claim ID-JAG e dei criteri dei gruppi IdP
- Un test che invia intestazioni non corrispondenti `Mcp-Method` o `Mcp-Name` come intestazioni. Il
  server delle risorse le controlla, ma nessun test di questa versione invia valori non corrispondenti.
- I controlli di coerenza tra la trascrizione e il README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->