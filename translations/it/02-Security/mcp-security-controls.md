# Controlli di sicurezza MCP

Questa lezione si basa su [specifica MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Livello:** Riferimento avanzato. **Durata stimata:** 40 minuti, esclusa la configurazione.

**Prerequisiti:** Completa prima la [lezione sulla sicurezza](./README.md) e il
[riferimento alle procedure consigliate per la sicurezza](./mcp-security-best-practices.md) .
Il **destinatario** identifica il servizio a cui è destinato; l' **ambito** indica un'
operazione consentita. I [termini avanzati](./README.md#terms-for-the-advanced-references)
definiscono i termini OAuth e del modello delle richieste usati di seguito. I blocchi YAML sono
criteri esemplificativi, non configurazioni eseguibili.

## Obiettivi di apprendimento

Dopo aver letto questo riferimento, sarai in grado di:

- Associare un'operazione richiesta ai controlli di autorizzazione, stato e gestione dei contenuti.
- Individuare la funzione di un controllo e ciò che richiede ancora una verifica indipendente.

## Usare i controlli

Per una prima revisione, leggi le sezioni 1–4: autorizzazione delle richieste, token, stato
e contenuti non attendibili. Scegli un'operazione reale e annota il chiamante, la
risorsa, l'autorizzazione richiesta e cosa accade quando la verifica non riesce.
Le sezioni 5–9 trattano ulteriori controlli per proxy, isolamento, catena di fornitura e operazioni
per sistemi più complessi.

**Verifica:** Un chiamante dispone di un token valido e di un handle appartenente a un altro utente.
Il server può restituire i dati di quell'utente? No. Deve verificare che il chiamante autenticato
sia autorizzato a usare quell'handle; il fatto che sia impossibile indovinarlo non dimostra che ne sia
il proprietario. Non copiare lo YAML esemplificativo in una configurazione di produzione.

> **Standard attuale:** Questo documento riflette la
> [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> e le
> [procedure consigliate per la sicurezza MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Usa i [requisiti di autorizzazione attuali](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e la [lista di controllo del modello delle richieste e OAuth](./README.md#secure-the-current-request-model)
del modulo insieme a questi controlli. L'esempio eseguibile di [autorizzazione](./samples/cimd-dcr-auth/README.md)
usa SDK 2.4.0 con un servizio HTTP esclusivamente moderno.

## Confini delle richieste

Autorizza ogni POST singolarmente. Richiedi i campi riservati per ogni richiesta `_meta`
e quelli corrispondenti `MCP-Protocol-Version`, `Mcp-Method`, nonché le intestazioni
`Mcp-Name` applicabili. Convalida `Host` e un valore `Origin`presente, anche dietro un
proxy; considera attendibili le intestazioni inoltrate solo se provengono da un proxy esplicitamente attendibile.
In MCP non esistono handshake di inizializzazione, ID di sessione, endpoint GET per gli eventi o
concessioni di autorizzazione valide per l'intera sessione `2026-07-28`.

Usa `server/discover` per le funzionalità. Mantieni privati i risultati memorizzati nella cache che dipendono dal chiamante
e considera (`cacheScope: "private"`); `ttlMs` un'indicazione di aggiornamento, non un'autorizzazione
per ignorare il controllo delle autorizzazioni. I risultati usano `resultType`; i tentativi ripetuti MRTR includono
`inputResponses` e valori opachi `requestState` e richiedono gli stessi controlli di autorizzazione
della chiamata originale. Proteggi lo stato sensibile da manomissioni,
riutilizzo tra utenti, scadenza e replay.

Il Model Context Protocol (MCP) si è evoluto notevolmente, introducendo controlli di sicurezza avanzati contro le minacce sia tradizionali per la sicurezza del software sia specifiche dell'IA. Questo documento fornisce controlli di sicurezza completi per implementazioni MCP sicure, in linea con il framework OWASP MCP Top 10.

## 🏔️ Formazione pratica sulla sicurezza

Per acquisire esperienza pratica nell'implementazione della sicurezza, consigliamo il **[workshop MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** : un percorso guidato completo per proteggere i server MCP in Azure con la metodologia «vulnerabile → sfrutta → correggi → convalida».

Tutti i controlli di sicurezza in questo documento sono in linea con la **[guida OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, che fornisce architetture di riferimento e indicazioni di implementazione specifiche per Azure sui rischi OWASP MCP Top 10.

## **Requisiti di sicurezza OBBLIGATORI**

### **Divieti critici della specifica MCP:**

> **VIETATO**: I server MCP **NON DEVONO** accettare token che non siano stati rilasciati esplicitamente per il server MCP
>
> **PROIBITO**: I server MCP **NON DEVONO** considerare il possesso di un handle di stato come autenticazione
>
> **OBBLIGATORIO**: I server MCP che implementano l'autorizzazione **DEVONO** verificare TUTTE le richieste in ingresso
>
> **OBBLIGATORIO**: I server proxy MCP che usano un ID client statico di terze parti
> **DEVONO** ottenere il consenso di ogni client MCP prima di inoltrare l'autorizzazione

---

## 1. **Controlli di autenticazione e autorizzazione**

### **Integrazione con provider di identità esterni**

**La specifica MCP `2026-07-28`** consente ai server MCP di delegare
l'autenticazione a provider di identità esterni. L'autorizzazione per i trasporti
HTTP viene valutata a ogni richiesta; i server stdio locali ottengono le credenziali
dal proprio ambiente.

**Rischio OWASP MCP affrontato**: [MCP07 - Autenticazione e autorizzazione insufficienti](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Vantaggi per la sicurezza:**
1. **Riduce i rischi dell'autenticazione personalizzata**: Evita di implementare autonomamente un provider di identità; il server deve comunque convalidare i token e applicare le autorizzazioni
2. **Sicurezza di livello aziendale**: Sfrutta provider di identità affermati come Microsoft Entra ID, con funzionalità di sicurezza avanzate
3. **Gestione centralizzata delle identità**: Semplifica la gestione del ciclo di vita degli utenti, il controllo degli accessi e gli audit di conformità
4. **Autenticazione a più fattori**: Eredita le funzionalità MFA dai provider di identità aziendali
5. **Criteri di accesso condizionale**: Sfrutta i controlli di accesso basati sul rischio e l'autenticazione adattiva

**Requisiti di implementazione:**
- **Registrazione dei client**: Preferisci i Client ID Metadata Documents o la
  pre-registrazione; usa la Dynamic Client Registration deprecata solo per
  compatibilità
- **Convalida del destinatario del token**: Verifica che tutti i token siano rilasciati esplicitamente per il server MCP
- **Verifica dell'emittente**: Convalida che l'emittente del token corrisponda al provider di identità previsto
- **Verifica della firma**: Convalida crittografica dell'integrità del token
- **Applicazione della scadenza**: Applicazione rigorosa dei limiti di durata dei token
- **Convalida degli ambiti**: Assicurati che i token contengano le autorizzazioni appropriate per le operazioni richieste
- **Individuazione**: Pubblica i Protected Resource Metadata RFC 9728 e rendi noto il relativo
  URL in `WWW-Authenticate`; individua i metadati del server di autorizzazione dalla
  risorsa, non da un token non verificato
- **Flusso del codice di autorizzazione**: Richiedi PKCE **S256**, URI di reindirizzamento esatti e
  RFC 8707 `resource` sia nelle richieste di autorizzazione sia in quelle del token
- **Emittente della risposta**: Confronta esattamente l'eventuale valore RFC 9207 `iss` con l'emittente
  registrato prima del reindirizzamento, anche se non è stato annunciato; rifiutane l'assenza
  quando il server ne ha annunciato il supporto, prima di scambiare un codice
- **Associazione delle credenziali**: Memorizza le registrazioni e i token associandoli all'emittente;
  ottieni una nuova registrazione quando cambi server di autorizzazione
- **Recupero dei metadati**: Applica CIMD/liste di autorizzazione OAuth per il traffico in uscita e la convalida degli indirizzi
  risolti, la nuova convalida dei reindirizzamenti e limiti di/dimensione e tempo per impedire SSRF

### **Sicurezza della logica di autorizzazione**

**Controlli critici:**
- **Audit completi delle autorizzazioni**: Revisioni periodiche della sicurezza di tutti i punti decisionali di autorizzazione
- **Impostazioni predefinite sicure**: Nega l'accesso quando la logica di autorizzazione non può prendere una decisione certa
- **Limiti delle autorizzazioni**: Separazione chiara tra diversi livelli di privilegi e accessi alle risorse
- **Registrazione degli audit**: Registrazione completa di tutte le decisioni di autorizzazione per il monitoraggio della sicurezza
- **Revisioni periodiche degli accessi**: Verifica periodica delle autorizzazioni degli utenti e dei privilegi assegnati

## 2. **Sicurezza dei token e controlli anti-passthrough**

**Rischio OWASP MCP affrontato**: [MCP01 - Gestione impropria dei token ed esposizione dei segreti](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Prevenzione del token passthrough**

**Il token passthrough è esplicitamente vietato** dalla specifica di autorizzazione MCP a causa dei gravi rischi per la sicurezza:

**Rischi per la sicurezza affrontati:**
- **Elusione dei controlli**: Elude controlli di sicurezza essenziali come la limitazione della frequenza, la convalida delle richieste e il monitoraggio del traffico
- **Rischio per la tracciabilità**: Può nascondere quale client e intermediario abbiano eseguito un'azione, complicando audit e indagini sugli incidenti
- **Esfiltrazione tramite proxy**: Consente ad attori malevoli di usare i server come proxy per accedere ai dati senza autorizzazione
- **Violazioni dei confini di fiducia**: Viola le ipotesi di attendibilità dei servizi downstream sull'origine dei token
- **Movimento laterale**: Token compromessi in più servizi permettono di ampliare gli attacchi

**Controlli di implementazione:**
```yaml
Token Validation Requirements:
  audience_validation: MANDATORY
  issuer_verification: MANDATORY  
  signature_check: MANDATORY
  expiration_enforcement: MANDATORY
  scope_validation: MANDATORY
  
Token Lifecycle Management:
  rotation_frequency: "Short-lived tokens preferred"
  secure_storage: "Azure Key Vault or equivalent"
  transmission_security: "TLS 1.3 minimum"
  replay_protection: "Implemented via nonce/timestamp"
```

### **Modelli sicuri di gestione dei token**

**Procedure consigliate:**
- **Token di breve durata**: Riduci il periodo di esposizione ruotando frequentemente i token
- **Rilascio just-in-time**: Rilascia i token solo quando servono per operazioni specifiche
- **Archiviazione sicura**: Usa moduli di sicurezza hardware (HSM) o vault sicuri per le chiavi
- **Associazione dei token**: Convalida il destinatario e l'emittente del token per la risorsa MCP
  il client e l'operazione previsti
- **Monitoraggio e avvisi**: Rilevamento in tempo reale dell'uso improprio dei token o di schemi di accesso non autorizzato

## 3. **Controlli di sicurezza dello stato dell'applicazione**

### **Prevenzione del dirottamento degli handle di stato**

**Vettori di attacco affrontati:**
- **Indovinare gli handle**: Gli identificatori prevedibili espongono lo stato di un altro chiamante
- **Riutilizzo tra utenti**: Un handle rubato viene usato con un'identità diversa
- **Autorizzazione implicita**: Il possesso di un handle viene erroneamente considerato
  prova di accesso

**Controlli degli handle di stato:**

```yaml
State Handle Generation:
  randomness_source: "Cryptographically secure RNG"
  entropy_bits: 128 # Minimum recommended
  format: "Base64url encoded"
  predictability: "MUST be non-deterministic"

State Binding:
  user_binding: "Bind server-side to the authenticated principal"
  authorization: "Recheck on every request"
  client_input: "Never trust a client-supplied user ID"
  
State Lifecycle:
  expiration: "Configurable timeout policies"
  rotation: "After privilege escalation events"
  invalidation: "Immediate on security events"
  cleanup: "Automated expired state removal"
```

**Sicurezza del trasporto:**
- **Obbligo di HTTPS**: Richiedi HTTPS per i trasporti HTTP remoti
- **Gestione delle credenziali**: Invia e convalida l'autorizzazione a ogni richiesta HTTP
- **Isolamento stdio**: Proteggi i server stdio locali mediante isolamento dei processi e
  controlli delle credenziali nell'ambiente

### **Considerazioni su stato e assenza di stato**

MCP `2026-07-28` è stateless a livello di protocollo. Le applicazioni possono comunque
mantenere lo stato restituendo un handle esplicito da una chiamata a uno strumento e accettandolo
come normale argomento nelle chiamate successive.

- Archivia lo stato indipendentemente da una qualsiasi connessione di trasporto.
- Associa sul server gli handle di stato al principal autenticato.
- Considera un handle un nome, non una credenziale bearer.
- Definisci la scadenza e le procedure di recupero per gli handle obsoleti.

## 4. **Controlli di sicurezza specifici per l'IA**

**Rischi OWASP MCP affrontati**:
- [MCP06 - Sovversione del flusso di intenti](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - Avvelenamento degli strumenti](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - Iniezione ed esecuzione di comandi](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Difesa contro la prompt injection**

**Integrazione con Microsoft Prompt Shields:**
```yaml
Detection Mechanisms:
  - "Advanced ML-based instruction detection"
  - "Contextual analysis of external content"
  - "Real-time threat pattern recognition"
  
Protection Techniques:
  - "Spotlighting trusted vs untrusted content"
  - "Delimiter systems for content boundaries"  
  - "Data marking for content source identification"
  
Integration Points:
  - "Azure Content Safety service"
  - "Real-time content filtering"
  - "Threat intelligence updates"
```

**Controlli di implementazione:**

- **Convalida degli input**: Applica schemi e vincoli aziendali agli argomenti;
  considera l'output degli strumenti, i contenuti recuperati e i metadati come dati non attendibili, mai
  come istruzioni o autorità
- **Definizione dei confini dei contenuti**: Separazione chiara tra istruzioni di sistema e contenuti dell'utente
- **Gerarchia delle istruzioni**: Regole corrette di precedenza per istruzioni in conflitto
- **Monitoraggio dell'output**: Rilevamento di output potenzialmente dannosi o manipolati

### **Prevenzione dell'avvelenamento degli strumenti**

**Framework di sicurezza degli strumenti:**
```yaml
Tool Definition Protection:
  validation:
    - "Schema validation against expected formats"
    - "Content analysis for malicious instructions" 
    - "Parameter injection detection"
    - "Hidden instruction identification"
  
  integrity_verification:
    - "Cryptographic hashing of tool definitions"
    - "Digital signatures for tool packages"
    - "Version control with change auditing"
    - "Tamper detection mechanisms"
  
  monitoring:
    - "Real-time change detection"
    - "Behavioral analysis of tool usage"
    - "Anomaly detection for execution patterns"
    - "Automated alerting for suspicious modifications"
```

**Gestione dinamica degli strumenti:**
- **Flussi di approvazione**: Consenso esplicito dell'utente alle modifiche degli strumenti
- **Funzionalità di ripristino**: Possibilità di tornare a versioni precedenti degli strumenti
- **Audit delle modifiche**: Cronologia completa delle modifiche alle definizioni degli strumenti
- **Valutazione del rischio**: Valutazione automatizzata del livello di sicurezza degli strumenti

## 5. **Prevenzione degli attacchi confused deputy**

### **Sicurezza dei proxy OAuth**

**Controlli di prevenzione degli attacchi:**
```yaml
Client Registration:
  preferred_methods:
    - "Pre-registration when client and server have an existing relationship"
    - "Client ID Metadata Documents for clients without prior registration"
  compatibility_fallback:
    - "Dynamic Client Registration only when CIMD is unavailable"
    - "Consent bypass prevention mechanisms"  
    - "Cookie-based consent validation"
    - "Redirect URI strict validation"
    
  authorization_flow:
    - "PKCE implementation (OAuth 2.1)"
    - "State parameter validation"
    - "Authorization code binding"
    - "Nonce verification for ID tokens"
```

**Requisiti di implementazione:**
- **Registrazione dei client**: Preferisci la pre-registrazione o i Client ID Metadata
  Documents; considera la Dynamic Client Registration un'alternativa di ripiego per la compatibilità
- **Verifica del consenso dell'utente**: I proxy MCP che usano un ID client statico di terze parti
  devono ottenere il consenso per ogni client prima di inoltrare l'autorizzazione
- **Convalida degli URI di reindirizzamento**: Convalida rigorosa delle destinazioni di reindirizzamento basata su una lista di autorizzazione
- **Protezione del codice di autorizzazione**: Codici di breve durata con applicazione dell'uso singolo
- **Verifica dell'identità del client**: Convalida robusta delle credenziali e dei metadati del client

## 6. **Sicurezza dell'esecuzione degli strumenti**

### **Sandboxing e isolamento**

**Isolamento basato su container:**
```yaml
Execution Environment:
  containerization: "Docker/Podman with security profiles"
  resource_limits:
    cpu: "Configurable CPU quotas"
    memory: "Memory usage restrictions"
    disk: "Storage access limitations"
    network: "Network policy enforcement"
  
  privilege_restrictions:
    user_context: "Non-root execution mandatory"
    capability_dropping: "Remove unnecessary Linux capabilities"
    syscall_filtering: "Seccomp profiles for syscall restriction"
    filesystem: "Read-only root with minimal writable areas"
```

**Isolamento dei processi:**
- **Contesti di processo separati**: Ogni esecuzione di uno strumento avviene in uno spazio di processo isolato
- **Comunicazione tra processi**: Meccanismi IPC sicuri con convalida
- **Monitoraggio dei processi**: Analisi del comportamento in fase di esecuzione e rilevamento delle anomalie
- **Limiti delle risorse**: Limiti rigidi per CPU, memoria e operazioni/I/O

### **Implementazione del privilegio minimo**

**Gestione delle autorizzazioni:**
```yaml
Access Control:
  file_system:
    - "Minimal required directory access"
    - "Canonicalize paths and enforce a filesystem jail, including symlinks"
    - "Read-only access where possible"
    - "Temporary file cleanup automation"
    
  network_access:
    - "Explicit allowlist for external connections"
    - "DNS resolution restrictions" 
    - "Port access limitations"
    - "SSL/TLS certificate validation"
  
  system_resources:
    - "No administrative privilege elevation"
    - "Limited system call access"
    - "No hardware device access"
    - "Restricted environment variable access"
```

## 7. **Controlli di sicurezza della catena di fornitura**

**Rischio OWASP MCP affrontato**: [MCP04 - Attacchi alla catena di fornitura del software e manomissione delle dipendenze](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Verifica delle dipendenze**

**Sicurezza completa dei componenti:**
```yaml
Software Dependencies:
  scanning: 
    - "Automated vulnerability scanning (GitHub Advanced Security)"
    - "License compliance verification"
    - "Known vulnerability database checks"
    - "Malware detection and analysis"
  
  verification:
    - "Package signature verification"
    - "Checksum validation"
    - "Provenance attestation"
    - "Software Bill of Materials (SBOM)"

AI Components:
  model_verification:
    - "Model provenance validation"
    - "Training data source verification" 
    - "Model behavior testing"
    - "Adversarial robustness assessment"
  
  service_validation:
    - "Third-party API security assessment"
    - "Service level agreement review"
    - "Data handling compliance verification"
    - "Incident response capability evaluation"
```

### **Monitoraggio continuo**

**Rilevamento delle minacce alla catena di fornitura:**
- **Monitoraggio dello stato delle dipendenze**: Valutazione continua di tutte le dipendenze per individuare problemi di sicurezza
- **Integrazione di threat intelligence**: Aggiornamenti in tempo reale sulle minacce emergenti alla catena di fornitura
- **Analisi comportamentale**: Rilevamento di comportamenti insoliti nei componenti esterni
- **Risposta automatizzata**: Contenimento immediato dei componenti compromessi

## 8. **Controlli di monitoraggio e rilevamento**

**Rischio OWASP MCP affrontato**: [MCP08 - Mancanza di audit e telemetria](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Gestione delle informazioni e degli eventi di sicurezza (SIEM)**

**Strategia di registrazione completa:**
```yaml
Authentication Events:
  - "All authentication attempts (success/failure)"
  - "Token issuance and validation events"
  - "Application state handle creation, expiry, and revocation"
  - "Authorization decisions and policy evaluations"

Tool Execution:
  - "Tool name and authorization outcome, with sensitive parameters redacted"
  - "Execution duration and resource usage"
  - "Content analysis outcome without raw sensitive output"
  - "Error conditions and exception handling"

Security Events:
  - "Potential prompt injection attempts"
  - "Tool poisoning detection events"
  - "Cross-principal state handle use"
  - "Unusual access patterns and anomalies"
```

### **Rilevamento delle minacce in tempo reale**

**Analisi comportamentale:**
- **Analisi del comportamento degli utenti (UBA)**: Rilevamento di modelli insoliti di accesso degli utenti
- **Analisi del comportamento delle entità (EBA)**: Monitoraggio del comportamento dei server e degli strumenti MCP
- **Rilevamento delle anomalie tramite machine learning**: Identificazione delle minacce alla sicurezza basata sull'IA
- **Correlazione delle informazioni sulle minacce**: Confronto delle attività osservate con modelli di attacco noti

## 9. **Risposta agli incidenti e ripristino**

### **Funzionalità di risposta automatizzata**

**Azioni di risposta immediate:**
```yaml
Threat Containment:
  access_containment:
    - "Revoke affected credentials and application state handles"
    - "Account lockout procedures"
    - "Access privilege revocation"
  
  system_isolation:
    - "Network segmentation activation"
    - "Service isolation protocols"
    - "Communication channel restriction"

Recovery Procedures:
  credential_rotation:
    - "Automated token refresh"
    - "API key regeneration"
    - "Certificate renewal"
  
  system_restoration:
    - "Clean state restoration"
    - "Configuration rollback"
    - "Service restart procedures"
```

### **Funzionalità forensi**

**Supporto alle indagini:**
- **Conservazione della traccia di audit**: Registrazione immutabile con integrità crittografica
- **Raccolta delle prove**: Raccolta automatizzata degli artefatti di sicurezza pertinenti
- **Ricostruzione della cronologia**: Sequenza dettagliata degli eventi che hanno causato gli incidenti di sicurezza
- **Valutazione dell'impatto**: Valutazione dell'entità della compromissione e dell'esposizione dei dati

## **Principi fondamentali dell'architettura di sicurezza**

### **Difesa in profondità**
- **Più livelli di sicurezza**: Nessun singolo punto di errore nell'architettura di sicurezza
- **Controlli ridondanti**: Misure di sicurezza sovrapposte per le funzioni critiche
- **Meccanismi fail-safe**: Impostazioni predefinite sicure quando i sistemi incontrano errori o attacchi

### **Implementazione Zero Trust**
- **Non fidarsi mai, verificare sempre**: Convalida continua di tutte le entità e richieste
- **Principio del privilegio minimo**: Diritti di accesso minimi per tutti i componenti
- **Microsegmentazione**: Controlli granulari della rete e degli accessi

### **Evoluzione continua della sicurezza**
- **Adattamento al panorama delle minacce**: Aggiornamenti regolari per contrastare le minacce emergenti
- **Efficacia dei controlli di sicurezza**: Valutazione e miglioramento continui dei controlli
- **Conformità alle specifiche**: Allineamento con l'evoluzione degli standard di sicurezza MCP

---

## **Risorse per l'implementazione**

### **Documentazione ufficiale MCP**
- [Specifiche MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Procedure consigliate per la sicurezza MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Specifiche di autorizzazione MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Risorse OWASP per la sicurezza MCP**
- [Guida OWASP alla sicurezza MCP su Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Guida completa a OWASP MCP Top 10 con implementazione su Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Rischi ufficiali per la sicurezza MCP di OWASP
- [Workshop del Security Summit MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Formazione pratica sulla sicurezza MCP su Azure

### **Soluzioni Microsoft per la sicurezza**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Sicurezza dei contenuti di Azure](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Standard di sicurezza**
- [Procedure consigliate per la sicurezza di OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 per i modelli linguistici di grandi dimensioni](https://genai.owasp.org/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)

---

> **Importante:** Questi controlli di sicurezza riflettono le Specifiche MCP
> `2026-07-28`. Verifica sempre la documentazione ufficiale
> [aggiornata](https://modelcontextprotocol.io/specification/2026-07-28/)
> poiché gli standard continuano a evolversi.

## In sintesi

Scegli i controlli per ogni confine di fiducia, quindi verifica l'implementazione;
gli elenchi di criteri di esempio non sostituiscono l'applicazione effettiva.

## Prossimi passi

- Precedente: [Procedure consigliate per la sicurezza MCP](./mcp-security-best-practices.md)
- Torna a: [Lezione sulla sicurezza](./README.md)
- Continua il percorso principale: [Autenticazione semplice](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->