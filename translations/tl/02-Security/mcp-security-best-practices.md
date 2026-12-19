# Mga pinakamahuhusay na kasanayan sa seguridad ng MCP

Nakatuon ang araling ito sa [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Antas:** Sanggunian para sa katamtaman hanggang advanced na antas. **Tinatayang oras:** 30 minuto,
hindi kasama ang pag-set up.

**Mga kinakailangan:** Tapusin muna ang [aralin sa seguridad](./README.md) . Ang
**JWT** ay isang format ng token na naglalaman ng mga claim; tinutukoy ng audience nito ang nilalayong
serbisyo at ng scope nito ang mga pinapayagang operasyon. Ipinapaliwanag ng
[mga advanced na termino](./README.md#terms-for-the-advanced-references) ang MRTR,
PKCE, at pagpaparehistro ng client.

## Mga layunin sa pagkatuto

Pagkatapos basahin ang sangguniang ito, magagawa mong:

- Pag-ibahin ang pagpapatunay ng token, pagmamay-ari ng state, at mga pagsusuri sa nilalaman ng tool.
- Piliin kung aling mga seksyon ng checklist sa seguridad ang naaangkop sa pagsusuri ng server.

## Pumili ng paraan ng pagsusuri

Magsimula sa seguridad ng token, mga state handle, mga banta na partikular sa AI, at mga pahintulot
(mga seksyon 1–4). Saklaw ng mga seksyon 5–12 ang mga opsyonal na kasanayan sa pagpapatakbo
at enterprise. Para sa bawat kontrol, tukuyin ang component na nagpapatupad nito at ang
ebidensiyang susuriin mo; hindi sapat ang checklist lamang upang maprotektahan ang server.

**Pagsusuri:** Kung magpakita ang isang caller ng wastong token para sa ibang server, dapat ba
itong tanggapin ng server na ito? Hindi. Dapat na inisyu ang token para sa server na ito at matugunan ang mga
kinakailangan nito sa awtorisasyon, kabilang ang anumang kinakailangang scope.

> **Mahalaga:** Sinasalamin ng dokumentong ito ang
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> at ang opisyal na
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Sundin ang [spesipikasyon ng awtorisasyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
at ang [kasalukuyang checklist para sa request model](./README.md#secure-the-current-request-model).
Gamitin ang [maaaring patakbuhing halimbawa ng awtorisasyon](./samples/cimd-dcr-auth/README.md) upang
magsanay sa pagpapatunay ng JWT sa bawat request at mga scope na partikular sa operasyon.

## Kasalukuyang mga hangganan ng protocol

Ang MCP `2026-07-28` ay walang state: walang `initialize`, mga header ng session ng protocol, o
hiwalay na GET stream. Tuklasin ang mga kakayahan gamit ang `server/discover` at ipadala
ang mga nakalaang field na `_meta` sa bawat request. Sa HTTP, itugma ang bersyon,
method, at pinangalanang operasyon sa `MCP-Protocol-Version`, `Mcp-Method`, at
`Mcp-Name`. Patunayan ang `Host` at ang anumang ibinigay na `Origin`.

Ang mga resulta ay may `resultType`; panatilihing pribado ang mga cache hint na nakadepende sa caller at
muling pahintulutan ang mga pagbasa mula sa cache. Gumagamit ang karagdagang input ng MRTR, hindi ng mga hiwalay na
request na sinisimulan ng server. Itali ang mga integrity-protected na `requestState` sa
caller, orihinal na operasyon, at oras ng pag-expire; muling pahintulutan ang mga retry at ipatupad
ang paggamit nang isang beses lamang kapag kinakailangan.

## 🏔️ Praktikal na Pagsasanay sa Seguridad

Para sa praktikal na karanasan sa pagpapatupad, inirerekomenda namin ang **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** - isang komprehensibong may gabay na paglalakbay sa pagprotekta sa mga MCP server sa Azure. Sinasaklaw ng workshop ang lahat ng panganib sa OWASP MCP Top 10 gamit ang pamamaraang "may kahinaan → pagsasamantala → pag-aayos → pagpapatunay".

Ang lahat ng kasanayan sa dokumentong ito ay naaayon sa **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** para sa gabay sa pagpapatupad na partikular sa Azure.

## Mahahalagang Kasanayan sa Seguridad para sa mga Implementasyon ng MCP

Nagdudulot ang Model Context Protocol ng mga natatanging hamon sa seguridad na lampas
sa tradisyonal na seguridad ng software. Tinutugunan ng mga kasanayang ito ang mga pangunahing
kinakailangan at banta na partikular sa MCP, kabilang ang prompt injection, tool
poisoning, pag-agaw ng state handle, mga problemang confused deputy, at mga kahinaan sa token
passthrough.

### **MGA SAPILITANG Kinakailangan sa Seguridad** 

**Mga Kritikal na Kinakailangan mula sa MCP Specification:**

> **HINDI DAPAT**: Ang mga MCP server ay **HINDI DAPAT** tumanggap ng anumang token na hindi tahasang inisyu para sa MCP server
> 
> **DAPAT**: Ang mga MCP server na nagpapatupad ng awtorisasyon ay **DAPAT** magpatunay ng LAHAT ng papasok na request
>  
> **HINDI DAPAT**: Ang mga MCP server ay **HINDI DAPAT** ituring na pagpapatunay ng pagkakakilanlan ang pagkakaroon ng state handle
>
> **DAPAT**: Ang mga MCP proxy server na gumagamit ng static na third-party client ID ay **DAPAT**
> kumuha ng pahintulot para sa bawat MCP client bago ipasa ang awtorisasyon

---

## 1. **Seguridad ng Token at Pagpapatunay ng Pagkakakilanlan**

**Mga Kontrol sa Pagpapatunay ng Pagkakakilanlan at Awtorisasyon:**
   - **Masusing Pagsusuri ng Awtorisasyon**: Magsagawa ng komprehensibong audit sa lohika ng awtorisasyon ng MCP server upang matiyak na ang mga nilalayong user at client lamang ang makaka-access ng mga resource
   - **Integrasyon sa Panlabas na Identity Provider**: Gumamit ng mga subok na identity provider gaya ng Microsoft Entra ID sa halip na magpatupad ng custom na pagpapatunay ng pagkakakilanlan
   - **Pagpapatunay ng Audience ng Token**: Palaging patunayang tahasang inisyu ang mga token para sa iyong MCP server - huwag kailanman tumanggap ng mga upstream token
   - **Wastong Lifecycle ng Token**: Magpatupad ng ligtas na pagpapalit ng token at mga patakaran sa pag-expire, at pigilan ang mga pag-atakeng token replay
   - **Pagtuklas ng resource**: Maglathala ng RFC 9728 metadata at isang `resource_metadata`
     challenge; isama ang RFC 8707 `resource` sa mga request para sa awtorisasyon at token
   - **Pagtali sa issuer**: I-store ang mga registration at token gamit ang issuer bilang susi at
     muling magparehistro sa bagong napiling authorization server

**Protektadong Pag-iimbak ng Token:**
   - Gumamit ng Azure Key Vault o katulad na ligtas na imbakan ng credential para sa lahat ng sikreto
   - Magpatupad ng encryption para sa mga token na nakaimbak at habang ipinapadala
   - Regular na palitan ang mga credential at subaybayan ang hindi awtorisadong access

## 2. **Seguridad ng State Handle at Transport**

**Mga Kasanayan sa Ligtas na Application State:**

- **Mga Opaque na State Handle**: Gumamit ng ligtas at hindi deterministikong mga handle para sa
   application state na nagpapatuloy sa maraming request
- **Pagtaling Partikular sa User**: Itali ang mga handle sa panig ng server sa napatunayang
   principal at tanggihan ang muling paggamit ng ibang user
- **Pamamahala ng Lifecycle**: I-expire at bawiin ang mga handle upang limitahan ang mga panahon
   ng pagkakalantad sa kahinaan
- **Awtorisasyon sa Bawat Request**: Huwag kailanman ituring na pagpapatunay ng pagkakakilanlan ang state handle;
   pahintulutan ang bawat request na nagpapakita nito

**Seguridad ng Transport Layer:**

- Atasan ang paggamit ng HTTPS para sa mga remote HTTP transport sa production
- Gumamit ng process isolation at mga credential ng environment para sa mga lokal na stdio server
- I-configure ang modernong TLS na may wastong pagpapalit at pagpapatunay ng certificate

## 3. **Proteksiyon Laban sa mga Bantang Partikular sa AI** 🤖

**Depensa Laban sa Prompt Injection:**
   - **Microsoft Prompt Shields**: I-deploy ang AI Prompt Shields para sa advanced na pagtukoy at pagsala ng mga malisyosong tagubilin
   - **Pagpapatunay ng input**: Patunayan ang mga argument at ipatupad ang awtorisasyon; hindi napipigilan ng pagpapatunay ng input lamang ang bawat prompt injection o confused deputy na pag-atake
   - **Mga hangganan ng nilalaman**: Ituring ang output ng tool, teksto ng resource, at metadata bilang
     hindi pinagkakatiwalaang data. Ang mga delimiter at classifier ay hindi mga kontrol sa awtorisasyon

**Pag-iwas sa Tool Poisoning:**
   - **Pagpapatunay ng Metadata ng Tool**: Magpatupad ng mga pagsusuri sa integridad ng mga depinisyon ng tool at subaybayan ang mga hindi inaasahang pagbabago
   - **Dinamikong Pagsubaybay sa Tool**: Subaybayan ang asal sa runtime at mag-set up ng mga alerto para sa mga hindi inaasahang pattern ng pagpapatakbo
   - **Mga Workflow ng Pag-apruba**: Mangailangan ng tahasang pag-apruba ng user para sa mga pagbabago sa tool at mga kakayahan nito

## 4. **Kontrol sa Access at mga Pahintulot**

**Prinsipyo ng Pinakamababang Pribilehiyo:**
   - Ibigay lamang sa mga MCP server ang pinakamababang pahintulot na kailangan para sa nilalayong paggana
   - Magpatupad ng role-based access control (RBAC) na may detalyadong mga pahintulot
   - Regular na suriin ang mga pahintulot at patuloy na subaybayan ang pagtaas ng pribilehiyo

**Mga Kontrol sa Pahintulot sa Runtime:**
   - Maglapat ng mga limitasyon sa resource upang maiwasan ang mga pag-atakeng umuubos ng resource
   - Gumamit ng container isolation para sa mga environment kung saan pinapatakbo ang tool  
   - Ikulong sa jail ang access sa filesystem pagkatapos ng canonicalization at paglutas ng symlink;
     ang mga tahasang path argument at resource URI ay hindi nagbibigay ng pahintulot
   - Magpatupad ng just-in-time na access para sa mga administratibong function

## 5. **Kaligtasan ng Nilalaman at Pagsubaybay**

**Pagpapatupad ng Kaligtasan ng Nilalaman:**
   - **Integrasyon sa Azure Content Safety**: Gamitin ang Azure Content Safety upang matukoy ang mapaminsalang nilalaman, mga pagtatangkang mag-jailbreak, at mga paglabag sa patakaran
   - **Pagsusuri ng Asal**: Magpatupad ng pagsubaybay sa asal sa runtime upang matukoy ang mga anomalya sa pagpapatakbo ng MCP server at tool
   - **Komprehensibong Pag-log**: I-log ang lahat ng pagtatangka sa pagpapatunay ng pagkakakilanlan, pagtawag sa tool, at pangyayari sa seguridad sa ligtas na imbakan na hindi maaaring pakialaman

**Patuloy na Pagsubaybay:**
   - Real-time na mga alerto para sa mga kahina-hinalang pattern at pagtatangka sa hindi awtorisadong access  
   - Integrasyon sa mga SIEM system para sa sentralisadong pamamahala ng mga pangyayari sa seguridad
   - Regular na mga audit sa seguridad at penetration testing ng mga implementasyon ng MCP

## 6. **Seguridad ng Supply Chain**

**Pagpapatunay ng Component:**
   - **Pag-scan ng Dependency**: Gumamit ng automated na pag-scan ng kahinaan para sa lahat ng dependency ng software at component ng AI
   - **Pagpapatunay ng Pinagmulan**: Patunayan ang pinagmulan, paglilisensya, at integridad ng mga model, pinagmumulan ng data, at panlabas na serbisyo
   - **Mga Nilagdaang Package**: Gumamit ng mga package na nilagdaan gamit ang cryptography at patunayan ang mga lagda bago i-deploy

**Ligtas na Development Pipeline:**
   - **GitHub Advanced Security**: Magpatupad ng pag-scan ng mga sikreto, pagsusuri ng dependency, at static analysis ng CodeQL
   - **CI/Seguridad ng CD**: Isama ang pagpapatunay ng seguridad sa buong automated deployment pipeline
   - **Integridad ng Artifact**: Magpatupad ng cryptographic verification para sa mga na-deploy na artifact at configuration

## 7. **Seguridad ng OAuth at Pag-iwas sa Confused Deputy**

**Implementasyon ng OAuth 2.1:**

- **PKCE**: Gamitin ang authorization code flow na may **S256**
- **Pagpaparehistro ng client**: Mas piliin ang Client ID Metadata Documents o
  paunang pagpaparehistro; gamitin lamang ang hindi na inirerekomendang Dynamic Client Registration bilang
  alternatibo para sa compatibility
- **Tahasang pahintulot**: Ang mga MCP proxy na gumagamit ng static na third-party client ID ay dapat
  kumuha ng pahintulot para sa bawat MCP client bago ipasa ang awtorisasyon
- **Pagpapatunay ng redirect URI**: Mangailangan ng eksaktong pagsusuri sa redirect URI at client ID
- **Issuer ng response**: Eksaktong ihambing ang ibinigay na RFC 9207 `iss` sa
  napatunayang issuer na naitala bago mag-redirect, kahit hindi ito naipahayag.
  Tanggihan ang nawawalang `iss` kapag naipahayag ang suporta, bago ang pagpapalitan ng code
- **CIMD at SSRF sa discovery**: Patunayan ang pagkakakilanlan ng metadata at mga redirect URI.
  Limitahan ang egress, mga naresolbang IP, redirect, pagbabago sa DNS, laki ng response, at
  mga timeout; huwag ipagpalagay na ligtas kunin ang isang HTTPS URL

### Mga tala tungkol sa legacy

[Hindi na inirerekomenda ang Roots, Sampling, Logging, at DCR](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
ngunit hindi inalis sa rebisyong ito. Mas piliin ang mga tahasang path argument na may jail,
mga direktang provider API, stderr/OpenTelemetry, at CIMD o paunang pagpaparehistro.
Kung pananatilihin ang protocol logging, itakda ang `io.modelcontextprotocol/logLevel` sa
bawat request na `_meta`; huwag gumamit ng permanenteng setting ng antas ng logging.

**Seguridad ng Proxy:**

- Pigilan ang pag-bypass ng awtorisasyon sa pamamagitan ng pagsasamantala sa static na client ID
- Magpatupad ng wastong mga workflow ng pahintulot para sa access sa third-party API
- Subaybayan ang pagnanakaw ng authorization code at hindi awtorisadong access sa API

## 8. **Pagtugon at Pagbawi sa Insidente**

**Mga Kakayahan sa Mabilis na Pagtugon:**
   - **Automated na Pagtugon**: Magpatupad ng mga automated system para sa pagpapalit ng credential at pagpigil sa pagkalat ng banta
   - **Mga Pamamaraan sa Rollback**: Kakayahang mabilis na bumalik sa mga configuration at component na alam na maayos
   - **Mga Kakayahan sa Forensics**: Mga detalyadong audit trail at log para sa pagsisiyasat ng insidente

**Komunikasyon at Koordinasyon:**
   - Malinaw na mga pamamaraan ng escalation para sa mga insidente sa seguridad
   - Integrasyon sa mga incident response team ng organisasyon
   - Regular na mga simulation ng insidente sa seguridad at tabletop exercise

## 9. **Pagsunod at Pamamahala**

**Pagsunod sa Regulasyon:**
   - Tiyaking natutugunan ng mga implementasyon ng MCP ang mga kinakailangang partikular sa industriya (GDPR, HIPAA, SOC 2)
   - Magpatupad ng klasipikasyon ng data at mga kontrol sa privacy para sa pagproseso ng data ng AI
   - Panatilihin ang komprehensibong dokumentasyon para sa audit ng pagsunod

**Pamamahala ng Pagbabago:**
   - Pormal na mga proseso ng pagsusuri sa seguridad para sa lahat ng pagbabago sa MCP system
   - Version control at mga workflow ng pag-apruba para sa mga pagbabago sa configuration
   - Regular na mga pagtatasa sa pagsunod at pagsusuri ng mga kakulangan

## 10. **Mga Advanced na Kontrol sa Seguridad**

**Zero Trust Architecture:**
   - **Huwag Kailanman Magtiwala, Palaging Magpatunay**: Patuloy na pagpapatunay ng mga user, device, at koneksiyon
   - **Micro-segmentation**: Detalyadong mga kontrol sa network na naghihiwalay sa bawat component ng MCP
   - **Conditional Access**: Mga kontrol sa access na batay sa panganib at umaangkop sa kasalukuyang konteksto at asal

**Proteksiyon sa Application sa Runtime:**
   - **Runtime Application Self-Protection (RASP)**: Mag-deploy ng mga teknik ng RASP para sa real-time na pagtukoy ng banta
   - **Pagsubaybay sa Performance ng Application**: Subaybayan ang mga anomalya sa performance na maaaring magpahiwatig ng mga pag-atake
   - **Mga Dinamikong Patakaran sa Seguridad**: Magpatupad ng mga patakaran sa seguridad na umaangkop batay sa kasalukuyang kalagayan ng mga banta

## 11. **Integrasyon sa Microsoft Security Ecosystem**

**Komprehensibong Seguridad ng Microsoft:**
   - **Microsoft Defender for Cloud**: Pamamahala ng cloud security posture para sa mga MCP workload
   - **Azure Sentinel**: Mga cloud-native na kakayahan ng SIEM at SOAR para sa advanced na pagtukoy ng banta
   - **Microsoft Purview**: Pamamahala ng data at pagsunod para sa mga AI workflow at pinagmumulan ng data

**Pamamahala ng Pagkakakilanlan at Access:**
   - **Microsoft Entra ID**: Enterprise na pamamahala ng pagkakakilanlan na may mga patakaran sa conditional access
   - **Privileged Identity Management (PIM)**: Just-in-time na access at mga workflow ng pag-apruba para sa mga administratibong function
   - **Proteksiyon sa Pagkakakilanlan**: Conditional access na batay sa panganib at automated na pagtugon sa banta

## 12. **Patuloy na Pag-unlad ng Seguridad**

**Panatiling Napapanahon:**
   - **Pagsubaybay sa Spesipikasyon**: Regular na pagsusuri ng mga update sa MCP specification at pagbabago sa gabay sa seguridad
   - **Threat Intelligence**: Integrasyon ng mga threat feed na partikular sa AI at mga indicator of compromise
   - **Pakikilahok sa Komunidad ng Seguridad**: Aktibong pakikilahok sa komunidad ng seguridad ng MCP at mga programa sa pagsisiwalat ng kahinaan

**Adaptive na Seguridad:**
   - **Seguridad ng Machine Learning**: Gumamit ng pagtukoy ng anomalya na batay sa ML upang matukoy ang mga bagong pattern ng pag-atake
   - **Predictive Security Analytics**: Magpatupad ng mga predictive model para sa maagap na pagtukoy ng banta
   - **Automation sa Seguridad**: Automated na mga update sa patakaran sa seguridad batay sa threat intelligence at mga pagbabago sa spesipikasyon

---

## **Mahahalagang Sanggunian sa Seguridad**

### **Opisyal na Dokumentasyon ng MCP**
- [MCP Specification (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Pinakamahuhusay na Kasanayan sa Seguridad ng MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Espesipikasyon ng Awtorisasyon ng MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Mga Mapagkukunan ng OWASP para sa Seguridad ng MCP**
- [Gabay sa Seguridad ng OWASP MCP para sa Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Komprehensibong OWASP MCP Top 10 na may implementasyon sa Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Mga opisyal na panganib sa seguridad ng OWASP MCP
- [Workshop ng MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktikal na pagsasanay sa seguridad para sa MCP sa Azure

### **Mga Solusyon sa Seguridad ng Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Seguridad ng Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Mga Pamantayan sa Seguridad**
- [Pinakamahuhusay na Kasanayan sa Seguridad ng OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 para sa mga Large Language Model](https://genai.owasp.org/)
- [Balangkas ng NIST para sa Pamamahala ng Panganib sa AI](https://www.nist.gov/itl/ai-risk-management-framework)

### **Mga Gabay sa Implementasyon**
- [Gateway ng Azure API Management para sa Pagpapatotoo ng MCP](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID kasama ng mga MCP Server](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Paunawa sa seguridad:** Mabilis magbago ang mga kasanayan sa seguridad ng MCP. Palaging tiyakin
> sa pinakabagong [espesipikasyon ng MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
> at [opisyal na dokumentasyon para sa seguridad](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> bago ang implementasyon.

## Pangunahing Punto

Pinoprotektahan ng pagpapatunay ng token, mga pagpapasya sa pag-access, mga pagsusuri sa pagmamay-ari ng state, at pagsusuri ng nilalaman
ang magkakaibang hangganan. Walang isa man sa mga ito ang pamalit sa iba.

## Ano ang Susunod

- Nauna: [Mabilisang sanggunian sa seguridad](./mcp-best-practices.md)
- Opsyonal na susunod: [Mga Kontrol sa Seguridad ng MCP](./mcp-security-controls.md)
- Bumalik sa: [Pangkalahatang-ideya ng Modyul ng Seguridad](./README.md)
- Ipagpatuloy ang pangunahing daloy: [Simpleng pagpapatotoo](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->