# Proteggere un endpoint MCP

Questa lezione fa riferimento alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Collega un client MCP locale a un server protetto da un token fornito da un issuer.

## Cosa imparerai

Configurare la verifica dei token e distinguere l'autenticazione dall'emissione dei token.

## Prerequisiti

Usa CPython **3.13.17**, **mcp==2.3.0**, e **PyJWT==2.15.1**.
Ti serve un issuer attendibile che possa emettere un token di accesso per questa risorsa locale.
Per la terminologia JWT, RS256 e JWKS, consulta il [laboratorio JWT](../../jwt-lab/python/README.md).

## Configurazione ed esecuzione

Da questa directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Su macOS o Linux, usa `source .venv/bin/activate` e
`[ -e .env ] || cp .env.example .env`Il passaggio di copia conserva un file
`.env` esistente.
Imposta `OAUTH_ISSUER` e `OAUTH_JWKS_URL` sull'issuer attendibile e sull'URL pubblico del relativo set di chiavi
e imposta
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Ottieni da quell'issuer un token di accesso RS256 con audience/e risorsa uguale
a `MCP_RESOURCE` e lo scope esatto `mcp:read`. Inseriscilo in `MCP_ACCESS_TOKEN`.
Fuori dallo sviluppo locale, usa HTTPS per l'issuer e JWKS.

```powershell
python server.py
```

Esegui `python client.py` in un secondo terminale usando lo stesso ambiente.
Il client individua il server moderno e chiama `get_time`, che restituisce
un timestamp con fuso orario UTC. Non eseguire mai il commit di `.env` né usare una chiave API di un provider come
token di accesso MCP.

## Cosa impari

L'SDK ufficiale `TokenVerifier` e `AuthSettings` impongono l'autenticazione,
gli scope esatti e il binding della risorsa. Questa fase usa il
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), che verifica le firme RS256
con JWKS, issuer, audience, le dichiarazioni di identità obbligatorie e la
scadenza. La fase della soluzione richiede `Admin.Write` anziché `mcp:read`.
Non rimangono token fissi né middleware personalizzati per analizzare le intestazioni.

L'SDK pubblica `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Le chiamate non autenticate ricevono 401 con `WWW-Authenticate` e un riferimento ai metadati
. I token validi privi dello scope richiesto ricevono 403.
Richiedere un token per la risorsa esatta è conforme a RFC 8707.
Questo esempio usa un token esistente; non mostra l'accesso interattivo
il consenso o PKCE.

Esegui i [test Python condivisi](../../../../tests/python/README.md) dalla
radice del repository. Usano un issuer JWKS locale, solo per i test, con firme RSA reali,
non un verificatore che aggira i controlli. L'integrazione con un issuer esterno richiede
credenziali e un issuer attendibile.

Schema di riferimento: [autorizzazione dell'SDK ufficiale](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Verifica la tua comprensione

Questo esempio emette token di accesso? No. Convalida i token provenienti da un issuer considerato
attendibile.

## Risoluzione dei problemi

Se il client non riesce a connettersi, verifica che il server sia in esecuzione sulla porta 8000.
In caso di errore 401 o 403, verifica che issuer, audience e scadenza del token, e che lo `mcp:read`
scope corrisponda alle impostazioni. Non condividere il token né i log che lo contengono.

## Riepilogo

Il server verifica un token fornito da un issuer prima di gestire la richiesta.

## Prossimi passi

Continua con la [soluzione di autenticazione](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->