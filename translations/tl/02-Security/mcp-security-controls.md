# Mga kontrol sa seguridad ng MCP

Itinatampok sa araling ito ang [MCP Specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Antas:** Sanggunian para sa advanced na antas. **Tinatayang oras:** 40 minuto, hindi kasama ang pag-setup.

**Mga kinakailangan:** Kumpletuhin muna ang [aralin sa seguridad](./README.md) at ang
[sanggunian sa pinakamahuhusay na kasanayan sa seguridad](./mcp-security-best-practices.md) bago magpatuloy.
Ang **audience** ng token ay tumutukoy sa nilalayong serbisyo nito; ang **scope** ay tumutukoy sa
pinahihintulutang operasyon. Tinutukoy ng [mga advanced na termino](./README.md#terms-for-the-advanced-references)
ang mga termino sa OAuth at modelo ng kahilingan na gagamitin sa ibaba. Ang mga YAML block ay
mga halimbawang patakaran, hindi mga executable na configuration.

## Mga layunin sa pagkatuto

Pagkatapos basahin ang sangguniang ito, magagawa mong:

- Itugma ang hinihiling na operasyon sa mga kontrol para sa awtorisasyon, state, at pangangasiwa ng nilalaman.
- Tukuyin kung ano ang ginagawa ng isang kontrol at kung ano pa ang kailangang hiwalay na beripikahin.

## Paggamit sa mga kontrol

Para sa unang pagsusuri, basahin ang mga seksyon 1–4: awtorisasyon ng kahilingan, mga token, state,
at hindi pinagkakatiwalaang nilalaman. Pumili ng aktuwal na operasyon at itala ang tumatawag, ang
resource, ang kinakailangang pahintulot, at kung ano ang mangyayari kapag nabigo ang beripikasyon.
Saklaw ng mga seksyon 5–9 ang mga karagdagang kontrol para sa proxy, isolation, supply chain, at operasyon
para sa mas masalimuot na mga sistema.

**Pagsusuri:** May wastong token ang tumatawag at hawakan na pag-aari ng ibang user.
Maaari bang ibalik ng server ang data ng user na iyon? Hindi. Dapat nitong tiyakin na awtorisado ang napatotohanang
tumatawag na gamitin ang hawakang iyon; hindi patunay ng pagmamay-ari ang isang hawakang mahirap hulaan.
Huwag kopyahin ang halimbawang YAML sa isang production configuration.

> **Kasalukuyang pamantayan:** Alinsunod ang dokumentong ito sa
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> at sa opisyal na
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Gamitin ang [kasalukuyang mga kinakailangan sa awtorisasyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
at ang [checklist ng modelo ng kahilingan at OAuth](./README.md#secure-the-current-request-model)
ng modyul kasama ng mga kontrol na ito. Ginagamit ng executable na [halimbawa ng awtorisasyon](./samples/cimd-dcr-auth/README.md)
ang SDK 2.4.0 na may modern-only na paghahatid sa HTTP.

## Mga hangganan ng kahilingan

Hiwa-hiwalay na pahintulutan ang bawat POST. Atasan ang nakalaang mga field sa bawat kahilingan `_meta`
at ang mga katugmang `MCP-Protocol-Version`, `Mcp-Method`at naaangkop na
`Mcp-Name` header. Patunayan ang `Host` at ang umiiral na `Origin`kabilang ang kapag nasa likod ng isang
proxy; pagkatiwalaan lamang ang mga ipinasa na header mula sa hayagang pinagkakatiwalaang proxy.
Walang initialization handshake, session ID, GET event endpoint, o
pangkalahatang pahintulot para sa buong session sa MCP `2026-07-28`.

Gamitin ang `server/discover` para sa mga capability. Panatilihing pribado ang mga naka-cache na resulta na nakadepende sa tumatawag
at (`cacheScope: "private"`); `ttlMs` ay pahiwatig lamang ng pagiging bago, hindi pahintulot
na laktawan ang awtorisasyon. Gumagamit ang mga resulta ng `resultType`; ipinapasa ng mga muling pagsubok sa MRTR ang
`inputResponses` at opaque na `requestState` at kailangan ang parehong mga pagsusuri sa awtorisasyon
gaya ng sa orihinal na tawag. Protektahan ang sensitibong state laban sa pakikialam,
muling paggamit ng ibang user, pag-expire, at replay.

Ang Model Context Protocol (MCP) ay lubos nang umunlad, na may pinahusay na mga kontrol sa seguridad na tumutugon kapwa sa tradisyonal na seguridad ng software at sa mga banta na partikular sa AI. Nagbibigay ang dokumentong ito ng komprehensibong mga kontrol sa seguridad para sa ligtas na implementasyon ng MCP, na nakaayon sa balangkas ng OWASP MCP Top 10.

## 🏔️ Praktikal na Pagsasanay sa Seguridad

Para sa praktikal at aktuwal na karanasan sa pagpapatupad ng seguridad, inirerekomenda namin ang **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** — isang komprehensibong pinatnubayang ekspedisyon para tiyakin ang seguridad ng mga MCP server sa Azure gamit ang pamamaraang “may kahinaan → pagsasamantala → pag-aayos → pagpapatunay.”

Nakaayon sa **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, ang lahat ng kontrol sa seguridad sa dokumentong ito; nagbibigay ito ng mga reference architecture at gabay sa implementasyon na partikular sa Azure para sa mga panganib sa OWASP MCP Top 10.

## **MGA KINAKAILANGANG SEGURIDAD NA DAPAT TUPARIN**

### **Mga Kritikal na Ipinagbabawal ng MCP Specification:**

> **IPINAGBABAWAL**: ang mga MCP server **AY HINDI DAPAT** tumanggap ng anumang token na hindi hayagang inilabas para sa MCP server
>
> **IPINAGBABAWAL**: ang mga MCP server **AY HINDI DAPAT** ituring na pagpapatotoo ang pagkakaroon ng state handle
>
> **KINAKAILANGAN**: ng mga MCP server na nagpapatupad ng awtorisasyon **NA** beripikahin ang LAHAT ng papasok na kahilingan
>
> **KINAKAILANGAN**: ng mga proxy server ng MCP na gumagamit ng static na client ID ng ikatlong partido
> **NA** kumuha ng pahintulot para sa bawat MCP client bago ipasa ang awtorisasyon

---

## 1. **Mga Kontrol sa Pagpapatotoo at Awtorisasyon**

### **Pagsasama sa Panlabas na Identity Provider**

**Pinahihintulutan ng MCP Specification `2026-07-28`** ang mga MCP server na italaga ang
pagpapatotoo sa mga panlabas na identity provider. Sinusuri ang awtorisasyon para sa mga HTTP
transport sa bawat kahilingan; kumukuha naman ng mga kredensyal ang mga lokal na stdio server
mula sa kanilang kapaligiran.

**Panganib sa OWASP MCP na Tinutugunan**: [MCP07 - Hindi Sapat na Pagpapatotoo at Awtorisasyon](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Mga Benepisyo sa Seguridad:**
1. **Binabawasan ang mga Panganib ng Pasadyang Pagpapatotoo**: Iniiwasan ang sarili mong pagpapatupad ng identity provider; kailangan pa ring patunayan ng iyong server ang mga token at ipatupad ang mga pahintulot
2. **Seguridad na Pang-enterprise**: Ginagamit ang mga napatunayang identity provider gaya ng Microsoft Entra ID na may mga advanced na feature sa seguridad
3. **Sentralisadong Pamamahala ng Pagkakakilanlan**: Pinapasimple ang pamamahala sa siklo ng buhay ng user, pagkontrol sa access, at pag-audit para sa pagsunod
4. **Multi-Factor Authentication**: Namamana ang mga kakayahan sa MFA mula sa mga identity provider ng enterprise
5. **Mga Patakaran sa Conditional Access**: Nakikinabang sa pagkontrol sa access batay sa panganib at adaptive na pagpapatotoo

**Mga Kinakailangan sa Implementasyon:**
- **Pagpaparehistro ng Client**: Mas piliin ang Client ID Metadata Documents o
  paunang pagpaparehistro; gamitin lamang ang hindi na inirerekomendang Dynamic Client Registration para sa
  pagkakatugma
- **Pagpapatunay sa Audience ng Token**: Tiyaking hayagang inilabas ang lahat ng token para sa MCP server
- **Pagpapatunay sa Issuer**: Patunayang tumutugma ang issuer ng token sa inaasahang identity provider
- **Pagpapatunay ng Lagda**: Kriptograpikong pagpapatunay ng integridad ng token
- **Pagpapatupad ng Pag-expire**: Mahigpit na pagpapatupad ng mga limitasyon sa tagal ng bisa ng token
- **Pagpapatunay sa Scope**: Tiyaking naglalaman ang mga token ng naaangkop na pahintulot para sa mga hinihiling na operasyon
- **Discovery**: I-publish ang RFC 9728 Protected Resource Metadata at ianunsyo ang URL nito
  sa `WWW-Authenticate`; tuklasin ang metadata ng authorization server mula sa
  resource, hindi mula sa hindi pa napatunayang token
- **Daloy ng authorization code**: Atasan ang PKCE **S256**, mga eksaktong redirect URI, at
  RFC 8707 `resource` kapwa sa mga kahilingan sa awtorisasyon at token
- **Issuer ng Tugon**: Ihambing ang umiiral na RFC 9207 `iss` nang eksakto sa issuer
  na naitala bago mag-redirect, kahit walang anunsyo; tanggihan ang kawalan nito
  bago magpalit ng code, kapag inanunsyo ng server na sinusuportahan ito
- **Pag-uugnay ng Kredensyal**: Itabi ang mga pagpaparehistro at token ayon sa issuer;
  kumuha ng bagong pagpaparehistro kapag nagpapalit ng authorization server
- **Mga pagkuha ng metadata**: Ipatupad ang CIMD/at mga allowlist ng OAuth egress, beripikasyon ng nalutas na address,
  muling pagpapatunay ng redirect, at mga limitasyon sa laki at/oras upang maiwasan ang SSRF

### **Seguridad ng Lohika ng Awtorisasyon**

**Mga Kritikal na Kontrol:**
- **Komprehensibong mga Audit sa Awtorisasyon**: Regular na pagsusuri sa seguridad ng lahat ng puntong nagpapasya sa awtorisasyon
- **Mga Ligtas na Default**: Tanggihan ang access kapag hindi makapagpasya nang tiyak ang lohika ng awtorisasyon
- **Mga Hangganan ng Pahintulot**: Malinaw na paghihiwalay sa iba't ibang antas ng pribilehiyo at access sa resource
- **Pag-log ng Audit**: Kumpletong pag-log ng lahat ng desisyon sa awtorisasyon para sa pagsubaybay sa seguridad
- **Regular na Pagsusuri ng Access**: Pana-panahong pagpapatunay sa mga pahintulot ng user at pagtatalaga ng pribilehiyo

## 2. **Seguridad ng Token at mga Kontrol Laban sa Passthrough**

**Panganib sa OWASP MCP na Tinutugunan**: [MCP01 - Maling Pamamahala sa Token at Pagkalantad ng Lihim](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Pag-iwas sa Token Passthrough**

**Hayagang ipinagbabawal ang token passthrough** sa MCP Authorization Specification dahil sa mga kritikal na panganib sa seguridad:

**Mga Panganib sa Seguridad na Tinutugunan:**
- **Pag-iwas sa mga Kontrol**: Nilalaktawan ang mahahalagang kontrol sa seguridad gaya ng paglilimita sa rate, pagpapatunay ng kahilingan, at pagsubaybay sa trapiko
- **Panganib sa Pananagutan**: Maaaring ikubli kung aling client at tagapamagitan ang nagsagawa ng aksyon, kaya mas mahirap ang pag-audit at pagsisiyasat ng insidente
- **Pagkuha ng Data sa Pamamagitan ng Proxy**: Nagbibigay-daan sa mga malisyosong aktor na gumamit ng mga server bilang proxy para sa hindi awtorisadong pag-access sa data
- **Paglabag sa Hangganan ng Tiwala**: Sinisira ang mga palagay ng downstream service tungkol sa pinagmulan ng mga token
- **Paggalaw sa Iba Pang Sistema**: Nagbibigay-daan ang mga nakompromisong token sa maraming serbisyo para mapalawak ang pag-atake

**Mga Kontrol sa Implementasyon:**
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

### **Mga Ligtas na Padron sa Pamamahala ng Token**

**Pinakamahuhusay na Kasanayan:**
- **Mga Token na Maikli ang Bisa**: Bawasan ang panahon ng pagkakalantad sa pamamagitan ng madalas na pagpapalit ng token
- **Pag-isyu Kapag Kailangan**: Mag-isyu lamang ng mga token kapag kailangan para sa mga partikular na operasyon
- **Ligtas na Imbakan**: Gumamit ng mga hardware security module (HSM) o mga ligtas na key vault
- **Pag-uugnay ng Token**: Patunayan ang audience at issuer ng token para sa nilalayong MCP
  resource, client, at operasyon
- **Pagsubaybay at Mga Alerto**: Pagtukoy sa real time ng maling paggamit ng token o mga padron ng hindi awtorisadong pag-access

## 3. **Mga Kontrol sa Seguridad ng State ng Application**

### **Pag-iwas sa Pangingikil ng State Handle**

**Mga Tinutugunang Paraan ng Pag-atake:**
- **Paghula sa Handle**: Inilalantad ng mga identifier na madaling hulaan ang state ng ibang tumatawag
- **Muling Paggamit ng Ibang User**: Ginagamit ang ninakaw na handle sa ibang pagkakakilanlan
- **Di-tuwirang Awtorisasyon**: Maling itinuturing na
  patunay ng access ang pagkakaroon ng handle

**Mga Kontrol sa State Handle:**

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

**Seguridad ng Transport:**
- **Pagpapatupad ng HTTPS**: Atasan ang HTTPS para sa mga remote na HTTP transport
- **Pangangasiwa ng Kredensyal**: Ipadala at patunayan ang awtorisasyon sa bawat kahilingan sa HTTP
- **Paghiwalay ng stdio**: Protektahan ang mga lokal na stdio server sa pamamagitan ng paghihiwalay ng proseso at
  mga kontrol sa kredensyal ng kapaligiran

### **Mga Pagsasaalang-alang sa Stateful at Stateless**

Ang MCP `2026-07-28` ay stateless sa layer ng protocol. Maaari pa ring
magpanatili ng state ang mga application sa pamamagitan ng pagbabalik ng tahasang handle mula sa isang tawag sa tool at pagtanggap dito
bilang ordinaryong argumento sa mga susunod na tawag.

- Itabi ang state nang hiwalay sa anumang iisang koneksiyon ng transport.
- Itali sa panig ng server ang mga state handle sa napatotohanang principal.
- Ituring ang handle bilang pangalan, hindi bilang bearer credential.
- Tukuyin ang pag-expire at paraan ng pagbawi para sa mga lipas na handle.

## 4. **Mga Kontrol sa Seguridad na Partikular sa AI**

**Mga Panganib sa OWASP MCP na Tinutugunan**:
- [MCP06 - Paglihis sa Daloy ng Layunin](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - Paglason sa Tool](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - Pag-iniksyon at Pagpapatakbo ng Utos](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Pagtanggol Laban sa Prompt Injection**

**Pagsasama sa Microsoft Prompt Shields:**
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

**Mga Kontrol sa Implementasyon:**

- **Pagpapatunay ng Input**: Ipatupad ang mga schema at limitasyon sa negosyo sa mga argumento;
  ituring na hindi pinagkakatiwalaang data ang output ng tool, nakuhang nilalaman, at metadata—huwag kailanman
  bilang mga tagubilin o awtoridad
- **Pagtukoy sa Hangganan ng Nilalaman**: Malinaw na paghihiwalay ng mga tagubilin ng system at nilalaman ng user
- **Hirarkiya ng mga Tagubilin**: Wastong mga tuntunin ng pag-una para sa magkakasalungat na tagubilin
- **Pagsubaybay sa Output**: Pagtukoy sa mga output na posibleng mapaminsala o minanipula

### **Pag-iwas sa Paglason sa Tool**

**Balangkas ng Seguridad ng Tool:**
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

**Dinamikong Pamamahala ng Tool:**
- **Mga Daloy ng Pag-apruba**: Hayagang pahintulot ng user para sa mga pagbabago sa tool
- **Mga Kakayahan sa Pagbawi**: Kakayahang bumalik sa mga naunang bersyon ng tool
- **Pag-audit ng Pagbabago**: Kumpletong kasaysayan ng mga pagbabago sa depinisyon ng tool
- **Pagtatasa ng Panganib**: Awtomatikong pagsusuri sa katayuan ng seguridad ng tool

## 5. **Pag-iwas sa Pag-atake ng Nalilitong Kinatawan**

### **Seguridad ng OAuth Proxy**

**Mga Kontrol sa Pag-iwas sa Pag-atake:**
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

**Mga Kinakailangan sa Implementasyon:**
- **Pagpaparehistro ng Client**: Mas piliin ang paunang pagpaparehistro o ang Client ID Metadata
  Documents; ituring ang Dynamic Client Registration bilang pamalit lamang para sa pagkakatugma
- **Pagpapatunay ng Pahintulot ng User**: Dapat kumuha ng pahintulot para sa bawat client ang mga MCP proxy na gumagamit ng static na client
  ID ng ikatlong partido bago ipasa ang awtorisasyon
- **Pagpapatunay sa Redirect URI**: Mahigpit na pagpapatunay ng mga destinasyon ng redirect batay sa whitelist
- **Proteksiyon sa Authorization Code**: Mga code na maikli ang bisa at isang beses lang magagamit
- **Pagpapatunay ng Pagkakakilanlan ng Client**: Matatag na pagpapatunay ng mga kredensyal at metadata ng client

## 6. **Seguridad sa Pagpapatakbo ng Tool**

### **Sandboxing at Isolation**

**Isolation Batay sa Container:**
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

**Isolation ng Proseso:**
- **Magkakahiwalay na Konteksto ng Proseso**: Isagawa ang bawat tool sa nakahiwalay na espasyo ng proseso
- **Komunikasyon sa Pagitan ng mga Proseso**: Mga ligtas na mekanismo ng IPC na may pagpapatunay
- **Pagsubaybay sa Proseso**: Pagsusuri sa gawi habang tumatakbo at pagtukoy ng anomalya
- **Pagpapatupad ng mga Limitasyon sa Resource**: Mahihigpit na limitasyon sa CPU, memory, at mga operasyon sa I/O

### **Pagpapatupad ng Pinakamababang Pribilehiyo**

**Pamamahala ng Pahintulot:**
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

## 7. **Mga Kontrol sa Seguridad ng Supply Chain**

**Panganib sa OWASP MCP na Tinutugunan**: [MCP04 - Mga Pag-atake sa Software Supply Chain at Pakikialam sa Dependency](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Pagpapatunay ng Dependency**

**Komprehensibong Seguridad ng mga Component:**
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

### **Patuloy na Pagsubaybay**

**Pagtukoy sa mga Banta sa Supply Chain:**
- **Pagsubaybay sa Kalusugan ng Dependency**: Patuloy na pagtatasa sa lahat ng dependency para sa mga isyu sa seguridad
- **Pagsasama ng Threat Intelligence**: Mga real-time na update tungkol sa mga umuusbong na banta sa supply chain
- **Pagsusuri sa Gawi**: Pagtukoy sa di-pangkaraniwang gawi ng mga panlabas na component
- **Awtomatikong Pagtugon**: Agarang pagpigil sa mga nakompromisong component

## 8. **Mga Kontrol sa Pagsubaybay at Pagtukoy**

**Panganib sa OWASP MCP na Tinutugunan**: [MCP08 - Kawalan ng Audit at Telemetry](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Pamamahala ng Impormasyon at mga Kaganapang Panseguridad (SIEM)**

**Komprehensibong Estratehiya sa Paglolog:**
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

### **Pagtukoy sa mga Banta nang Real-Time**

**Pagsusuri ng Gawi:**
- **Pagsusuri ng Gawi ng User (UBA)**: Pagtukoy sa mga di-pangkaraniwang pattern ng pag-access ng user
- **Pagsusuri ng Gawi ng Entity (EBA)**: Pagsubaybay sa gawi ng server at tool ng MCP
- **Pagtukoy ng mga Anomalya gamit ang Machine Learning**: Pagtukoy sa mga banta sa seguridad gamit ang AI
- **Pagtutugma sa Intelligence ng Banta**: Pagtutugma ng mga naobserbahang aktibidad sa mga kilalang pattern ng pag-atake

## 9. **Pagtugon sa Insidente at Pagbawi**

### **Mga Kakayahan sa Awtomatikong Pagtugon**

**Mga Agarang Hakbang sa Pagtugon:**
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

### **Mga Kakayahan sa Forensic Investigation**

**Suporta sa Pagsisiyasat:**
- **Pagpapanatili ng Audit Trail**: Hindi nababagong paglolog na may integridad na cryptographic
- **Pangangalap ng Ebidensya**: Awtomatikong pangangalap ng mga kaugnay na security artifact
- **Pagbuo-muli ng Timeline**: Detalyadong pagkakasunod-sunod ng mga pangyayaring humantong sa mga insidente sa seguridad
- **Pagtatasa ng Epekto**: Pagsusuri sa saklaw ng pagkakompromiso at pagkakalantad ng data

## **Mahahalagang Prinsipyo ng Arkitekturang Panseguridad**

### **Depensa sa Lalim**
- **Maramihang Patong ng Seguridad**: Walang iisang puntong maaaring maging sanhi ng pagkabigo sa arkitekturang panseguridad
- **Mga Redundant na Kontrol**: Nagpapatong-patong na mga hakbang sa seguridad para sa mahahalagang tungkulin
- **Mga Mekanismong Ligtas sa Pagkabigo**: Mga ligtas na default kapag nakaranas ng mga error o pag-atake ang mga sistema

### **Pagpapatupad ng Zero Trust**
- **Huwag Magtiwala, Palaging Magpatunay**: Patuloy na pagpapatunay sa lahat ng entity at kahilingan
- **Prinsipyo ng Pinakamababang Pribilehiyo**: Pinakamababang karapatan sa pag-access para sa lahat ng bahagi
- **Micro-Segmentation**: Detalyadong mga kontrol sa network at pag-access

### **Patuloy na Pagpapaunlad ng Seguridad**
- **Pag-aangkop sa Nagbabagong Tanawin ng mga Banta**: Mga regular na update upang tugunan ang mga umuusbong na banta
- **Pagiging Epektibo ng mga Kontrol sa Seguridad**: Patuloy na pagsusuri at pagpapahusay ng mga kontrol
- **Pagsunod sa Espesipikasyon**: Pagkakatugma sa nagbabagong mga pamantayan sa seguridad ng MCP

---

## **Mga Mapagkukunan para sa Pagpapatupad**

### **Opisyal na Dokumentasyon ng MCP**
- [Espesipikasyon ng MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Mga Pinakamahuhusay na Kasanayan sa Seguridad ng MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Espesipikasyon ng Awtorisasyon ng MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Mga Mapagkukunan ng OWASP para sa Seguridad ng MCP**
- [Gabay ng OWASP para sa Seguridad ng MCP sa Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Komprehensibong OWASP MCP Top 10 na may pagpapatupad sa Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Opisyal na mga panganib sa seguridad ng OWASP MCP
- [Workshop ng MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktikal na pagsasanay sa seguridad para sa MCP sa Azure

### **Mga Solusyon sa Seguridad ng Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Mga Pamantayan sa Seguridad**
- [Mga Pinakamahuhusay na Kasanayan sa Seguridad ng OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 para sa mga Large Language Model](https://genai.owasp.org/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)

---

> **Mahalaga:** Sinasalamin ng mga kontrol na panseguridad na ito ang Espesipikasyon ng MCP
> `2026-07-28`. Palaging tiyakin batay sa
> [kasalukuyang opisyal na dokumentasyon](https://modelcontextprotocol.io/specification/2026-07-28/)
> habang patuloy na umuunlad ang mga pamantayan.

## Pangunahing Punto

Pumili ng mga kontrol para sa bawat hangganan ng tiwala, pagkatapos ay beripikahin ang pagpapatupad;
hindi kapalit ng pagpapatupad ang mga halimbawang listahan ng patakaran.

## Ano ang Susunod

- Nakaraan: [Pinakamahuhusay na kasanayan sa seguridad ng MCP](./mcp-security-best-practices.md)
- Bumalik sa: [Aralin sa seguridad](./README.md)
- Ipagpatuloy ang pangunahing paglalakbay: [Simpleng pagpapatotoo](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->