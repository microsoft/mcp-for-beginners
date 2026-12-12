# Măsuri de securitate MCP

Această lecție vizează [specificația MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivel:** Referință avansată. **Durată estimată:** 40 de minute, fără a include configurarea.

**Condiții preliminare:** Parcurgeți mai întâi [lecția despre securitate](./README.md) și
[referința privind cele mai bune practici de securitate](./mcp-security-best-practices.md) .
publicul **țintă** identifică serviciul căruia îi este destinat; un **scop** numește o
operațiune permisă. Termenii [avansați](./README.md#terms-for-the-advanced-references)
definesc termenii OAuth și ai modelului de solicitare folosiți mai jos. Blocurile YAML sunt
politici ilustrative, nu configurații executabile.

## Obiective de învățare

După ce parcurgeți această referință, veți putea:

- Să asociați o operațiune solicitată controalelor de autorizare, stare și gestionare a conținutului.
- Să identificați ce face un control și ce trebuie verificat în mod independent.

## Utilizarea controalelor

Pentru o primă analiză, citiți secțiunile 1–4: autorizarea solicitărilor, tokenurile, starea
și conținutul de neîncredere. Alegeți o operațiune reală și consemnați apelantul,
resursa, permisiunea necesară și ce se întâmplă când verificarea eșuează.
Secțiunile 5–9 tratează controale suplimentare pentru proxy, izolare, lanțul de aprovizionare și operare
în sisteme mai complexe.

**Verificare:** Un apelant are un token valid și un identificator de acces care aparține altui utilizator.
Poate serverul să returneze datele acelui utilizator? Nu. Trebuie să verifice dacă apelantul
autentificat este autorizat să folosească acel identificator; faptul că acesta nu poate fi ghicit nu dovedește
că îi aparține. Nu copiați YAML-ul ilustrativ într-o configurație de producție.

> **Standardul actual:** Acest document reflectă
> [Specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> și documentul oficial
> [Cele mai bune practici de securitate MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Folosiți [cerințele de autorizare actuale](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
și [lista de verificare a modelului de solicitare și OAuth](./README.md#secure-the-current-request-model)
a modulului, împreună cu aceste controale. Exemplul executabil de [autorizare](./samples/cimd-dcr-auth/README.md)
folosește SDK 2.4.0 cu servire HTTP exclusiv modernă.

## Limitele solicitărilor

Autorizați fiecare POST în mod independent. Solicitați câmpurile rezervate pentru fiecare solicitare `_meta`
și valorile corespunzătoare `MCP-Protocol-Version`, `Mcp-Method`, precum și antetele aplicabile.
`Mcp-Name` Validați `Host` și un `Origin`prezent, inclusiv în spatele unui
proxy; aveți încredere în antetele de redirecționare numai dacă provin de la un proxy explicit de încredere.
Nu există o negociere de inițializare, un ID de sesiune, un punct final de evenimente GET sau
o acordare de permisiuni la nivel de sesiune în MCP `2026-07-28`.

Folosiți `server/discover` pentru capabilități. Păstrați private rezultatele din cache care depind de apelant
în mod (`cacheScope: "private"`); `ttlMs` este un indiciu de actualitate, nu o permisiune
de a omite autorizarea. Rezultatele folosesc `resultType`; reîncercările MRTR includ
`inputResponses` și valori opace `requestState` și necesită aceleași verificări de autorizare
ca apelul inițial. Protejați starea sensibilă împotriva modificării neautorizate,
utilizării de către alți utilizatori, expirării și redării atacurilor.

Modelul de context al protocolului (MCP) s-a maturizat semnificativ, cu măsuri de securitate îmbunătățite care abordează atât securitatea software tradițională, cât și amenințările specifice IA. Acest document oferă măsuri de securitate cuprinzătoare pentru implementări MCP sigure, aliniate cadrului OWASP MCP Top 10.

## 🏔️ Instruire practică în securitate

Pentru experiență practică în implementarea securității, vă recomandăm **[Atelierul MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - o expediție ghidată și cuprinzătoare pentru securizarea serverelor MCP în Azure, folosind metodologia „vulnerabil → exploatare → remediere → validare”.

Toate măsurile de securitate din acest document sunt aliniate cu **[Ghidul de securitate OWASP MCP pentru Azure](https://microsoft.github.io/mcp-azure-security-guide/)**, care oferă arhitecturi de referință și îndrumări de implementare specifice Azure pentru riscurile OWASP MCP Top 10.

## **Cerințe de securitate OBLIGATORII**

### **Interdicții critice din specificația MCP:**

> **INTERZIS**: Serverele MCP **NU TREBUIE** să accepte tokenuri care nu au fost emise explicit pentru serverul MCP
>
> **INTERZIS**: Serverele MCP **NU TREBUIE** să considere deținerea unui identificator de stare drept autentificare
>
> **OBLIGATORIU**: Serverele MCP care implementează autorizarea **TREBUIE** să verifice TOATE solicitările primite
>
> **OBLIGATORIU**: Serverele proxy MCP care folosesc un ID de client terț static
> **TREBUIE** să obțină consimțământul fiecărui client MCP înainte de a redirecționa autorizarea

---

## 1. **Controale de autentificare și autorizare**

### **Integrarea unui furnizor extern de identitate**

**Specificația MCP `2026-07-28`** permite serverelor MCP să delege
autentificarea furnizorilor externi de identitate. Autorizarea pentru transporturile HTTP
este evaluată pentru fiecare solicitare; serverele locale stdio obțin acreditările
din mediul lor.

**Risc OWASP MCP abordat**: [MCP07 - Autentificare și autorizare insuficiente](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Beneficii de securitate:**
1. **Reduce riscurile autentificării personalizate**: Evită implementarea unui furnizor de identitate de către dumneavoastră; serverul trebuie totuși să valideze tokenurile și să aplice permisiunile
2. **Securitate de nivel enterprise**: Folosește furnizori de identitate consacrați, precum Microsoft Entra ID, cu funcții avansate de securitate
3. **Gestionare centralizată a identității**: Simplifică gestionarea ciclului de viață al utilizatorilor, controlul accesului și auditurile de conformitate
4. **Autentificare cu mai mulți factori**: Moștenește capacitățile MFA de la furnizorii de identitate enterprise
5. **Politici de acces condiționat**: Beneficiază de controale de acces bazate pe risc și de autentificare adaptivă

**Cerințe de implementare:**
- **Înregistrarea clientului**: Preferați documentele de metadate ale ID-ului clientului sau
  înregistrarea prealabilă; folosiți înregistrarea dinamică a clienților, învechită, doar pentru
  compatibilitate
- **Validarea publicului tokenului**: Verificați că toate tokenurile sunt emise explicit pentru serverul MCP
- **Verificarea emitentului**: Validați dacă emitentul tokenului corespunde furnizorului de identitate așteptat
- **Verificarea semnăturii**: Validarea criptografică a integrității tokenului
- **Aplicarea expirării**: Aplicarea strictă a limitelor duratei de viață a tokenului
- **Validarea scopului**: Asigurați-vă că tokenurile conțin permisiunile adecvate pentru operațiunile solicitate
- **Descoperire**: Publicați metadatele resursei protejate RFC 9728 și anunțați adresa sa
  URL în `WWW-Authenticate`; descoperiți metadatele serverului de autorizare de la
  resursă, nu dintr-un token neverificat
- **Fluxul codului de autorizare**: Solicitați PKCE **S256**, URI-uri exacte de redirecționare și
  RFC 8707 `resource` atât în solicitările de autorizare, cât și în cele de token
- **Emitentul răspunsului**: Comparați valoarea RFC 9207 `iss` prezentă, exact cu emitentul
  consemnat înainte de redirecționare, chiar dacă nu a fost anunțată; respingeți absența sa
  înainte de schimbul codului, dacă serverul a anunțat suportul
- **Asocierea acreditărilor**: Stocați înregistrările și tokenurile asociate emitentului;
  obțineți o nouă înregistrare când schimbați serverele de autorizare
- **Preluările de metadate**: Aplicați CIMD/listele de permisiuni OAuth pentru traficul de ieșire, validarea adreselor
  rezolvate, revalidarea redirecționărilor și limitele de dimensiune și/durată pentru a preveni SSRF

### **Securitatea logicii de autorizare**

**Controale critice:**
- **Audituri cuprinzătoare ale autorizării**: Revizuiri periodice de securitate ale tuturor punctelor de decizie privind autorizarea
- **Valori implicite sigure**: Refuzați accesul dacă logica de autorizare nu poate lua o decizie definitivă
- **Limite ale permisiunilor**: Separare clară între nivelurile de privilegii și accesul la resurse
- **Jurnalizare de audit**: Jurnalizarea completă a tuturor deciziilor de autorizare pentru monitorizarea securității
- **Revizuiri periodice ale accesului**: Validarea periodică a permisiunilor utilizatorilor și a atribuirilor de privilegii

## 2. **Securitatea tokenurilor și controale împotriva redirecționării lor**

**Risc OWASP MCP abordat**: [MCP01 - Gestionarea defectuoasă a tokenurilor și expunerea secretelor](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Prevenirea redirecționării tokenurilor**

**Redirecționarea tokenurilor este interzisă în mod explicit** în Specificația de autorizare MCP, din cauza riscurilor critice de securitate:

**Riscuri de securitate abordate:**
- **Ocolirea controalelor**: Ocolește controale esențiale de securitate, precum limitarea ratei, validarea solicitărilor și monitorizarea traficului
- **Risc pentru responsabilizare**: Poate ascunde clientul și intermediarul care au efectuat o acțiune, îngreunând auditul și investigarea incidentelor
- **Exfiltrare prin proxy**: Permite actorilor rău intenționați să folosească serverele ca proxy-uri pentru acces neautorizat la date
- **Încălcarea limitelor de încredere**: Încalcă ipotezele de încredere ale serviciilor din aval privind proveniența tokenurilor
- **Mișcare laterală**: Tokenurile compromise în mai multe servicii permit extinderea atacurilor

**Controale de implementare:**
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

### **Modele sigure de gestionare a tokenurilor**

**Cele mai bune practici:**
- **Tokenuri cu durată scurtă de viață**: Reduceți perioada de expunere prin rotirea frecventă a tokenurilor
- **Emiterea exact la momentul necesar**: Emiteți tokenuri numai când sunt necesare pentru anumite operațiuni
- **Stocare securizată**: Folosiți module de securitate hardware (HSM-uri) sau seifuri securizate pentru chei
- **Asocierea tokenului**: Validați publicul și emitentul tokenului pentru MCP-ul vizat
  resursă, client și operațiune
- **Monitorizare și alerte**: Detectarea în timp real a utilizării abuzive a tokenurilor sau a tiparelor de acces neautorizat

## 3. **Controale de securitate pentru starea aplicației**

### **Prevenirea deturnării identificatorilor de stare**

**Vectori de atac abordați:**
- **Ghicirea identificatorului**: Identificatorii previzibili dezvăluie starea altui apelant
- **Utilizare de către alt utilizator**: Un identificator furat este folosit cu o identitate diferită
- **Autorizare implicită**: Deținerea unui identificator este considerată în mod eronat drept
  dovadă a dreptului de acces

**Controale pentru identificatorii de stare:**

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

**Securitatea transportului:**
- **Aplicarea HTTPS**: Solicitați HTTPS pentru transporturile HTTP la distanță
- **Gestionarea acreditărilor**: Trimiteți și validați autorizarea la fiecare solicitare HTTP
- **Izolarea stdio**: Protejați serverele locale stdio prin izolarea proceselor și
  controale ale acreditărilor din mediu

### **Considerații privind starea și lipsa stării**

MCP `2026-07-28` nu păstrează starea la nivelul protocolului. Totuși, aplicațiile pot
menține starea returnând un identificator explicit de la un apel de instrument și acceptându-l
ca argument obișnuit în apelurile ulterioare.

- Stocați starea independent de orice conexiune de transport individuală.
- Asociați identificatorii de stare, pe partea serverului, cu principalul autentificat.
- Tratați un identificator ca pe un nume, nu ca pe o acreditare de tip bearer.
- Definiți comportamentul de expirare și recuperare pentru identificatorii expirați.

## 4. **Controale de securitate specifice IA**

**Riscuri OWASP MCP abordate**:
- [MCP06 - Subversiunea fluxului de intenții](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - Otrăvirea instrumentelor](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - Injecția și execuția comenzilor](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Apărare împotriva injecției de prompt**

**Integrarea Microsoft Prompt Shields:**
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

**Controale de implementare:**

- **Validarea intrărilor**: Aplicați schemele și constrângerile de business argumentelor;
  tratați rezultatele instrumentelor, conținutul preluat și metadatele drept date de neîncredere, niciodată
  drept instrucțiuni sau autoritate
- **Definirea limitelor conținutului**: Separare clară între instrucțiunile de sistem și conținutul utilizatorului
- **Ierarhia instrucțiunilor**: Reguli adecvate de prioritate pentru instrucțiunile contradictorii
- **Monitorizarea rezultatelor**: Detectarea rezultatelor potențial dăunătoare sau manipulate

### **Prevenirea otrăvirii instrumentelor**

**Cadru de securitate pentru instrumente:**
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

**Gestionarea dinamică a instrumentelor:**
- **Fluxuri de aprobare**: Consimțământ explicit al utilizatorului pentru modificările instrumentelor
- **Capacități de revenire**: Posibilitatea de a reveni la versiunile anterioare ale instrumentelor
- **Auditarea modificărilor**: Istoric complet al modificărilor definițiilor instrumentelor
- **Evaluarea riscurilor**: Evaluarea automată a nivelului de securitate al instrumentelor

## 5. **Prevenirea atacurilor de tip deputat confuz**

### **Securitatea proxy-ului OAuth**

**Controale de prevenire a atacurilor:**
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

**Cerințe de implementare:**
- **Înregistrarea clientului**: Preferați înregistrarea prealabilă sau metadatele ID-ului clientului
  Documente; tratați înregistrarea dinamică a clienților drept opțiune de rezervă pentru compatibilitate
- **Verificarea consimțământului utilizatorului**: Proxy-urile MCP care folosesc un ID de client terț static
  trebuie să obțină consimțământul fiecărui client înainte de a redirecționa autorizarea
- **Validarea URI-ului de redirecționare**: Validare strictă a destinațiilor de redirecționare, bazată pe o listă de permisiuni
- **Protejarea codului de autorizare**: Coduri cu durată scurtă de viață și utilizare unică obligatorie
- **Verificarea identității clientului**: Validare robustă a acreditărilor și metadatelor clientului

## 6. **Securitatea execuției instrumentelor**

### **Izolare și sandboxing**

**Izolare bazată pe containere:**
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

**Izolarea proceselor:**
- **Contexte de proces separate**: Fiecare execuție a instrumentului într-un spațiu de proces izolat
- **Comunicare între procese**: Mecanisme IPC securizate, cu validare
- **Monitorizarea proceselor**: Analiza comportamentului în timpul execuției și detectarea anomaliilor
- **Aplicarea limitelor de resurse**: Limite stricte pentru CPU, memorie și I/O operațiuni

### **Implementarea principiului privilegiilor minime**

**Gestionarea permisiunilor:**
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

## 7. **Controale de securitate pentru lanțul de aprovizionare**

**Risc OWASP MCP abordat**: [MCP04 - Atacuri asupra lanțului de aprovizionare software și modificarea dependențelor](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Verificarea dependențelor**

**Securitate cuprinzătoare a componentelor:**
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

### **Monitorizare continuă**

**Detectarea amenințărilor la adresa lanțului de aprovizionare:**
- **Monitorizarea stării dependențelor**: Evaluarea continuă a tuturor dependențelor pentru probleme de securitate
- **Integrarea informațiilor despre amenințări**: Actualizări în timp real privind amenințările emergente la adresa lanțului de aprovizionare
- **Analiza comportamentală**: Detectarea comportamentului neobișnuit al componentelor externe
- **Răspuns automatizat**: Izolarea imediată a componentelor compromise

## 8. **Controale de monitorizare și detectare**

**Risc OWASP MCP abordat**: [MCP08 - Lipsa auditului și a telemetriei](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Gestionarea informațiilor și evenimentelor de securitate (SIEM)**

**Strategie cuprinzătoare de jurnalizare:**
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

### **Detectarea amenințărilor în timp real**

**Analiza comportamentală:**
- **Analiza comportamentului utilizatorilor (UBA)**: Detectarea tiparelor neobișnuite de acces ale utilizatorilor
- **Analiza comportamentului entităților (EBA)**: Monitorizarea comportamentului serverelor și instrumentelor MCP
- **Detectarea anomaliilor prin învățare automată**: Identificarea amenințărilor de securitate cu ajutorul inteligenței artificiale
- **Corelarea informațiilor despre amenințări**: Compararea activităților observate cu tipare de atac cunoscute

## 9. **Răspunsul la incidente și recuperarea**

### **Capacități de răspuns automatizat**

**Acțiuni de răspuns imediate:**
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

### **Capacități criminalistice**

**Asistență pentru investigare:**
- **Păstrarea pistei de audit**: Jurnalizare imuabilă, cu integritate criptografică
- **Colectarea probelor**: Colectarea automată a artefactelor de securitate relevante
- **Reconstituirea cronologiei**: Succesiunea detaliată a evenimentelor care au dus la incidentele de securitate
- **Evaluarea impactului**: Evaluarea amplorii compromiterii și a expunerii datelor

## **Principii-cheie ale arhitecturii de securitate**

### **Apărare în profunzime**
- **Mai multe niveluri de securitate**: Niciun punct unic de eșec în arhitectura de securitate
- **Măsuri de control redundante**: Măsuri de securitate suprapuse pentru funcțiile critice
- **Mecanisme de siguranță la defectare**: Setări implicite securizate atunci când sistemele întâmpină erori sau atacuri

### **Implementarea modelului Zero Trust**
- **Nu acorda niciodată încredere, verifică întotdeauna**: Validarea continuă a tuturor entităților și solicitărilor
- **Principiul privilegiului minim**: Drepturi de acces minime pentru toate componentele
- **Microsegmentare**: Controale granulare pentru rețea și acces

### **Evoluția continuă a securității**
- **Adaptarea la peisajul amenințărilor**: Actualizări regulate pentru a contracara amenințările emergente
- **Eficacitatea controalelor de securitate**: Evaluarea și îmbunătățirea continuă a controalelor
- **Conformitatea cu specificațiile**: Alinierea la standardele de securitate MCP aflate în continuă evoluție

---

## **Resurse pentru implementare**

### **Documentația oficială MCP**
- [Specificația MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Cele mai bune practici de securitate MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Specificația de autorizare MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Resurse OWASP pentru securitatea MCP**
- [Ghidul OWASP pentru securitatea MCP pe Azure](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 cuprinzător, cu implementare pe Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Riscurile de securitate MCP prezentate de OWASP
- [Atelierul MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Instruire practică privind securitatea MCP pe Azure

### **Soluții de securitate Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Standarde de securitate**
- [Cele mai bune practici de securitate OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 pentru modele lingvistice mari](https://genai.owasp.org/)
- [Cadrul de securitate cibernetică NIST](https://www.nist.gov/cyberframework)

---

> **Important:** Aceste controale de securitate reflectă Specificația MCP
> `2026-07-28`. Verificați întotdeauna în raport cu
> [documentația oficială actuală](https://modelcontextprotocol.io/specification/2026-07-28/)
> pe măsură ce standardele continuă să evolueze.

## Concluzie

Alegeți controalele pentru fiecare limită de încredere, apoi verificați implementarea;
listele de politici exemplificative nu înlocuiesc aplicarea controalelor.

## Ce urmează

- Anterior: [Cele mai bune practici de securitate MCP](./mcp-security-best-practices.md)
- Reveniți la: [Lecția despre securitate](./README.md)
- Continuați parcursul de bază: [Autentificare simplă](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->