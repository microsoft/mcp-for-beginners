# Awtorisasyon ng Microsoft Entra ID at MCP

Ang araling ito ay para sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gumagamit ng Python ang mga lokal na pagsasanay sa Python **3.13.17**, `mcp` **2.3.0**, at
`azure-identity` **1.27.0**. Ang protektadong
[halimbawa sa Java](../mcp-oauth2-demo/README.md) ay gumagamit ng Java **25.0.5.1+2**,
Spring AI **2.1.0**, at MCP Java SDK **2.2.0**.

**Yugto 3 · Intermediyado · Tinatayang 60–120 minuto**, hindi kasama ang pagse-set up,
mga pag-download, at paglalaan ng mga cloud resource. Kumpletuhin muna ang [seguridad sa Module 02](../../02-Security/README.md),
[simpleng autentikasyon](../../03-GettingStarted/11-simple-auth/README.md),
at ang [lokal na aralin tungkol sa OAuth](../mcp-oauth2-demo/README.md).

Ang Microsoft Entra ID ay isang tagapagbigay ng pagkakakilanlan. Naglalabas ito ng mga token na maaaring patunayan ng isang hiwalay na
na-configure na MCP server; hindi sapat ang magrehistro lang ng application upang
maprotektahan ang isang endpoint.

Ginagamit sa daloy sa ibaba ang mga terminong ito:

| Termino | Kahulugan |
| --- | --- |
| Tagapag-isyu | Ang authorization server na naglabas ng token |
| Audience | Ang resource na nilalayong paggamitan ng token |
| Scope o role | Isang pahintulot na hinihingi o ipinagkakaloob para sa isang operasyon |
| JWT | Isang JSON Web Token na naglalaman ng mga nilagdaang claim gaya ng tagapag-isyu at audience |
| OIDC | OpenID Connect, isang layer ng pagkakakilanlan na binuo sa OAuth |
| SSRF | Pamemeke ng kahilingan sa server-side, kung saan nahihikayat ang server na kumuha ng hindi nilalayong destinasyon |
| PKCE | Proof Key for Code Exchange, na nag-uugnay ng authorization code sa client na humiling nito |
| CIMD | Client ID Metadata Documents, isang paraan para maglathala ng impormasyon sa pagpaparehistro ng client |
| DCR | Dynamic Client Registration, isang hindi na ginagamit na mekanismo ng pagpaparehistro sa kasalukuyang espesipikasyon ng MCP |

## Mga layunin sa pagkatuto

- Ihiwalay ang mga public at confidential OAuth client sa mga MCP server.
- Magplano ng mga pagpaparehistro sa Entra para sa isang remote MCP resource.
- Patunayan ang audience, tagapag-isyu, mga scope, at mga application role sa bawat operasyon.
- Ihiwalay ang awtorisasyon ng MCP sa mga kredensyal ng Foundry na ginagamit sa mga kasunod na hakbang.
- Subukan ang mga hangganan ng lokal na awtorisasyon bago mag-deploy na nangangailangan ng mga kredensyal.

## Mga role at daloy

Ang MCP server ay isang protektadong resource. Kumukuha ang MCP client ng access token
para sa resource na iyon. Ang Entra ID ang panlabas na tagapagbigay ng pagkakakilanlan at
awtorisasyon; wala sa mga bahaging ito ang modelo.

Karaniwang isang **public client**, ang desktop o browser application,
lokal man o remote ang MCP server nito. Hindi ito ligtas na makakapag-imbak ng client secret.
Ang daemon na may mga protektadong kredensyal ay isang **confidential client**. Ang lokasyon ng server
lang ay hindi tumutukoy sa uri ng client.

Para sa isang interactive na HTTP client:

1. Basahin ang 401 challenge ng server at ang Protected Resource Metadata ng RFC 9728.
2. Tuklasin ang napiling authorization server sa pamamagitan ng napatunayang metadata ng OAuth/at OIDC.
3. Gumamit ng paunang nairehistrong client o CIMD kung sinusuportahan ito ng provider.
4. Humiling ng authorization code kasama ang PKCE S256, na may proteksiyon sa state at
   RFC 8707 `resource` indicator para sa MCP resource na ito.
5. Bago i-redeem ang code, tiyaking eksaktong magkapareho ang anumang naroroong
   `iss` authorization-response issuer at ang naitalang issuer. Kung ipinapahayag ng metadata na sinusuportahan ang issuer
   support, tanggihan din ang kawalan ng `iss` nito.
6. Isama ang parehong resource indicator sa kahilingan ng token.
7. Ipadala ang access token na nakatali sa audience sa bawat kahilingan sa MCP HTTP.

Huwag gawing pare-pareho ang format ng issuer sa authorization response bago ito ihambing.
Itago ang mga kredensyal sa ilalim ng authorization server na nag-isyu sa mga ito, hindi lamang sa
pang-display na pangalan ng server. Hindi na ginagamit ang DCR; kung pananatilihin ito para sa compatibility,
gamitin ang wastong `application_type` pagpaparehistro na nakatali sa issuer.

Nakadepende sa iyong tenant at napiling daloy ang mga pagpaparehistro ng Entra app at mga sinusuportahang parameter ng token.
Patunayan ang integration batay sa kasalukuyang gabay ng Entra at MCP; huwag sabihing sumusunod ito sa protocol dahil lang gumagana ang isang
karaniwang OAuth bearer token.
Huwag magpahayag na sumusunod ito sa protocol dahil lang gumagana ang isang pangkalahatang OAuth bearer token.

## Sadyang i-configure ang isang remote resource

Magrehistro ng resource application at maglantad ng mga delegated permission na makitid ang saklaw
at mga/application role. Hiwalay na irehistro ang client gamit ang
naaangkop na uri bilang public o/confidential, at ang mga eksaktong redirect URI. Gumamit ng
mapagkakatiwalaang issuer na espesipiko sa tenant maliban kung tahasan mong naipatupad at
nasubukan ang patakaran ng tiwala para sa maraming tenant.

Dapat patunayan ng resource server ang lagda ng JWT gamit ang mga pinagkakatiwalaang key ng issuer,
ang issuer, inaasahang audience, mga time claim, at ang mga scope o role
na kailangan ng bawat tool. Hindi sapat ang pagtanggap sa anumang token mula sa pamilyar na tenant.
Ligtas na i-cache ang mga key at suportahan ang pagpapalit ng mga ito; huwag i-disable ang pagpapatunay ng lagda
o bisa ng token kapag nabigo ang pagkuha ng metadata.

Maglathala ng wastong protected-resource metadata at kapaki-pakinabang na challenge sa pamamagitan ng
iyong MCP application o gateway. Hindi naglalathala ang pagpaparehistro ng Entra application lamang ng
RFC 9728 metadata para sa iyong MCP endpoint.

## Mga kontrol sa transport at application

Ihatid ang mga remote endpoint sa HTTPS. Para sa lokal na HTTP, itali sa `127.0.0.1` at
patunayan ang Host at Origin laban sa mga tahasang allowlist upang mabawasan ang panganib ng DNS
rebinding. Ituring na hangganan para sa SSRF ang pagkuha ng metadata ng OAuth/CIMD, pati ang mga pagsusuri sa
pag-redirect at muling paglutas ng DNS.

Huwag ipasa sa MCP ang papasok na token ng Foundry o Graph, ni ipasa nang
hindi binabago ang MCP token sa kasunod na resource. Kumuha ng hiwalay na awtorisadong
kredensyal para sa kasunod na resource. Kung kikilos bilang OAuth proxy, ipatupad ang pahintulot ng user para sa bawat client
bago ang daloy sa upstream; hindi sapat ang umiiral na cookie ng pahintulot sa upstream.

Stateless ang MCP: hindi katumbas ng pagkakakilanlan ang metadata ng client. Kapag nag-iimbak ang application ng
state sa pagitan ng mga kahilingan, iugnay ang access sa napatunayang tumatawag at muling suriin ang
awtorisasyon sa bawat paggamit. Mas detalyadong tinatalakay ng [listahan ng pagsusuri sa seguridad](../mcp-security/README.md)
sa Yugto 5 ang mga handle at kahilingang may maraming round trip.

## Sanayin ang hangganan ng awtorisasyon

Gamitin ang [pagbati ng MCP na protektado ng OAuth](../mcp-oauth2-demo/README.md) upang matutuhan ang metadata,
mga token na nakatali sa resource, pagpapatupad sa issuer/at audience, at mga makabagong tawag sa tool.
Lokal na fixture ito ng awtorisasyon ng machine-to-machine na nasa iisang proseso,
**hindi Entra ID**, at hindi nito ipinapatupad ang browser PKCE o CIMD.

Ginagamit ng [bridge ng Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
ang `DefaultAzureCredential` para sa hiwalay na cloud connection at isang
opisyal at makabagong MCP client para sa lokal na subprocess. Ginagaya ng mga test nito ang Foundry
at sinusubok ang mga hangganan ng pag-apruba at paglilinis nang walang kredensyal.

Hindi saklaw ng lokal na pagsasanay ang aktuwal na pag-sign in sa Entra, pahintulot ng tenant, pagtuklas sa panlabas na
authorization server, o deployment sa Azure. Nangangailangan ang mga ito ng
na-configure na tenant at mga resource. Kumpletuhin ang mga test na iyon bago sabihing
pinoprotektahan ng Entra ID ang isang deployment.

## Pagsasanay

Idokumento ang nilalayong issuer, URI ng MCP resource, at/audience nito, mga delegated scope o
application role, redirect URI, at uri ng client. Subukan ang maling issuer, maling
audience, nag-expire na token, nawawalang scope, nagbagong metadata, at tinanggihang pahintulot.
Huwag kailanman mag-paste ng totoong mga token sa source, notebook, test fixture, o teksto ng isyu.

Para sa lokal na pagsusuri, balikan ang `mvn clean verify` command
ng OAuth sample. Dapat magtapos ang mga test nito sa `BUILD SUCCESS` at magpakita ng awtorisasyong
nakabatay sa resource nang walang Entra tenant. Kung pumalya ang lokal na pagsusuri, gamitin ang error ng Maven
at ang mga hakbang sa pag-troubleshoot sa aralin tungkol sa OAuth bago magpatuloy.

## Suriin ang iyong pagkaunawa

Awtomatiko bang nagbibigay ng pahintulot sa bawat MCP tool ang isang wastong token mula sa iyong tenant?
Hindi. Dapat ding patunayan ng server ang nilalayong audience at suriin ang mga scope
o role na kailangan ng bawat operasyon. Hindi pinatutunayan ng lokal na pagsasanay ang isang
aktuwal na deployment sa Entra.

## Mga sanggunian

- [Awtorisasyon ng MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Mga pinakamahuhusay na kasanayan sa seguridad ng MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Platform ng pagkakakilanlan ng Microsoft](https://learn.microsoft.com/entra/identity-platform/)
- [Autentikasyon ng Entra sa Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Ano ang susunod

**Nakaraan:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Susunod:** [pagsubok sa mga implementasyon ng MCP](../../03-GettingStarted/08-testing/README.md),
pagkatapos ay deployment.
Balikan ang [integrasyon ng Foundry agent](../mcp-foundry-agent-integration/README.md)
sa Yugto 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->