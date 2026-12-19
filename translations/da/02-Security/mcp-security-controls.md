# MCP-sikkerhedskontroller

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau:** Avanceret reference. **Anslået tid:** 40 minutter, eksklusive opsætning.

**Forudsætninger:** Gennemfør først [sikkerhedslektionen](./README.md) og
[referencen til bedste sikkerhedspraksis](./mcp-security-best-practices.md) .
Tokenets **audience** angiver den tilsigtede tjeneste; et **scope** angiver en
tilladt handling. De [avancerede termer](./README.md#terms-for-the-advanced-references)
definerer de OAuth- og anmodningsmodeltermer, der bruges nedenfor. YAML-blokkene er
illustrative politikker, ikke eksekverbar konfiguration.

## Læringsmål

Når du har læst denne reference, kan du:

- Knytte en anmodet handling til kontroller for autorisation, tilstand og indholdshåndtering.
- Identificere, hvad en kontrol gør, og hvad der stadig skal verificeres uafhængigt.

## Brug kontrollerne

Læs afsnit 1–4 først: autorisation af anmodninger, tokens, tilstand
og ikke-betroet indhold. Vælg en reel handling, og notér den kaldende part,
ressourcen, den påkrævede tilladelse, og hvad der sker, hvis verificeringen mislykkes.
Afsnit 5–9 dækker yderligere kontroller for proxyer, isolation, forsyningskæde og drift
til mere komplekse systemer.

**Kontrollér:** En kaldende part har et gyldigt token og et handle, der tilhører en anden bruger.
Kan serveren returnere den brugers data? Nej. Den skal kontrollere, at den godkendte
kaldende part har tilladelse til at bruge det pågældende handle; et handle, der ikke kan gættes, er ikke bevis på
ejerskab. Kopiér ikke den illustrative YAML ind i en produktionskonfiguration.

> **Gældende standard:** Dette dokument afspejler
> [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> og den officielle
> [MCP's bedste sikkerhedspraksis](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Brug [de gældende autorisationskrav](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
og modulets [tjekliste for anmodningsmodel og OAuth](./README.md#secure-the-current-request-model)
sammen med disse kontroller. Det eksekverbare [autorisations-eksempel](./samples/cimd-dcr-auth/README.md)
bruger SDK 2.4.0 med HTTP-servering, der kun understøtter moderne funktioner.

## Grænser for anmodninger

Autoriser hver POST separat. Kræv de reserverede felter for hver anmodning `_meta`
og et matchende `MCP-Protocol-Version`, `Mcp-Method`, samt relevante
`Mcp-Name` headere. Valider `Host` og et tilstedeværende `Origin`, også bag en
proxy; stol kun på videresendte headere fra en udtrykkeligt betroet proxy.
Der er ingen initialiseringshåndtryk, sessions-ID, GET-hændelsesendepunkt eller
sessionsdækkende tilladelsestildeling i MCP `2026-07-28`.

Brug `server/discover` til funktioner. Hold cachelagrede resultater, der afhænger af den kaldende part,
private (`cacheScope: "private"`); `ttlMs` er et tip om aktualitet, ikke en tilladelse
til at omgå autorisation. Resultater bruger `resultType`; MRTR-gentagelser medfører
`inputResponses` og uigennemsigtige `requestState` og kræver de samme autorisations
kontroller som det oprindelige kald. Beskyt følsom tilstand mod manipulation,
genbrug på tværs af brugere, udløb og replay.

Model Context Protocol (MCP) er modnet betydeligt med forbedrede sikkerhedskontroller, der adresserer både traditionel softwaresikkerhed og AI-specifikke trusler. Dette dokument indeholder omfattende sikkerhedskontroller til sikre MCP-implementeringer, der er i overensstemmelse med OWASP MCP Top 10-rammeværket.

## 🏔️ Praktisk sikkerhedstræning

Hvis du vil have praktisk erfaring med implementering af sikkerhed, anbefaler vi **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** – en omfattende, guidet ekspedition i sikring af MCP-servere i Azure ved hjælp af metoden »sårbar → udnyt → ret → validér«.

Alle sikkerhedskontroller i dette dokument er i overensstemmelse med **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, som indeholder referencearkitekturer og implementeringsvejledning, der er specifik for Azure, til risiciene i OWASP MCP Top 10.

## **OBLIGATORISKE sikkerhedskrav**

### **Kritiske forbud i MCP-specifikationen:**

> **FORBUDT**: MCP-servere **MÅ IKKE** acceptere tokens, der ikke udtrykkeligt er udstedt til MCP-serveren
>
> **FORBUDT**: MCP-servere **MÅ IKKE** betragte besiddelse af et state-handle som autentificering
>
> **PÅKRÆVET**: MCP-servere, der implementerer autorisation **SKAL** verificere ALLE indgående anmodninger
>
> **OBLIGATORISK**: MCP-proxyservere, der bruger et statisk tredjeparts-klient-ID
> **SKAL** indhente samtykke for hver MCP-klient, før autorisation videresendes

---

## 1. **Kontroller for autentificering og autorisation**

### **Integration med ekstern identitetsudbyder**

**MCP-specifikationen `2026-07-28`** giver MCP-servere mulighed for at uddelegere
autentificering til eksterne identitetsudbydere. Autorisation for HTTP
transporter vurderes for hver anmodning; lokale stdio-servere henter legitimationsoplysninger
fra deres miljø i stedet.

**Adresseret OWASP MCP-risiko**: [MCP07 – Utilstrækkelig autentificering og autorisation](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Sikkerhedsfordele:**
1. **Reducerer risici ved brugerdefineret autentificering**: Undgår, at du selv implementerer en identitetsudbyder; serveren skal stadig validere tokens og håndhæve tilladelser
2. **Sikkerhed i virksomhedsklasse**: Udnytter etablerede identitetsudbydere som Microsoft Entra ID med avancerede sikkerhedsfunktioner
3. **Centraliseret identitetsstyring**: Forenkler brugerens livscyklusstyring, adgangskontrol og compliance-revision
4. **Multifaktorgodkendelse**: Arver MFA-funktioner fra identitetsudbydere til virksomheder
5. **Politikker for betinget adgang**: Drager fordel af risikobaseret adgangskontrol og adaptiv autentificering

**Implementeringskrav:**
- **Klientregistrering**: Foretræk Client ID Metadata Documents eller
  forhåndsregistrering; brug kun forældet Dynamic Client Registration af hensyn til
  kompatibilitet
- **Validering af token-audience**: Verificér, at alle tokens udtrykkeligt er udstedt til MCP-serveren
- **Verificering af udsteder**: Validér, at tokenets udsteder svarer til den forventede identitetsudbyder
- **Signaturverificering**: Kryptografisk validering af tokenets integritet
- **Håndhævelse af udløb**: Streng håndhævelse af grænser for tokenets levetid
- **Validering af scope**: Sørg for, at tokens indeholder passende tilladelser til de anmodede handlinger
- **Registrering**: Publicér RFC 9728 Protected Resource Metadata, og annoncér dens
  URL i `WWW-Authenticate`; find metadata for autorisationsserveren via
  ressourcen, ikke via et ikke-verificeret token
- **Autorisation code flow**: Kræv PKCE **S256**, eksakte URI'er for omdirigering og
  RFC 8707 `resource` i både autorisations- og tokenanmodninger
- **Udsteder for svar**: Sammenlign en eventuel RFC 9207 `iss` nøjagtigt med udstederen
  der blev registreret før omdirigeringen, også uden annoncering; afvis manglende værdi
  når serveren har annonceret understøttelse, før en kode udveksles
- **Binding af legitimationsoplysninger**: Gem registreringer og tokens med nøgle efter udsteder;
  hent en ny registrering, når du skifter autorisationsserver
- **Metadatahentninger**: Håndhæv CIMD/OAuth-allowlister for udgående trafik, validering af
  løste adresser, reverificering af omdirigeringer og størrelses-/og tidsgrænser for at forhindre SSRF

### **Sikkerhed for autorisationslogik**

**Kritiske kontroller:**
- **Omfattende autorisationsrevisioner**: Regelmæssige sikkerhedsgennemgange af alle beslutningspunkter for autorisation
- **Sikre standardindstillinger**: Afvis adgang, når autorisationslogikken ikke kan træffe en entydig beslutning
- **Tilladelsesgrænser**: Tydelig adskillelse mellem forskellige privilegieniveauer og ressourceadgang
- **Revisionslogning**: Fuldstændig logning af alle autorisationsbeslutninger til sikkerhedsovervågning
- **Regelmæssige adgangsrevisioner**: Periodisk validering af brugertilladelser og tildelte privilegier

## 2. **Tokensikkerhed og kontroller mod videresendelse**

**Adresseret OWASP MCP-risiko**: [MCP01 – Fejlbehæftet tokenhåndtering og eksponering af hemmeligheder](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Forebyggelse af token-videresendelse**

**Videresendelse af tokens er udtrykkeligt forbudt** i MCP's autorisationsspecifikation på grund af kritiske sikkerhedsrisici:

**Sikkerhedsrisici, der adresseres:**
- **Omgåelse af kontroller**: Omgår vigtige sikkerhedskontroller som hastighedsbegrænsning, validering af anmodninger og trafikovervågning
- **Risiko for manglende ansvarlighed**: Kan skjule, hvilken klient og mellemmand der udførte en handling, hvilket gør revision og undersøgelse af hændelser vanskeligere
- **Eksfiltrering via proxy**: Gør det muligt for ondsindede aktører at bruge servere som proxyer til uautoriseret dataadgang
- **Brud på tillidsgrænser**: Bryder downstream-tjenesters antagelser om tillid til tokens oprindelse
- **Lateral bevægelse**: Kompromitterede tokens på tværs af flere tjenester muliggør en bredere udvidelse af angreb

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

### **Sikre mønstre for tokenhåndtering**

**Bedste praksis:**
- **Tokens med kort levetid**: Begræns eksponeringsvinduet med hyppig rotation af tokens
- **Udstedelse lige efter behov**: Udsted kun tokens, når de er nødvendige til bestemte handlinger
- **Sikker opbevaring**: Brug hardwarebaserede sikkerhedsmoduler (HSM'er) eller sikre nøglebokse
- **Tokenbinding**: Validér tokenets audience og udsteder for den tilsigtede MCP
  ressource, klient og handling
- **Overvågning og alarmering**: Registrering i realtid af misbrug af tokens eller mønstre for uautoriseret adgang

## 3. **Sikkerhedskontroller for applikationstilstand**

### **Forebyggelse af kapring af state-handle**

**Angrebsvektorer, der adresseres:**
- **Gætning af handle**: Forudsigelige identifikatorer afslører en anden kaldende parts tilstand
- **Genbrug på tværs af brugere**: Et stjålet handle bruges med en anden identitet
- **Implicit autorisation**: Besiddelse af et handle betragtes fejlagtigt som
  bevis på adgang

**Kontroller for state-handle:**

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

**Transportsikkerhed:**
- **Håndhævelse af HTTPS**: Kræv HTTPS til eksterne HTTP-transporter
- **Håndtering af legitimationsoplysninger**: Send og validér autorisation ved hver HTTP-anmodning
- **stdio-isolation**: Beskyt lokale stdio-servere med procesisolation og
  kontroller af miljømæssige legitimationsoplysninger

### **Overvejelser om tilstandsfuld kontra tilstandsløs drift**

MCP `2026-07-28` er tilstandsløs på protokolniveau. Applikationer kan stadig
vedligeholde tilstand ved at returnere et eksplicit handle fra ét værktøjskald og acceptere
det som et almindeligt argument i senere kald.

- Gem tilstand uafhængigt af enhver enkelt transportforbindelse.
- Knyt state-handles til den autentificerede principal på serversiden.
- Behandl et handle som et navn, ikke som en bearer-legitimationsoplysning.
- Definér udløbs- og gendannelsesadfærd for forældede handles.

## 4. **AI-specifikke sikkerhedskontroller**

**Adresserede OWASP MCP-risici**:
- [MCP06 – Manipulation af hensigtsflow](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 – Værktøjsforgiftning](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 – Kommandoinjektion og -kørsel](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Forsvar mod promptinjektion**

**Integration af Microsoft Prompt Shields:**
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

- **Inputvalidering**: Håndhæv skemaer og forretningsmæssige begrænsninger for argumenter;
  behandl værktøjsoutput, hentet indhold og metadata som ikke-betroede data, aldrig
  som instruktioner eller autoritet
- **Definition af indholdsgrænser**: Tydelig adskillelse mellem systeminstruktioner og brugerindhold
- **Instruktionshierarki**: Korrekte prioritetsregler for modstridende instruktioner
- **Outputovervågning**: Registrering af potentielt skadelige eller manipulerede outputs

### **Forebyggelse af værktøjsforgiftning**

**Sikkerhedsrammeværk for værktøjer:**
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

**Dynamisk værktøjsstyring:**
- **Godkendelsesworkflows**: Udtrykkeligt brugersamtykke til ændringer af værktøjer
- **Mulighed for tilbagerulning**: Mulighed for at vende tilbage til tidligere versioner af værktøjer
- **Ændringsrevision**: Fuldstændig historik over ændringer af værktøjsdefinitioner
- **Risikovurdering**: Automatisk evaluering af værktøjets sikkerhedstilstand

## 5. **Forebyggelse af forvirret stedfortræder-angreb**

### **OAuth-proxysikkerhed**

**Kontroller til forebyggelse af angreb:**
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
- **Klientregistrering**: Foretræk forhåndsregistrering eller Client ID Metadata
  Documents; behandl Dynamic Client Registration som en reserve til kompatibilitet
- **Verificering af brugersamtykke**: MCP-proxyer, der bruger et statisk tredjeparts-klient-
  ID, skal indhente samtykke fra hver klient, før autorisation videresendes
- **Validering af URI for omdirigering**: Streng validering af omdirigeringsdestinationer baseret på en tilladelsesliste
- **Beskyttelse af autorisationskode**: Koder med kort levetid, der kun kan bruges én gang
- **Verificering af klientidentitet**: Robust validering af klientlegitimationsoplysninger og metadata

## 6. **Sikkerhed ved værktøjskørsel**

### **Sandboxing og isolation**

**Containerbaseret isolation:**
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

**Procesisolation:**
- **Separate proceskontekster**: Hver værktøjskørsel i et isoleret procesområde
- **Interproceskommunikation**: Sikre IPC-mekanismer med validering
- **Procesovervågning**: Analyse af kørselsadfærd og registrering af anomalier
- **Ressourcehåndhævelse**: Hårde grænser for CPU, hukommelse og I/O-operationer

### **Implementering af mindst mulige privilegier**

**Tilladelsesstyring:**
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

## 7. **Sikkerhedskontroller for forsyningskæden**

**Adresseret OWASP MCP-risiko**: [MCP04 – Angreb på softwareforsyningskæden og manipulation af afhængigheder](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Verificering af afhængigheder**

**Omfattende komponentsikkerhed:**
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

### **Kontinuerlig overvågning**

**Registrering af trusler mod forsyningskæden:**
- **Overvågning af afhængigheders tilstand**: Løbende vurdering af alle afhængigheder for sikkerhedsproblemer
- **Integration af trusselsinformation**: Opdateringer i realtid om nye trusler mod forsyningskæden
- **Adfærdsanalyse**: Registrering af usædvanlig adfærd i eksterne komponenter
- **Automatisk reaktion**: Øjeblikkelig begrænsning af kompromitterede komponenter

## 8. **Kontroller for overvågning og registrering**

**Adresseret OWASP MCP-risiko**: [MCP08 – Manglende revision og telemetri](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Sikkerhedsinformation og hændelsesstyring (SIEM)**

**Omfattende logningsstrategi:**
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

### **Registrering af trusler i realtid**

**Adfærdsanalyse:**
- **Analyse af brugeradfærd (UBA)**: Registrering af usædvanlige adgangsmønstre for brugere
- **Analyse af enhedsadfærd (EBA)**: Overvågning af MCP-serveres og værktøjers adfærd
- **Registrering af anomalier med maskinlæring**: AI-drevet identifikation af sikkerhedstrusler
- **Sammenkædning med trusselsinformation**: Sammenligning af observerede aktiviteter med kendte angrebsmønstre

## 9. **Håndtering af hændelser og gendannelse**

### **Automatiserede reaktionsmuligheder**

**Umiddelbare reaktionstiltag:**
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

### **Efterforskningsmuligheder**

**Understøttelse af undersøgelser:**
- **Bevarelse af revisionsspor**: Uforanderlig logning med kryptografisk integritet
- **Indsamling af beviser**: Automatisk indsamling af relevante sikkerhedsartefakter
- **Rekonstruktion af tidslinje**: Detaljeret hændelsesforløb, der førte til sikkerhedshændelser
- **Vurdering af påvirkning**: Vurdering af omfanget af kompromitteringen og dataeksponeringen

## **Centrale principper for sikkerhedsarkitektur**

### **Dybdeforsvar**
- **Flere sikkerhedslag**: Intet enkelt fejlpunkt i sikkerhedsarkitekturen
- **Redundante kontroller**: Overlappende sikkerhedsforanstaltninger for kritiske funktioner
- **Fejlsikre mekanismer**: Sikre standardindstillinger, når systemer støder på fejl eller angreb

### **Implementering af Zero Trust**
- **Stol aldrig på noget, verificér altid**: Løbende validering af alle enheder og anmodninger
- **Princippet om mindst mulige privilegier**: Mindst mulige adgangsrettigheder for alle komponenter
- **Mikrosegmentering**: Detaljerede netværks- og adgangskontroller

### **Løbende udvikling af sikkerheden**
- **Tilpasning til trusselsbilledet**: Regelmæssige opdateringer for at imødegå nye trusler
- **Sikkerhedskontrollers effektivitet**: Løbende evaluering og forbedring af kontroller
- **Overholdelse af specifikationer**: Tilpasning til MCP-sikkerhedsstandarder i løbende udvikling

---

## **Implementeringsressourcer**

### **Officiel MCP-dokumentation**
- [MCP-specifikation (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Bedste praksis for MCP-sikkerhed](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP-autoriseringsspecifikation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP-ressourcer om MCP-sikkerhed**
- [OWASP-vejledning om MCP-sikkerhed i Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Omfattende OWASP MCP Top 10 med implementering i Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Officielle sikkerhedsrisici ved MCP fra OWASP
- [Workshop på MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktisk sikkerhedstræning i MCP på Azure

### **Microsofts sikkerhedsløsninger**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Sikkerhedsstandarder**
- [Bedste praksis for OAuth 2.0-sikkerhed (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 for store sprogmodeller](https://genai.owasp.org/)
- [NIST's rammeværk for cybersikkerhed](https://www.nist.gov/cyberframework)

---

> **Vigtigt:** Disse sikkerhedskontroller afspejler MCP-specifikationen
> `2026-07-28`. Kontrollér altid i forhold til den
> [aktuelle officielle dokumentation](https://modelcontextprotocol.io/specification/2026-07-28/)
> efterhånden som standarderne fortsat udvikler sig.

## Hovedpointe

Vælg kontroller for hver tillidsgrænse, og verificér derefter implementeringen;
eksemplerne på politiklister kan ikke erstatte håndhævelse.

## Hvad nu?

- Forrige: [Bedste praksis for MCP-sikkerhed](./mcp-security-best-practices.md)
- Tilbage til: [Sikkerhedslektion](./README.md)
- Fortsæt den grundlæggende gennemgang: [Enkel godkendelse](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->