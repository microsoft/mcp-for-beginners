# Autorizzazione Microsoft Entra ID e MCP

Questa lezione si basa sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gli esercizi Python locali usano Python **3.13.17**, `mcp` **2.3.0**, e
`azure-identity` **1.27.0**. L'esempio protetto
[esempio Java](../mcp-oauth2-demo/README.md) usa Java **25.0.5.1+2**,
Spring AI **2.1.0**, e MCP Java SDK. **2.2.0**.

**Fase 3 · Intermedio · Durata stimata 60–120 minuti**, senza includere la configurazione,
i download e il provisioning cloud. Completa prima [Sicurezza del modulo 02](../../02-Security/README.md),
[autenticazione semplice](../../03-GettingStarted/11-simple-auth/README.md),
e la [lezione OAuth locale](../mcp-oauth2-demo/README.md).

Microsoft Entra ID è un provider di identità. Emette token che un server MCP configurato separatamente
può convalidare; la sola registrazione di un'applicazione non
protegge un endpoint.

Il flusso seguente usa questi termini:

| Termine | Significato |
| --- | --- |
| Issuer | Il server di autorizzazione che ha emesso un token |
| Audience | La risorsa a cui è destinato il token |
| Scope o ruolo | Un'autorizzazione richiesta o concessa per un'operazione |
| JWT | Un JSON Web Token contenente claim firmati, come issuer e audience |
| OIDC | OpenID Connect, un livello di identità basato su OAuth |
| SSRF | Falsificazione di richieste lato server, in cui si induce un server a recuperare una destinazione non prevista |
| PKCE | Proof Key for Code Exchange, che associa un codice di autorizzazione al client che lo ha richiesto |
| CIMD | Client ID Metadata Documents, un modo per pubblicare informazioni di registrazione del client |
| DCR | Dynamic Client Registration, un meccanismo di registrazione deprecato nella specifica MCP attuale |

## Obiettivi di apprendimento

- Distinguere i client OAuth pubblici e riservati dai server MCP.
- Pianificare le registrazioni Entra per una risorsa MCP remota.
- Convalidare audience, issuer, scope e ruoli dell'applicazione per ogni operazione.
- Separare l'autorizzazione MCP dalle credenziali Foundry downstream.
- Testare i confini dell'autorizzazione locale prima di un deployment che richiede credenziali.

## Ruoli e flusso

Il server MCP è una risorsa protetta. Il client MCP ottiene un token di accesso
per quella risorsa. Entra ID è il provider esterno di identità e autorizzazione;
il modello non è nessuno di questi componenti.

Un'applicazione desktop o browser è in genere un client **pubblico**, indipendentemente dal fatto che il suo
server MCP sia locale o remoto. Non può archiviare in sicurezza un segreto client.
Un daemon con credenziali protette è un client **riservato**. La posizione del server
da sola non determina il tipo di client.

Per un client HTTP interattivo:

1. Leggi la challenge 401 del server e i metadati della risorsa protetta RFC 9728.
2. Individua il server di autorizzazione selezionato tramite metadati OAuth/OIDC convalidati.
3. Usa un client preregistrato o CIMD, se il provider lo supporta.
4. Richiedi il flusso authorization code con PKCE S256, protezione dello state e l'indicatore
   RFC 8707 `resource` per questa risorsa MCP.
5. Prima di riscattare il codice, confronta qualsiasi issuer presente nella risposta di autorizzazione
   `iss` esattamente con l'issuer registrato. Se i metadati dichiarano il supporto dell'issuer, rifiuta un
   supporto, rifiuta l'assenza di `iss` anche.
6. Includi lo stesso indicatore di risorsa nella richiesta del token.
7. Invia il token di accesso vincolato all'audience in ogni richiesta HTTP MCP.

Non normalizzare l'issuer di una risposta di autorizzazione prima del confronto.
Archivia le credenziali associate al server di autorizzazione che le ha emesse, non solo al
nome visualizzato del server. DCR è deprecato; se lo mantieni per compatibilità,
usa quello corretto `application_type` e una registrazione vincolata all'issuer.

Le registrazioni di app Entra e i parametri dei token supportati dipendono dal
tenant e dal flusso selezionato. Convalida l'integrazione in base alle linee guida
attuali di Entra e MCP; non dichiarare la conformità al protocollo solo perché funziona un
token bearer OAuth generico.

## Configura con attenzione una risorsa remota

Registra un'applicazione risorsa ed esponi autorizzazioni delegate con ambito ristretto
e/o ruoli dell'applicazione. Registra separatamente il client con il tipo
pubblico/o riservato appropriato e URI di reindirizzamento esatti. Usa un issuer attendibile specifico del
tenant, a meno che tu non abbia implementato e
testato esplicitamente una policy di attendibilità multi-tenant.

Il server della risorsa deve convalidare la firma JWT usando le chiavi attendibili dell'issuer,
l'issuer, l'audience prevista, i claim temporali e gli scope o ruoli
richiesti da ogni strumento. Accettare qualsiasi token proveniente da un tenant noto è
insufficiente. Memorizza le chiavi nella cache in modo sicuro e supporta la rotazione; non disattivare la convalida della firma
o della scadenza quando il recupero dei metadati non riesce.

Pubblica metadati corretti della risorsa protetta e una challenge utile tramite
l'applicazione MCP o il gateway. La sola registrazione di un'app Entra
non pubblica metadati RFC 9728 per l'endpoint MCP.

## Controlli di trasporto e dell'applicazione

Espone gli endpoint remoti tramite HTTPS. Per HTTP locale, esegui il binding su `127.0.0.1` e
convalida Host e Origin usando allowlist esplicite per mitigare il DNS
rebinding. Considera il recupero dei metadati OAuth/CIMD come un confine SSRF, includendo i controlli su
reindirizzamenti e nuova risoluzione DNS.

Non inoltrare a MCP un token Foundry o Graph in ingresso, né inviare invariato un token MCP
a una risorsa downstream. Ottieni credenziali downstream autorizzate separate.
Se agisci da proxy OAuth, applica il consenso dell'utente per ogni client
prima del flusso upstream; un cookie di consenso upstream esistente non è sufficiente.

MCP è stateless: i metadati del client non costituiscono un'identità. Quando un'applicazione memorizza
stato tra le richieste, associa l'accesso al chiamante convalidato e verifica nuovamente
l'autorizzazione a ogni utilizzo. La [checklist di sicurezza](../mcp-security/README.md)
della Fase 5 approfondisce handle e richieste con più round trip.

## Metti in pratica il confine di autorizzazione

Usa [l'esempio di saluto MCP protetto da OAuth](../mcp-oauth2-demo/README.md) per imparare a gestire metadati,
token vincolati alla risorsa, issuer/e applicazione dell'audience, oltre alle chiamate moderne agli strumenti.
Il suo server di autorizzazione in-process è un fixture locale machine-to-machine,
**non Entra ID**, e non implementa PKCE per browser o CIMD.

Il [bridge Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
usa `DefaultAzureCredential` per la connessione cloud separata e un
client MCP moderno ufficiale per un processo secondario locale. I suoi test simulano Foundry
e verificano i confini di approvazione e pulizia senza credenziali.

L'esercizio locale non copre l'accesso live a Entra, il consenso del tenant, l'individuazione di
server di autorizzazione esterni o il deployment Azure. Per questi aspetti servono un
tenant e risorse configurati. Completa questi test prima di descrivere un
deployment come protetto da Entra ID.

## Esercizio

Documenta l'issuer previsto, l'URI della risorsa MCP/e l'audience, gli scope delegati o i
ruoli dell'applicazione, l'URI di reindirizzamento e il tipo di client. Verifica issuer errato, audience errata, token scaduto, scope mancante, metadati modificati e consenso negato.
Non incollare mai token reali nel codice sorgente, nei notebook, nei fixture di test o nel testo delle segnalazioni.
Per un controllo locale, consulta di nuovo il

comando `mvn clean verify` dell'esempio OAuth.
I suoi test dovrebbero terminare con `BUILD SUCCESS` e dimostrare un'autorizzazione vincolata alla risorsa
senza un tenant Entra. Se un controllo locale non riesce, consulta l'errore Maven
e le istruzioni di risoluzione dei problemi della lezione OAuth prima di proseguire.

## Verifica la comprensione

Un token valido del tuo tenant autorizza automaticamente ogni strumento MCP?
No. Il server deve anche convalidare l'audience prevista e verificare gli scope
o i ruoli richiesti per ogni operazione. L'esercizio locale non verifica un
deployment Entra live.

## Riferimenti

- [Autorizzazione MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Procedure consigliate per la sicurezza MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Piattaforma Microsoft Identity](https://learn.microsoft.com/entra/identity-platform/)
- [Autenticazione Entra di Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Prossimi passi

**Precedente:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Successivo:** [test delle implementazioni MCP](../../03-GettingStarted/08-testing/README.md),
e poi il deployment.
Rivedi [integrazione con gli agenti Foundry](../mcp-foundry-agent-integration/README.md)
nella Fase 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->