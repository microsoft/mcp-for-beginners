# Procedure consigliate per la sicurezza di MCP

Questa lezione è rivolta a [specifica MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Livello:** Riferimento da intermedio ad avanzato. **Tempo stimato:** 30 minuti,
esclusa la configurazione.

**Prerequisiti:** Completa prima la [lezione sulla sicurezza](./README.md) . Un
**JWT** è un formato di token che trasporta attestazioni; il suo pubblico indica il
servizio previsto e l'ambito indica le operazioni consentite. I
[termini avanzati](./README.md#terms-for-the-advanced-references) spiegano MRTR,
PKCE e la registrazione dei client.

## Obiettivi di apprendimento

Dopo aver letto questo riferimento, sarai in grado di:

- Distinguere la convalida dei token, la titolarità dello stato e i controlli sui contenuti degli strumenti.
- Scegliere quali sezioni della checklist di sicurezza applicare alla revisione di un server.

## Scegliere un percorso di revisione

Inizia dalla sicurezza dei token, dagli handle di stato, dalle minacce specifiche dell'IA e dalle
(sezioni 1–4). Le sezioni 5–12 trattano pratiche operative ed
aziendali facoltative. Per ogni controllo, individua il componente che lo applica e le
prove da esaminare; una checklist da sola non protegge un server.

**Verifica:** Se un chiamante presenta un token valido destinato a un server diverso, questo server dovrebbe
accettarlo? No. Un token deve essere emesso per questo server e soddisfare i suoi requisiti di
autorizzazione, compreso ogni ambito richiesto.

> **Importante:** Questo documento riflette la
> [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> e le ufficiali
> [Procedure consigliate per la sicurezza di MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Segui la [specifica di autorizzazione](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e la [checklist aggiornata sul modello delle richieste](./README.md#secure-the-current-request-model).
Usa l' [esempio di autorizzazione eseguibile](./samples/cimd-dcr-auth/README.md) per
esercitarti nella convalida dei JWT per ogni richiesta e negli ambiti specifici per operazione.

## Limiti attuali del protocollo

MCP `2026-07-28` è privo di stato: niente `initialize`, intestazioni di sessione del protocollo o
stream GET autonomo. Individua le funzionalità con `server/discover` e invia
i campi riservati `_meta` con ogni richiesta. Su HTTP, replica versione,
metodo e operazione nominata in `MCP-Protocol-Version`, `Mcp-Method`, e
`Mcp-Name`. Convalida `Host` e un eventuale `Origin`.

I risultati includono `resultType`; mantieni private le indicazioni di cache dipendenti dal chiamante e
riautorizza le letture memorizzate nella cache. Gli input aggiuntivi usano MRTR, non richieste indipendenti avviate dal
server. Associa l'integrità protetta a `requestState` al
chiamante, all'operazione originale e alla scadenza; riautorizza i tentativi e applica l'uso
singolo quando richiesto.

## 🏔️ Formazione pratica sulla sicurezza

Per acquisire esperienza pratica nell'implementazione, consigliamo il **[Workshop MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** : un percorso guidato completo per proteggere i server MCP in Azure. Il workshop affronta tutti i rischi OWASP MCP Top 10 con una metodologia «vulnerabilità → exploit → correzione → convalida».

Tutte le pratiche descritte in questo documento sono in linea con la **[Guida alla sicurezza OWASP MCP per Azure](https://microsoft.github.io/mcp-azure-security-guide/)** per indicazioni di implementazione specifiche per Azure.

## Pratiche di sicurezza essenziali per le implementazioni MCP

Il Model Context Protocol introduce sfide di sicurezza specifiche che vanno oltre
la sicurezza del software tradizionale. Queste pratiche affrontano requisiti fondamentali
e minacce specifiche di MCP, tra cui prompt injection, avvelenamento degli strumenti,
dirottamento degli handle di stato, problemi del deputy confuso e vulnerabilità di
inoltro dei token.

### **Requisiti di sicurezza OBBLIGATORI** 

**Requisiti critici della specifica MCP:**

> **NON DEVONO**: I server MCP **NON DEVONO** accettare token non emessi esplicitamente per il server MCP
> 
> **DEVONO**: I server MCP che implementano l'autorizzazione **DEVONO** verificare TUTTE le richieste in ingresso
>  
> **NON DEVONO**: I server MCP **NON DEVONO** considerare il possesso di un handle di stato come autenticazione
>
> **DEVONO**: I server proxy MCP che usano un ID client statico di terze parti **DEVONO**
> ottenere il consenso per ogni client MCP prima di inoltrare l'autorizzazione

---

## 1. **Sicurezza dei token e autenticazione**

**Controlli di autenticazione e autorizzazione:**
   - **Revisione rigorosa dell'autorizzazione**: Esegui verifiche complete della logica di autorizzazione del server MCP per garantire che solo gli utenti e i client previsti possano accedere alle risorse
   - **Integrazione con provider di identità esterni**: Usa provider di identità affermati come Microsoft Entra ID anziché implementare un'autenticazione personalizzata
   - **Convalida del pubblico del token**: Verifica sempre che i token siano stati emessi esplicitamente per il tuo server MCP: non accettare mai token provenienti da monte
   - **Gestione corretta del ciclo di vita dei token**: Implementa la rotazione sicura dei token e le relative policy di scadenza, impedendo gli attacchi di replay dei token
   - **Individuazione delle risorse**: Pubblica i metadati RFC 9728 e una `resource_metadata`
     sfida; includi RFC 8707 `resource` nelle richieste di autorizzazione e dei token
   - **Associazione dell'emittente**: Memorizza registrazioni e token associandoli all'emittente e
     esegui una nuova registrazione con il server di autorizzazione appena selezionato

**Archiviazione protetta dei token:**
   - Usa Azure Key Vault o archivi sicuri di credenziali analoghi per tutti i segreti
   - Cifra i token sia a riposo sia in transito
   - Ruota regolarmente le credenziali e monitora gli accessi non autorizzati

## 2. **Sicurezza degli handle di stato e del trasporto**

**Pratiche sicure per lo stato dell'applicazione:**

- **Handle di stato opachi**: Usa handle sicuri e non deterministici per lo
   stato dell'applicazione che persiste tra le richieste
- **Associazione specifica per utente**: Associa gli handle lato server al
   soggetto autenticato e rifiutane il riutilizzo tra utenti
- **Gestione del ciclo di vita**: Fai scadere e revoca gli handle per ridurre le finestre
   di vulnerabilità
- **Autorizzazione per ogni richiesta**: Non considerare mai un handle di stato come autenticazione;
   autorizza ogni richiesta che ne presenta uno

**Sicurezza a livello di trasporto:**

- Richiedi HTTPS per i trasporti HTTP remoti in produzione
- Usa l'isolamento dei processi e le credenziali dell'ambiente per i server stdio locali
- Configura TLS moderno, con corretta rotazione e convalida dei certificati

## 3. **Protezione dalle minacce specifiche dell'IA** 🤖

**Difesa dalla prompt injection:**
   - **Microsoft Prompt Shields**: Distribuisci AI Prompt Shields per rilevare e filtrare in modo avanzato le istruzioni dannose
   - **Convalida degli input**: Convalida gli argomenti e applica l'autorizzazione; la sola convalida degli input non previene ogni attacco di prompt injection o di deputy confuso
   - **Limiti dei contenuti**: Considera l'output degli strumenti, il testo delle risorse e i metadati come
     dati non attendibili. I delimitatori e i classificatori non sono controlli di autorizzazione

**Prevenzione dell'avvelenamento degli strumenti:**
   - **Convalida dei metadati degli strumenti**: Implementa controlli d'integrità per le definizioni degli strumenti e monitora eventuali modifiche impreviste
   - **Monitoraggio dinamico degli strumenti**: Monitora il comportamento in fase di esecuzione e configura avvisi per schemi di esecuzione imprevisti
   - **Flussi di approvazione**: Richiedi l'approvazione esplicita dell'utente per le modifiche agli strumenti e alle funzionalità

## 4. **Controllo degli accessi e autorizzazioni**

**Principio del privilegio minimo:**
   - Concedi ai server MCP solo le autorizzazioni minime necessarie per le funzionalità previste
   - Implementa il controllo degli accessi basato sui ruoli (RBAC) con autorizzazioni granulari
   - Rivedi regolarmente le autorizzazioni e monitora continuamente eventuali escalation dei privilegi

**Controlli delle autorizzazioni in fase di esecuzione:**
   - Applica limiti alle risorse per prevenire attacchi di esaurimento delle risorse
   - Usa l'isolamento dei container per gli ambienti di esecuzione degli strumenti  
   - Limita l'accesso al file system dopo la canonicalizzazione e la risoluzione dei collegamenti simbolici;
     gli argomenti di percorso espliciti e gli URI delle risorse non concedono autorizzazioni
   - Implementa l'accesso just-in-time per le funzioni amministrative

## 5. **Sicurezza e monitoraggio dei contenuti**

**Implementazione della sicurezza dei contenuti:**
   - **Integrazione con Azure Content Safety**: Usa Azure Content Safety per rilevare contenuti dannosi, tentativi di jailbreak e violazioni delle policy
   - **Analisi comportamentale**: Implementa il monitoraggio del comportamento in fase di esecuzione per rilevare anomalie nel server MCP e nell'esecuzione degli strumenti
   - **Registrazione completa**: Registra tutti i tentativi di autenticazione, le invocazioni degli strumenti e gli eventi di sicurezza in un archivio sicuro e a prova di manomissione

**Monitoraggio continuo:**
   - Avvisi in tempo reale per schemi sospetti e tentativi di accesso non autorizzato  
   - Integrazione con i sistemi SIEM per la gestione centralizzata degli eventi di sicurezza
   - Verifiche di sicurezza e penetration test regolari delle implementazioni MCP

## 6. **Sicurezza della catena di fornitura**

**Verifica dei componenti:**
   - **Scansione delle dipendenze**: Usa la scansione automatica delle vulnerabilità per tutte le dipendenze software e i componenti di IA
   - **Convalida della provenienza**: Verifica origine, licenza e integrità di modelli, fonti di dati e servizi esterni
   - **Pacchetti firmati**: Usa pacchetti firmati crittograficamente e verifica le firme prima della distribuzione

**Pipeline di sviluppo sicura:**
   - **GitHub Advanced Security**: Implementa la scansione dei segreti, l'analisi delle dipendenze e l'analisi statica CodeQL
   - **CI/sicurezza CD**: Integra la convalida della sicurezza in tutte le pipeline di distribuzione automatizzate
   - **Integrità degli artefatti**: Implementa la verifica crittografica degli artefatti e delle configurazioni distribuiti

## 7. **Sicurezza OAuth e prevenzione del deputy confuso**

**Implementazione di OAuth 2.1:**

- **PKCE**: Usa il flusso del codice di autorizzazione con **S256**
- **Registrazione dei client**: Preferisci i documenti di metadati degli ID client o la
  pre-registrazione; usa la registrazione dinamica dei client, deprecata, solo come
  soluzione di ripiego per la compatibilità
- **Consenso esplicito**: I proxy MCP che usano un ID client statico di terze parti devono
  ottenere il consenso per ogni client MCP prima di inoltrare l'autorizzazione
- **Convalida dell'URI di reindirizzamento**: Richiedi controlli esatti dell'URI di reindirizzamento e dell'ID client
- **Emittente della risposta**: Confronta un eventuale RFC 9207 `iss` esattamente con l'
  emittente convalidato e registrato prima del reindirizzamento, anche se non è stato pubblicizzato.
  Rifiuta un valore `iss` mancante quando il supporto è stato pubblicizzato, prima dello scambio del codice
- **CIMD e SSRF durante l'individuazione**: Convalida l'identità dei metadati e gli URI di reindirizzamento.
  Limita il traffico in uscita, gli IP risolti, i reindirizzamenti, le modifiche DNS, le dimensioni delle risposte e i
  timeout; non dare per scontato che un URL HTTPS sia sicuro da recuperare

### Note legacy

[Roots, Sampling, Logging e DCR sono deprecati](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
ma non rimossi da questa revisione. Preferisci argomenti di percorso espliciti con un confinamento,
API dirette del provider, stderr/OpenTelemetry e CIMD o la pre-registrazione.
Se si mantiene la registrazione a livello di protocollo, imposta `io.modelcontextprotocol/logLevel` in
ogni richiesta il relativo `_meta`; non usare un'impostazione persistente del livello di registrazione.

**Sicurezza dei proxy:**

- Impedisci l'elusione dell'autorizzazione tramite lo sfruttamento di un ID client statico
- Implementa flussi di consenso adeguati per l'accesso alle API di terze parti
- Monitora il furto dei codici di autorizzazione e l'accesso non autorizzato alle API

## 8. **Risposta e ripristino dagli incidenti**

**Funzionalità di risposta rapida:**
   - **Risposta automatizzata**: Implementa sistemi automatizzati per la rotazione delle credenziali e il contenimento delle minacce
   - **Procedure di rollback**: Possibilità di ripristinare rapidamente configurazioni e componenti noti come sicuri
   - **Funzionalità forensi**: Registri di controllo e log dettagliati per le indagini sugli incidenti

**Comunicazione e coordinamento:**
   - Procedure di escalation chiare per gli incidenti di sicurezza
   - Integrazione con i team organizzativi di risposta agli incidenti
   - Simulazioni regolari di incidenti di sicurezza ed esercitazioni da tavolo

## 9. **Conformità e governance**

**Conformità normativa:**
   - Assicurati che le implementazioni MCP soddisfino i requisiti specifici del settore (GDPR, HIPAA, SOC 2)
   - Implementa controlli di classificazione dei dati e di privacy per il trattamento dei dati dell'IA
   - Mantieni una documentazione completa per le verifiche di conformità

**Gestione delle modifiche:**
   - Processi formali di revisione della sicurezza per tutte le modifiche ai sistemi MCP
   - Controllo delle versioni e flussi di approvazione per le modifiche alla configurazione
   - Valutazioni regolari della conformità e analisi delle lacune

## 10. **Controlli di sicurezza avanzati**

**Architettura Zero Trust:**
   - **Non fidarti mai, verifica sempre**: Verifica continua di utenti, dispositivi e connessioni
   - **Microsegmentazione**: Controlli di rete granulari che isolano i singoli componenti MCP
   - **Accesso condizionale**: Controlli di accesso basati sul rischio e adattati al contesto e al comportamento correnti

**Protezione delle applicazioni in fase di esecuzione:**
   - **Autoprotezione delle applicazioni in fase di esecuzione (RASP)**: Distribuisci tecniche RASP per il rilevamento delle minacce in tempo reale
   - **Monitoraggio delle prestazioni delle applicazioni**: Monitora le anomalie delle prestazioni che potrebbero indicare attacchi
   - **Policy di sicurezza dinamiche**: Implementa policy di sicurezza che si adattino al panorama delle minacce attuale

## 11. **Integrazione con l'ecosistema di sicurezza Microsoft**

**Sicurezza Microsoft completa:**
   - **Microsoft Defender for Cloud**: Gestione della postura di sicurezza cloud per i carichi di lavoro MCP
   - **Azure Sentinel**: Funzionalità SIEM e SOAR native del cloud per il rilevamento avanzato delle minacce
   - **Microsoft Purview**: Governance dei dati e conformità per i flussi di lavoro e le fonti di dati dell'IA

**Gestione delle identità e degli accessi:**
   - **Microsoft Entra ID**: Gestione delle identità aziendali con policy di accesso condizionale
   - **Privileged Identity Management (PIM)**: Accesso just-in-time e flussi di approvazione per le funzioni amministrative
   - **Protezione delle identità**: Accesso condizionale basato sul rischio e risposta automatizzata alle minacce

## 12. **Evoluzione continua della sicurezza**

**Rimanere aggiornati:**
   - **Monitoraggio delle specifiche**: Revisione regolare degli aggiornamenti delle specifiche MCP e delle modifiche alle indicazioni di sicurezza
   - **Informazioni sulle minacce**: Integrazione di feed di minacce specifiche dell'IA e indicatori di compromissione
   - **Coinvolgimento nella comunità della sicurezza**: Partecipazione attiva alla comunità di sicurezza MCP e ai programmi di divulgazione delle vulnerabilità

**Sicurezza adattiva:**
   - **Sicurezza del machine learning**: Usa il rilevamento delle anomalie basato su ML per individuare nuovi schemi di attacco
   - **Analisi predittiva della sicurezza**: Implementa modelli predittivi per identificare proattivamente le minacce
   - **Automazione della sicurezza**: Aggiornamenti automatici delle policy di sicurezza basati sulle informazioni sulle minacce e sulle modifiche alle specifiche

---

## **Risorse fondamentali per la sicurezza**

### **Documentazione ufficiale MCP**
- [Specifica MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Migliori pratiche di sicurezza MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Specifica di autorizzazione MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Risorse OWASP per la sicurezza MCP**
- [Guida OWASP alla sicurezza MCP su Azure](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 completo con implementazione su Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Rischi ufficiali per la sicurezza MCP di OWASP
- [Workshop del Security Summit MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Formazione pratica sulla sicurezza MCP in Azure

### **Soluzioni di sicurezza Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Sicurezza di Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Standard di sicurezza**
- [Migliori pratiche di sicurezza OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 per i modelli linguistici di grandi dimensioni](https://genai.owasp.org/)
- [Framework di gestione dei rischi dell'IA del NIST](https://www.nist.gov/itl/ai-risk-management-framework)

### **Guide all'implementazione**
- [Gateway di autenticazione MCP di Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID con i server MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Avviso di sicurezza:** Le pratiche di sicurezza di MCP evolvono rapidamente. Verifica sempre che siano conformi
> alla versione attuale della [specifica MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
> e [alla documentazione ufficiale sulla sicurezza](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> prima dell'implementazione.

## In sintesi

La convalida dei token, le decisioni di accesso, i controlli sulla titolarità dello stato e l'ispezione dei contenuti
proteggono confini diversi. Nessuno di questi sostituisce gli altri.

## Prossimi passi

- Precedente: [Riferimento rapido sulla sicurezza](./mcp-best-practices.md)
- Facoltativo, successivo: [Controlli di sicurezza MCP](./mcp-security-controls.md)
- Torna a: [Panoramica del modulo di sicurezza](./README.md)
- Prosegui con il percorso principale: [Autenticazione semplice](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->