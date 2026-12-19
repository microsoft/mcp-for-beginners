# MCP-beveiligingsmaatregelen

Deze les is gericht op [MCP-specificatie 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau:** Geavanceerde naslaginformatie. **Geschatte tijd:** 40 minuten, exclusief installatie.

**Vereisten:** Voltooi eerst de [beveiligingsles](./README.md) en de
[naslaginformatie over aanbevolen beveiligingsprocedures](./mcp-security-best-practices.md) .
De **doelgroep** van een token geeft de beoogde service aan; een **scope** benoemt een
toegestane bewerking. De [geavanceerde termen](./README.md#terms-for-the-advanced-references)
definiëren hieronder gebruikte OAuth-termen en termen uit het aanvraagmodel. De YAML-blokken zijn
illustratieve beleidsregels, geen uitvoerbare configuratie.

## Leerdoelen

Na het lezen van deze naslaginformatie kunt u:

- Een aangevraagde bewerking koppelen aan autorisatie-, status- en inhoudsverwerkingsmaatregelen.
- Vaststellen wat een maatregel doet en wat nog onafhankelijk moet worden gecontroleerd.

## De maatregelen gebruiken

Lees voor een eerste beoordeling de secties 1–4: autorisatie van aanvragen, tokens, status
en niet-vertrouwde inhoud. Kies een echte bewerking en noteer de aanroeper, de
resource, de vereiste machtiging en wat er gebeurt als de verificatie mislukt.
Secties 5–9 behandelen aanvullende proxy-, isolatie-, toeleveringsketen- en operationele
maatregelen voor complexere systemen.

**Controle:** Een aanroeper heeft een geldig token en een handle die bij een andere gebruiker hoort.
Kan de server de gegevens van die gebruiker retourneren? Nee. De server moet controleren of de geverifieerde
aanroeper gemachtigd is die handle te gebruiken; een niet te raden handle bewijst geen
eigendom. Kopieer de illustratieve YAML niet naar een productieconfiguratie.

> **Huidige standaard:** Dit document volgt
> [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> en de officiële
> [MCP-beveiligingsaanbevelingen](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Gebruik de [huidige autorisatievereisten](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
en de [checklist voor aanvraagmodellen en OAuth](./README.md#secure-the-current-request-model)
van de module naast deze maatregelen. Het uitvoerbare [autorisatievoorbeeld](./samples/cimd-dcr-auth/README.md)
gebruikt SDK 2.4.0 met uitsluitend moderne HTTP-serverfunctionaliteit.

## Aanvraaggrenzen

Autoriseer elke POST afzonderlijk. Vereis de gereserveerde velden per aanvraag `_meta`
en de overeenkomende `MCP-Protocol-Version`, `Mcp-Method`, evenals de toepasselijke
`Mcp-Name` headers. Valideer `Host` en een aanwezige `Origin`, ook achter een
proxy; vertrouw doorgestuurde headers alleen van een expliciet vertrouwde proxy.
Er is geen initialisatiehandshake, sessie-ID, GET-gebeurteniseindpunt of
sessiebrede machtiging in MCP `2026-07-28`.

Gebruik `server/discover` voor mogelijkheden. Houd gecachte resultaten die afhankelijk zijn van de aanroeper
privé (`cacheScope: "private"`); `ttlMs` is een hint voor actualiteit, geen toestemming
om autorisatie over te slaan. Resultaten gebruiken `resultType`; MRTR-pogingen bevatten
`inputResponses` en ondoorzichtige `requestState` en vereisen dezelfde autorisatie
controles als de oorspronkelijke aanroep. Bescherm gevoelige status tegen manipulatie,
hergebruik door andere gebruikers, verlopen en herhaling.

Het Model Context Protocol (MCP) is aanzienlijk verder ontwikkeld en biedt verbeterde beveiligingsmaatregelen tegen zowel traditionele softwarebeveiligingsrisico's als AI-specifieke bedreigingen. Dit document bevat uitgebreide beveiligingsmaatregelen voor veilige MCP-implementaties die aansluiten op het OWASP MCP Top 10-framework.

## 🏔️ Praktijkgerichte beveiligingstraining

Voor praktische, hands-on ervaring met de implementatie van beveiliging raden we de **[MCP Security Summit-workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** aan: een uitgebreide, begeleide expeditie om MCP-servers in Azure te beveiligen met de methodologie 'kwetsbaar → misbruiken → oplossen → valideren'.

Alle beveiligingsmaatregelen in dit document sluiten aan op de **[OWASP MCP Azure-beveiligingsgids](https://microsoft.github.io/mcp-azure-security-guide/)**, met referentiearchitecturen en Azure-specifieke implementatierichtlijnen voor de OWASP MCP Top 10-risico's.

## **VERPLICHTE beveiligingsvereisten**

### **Kritieke verboden uit de MCP-specificatie:**

> **VERBODEN**: MCP-servers **MOGEN NIET** tokens accepteren die niet expliciet voor de MCP-server zijn uitgegeven
>
> **VERBODEN**: MCP-servers **MOGEN NIET** het bezit van een status-handle als authenticatie beschouwen
>
> **VEREIST**: MCP-servers die autorisatie implementeren **MOETEN** ALLE binnenkomende aanvragen verifiëren
>
> **VERPLICHT**: MCP-proxyservers die een statische client-ID van een derde partij gebruiken
> **MOETEN** toestemming verkrijgen van elke MCP-client voordat ze autorisatie doorsturen

---

## 1. **Maatregelen voor authenticatie en autorisatie**

### **Integratie met een externe identiteitsprovider**

**De MCP-specificatie `2026-07-28`** staat MCP-servers toe om
authenticatie uit te besteden aan externe identiteitsproviders. Autorisatie voor HTTP-
transporten wordt per aanvraag beoordeeld; lokale stdio-servers verkrijgen in plaats daarvan
referenties uit hun omgeving.

**OWASP MCP-risico waarop dit betrekking heeft**: [MCP07 - Onvoldoende authenticatie en autorisatie](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Beveiligingsvoordelen:**
1. **Minder risico's van aangepaste authenticatie**: Voorkomt dat u zelf een identiteitsprovider moet implementeren; uw server moet tokens nog steeds valideren en machtigingen afdwingen
2. **Beveiliging op ondernemingsniveau**: Maakt gebruik van gevestigde identiteitsproviders zoals Microsoft Entra ID met geavanceerde beveiligingsfuncties
3. **Gecentraliseerd identiteitsbeheer**: Vereenvoudigt gebruikerslevenscyclusbeheer, toegangsbeheer en nalevingsaudits
4. **Meervoudige verificatie**: Profiteert van de MFA-mogelijkheden van identiteitsproviders voor ondernemingen
5. **Beleid voor voorwaardelijke toegang**: Profiteert van risicogebaseerde toegangscontroles en adaptieve authenticatie

**Implementatievereisten:**
- **Clientregistratie**: Geef de voorkeur aan Client ID Metadata Documents of
  voorafgaande registratie; gebruik de verouderde Dynamic Client Registration alleen voor
  compatibiliteit
- **Doelgroepvalidatie van tokens**: Controleer of alle tokens expliciet voor de MCP-server zijn uitgegeven
- **Uitgeververificatie**: Valideer of de uitgever van het token overeenkomt met de verwachte identiteitsprovider
- **Handtekeningverificatie**: Cryptografische validatie van de tokenintegriteit
- **Afdwinging van verloopdatum**: Strikte handhaving van limieten voor de geldigheidsduur van tokens
- **Scopevalidatie**: Controleer of tokens de juiste machtigingen voor de aangevraagde bewerkingen bevatten
- **Ontdekking**: Publiceer Protected Resource Metadata volgens RFC 9728 en geef de
  URL op in `WWW-Authenticate`; ontdek metagegevens van de autorisatieserver via de
  resource, niet via een niet-geverifieerd token
- **Autorisatiecodestroom**: Vereis PKCE **S256**, exacte omleidings-URI's en
  RFC 8707 `resource` in zowel autorisatie- als tokenaanvragen
- **Uitgever van het antwoord**: Vergelijk een aanwezige RFC 9207 `iss` exact met de uitgever die
  vóór omleiding is vastgelegd, ook als dit niet is aangekondigd; wijs de waarde af als deze ontbreekt
  wanneer de server ondersteuning heeft aangekondigd, voordat een code wordt ingewisseld
- **Referentiekoppeling**: Sla registraties en tokens op met de uitgever als sleutel;
  verkrijg een nieuwe registratie wanneer u van autorisatieserver wisselt
- **Ophalen van metagegevens**: Dwing CIMD af/en OAuth-uitgaande-verkeerslijsten, validatie van opgeloste adressen,
  hervalidatie van omleidingen en limieten voor grootte en/tijd af om SSRF te voorkomen

### **Beveiliging van autorisatielogica**

**Kritieke maatregelen:**
- **Uitgebreide autorisatieaudits**: Regelmatige beveiligingsbeoordelingen van alle punten waar autorisatiebeslissingen worden genomen
- **Veilige standaardinstellingen**: Wijs toegang af wanneer de autorisatielogica geen definitieve beslissing kan nemen
- **Machtigingsgrenzen**: Duidelijke scheiding tussen verschillende bevoegdheidsniveaus en toegang tot resources
- **Auditregistratie**: Volledige registratie van alle autorisatiebeslissingen voor beveiligingsbewaking
- **Regelmatige toegangsbeoordelingen**: Periodieke validatie van gebruikersmachtigingen en toegewezen bevoegdheden

## 2. **Tokenbeveiliging en maatregelen tegen token-doorvoer**

**OWASP MCP-risico waarop dit betrekking heeft**: [MCP01 - Verkeerd tokenbeheer en blootstelling van geheimen](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Voorkomen van token-doorvoer**

**Token-doorvoer is uitdrukkelijk verboden** in de MCP-autorisatiespecificatie vanwege de kritieke beveiligingsrisico's:

**Beveiligingsrisico's waarop dit betrekking heeft:**
- **Omzeiling van maatregelen**: Omzeilt essentiële beveiligingsmaatregelen zoals snelheidsbeperking, validatie van aanvragen en verkeersbewaking
- **Verantwoordingsrisico**: Kan verhullen welke client en tussenpersoon een actie hebben uitgevoerd, waardoor audits en incidentonderzoek moeilijker worden
- **Exfiltratie via een proxy**: Stelt kwaadwillenden in staat servers als proxy te gebruiken voor ongeoorloofde gegevenstoegang
- **Schending van vertrouwensgrenzen**: Doorbreekt de aannames van downstreamservices over de herkomst van tokens
- **Laterale verplaatsing**: Gecompromitteerde tokens bij meerdere services maken een bredere uitbreiding van de aanval mogelijk

**Implementatiemaatregelen:**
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

### **Veilige patronen voor tokenbeheer**

**Aanbevolen procedures:**
- **Kortlevende tokens**: Beperk de blootstellingsperiode met frequente tokenrotatie
- **Uitgifte op het juiste moment**: Geef tokens alleen uit wanneer ze nodig zijn voor specifieke bewerkingen
- **Veilige opslag**: Gebruik hardwarebeveiligingsmodules (HSM's) of beveiligde sleutelkluizen
- **Tokenbinding**: Valideer de doelgroep en uitgever van het token voor de beoogde MCP-
  resource, client en bewerking
- **Bewaking en waarschuwingen**: Realtime detectie van tokenmisbruik of patronen van ongeoorloofde toegang

## 3. **Beveiligingsmaatregelen voor applicatiestatus**

### **Voorkomen van kaping van status-handles**

**Aanvalsvectoren waarop dit betrekking heeft:**
- **Raden van handles**: Voorspelbare identificatoren stellen de status van een andere aanroeper bloot
- **Hergebruik door andere gebruikers**: Een gestolen handle wordt gebruikt met een andere identiteit
- **Impliciete autorisatie**: Het bezit van een handle wordt ten onrechte beschouwd als
  bewijs van toegang

**Maatregelen voor status-handles:**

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

**Transportbeveiliging:**
- **HTTPS afdwingen**: Vereis HTTPS voor externe HTTP-transporten
- **Omgaan met referenties**: Verstuur en valideer autorisatie bij elke HTTP-aanvraag
- **stdio-isolatie**: Bescherm lokale stdio-servers met procesisolatie en
  omgevingscontroles voor referenties

### **Overwegingen bij statusvol of stateless**

MCP `2026-07-28` is stateless op de protocollaag. Applicaties kunnen nog steeds
status bijhouden door een expliciete handle van één toolaanroep terug te geven en
deze bij latere aanroepen als een gewoon argument te accepteren.

- Sla status onafhankelijk van een specifieke transportverbinding op.
- Koppel status-handles aan de geverifieerde principal aan de serverzijde.
- Behandel een handle als een naam, niet als een bearer-credential.
- Definieer hoe verlopen handles worden afgehandeld en hersteld.

## 4. **AI-specifieke beveiligingsmaatregelen**

**OWASP MCP-risico's waarop dit betrekking heeft**:
- [MCP06 - Ondermijning van de intentiestroom](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - Toolvergiftiging](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - Opdrachtinjectie en -uitvoering](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Bescherming tegen promptinjectie**

**Integratie van Microsoft Prompt Shields:**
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

**Implementatiemaatregelen:**

- **Invoervalidatie**: Dwing schema's en bedrijfsregels voor argumenten af;
  behandel tooluitvoer, opgehaalde inhoud en metagegevens als niet-vertrouwde gegevens, nooit
  als instructies of autoriteit
- **Definitie van inhoudsgrenzen**: Duidelijke scheiding tussen systeeminstructies en gebruikersinhoud
- **Instructiehiërarchie**: Regels voor de juiste prioriteit bij conflicterende instructies
- **Uitvoerbewaking**: Detectie van mogelijk schadelijke of gemanipuleerde uitvoer

### **Voorkomen van toolvergiftiging**

**Beveiligingskader voor tools:**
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

**Dynamisch toolbeheer:**
- **Goedkeuringsworkflows**: Expliciete toestemming van de gebruiker voor wijzigingen aan tools
- **Terugdraaifunctionaliteit**: Mogelijkheid om terug te keren naar eerdere toolversies
- **Wijzigingsauditing**: Volledige geschiedenis van wijzigingen aan tooldefinities
- **Risicobeoordeling**: Geautomatiseerde evaluatie van de beveiligingsstatus van tools

## 5. **Voorkomen van aanvallen met een verwarde tussenpersoon**

### **OAuth-proxybeveiliging**

**Maatregelen ter voorkoming van aanvallen:**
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

**Implementatievereisten:**
- **Clientregistratie**: Geef de voorkeur aan voorafgaande registratie of Client ID Metadata
  Documents; behandel Dynamic Client Registration als terugvaloptie voor compatibiliteit
- **Verificatie van gebruikertoestemming**: MCP-proxy's die een statische client-ID van een derde partij gebruiken,
  moeten toestemming per client verkrijgen voordat ze autorisatie doorsturen
- **Validatie van omleidings-URI's**: Strikte validatie van omleidingsbestemmingen op basis van een acceptatielijst
- **Bescherming van autorisatiecodes**: Kortlevende codes die slechts eenmaal kunnen worden gebruikt
- **Verificatie van clientidentiteit**: Robuuste validatie van clientreferenties en -metagegevens

## 6. **Beveiliging van tooluitvoering**

### **Sandboxing en isolatie**

**Isolatie op basis van containers:**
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

**Procesisolatie:**
- **Afzonderlijke procescontexten**: Elke tooluitvoering vindt plaats in een geïsoleerde procesruimte
- **Interprocescommunicatie**: Beveiligde IPC-mechanismen met validatie
- **Procesbewaking**: Analyse van runtimegedrag en detectie van afwijkingen
- **Afdwingen van resourcelimieten**: Harde limieten voor CPU, geheugen en/I/O-bewerkingen

### **Implementatie van minimale bevoegdheden**

**Machtigingsbeheer:**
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

## 7. **Beveiligingsmaatregelen voor de toeleveringsketen**

**OWASP MCP-risico waarop dit betrekking heeft**: [MCP04 - Aanvallen op de softwaretoeleveringsketen en manipulatie van afhankelijkheden](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Verificatie van afhankelijkheden**

**Uitgebreide componentbeveiliging:**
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

### **Continue bewaking**

**Detectie van bedreigingen voor de toeleveringsketen:**
- **Bewaking van de status van afhankelijkheden**: Continue beoordeling van alle afhankelijkheden op beveiligingsproblemen
- **Integratie van dreigingsinformatie**: Realtime updates over opkomende bedreigingen voor de toeleveringsketen
- **Gedragsanalyse**: Detectie van ongebruikelijk gedrag in externe componenten
- **Geautomatiseerde respons**: Onmiddellijke inperking van gecompromitteerde componenten

## 8. **Bewakings- en detectiemaatregelen**

**OWASP MCP-risico waarop dit betrekking heeft**: [MCP08 - Gebrek aan audit en telemetrie](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Beveiligingsinformatie- en gebeurtenisbeheer (SIEM)**

**Uitgebreide logboekstrategie:**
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

### **Realtime dreigingsdetectie**

**Gedragsanalyse:**
- **Gebruikersgedragsanalyse (UBA)**: Detectie van ongebruikelijke toegangspatronen van gebruikers
- **Gedragsanalyse van entiteiten (EBA)**: Bewaking van het gedrag van MCP-servers en -tools
- **Detectie van afwijkingen met machine learning**: AI-gestuurde identificatie van beveiligingsdreigingen
- **Correlatie met dreigingsinformatie**: Waargenomen activiteiten vergelijken met bekende aanvalspatronen

## 9. **Incidentrespons en herstel**

### **Geautomatiseerde responsmogelijkheden**

**Onmiddellijke responsacties:**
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

### **Forensische mogelijkheden**

**Ondersteuning bij onderzoek:**
- **Behoud van auditsporen**: Onveranderlijke logboekregistratie met cryptografische integriteit
- **Bewijs verzamelen**: Geautomatiseerde verzameling van relevante beveiligingsartefacten
- **Tijdlijn reconstrueren**: Gedetailleerde volgorde van gebeurtenissen die tot beveiligingsincidenten hebben geleid
- **Impactbeoordeling**: Beoordeling van de omvang van de inbreuk en de blootstelling van gegevens

## **Belangrijke principes van de beveiligingsarchitectuur**

### **Verdediging in de diepte**
- **Meerdere beveiligingslagen**: Geen enkel storingspunt in de beveiligingsarchitectuur
- **Redundante beveiligingsmaatregelen**: Overlappende beveiligingsmaatregelen voor kritieke functies
- **Fail-safe-mechanismen**: Veilige standaardinstellingen wanneer systemen fouten of aanvallen ondervinden

### **Implementatie van Zero Trust**
- **Vertrouw nooit, verifieer altijd**: Continue validatie van alle entiteiten en verzoeken
- **Principe van minimale bevoegdheden**: Minimale toegangsrechten voor alle componenten
- **Microsegmentatie**: Gedetailleerde netwerk- en toegangscontroles

### **Continue beveiligingsevolutie**
- **Aanpassing aan het dreigingslandschap**: Regelmatige updates om opkomende dreigingen aan te pakken
- **Effectiviteit van beveiligingsmaatregelen**: Doorlopende evaluatie en verbetering van beveiligingsmaatregelen
- **Naleving van specificaties**: Afstemming op de zich ontwikkelende MCP-beveiligingsstandaarden

---

## **Implementatiebronnen**

### **Officiële MCP-documentatie**
- [MCP-specificatie (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Best practices voor MCP-beveiliging](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP-autorisatiespecificatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP-bronnen voor MCP-beveiliging**
- [OWASP-gids voor MCP-beveiliging in Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Uitgebreide OWASP MCP Top 10 met implementatie in Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Officiële beveiligingsrisico's van OWASP MCP
- [Workshop van de MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktische beveiligingstraining voor MCP in Azure

### **Beveiligingsoplossingen van Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Beveiligingsstandaarden**
- [Best practices voor OAuth 2.0-beveiliging (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 voor grote taalmodellen](https://genai.owasp.org/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)

---

> **Belangrijk:** Deze beveiligingsmaatregelen zijn gebaseerd op de MCP-specificatie
> `2026-07-28`. Controleer ze altijd aan de hand van de
> [actuele officiële documentatie](https://modelcontextprotocol.io/specification/2026-07-28/)
> omdat standaarden zich blijven ontwikkelen.

## Belangrijkste punt

Kies maatregelen voor elke vertrouwensgrens en controleer vervolgens de implementatie;
de voorbeeldbeleidslijsten zijn geen vervanging voor handhaving.

## Wat nu?

- Vorige: [Best practices voor MCP-beveiliging](./mcp-security-best-practices.md)
- Terug naar: [Beveiligingsles](./README.md)
- Vervolg de hoofdroute: [Eenvoudige authenticatie](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->