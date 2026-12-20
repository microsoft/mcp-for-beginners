# Verifica dei token di accesso OAuth con ambito

Questa lezione si basa sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esegui un server MCP locale che accetta token con ambito provenienti da un emittente attendibile.

## Cosa imparerai

Verificare la firma e le dichiarazioni di un token e richiedere un ambito specifico.

## Prerequisiti

Usa CPython **3.13.17**, **mcp==2.3.0**, e **PyJWT==2.15.1**.
Serve un emittente attendibile che possa emettere un token di accesso per questa risorsa locale.
Per la terminologia JWT, RS256 e JWKS, consulta il
[laboratorio JWT](../../code/jwt-lab/python/README.md).

## Configurazione ed esecuzione

Da questa directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Su macOS o Linux, usa `source .venv/bin/activate` e
`[ -e .env ] || cp .env.example .env`. La procedura di copia non sovrascrive un eventuale
`.env` file esistente.
Imposta `OAUTH_ISSUER`, `OAUTH_JWKS_URL`e `MCP_RESOURCE` per il tuo server di autorizzazione attendibile
e l'endpoint locale. La risorsa deve essere
`http://127.0.0.1:8000/mcp` per questo comando di avvio.
Ottieni un token di accesso con quella risorsa/come audience e l'ambito esatto
`Admin.Write`; imposta `MCP_ACCESS_TOKEN`. Il verificatore richiede `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, e una stringa `scope` separata da spazi.
Mantieni la configurazione dell'emittente coerente con l'URL esatto dell'emittente del token.
Usa HTTPS per l'emittente e JWKS al di fuori dello sviluppo locale.

```powershell
python server.py
```

In un altro terminale con lo stesso ambiente, esegui `python client.py`.
Il risultato include l'ora corrente con uno scarto di `+00:00` rispetto a UTC.
Non eseguire mai il commit di `.env`. `util.py` verifica i token; non genera più
token né scrive credenziali in `.env`.

## Cosa impari e cosa verifichi

Il server convalida le firme RS256 tramite l'URL JWKS configurato,
l'emittente, l'audience, la scadenza, le dichiarazioni di identità e l'appartenenza esatta all'ambito.
L'SDK `AuthSettings(validate_token_resource=True)` aggiunge il vincolo della risorsa.
L'SDK fornisce metadati delle risorse protette conformi a RFC 9728 e risposte 401 di richiesta di autenticazione;
RFC 8707 vincola i token emessi a questa risorsa.
Il server non inoltra i token di accesso a un altro servizio.

La fase [di base](../../code/basic/python/README.md) condivide questo verificatore, ma
richiede `mcp:read`; questa fase illustra una diversa politica di autorizzazione.
Il [laboratorio JWT](../../code/jwt-lab/python/README.md) spiega le firme, non
l'emissione OAuth. Nessuna delle due fasi sostituisce un vero server di autorizzazione.

Esegui i [test Python condivisi](../../../tests/python/README.md) dalla
directory radice del repository. I test esercitano un vero listener HTTP e un emittente JWKS
di test, intestazioni bearer malformate, firme non valide, errori relativi all'emittente/all'audience/e alla scadenza
e verificano gli errori, i controlli dell'ambito esatto, i metadati, i timestamp UTC e i controlli/di Origin.
Questi test offline non verificano l'integrazione con un emittente esterno né l'accesso interattivo
con login/e PKCE; per questi serve un server di autorizzazione configurato separatamente.

Modello di riferimento: [autorizzazione dell'SDK ufficiale](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Verifica la tua comprensione

Questo server emette token? No. Convalida i token di accesso provenienti da un server di autorizzazione
configurato.

## Risoluzione dei problemi

Se il client non riesce a connettersi, verifica che il server sia in esecuzione sulla porta 8000.
In caso di errore 401 o 403, verifica che l'emittente, l'audience, la scadenza e
`Admin.Write` corrispondano alle impostazioni. Non condividere il token né i log che lo contengono; proteggi
lo.

## Riepilogo

Il server convalida i token forniti dall'emittente e applica l'ambito richiesto.

## Prossimi passi

Continua con [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->