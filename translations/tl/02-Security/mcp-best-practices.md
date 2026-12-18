# Mabilisang sanggunian sa seguridad ng MCP

Nakatuon ang araling ito sa [espesipikasyon ng MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Antas:** Sanggunian para sa intermediate. **Tinatayang oras:** 30 minuto, hindi kasama ang
pagse-set up.

**Mga Paunang Kinakailangan:** Kumpletuhin ang [aralin sa seguridad](./README.md) muna. Ang
token ay may **audience na** tumutukoy sa serbisyong nilayon para rito; ang **saklaw**
ay nagtatalaga ng isang pinapahintulutang operasyon. Tingnan ang [mga advanced na termino](./README.md#terms-for-the-advanced-references)
para sa OAuth at terminolohiya ng mga kahilingan.

## Mga layunin sa pagkatuto

Matapos basahin ang sangguniang ito, magagawa mong:

- Tukuyin ang mga pagsusuri sa authentication, authorization, at paghawak ng input para sa isang tool.
- Ipaliwanag kung bakit hindi nagbibigay ng pahintulot ang state handle o filter ng nilalaman.

## Paano gamitin ang sangguniang ito

Para sa paunang pagsusuri, pagtuunan ng pansin ang mga kinakailangang kontrol, pagpapatunay ng input,
awtentikasyon, at estado ng application. Opsyonal na mga ideya ang natitirang mga seksyon
para sa mas komplikadong deployment, hindi listahan ng mga produktong kailangan mong i-install.
Halimbawa, kung nagbabasa ng file ang isang tool, tiyaking may pahintulot ang tumatawag na basahin ang file na iyon
at nananatili sa loob ng pinahihintulutang direktoryo nito ang nalutas na path.

**Suriin:** Sapat ba ang isang file handle na hindi mahuhulaan para pahintulutan ang pagbasa?
Hindi. Tiyakin sa bawat kahilingan ang tumatawag at ang access nito sa partikular na file na iyon.
Gamitin ang [sanggunian ng mga kontrol](./mcp-security-controls.md) para sa mas masusing pagsusuri.

Ang komprehensibong gabay na ito ay naglalahad ng mahahalagang pinakamahusay na kasanayan sa seguridad para sa
pagpapatupad ng Model Context Protocol (MCP) systems batay sa
**MCP Specification 2026-07-28** at kasalukuyang mga pamantayan ng industriya. Ang mga
kasanayang ito ay tumutugon sa parehong tradisyonal na mga isyu sa seguridad at mga banta na tiyak sa AI
na natatangi sa mga deployment ng MCP.

Gamitin ang [MCP `2026-07-28` espesipikasyon](https://modelcontextprotocol.io/specification/2026-07-28/),
[mga kinakailangan sa awtorisasyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
at [opisyal na gabay sa seguridad](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
bilang pinagmumulan ng mga kinakailangan sa protocol.

## Kasalukuyang modelo ng kahilingan

Ipadala ang nakalaang bersyon ng protocol, pagkakakilanlan ng kliyente, at mga kakayahan sa
`_meta` sa bawat kahilingan. Nangangailangan din ang HTTP ng `MCP-Protocol-Version`,
`Mcp-Method`, at `Mcp-Name` para sa mga pinangalanang operasyon. Gamitin `server/discover`;
walang handshake o session ng protocol. I-validate ang Host at Origin bago
ipasa. Gamitin `resultType` at mga pribadong pahiwatig ng cache para sa data na nakadepende sa tumatawag.

Gamitin ang MRTR para sa karagdagang input, muling pahintulutan sa bawat muling pagsubok, at iugnay ang protektadong
`requestState` sa principal nito, operasyon, at pag-expire. Ituring ang output ng tool at
teksto ng resource bilang hindi pinagkakatiwalaang data. Gumamit ng mga tahasang argumento at mga handle na nakatali sa principal
mga handle, hindi koneksyon, para sa estado ng application. Tingnan ang
[kumpletong checklist ng modelo ng kahilingan](./README.md#secure-the-current-request-model)
at [halimbawa ng awtorisasyon](./samples/cimd-dcr-auth/README.md).

## Mahahalagang Kinakailangan sa Seguridad

### Mga Mandatoryong Kontrol sa Seguridad (MUST Requirements)

1. **Pagpapatunay ng Token**: mga MCP server **HINDI DAPAT** tumanggap ng anumang token na hindi hayagang inilabas para mismo sa MCP server
2. **Beripikasyon ng Awtorisasyon**: mga MCP server na nagpapatupad ng awtorisasyon **DAPAT** beripikahin ang LAHAT ng papasok na kahilingan
3. **Pahintulot ng User**: mga MCP proxy server na gumagamit ng mga static na third-party client ID **DAPAT** kumuha ng hayagang pahintulot para sa bawat MCP client bago ipasa ang daloy ng awtorisasyon
4. **Seguridad ng State Handle**: mga MCP server **HINDI DAPAT** ituring ang pagkakaroon ng isang
	application state handle bilang pagpapatotoo at **DAPAT** pahintulutan ang bawat
	kahilingang gumagamit nito

## Pangunahing Mga Kasanayan sa Seguridad

### 1. Pagpapatunay at Sanitasyon ng Input
- **Pagpapatunay ng Input**: Patunayan ang mga argumento ng tool ayon sa mga schema at panuntunan sa negosyo. Ituring na hindi pinagkakatiwalaan ang nakuhang content; hindi kayang pigilan ng pagpapatunay lamang ang lahat ng prompt injection.
- **Mahigpit na Pagpapatupad ng Schema ng Parameter**: Magpatupad ng mahigpit na pagpapatunay ng JSON schema para sa lahat ng parameter ng tool at input ng API
- **Pag-filter ng Content**: Gumamit ng mga tool sa pagtukoy gaya ng Microsoft Prompt Shields at Azure Content Safety kung naaangkop; hindi ginagarantiya ng pumasa na resulta na ligtas ang content
- **Paglilinis ng Output**: Patunayan at linisin ang lahat ng output ng modelo bago ipakita sa mga user o sa mga downstream system

### 2. Kahusayan sa Authentication at Authorization  
- **Mga Panlabas na Tagapagbigay ng Pagkakakilanlan**: Ipagkatiwala ang pagpapatunay ng pagkakakilanlan sa mga kinikilalang tagapagbigay ng pagkakakilanlan (Microsoft Entra ID, mga provider ng OAuth 2.1) sa halip na gumawa ng sarili mong sistema ng pagpapatunay ng pagkakakilanlan
- **Pagpaparehistro ng Kliyente**: Mas piliin ang Client ID Metadata Documents o paunang pagpaparehistro; gamitin lamang ang hindi na inirerekomendang Dynamic Client Registration para sa pagiging tugma
- **Pagdiskubre ng OAuth**: I-publish ang metadata ng resource ng RFC 9728 at isang
  `resource_metadata` hamon. Isama ang RFC 8707 `resource` sa parehong
  mga kahilingan para sa awtorisasyon at token
- **PKCE at pagpapatunay ng tugon**: Gamitin ang S256. Tiyakin ang RFC 9207 kung mayroon `iss`
  sa pamamagitan ng eksaktong paghahambing bago ang pagpapalitan ng token, kahit walang anunsyo;
  tanggihan ang kawalan nito `iss` kapag inanunsyo ang suporta
- **Mga kredensyal na nakatali sa issuer**: Itali ang mga pagpaparehistro at token sa issuer;
  magparehistro muli kapag nagpapalit ng mga authorization server
- **Pagkuha ng metadata**: Ilapat ang pagkakakilanlan ng CIMD/pagpapatunay ng redirect at SSRF
  mga kontrol para sa mga nalutas na address, redirect, pagbabago ng DNS, laki, at mga timeout
- **Mga Pahintulot na May Detalyadong Saklaw**: Magpatupad ng mga pahintulot na detalyado at partikular sa bawat tool, alinsunod sa prinsipyo ng pinakamababang pribilehiyo
- **Pamamahala sa Siklo ng Buhay ng Token**: Gumamit ng mga access token na panandalian ang bisa, na may ligtas na pagpapalit at wastong pagpapatunay ng audience
- **Multi-factor authentication**: Atasan ang paggamit ng MFA para sa pangangasiwang ginagawa ng tao; gumamit ng angkop na mga kredensyal na hindi nangangailangan ng interaksiyon para sa mga workload ng serbisyo

### 3. Mga Ligtas na Protocol ng Komunikasyon
- **Transport Layer Security**: Gumamit ng HTTPS na may wastong pagpapatunay ng sertipiko
	para sa remote HTTP MCP communications; gumamit ng process isolation at environment
	credentials para sa lokal na stdio servers
- **End-to-End Encryption**: Ipatupad ang karagdagang mga layer ng encryption para sa lubhang sensitibong data sa transit at nakaimbak
- **Pamamahala ng Sertipiko**: Panatilihin ang nararapat na pamamahala ng lifecycle ng sertipiko gamit ang automated renewal processes
- **Pagpapatupad ng Bersyon ng Protocol**: Gamitin ang MCP `2026-07-28`, isama ang kinakailangang
	version metadata sa bawat kahilingan, at tanggihan ang hindi sinusuportahang mga bersyon

### 4. Advanced Rate Limiting at Proteksyon ng Mga Resource
- **Multi-layer Rate Limiting**: Ipatupad ang rate limiting base sa user, credential,
  operasyon, tool, at resource upang maiwasan ang pang-aabuso
- **Adaptive Rate Limiting**: Gumamit ng machine learning-based rate limiting na umaangkop sa mga pattern ng paggamit at mga tagapagpahiwatig ng banta
- **Pamamahala ng Quota ng Resource**: Magtakda ng nararapat na mga limitasyon para sa mga computational resources, paggamit ng memorya, at oras ng pagpapatupad
- **Proteksyon laban sa DDoS**: Mag-deploy ng komprehensibong DDoS protection at traffic analysis systems

### 5. Komprehensibong Pag-log at Pagsubaybay
- **Structured Audit Logging**: Magpatupad ng detalyado, searchable na mga log para sa lahat ng operasyon ng MCP, pagpapatupad ng tool, at mga insidente sa seguridad
- **Real-time Security Monitoring**: Mag-deploy ng SIEM systems na may AI-powered anomaly detection para sa MCP workloads
- **Privacy-compliant Logging**: I-log ang mga insidente sa seguridad habang iginagalang ang mga kinakailangan sa privacy ng data at mga regulasyon
- **Pagsasama ng Incident Response**: Iugnay ang mga sistema ng pag-log sa mga automated incident response workflows

### 6. Pinahusay na Mga Kasanayan sa Ligtas na Imbakan
- **Hardware Security Modules**: Gamitin ang HSM-backed key storage (Azure Key Vault, AWS CloudHSM) para sa mga kritikal na cryptographic operation
- **Pamamahala ng Encryption Key**: Ipatupad ang wastong key rotation, segregation, at access controls para sa encryption keys
- **Pamamahala ng Mga Lihim**: Itago ang lahat ng API keys, token, at credential sa mga dedikadong secret management systems
- **Pag-uuri ng Data**: Uriin ang data base sa mga antas ng sensibilidad at maglagay ng angkop na mga panukala para sa proteksyon

### 7. Advanced Token Management
- **Pag-iwas sa Token Passthrough**: Tahasang ipagbawal ang mga pattern ng token passthrough na nilalabag ang mga kontrol sa seguridad
- **Verification ng Audience**: Laging patunayan na ang mga audience claims ng token ay tumutugma sa tamang pagkakakilanlan ng MCP server
- **Authorization batay sa Claims**: Ipatupad ang pinong granular na authorization batay sa token claims at mga attribute ng user
- **Token Binding**: Patunayan na ang mga token ay nakatuon sa tamang resource ng MCP at
	mag-bind ng application state handles server-side sa authenticated principal

### 8. Ligtas na Application State

- **Cryptographic State Handles**: Gumawa ng opaque, non-deterministic handles
	para sa state na sumasaklaw sa mga kahilingan
- **Binding na Tiyak sa User**: I-bind ang bawat handle server-side sa authenticated
	principal; huwag pagkatiwalaan ang user ID na ibinigay ng client
- **Mga Kontrol sa Lifecycle**: Palawigin at bawiin ang mga handle, at tukuyin kung paano
	makakabawi ang mga tumatawag mula sa stale state
- **Authorization kada Kahilingan**: Muling suriin ang authorization kapag mayroong
	handle na ipinakita; ang handle ay isang pangalan, hindi kredensyal

### 9. Mga Kontrol sa Seguridad na Tiyak sa AI
- **Depensa laban sa Prompt Injection**: Mag-deploy ng Microsoft Prompt Shields na may spotlighting, delimiters, at datamarking techniques
- **Pag-iwas sa Tool Poisoning**: Patunayan ang metadata ng tool, subaybayan ang mga dynamic na pagbabago, at suriin ang integridad ng tool
- **Pagpapatunay ng Output ng Modelo**: Suriin ang mga output ng modelo para sa posibleng pagtagas ng data, mapanganib na nilalaman, o paglabag sa mga polisiya sa seguridad
- **Proteksyon ng Context Window**: Ipatupad ang mga kontrol upang maiwasan ang context window poisoning at mga atake sa manipulasyon

### 10. Seguridad sa Pagpapatupad ng Tool
- **Pag-i-sandbox ng Pagpapatupad**: Patakbuhin ang mga tool sa mga nakahiwalay at nasa container na kapaligiran na may mga limitasyon sa resource
- **Jail ng Filesystem**: I-canonicalize ang mga path at resolbahin ang mga symlink bago ipatupad
  ang pinapayagang direktoryo; hindi pahintulot ang parameter ng path o resource URI
- **Paghihiwalay ng Pribilehiyo**: Patakbuhin ang mga tool gamit ang pinakamababang kinakailangang pribilehiyo at magkakahiwalay na service account
- **Paghihiwalay ng Network**: Magpatupad ng segmentasyon ng network para sa mga kapaligirang ginagamit sa pagpapatakbo ng tool
- **Pagsubaybay sa Pagpapatupad**: Subaybayan ang pagpapatakbo ng tool para sa maanomalyang gawi, paggamit ng resource, at mga paglabag sa seguridad

### 11. Patuloy na Pagpapatunay ng Seguridad
- **Automated Security Testing**: Isama ang pagsusuri ng seguridad sa CI/CD pipelines gamit ang mga tool tulad ng GitHub Advanced Security
- **Pamamahala sa Mga Kahinaan**: Regular na i-scan ang lahat ng dependencies, kasama ang AI models at panlabas na serbisyo
- **Penetration Testing**: Isagawa ang regular na pagsuri sa seguridad na nakatuon sa mga implementasyon ng MCP
- **Mga Review ng Code sa Seguridad**: Ipatupad ang mandatoryong pagsusuri ng seguridad para sa lahat ng MCP-na kaugnay na pagbabago sa code

### 12. Seguridad sa Supply Chain para sa AI
- **Pagpapatotoo ng Komponent**: Patunayan ang pinanggalingan, integridad, at seguridad ng lahat ng mga komponent ng AI (models, embeddings, APIs)
- **Pamamahala ng Dependency**: Panatilihin ang kasalukuyang imbentaryo ng lahat ng software at AI dependencies na may pagsubaybay sa kahinaan
- **Mga Kagalang-galang na Repository**: Gumamit ng beripikado, pinagkakatiwalaang mga pinagmumulan para sa lahat ng AI models, libraries, at tools
- **Pagsubaybay sa Supply Chain**: Patuloy na subaybayan ang mga kompromiso sa mga AI service providers at model repositories

## Mga Advanced na Pattern sa Seguridad

### Mga tala mula sa nakaraan

[Hindi na inirerekomenda ang Roots, Sampling, Logging, at DCR, ngunit hindi inalis](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Mas mainam na gumamit ng mga tahasang argumento, direktang API ng provider ng LLM, stderr/OpenTelemetry,
at CIMD o paunang pagpaparehistro. Gumagamit ang pinanatiling pag-log ng protocol ng bawat kahilingan
`_meta["io.modelcontextprotocol/logLevel"]`, hindi `logging/setLevel`.

### Zero Trust Architecture para sa MCP
- **Huwag Magsalig, Laging Suriin**: Ipatupad ang patuloy na beripikasyon para sa lahat ng kalahok sa MCP
- **Micro-segmentation**: Ihiwalay ang mga komponent ng MCP gamit ang granular na kontrol sa network at pagkakakilanlan
- **Conditional Access**: Ipatupad ang mga access control na nakabase sa panganib na umaangkop sa konteksto at kilos
- **Patuloy na Pagtatasa ng Panganib**: Dinamikong suriin ang kalagayan sa seguridad batay sa mga kasalukuyang tagapagpahiwatig ng banta

### Pagpapatupad ng AI na Nangangalaga sa Privacy
- **Pag-minimize ng Data**: I-expose lamang ang pinakamababang kailangan na data para sa bawat operasyon ng MCP
- **Differential Privacy**: Ipatupad ang mga teknik na nangangalaga sa privacy para sa pagproseso ng sensitibong data
- **Homomorphic Encryption**: Gumamit ng advanced na encryption technique para sa ligtas na computation sa naka-encrypt na data
- **Pagsasanay na Federated**: Ipatupad ang mga distributed learning approach na nagpapangalaga sa lokalidad at privacy ng data

### Incident Response para sa mga AI System
- **Mga Proseso ng AI-Specific Incident**: Bumuo ng mga procedure sa incident response na nakaangkop sa AI at MCP-specific na mga banta
- **Automated Response**: Ipatupad ang automated containment at remediation para sa mga karaniwang insidente sa seguridad ng AI  
- **Kakayahan sa Forensics**: Panatilihin ang forensic readiness para sa mga kompromiso sa AI system at paglabag sa data
- **Mga Proseso sa Pagbangon**: Magtatag ng mga pamamaraan para makabawi mula sa AI model poisoning, prompt injection attacks, at kompromiso sa serbisyo

## Mga Mapagkukunan at Pamantayan sa Pagpapatupad

### 🏔️ Hands-On Security Training
- **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** - Komprehensibong hands-on na workshop para sa pag-secure ng MCP servers sa Azure
- **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** - Reference architecture at gabay sa pagpapatupad ng OWASP MCP Top 10

### Opisyal na Dokumentasyon ng MCP
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Kasalukuyang spesipikasyon ng protocol ng MCP
- [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Opisyal na gabay sa seguridad
- [MCP Authorization Specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - Mga pattern sa HTTP authorization
- [MCP Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Mga kinakailangan sa transportasyon

### Mga Solusyon sa Seguridad ng Microsoft
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Advanced na proteksyon laban sa prompt injection
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Komprehensibong pag-filter ng nilalaman ng AI
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Enterprise identity at access management
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Ligtas na pamamahala ng mga lihim at credential
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Pagsusuri sa seguridad ng supply chain at code

### Mga Pamantayan at Framework sa Seguridad
- [OAuth 2.1 Security Best Practices](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Kasalukuyang gabay sa seguridad ng OAuth
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Mga panganib sa seguridad ng web application
- [OWASP Top 10 for LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) - Mga panganib sa seguridad na tiyak sa AI
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) - Komprehensibong pamamahala ng panganib sa AI
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Mga sistema ng pamamahala ng impormasyon sa seguridad

### Mga Gabay sa Pagpapatupad at Tutorial
- [Azure API Management bilang MCP Auth Gateway](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Mga pattern ng pagpapatotoo para sa enterprise
- [Microsoft Entra ID kasama ng mga MCP Server](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integrasyon ng provider ng pagkakakilanlan
- [Pagpapatupad ng Ligtas na Pag-iimbak ng Token](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Mga pinakamahusay na kasanayan sa pamamahala ng token
- [Kumpidensiyal na AI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Protektahan ang data at mga modelo habang ginagamit ang mga ito sa pamamagitan ng kumpidensiyal na computing

### Mga Advanced na Mapagkukunan sa Seguridad
- [Microsoft Security Development Lifecycle](https://www.microsoft.com/sdl) - Mga kasanayan sa ligtas na pagbuo
- [Gabay sa AI Red Team](https://learn.microsoft.com/security/ai-red-team/) - Pagsubok sa seguridad na partikular sa AI
- [Pagmomodelo ng mga Banta para sa mga AI System](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Pamamaraan sa pagmomodelo ng mga banta sa AI
- [Privacy Engineering para sa AI](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Mga teknik sa AI na nangangalaga sa privacy

### Pagsunod at Pamamahala
- [Pagsunod ng AI sa GDPR](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Pagsunod sa mga kinakailangan sa privacy sa mga AI system
- [Balangkas ng Pamamahala sa AI](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Responsableng pagpapatupad ng AI
- [SOC 2 para sa mga Serbisyo ng AI](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Mga kontrol sa seguridad para sa mga tagapagbigay ng serbisyo ng AI
- [Pagsunod ng AI sa HIPAA](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Mga kinakailangan sa pagsunod para sa AI sa pangangalagang pangkalusugan

### DevSecOps at Automation
- [Pipeline ng DevSecOps para sa AI](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Mga pipeline ng ligtas na pagbuo ng AI
- [Automatikong Pagsubok sa Seguridad](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Tuloy-tuloy na pagpapatunay sa seguridad
- [Seguridad ng Infrastructure as Code](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Ligtas na pag-deploy ng imprastraktura
- [Seguridad ng Container para sa AI](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Seguridad sa pag-containerize ng mga workload ng AI

### Pagsubaybay at Incident Response  
- [Azure Monitor para sa mga AI workload](https://learn.microsoft.com/azure/azure-monitor/overview) - Mga komprehensibong solusyon sa pagsubaybay
- [Pagtugon sa mga Insidente sa Seguridad ng AI](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Mga pamamaraan sa pagtugon sa mga insidenteng partikular sa AI
- [SIEM para sa mga AI system](https://learn.microsoft.com/azure/sentinel/overview) - Pamamahala sa impormasyon at mga kaganapan sa seguridad
- [Intelihensiya sa mga banta ng Microsoft Sentinel](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Isama ang mga feed ng intelihensiya sa mga banta sa pagsubaybay sa seguridad

## 🔄 Patuloy na Pagpapabuti

### Manatiling Napapanahon sa mga Nagbabagong Pamantayan
- **Mga Update sa Specification ng MCP**: Subaybayan ang mga opisyal na pagbabago sa specification ng MCP at mga security advisories
- **Threat Intelligence**: Mag-subscribe sa mga AI security threat feeds at mga database ng kahinaan  
- **Pakikilahok sa Komunidad**: Lumahok sa mga talakayan at working groups ng MCP security community
- **Regular na Pagsusuri**: Magsagawa ng quarterly security posture assessments at i-update ang mga gawi nang naaayon

### Pag-aambag sa Seguridad ng MCP
- **Pananaliksik sa Seguridad**: Mag-ambag sa pananaliksik ng MCP security at mga programa sa pagdedeklara ng kahinaan
- **Pagbabahagi ng Pinakamahusay na Gawi**: Ibahagi ang mga implementasyon ng seguridad at mga natutunan sa komunidad
- **Pagpapaunlad ng Pamantayan**: Lumahok sa pagpapaunlad ng specification ng MCP at paggawa ng mga security standard
- **Pag-develop ng Mga Kasangkapan**: Bumuo at magbahagi ng mga security tools at mga library para sa MCP ecosystem

---

*Ang dokumentong ito ay sumasalamin sa mga pinakamahusay na gawi sa seguridad ng MCP mula Setyembre 9, 2026,
batay sa MCP Specification `2026-07-28`. Ang mga gawi sa seguridad ay dapat regular na
suriin habang nagbabago ang protocol at tanawin ng mga banta.*

## Pangunahing Punto

Pahintulutan nang hiwalay ang bawat operasyon, ituring na hindi mapagkakatiwalaan ang panlabas na nilalaman,
at protektahan ang estado nang hindi umaasa sa paghawak ng isang handle.

## Ano ang Susunod

- Nakaraan: [Aralin sa seguridad](./README.md)
- Opsyonal na susunod: [Pinakamahuhusay na Kasanayan sa Seguridad ng MCP](./mcp-security-best-practices.md)
- Bumalik sa: [Pangkalahatang-ideya ng Modyul sa Seguridad](./README.md)
- Ipagpatuloy ang pangunahing landas ng pag-aaral: [Simpleng pagpapatotoo](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->