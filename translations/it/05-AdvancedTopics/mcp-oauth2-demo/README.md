# Saluto MCP protetto da OAuth

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
e MCP Java SDK 2.2.0. Trova la versione di Spring Boot in [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Fase 3 · Intermedio · Durata stimata: 60–120 minuti**, esclusi configurazione,
download e provisioning cloud. Completa prima [il modulo 02 sulla sicurezza](../../02-Security/README.md)
e [l'autenticazione semplice](../../03-GettingStarted/11-simple-auth/README.md).

OAuth consente a un client di ottenere un token di accesso per una risorsa protetta. Qui la
risorsa è l'endpoint MCP e il pubblico del token identifica tale
endpoint. Questo esempio usa il flusso delle credenziali client per un programma che agisce
per conto proprio; non mostra un utente che effettua l'accesso.
Il token di accesso è un JSON Web Token (JWT): un insieme di attestazioni firmate, tra cui
l'emittente, il pubblico previsto e le autorizzazioni. Un ambito specifica un'autorizzazione
richiesta dal client.

L' **emittente** è il server di autorizzazione che rilascia il token. Un
**token bearer** viene presentato da un client per accedere alla risorsa prevista,
quindi va mantenuto segreto. I metadati della risorsa protetta indicano al client quale
risorsa è protetta e dove trovare il relativo server di autorizzazione.

> [!WARNING]
> Questo è un esempio didattico locale da macchina a macchina, non un provider di identità
> per la produzione. Client e token sono archiviati in memoria e le chiavi di firma cambiano
> all'avvio. Non distribuire mai un segreto client condiviso o incluso nel codice sorgente.

## Cosa imparerai

- Rilasciare un token di accesso con il flusso delle credenziali client OAuth.
- Individuare i metadati della risorsa protetta usando RFC 9728.
- Richiedere un token per la risorsa MCP usando il parametro di `resource` RFC 8707.
- Convalidare l'emittente, il pubblico e l' `mcp.access` ambito del JWT nelle richieste MCP.
- Chiamare un vero strumento MCP usando l'SDK ufficiale e l'autenticazione bearer.

Lo `hello` strumento MCP è disponibile all'indirizzo `/mcp`. Non ci sono sessioni né handshake all'avvio.
L'SDK fornisce metadati per ogni richiesta e intestazioni HTTP.

## Configurazione

Apri PowerShell in `05-AdvancedTopics\mcp-oauth2-demo`. Imposta
`OAUTH_CLIENT_SECRET` su un valore locale univoco, senza inserirlo nel codice sorgente
né nella cronologia della shell. Immetti il valore quando richiesto:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` elenca le impostazioni;
Spring Boot non carica automaticamente i file `.env` .

```powershell
mvn clean verify
```

I test forniscono un segreto locale effimero, avviano una porta locale casuale, ottengono
un token e usano l'SDK ufficiale per individuare e chiamare lo strumento di saluto.
Non vengono usate credenziali Azure né provider di autorizzazione esterni.
La compilazione dovrebbe terminare con `BUILD SUCCESS`. Se Maven o Java non vengono trovati,
installa le versioni elencate sopra e riapri il terminale; se la compilazione non riesce,
leggi il primo errore di Maven prima di eseguire il comando del server.

## Esecuzione locale

Da questa directory, con `OAUTH_CLIENT_SECRET` impostato:

```powershell
mvn spring-boot:run
```

Il servizio si associa a `127.0.0.1:8081`. Il trasporto MCP consente solo intestazioni Host e Origin
di loopback. Se manca il token bearer, viene restituito 401 con una
`WWW-Authenticate` richiesta di autenticazione che rimanda ai metadati della risorsa protetta:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

In un altro terminale PowerShell, imposta lo stesso valore locale `OAUTH_CLIENT_SECRET`,
e poi richiedi un token senza scriverlo in un file:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Il server di autorizzazione rifiuta indicatori di risorsa mancanti o diversi.
Il server delle risorse accetta solo JWT firmati con la chiave di questa demo, con l'
emittente configurato, la risorsa MCP come pubblico e l'ambito richiesto.

`OAuthMcpProtocolTest.java` mostra come allegare il token a ogni richiesta dell'
SDK ufficiale:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Chiama `client.discover()`, `client.tools().list()`, poi
`client.tool("hello").arguments(Map.of()).call()`. Il saluto è
`Hello from MCP OAuth2 Demo!`; il risultato dello strumento contiene `resultType: "complete"`.
Risorse e prompt sono vuoti.

Con lo stesso `$token`in memoria, verifica il saluto tramite Inspector:
Questo passaggio facoltativo richiede Node.js **26.14.0** e l'accesso alla rete per ottenere
il pacchetto Inspector specificato.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Specifica esplicitamente l'era del protocollo e non inserire il token nei file o nel
controllo del codice sorgente. `--stored-auth-only` impedisce un accesso interattivo imprevisto; questo
comando fornisce direttamente il token bearer invece di usare OAuth tramite browser.
Aspettati `Hello from MCP OAuth2 Demo!` in un risultato dello strumento completato. Se ricevi un
401, verifica che il server sia in esecuzione, che entrambi i terminali usino lo stesso segreto
e che il token sia stato richiesto per `http://127.0.0.1:8081/mcp`. Arresta il server
con Ctrl+C al termine.

## Verifica la tua comprensione

Perché qui non è sufficiente un token di accesso destinato a un'altra API? Il server
controlla il pubblico del token confrontandolo con la propria risorsa MCP. L'esempio locale
convalida questo confine, ma non configura un servizio di identità per la produzione.

## Container

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Il container usa Java 25. La porta host pubblicata è accessibile solo tramite loopback.
L'esecuzione nel container è separata dai test Maven. Avviala nel terminale
in cui `OAUTH_CLIENT_SECRET` è ancora impostata e interrompila con Ctrl+C.

Dopo l'esercizio locale o facoltativo nel container, cancella le variabili e
l'impostazione dell'ambiente in ogni terminale PowerShell:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Accesso in produzione e interattivo

Per i client interattivi, usa un server di autorizzazione OAuth 2.1 esterno con
codice di autorizzazione e PKCE, verifica dell'emittente, chiavi persistenti, token
a breve scadenza vincolati alla risorsa e credenziali gestite. Le credenziali client di questo esempio
non implementano l'accesso tramite browser, PKCE, CIMD o DCR.
La registrazione dinamica dei client (DCR) registra un client presso un server di
autorizzazione. Questa demo non inoltra al server MCP i token del provider del modello.
PKCE lega un codice di autorizzazione al client che lo ha richiesto; il metodo S256
genera una challenge usando la funzione hash SHA-256. CIMD
(Documenti di metadati dell'ID client) descrive un client tramite metadati pubblicati.
La [lezione su Entra](../mcp-security-entra/README.md) spiega più dettagliatamente il flusso
interattivo.

Se modifichi l'indirizzo locale, configura `DEMO_OAUTH_ISSUER` e
`DEMO_OAUTH_RESOURCE` in modo coerente con la richiesta del token e i metadati, e
rivedi le allowlist HTTP. Non esporre questo server di autorizzazione in-process
come servizio di produzione. I flussi con Entra ID reale, provider esterni, distribuzione su Azure
e container restano verifiche separate che dipendono dalle credenziali.

Consulta i [requisiti di autorizzazione aggiornati](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Prossimi passi

**Precedente:** [autenticazione semplice](../../03-GettingStarted/11-simple-auth/README.md) ·
**Successivo:** [Microsoft Entra ID e autorizzazione MCP](../mcp-security-entra/README.md).
La [progettazione della distribuzione su Azure](./apimoauth.md) è un ripasso avanzato facoltativo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->