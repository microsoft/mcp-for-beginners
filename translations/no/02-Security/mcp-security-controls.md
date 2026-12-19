# MCP-sikkerhetskontroller

Denne leksjonen tar sikte på [MCP-spesifikasjonen 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivå:** Avansert referanse. **Anslått tid:** 40 minutter, oppsett ikke medregnet.

**Forkunnskaper:** Fullfør [sikkerhetsleksjonen](./README.md) og
[referansen for sikkerhetspraksis](./mcp-security-best-practices.md) først.
Et tokens **målgruppe** angir den tiltenkte tjenesten; et **omfang** angir en
tillatt operasjon. De [avanserte begrepene](./README.md#terms-for-the-advanced-references)
definerer OAuth- og forespørselsmodellbegrepene som brukes nedenfor. YAML-blokkene er
illustrerende policyer, ikke konfigurasjon som kan kjøres.

## Læringsmål

Når du har lest denne referansen, skal du kunne:

- Knytte en forespurt operasjon til kontroller for autorisasjon, tilstand og innholdshåndtering.
- Identifisere hva en kontroll gjør, og hva som fortsatt må verifiseres uavhengig.

## Bruk kontrollene

Ved en første gjennomgang bør du lese del 1–4: autorisasjon av forespørsler, tokens, tilstand
og innhold som ikke er klarert. Velg en faktisk operasjon og noter hvem som kaller,
ressursen, den nødvendige tillatelsen og hva som skjer hvis verifiseringen mislykkes.
Del 5–9 dekker flere kontroller for proxyer, isolering, leverandørkjede og drift
i mer komplekse systemer.

**Kontrollspørsmål:** En kallende part har et gyldig token og en referanse som tilhører en annen bruker.
Kan serveren returnere brukerens data? Nei. Den må kontrollere at den autentiserte
kallende parten har tillatelse til å bruke denne referansen; en referanse som er vanskelig å gjette, er ikke bevis på
eierskap. Ikke kopier den illustrerende YAML-en inn i en produksjonskonfigurasjon.

> **Gjeldende standard:** Dette dokumentet gjenspeiler
> [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> og den offisielle
> [MCP-sikkerhetspraksisen](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Bruk [gjeldende autorisasjonskrav](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
og modulens [sjekkliste for forespørselsmodell og OAuth](./README.md#secure-the-current-request-model)
sammen med disse kontrollene. Det kjørbare [autorisasjonseksempelet](./samples/cimd-dcr-auth/README.md)
bruker SDK 2.4.0 med HTTP-tjenering som bare støtter moderne løsninger.

## Grenser for forespørsler

Autoriser hver POST separat. Krev de reserverte feltene per forespørsel `_meta`
og samsvarende `MCP-Protocol-Version`, `Mcp-Method`, samt gjeldende
`Mcp-Name` headere. Valider `Host` og at `Origin`er til stede, også bak en
proxy; stol bare på videresendte headere fra en uttrykkelig klarert proxy.
Det finnes ingen initialiseringshåndtrykk, sesjons-ID, GET-hendelsesendepunkt eller
sesjonsomfattende tillatelsestildeling i MCP `2026-07-28`.

Bruk `server/discover` for funksjoner. Hold hurtigbufrede resultater som avhenger av den kallende parten
private (`cacheScope: "private"`); `ttlMs` er et hint om aktualitet, ikke en tillatelse
til å omgå autorisasjon. Resultater bruker `resultType`; MRTR-gjentakelser inneholder
`inputResponses` og ugjennomsiktige `requestState` og krever samme autorisasjons
kontroller som det opprinnelige kallet. Beskytt sensitiv tilstand mot manipulering,
gjenbruk på tvers av brukere, utløp og replay-angrep.

Model Context Protocol (MCP) har modnet betydelig, med forbedrede sikkerhetskontroller som håndterer både tradisjonell programvaresikkerhet og AI-spesifikke trusler. Dette dokumentet gir omfattende sikkerhetskontroller for sikre MCP-implementeringer i tråd med OWASP MCP Top 10-rammeverket.

## 🏔️ Praktisk sikkerhetsopplæring

For praktisk erfaring med implementering av sikkerhet anbefaler vi **[workshopen MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** – en omfattende, veiledet ekspedisjon for å sikre MCP-servere i Azure ved hjelp av metodikken «sårbar → utnytt → fiks → valider».

Alle sikkerhetskontrollene i dette dokumentet er i tråd med **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, som gir referansearkitekturer og Azure-spesifikk veiledning om implementering for OWASP MCP Top 10-risikoene.

## **OBLIGATORISKE sikkerhetskrav**

### **Kritiske forbud i MCP-spesifikasjonen:**

> **FORBUDT**: MCP-servere **MÅ IKKE** godta tokens som ikke uttrykkelig er utstedt for MCP-serveren
>
> **FORBUDT**: MCP-servere **MÅ IKKE** behandle besittelse av en tilstandshåndtak som autentisering
>
> **PÅKREVD**: MCP-servere som implementerer autorisasjon **MÅ** verifisere ALLE innkommende forespørsler
>
> **OBLIGATORISK**: MCP-proxyservere som bruker en statisk tredjeparts klient-ID
> **MÅ** innhente samtykke for hver MCP-klient før autorisasjon videresendes

---

## 1. **Kontroller for autentisering og autorisasjon**

### **Integrering med ekstern identitetsleverandør**

**MCP-spesifikasjonen `2026-07-28`** tillater MCP-servere å delegere
autentisering til eksterne identitetsleverandører. Autorisasjon for HTTP-
transport vurderes per forespørsel; lokale stdio-servere henter legitimasjon
fra miljøet i stedet.

**OWASP MCP-risiko som håndteres**: [MCP07 – Utilstrekkelig autentisering og autorisasjon](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Sikkerhetsfordeler:**
1. **Reduserer risikoen ved egendefinert autentisering**: Unngår at du må implementere en identitetsleverandør selv; serveren må likevel validere tokens og håndheve tillatelser
2. **Sikkerhet på bedriftsnivå**: Utnytter etablerte identitetsleverandører som Microsoft Entra ID med avanserte sikkerhetsfunksjoner
3. **Sentralisert identitetsadministrasjon**: Forenkler brukerens livssyklushåndtering, tilgangskontroll og samsvarsrevisjon
4. **Flerfaktorautentisering**: Arver MFA-funksjoner fra identitetsleverandører for bedrifter
5. **Policyer for betinget tilgang**: Drar nytte av risikobaserte tilgangskontroller og adaptiv autentisering

**Implementeringskrav:**
- **Klientregistrering**: Foretrekk Client ID Metadata Documents eller
  forhåndsregistrering; bruk den avviklede Dynamic Client Registration bare for
  kompatibilitet
- **Validering av tokenmålgruppe**: Kontroller at alle tokens uttrykkelig er utstedt for MCP-serveren
- **Verifisering av utsteder**: Valider at tokenutstederen samsvarer med forventet identitetsleverandør
- **Signaturverifisering**: Kryptografisk validering av tokenintegritet
- **Håndheving av utløp**: Streng håndheving av grenser for tokenets levetid
- **Validering av omfang**: Sørg for at tokens inneholder nødvendige tillatelser for de forespurte operasjonene
- **Oppdagelse**: Publiser RFC 9728 Protected Resource Metadata og kunngjør dens
  URL i `WWW-Authenticate`; oppdag metadata for autorisasjonsserveren fra
  ressursen, ikke fra et token som ikke er verifisert
- **Autorisasjonskodeflyt**: Krev PKCE **S256**, nøyaktige omdirigerings-URI-er og
  RFC 8707 `resource` i både autorisasjons- og tokenforespørsler
- **Utsteder for svar**: Sammenlign en eventuell RFC 9207 `iss` nøyaktig med utstederen
  som ble registrert før omdirigering, også uten kunngjøring; avvis at den mangler
  når serveren har kunngjort støtte, før en kode utveksles
- **Kredentialtilknytning**: Lagre registreringer og tokens med utsteder som nøkkel;
  opprett en ny registrering når du bytter autorisasjonsserver
- **Henting av metadata**: Håndhev CIMD/OAuth-tillatelseslister for utgående trafikk, validering av løste
  adresser, ny validering av omdirigeringer og begrensninger for størrelse og/tid for å forhindre SSRF

### **Sikkerhet for autorisasjonslogikk**

**Kritiske kontroller:**
- **Omfattende autorisasjonsrevisjoner**: Regelmessige sikkerhetsgjennomganger av alle beslutningspunkter for autorisasjon
- **Sikre standardinnstillinger**: Nekt tilgang når autorisasjonslogikken ikke kan ta en entydig beslutning
- **Tillatelsesgrenser**: Tydelig skille mellom ulike privilegienivåer og ressurstilgang
- **Revisjonslogging**: Fullstendig logging av alle autorisasjonsbeslutninger for sikkerhetsovervåking
- **Regelmessige tilgangsgjennomganger**: Periodisk validering av brukertillatelser og tildelte privilegier

## 2. **Tokensikkerhet og kontroller mot videreformidling**

**OWASP MCP-risiko som håndteres**: [MCP01 – Feil håndtering av tokens og eksponering av hemmeligheter](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Forebygging av videreformidling av tokens**

**Videreformidling av tokens er uttrykkelig forbudt** i MCP-autorisasjonsspesifikasjonen på grunn av kritiske sikkerhetsrisikoer:

**Sikkerhetsrisikoer som håndteres:**
- **Omgåelse av kontroller**: Omgår viktige sikkerhetskontroller som hastighetsbegrensning, validering av forespørsler og trafikkovervåking
- **Ansvarlighetsrisiko**: Kan skjule hvilken klient og mellomtjener som utførte en handling, noe som gjør revisjon og hendelsesundersøkelser vanskeligere
- **Eksfiltrering via proxy**: Gjør det mulig for ondsinnede aktører å bruke servere som proxyer for uautorisert datatilgang
- **Brudd på tillitsgrenser**: Bryter nedstrøms tjenesters forutsetninger om hvor tokens kommer fra
- **Lateral forflytning**: Kompromitterte tokens på tvers av flere tjenester gjør det mulig å utvide angrepet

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

### **Mønstre for sikker tokenhåndtering**

**Beste praksis:**
- **Kortlivede tokens**: Begrens eksponeringsvinduet med hyppig tokenrotasjon
- **Utstedelse ved behov**: Utsted tokens bare når de trengs for bestemte operasjoner
- **Sikker lagring**: Bruk maskinvaresikkerhetsmoduler (HSM-er) eller sikre nøkkelhvelv
- **Tokenbinding**: Valider tokenmålgruppe og utsteder for den tiltenkte MCP-
  ressursen, klienten og operasjonen
- **Overvåking og varsling**: Sanntidsdeteksjon av misbruk av tokens eller mønstre for uautorisert tilgang

## 3. **Sikkerhetskontroller for applikasjonstilstand**

### **Forebygging av kapring av tilstandshåndtak**

**Angrepsvektorer som håndteres:**
- **Gjetting av håndtak**: Forutsigbare identifikatorer eksponerer en annen kallende parts tilstand
- **Gjenbruk på tvers av brukere**: Et stjålet håndtak brukes med en annen identitet
- **Implisitt autorisasjon**: Besittelse av et håndtak behandles feilaktig som
  bevis på tilgang

**Kontroller for tilstandshåndtak:**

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

**Transportbeskyttelse:**
- **Håndheving av HTTPS**: Krev HTTPS for eksterne HTTP-transporter
- **Håndtering av legitimasjon**: Send og valider autorisasjon på hver HTTP-forespørsel
- **stdio-isolering**: Beskytt lokale stdio-servere med prosessisolering og
  kontroller for legitimasjon i miljøet

### **Vurderinger av tilstandsbasert kontra tilstandsløs drift**

MCP `2026-07-28` er tilstandsløs på protokollaget. Applikasjoner kan likevel
opprettholde tilstand ved å returnere et uttrykkelig håndtak fra ett verktøykall og godta
det som et vanlig argument i senere kall.

- Lagre tilstand uavhengig av én bestemt transportforbindelse.
- Knytt tilstandshåndtak til den autentiserte parten på serversiden.
- Behandle et håndtak som et navn, ikke som en bærerlegitimasjon.
- Definer utløps- og gjenopprettingsatferd for utdaterte håndtak.

## 4. **AI-spesifikke sikkerhetskontroller**

**OWASP MCP-risikoer som håndteres**:
- [MCP06 – Undergraving av intensjonsflyt](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 – Verktøyforgiftning](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 – Kommandoinjeksjon og kjøring](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Forsvar mot prompt-injeksjon**

**Integrering av Microsoft Prompt Shields:**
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

- **Validering av inndata**: Håndhev skjemaer og forretningsregler for argumenter;
  behandle verktøyutdata, innhentet innhold og metadata som data som ikke er klarert, aldri
  som instruksjoner eller autoritet
- **Definering av innholdsgrenser**: Tydelig skille mellom systeminstruksjoner og brukerinnhold
- **Instruksjonshierarki**: Riktige prioritetsregler for motstridende instruksjoner
- **Overvåking av utdata**: Oppdagelse av potensielt skadelige eller manipulerte utdata

### **Forebygging av verktøyforgiftning**

**Rammeverk for verktøysikkerhet:**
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

**Dynamisk verktøyadministrasjon:**
- **Godkjenningsarbeidsflyter**: Uttrykkelig brukersamtykke til endringer av verktøy
- **Tilbakerullingsmuligheter**: Mulighet til å gå tilbake til tidligere versjoner av verktøy
- **Endringsrevisjon**: Fullstendig historikk over endringer i verktøydefinisjoner
- **Risikovurdering**: Automatisert evaluering av verktøyets sikkerhetsstatus

## 5. **Forebygging av forvirret stedfortreder-angrep**

### **OAuth-proxysikkerhet**

**Kontroller for angrepsforebygging:**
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
- **Klientregistrering**: Foretrekk forhåndsregistrering eller Client ID Metadata
  Documents; behandle Dynamic Client Registration som et reservealternativ for kompatibilitet
- **Verifisering av brukersamtykke**: MCP-proxyer som bruker en statisk tredjeparts klient-
  ID må innhente samtykke per klient før autorisasjon videresendes
- **Validering av omdirigerings-URI**: Streng validering av omdirigeringsmål basert på tillatelsesliste
- **Beskyttelse av autorisasjonskode**: Kortlivede koder som bare kan brukes én gang
- **Verifisering av klientidentitet**: Grundig validering av klientlegitimasjon og metadata

## 6. **Sikkerhet ved verktøykjøring**

### **Sandboxing og isolering**

**Containerbasert isolering:**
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

**Prosessisolering:**
- **Separate prosesskontekster**: Hver verktøykjøring i et isolert prosessområde
- **Kommunikasjon mellom prosesser**: Sikre IPC-mekanismer med validering
- **Prosessovervåking**: Analyse av kjøreatferd og anomalideteksjon
- **Ressurshåndheving**: Strenge grenser for CPU, minne og I/O-operasjoner

### **Implementering av minste privilegium**

**Tillatelsesadministrasjon:**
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

## 7. **Sikkerhetskontroller for leverandørkjeden**

**OWASP MCP-risiko som håndteres**: [MCP04 – Angrep på programvareleverandørkjeden og manipulering av avhengigheter](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Verifisering av avhengigheter**

**Omfattende komponentsikkerhet:**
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

### **Kontinuerlig overvåking**

**Trusseldeteksjon for leverandørkjeden:**
- **Overvåking av avhengighetenes tilstand**: Kontinuerlig vurdering av alle avhengigheter for sikkerhetsproblemer
- **Integrering av trusseletterretning**: Sanntidsoppdateringer om nye trusler mot leverandørkjeden
- **Atferdsanalyse**: Oppdagelse av uvanlig atferd i eksterne komponenter
- **Automatisert respons**: Umiddelbar isolering av kompromitterte komponenter

## 8. **Kontroller for overvåking og deteksjon**

**OWASP MCP-risiko som håndteres**: [MCP08 – Manglende revisjon og telemetri](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Sikkerhetsinformasjon og hendelseshåndtering (SIEM)**

**Omfattende loggingsstrategi:**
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

### **Trusseldeteksjon i sanntid**

**Atferdsanalyse:**
- **Analyse av brukeradferd (UBA)**: Oppdagelse av uvanlige tilgangsmønstre for brukere
- **Analyse av enhetsatferd (EBA)**: Overvåking av MCP-server- og verktøyatferd
- **Maskinlæringsbasert anomalideteksjon**: KI-drevet identifisering av sikkerhetstrusler
- **Korrelasjon av trusselintelligens**: Sammenligning av observerte aktiviteter med kjente angrepsmønstre

## 9. **Hendelseshåndtering og gjenoppretting**

### **Automatiserte responsfunksjoner**

**Umiddelbare responstiltak:**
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

### **Etterforskningsfunksjoner**

**Støtte for undersøkelser:**
- **Bevaring av revisjonsspor**: Uforanderlig logging med kryptografisk integritet
- **Innsamling av bevismateriale**: Automatisk innsamling av relevante sikkerhetsartefakter
- **Rekonstruksjon av tidslinje**: Detaljert hendelsesforløp som førte til sikkerhetshendelser
- **Konsekvensvurdering**: Vurdering av omfanget av kompromitteringen og dataeksponeringen

## **Viktige prinsipper for sikkerhetsarkitektur**

### **Dybdeforsvar**
- **Flere sikkerhetslag**: Ingen enkeltstående feilkilde i sikkerhetsarkitekturen
- **Redundante kontroller**: Overlappende sikkerhetstiltak for kritiske funksjoner
- **Feilsikre mekanismer**: Sikre standardinnstillinger når systemer støter på feil eller angrep

### **Implementering av Zero Trust**
- **Stol aldri på noe, verifiser alltid**: Kontinuerlig validering av alle enheter og forespørsler
- **Prinsippet om minste privilegium**: Minimale tilgangsrettigheter for alle komponenter
- **Mikrosegmentering**: Detaljerte nettverks- og tilgangskontroller

### **Kontinuerlig videreutvikling av sikkerheten**
- **Tilpasning til trussellandskapet**: Regelmessige oppdateringer for å håndtere nye trusler
- **Sikkerhetskontrollenens effektivitet**: Løpende evaluering og forbedring av kontroller
- **Samsvar med spesifikasjoner**: Tilpasning til MCP-sikkerhetsstandarder i utvikling

---

## **Implementeringsressurser**

### **Offisiell MCP-dokumentasjon**
- [MCP-spesifikasjonen (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Beste praksis for MCP-sikkerhet](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP-autorisasjonsspesifikasjonen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP-ressurser for MCP-sikkerhet**
- [OWASP-veiledning for MCP-sikkerhet i Azure](https://microsoft.github.io/mcp-azure-security-guide/) – Omfattende OWASP MCP Top 10 med implementering i Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) – Offisielle OWASP-sikkerhetsrisikoer for MCP
- [Workshop på MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) – Praktisk sikkerhetsopplæring for MCP på Azure

### **Microsofts sikkerhetsløsninger**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Sikkerhetsstandarder**
- [Beste praksis for OAuth 2.0-sikkerhet (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 for store språkmodeller](https://genai.owasp.org/)
- [NISTs rammeverk for cybersikkerhet](https://www.nist.gov/cyberframework)

---

> **Viktig:** Disse sikkerhetskontrollene gjenspeiler MCP-spesifikasjonen
> `2026-07-28`. Kontroller alltid opp mot den
> [gjeldende offisielle dokumentasjonen](https://modelcontextprotocol.io/specification/2026-07-28/)
> ettersom standardene stadig utvikler seg.

## Oppsummering

Velg kontroller for hver tillitsgrense, og verifiser deretter implementeringen;
eksempellistene over retningslinjer er ikke en erstatning for håndheving.

## Hva skjer videre

- Forrige: [Beste praksis for MCP-sikkerhet](./mcp-security-best-practices.md)
- Gå tilbake til: [Sikkerhetsleksjon](./README.md)
- Fortsett den grunnleggende gjennomgangen: [Enkel autentisering](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->