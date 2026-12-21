# MCP:n tietoturvakontrollit

Tämä oppitunti perustuu määrityksen versioon [MCP-määritys 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Taso:** Edistynyt viiteaineisto. **Arvioitu kesto:** 40 minuuttia, ilman käyttöönottoa.

**Edellytykset:** Suorita ensin [tietoturvaoppitunti](./README.md) ja tutustu
[tietoturvan parhaiden käytäntöjen viiteaineistoon](./mcp-security-best-practices.md) .
Tunnuksen **yleisö** määrittää aiotun palvelun; **laajuus** nimeää
sallitun toiminnon. Alla olevissa [edistyneissä termeissä](./README.md#terms-for-the-advanced-references)
määritellään alla käytetyt OAuth- ja pyyntömallitermit. YAML-lohkot ovat
havainnollistavia käytäntöjä, eivät suoritettavaa määritystä.

## Oppimistavoitteet

Tämän viiteaineiston luettuasi osaat:

- Yhdistää pyydetyn toiminnon valtuutus-, tila- ja sisällönkäsittelykontrolleihin.
- Tunnistaa, mitä kontrolli tekee ja mikä on vielä varmennettava erikseen.

## Kontrollien käyttäminen

Lue ensimmäisellä tarkastelukerralla osiot 1–4: pyyntöjen valtuutus, tunnukset, tila
ja epäluotettu sisältö. Valitse todellinen toiminto ja kirjaa soittaja, resurssi,
vaadittu käyttöoikeus ja se, mitä tapahtuu, jos varmennus epäonnistuu.
Osioissa 5–9 käsitellään lisäkontrolleja välityspalvelimille, eristykselle, toimitusketjulle ja operoinnille
monimutkaisempia järjestelmiä varten.

**Tarkistus:** Soittajalla on kelvollinen tunnus ja toiselle käyttäjälle kuuluva tunniste.
Voiko palvelin palauttaa kyseisen käyttäjän tiedot? Ei. Sen on tarkistettava, että todennetulla
soittajalla on oikeus käyttää kyseistä tunnistetta; tunnisteen arvaamattomuus ei todista
omistajuutta. Älä kopioi havainnollistavaa YAML-koodia tuotantomääritykseen.

> **Voimassa oleva standardi:** Tämä asiakirja perustuu versioihin
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> ja viralliseen asiakirjaan
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Käytä näiden kontrollien rinnalla [voimassa olevia valtuutusvaatimuksia](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ja moduulin [pyyntömallin ja OAuthin tarkistuslistaa](./README.md#secure-the-current-request-model)
Suoritettava [valtuutusesimerkki](./samples/cimd-dcr-auth/README.md)
käyttää SDK-versiota 2.4.0 ja vain nykyaikaista HTTP-palvelua.

## Pyyntöjen rajat

Valtuuta jokainen POST-pyyntö erikseen. Edellytä varattuja pyyntökohtaisia `_meta`
kenttiä ja vastaavia `MCP-Protocol-Version`, `Mcp-Method`-arvoja sekä soveltuvia
`Mcp-Name` otsakkeita. Validoi `Host` ja mukana oleva `Origin`, myös
välityspalvelimen takana; luota välitettyihin otsakkeisiin vain erikseen luotetusta välityspalvelimesta.
MCP:ssä ei ole alustusvaihetta, istuntotunnusta, GET-tapahtumapäätepistettä eikä
istunnon laajuista käyttöoikeuden myöntämistä. `2026-07-28`.

Käytä `server/discover` ominaisuuksia varten. Pidä soittajasta riippuvat välimuistitulokset
yksityisinä (`cacheScope: "private"`); `ttlMs` on tuoreusvihje, ei lupa
ohittaa valtuutus. Tuloksissa käytetään `resultType`; MRTR-uusintayrityksissä kulkevat mukana
`inputResponses` ja läpinäkymätön `requestState` ja ne on valtuutettava samalla tavalla
kuin alkuperäinen kutsu. Suojaa arkaluonteinen tila väärentämiseltä,
käyttäjien väliseltä uudelleenkäytöltä, vanhenemiselta ja toistolta.

Model Context Protocol (MCP) on kehittynyt merkittävästi, ja sen tietoturvakontrollit torjuvat sekä perinteisiä ohjelmistoturvallisuuden uhkia että tekoälyyn liittyviä uhkia. Tässä asiakirjassa esitellään kattavat tietoturvakontrollit turvallisiin MCP-toteutuksiin OWASP MCP Top 10 -viitekehyksen mukaisesti.

## 🏔️ Käytännönläheinen tietoturvakoulutus

Suosittelemme käytännön kokemuksen hankkimiseksi tietoturvan toteuttamisesta **[MCP Security Summit -työpajaa (Sherpa)](https://azure-samples.github.io/sherpa/)** – kattavaa ohjattua retkeä MCP-palvelinten suojaamiseen Azuressa menetelmällä "haavoittuva → hyödynnä → korjaa → validoi".

Kaikki tämän asiakirjan tietoturvakontrollit ovat yhdenmukaisia asiakirjan kanssa **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, , joka sisältää viitearkkitehtuureja ja Azure-kohtaisia toteutusohjeita OWASP MCP Top 10 -uhkiin.

## **PAKOLLISET tietoturvavaatimukset**

### **MCP-määrityksen kriittiset kiellot:**

> **KIELLETTY**: MCP-palvelimet **EIVÄT SAA** hyväksyä tunnuksia, joita ei ole nimenomaisesti myönnetty MCP-palvelimelle
>
> **KIELLETTY**: MCP-palvelimet **EIVÄT SAA** pitää tilatunnisteen hallussapitoa todennuksena
>
> **VAADITTU**: valtuutusta toteuttavien MCP-palvelinten **ON** varmennettava KAIKKI saapuvat pyynnöt
>
> **PAKOLLINEN**: staattista kolmannen osapuolen asiakastunnusta käyttävien MCP-välityspalvelinten
> **ON** hankittava jokaisen MCP-asiakkaan suostumus ennen valtuutuksen välittämistä

---

## 1. **Todennuksen ja valtuutuksen kontrollit**

### **Ulkoisen identiteetintarjoajan integrointi**

**MCP-määritys `2026-07-28`** sallii MCP-palvelinten delegoida
todennuksen ulkoisille identiteetintarjoajille. HTTP
siirtojen valtuutus arvioidaan pyyntökohtaisesti; paikalliset stdio-palvelimet saavat tunnistetiedot
ympäristöstään.

**Käsiteltävä OWASP MCP -riski**: [MCP07 – Riittämätön todennus ja valtuutus](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Tietoturvaedut:**
1. **Pienemmät mukautetun todennuksen riskit**: Vältetään oman identiteetintarjoajan toteuttaminen; palvelimesi on silti validoitava tunnukset ja valvottava käyttöoikeuksia
2. **Yritystason tietoturva**: Hyödynnetään vakiintuneita identiteetintarjoajia, kuten Microsoft Entra ID:tä, ja niiden edistyneitä tietoturvaominaisuuksia
3. **Keskitetty identiteetinhallinta**: Yksinkertaistaa käyttäjien elinkaaren hallintaa, käyttöoikeuksien valvontaa ja vaatimustenmukaisuuden auditointia
4. **Monivaiheinen todennus**: Hyödynnetään yritysten identiteetintarjoajien MFA-ominaisuuksia
5. **Ehdollisen käytön käytännöt**: Hyödynnetään riskiperusteisia käyttöoikeuksien valvontatoimia ja mukautuvaa todennusta

**Toteutusvaatimukset:**
- **Asiakkaiden rekisteröinti**: Suosi Client ID Metadata Documents -asiakirjoja tai
  ennakkorekisteröintiä; käytä vanhentunutta dynaamista asiakasrekisteröintiä vain
  yhteensopivuuden vuoksi
- **Tunnuksen yleisön validointi**: Varmista, että kaikki tunnukset on nimenomaisesti myönnetty MCP-palvelimelle
- **Myöntäjän varmennus**: Validoi, että tunnuksen myöntäjä vastaa odotettua identiteetintarjoajaa
- **Allekirjoituksen varmennus**: Tunnuksen eheyden kryptografinen validointi
- **Vanhenemisen valvonta**: Valvo tunnusten voimassaoloaikojen rajoja tiukasti
- **Laajuuden validointi**: Varmista, että tunnuksilla on pyydettyihin toimintoihin sopivat käyttöoikeudet
- **Löydettävyys**: Julkaise RFC 9728:n mukaiset suojatun resurssin metatiedot ja ilmoita niiden
  URL-osoite kohdassa `WWW-Authenticate`; hae valtuutuspalvelimen metatiedot
  resurssista, älä vahvistamattomasta tunnuksesta
- **Valtuutuskoodin kulku**: Edellytä PKCE:tä **S256:lla**, täsmällisiä uudelleenohjaus-URI-osoitteita sekä
  RFC 8707:ää `resource` sekä valtuutus- että tunnuspyynnöissä
- **Vastausmyöntäjä**: Vertaa mukana olevaa RFC 9207:n mukaista arvoa `iss` täsmälleen myöntäjään
  joka kirjattiin ennen uudelleenohjausta, vaikka sitä ei olisi ilmoitettu; hylkää sen puuttuminen
  ennen koodin vaihtamista, jos palvelin on ilmoittanut tukevansa sitä
- **Tunnistetietojen sitominen**: Tallenna rekisteröinnit ja tunnukset myöntäjän mukaan;
  hanki uusi rekisteröinti, kun vaihdat valtuutuspalvelinta
- **Metatietojen noudot**: Valvo CIMD:tä/ja OAuthin ulospäin suuntautuvan liikenteen sallittujen kohteiden luetteloita sekä ratkaistujen osoitteiden
  validointia, uudelleenohjausten uudelleenvalidointia ja koko- ja/aikarajoja SSRF:n estämiseksi

### **Valtuutuslogiikan tietoturva**

**Kriittiset kontrollit:**
- **Kattavat valtuutusauditoinnit**: Kaikkien valtuutuspäätösten kohtien säännölliset tietoturvatarkastukset
- **Turvalliset oletusarvot**: Estä pääsy, kun valtuutuslogiikka ei pysty tekemään varmaa päätöstä
- **Käyttöoikeuksien rajat**: Erota selkeästi eri oikeustasot ja resurssien käyttö
- **Auditointiloki**: Kirjaa kaikki valtuutuspäätökset kattavasti tietoturvan valvontaa varten
- **Säännölliset käyttöoikeustarkastukset**: Tarkista käyttäjien käyttöoikeudet ja oikeustasomääritykset säännöllisesti

## 2. **Tunnusten tietoturva ja välittämisen estäminen**

**Käsiteltävä OWASP MCP -riski**: [MCP01 – Tunnusten virheellinen hallinta ja salaisuuksien paljastuminen](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Tunnusten välittämisen estäminen**

**Tunnusten välittäminen on nimenomaisesti kielletty** MCP:n valtuutusmäärityksessä kriittisten tietoturvariskien vuoksi:

**Torjuttavat tietoturvariskit:**
- **Kontrollien kiertäminen**: Ohittaa olennaisia tietoturvakontrolleja, kuten nopeusrajoitukset, pyyntöjen validoinnin ja liikenteen valvonnan
- **Vastuuvelvollisuuteen liittyvä riski**: Voi hämärtää, mikä asiakas ja välittäjä suoritti toiminnon, mikä vaikeuttaa auditointia ja poikkeamien tutkintaa
- **Välityspalvelimen kautta tapahtuva tietojen suodattaminen**: Mahdollistaa sen, että pahantahtoiset toimijat käyttävät palvelimia välityspalvelimina luvattomaan tietojen käyttöön
- **Luottamusrajojen rikkominen**: Rikkoo taustapalveluiden oletuksia tunnusten alkuperään liittyvästä luottamuksesta
- **Sivuttaissiirtymä**: Useissa palveluissa vaarantuneet tunnukset mahdollistavat hyökkäyksen laajentamisen

**Toteutuskontrollit:**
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

### **Turvalliset tunnustenhallintamallit**

**Parhaat käytännöt:**
- **Lyhytikäiset tunnukset**: Pienennä altistumisikkunaa kierrättämällä tunnuksia usein
- **Juuri oikeaan aikaan myöntäminen**: Myönnä tunnuksia vain, kun niitä tarvitaan tiettyihin toimintoihin
- **Turvallinen tallennus**: Käytä laitteistopohjaisia tietoturvamoduuleja (HSM-moduuleja) tai suojattuja avainsäilöjä
- **Tunnuksen sitominen**: Validoi tarkoitetun MCP-resurssin tunnuksen yleisö ja myöntäjä
  sekä asiakas ja toiminto
- **Valvonta ja hälytykset**: Tunnista tunnusten väärinkäyttö tai luvattoman käytön mallit reaaliajassa

## 3. **Sovellustilan tietoturvakontrollit**

### **Tilatunnisteiden kaappauksen estäminen**

**Torjuttavat hyökkäystavat:**
- **Tunnisteiden arvailu**: Ennustettavat tunnisteet paljastavat toisen soittajan tilan
- **Käyttäjien välinen uudelleenkäyttö**: Varastettua tunnistetta käytetään toisella identiteetillä
- **Epäsuora valtuutus**: Tunnisteen hallussapitoa pidetään virheellisesti
  osoituksena käyttöoikeudesta

**Tilatunnisteiden kontrollit:**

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

**Siirtoturvallisuus:**
- **HTTPS:n pakollinen käyttö**: Edellytä HTTPS:ää etäkäytön HTTP-siirroissa
- **Tunnistetietojen käsittely**: Lähetä ja validoi valtuutus jokaisessa HTTP-pyynnössä
- **stdio-eristys**: Suojaa paikalliset stdio-palvelimet prosessieristyksellä ja
  ympäristön tunnistetietojen kontrolleilla

### **Tilallinen ja tilaton toteutus**

MCP `2026-07-28` on protokollatasolla tilaton. Sovellukset voivat silti
ylläpitää tilaa palauttamalla nimenomaisen tunnisteen yhden työkalukutsun yhteydessä ja hyväksymällä
sen tavallisena argumenttina myöhemmissä kutsuissa.

- Tallenna tila erillään yksittäisestä siirtoyhteydestä.
- Sido tilatunnisteet palvelinpuolella todennettuun käyttäjään.
- Käsittele tunnistetta nimenä, älä haltijatunnistetietona.
- Määritä vanhentuneiden tunnisteiden vanhenemis- ja palautumismenettely.

## 4. **Tekoälykohtaiset tietoturvakontrollit**

**Käsiteltävät OWASP MCP -riskit**:
- [MCP06 – Aikomusvirran väärentäminen](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 – Työkalujen myrkyttäminen](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 – Komentojen injektointi ja suoritus](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Prompt-injektiohyökkäysten torjunta**

**Microsoft Prompt Shields -integrointi:**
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

**Toteutuskontrollit:**

- **Syötteiden validointi**: Valvo argumenttien skeemoja ja liiketoimintasääntöjä;
  käsittele työkalujen tulosteita, haettua sisältöä ja metatietoja epäluotettuina tietoina, älä koskaan
  ohjeina tai valtuutuksina
- **Sisällön rajojen määrittely**: Erota järjestelmäohjeet ja käyttäjän sisältö selkeästi toisistaan
- **Ohjeiden hierarkia**: Määritä ristiriitaisten ohjeiden oikea etusijajärjestys
- **Tulosteiden valvonta**: Tunnista mahdollisesti haitalliset tai manipuloidut tulosteet

### **Työkalujen myrkyttämisen estäminen**

**Työkalujen tietoturvakehys:**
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

**Työkalujen dynaaminen hallinta:**
- **Hyväksyntätyönkulut**: Hanki käyttäjältä nimenomainen suostumus työkalujen muutoksiin
- **Palautusmahdollisuudet**: Mahdollisuus palauttaa työkalun aiempi versio
- **Muutosten auditointi**: Pidä täydellistä historiaa työkalumääritelmien muutoksista
- **Riskinarviointi**: Arvioi työkalujen tietoturvan taso automaattisesti

## 5. **Hämmentyneen sijaisen hyökkäysten estäminen**

### **OAuth-välityspalvelimen tietoturva**

**Hyökkäysten torjuntakontrollit:**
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

**Toteutusvaatimukset:**
- **Asiakkaiden rekisteröinti**: Suosi ennakkorekisteröintiä tai Client ID Metadata
  Documents -asiakirjoja; käsittele dynaamista asiakasrekisteröintiä yhteensopivuuden vararatkaisuna
- **Käyttäjän suostumuksen varmentaminen**: Staattista kolmannen osapuolen asiakastunnusta käyttävien MCP-välityspalvelinten
  on hankittava asiakaskohtainen suostumus ennen valtuutuksen välittämistä
- **Uudelleenohjaus-URI:n validointi**: Validoi uudelleenohjauskohteet tiukasti sallittujen kohteiden luetteloa käyttäen
- **Valtuutuskoodin suojaus**: Lyhytikäiset koodit ja kertakäyttöisyyden valvonta
- **Asiakkaan identiteetin varmentaminen**: Validoi asiakkaan tunnistetiedot ja metatiedot perusteellisesti

## 6. **Työkalujen suoritusturvallisuus**

### **Hiekkalaatikointi ja eristys**

**Konttipohjainen eristys:**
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

**Prosessieristys:**
- **Erilliset prosessikontekstit**: Suorita kukin työkalu eristetyssä prosessiympäristössä
- **Prosessien välinen viestintä**: Käytä suojattuja IPC-mekanismeja ja validoi ne
- **Prosessien valvonta**: Analysoi suorituksenaikaista toimintaa ja havaitse poikkeamat
- **Resurssien käytön rajoittaminen**: Aseta tiukat rajat suorittimen, muistin ja I/O-toiminnoille

### **Vähimpien käyttöoikeuksien toteutus**

**Käyttöoikeuksien hallinta:**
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

## 7. **Toimitusketjun tietoturvakontrollit**

**Käsiteltävä OWASP MCP -riski**: [MCP04 – Ohjelmiston toimitusketjuhyökkäykset ja riippuvuuksien peukalointi](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Riippuvuuksien varmennus**

**Kattava komponenttien tietoturva:**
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

### **Jatkuva valvonta**

**Toimitusketjun uhkien tunnistus:**
- **Riippuvuuksien kunnon valvonta**: Arvioi jatkuvasti kaikkien riippuvuuksien tietoturvaongelmia
- **Uhkatiedon integrointi**: Hanki reaaliaikaisia päivityksiä uusista toimitusketju-uhista
- **Käyttäytymisanalyysi**: Tunnista ulkoisten komponenttien epätavallinen toiminta
- **Automaattinen reagointi**: Eristä vaarantuneet komponentit välittömästi

## 8. **Valvonta- ja tunnistuskontrollit**

**Käsiteltävä OWASP MCP -riski**: [MCP08 – Auditoinnin ja telemetrian puute](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Tietoturvatiedot ja tapahtumien hallinta (SIEM)**

**Kattava lokitusstrategia:**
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

### **Reaaliaikainen uhkien tunnistus**

**Käyttäytymisanalytiikka:**
- **Käyttäjien käyttäytymisanalytiikka (UBA)**: Epätavallisten käyttäjien käyttömallien tunnistaminen
- **Entiteettien käyttäytymisanalytiikka (EBA)**: MCP-palvelimen ja työkalujen toiminnan valvonta
- **Koneoppimiseen perustuva poikkeamien tunnistus**: Tekoälypohjainen tietoturvauhkien tunnistaminen
- **Uhkatiedon korrelointi**: Havaittujen toimintojen vertaaminen tunnettuihin hyökkäysmalleihin

## 9. **Tietoturvapoikkeamien käsittely ja palautuminen**

### **Automaattiset reagointitoiminnot**

**Välittömät reagointitoimet:**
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

### **Oikeuslääketieteelliset valmiudet**

**Tutkinnan tukeminen:**
- **Tarkastusketjun säilyttäminen**: Muuttumaton lokikirjaus, jonka eheys varmistetaan kryptografisesti
- **Todisteiden kerääminen**: Tietoturvan kannalta olennaisten artefaktien automaattinen kerääminen
- **Aikajanan rekonstruointi**: Yksityiskohtainen tapahtumaketju, joka johti tietoturvapoikkeamiin
- **Vaikutusten arviointi**: Murtautumisen laajuuden ja tietojen paljastumisen arviointi

## **Tietoturva-arkkitehtuurin keskeiset periaatteet**

### **Syvyyssuuntainen puolustus**
- **Useita tietoturvakerroksia**: Tietoturva-arkkitehtuurissa ei ole yksittäistä vikapistettä
- **Redundantit kontrollit**: Kriittisten toimintojen päällekkäiset tietoturvatoimet
- **Turvalliseen tilaan siirtymisen mekanismit**: Turvalliset oletusasetukset, kun järjestelmissä ilmenee virheitä tai niihin kohdistuu hyökkäyksiä

### **Nollaluottamuksen toteuttaminen**
- **Älä koskaan luota, varmista aina**: Kaikkien entiteettien ja pyyntöjen jatkuva validointi
- **Vähimpien käyttöoikeuksien periaate**: Kaikkien komponenttien vähimmäiskäyttöoikeudet
- **Mikrosegmentointi**: Yksityiskohtaiset verkko- ja käyttöoikeuksien hallintakeinot

### **Tietoturvan jatkuva kehittäminen**
- **Sopeutuminen uhkaympäristöön**: Säännölliset päivitykset uusien uhkien torjumiseksi
- **Tietoturvakontrollien tehokkuus**: Kontrollien jatkuva arviointi ja parantaminen
- **Määritysten noudattaminen**: Yhdenmukaisuus kehittyvien MCP-tietoturvastandardien kanssa

---

## **Toteutuksen resurssit**

### **MCP:n virallinen dokumentaatio**
- [MCP-määritys (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP:n tietoturvan parhaat käytännöt](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP:n valtuutusmääritys](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP:n MCP-tietoturvaresurssit**
- [OWASP:n MCP:n Azure-tietoturvaopas](https://microsoft.github.io/mcp-azure-security-guide/) - Kattava OWASP MCP Top 10 sekä toteutus Azuressa
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - OWASP:n viralliset MCP-tietoturvariskit
- [MCP Security Summit -työpaja (Sherpa)](https://azure-samples.github.io/sherpa/) - Käytännönläheistä tietoturvakoulutusta MCP:stä Azuressa

### **Microsoftin tietoturvaratkaisut**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Tietoturvastandardit**
- [OAuth 2.0:n tietoturvan parhaat käytännöt (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP:n suurten kielimallien Top 10](https://genai.owasp.org/)
- [NISTin kyberturvallisuuskehys](https://www.nist.gov/cyberframework)

---

> **Tärkeää:** Nämä tietoturvakontrollit vastaavat MCP-määritystä
> `2026-07-28`. Tarkista aina
> [ajantasaisesta virallisesta dokumentaatiosta](https://modelcontextprotocol.io/specification/2026-07-28/)
> standardien kehittyessä jatkuvasti.

## Yhteenveto

Valitse kullekin luottamusrajalle sopivat kontrollit ja varmista sitten toteutus;
esimerkkikäytäntöjen luettelot eivät korvaa niiden toimeenpanon valvontaa.

## Seuraavaksi

- Edellinen: [MCP:n tietoturvan parhaat käytännöt](./mcp-security-best-practices.md)
- Palaa kohteeseen: [Tietoturvaoppitunti](./README.md)
- Jatka peruspolkua: [Yksinkertainen todennus](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->