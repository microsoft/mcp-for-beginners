# Talasalitaan ng MCP

Gamitin ang talasalitaang ito kapag may terminong hindi pamilyar, pagkatapos ay bumalik sa
[gabay sa pag-aaral](../study_guide.md) o [panimula](./README.md).
Inilalarawan ng mga depinisyon ang MCP, hindi ang interface ng isang partikular na host application.
Pinapangalanan ng huling tatlong entry ang mga produkto ng Microsoft Foundry at isang pattern ng kurso.

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sinuri ang mga sanggunian sa protocol sa ibaba noong Disyembre 3, 2026.

## Maghanap ng termino

[MCP](#model-context-protocol-mcp), [Host](#host), [Client](#client),
[Server](#server), [LLM](#large-language-model-llm), [Agent](#agent),
[Tool](#tool), [Resource](#resource), [Prompt](#prompt),
[Konteksto](#context), [Transport](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Schema](#schema), [SDK](#software-development-kit-sdk),
[Pagtuklas](#discovery), [Kakayahan](#capability),
[Metadata ng kahilingan](#request-metadata), [Uri ng resulta](#result-type),
[Stateless](#stateless), [Paghingi ng input](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Extension](#extension),
[Task](#task), [Pagpapatunay ng pagkakakilanlan](#authentication),
[Pagpapahintulot](#authorization), [OAuth](#oauth), [Token](#access-token),
[Saklaw](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Prompt injection](#prompt-injection), [Anotasyon ng tool](#tool-annotation),
[Pagination](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Embedding](#embedding), [Mga root](#roots), [Sampling](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCP bridge](#mcp-bridge)

## Model Context Protocol (MCP)

Isang bukas na protocol para sa pagpapalitan ng konteksto at pagtawag ng mga kakayahan sa pagitan ng
mga application at server. Isinasa-standardize ng MCP ang hangganan sa pagitan ng client at/server, hindi ang
API na ginagamit para tumawag sa isang modelo. Magsimula sa [panimula](./README.md).

## Host

Ang application na nag-uugnay sa user interface, access sa modelo, mga pahintulot,
at mga MCP client. Halimbawa, maaaring maging host ang isang editor. Nagpapasya ang host kung
ipapadala ang tool call na iminungkahi ng modelo; ang modelo mismo ay hindi MCP client.

## Client

Bahagi ng protocol na nililikha ng host para makipag-ugnayan sa isang MCP server.
Maaaring mamahala ang isang host ng maraming client, na bawat isa ay iniuugnay sa ibang server.
Alamin ang pagkakaiba sa [mga pangunahing konsepto](../01-CoreConcepts/README.md).

## Server

Lokal na proseso o remote na serbisyo na naglalantad ng mga kakayahan ng MCP, gaya ng mga tool,
resource, at prompt. Maaaring mag-alok ang isang calculator server ng `add` tool nang hindi
nagpapatakbo ng LLM. Subukan ang [unang server](../03-GettingStarted/01-first-server/README.md).

## Malaking modelo ng wika (LLM)

Modelong nagpoproseso at bumubuo ng wika. Maaaring bigyan ng application ang isang LLM ng
mga paglalarawan ng tool at hilinging magmungkahi ito ng mga tawag. Ang application pa rin ang kumokontrol sa
pagpapatupad at kung anong mga resulta ang ibabahagi sa modelo.

## Agent

Daloy ng trabaho ng application na gumagamit ng modelo para tumulong sa pagpili ng mga hakbang tungo sa isang layunin.
Maaaring gumamit ng mga MCP tool ang isang agent, pero hindi itinatakda ng MCP ang siklo nito sa pagpaplano o
awtomatikong binibigyan ito ng pahintulot na kumilos.

## Tool

Pinangalanang operasyon na maaaring tawagin ng client gamit ang mga nakaayos na argumento, gaya ng
`add(a, b)` o paghahanap ng dokumento. Maaaring magkaroon ng mga side effect ang mga tool. Inilalarawan ng input schema
ang mga wastong argumento; hindi nito itinatatag ang pahintulot para isagawa ang mga ito.

## Resource

Datos na inilalantad ng server sa pamamagitan ng URI, gaya ng dokumento o schema ng database.
Inilalarawan ng resource template ang isang pangkat ng mga URI na may mga parameter. Ang pag-alam sa
URI ng resource ay hindi nagbibigay ng access sa nilalaman nito.

## Prompt

Sa karaniwang paggamit ng AI, input o mga tagubiling ibinibigay sa isang modelo. Ang isang **MCP prompt**
ay reusable na template ng mensahe na ibinibigay ng server at maaaring kunin ng client,
na opsyonal na may mga argumento. Hindi mismo tumatawag ng modelo ang pagkuha ng prompt.
Ihambing ang [mga tool, resource, at prompt](../04-PracticalImplementation/README.md).

## Konteksto

Impormasyong ibinibigay para matulungan ang modelo o application na magsagawa ng gawain, gaya ng
sipi ng dokumento o resulta ng tool. Hindi awtomatikong mapagkakatiwalaan ang konteksto at
hindi nito napapawalang-bisa ang mga pahintulot. Tuklasin ang
[tahasang konteksto](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transport

Mekanismong nagdadala ng mga mensahe ng protocol. Itinatakda ng MCP ang mga binding na stdio at Streamable
HTTP; pareho nilang dinadala ang parehong semantika ng mga pangunahing mensahe. Tingnan ang opisyal na
[pangkalahatang-ideya ng transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Karaniwang input at karaniwang output, na ginagamit sa pagpapalitan ng mga mensahe sa isang
subprocess na inilunsad ng client. Ipadala ang mga diagnostic log sa karaniwang error (`stderr`),
hindi sa karaniwang output ng protocol (`stdout`). Subukan ang aralin sa
[stdio](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

Karaniwang HTTP transport para sa MCP. HTTP POST ang bawat mensahe papunta sa isang MCP
endpoint; maaaring JSON o SSE stream na nakatali sa kahilingan ang tugon. Hindi nito
hinihingi ang isang MCP protocol session. Subukan ang
[pag-stream sa HTTP](../03-GettingStarted/06-http-streaming/README.md).

## Mga event na ipinadala ng server (SSE)

Format ng tugon sa HTTP para sa streaming ng mga event mula sa server. Maaaring
gumamit ng SSE framing ang Streamable HTTP; hindi ito kapareho ng hindi na ginagamit na HTTP+SSE transport.
Hindi patunay ang tugon na SSE na nag-i-stream ang isang modelo ng binubuong teksto.

## JSON-RPC

Nakaayos na format ng mensahe para sa mga kahilingan, tugon, error, at notification.
Gumagamit ang MCP ng JSON-RPC 2.0. May ID ang isang kahilingan para maitugma rito ang tugon; ang
notification ay hindi humihingi ng tugon.

## Schema

Nababasa ng makina na paglalarawan ng isang istruktura ng datos. Gumagamit ang mga schema ng input ng tool ng
JSON Schema para ilarawan ang mga argumento gaya ng mga kinakailangang property at uri ng numero.
Sinusuri ng validation ang anyo, hindi kung may pahintulot sa isang operasyon.

## Kit sa pagbuo ng software (SDK)

Library at mga pantulong na tool para magpatupad ng client o server sa isang
programming language. Magkahiwalay na identifier ang mga bersyon ng SDK package at mga rebisyon ng espesipikasyon ng MCP.
Hiwalay na tingnan ang mga dependency ng sample at ang sinusuportahan nitong
rebisyon ng protocol sa [Pagsisimula](../03-GettingStarted/README.md).

## Pagtuklas

Paghahanap sa mga bersyon at kakayahang inaanunsyo ng server sa pamamagitan ng
`server/discover`. Hindi pagpapatunay ng pagkakakilanlan ang pagtuklas, at hindi rin
pahintulot na tumawag ng tool ang ipinahayag na suporta. Tingnan ang
[pagtuklas ng server](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Kakayahan

Pahayag na sumusuporta ang client o server sa isang feature. Isinasama ng mga client ang kanilang
mga kakayahan sa bawat kahilingan; ipinahahayag naman ng mga server ang kanila sa pamamagitan ng pagtuklas.
Nangangailangan ang opsyonal na feature ng naaangkop na suporta sa magkabilang panig.
Tingnan ang opisyal na [arkitektura](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Metadata ng kahilingan

Impormasyon ng protocol na dala sa mga `_meta` field ng kahilingan, kabilang ang
bersyon nito at mga kakayahan ng client. Ipinapakita rin ng Streamable HTTP ang ilang piling field
sa mga header. Hindi patunay ng pagkakakilanlan ng tumatawag ang metadata.

## Uri ng resulta

Ang `resultType` field na tumutukoy sa uri ng matagumpay na resulta ng protocol,
gaya ng `complete` o `input_required`. Hiwalay na tugon na error ang JSON-RPC error,
hindi matagumpay na resulta. Matuto pa sa
[aralin tungkol sa mga feature ng protocol](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Stateless

Bawat kahilingan sa protocol ay kumpleto sa sarili nito at hindi umaasa sa naunang
pagpapasimulang pakikipagkamay o protocol session. Maaari pa ring tahasang pamahalaan ng mga application ang
estado, halimbawa sa pamamagitan ng mga awtorisadong handle. Hindi ibig sabihin ng stateless na
na ligtas ulitin o subukang muli ang bawat operasyon.

## Paghingi ng input

Paraan para humiling ang server ng karagdagang input mula sa user bilang bahagi ng tugon.
Ipinapakita ng host ang kahilingan at kinukuha ang aprubadong input. Sa kasalukuyang
protocol, ginagamit dito ang pattern na MRTR, hindi ang hindi hinihinging callback ng server.

## Mga kahilingang may maraming round-trip (MRTR)

Pattern kung saan nagbabalik ang server ng `input_required`, kinukuha ng client ang
hinihinging input, at muling sinusubukan ng client ang operasyon kasama ang mga tugon sa input
at opaque na estado ng kahilingan. Kailangan pa ring pahintulutan ang bagong kahilingan.
Tingnan ang opisyal na [depinisyon ng MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Extension

Opsyonal na dagdag sa MCP na nangangailangan ng tahasang suporta sa kakayahan.
Hindi awtomatikong magagamit ang mga extension sa bawat host o server.
Kabilang sa mga halimbawa ang Tasks at MCP Apps; tingnan ang
[pangkalahatang-ideya ng espesipikasyon](https://modelcontextprotocol.io/specification/2026-07-28).

## Task

Sa opsyonal na Tasks extension, operasyong matagal isagawa na kinakatawan ng isang
handle na magagamit ng client para tingnan ang progreso at kunin ang kinalabasan.
Hindi ito katulad ng karaniwang tool call o pagsasanay sa kurikulum.
Basahin ang [mga pangunahing konsepto](../01-CoreConcepts/README.md) bago gamitin ang extension.

## Pagpapatunay ng pagkakakilanlan

Pagtukoy kung sino o ano ang nagpapadala ng kahilingan. Halimbawa, maaaring matukoy ang pagkakakilanlan
ng tumatawag sa pamamagitan ng pagpapatunay ng kredensyal. Naiiba ito sa pagpapasya kung aling
partikular na operasyon ang maaaring gawin ng pagkakakilanlang iyon.

## Pagpapahintulot

Pagpapasya kung ano ang maaaring ma-access o gawin ng isang napatunayang tumatawag. Ilapat ito sa bawat
operasyon at hinihiling na resource, hindi lang sa oras ng pagkonekta.
Magsimula sa [seguridad ng MCP](../02-Security/README.md).

## OAuth

Framework para sa ipinagkatiwalang access gamit ang mga access token. Sa daloy ng
pagpapahintulot ng MCP sa HTTP, protected resource server ang MCP server at kumukuha ng mga token ang MCP
client mula sa authorization server. Hindi protocol ng pag-sign in ng user ang OAuth lamang; nagdaragdag ang
OpenID Connect ng layer ng pagkakakilanlan.
Tingnan ang [pagpapahintulot ng MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
at ang [pagsasanay sa OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Access token

Kredensyal na inihaharap sa isang protektadong serbisyo. Dapat patunayan ng server ang
token, kasama ang nagbigay nito, nilalayong audience, petsa ng pag-expire, at mga naaangkop na
pahintulot. Huwag kailanman magtala ng mga token o ipasa sa ibang serbisyo bilang madaliang paraan ang token na inilaan para sa isang serbisyo.
serbisyo.

## Saklaw

Pinangalanang pahintulot na hinihiling o ipinagkakaloob sa pamamagitan ng daloy ng pagpapahintulot.
Nililimitahan ng saklaw ang access; hindi nito pinapalitan ang mga pagsusuri sa partikular na datos o
operasyon. Hingin lamang ang mga pahintulot na kailangan.

## Susi ng patunay para sa pagpapalitan ng code (PKCE)

Proteksiyon ng OAuth na nag-uugnay sa pagpapalitan ng authorization code sa isang lihim na
binubuo ng client na tinatawag na code verifier. Nagpapadala ang kahilingan ng authorization ng
hamong hinango rito; pinatutunayan ng kahilingan ng token na alam ang verifier.
Ginagamit ng pagpapahintulot ng MCP ang S256 challenge method.

## JSON Web Token (JWT)

Format para sa paglalahad ng mga claim, na kadalasang ginagamit para sa mga access token. Hindi mapagkakatiwalaan ang nilagdaang JWT
dahil lamang nababasa ito sa pamamagitan ng pag-decode: tiyakin ang lagda, nagbigay nito,
audience, petsa ng pag-expire, at mga naaangkop na pahintulot bago ito tanggapin.
Tingnan ang [simpleng pagpapatunay ng pagkakakilanlan](../03-GettingStarted/11-simple-auth/README.md).

## Dokumento ng Metadata ng Client ID (CIMD)

Dokumento ng metadata ng OAuth client na kinukuha gamit ang HTTPS URL bilang client ID.
Pinapatunayan ng authorization server ang dokumento at ang mga nakarehistrong lokasyon ng redirect
nito. Inilalarawan ng dokumento ang isang client; hindi ito nagbibigay ng access sa datos.
Tingnan ang [pagpapahintulot ng MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Dynamic Client Registration (DCR)

Mekanismo ng OAuth para irehistro ang client sa pamamagitan ng program. Hindi na ginagamit ang DCR
sa MCP 2026-07-28; dapat gumamit ang mga bagong integrasyon ng Client ID Metadata Documents
o paunang pagpaparehistro kung naaangkop. Ang
[sample ng paghahambing](../02-Security/samples/cimd-dcr-auth/README.md)
ay nagpapanatili ng legacy na paraan para sa pag-aaral, hindi bilang default para sa bagong gawain.

## Prompt injection

Hindi pinagkakatiwalaang nilalamang nagtatangkang ilihis ang modelo o application mula sa
nilalayong mga tagubilin nito. Maaaring maglaman ng ganitong nilalaman ang nakuhang pahina o resulta ng tool.
Ituring na datos ang panlabas na teksto, at ipatupad ang mga pahintulot sa labas ng modelo.
Tuklasin ang [mga pananggalang sa seguridad](../02-Security/mcp-security-controls.md).

## Anotasyon ng tool

Mga pahiwatig ng metadata tungkol sa isang tool, gaya ng `readOnlyHint`, `destructiveHint`, o
`idempotentHint`. Tinutulungan ng mga pahiwatig ang client na ipaliwanag o pangasiwaan ang mga tawag; hindi ito
pagpapatupad ng seguridad o patunay na ligtas ang isang tool.

## Pagination

Pagbabalik ng limitadong bahagi ng isang listahan kasama ang cursor para sa susunod na pahina.
Nililimitahan nito ang laki ng tugon at hinahayaan ang mga client na kunin ang natitira kapag kailangan.
Subukan ang [pagination](../04-PracticalImplementation/pagination/README.md).

## Retrieval-augmented generation (RAG)

Isang pattern ng application na kumukuha ng may-kaugnayang impormasyon at nagbibigay nito sa
isang modelo bago bumuo ng sagot. Maaaring magbigay ang MCP ng mga retrieval tool o data,
pero hindi nito tinutukoy o ginagarantiyahan ang kalidad ng isang RAG pipeline.
Tuklasin ang [mga laboratoryo para sa database at RAG](../11-MCPServerHandsOnLabs/README.md).

## Embedding

Isang numerikal na representasyon ng content na ginagamit sa mga operasyon gaya ng paghahanap
batay sa pagkakatulad. Hindi patunay ng kawastuhan o pahintulot na i-access ang resulta ang pagkakatulad.
Subukan ang [semantic search](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

Isang hindi na ginagamit na feature ng MCP para ilarawan ang mga nauugnay na lokasyon ng filesystem.
Nagbibigay lamang ng impormasyon ang Roots; hindi ito hangganan para sa pagkontrol ng access. Para sa bagong gawain, ipasa ang
mga inaprubahang path sa pamamagitan ng mga argumento ng tool, resource URI, o configuration ng server,
at ipatupad ang access control nang hiwalay.

## Sampling

Isang hindi na ginagamit na feature ng MCP kung saan maaaring humiling ang server sa client na bumuo ng
output gamit ang modelo. Hindi ibig sabihin nito na hindi na ginagamit ang karaniwang pagbuo ng output gamit ang modelo.
Para sa mga bagong integration sa panig ng server, gumamit ng tahasang pinahintulutang API ng
provider ng modelo; tingnan ang [direktang pagbuo gamit ang provider](../05-AdvancedTopics/mcp-sampling/README.md).
Tinutukoy ng opisyal na [rehistro ng mga hindi na ginagamit na feature](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
ang pagkakaiba ng mga feature na hindi na ginagamit at ng mga inalis na.

## Foundry Toolkit

Microsoft Foundry Toolkit para sa Visual Studio Code: isang extension para bumuo
at sumubok ng mga agent, modelo, at MCP server sa iyong editor. Isa itong
tool para sa development, hindi isang MCP endpoint, bagama't makakagawa ito ng panimulang code
para sa isang [Foundry Toolbox](#foundry-toolbox). Hindi ito isang [MCP bridge](#mcp-bridge).
Subukan ang [aralin sa Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
o basahin ang [pangkalahatang-ideya ng Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Isang pinamamahalaang MCP endpoint sa isang proyekto ng Microsoft Foundry. Nagbibigay ito sa mga agent ng iisang
endpoint para sa maraming tool, gaya ng mga MCP server, OpenAPI, A2A, at paghahanap sa web,
at nangangailangan ito ng mga (bayad na resource ng Azure). Ang tool na may markang `require_approval=always`
hindi humaharang `tools/call`; kailangang hingin muna ng code ng agent ang pahintulot ng user.
Hindi pa nasusubukan ang pagiging tugma sa MCP 2026-07-28
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Ihambing ang [Foundry Toolkit](#foundry-toolkit) at ang [MCP bridge](#mcp-bridge), o
basahin ang [pangkalahatang-ideya ng Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP bridge

Sa kursong ito, ang host code ang nag-aalok ng mga tool ng MCP server sa isang Foundry agent
bilang mga function tool. Sinusuri ng host ang allowlist, hinihingi sa iyo ang pag-apruba sa bawat
tawag, pinapatakbo ito gamit ang MCP client, at ibinabalik ang resulta. Pattern ito para sa kurso,
hindi produkto ng Microsoft, at naiiba ito sa
[Foundry Toolbox](#foundry-toolbox) at sa [Foundry Toolkit](#foundry-toolkit).
Tingnan ang [aralin 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
at ang [function calling ng Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Magpatuloy sa pag-aaral

Bumalik sa [landas ng pag-aaral na may limang yugto](../study_guide.md#five-stage-learning-path)
o [mga pangunahing konsepto](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->