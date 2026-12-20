# Riferimento rapido sulla sicurezza di MCP

Questa lezione si basa sulla [specifica MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Livello:** Riferimento intermedio. **Tempo stimato:** 30 minuti, esclusa la
configurazione.

**Prerequisiti:** Completa prima la [lezione sulla sicurezza](./README.md) . Un
Il **pubblico** identifica il servizio a cui è destinato; il suo **ambito**
indica un'operazione consentita. Consulta i [termini avanzati](./README.md#terms-for-the-advanced-references)
per la terminologia relativa a OAuth e alle richieste.

## Obiettivi di apprendimento

Dopo aver letto questo riferimento, sarai in grado di:

- Individuare i controlli di autenticazione, autorizzazione e gestione degli input per uno strumento.
- Spiegare perché un handle di stato o un filtro dei contenuti non concede autorizzazioni.

## Come usare questo riferimento

Per una prima revisione, concentrati sui controlli obbligatori, sulla convalida degli input,
sull'autenticazione e sullo stato dell'applicazione. Le sezioni rimanenti sono idee
facoltative per distribuzioni più complesse, non un elenco di prodotti da installare.
Ad esempio, se uno strumento legge un file, verifica che il chiamante possa leggere quel file
e che il percorso risolto rimanga all'interno della directory consentita.

**Verifica:** Un handle di file imprevedibile è sufficiente per autorizzare la lettura?
No. Verifica il chiamante e il suo accesso a quel file specifico a ogni richiesta.
Usa il [riferimento ai controlli](./mcp-security-controls.md) per un'analisi più approfondita.

Questa guida completa illustra le migliori pratiche essenziali di sicurezza per
l'implementazione di sistemi Model Context Protocol (MCP) basati sulla
**specifica MCP 2026-07-28** e sugli standard di settore attuali. Queste
pratiche affrontano sia i problemi di sicurezza tradizionali sia le minacce specifiche dell'IA
proprie delle distribuzioni MCP.

Usa la [specifica `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/),
[requisiti di autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
e le [indicazioni ufficiali sulla sicurezza](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
come fonte dei requisiti del protocollo.

## Modello delle richieste attuale

Invia la versione del protocollo riservata, l'identità del client e le funzionalità
`_meta` in ogni richiesta. HTTP richiede anche `MCP-Protocol-Version`,
`Mcp-Method`e `Mcp-Name` per le operazioni denominate. Usa `server/discover`;
non esiste un handshake né una sessione di protocollo. Convalida Host e Origin prima
dell'instradamento. Usa `resultType` e indicazioni di cache private per i dati dipendenti dal chiamante.

Usa MRTR per input aggiuntivi, riautorizza ogni nuovo tentativo e associa gli elementi protetti
`requestState` al rispettivo principal, all'operazione e alla scadenza. Considera output degli strumenti e
testo delle risorse come dati non attendibili. Per lo stato dell'applicazione, usa argomenti espliciti e handle
associati al principal, non una connessione. Consulta la
[lista di controllo completa del modello delle richieste](./README.md#secure-the-current-request-model)
e l' [esempio di autorizzazione](./samples/cimd-dcr-auth/README.md).

## Requisiti di sicurezza critici

### Controlli di sicurezza obbligatori (Requisiti MUST)

1. **Convalida dei token**: I server MCP **MUST NOT** accettare token che non siano stati emessi esplicitamente per il server MCP stesso
2. **Verifica dell'autorizzazione**: I server MCP che implementano l'autorizzazione **MUST** verificare TUTTE le richieste in ingresso
3. **Consenso dell'utente**: I server proxy MCP che usano ID client statici di terze parti **MUST** ottenere il consenso esplicito per ogni client MCP prima di inoltrare un flusso di autorizzazione
4. **Sicurezza degli handle di stato**: I server MCP **MUST NOT** considerare il possesso di un
	handle di stato dell'applicazione come autenticazione e **MUST** autorizzare ogni
	richiesta che lo utilizza

## Pratiche di sicurezza fondamentali

### 1. Convalida e sanificazione degli input
- **Convalida degli input**: Convalida gli argomenti degli strumenti in base agli schemi e alle regole aziendali. Considera non attendibili i contenuti recuperati; la sola convalida non può impedire ogni prompt injection.
- **Applicazione degli schemi dei parametri**: Implementa una convalida rigorosa dello schema JSON per tutti i parametri degli strumenti e gli input API
- **Filtraggio dei contenuti**: Usa strumenti di rilevamento come Microsoft Prompt Shields e Azure Content Safety, se opportuno; un esito positivo non garantisce che il contenuto sia sicuro
- **Sanificazione dell'output**: Convalida e sanifica tutti gli output del modello prima di presentarli agli utenti o ai sistemi a valle

### 2. Eccellenza nell'autenticazione e nell'autorizzazione  
- **Provider di identità esterni**: Delega l'autenticazione a provider di identità consolidati (Microsoft Entra ID, provider OAuth 2.1) anziché implementare un'autenticazione personalizzata
- **Registrazione dei client**: Preferisci i Client ID Metadata Documents o la preregistrazione; usa la Dynamic Client Registration, deprecata, solo per compatibilità
- **Individuazione OAuth**: Pubblica i metadati delle risorse RFC 9728 e una
  `resource_metadata` challenge. Includi RFC 8707 `resource` sia nelle
  richieste di autorizzazione sia in quelle di token
- **PKCE e convalida della risposta**: Usa S256. Convalida un RFC 9207 `iss`
  presente mediante confronto esatto prima dello scambio del token, anche senza annuncio;
  rifiuta un `iss` mancante quando il supporto è stato annunciato
- **Credenziali associate all'issuer**: Associa registrazioni e token all'issuer;
  effettua una nuova registrazione quando cambi server di autorizzazione
- **Recupero dei metadati**: Applica i controlli di identità CIMD/convalida dei reindirizzamenti e SSRF
  agli indirizzi risolti, ai reindirizzamenti, alle modifiche DNS, alle dimensioni e ai timeout
- **Autorizzazioni granulari**: Implementa autorizzazioni granulari e specifiche per gli strumenti, seguendo il principio del privilegio minimo
- **Gestione del ciclo di vita dei token**: Usa token di accesso di breve durata, con rotazione sicura e convalida corretta del pubblico
- **Autenticazione a più fattori**: Richiedi MFA per l'accesso amministrativo umano; usa credenziali non interattive appropriate per i carichi di lavoro dei servizi

### 3. Protocolli di comunicazione sicuri
- **Sicurezza del livello di trasporto**: Usa HTTPS con una corretta convalida dei certificati
	per le comunicazioni MCP remote su HTTP; usa l'isolamento dei processi e credenziali
	dell'ambiente per i server stdio locali
- **Crittografia end-to-end**: Implementa ulteriori livelli di crittografia per i dati altamente sensibili, in transito e inattivi
- **Gestione dei certificati**: Gestisci correttamente il ciclo di vita dei certificati con procedure di rinnovo automatizzate
- **Applicazione della versione del protocollo**: Usa MCP `2026-07-28`, includi i metadati di versione richiesti
	in ogni richiesta e rifiuta le versioni non supportate

### 4. Limitazione avanzata della frequenza e protezione delle risorse
- **Limitazione della frequenza multilivello**: Applica la limitazione della frequenza per utente, credenziale,
  operazione, strumento e risorsa per prevenire gli abusi
- **Limitazione adattiva della frequenza**: Usa una limitazione della frequenza basata sull'apprendimento automatico, che si adatti ai modelli di utilizzo e agli indicatori di minaccia
- **Gestione delle quote delle risorse**: Imposta limiti adeguati per le risorse computazionali, l'uso della memoria e il tempo di esecuzione
- **Protezione DDoS**: Distribuisci sistemi completi di protezione DDoS e analisi del traffico

### 5. Registrazione e monitoraggio completi
- **Registrazione strutturata degli audit**: Implementa registri dettagliati e consultabili per tutte le operazioni MCP, le esecuzioni degli strumenti e gli eventi di sicurezza
- **Monitoraggio della sicurezza in tempo reale**: Distribuisci sistemi SIEM con rilevamento delle anomalie basato sull'IA per i carichi di lavoro MCP
- **Registrazione conforme alla privacy**: Registra gli eventi di sicurezza rispettando i requisiti e le normative sulla privacy dei dati
- **Integrazione con la risposta agli incidenti**: Collega i sistemi di registrazione ai flussi di lavoro automatizzati di risposta agli incidenti

### 6. Pratiche avanzate di archiviazione sicura
- **Moduli di sicurezza hardware**: Usa archiviazione delle chiavi basata su HSM (Azure Key Vault, AWS CloudHSM) per le operazioni crittografiche critiche
- **Gestione delle chiavi di crittografia**: Implementa rotazione, segregazione e controlli di accesso adeguati per le chiavi di crittografia
- **Gestione dei segreti**: Archivia tutte le chiavi API, i token e le credenziali in sistemi dedicati alla gestione dei segreti
- **Classificazione dei dati**: Classifica i dati in base ai livelli di sensibilità e applica misure di protezione adeguate

### 7. Gestione avanzata dei token
- **Prevenzione del passthrough dei token**: Proibisci esplicitamente i modelli di passthrough dei token che aggirano i controlli di sicurezza
- **Convalida del pubblico**: Verifica sempre che le dichiarazioni audience dei token corrispondano all'identità del server MCP previsto
- **Autorizzazione basata sulle dichiarazioni**: Implementa un'autorizzazione granulare basata sulle dichiarazioni dei token e sugli attributi degli utenti
- **Associazione dei token**: Convalida che i token siano destinati alla risorsa MCP prevista e
	associa lato server gli handle di stato dell'applicazione al principal autenticato

### 8. Stato sicuro dell'applicazione

- **Handle di stato crittografici**: Genera handle opachi e non deterministici
	per lo stato che si estende su più richieste
- **Associazione specifica all'utente**: Associa ogni handle lato server al principal
	autenticato; non fidarti di un ID utente fornito dal client
- **Controlli del ciclo di vita**: Fai scadere e revoca gli handle e definisci come i chiamanti
	possono recuperare da uno stato obsoleto
- **Autorizzazione a ogni richiesta**: Ricontrolla l'autorizzazione ogni volta che viene presentato un
	handle; un handle è un nome, non una credenziale

### 9. Controlli di sicurezza specifici per l'IA
- **Difesa dalla prompt injection**: Distribuisci Microsoft Prompt Shields con tecniche di evidenziazione, delimitatori e marcatura dei dati
- **Prevenzione dell'avvelenamento degli strumenti**: Convalida i metadati degli strumenti, monitora le modifiche dinamiche e verifica l'integrità degli strumenti
- **Convalida dell'output del modello**: Analizza gli output del modello per individuare potenziali fughe di dati, contenuti dannosi o violazioni delle politiche di sicurezza
- **Protezione della finestra di contesto**: Implementa controlli per prevenire attacchi di avvelenamento e manipolazione della finestra di contesto

### 10. Sicurezza dell'esecuzione degli strumenti
- **Sandbox per l'esecuzione**: Esegui gli strumenti in ambienti isolati e containerizzati, con limiti alle risorse
- **Confinamento del filesystem**: Canonicalizza i percorsi e risolvi i link simbolici prima di applicare
  la directory consentita; un parametro di percorso o un URI di risorsa non costituisce un'autorizzazione
- **Separazione dei privilegi**: Esegui gli strumenti con i privilegi minimi necessari e account di servizio separati
- **Isolamento della rete**: Implementa la segmentazione di rete per gli ambienti di esecuzione degli strumenti
- **Monitoraggio dell'esecuzione**: Monitora l'esecuzione degli strumenti per rilevare comportamenti anomali, uso delle risorse e violazioni della sicurezza

### 11. Convalida continua della sicurezza
- **Test di sicurezza automatizzati**: Integra i test di sicurezza nelle pipeline CI/CD con strumenti come GitHub Advanced Security
- **Gestione delle vulnerabilità**: Esegui regolarmente la scansione di tutte le dipendenze, inclusi i modelli di IA e i servizi esterni
- **Test di penetrazione**: Conduci valutazioni di sicurezza regolari rivolte specificamente alle implementazioni MCP
- **Revisioni del codice per la sicurezza**: Rendi obbligatorie le revisioni di sicurezza per tutte le modifiche al codice relative a MCP

### 12. Sicurezza della catena di fornitura per l'IA
- **Verifica dei componenti**: Verifica la provenienza, l'integrità e la sicurezza di tutti i componenti di IA (modelli, embedding, API)
- **Gestione delle dipendenze**: Mantieni inventari aggiornati di tutte le dipendenze software e di IA, monitorando le vulnerabilità
- **Repository attendibili**: Usa fonti verificate e attendibili per tutti i modelli, le librerie e gli strumenti di IA
- **Monitoraggio della catena di fornitura**: Monitora continuamente i provider di servizi di IA e i repository di modelli per individuare eventuali compromissioni

## Modelli avanzati di sicurezza

### Note sui sistemi legacy

[Roots, Sampling, Logging e DCR sono deprecati, non rimossi](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Preferisci argomenti espliciti, API dirette dei provider LLM, stderr,/OpenTelemetry,
e CIMD o preregistrazione. La registrazione del protocollo mantenuta usa, per ogni richiesta,
`_meta["io.modelcontextprotocol/logLevel"]`, non `logging/setLevel`.

### Architettura Zero Trust per MCP
- **Non fidarti mai, verifica sempre**: Implementa la verifica continua per tutti i partecipanti MCP
- **Microsegmentazione**: Isola i componenti MCP con controlli granulari di rete e identità
- **Accesso condizionale**: Implementa controlli di accesso basati sul rischio, adattivi al contesto e al comportamento
- **Valutazione continua del rischio**: Valuta dinamicamente il livello di sicurezza in base agli indicatori di minaccia attuali

### Implementazione dell'IA nel rispetto della privacy
- **Minimizzazione dei dati**: Esponi solo i dati minimi necessari per ogni operazione MCP
- **Privacy differenziale**: Implementa tecniche che tutelano la privacy per il trattamento dei dati sensibili
- **Crittografia omomorfica**: Usa tecniche crittografiche avanzate per eseguire calcoli sicuri su dati cifrati
- **Apprendimento federato**: Implementa approcci di apprendimento distribuito che preservino la località e la privacy dei dati

### Risposta agli incidenti per i sistemi di IA
- **Procedure per gli incidenti specifici dell'IA**: Sviluppa procedure di risposta agli incidenti adeguate alle minacce specifiche dell'IA e di MCP
- **Risposta automatizzata**: Implementa contenimento e correzione automatizzati per gli incidenti di sicurezza comuni legati all'IA  
- **Capacità forensi**: Mantieni la preparazione forense per le compromissioni dei sistemi di IA e le violazioni dei dati
- **Procedure di ripristino**: Definisci procedure per ripristinare i sistemi dopo avvelenamenti dei modelli di IA, attacchi di prompt injection e compromissioni dei servizi

## Risorse e standard per l'implementazione

### 🏔️ Formazione pratica sulla sicurezza
- **[Workshop MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - Workshop pratico completo per proteggere i server MCP in Azure
- **[Guida OWASP alla sicurezza MCP per Azure](https://microsoft.github.io/mcp-azure-security-guide/)** - Architettura di riferimento e indicazioni OWASP MCP Top 10 per l'implementazione

### Documentazione ufficiale di MCP
- [Specifiche MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Specifica aggiornata del protocollo MCP
- [Migliori pratiche di sicurezza MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Indicazioni ufficiali sulla sicurezza
- [Specifica di autorizzazione MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - Modelli di autorizzazione HTTP
- [Trasporti MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Requisiti di trasporto

### Soluzioni di sicurezza Microsoft
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Protezione avanzata contro la prompt injection
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Filtraggio completo dei contenuti di IA
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Gestione delle identità e degli accessi aziendali
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Gestione sicura di segreti e credenziali
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Scansione della catena di fornitura e della sicurezza del codice

### Standard e framework di sicurezza
- [Migliori pratiche di sicurezza OAuth 2.1](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Indicazioni aggiornate sulla sicurezza OAuth
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Rischi per la sicurezza delle applicazioni web
- [OWASP Top 10 per gli LLM](https://genai.owasp.org/download/43299/?tmstv=1731900559) - Rischi di sicurezza specifici dell'IA
- [Framework di gestione dei rischi IA del NIST](https://www.nist.gov/itl/ai-risk-management-framework) - Gestione completa dei rischi IA
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Sistemi di gestione della sicurezza delle informazioni

### Guide all'implementazione e tutorial
- [Azure API Management come gateway di autenticazione MCP](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Modelli di autenticazione aziendale
- [Microsoft Entra ID con server MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integrazione del provider di identità
- [Implementazione dell'archiviazione sicura dei token](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Best practice per la gestione dei token
- [IA riservata](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Proteggi i dati e i modelli durante l'uso con il confidential computing

### Risorse avanzate sulla sicurezza
- [Ciclo di vita di sviluppo della sicurezza Microsoft](https://www.microsoft.com/sdl) - Pratiche di sviluppo sicuro
- [Linee guida per il red teaming dell'IA](https://learn.microsoft.com/security/ai-red-team/) - Test di sicurezza specifici per l'IA
- [Modellazione delle minacce per i sistemi IA](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Metodologia di modellazione delle minacce per l'IA
- [Ingegneria della privacy per l'IA](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Tecniche di IA che tutelano la privacy

### Conformità e governance
- [Conformità al GDPR per l'IA](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Conformità alla privacy nei sistemi IA
- [Framework di governance dell'IA](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Implementazione dell'IA responsabile
- [SOC 2 per i servizi IA](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Controlli di sicurezza per i provider di servizi IA
- [Conformità HIPAA per l'IA](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Requisiti di conformità per l'IA in ambito sanitario

### DevSecOps e automazione
- [Pipeline DevSecOps per l'IA](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Pipeline di sviluppo sicuro dell'IA
- [Test di sicurezza automatizzati](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Convalida continua della sicurezza
- [Sicurezza dell'infrastruttura come codice](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Distribuzione sicura dell'infrastruttura
- [Sicurezza dei container per l'IA](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Sicurezza della containerizzazione dei carichi di lavoro IA

### Monitoraggio e risposta agli incidenti  
- [Azure Monitor per i carichi di lavoro IA](https://learn.microsoft.com/azure/azure-monitor/overview) - Soluzioni complete di monitoraggio
- [Risposta agli incidenti di sicurezza dell'IA](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Procedure per gli incidenti specifici dell'IA
- [SIEM per i sistemi IA](https://learn.microsoft.com/azure/sentinel/overview) - Gestione delle informazioni e degli eventi di sicurezza
- [Microsoft Sentinel: intelligence sulle minacce](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Integra i feed di intelligence sulle minacce nel monitoraggio della sicurezza

## 🔄 Miglioramento continuo

### Resta aggiornato sugli standard in evoluzione
- **Aggiornamenti delle specifiche MCP**: Monitora le modifiche ufficiali alle specifiche MCP e gli avvisi di sicurezza
- **Intelligence sulle minacce**: Iscriviti ai feed sulle minacce alla sicurezza dell'IA e ai database delle vulnerabilità  
- **Coinvolgimento della community**: Partecipa alle discussioni e ai gruppi di lavoro della community sulla sicurezza MCP
- **Valutazione regolare**: Esegui valutazioni trimestrali del livello di sicurezza e aggiorna di conseguenza le pratiche

### Contribuire alla sicurezza MCP
- **Ricerca sulla sicurezza**: Contribuisci alla ricerca sulla sicurezza MCP e ai programmi di divulgazione delle vulnerabilità
- **Condivisione delle best practice**: Condividi con la community le implementazioni di sicurezza e le lezioni apprese
- **Sviluppo degli standard**: Partecipa allo sviluppo delle specifiche MCP e alla creazione di standard di sicurezza
- **Sviluppo di strumenti**: Sviluppa e condividi strumenti e librerie di sicurezza per l'ecosistema MCP

---

*Questo documento riflette le best practice di sicurezza MCP aggiornate al 9 settembre 2026,
sulla base delle specifiche MCP `2026-07-28`. Le pratiche di sicurezza dovrebbero essere regolarmente
riesaminate con l'evolversi del protocollo e del panorama delle minacce.*

## In sintesi

Autorizza ogni operazione in modo indipendente, considera non attendibili i contenuti esterni
e proteggi lo stato senza fare affidamento sul possesso di un handle.

## Prossimi passi

- Precedente: [Lezione sulla sicurezza](./README.md)
- Prossimo (facoltativo): [Best practice di sicurezza MCP](./mcp-security-best-practices.md)
- Torna a: [Panoramica del modulo sulla sicurezza](./README.md)
- Continua il percorso principale: [Autenticazione semplice](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->