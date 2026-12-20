# Pianificare una distribuzione MCP protetta da OAuth con Azure

Questa lezione si basa su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps ospita il container; Azure API Management (APIM) è il
gateway davanti al suo endpoint MCP.

**Fase 5 · Avanzato · Durata stimata: 60–120 minuti**, esclusi configurazione, download,
e provisioning cloud. Completare prima [Modulo 02 sulla sicurezza](../../02-Security/README.md),
la [lezione OAuth locale](README.md), e [Modulo 09](../../09-CaseStudy/README.md).
APIM è un gateway che può autenticare e instradare le richieste prima che raggiungano
il backend; non sostituisce i controlli di autorizzazione del backend.
Condivisione delle risorse tra origini diverse (CORS) controlla quali origini del browser possono leggere
le risposte; non sostituisce l'autorizzazione.
OpenID Connect (OIDC) è un livello di identità basato su OAuth.

> [!IMPORTANT]
> Questa appendice è una lista di controllo per la progettazione di una distribuzione, non una procedura di distribuzione Azure testata. La
> demo locale, rimasta invariata, non è
> pronta per l'accesso pubblico. I test locali non hanno utilizzato alcuna Container App, policy APIM, provider di identità
> esterno né credenziali cloud.

## Cosa imparerai

- Individuare la risorsa MCP pubblica e l'emittente del server di autorizzazione.
- Descrivere i controlli richiesti al gateway e al backend.
- Pianificare i test di accettazione prima di considerare una distribuzione pronta per la produzione.

## Versioni di destinazione e sorgente testata

| Componente | Destinazione |
|---|---|
| Specifiche MCP | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Vedi [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js per Inspector | 26.14.0 |

Inizia con le istruzioni per [la configurazione locale e Inspector](README.md). L'effettiva
implementazione, anziché un secondo esempio di configurazione, è il riferimento:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) registra
  lo strumento di saluto e le allowlist Host per loopback/e Origin.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  separa i filtri del server di autorizzazione e del server delle risorse, pubblica
  i metadati della risorsa protetta e convalida l'emittente, il pubblico della risorsa e l'ambito.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) definisce
  l'emittente, la risorsa e la porta locali.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  verifica l'emissione locale dei token, i metadati, le chiamate MCP autenticate e
  i casi di rifiuto del trasporto.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  verifica la configurazione del client e rifiuta emittenti e pubblici JWT errati.

Questi test non dimostrano che un gateway mantenga lo stesso comportamento.
Questo esercizio non fornisce una policy APIM distribuibile.

## Scegliere la risorsa pubblica e l'emittente

L' **emittente** identifica il server di autorizzazione che firma i token.
Il **pubblico della risorsa** identifica l'API a cui un token può accedere. Un ID client
identifica l'applicazione chiamante; non è il pubblico della risorsa MCP.

Ad esempio, i seguenti valori sono segnaposto di progettazione, non endpoint distribuiti:

| Impostazione | Esempio | Accordo richiesto |
|---|---|---|
| Risorsa MCP pubblica | `https://mcp.example.com/mcp` | Parametro `resource` del client, pubblico JWT, controllo del pubblico APIM e controllo del pubblico del backend |
| Emittente del server di autorizzazione | `https://login.example.com/tenant` | Metadati del provider, emittente JWT, fiducia di APIM e fiducia del backend |
| Autorizzazione richiesta | `mcp.access` | Autorizzazioni del token e regole di autorizzazione sia del gateway/sia del backend |
| Metadati della risorsa protetta | Un URL HTTPS pubblico annunciato dalla challenge MCP | Il campo `resource` dei metadati è la risorsa MCP pubblica; `authorization_servers` indica l'emittente attendibile |

Usa l'URI della risorsa MCP pubblica come audience anche quando APIM raggiunge un
hostname privato diverso del backend. Mantieni coerenti questi valori anziché
indebolire la convalida accettando un ID client o il token di un'API non correlata.

L'esempio usa il flusso di credenziali client locale, un registro client in memoria
e chiavi di firma generate all'avvio. Modificare `DEMO_OAUTH_ISSUER` o
`DEMO_OAUTH_RESOURCE` cambia gli indirizzi della demo; non integra un provider di identità esterno, non rende persistenti le chiavi né configura la fiducia per la produzione.
Per la produzione, implementa e convalida un'integrazione dedicata con il server di autorizzazione

e la rotazione persistente delle chiavi e la gestione delle credenziali prima della
distribuzione. I client interattivi richiedono il flusso del codice di autorizzazione OAuth 2.1 con
PKCE, la convalida dell'emittente della risposta di autorizzazione e gli attuali requisiti di
registrazione dei client; è preferibile CIMD rispetto a DCR, ormai deprecato. La demo locale
machine-to-machine non implementa questi flussi interattivi. Segui i
requisiti MCP di autorizzazione attuali
[requisiti di autorizzazione MCP attuali](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Preparare il perimetro di Container App

Usa un'app container autonoma per questo server Java personalizzato. Ospitare un container
non aggiunge né aggiorna automaticamente l'autorizzazione MCP.

1. Compila e verifica il progetto localmente usando il [README](README.md), quindi
   compila il [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) in un ambiente con Docker. L'esecuzione del container
   non è inclusa nei test Maven locali.
2. Pianifica una porta di destinazione per l'ingress pari a **8081**, corrispondente a questo esempio. Il valore predefinito
   `SERVER_ADDRESS=127.0.0.1` non è raggiungibile tramite l'inoltro delle porte del container.
   Il binding all'interno del container su `SERVER_ADDRESS=0.0.0.0` è necessario per l'
   ingress, ma non rende l'applicazione pronta per l'uso pubblico.
3. Mantieni il validatore degli header dell'SDK. Sostituisci le allowlist valide solo in locale con
   valori Host del backend espliciti e verificati, e con valori/Host del gateway e Origin del browser approvate
   per la topologia scelta. Non rimuovere la convalida né usare wildcard senza restrizioni
   per far funzionare l'instradamento. Considera attendibili gli header inoltrati solo dal
   gateway che controlli.
4. Preferisci un backend privato raggiungibile da APIM oppure limita l'ingress del backend
   alla rete del gateway previsto. Non rendere Container App pubblicamente
   raggiungibile solo per semplificare la configurazione del gateway.
5. Richiedi HTTPS al perimetro pubblico e convalida i certificati TLS del backend.
   Archivia le credenziali in segreti gestiti o in Key Vault, non nei livelli dell'immagine,
   nei comandi o nei file sorgente.
6. Risolvi la persistenza delle chiavi e l'integrazione con il provider prima di aggiungere repliche.
   Le chiavi di firma per processo della demo, rimasta invariata, non costituiscono un servizio di identità condiviso
   e cambiano al riavvio.

Per le opzioni di hosting e ingress supportate, consulta
[MCP su Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
e [ingress di Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Configurare il perimetro APIM

Usa APIM per proteggere e instradare l'endpoint HTTP MCP esistente. Non presumere
che l'attivazione di una funzionalità MCP gestita aggiorni il protocollo del backend.

**Convalidare su entrambi i perimetri.** Configura una policy di convalida dei token
appropriata per verificare la firma attendibile, l'emittente, la scadenza, il pubblico MCP pubblico
e l'autorizzazione richiesta prima di instradare le richieste degli strumenti. Usa il formato effettivo
dell'ambito o dell'attestazione delle autorizzazioni dell'applicazione del provider. Mantieni attive la convalida JWT e quella delle
autorizzazioni nel backend anche quando APIM convalida la stessa richiesta.

La policy di `validate-jwt` APIM può usare un documento di individuazione OpenID Connect di un provider
per individuare le chiavi di firma. Usa i metadati supportati dal provider effettivo
e la configurazione di rotazione delle chiavi. Questa demo non abilita l'individuazione OIDC:
non presumere che `/.well-known/openid-configuration` sia presente e non confondere l'individuazione del
server di autorizzazione con i metadati della risorsa protetta MCP.

**Mantenere accessibile l'individuazione.** Instrada i metadati della risorsa protetta senza
richiedere il token di accesso che i client stanno cercando di ottenere. Mantieni la challenge 401
`WWW-Authenticate` e il relativo URL `resource_metadata` . La challenge
e i metadati devono contenere URL HTTPS pubblici raggiungibili, non indirizzi di loopback o
indirizzi privati del container. Se APIM rifiuta una richiesta prima che raggiunga
il backend, la risposta 401 di APIM deve fornire la challenge dei metadati appropriata.
Mantieni l'individuazione del server di autorizzazione e gli endpoint dei token fuori dal requisito
del token di accesso per il percorso degli strumenti MCP; l'endpoint dei token richiede comunque
l'autenticazione client del relativo provider.

La demo locale combinata crea la propria challenge dei metadati usando l'emittente locale
perché entrambi i ruoli condividono un'origine. Separare il server di autorizzazione
dalla risorsa MCP richiede di adattare questa logica e testarla tramite
il gateway; modificare soltanto le proprietà degli indirizzi non basta.

**Mantenere il protocollo.** Inoltra le richieste POST `/mcp`, il corpo JSON, compreso
per richiesta `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, e gli header
di negoziazione dei contenuti richiesti. Mantieni gli errori JSON-RPC e le risposte POST in streaming
senza sostituirli con HTML di accesso, accumulare gli aggiornamenti fino al
completamento o imporre un timeout inadeguato. Non aggiungere un handshake all'avvio,
un header di sessione o un trasporto GET riprendibile. Non condividere nella cache i risultati MCP
autenticati tra chiamanti.

**Non inoltrare token non pertinenti.** Lo stesso token bearer associato alla risorsa MCP
può attraversare APIM verso il proprio backend MCP, dove viene convalidato nuovamente.
Questo è l'inoltro del gateway per un'unica risorsa logica, non il permesso di accettare
un token emesso per un'altra API o di inoltrarlo a un servizio downstream. Ottieni
credenziali autorizzate separatamente e indirizzate correttamente per le chiamate downstream.
Non disabilitare mai la convalida del backend né sostituire i controlli del pubblico per fare in modo che un token venga
accettato.

Consulta [proteggere l'accesso MCP in APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
e il [riferimento della policy validate-jwt](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Lista di controllo per l'accettazione della distribuzione

Esegui questi controlli sul gateway pubblico e registra i comandi effettivi
e i relativi output prima di descrivere la distribuzione come funzionante:

- Un token mancante restituisce 401 con una challenge raggiungibile per i metadati della risorsa protetta;
  i metadati identificano la risorsa pubblica e l'emittente attendibile.
- Emittente, pubblico o autorizzazioni errati, token scaduti e firme non valide
  vengono rifiutati sia da APIM sia dal backend. Nessun percorso alternativo aggira i controlli.
- Un client autorizzato che usa il protocollo attuale individua il server, elenca e chiama
  `hello`, e riceve il saluto previsto tramite APIM.
- Le risposte non elaborate mantengono `resultType`; le versioni non supportate vengono rifiutate;
  le protezioni di/Origin, Host e il comportamento limitato alle richieste POST restano efficaci.
- Lo streaming, se usato, mantiene gli aggiornamenti e il completamento. La memorizzazione nella cache del gateway,
  CORS, le policy di errore e i timeout non alterano il contratto MCP.
- I test di riavvio, rotazione delle chiavi di firma e replica mantengono il comportamento di
  autorizzazione previsto senza esporre token nei log.

I risultati locali di Java e Inspector si applicano solo all'esempio locale; non
dimostrano il comportamento della distribuzione Azure. Verifica le risorse Azure, l'instradamento, le policy,
la fiducia nel provider e i costi di distribuzione rispetto alla tua distribuzione configurata.

## Verifica e passaggio successivo

Se un gateway convalida un token, il backend può saltare i propri controlli del pubblico e
delle autorizzazioni? No. Applica e verifica l'autorizzazione su entrambi i perimetri.
Questa appendice è un esercizio di progettazione, non una procedura di distribuzione. Torna all'
[indice degli argomenti avanzati](../README.md) per scegliere un altro argomento della Fase 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->