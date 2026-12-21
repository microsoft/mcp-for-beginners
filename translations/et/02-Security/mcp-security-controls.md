# MCP turvakontrollid

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Tase:** Põhjalik teatmeteos. **Eeldatav kestus:** 40 minutit, seadistusaega arvestamata.

**Eeldused:** Läbi [turvalisuse õppetund](./README.md) ja
[turvalisuse parimate tavade teatmeteos](./mcp-security-best-practices.md) enne alustamist.
Tõendi **auditoorium** määrab kindlaks teenuse, millele see on mõeldud; **ulatus** nimetab
lubatud toimingu. Allpool kasutatavad OAuthi ja päringumudeli mõisted määratleb [edasijõudnutele mõeldud terminoloogia](./README.md#terms-for-the-advanced-references)
YAML-i plokid on
näitlikud eeskirjad, mitte käivitatav konfiguratsioon.

## Õpieesmärgid

Pärast selle teatmeteose lugemist oskate:

- seostada taotletud toimingu autoriseerimise, oleku ja sisu käitlemise kontrollidega.
- teha kindlaks, mida kontroll võimaldab ja mida tuleb veel sõltumatult kontrollida.

## Kontrollide kasutamine

Esmasel ülevaatusel lugege jaotisi 1–4: päringute autoriseerimine, tõendid, olek
ja ebausaldusväärne sisu. Valige tegelik toiming ning pange kirja helistaja,
ressurss, nõutav õigus ja see, mis juhtub kontrollimise nurjumisel.
Jaotised 5–9 käsitlevad täiendavaid puhverserveri, isoleerimise, tarneahela ja käitamise
kontrolle keerukamate süsteemide jaoks.

**Kontrollküsimus:** Helistajal on kehtiv tõend ja teisele kasutajale kuuluv viide.
Kas server võib selle kasutaja andmed tagastada? Ei. Server peab kontrollima, kas autentitud
helistajal on õigus seda viidet kasutada; äraarvamatu viide ei tõenda
omandiõigust. Ära kopeeri näitlikku YAML-i tootmiskonfiguratsiooni.

> **Kehtiv standard:** See dokument lähtub dokumendist
> [MCP spetsifikatsioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> ja ametlikest
> [MCP turvalisuse parimatest tavadest](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Kasuta [kehtivaid autoriseerimisnõudeid](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ning mooduli [päringumudeli ja OAuthi kontrollnimekirja](./README.md#secure-the-current-request-model)
koos nende kontrollidega. Käivitatav [autoriseerimise näidis](./samples/cimd-dcr-auth/README.md)
kasutab SDK versiooni 2.4.0 ja ainult kaasaegset HTTP-teenindust.

## Päringute piirid

Autoriseeri iga POST-päring eraldi. Nõua reserveeritud päringupõhiseid `_meta`
välju ja nende vastavust `MCP-Protocol-Version`, `Mcp-Method`ning asjakohaseid
`Mcp-Name` päiseid. Kontrolli `Host` ja nõua `Origin`olemasolu, ka
puhverserveri taga; usalda edastatud päiseid ainult selgesõnaliselt usaldatud puhverserverilt.
MCP-s ei ole lähtestamise käepigistust, seansi ID-d, GET-sündmuste lõpp-punkti ega
seansipõhist õiguste andmist. `2026-07-28`.

Kasuta `server/discover` võimekuste jaoks. Hoia helistajast sõltuvad vahemällu salvestatud tulemused
privaatsena (`cacheScope: "private"`); `ttlMs` on värskuse vihje, mitte luba
autoriseerimisest möödahiilimiseks. Tulemused kasutavad `resultType`; MRTR-i korduspäringud kannavad
`inputResponses` ja läbipaistmatuid `requestState` ning vajavad samasuguseid autoriseerimis
kontrolle nagu algne kutse. Kaitse tundlikku olekut võltsimise,
kasutajatevahelise taaskasutuse, aegumise ja kordusrünnete eest.

Model Context Protocol (MCP) on oluliselt küpsenud ning selle turvakontrollid on täiustatud, et käsitleda nii traditsioonilise tarkvara turvariske kui ka tehisintellektiga seotud ohte. See dokument esitab põhjalikud turvakontrollid turvaliste MCP teostuste jaoks, kooskõlas OWASP MCP Top 10 raamistikuga.

## 🏔️ Praktiline turvakoolitus

Praktilise ja käed-külge turvalisuse rakendamise kogemuse saamiseks soovitame **[MCP Security Summiti töötuba (Sherpa)](https://azure-samples.github.io/sherpa/)** – põhjalik juhendatud teekond MCP-serverite turvamiseks Azure'is meetodi abil „haavatavus → ekspluateerimine → parandamine → valideerimine“.

Kõik selle dokumendi turvakontrollid on kooskõlas dokumendiga **[OWASP MCP Azure'i turvajuhend](https://microsoft.github.io/mcp-azure-security-guide/)**, mis pakub OWASP MCP Top 10 riskide käsitlemiseks etalonarhitektuure ja Azure'i-spetsiifilisi rakendusjuhiseid.

## **KOHUSTUSLIKUD turvanõuded**

### **MCP spetsifikatsiooni kriitilised keelud:**

> **KEELATUD**: MCP-serverid **EI TOHI** aktsepteerida tõendeid, mida pole selgesõnaliselt MCP-serveri jaoks väljastatud
>
> **KEELATUD**: MCP-serverid **EI TOHI** käsitada olekuviite omamist autentimisena
>
> **NÕUTAV**: autoriseerimist rakendavad MCP-serverid **PEAVAD** kontrollima KÕIKI sissetulevaid päringuid
>
> **KOHUSTUSLIK**: MCP-puhverserverid, mis kasutavad staatilist kolmanda osapoole kliendi ID-d
> **PEAVAD** saama igalt MCP-kliendilt nõusoleku enne autoriseerimise edastamist

---

## 1. **Autentimise ja autoriseerimise kontrollid**

### **Välise identiteedipakkuja lõimimine**

**MCP spetsifikatsioon `2026-07-28`** võimaldab MCP-serveritel delegeerida
autentimise välistele identiteedipakkujatele. HTTP
transpordi puhul hinnatakse autoriseerimist iga päringu korral; kohalikud stdio-serverid hangivad mandaadid
oma keskkonnast.

**Käsitletav OWASP MCP risk**: [MCP07 – ebapiisav autentimine ja autoriseerimine](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Turvalisuse eelised:**
1. **Vähendab kohandatud autentimisega seotud riske**: Väldib vajadust ise identiteedipakkujat rakendada; server peab siiski tõendeid valideerima ja õigusi jõustama
2. **Ettevõttetaseme turvalisus**: Kasutab väljakujunenud identiteedipakkujaid, näiteks Microsoft Entra ID-d, millel on täiustatud turvafunktsioonid
3. **Tsentraliseeritud identiteedihaldus**: Lihtsustab kasutajate elutsükli haldamist, juurdepääsu kontrolli ja vastavusauditit
4. **Mitmeteguriline autentimine**: Kasutab ettevõtte identiteedipakkujate MFA-võimalusi
5. **Tingimusjuurdepääsu eeskirjad**: Kasutab riskipõhiseid juurdepääsukontrolle ja kohanduvat autentimist

**Rakendusnõuded:**
- **Kliendi registreerimine**: Eelista kliendi ID metaandmete dokumente või
  eelregistreerimist; kasuta aegunud dünaamilist kliendi registreerimist ainult
  ühilduvuse tagamiseks
- **Tõendi auditooriumi valideerimine**: Kontrolli, et kõik tõendid oleks selgesõnaliselt MCP-serveri jaoks väljastatud
- **Väljastaja kontrollimine**: Valideeri, et tõendi väljastaja vastab eeldatavale identiteedipakkujale
- **Allkirja kontrollimine**: Tõendi tervikluse krüptograafiline valideerimine
- **Aegumise jõustamine**: Tõendi kehtivusaja piirangute range jõustamine
- **Ulatusi kontrollimine**: Veendu, et tõendid sisaldavad taotletud toimingute jaoks sobivaid õigusi
- **Avastamine**: Avalda RFC 9728 kaitstud ressursi metaandmed ja teata selle
  URL-ist `WWW-Authenticate`; tuvasta autoriseerimisserveri metaandmed
  ressursi põhjal, mitte kontrollimata tõendi põhjal
- **Autoriseerimiskoodi voog**: Nõua PKCE-d **S256**, täpseid ümbersuunamise URI-sid ja
  RFC 8707 `resource` nii autoriseerimis- kui ka tõendipäringutes
- **Vastuse väljastaja**: Võrdle olemasolevat RFC 9207 `iss` täpselt väljastajaga
  mis salvestati enne ümbersuunamist, isegi kui sellest ei teatatud; lükka selle puudumine tagasi
  kui server teatas toe olemasolust, enne koodi vahetamist
- **Mandaatide sidumine**: Salvesta registreeringud ja tõendid väljastaja järgi;
  autoriseerimisserveri vahetamisel hangi uus registreering
- **Metaandmete päringud**: Jõusta CIMD/OAuthi väljamineva liikluse lubatud loendid ja lahendatud aadresside
  valideerimine, ümbersuunamise korduskontroll ning mahu- ja/ajalimiidid SSRF-i vältimiseks

### **Autoriseerimisloogika turvalisus**

**Kriitilised kontrollid:**
- **Põhjalikud autoriseerimisauditid**: Kõigi autoriseerimisotsuste punktide regulaarsed turbeülevaatused
- **Tõrkekindlad vaikeväärtused**: Keela juurdepääs, kui autoriseerimisloogika ei saa teha kindlat otsust
- **Õiguste piirid**: Eri õigustasemete ja ressursile juurdepääsu selge eraldamine
- **Auditilogimine**: Kõigi autoriseerimisotsuste täielik logimine turbe jälgimiseks
- **Regulaarsed juurdepääsuülevaatused**: Kasutajaõiguste ja õiguste määrangute perioodiline valideerimine

## 2. **Tõendite turvalisus ja läbipääsu tõkestamine**

**Käsitletav OWASP MCP risk**: [MCP01 – tõendite väärhaldus ja saladuste avalikustumine](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Tõendite läbipääsu vältimine**

**Tõendite läbipääs on selgesõnaliselt keelatud** MCP autoriseerimise spetsifikatsioonis kriitiliste turvariskide tõttu:

**Käsitletavad turvariskid:**
- **Kontrollidest möödahiilimine**: Möödub olulistest turvakontrollidest, näiteks kiiruse piiramisest, päringute valideerimisest ja liikluse jälgimisest
- **Vastutuse hägustumine**: Võib varjata, milline klient ja vahendaja toimingu tegi, muutes auditeerimise ja juhtumite uurimise keerulisemaks
- **Puhverserveripõhine andmete väljaviimine**: Võimaldab pahatahtlikel osalistel kasutada servereid volitamata andmetele juurdepääsuks puhverserverina
- **Usalduspiiri rikkumine**: Rikub allavoolu teenuste eeldusi tõendite päritolu kohta
- **Külgsuunaline liikumine**: Mitme teenuse vahel kasutatavad kompromiteeritud tõendid võimaldavad rünnakul laiemalt levida

**Rakenduskontrollid:**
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

### **Turvalise tõendihalduse mustrid**

**Head tavad:**
- **Lühikese kehtivusajaga tõendid**: Minimeeri kokkupuuteaega tõendite sagedase vahetamisega
- **Väljastamine vajaduse korral**: Väljasta tõendid ainult siis, kui neid on konkreetsete toimingute jaoks vaja
- **Turvaline salvestus**: Kasuta riistvaralisi turvamooduleid (HSM-id) või turvalisi võtmehoidlaid
- **Tõendi sidumine**: Valideeri tõendi auditoorium ja väljastaja kavandatud MCP
  ressursi, kliendi ja toimingu jaoks
- **Jälgimine ja hoiatused**: Tuvasta reaalajas tõendite väärkasutus või volitamata juurdepääsu mustrid

## 3. **Rakenduse oleku turvakontrollid**

### **Olekuviite kaaperdamise vältimine**

**Käsitletavad ründevektorid:**
- **Viite äraarvamine**: Ennustatavad identifikaatorid paljastavad teise helistaja oleku
- **Kasutajatevaheline taaskasutus**: Varastatud viidet kasutatakse teise identiteediga
- **Kaudne autoriseerimine**: Viite omamist käsitatakse ekslikult kui
  juurdepääsu tõendit

**Olekuviite kontrollid:**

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

**Transpordi turvalisus:**
- **HTTPS-i jõustamine**: Nõua kaug-HTTP-transpordi puhul HTTPS-i
- **Mandaatide käsitlemine**: Saada ja valideeri autoriseerimine iga HTTP-päringu puhul
- **stdio isoleerimine**: Kaitse kohalikke stdio-servereid protsesside isoleerimise ja
  keskkonna mandaatide kontrollidega

### **Olekuline ja olekuta töötlus**

MCP `2026-07-28` on protokollikihis olekuta. Rakendused võivad siiski
olekut säilitada, tagastades ühe tööriistakutsega selgesõnalise viite ja võttes
selle hilisemate kutsete korral tavalise argumendina vastu.

- Salvesta olek transpordiühendusest sõltumatult.
- Seo olekuviited serveripoolselt autentitud põhikasutajaga.
- Käsita viidet nimena, mitte edastatava mandaadina.
- Määra aegunud viidete aegumis- ja taastamiskäitumine.

## 4. **Tehisintellektipõhised turvakontrollid**

**Käsitletavad OWASP MCP riskid**:
- [MCP06 – kavatsusvoo vääramine](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 – tööriista mürgitamine](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 – käsusüst ja käivitamine](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Kaitse viibasüstide eest**

**Microsoft Prompt Shieldsi lõimimine:**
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

**Rakenduskontrollid:**

- **Sisendi valideerimine**: Jõusta argumentide skeeme ja ärireegleid;
  käsitle tööriista väljundit, hangitud sisu ja metaandmeid ebausaldusväärsete andmetena, mitte kunagi
  juhiste või volitustena
- **Sisu piiritlemine**: Süsteemijuhiste ja kasutaja sisu selge eraldamine
- **Juhiste hierarhia**: Vastuoluliste juhiste õiged eelisjärjestuse reeglid
- **Väljundi jälgimine**: Potentsiaalselt kahjulike või manipuleeritud väljundite tuvastamine

### **Tööriista mürgitamise vältimine**

**Tööriista turberaamistik:**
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

**Tööriistade dünaamiline haldamine:**
- **Kinnitamise töövood**: Kasutaja selgesõnaline nõusolek tööriista muudatusteks
- **Tagasipööramise võimalused**: Võimalus taastada tööriista varasem versioon
- **Muudatuste auditeerimine**: Tööriista määratluste muudatuste täielik ajalugu
- **Riskihindamine**: Tööriista turvaseisundi automaatne hindamine

## 5. **Segadusse aetud volitaja ründe vältimine**

### **OAuthi puhverserveri turvalisus**

**Rünnete ennetamise kontrollid:**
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

**Rakendusnõuded:**
- **Kliendi registreerimine**: Eelista eelregistreerimist või kliendi ID metaandmete
  dokumente; käsitle dünaamilist kliendi registreerimist ühilduvuse varuvariandina
- **Kasutaja nõusoleku kontrollimine**: MCP-puhverserverid, mis kasutavad staatilist kolmanda osapoole kliendi
  ID-d, peavad enne autoriseerimise edastamist saama igalt kliendilt nõusoleku
- **Ümbersuunamise URI valideerimine**: Ümbersuunamise sihtkohtade range lubatud loenditel põhinev valideerimine
- **Autoriseerimiskoodi kaitse**: Lühikese kehtivusajaga koodid, mida saab kasutada ainult ühe korra
- **Kliendi identiteedi kontrollimine**: Kliendi mandaatide ja metaandmete põhjalik valideerimine

## 6. **Tööriista käivitamise turvalisus**

### **Liivakast ja isoleerimine**

**Konteineripõhine isoleerimine:**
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

**Protsesside isoleerimine:**
- **Eraldi protsessikontekstid**: Iga tööriista käivitamine eraldatud protsessiruumis
- **Protsessidevaheline side**: Turvalised ja valideeritud IPC-mehhanismid
- **Protsesside jälgimine**: Käitumise analüüs käitamise ajal ja anomaaliate tuvastamine
- **Ressursside piiramine**: Ranged piirangud protsessori, mälu ja I/O-toimingute kasutamisele

### **Vähimate õiguste rakendamine**

**Õiguste haldus:**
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

## 7. **Tarneahela turvakontrollid**

**Käsitletav OWASP MCP risk**: [MCP04 – tarkvara tarneahela ründed ja sõltuvuste võltsimine](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Sõltuvuste kontrollimine**

**Komponentide põhjalik turvalisus:**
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

### **Pidev jälgimine**

**Tarneahela ohtude tuvastamine:**
- **Sõltuvuste seisundi jälgimine**: Kõigi sõltuvuste pidev hindamine turvaprobleemide suhtes
- **Ohuteabe lõimimine**: Reaalajas teave uute tarneahelaohtude kohta
- **Käitumise analüüs**: Väliste komponentide ebatavalise käitumise tuvastamine
- **Automaatne reageerimine**: Kompromiteeritud komponentide kohene ohjeldamine

## 8. **Jälgimise ja tuvastamise kontrollid**

**Käsitletav OWASP MCP risk**: [MCP08 – auditi ja telemeetria puudumine](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Turbeinfo ja sündmuste haldus (SIEM)**

**Põhjalik logimisstrateegia:**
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

### **Reaalajas ohtude tuvastamine**

**Käitumisanalüütika:**
- **Kasutajate käitumise analüüs (UBA)**: Ebatavaliste kasutajate juurdepääsumustrite tuvastamine
- **Üksuste käitumise analüüs (EBA)**: MCP-serveri ja tööriistade käitumise jälgimine
- **Masinõppepõhine anomaaliate tuvastamine**: Tehisintellektil põhinev turvaohtude tuvastamine
- **Ohuteabe korrelatsioon**: Täheldatud tegevuste võrdlemine teadaolevate ründemustritega

## 9. **Juhtumitele reageerimine ja taastamine**

### **Automatiseeritud reageerimisvõimekus**

**Kohesed reageerimismeetmed:**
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

### **Kohtuekspertiisi võimalused**

**Uurimise toetamine:**
- **Auditijälje säilitamine**: Muutmatu logimine krüptograafilise terviklusega
- **Tõendite kogumine**: Asjakohaste turbeandmete automaatne kogumine
- **Ajajoone rekonstrueerimine**: Turbeintsidendini viinud sündmuste üksikasjalik järjestus
- **Mõju hindamine**: Kompromiteerimise ulatuse ja andmete avalikuks saamise hindamine

## **Turbearhitektuuri peamised põhimõtted**

### **Kaitse sügavuti**
- **Mitu turvakihti**: Turbearhitektuuris puudub üksainus tõrkepunkt
- **Liigsed turbekontrollid**: Kriitiliste funktsioonide kattuvad turvameetmed
- **Tõrkekindlad mehhanismid**: Turvalised vaikesätted süsteemi tõrgete või rünnete korral

### **Nullusalduse rakendamine**
- **Ära kunagi usalda, kontrolli alati**: Kõigi üksuste ja päringute pidev valideerimine
- **Vähimate õiguste põhimõte**: Kõigi komponentide minimaalsed juurdepääsuõigused
- **Mikrosegmenteerimine**: Detailsed võrgu- ja juurdepääsukontrollid

### **Turvalisuse pidev arendamine**
- **Kohanemine ohumaastikuga**: Regulaarsed uuendused esilekerkivate ohtudega tegelemiseks
- **Turbekontrollide tõhusus**: Kontrollide pidev hindamine ja täiustamine
- **Spetsifikatsioonidele vastavus**: Vastavus arenevatele MCP turbestandarditele

---

## **Rakendusressursid**

### **Ametlik MCP dokumentatsioon**
- [MCP spetsifikatsioon (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP turvalisuse parimad tavad](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP autoriseerimise spetsifikatsioon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP turberessursid**
- [OWASP MCP Azure'i turbejuhend](https://microsoft.github.io/mcp-azure-security-guide/) - Põhjalik OWASP MCP Top 10 koos Azure'i rakendusega
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Ametlikud OWASP MCP turberiskid
- [MCP turvalisuse tippkohtumise töötuba (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktiline MCP turbekoolitus Azure'i jaoks

### **Microsofti turbelahendused**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Turvastandardid**
- [OAuth 2.0 turvalisuse parimad tavad (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP-i suurte keelemudelite Top 10](https://genai.owasp.org/)
- [NIST-i küberturvalisuse raamistik](https://www.nist.gov/cyberframework)

---

> **Tähtis:** Need turbemeetmed kajastavad MCP spetsifikatsiooni
> `2026-07-28`. Kontrolli alati üle
> [kehtivast ametlikust dokumentatsioonist](https://modelcontextprotocol.io/specification/2026-07-28/)
> kuna standardid arenevad pidevalt.

## Põhisõnum

Vali iga usalduspiiri jaoks sobivad kontrollid ja seejärel kontrolli nende rakendamist;
näidispoliitikate loendid ei asenda jõustamist.

## Mis järgmiseks

- Eelmine: [MCP turvalisuse parimad tavad](./mcp-security-best-practices.md)
- Tagasi: [Turvalisuse õppetund](./README.md)
- Jätka põhiteekonda: [Lihtne autentimine](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->