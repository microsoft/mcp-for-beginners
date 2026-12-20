# Säkerhetskontroller för MCP

Den här lektionen utgår från [MCP-specifikationen 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivå:** Avancerad referens. **Beräknad tid:** 40 minuter, exklusive förberedelser.

**Förkunskaper:** Slutför [säkerhetslektionen](./README.md) och
[referensen om bästa säkerhetspraxis](./mcp-security-best-practices.md) först.
En tokens **målgrupp** anger avsedd tjänst; en **omfattning** anger en
tillåten åtgärd. De [avancerade termerna](./README.md#terms-for-the-advanced-references)
definierar OAuth- och begärandemodelltermerna som används nedan. YAML-blocken är
illustrativa policyer, inte körbar konfiguration.

## Lärandemål

När du har läst den här referensen kommer du att kunna:

- Koppla en begärd åtgärd till kontroller för behörighet, tillstånd och innehållshantering.
- Identifiera vad en kontroll gör och vad som fortfarande måste verifieras oberoende.

## Använd kontrollerna

Läs avsnitt 1–4 vid en första granskning: behörighet för begäranden, token, tillstånd
och opålitligt innehåll. Välj en verklig åtgärd och dokumentera anroparen,
resursen, den behörighet som krävs och vad som händer om verifieringen misslyckas.
Avsnitt 5–9 behandlar ytterligare kontroller för proxyer, isolering, programvaruförsörjningskedjan och drift
för mer komplexa system.

**Kontrollfråga:** En anropare har en giltig token och en referens som tillhör en annan användare.
Kan servern returnera den användarens data? Nej. Den måste kontrollera att den autentiserade
anroparen har behörighet att använda referensen; en referens som är svår att gissa är inget bevis på
ägarskap. Kopiera inte den illustrativa YAML-koden till en produktionskonfiguration.

> **Aktuell standard:** Det här dokumentet återspeglar
> [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> och den officiella
> [MCP:s bästa säkerhetspraxis](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Använd [de aktuella behörighetskraven](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
och modulens [checklista för begärandemodellen och OAuth](./README.md#secure-the-current-request-model)
tillsammans med dessa kontroller. Det körbara [behörighetsexemplet](./samples/cimd-dcr-auth/README.md)
använder SDK 2.4.0 med HTTP-servering som endast stöder moderna protokoll.

## Begärandegränser

Auktorisera varje POST separat. Kräv de reserverade fälten för varje begäran `_meta`
och överensstämmande `MCP-Protocol-Version`, `Mcp-Method`, samt tillämpliga
`Mcp-Name` headers. Validera `Host` och ett angivet `Origin`, även bakom en
proxy; lita endast på vidarebefordrade headers från en uttryckligen betrodd proxy.
Det finns ingen initieringshandskakning, sessions-ID, GET-händelseslutpunkt eller
sessionsomfattande behörighetstilldelning i MCP `2026-07-28`.

Använd `server/discover` för funktioner. Håll cachade resultat som beror på anroparen
privata (`cacheScope: "private"`); `ttlMs` är en indikation på aktualitet, inte en behörighet
att kringgå auktorisering. Resultat använder `resultType`; MRTR-återförsök skickar med
`inputResponses` och ogenomskinliga `requestState` och kräver samma behörighetskontroller
som det ursprungliga anropet. Skydda känsligt tillstånd mot manipulering,
återanvändning mellan användare, utgång och återuppspelning.

Model Context Protocol (MCP) har mognat avsevärt, med förbättrade säkerhetskontroller som hanterar både traditionella säkerhetshot mot programvara och AI-specifika hot. Det här dokumentet innehåller omfattande säkerhetskontroller för säkra MCP-implementationer i linje med OWASP MCP Top 10-ramverket.

## 🏔️ Praktisk säkerhetsutbildning

För praktisk erfarenhet av säkerhetsimplementation rekommenderar vi **[workshopen MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** – en omfattande, guidad expedition för att säkra MCP-servrar i Azure med metoden ”sårbar → utnyttja → åtgärda → validera”.

Alla säkerhetskontroller i det här dokumentet följer **[OWASP:s MCP Azure-säkerhetsguide](https://microsoft.github.io/mcp-azure-security-guide/)**, som innehåller referensarkitekturer och implementeringsvägledning för Azure-specifika risker i OWASP MCP Top 10.

## **OBLIGATORISKA säkerhetskrav**

### **Kritiska förbud i MCP-specifikationen:**

> **FÖRBJUDET**: MCP-servrar **FÅR INTE** acceptera token som inte uttryckligen har utfärdats för MCP-servern
>
> **FÖRBJUDET**: MCP-servrar **FÅR INTE** betrakta innehav av en tillståndsreferens som autentisering
>
> **OBLIGATORISKT**: MCP-servrar som implementerar auktorisering **MÅSTE** verifiera ALLA inkommande begäranden
>
> **OBLIGATORISKT**: MCP-proxyservrar som använder ett statiskt klient-ID från tredje part
> **MÅSTE** inhämta samtycke för varje MCP-klient innan auktoriseringen vidarebefordras

---

## 1. **Kontroller för autentisering och auktorisering**

### **Integration med extern identitetsleverantör**

**MCP-specifikationen `2026-07-28`** gör det möjligt för MCP-servrar att delegera
autentisering till externa identitetsleverantörer. Auktorisering för HTTP-
transporter utvärderas för varje begäran; lokala stdio-servrar hämtar autentiseringsuppgifter
från sin miljö i stället.

**OWASP MCP-risk som hanteras**: [MCP07 – Otillräcklig autentisering och auktorisering](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Säkerhetsfördelar:**
1. **Minskar riskerna med egenutvecklad autentisering**: Undviker att du själv behöver implementera en identitetsleverantör; servern måste fortfarande validera token och tillämpa behörigheter
2. **Säkerhet på företagsnivå**: Utnyttjar etablerade identitetsleverantörer som Microsoft Entra ID med avancerade säkerhetsfunktioner
3. **Centraliserad identitetshantering**: Förenklar hantering av användarlivscykeln, åtkomstkontroll och efterlevnadsgranskning
4. **Flerfaktorsautentisering**: Ärv MFA-funktioner från identitetsleverantörer för företag
5. **Principer för villkorlig åtkomst**: Dra nytta av riskbaserade åtkomstkontroller och adaptiv autentisering

**Implementeringskrav:**
- **Klientregistrering**: Föredra Client ID Metadata Documents eller
  förhandsregistrering; använd endast den föråldrade dynamiska klientregistreringen för
  kompatibilitet
- **Validering av tokenmålgrupp**: Verifiera att alla token uttryckligen har utfärdats för MCP-servern
- **Verifiering av utfärdare**: Validera att tokenutfärdaren överensstämmer med den förväntade identitetsleverantören
- **Signaturverifiering**: Kryptografisk validering av tokenintegritet
- **Kontroll av giltighetstid**: Tillämpa tokenens giltighetstid strikt
- **Validering av omfattning**: Säkerställ att token innehåller lämpliga behörigheter för begärda åtgärder
- **Upptäckt**: Publicera RFC 9728 Protected Resource Metadata och ange dess
  URL i `WWW-Authenticate`; hämta metadata för auktoriseringsservern från
  resursen, inte från en overifierad token
- **Auktoriseringskodflöde**: Kräv PKCE **S256**, exakta omdirigerings-URI:er och
  RFC 8707 `resource` i både auktoriserings- och tokenbegäranden
- **Utfärdare i svaret**: Jämför ett angivet RFC 9207-värde `iss` exakt med utfärdaren
  som registrerades före omdirigeringen, även om det inte annonserats; avvisa om det saknas
  när servern har annonserat stöd, innan en kod växlas in
- **Bindning av autentiseringsuppgifter**: Lagra registreringar och token efter utfärdare;
  skaffa en ny registrering när du byter auktoriseringsservrar
- **Metadatahämtningar**: Tillämpa CIMD/allowlistor för OAuth-trafik utåt och validering av
  upplösta adresser, omvalidering av omdirigeringar samt gränser för storlek och/tidsgränser för att förhindra SSRF

### **Säkerhet i auktoriseringslogik**

**Kritiska kontroller:**
- **Omfattande granskningar av auktorisering**: Regelbundna säkerhetsgranskningar av alla beslutspunkter för auktorisering
- **Säkra standardinställningar**: Neka åtkomst när auktoriseringslogiken inte kan fatta ett entydigt beslut
- **Behörighetsgränser**: Tydlig åtskillnad mellan olika behörighetsnivåer och resursåtkomst
- **Granskningsloggning**: Fullständig loggning av alla auktoriseringsbeslut för säkerhetsövervakning
- **Regelbundna åtkomstgranskningar**: Periodisk validering av användarbehörigheter och tilldelade privilegier

## 2. **Tokensäkerhet och kontroller mot vidarebefordran**

**OWASP MCP-risk som hanteras**: [MCP01 – Felaktig tokenhantering och exponering av hemligheter](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Förhindra vidarebefordran av token**

**Vidarebefordran av token är uttryckligen förbjuden** i MCP:s auktoriseringsspecifikation på grund av kritiska säkerhetsrisker:

**Säkerhetsrisker som hanteras:**
- **Kringgående av kontroller**: Kringgår viktiga säkerhetskontroller som hastighetsbegränsning, validering av begäranden och trafikövervakning
- **Risk för bristande ansvarsskyldighet**: Kan dölja vilken klient och mellanhand som utförde en åtgärd, vilket försvårar granskning och incidentutredning
- **Exfiltrering via proxy**: Gör det möjligt för illvilliga aktörer att använda servrar som proxyer för obehörig dataåtkomst
- **Överträdelse av tillitsgränser**: Bryter mot nedströms tjänsters antaganden om tokenens ursprung
- **Sidledsförflyttning**: Komprometterade token mellan flera tjänster möjliggör en bredare spridning av angrepp

**Implementeringskontroller:**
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

### **Säkra mönster för tokenhantering**

**Bästa praxis:**
- **Kortlivade token**: Minimera exponeringstiden med frekvent tokenrotation
- **Utfärdande vid behov**: Utfärda token endast när de behövs för specifika åtgärder
- **Säker lagring**: Använd hårdvarusäkerhetsmoduler (HSM:er) eller säkra nyckelvalv
- **Tokenbindning**: Validera tokenmålgrupp och utfärdare för avsedd MCP-
  resurs, klient och åtgärd
- **Övervakning och aviseringar**: Identifiering i realtid av tokenmissbruk eller mönster för obehörig åtkomst

## 3. **Säkerhetskontroller för applikationstillstånd**

### **Förhindra kapning av tillståndsreferenser**

**Angreppsvektorer som hanteras:**
- **Gissning av referenser**: Förutsägbara identifierare kan röja en annan anropares tillstånd
- **Återanvändning mellan användare**: En stulen referens används med en annan identitet
- **Implicit auktorisering**: Innehav av en referens behandlas felaktigt som
  bevis på åtkomst

**Kontroller för tillståndsreferenser:**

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

**Transportsäkerhet:**
- **Krav på HTTPS**: Kräv HTTPS för fjärrtransporter via HTTP
- **Hantering av autentiseringsuppgifter**: Skicka och validera auktorisering vid varje HTTP-begäran
- **Isolering av stdio**: Skydda lokala stdio-servrar med processisolering och
  kontroller av autentiseringsuppgifter i miljön

### **Att tänka på kring tillståndsbaserat kontra tillståndslöst**

MCP `2026-07-28` är tillståndslöst på protokollnivån. Applikationer kan ändå
bibehålla tillstånd genom att returnera en uttrycklig referens från ett verktygsanrop och ta emot
den som ett vanligt argument i senare anrop.

- Lagra tillstånd oberoende av en enskild transportanslutning.
- Bind tillståndsreferenser till den autentiserade huvudmannen på serversidan.
- Behandla en referens som ett namn, inte som en bärauppgift.
- Definiera hur utgång och återhämtning ska hanteras för inaktuella referenser.

## 4. **AI-specifika säkerhetskontroller**

**OWASP MCP-risker som hanteras**:
- [MCP06 – Manipulering av avsiktsflödet](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 – Förgiftning av verktyg](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 – Kommandoinjektion och körning](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Skydd mot promptinjektion**

**Integration med Microsoft Prompt Shields:**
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

**Implementeringskontroller:**

- **Validering av indata**: Tillämpa scheman och verksamhetsregler på argument;
  behandla verktygsutdata, hämtat innehåll och metadata som opålitliga data, aldrig
  som instruktioner eller auktoritet
- **Definiera innehållsgränser**: Tydlig åtskillnad mellan systeminstruktioner och användarinnehåll
- **Instruktionshierarki**: Lämpliga prioritetsregler för motstridiga instruktioner
- **Övervakning av utdata**: Identifiering av potentiellt skadliga eller manipulerade utdata

### **Förhindra förgiftning av verktyg**

**Ramverk för verktygssäkerhet:**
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

**Dynamisk verktygshantering:**
- **Godkännandeflöden**: Uttryckligt användarsamtycke för ändringar av verktyg
- **Möjlighet till återställning**: Möjlighet att återgå till tidigare verktygsversioner
- **Ändringsgranskning**: Fullständig historik över ändringar av verktygsdefinitioner
- **Riskbedömning**: Automatiserad utvärdering av verktygens säkerhetsläge

## 5. **Förhindra förvirrad ställföreträdare-angrepp**

### **Säkerhet för OAuth-proxy**

**Kontroller för att förhindra angrepp:**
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

**Implementeringskrav:**
- **Klientregistrering**: Föredra förhandsregistrering eller Client ID Metadata
  Documents; behandla dynamisk klientregistrering som en reservlösning för kompatibilitet
- **Verifiering av användarsamtycke**: MCP-proxyer som använder ett statiskt klient-ID från tredje part
  måste inhämta samtycke per klient innan auktorisering vidarebefordras
- **Validering av omdirigerings-URI**: Strikt validering av omdirigeringsmål med tillåtelselista
- **Skydd av auktoriseringskod**: Kortlivade koder som endast får användas en gång
- **Verifiering av klientidentitet**: Robust validering av klientautentiseringsuppgifter och metadata

## 6. **Säkerhet vid verktygskörning**

### **Sandboxning och isolering**

**Containerbaserad isolering:**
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

**Processisolering:**
- **Separata processkontexter**: Varje verktygskörning i ett isolerat processutrymme
- **Kommunikation mellan processer**: Säkra IPC-mekanismer med validering
- **Processövervakning**: Analys av körningsbeteende och avvikelseidentifiering
- **Resursbegränsning**: Hårda gränser för CPU, minne och I/O-operationer

### **Implementering av minsta privilegium**

**Behörighetshantering:**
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

## 7. **Säkerhetskontroller för programvaruförsörjningskedjan**

**OWASP MCP-risk som hanteras**: [MCP04 – Angrepp mot programvaruförsörjningskedjan och manipulering av beroenden](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Verifiering av beroenden**

**Omfattande komponentsäkerhet:**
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

### **Kontinuerlig övervakning**

**Identifiering av hot mot försörjningskedjan:**
- **Övervakning av beroendenas hälsa**: Kontinuerlig bedömning av alla beroenden med avseende på säkerhetsproblem
- **Integration av hotinformation**: Uppdateringar i realtid om nya hot mot försörjningskedjan
- **Beteendeanalys**: Identifiering av ovanligt beteende i externa komponenter
- **Automatiserad respons**: Omedelbar isolering av komprometterade komponenter

## 8. **Kontroller för övervakning och identifiering**

**OWASP MCP-risk som hanteras**: [MCP08 – Brist på granskning och telemetri](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Säkerhetsinformation och händelsehantering (SIEM)**

**Omfattande loggningsstrategi:**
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

### **Hotdetektering i realtid**

**Beteendeanalys:**
- **Analys av användarbeteende (UBA)**: Identifiering av ovanliga åtkomstmönster hos användare
- **Analys av enhetsbeteende (EBA)**: Övervakning av MCP-serverns och verktygens beteende
- **Anomalidetektering med maskininlärning**: AI-driven identifiering av säkerhetshot
- **Korrelation av hotinformation**: Jämförelse av observerade aktiviteter med kända attackmönster

## 9. **Incidenthantering och återställning**

### **Automatiserade svarsfunktioner**

**Omedelbara svarsåtgärder:**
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

### **Forensiska funktioner**

**Stöd för utredning:**
- **Bevarande av granskningsspår**: Oföränderlig loggning med kryptografisk integritet
- **Insamling av bevismaterial**: Automatisk insamling av relevanta säkerhetsartefakter
- **Återskapande av tidslinje**: Detaljerad händelsekedja som ledde fram till säkerhetsincidenter
- **Konsekvensbedömning**: Utvärdering av intrångets omfattning och dataexponeringen

## **Viktiga principer för säkerhetsarkitektur**

### **Djupförsvar**
- **Flera säkerhetslager**: Ingen enskild felpunkt i säkerhetsarkitekturen
- **Redundanta kontroller**: Överlappande säkerhetsåtgärder för kritiska funktioner
- **Felsäkra mekanismer**: Säkra standardinställningar när system stöter på fel eller attacker

### **Implementering av Zero Trust**
- **Lita aldrig, verifiera alltid**: Kontinuerlig validering av alla entiteter och förfrågningar
- **Principen om minsta privilegium**: Minimala åtkomsträttigheter för alla komponenter
- **Mikrosegmentering**: Finmaskiga nätverks- och åtkomstkontroller

### **Kontinuerlig säkerhetsutveckling**
- **Anpassning till hotlandskapet**: Regelbundna uppdateringar för att hantera nya hot
- **Säkerhetskontrollernas effektivitet**: Löpande utvärdering och förbättring av kontroller
- **Efterlevnad av specifikationer**: Anpassning till föränderliga MCP-säkerhetsstandarder

---

## **Implementeringsresurser**

### **Officiell MCP-dokumentation**
- [MCP-specifikationen (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Bästa praxis för MCP-säkerhet](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP-auktoriseringsspecifikationen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP-resurser för MCP-säkerhet**
- [OWASP:s guide till MCP-säkerhet i Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Omfattande OWASP MCP Top 10 med Azure-implementering
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Officiella säkerhetsrisker för OWASP MCP
- [Workshoppen på MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktisk säkerhetsutbildning för MCP på Azure

### **Microsofts säkerhetslösningar**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Säkerhetsstandarder**
- [Bästa praxis för OAuth 2.0-säkerhet (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 för stora språkmodeller](https://genai.owasp.org/)
- [NIST:s ramverk för cybersäkerhet](https://www.nist.gov/cyberframework)

---

> **Viktigt:** Dessa säkerhetskontroller återspeglar MCP-specifikationen
> `2026-07-28`. Kontrollera alltid mot den
> [aktuella officiella dokumentationen](https://modelcontextprotocol.io/specification/2026-07-28/)
> eftersom standarderna fortsätter att utvecklas.

## Viktig slutsats

Välj kontroller för varje tillitsgräns och verifiera sedan implementeringen;
exempelpolicyerna ersätter inte tillämpning av kontrollerna.

## Nästa steg

- Föregående: [Bästa praxis för MCP-säkerhet](./mcp-security-best-practices.md)
- Tillbaka till: [Säkerhetslektion](./README.md)
- Fortsätt den grundläggande genomgången: [Enkel autentisering](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->