# Magplano ng MCP deployment na protektado ng OAuth gamit ang Azure

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Ang Azure Container Apps ang nagho-host ng container; ang Azure API Management (APIM) ay ang
gateway sa harap ng MCP endpoint nito.

**Yugto 5 · Mas Abante · Tinatayang 60–120 minuto**, hindi kasama ang setup, mga download,
at paglalaan ng cloud. Kumpletuhin muna [Seguridad ng Module 02](../../02-Security/README.md),
ang [lokal na aralin sa OAuth](README.md), at [Module 09](../../09-CaseStudy/README.md).
Ang APIM ay isang gateway na maaaring magpatotoo at magruta ng mga request bago makarating ang mga ito sa
iyong backend; hindi nito pinapalitan ang mga pagsusuri sa awtorisasyon ng backend.
Pagbabahagi ng mapagkukunan sa iba't ibang origin (CORS) na kumokontrol kung aling mga origin ng browser ang maaaring bumasa ng
mga tugon; hindi ito kapalit ng awtorisasyon.
OpenID Connect (OIDC) ay isang layer ng pagkakakilanlan na binuo batay sa OAuth.

> [!IMPORTANT]
> Ang apendiks na ito ay checklist para sa disenyo ng deployment, hindi isang nasubukang Azure
> recipe sa deployment. Hindi pa handa ang lokal na demo na hindi binago
> para sa pampublikong ingress. Walang Container App, patakaran ng APIM, o panlabas na identity
> provider o mga kredensyal sa cloud ang sinubukan sa mga lokal na pagsusuri.

## Ang Matututuhan Mo

- Tukuyin ang pampublikong MCP resource at ang issuer ng authorization server.
- Ilarawan ang mga pagsusuring kailangan sa gateway at backend.
- Magplano ng mga acceptance test bago ideklarang handa na para sa production ang deployment.

## Mga target na bersyon at nasubukang pinagmulan

| Komponent | Target |
|---|---|
| Pagtutukoy ng MCP | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Tingnan [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js for Inspector | 26.14.0 |

Magsimula sa [lokal na setup at mga tagubilin sa Inspector](README.md). Ang aktuwal na
implementasyon, sa halip na pangalawang halimbawa ng pagsasaayos, ang sanggunian:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) nagrerehistro
  ang greeting tool at ang loopback Host/mga allowlist ng Origin.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  pinaghihiwalay ang mga filter ng authorization-server at resource-server, inilalathala ang
  metadata ng protected resource, at bineberipika ang issuer, audience ng resource at scope.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) nagtatakda
  ng lokal na issuer, resource at port.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  sinusubok ang lokal na pag-isyu ng token, metadata, mga authenticated na MCP call at
  mga kaso ng pagtanggi sa transport.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  sinusuri ang configuration ng client at tinatanggihan ang mga maling issuer at audience ng JWT.

Hindi pinatutunayan ng mga test na iyon na napapanatili ng isang gateway ang parehong gawi.
Hindi nagbibigay ang pagsasanay na ito ng patakaran ng APIM na maaaring i-deploy.

## Piliin ang pampublikong resource at tagapag-isyu

Ang **tagapag-isyu** ang tumutukoy sa authorization server na lumalagda sa mga token.
Ang **audience ng resource** ang tumutukoy sa API na maaaring ma-access ng isang token. Ang client ID
ay tumutukoy sa tumatawag na application; hindi ito ang audience ng resource ng MCP.

Halimbawa, ang mga sumusunod ay mga placeholder para sa disenyo, hindi mga endpoint na na-deploy:

| Pagtatakda | Halimbawa | Kinakailangang pagtutugma |
|---|---|---|
| Pampublikong MCP resource | `https://mcp.example.com/mcp` | ng kliyente `resource` parameter, audience ng JWT, pagsusuri ng audience ng APIM at pagsusuri ng audience ng backend |
| Issuer ng authorization server | `https://login.example.com/tenant` | Metadata ng provider, issuer ng JWT, tiwala ng APIM at tiwala ng backend |
| Kinakailangang pahintulot | `mcp.access` | Mga pahintulot ng token at mga tuntunin sa awtorisasyon ng parehong gateway/backend |
| Metadata ng protektadong resource | Isang pampublikong HTTPS URL na inanunsyo ng hamon ng MCP | Sa metadata, `resource` ang pampublikong MCP resource; `authorization_servers` ang tumutukoy sa pinagkakatiwalaang issuer |

Gamitin ang pampublikong MCP resource URI bilang audience kahit na naaabot ng APIM ang isang
ibang pribadong hostname ng backend. Panatilihing magkakatugma ang mga value na ito sa halip na
pahinain ang validation para tanggapin ang isang client ID o token ng API na walang kaugnayan.

Gumagamit ang halimbawa ng lokal na client-credentials grant, isang in-memory na client registry
at mga signing key na ginagawa sa pagsisimula. Ang pagpapalit sa `DEMO_OAUTH_ISSUER` o
`DEMO_OAUTH_RESOURCE` ay nagbabago sa mga demo address; hindi ito isinasama sa isang panlabas na
identity provider, hindi nagpe-persist ng mga key o nagko-configure ng production trust.

Para sa produksyon, magpatupad at mag-validate ng dedikadong authorization-server
integrasyon na may tuluy-tuloy na key rotation at pamamahala ng credential bago
Nangangailangan ang mga interactive client ng authorization code ng OAuth 2.1 na may
PKCE, pagpapatunay sa issuer ng authorization response, at kasalukuyang client-registration
requirements, na mas pinipili ang CIMD kaysa sa hindi na ginagamit na DCR. Ang lokal na machine-to-machine
demo ay hindi nagpapatupad ng mga interactive flow na iyon. Sundin ang
[kasalukuyang mga kinakailangan sa awtorisasyon ng MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Ihanda ang hangganan ng Container App

Gumamit ng standalone na container app para sa custom na Java server na ito. Ang pagho-host ng container
ay hindi awtomatikong nagdaragdag o nag-a-upgrade ng awtorisasyon ng MCP.

1. Buuin at tiyakin ang proyekto nang lokal gamit ang [README](README.md), pagkatapos ay
   buoin ang [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) sa isang environment na may Docker. Ang pagpapatakbo ng container
   ay hindi saklaw ng mga lokal na Maven test.
2. Magplano ng ingress target port na **8081**, tumutugma sa halimbawang ito. Ang default nito
   `SERVER_ADDRESS=127.0.0.1` ay hindi naaabot sa pamamagitan ng container port forwarding.
   Ang pag-bind sa loob ng container gamit ang `SERVER_ADDRESS=0.0.0.0` ay kailangan para sa
   ingress ngunit hindi nito ginagawang handa ang application para sa pampublikong paggamit.
3. Panatilihin ang SDK header validator. Palitan ang mga allowlist nitong para lamang sa lokal na paggamit ng
   sinuri at tahasang itinakdang backend/gateway Host values at aprubadong browser Origins
   para sa piniling topology. Huwag alisin ang validation o gumamit ng mga walang limitasyong
   wildcard para gumana ang routing. Magtiwala lamang sa mga forwarded header mula sa
   gateway na kontrolado mo.
4. Mas piliin ang pribadong backend na maaabot ng APIM, o limitahan ang backend ingress sa
   nilalayong gateway network. Huwag gawing pampublikong naaabot ang Container App
   dahil lamang mas mapapadali nito ang configuration ng gateway.
5. Atasan ang paggamit ng HTTPS sa pampublikong hangganan at beripikahin ang mga TLS certificate ng backend.
   Itago ang mga credential sa mga managed secret o Key Vault, hindi sa mga image layer,
   command o source file.
6. Lutasin ang pagpapanatili ng mga key at integrasyon ng provider bago magdagdag ng mga replica.
   Ang mga signing key ng hindi binagong demo, na magkakahiwalay sa bawat proseso, ay hindi isang shared identity
   service at nagbabago kapag nagre-restart ito.

Para sa mga sinusuportahang opsyon sa pagho-host at ingress, tingnan ang
[MCP sa Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
at [ingress ng Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## I-configure ang hangganan ng APIM

Gamitin ang APIM upang protektahan at iruta ang kasalukuyang MCP HTTP endpoint. Huwag ipagpalagay
na ina-upgrade ng pagpapagana ng isang pinamamahalaang feature ng MCP ang protocol ng backend.

**I-validate sa magkabilang hangganan.** Mag-configure ng naaangkop na token-validation
na patakaran upang suriin ang pinagkakatiwalaang lagda, issuer, expiration, at pampublikong audience ng MCP
at kinakailangang pahintulot bago iruta ang mga kahilingan sa tool. Itugma ang aktuwal na
format ng claim para sa scope o pahintulot ng application ng provider. Panatilihing naka-enable ang pagpapatunay ng JWT ng backend at
pagpapatunay ng pahintulot kahit na vine-validate ng APIM ang parehong kahilingan.

APIM's `validate-jwt` patakaran ay maaaring gumamit ng pagtuklas ng OpenID Connect ng isang provider
dokumentong para hanapin ang mga signing key. Gamitin ang aktuwal na metadata na sinusuportahan ng provider
at ang configuration nito para sa pagpapalit ng key. Hindi pinapagana ng demo na ito ang pagtuklas ng OIDC:
huwag ipagpalagay na `/.well-known/openid-configuration` umiiral, at huwag ipagkamali ang
pagtuklas ng authorization server sa metadata ng protected resource ng MCP.

**Panatilihing naaabot ang discovery.** I-route ang metadata ng protektadong resource nang hindi
nangangailangan ng access token na sinusubukang kunin ng mga client. Panatilihin ang 401
`WWW-Authenticate` challenge at ang `resource_metadata` URL. Ang challenge
at metadata ay dapat maglaman ng mga naaabot na pampublikong HTTPS URL, hindi mga loopback o
pribadong address ng container. Kung tatanggihan ng APIM ang isang kahilingan bago ito makarating sa
backend, dapat magbigay ang sariling 401 ng APIM ng naaangkop na metadata challenge.
Panatilihing nasa labas ng kinakailangan sa access token ng MCP tool
route ang discovery ng authorization server at mga endpoint ng token; kailangan pa rin ng endpoint ng token ang
pagpapatotoo ng client ng provider nito.

Binubuo ng pinagsamang lokal na demo ang hamon nito sa metadata batay sa lokal nitong issuer
dahil iisa ang origin ng dalawang role. Ang paghihiwalay sa authorization server
mula sa MCP resource ay nangangailangan ng pag-aangkop sa lohikang iyon at pagsubok dito sa pamamagitan ng
gateway; hindi sapat ang pagbabago sa mga property ng address lamang.

**Panatilihin ang protocol.** Ipasa ang POST `/mcp`, ang JSON body kasama ang
bawat-kahilingan `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, at ang mga
kinakailangang header para sa negosasyon ng nilalaman. Panatilihin ang mga error sa JSON-RPC at streaming
na mga tugon ng POST nang hindi pinapalitan ng HTML sa pag-login, bina-buffer ang progreso hanggang
makumpleto, o nagpapataw ng hindi angkop na timeout. Huwag magdagdag ng startup handshake,
header ng session o transport na GET na maaaring ipagpatuloy. Huwag magbahagi ng cache ng mga resultang may authentication sa MCP
sa pagitan ng mga tumatawag.

**Huwag ipasa ang mga token na walang kaugnayan.** Ang parehong bearer token na nakatali sa MCP resource
ay maaaring dumaan sa APIM patungo sa sarili nitong MCP backend, kung saan muli itong vina-validate.
Iyan ay pagpapasa ng gateway para sa iisang lohikal na resource, hindi pahintulot na tumanggap ng
token na inisyu para sa ibang API o ipasa ito sa downstream service. Kumuha ng
mga kredensyal para sa mga downstream na tawag na hiwalay na awtorisado at wastong nakatuon.
Huwag kailanman i-disable ang validation ng backend o palitan ang mga pagsusuri sa audience para maging
katanggap-tanggap ang isang token.

Tingnan ang [pag-secure ng access sa MCP sa APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
at ang [sanggunian ng patakarang validate-jwt](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Checklist ng Pagtanggap sa Deployment

Patakbuhin ang mga pagsusuring ito sa pampublikong gateway at itala ang aktuwal na mga command
at mga output bago sabihing gumagana ang deployment:

- Ang nawawalang token ay nagbabalik ng 401 na may naaabot na metadata ng protektadong resource
  challenge; tinutukoy ng metadata ang pampublikong resource at pinagkakatiwalaang issuer.
- Ang maling issuer, audience, mga pahintulot, mga nag-expire na token, at mga di-wastong lagda
  ay tinatanggihan kapwa ng APIM at ng backend. Walang alternatibong ruta na lumalaktaw sa mga pagsusuri.
- Natutuklasan ng isang awtorisadong kliyenteng gumagamit ng kasalukuyang protocol ang server, naglilista at tumatawag
  `hello`, at natatanggap ang inaasahang pagbati sa pamamagitan ng APIM.
- Pinananatili ng mga raw response ang `resultType`; tinatanggihan ang mga hindi sinusuportahang bersyon;
  Origin/Mananatiling epektibo ang mga proteksyon sa Host at ang gawi na POST lamang.
- Sa mga sitwasyong ginagamit ito, pinananatili ng streaming ang progreso at pagkumpleto. Hindi binabago ng pag-cache ng gateway,
  CORS, mga patakaran sa error, at mga timeout ang kontrata ng MCP.
- Pinananatili ng mga pagsubok sa pag-restart, pag-ikot ng signing key, at mga replica ang nilalayong
  gawi sa awtorisasyon nang hindi inilalantad ang mga token sa mga log.

Nalalapat lamang sa lokal na sample ang mga resulta ng Local Java at Inspector; hindi nila
pinatutunayan ang gawi ng deployment sa Azure. Suriin ang mga resource ng Azure, pagruruta, mga patakaran,
tiwala sa provider, at mga gastos sa deployment batay sa sarili mong naka-configure na deployment.

## Pagsusuri at susunod na hakbang

Kung bine-validate ng gateway ang token, maaari bang laktawan ng backend ang sarili nitong mga pagsusuri sa audience at
pahintulot? Hindi. Ipatupad at beripikahin ang awtorisasyon sa magkabilang hangganan.
Ang apendiks na ito ay pagsasanay sa pagdidisenyo, hindi gabay sa deployment. Bumalik sa
[indeks ng mga advanced na paksa](../README.md) upang pumili ng iba pang paksa sa Stage 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->