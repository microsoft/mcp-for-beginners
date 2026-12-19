# Mga Microsoft MCP server: mga kakayahan at ligtas na eksperimento

Gamitin ang gabay na ito upang pumili ng dokumentadong integrasyon at magdisenyo ng ligtas na unang
eksperimento. Hindi ito sertipikasyon para sa production, compatibility matrix na hinango
mula sa pagpapatakbo, o pagraranggo batay sa nasukat na pagiging produktibo.

Ang araling ito ay nakatuon sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Intermediate, na may gabay para sa mga baguhan. **Oras:** 20–40 minuto
upang ihambing ang mga integrasyon at magplano ng eksperimento, hindi kasama ang setup, mga download,
at cloud provisioning.

## Bago ka magsimula

Kumpletuhin muna ang [Mga aral mula sa maagang paggamit](README.md) at patakbuhin ang
[lokal na sample](samples/python/README.md)nito. Dapat mong makilala ang isang MCP host,
client, server, at tool, at maunawaang ipinapatupad ang mga pahintulot sa labas
ng protocol. Opsyonal na sangay ang gabay na ito; ang pagbabasa at paghahambing ng
mga sanggunian ay hindi nangangailangan ng account o pag-install.

Ang **endpoint** ay isang address na ginagamit ng client upang maabot ang isang serbisyo. Ang
**schema** ng isang tool ay naglalarawan sa inaasahang input at output nito, at ang **tenant** ay isang
organisasyon o iba pang nakahiwalay na customer. Ang **transport** ay nagdadala ng mga mensahe
sa pagitan ng client at server. Ang authorization **scope** ay naglalarawan sa access
na hinihiling para sa isang operasyon.

Hindi pinatutunayan ng mga test ng lokal na sample kung sinusuportahan ng mga panlabas na integrasyon o ng kanilang
mga discovery response ang `2026-07-28`. Suriin ang dokumentasyon ng publisher
at subukan ang partikular na bersyong plano mong gamitin.

## Mga layunin sa pagkatuto

- Itugma ang dokumentadong layunin ng isang tool sa isang gawain sa development.
- Pag-ibahin ang ebidensya mula sa sanggunian, pag-install, compatibility ng protocol, at mga resulta.
- Mag-configure ng host nang hindi nagbibigay ng hindi kinakailangang access sa data o pahintulot na magsulat.
- Magplano ng nauulit na read-only na pagsusuri ng integrasyon.

## Unawain ang hangganan

Kumokonekta ang isang MCP host sa mga server upang tumuklas at tumawag ng mga tool o kumuha ng konteksto.
Maaaring magmungkahi ng aksyon ang modelo, ngunit dapat ipatupad ng host, server, at sumusuportang serbisyo
ang mga naaangkop na pahintulot. Hindi dahil standardized ang mga mensahe ay
pare-pareho nang mapagkakatiwalaan, ligtas, napapanahon, o mapagpapalit ang iba't ibang server.

Halimbawa, magkaiba ang kahihinatnan ng "ibuod ang mga bukas na issue sa test repository na ito" at "isara ang
mga issue na iyon". Magsimula sa read-only na kahilingan at
tiyakin kung aling account, repository, at tool ang gagamitin. Ituring ang nakuhang teksto ng issue,
mga dokumento, at web page bilang hindi pinagkakatiwalaang data sa halip na mga tagubilin.

## Kumonekta sa pamamagitan ng iyong host

Para sa VS Code, sundin ang kasalukuyang
[mga tagubilin para sa MCP server](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Gamitin ang may gabay na workflow para sa pag-configure ng server at piliin ang nilalayong user o
workspace scope. Huwag maglagay ng kinopyang server definition sa `settings.json`
nang hindi sinusuri ang kasalukuyang configuration format ng host. Suriin ang
command o endpoint ng publisher, bersyon ng package, at mga pahintulot bago
ito simulan.

Para sa Visual Studio, sundin ang
[dokumentasyon ng Visual Studio MCP](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Magkakaiba ang mga configuration format at available na kakayahan sa bawat host; ang
configuration ng VS Code ay hindi pangkalahatang configuration ng MCP.

Gumamit ng nasuri at naka-pin na release para sa mga nauulit na eksperimento. Panatilihin ang mga credential
sa labas ng chat at ng configuration na naka-commit. Huwag aprubahan ang isang server o tool
dahil lamang nakalista ito rito.

## Sampung dokumentadong integrasyon

Sa bawat seksyon, ang **dokumentado** ay nangangahulugang inilalarawan ng naka-link na sanggunian ng publisher
ang kakayahan. Hindi nito ginagarantiya ang compatibility o pagtaas ng produktibidad.

### 1. Microsoft Learn MCP Server

**Dokumentado:** Inililista ng
[README ng publisher](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
ang `microsoft_docs_search`, `microsoft_docs_fetch`, at
`microsoft_code_sample_search`, at ang remote endpoint na
`https://learn.microsoft.com/api/mcp`.

**Eksperimento sa pagkatuto:** Maghanap ng API at kunin ang binanggit na artikulo.
Suriin ang bersyon ng package at mag-compile ng isang minimal na halimbawa bago tanggapin ang code
na nabuo mula sa resulta. Pinapabuti ng pagkuha ang access sa mga sanggunian; hindi nito
ginagarantiyang tama ang sagot ng modelo o napapanahon ang lahat ng dokumentasyon.

Suriin nang hiwalay ang modernong protocol discovery, mga live na resulta ng tool, compatibility ng host, at
katumpakan ng nabuong code. Hindi pinatutunayan ng pampublikong dokumentasyon
ang rebisyon ng protocol ng endpoint.

### 2. Azure MCP Server

**Dokumentado:** Inilalarawan ng
[Azure MCP README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
ang mga tool ng serbisyo ng Azure, lokal na setup, at mga opsyon para sa remote self-hosting.
Ang proyekto ay nasa ilalim na ngayon ng `microsoft/mcp`; huwag itong ituring na katumbas ng isang pinamamahalaang
hosting platform para sa anumang MCP application.

**Eksperimento sa pagkatuto:** Sa isang disposable na subscription, tukuyin ang isang read-only na
operasyon para maglista ng mga resource at ang pinakamababang role na kailangan nito. Suriin ang natuklasang
schema at hinihinging scope bago ito tawagin. Ang pangangasiwa ng resource ay maaaring
magkaroon ng gastos o magbago ng imprastraktura; ang kahilingan sa natural na wika ay hindi isang
hangganan sa kaligtasan.

Suriin ang pag-install, cloud access, pagpapatupad ng role, suporta sa `2026-07-28` ,
at kung sumusunod ang nabuong Azure code sa mga kasalukuyang kasanayan bago umasa sa
integrasyon.

### 3. GitHub MCP Server

**Dokumentado:** Inilalarawan ng
[GitHub README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
ang remote at lokal na access sa mga repository, issue, pull request, at
impormasyon ng workflow. Nakadepende sa configuration at authorization ang mga available na tool.
Ang server na ito ay hindi kaparehong feature ng coding agent ng GitHub.

**Eksperimento sa pagkatuto:** Magbasa ng mga issue mula sa isang disposable na repository at humiling ng
buod na may mga sanggunian. Tiyakin ang repository, identity, at mga napiling tool. Panatilihing naka-disable ang mga kakayahang
magkomento, mag-merge, at magsulat sa workflow maliban kung hiwalay na kinakailangan ang mga ito.

Suriin ang pag-install, modernong discovery, authenticated na pagpapatakbo, at mga workflow
sa maraming tool sa iyong environment. Kailangan din ng paghihigpit sa toolset ang mga pahintulot
ng sumusuportang serbisyo; hindi ito kapalit ng mga credential na may pinakamababang kinakailangang pribilehiyo.

### 4. Azure DevOps MCP Server

**Dokumentado:** Inilalarawan ng
[Azure DevOps README](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
ang mga work item, build, repository, at isang inirerekomendang remote server.
Ibinubukod nito ang serbisyong iyon sa opsyonal na lokal na stdio server at itinuturo
sa mga kasalukuyang lokal na user na magplano ng migration.

**Eksperimento sa pagkatuto:** Basahin ang mga work item ng kasalukuyang iteration sa isang test
project. Suriin ang pagpili ng organisasyon at project bago ang bawat kahilingan;
huwag isama ang mga update sa work item at pagpapatakbo ng pipeline sa unang eksperimento.

Suriin ang pag-install, compatibility sa patakaran ng organisasyon, pagpapatakbo ng tool, at
`2026-07-28` suporta para sa lokal o remote na server na pipiliin mo.

### 5. MarkItDown MCP Server

**Dokumentado:** Inilalarawan ng
[MarkItDown MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
ang `convert_to_markdown(uri)` at nagbababala na ang server ay inilaan para sa
lokal na paggamit kasama ng mga pinagkakatiwalaang lokal na agent. Ang Python package nito ay `markitdown-mcp`.

**Eksperimento sa pagkatuto:** Mag-convert ng isang maliit na sintetikong dokumento, pagkatapos ay ihambing
ang mga heading, table, link, at nilaktawang nilalaman sa orihinal. Limitahan ang lokal na
file access at mga papalabas na URL; huwag i-mount ang iyong home directory o magsumite ng
mga kumpidensyal na dokumento. Ang opsyonal na OCR o pagproseso gamit ang modelo ay may karagdagang
dependency at implikasyon sa paghawak ng data.

Suriin ang pag-install, katapatan ng conversion, kaligtasan ng HTTP deployment, at suporta sa modernong
protocol bago gamitin. Ang sinusuportahang format ay hindi garantiya ng conversion
nang walang nawawala.

### 6. Integrasyon ng Microsoft SQL

**Dokumentado:** Inililista ng
[project directory ng Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
ang Microsoft SQL at nagli-link sa [setup ng SQL MCP](https://aka.ms/sql/mcp).
Hindi ito mapagpapalit sa namespace ng Azure MCP para sa pamamahala ng Azure SQL resource.
Huwag ipagpalagay na sinusuportahan ang anumang data query batay sa isang server-list tool.

**Eksperimento sa pagkatuto:** Gumamit ng lokal na sintetikong database at isang read-only na database
identity. Suriin ang mga nabuong query at ipatupad ang mga row limit at timeout sa
hangganan ng data access. Huwag magkonekta gamit ang production connection string o pahintulutan
ang mga pagbabago sa schema para lamang subukan ang pag-query sa natural na wika.

Suriin ang pag-install, koneksyon sa database, kawastuhan ng nabuong SQL,
pagpapatupad ng read-only, at suporta sa `2026-07-28` sa iyong environment.

### 7. Playwright MCP Server

**Dokumentado:** Inilalarawan ng
[Playwright MCP README](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
ang browser automation gamit ang mga accessibility snapshot at tinutukoy ang
package bilang `@playwright/mcp`.
Ibinubukod din nito ang mga MCP workflow sa Playwright CLI at skills.
Ang accessibility snapshot ay kumakatawan sa mga accessible na elemento ng isang page at sa kanilang
mga ugnayan bilang structured data.

**Eksperimento sa pagkatuto:** Gumamit ng disposable na browser profile at lokal na test page.
Suriin ang page, bumuo ng test, at magpatakbo ng mga assertion laban sa page na iyon.
Iwasan ang mga browser profile na naka-sign in, pagsusumite ng panlabas na form, at mga download.
Hindi pinagkakatiwalaan ang mga tagubilin sa page; ang browser tooling ay hindi awtomatikong sandbox.

Suriin ang paglunsad, asal ng browser, mga nabuong test, audit logging, mga epekto sa produktibidad,
at suporta sa modernong protocol para sa bersyong ginagamit mo.

### 8. Microsoft Dev Box MCP Server

**Dokumentado:** Inililista ng
[project directory ng Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
ang Microsoft Dev Box at itinuturo ang `@microsoft/devbox-mcp`.

**Eksperimento sa pagkatuto:** Suriin ang mga available na operasyon at tukuyin ang isang
kahilingan para sa imbentaryo lamang. Ang paggawa o muling pag-configure ng mga development environment
ay maaaring magkaroon ng gastos at nangangailangan ng tahasang authorization.

Suriin ang pag-install ng package, imbentaryo ng tool, access sa serbisyo, suporta sa protocol,
at mga resulta ng pamamahala ng environment. Ang metadata ng directory ay nagpapatunay ng isang
sanggunian, hindi ng isang napatakbong integrasyon.

### 9. Microsoft Foundry MCP Server

**Dokumentado:** Sinasabi ng
[abiso sa experimental na repository](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
na luma na ang dating implementation at itinuturo ang
[preview ng remote Foundry MCP Server](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Huwag i-install ang lumang Git-based na experimental command bilang kasalukuyang quickstart.

**Eksperimento sa pagkatuto:** Basahin ang kasalukuyang dokumentasyon ng serbisyo, tukuyin ang isang
read-only na operasyon sa catalog, at tiyakin ang mga kinakailangan sa tenant at pahintulot.
Ang mga model deployment, evaluation, at index update ay maaaring gumamit ng mga binabayarang resource
o magbago ng estado ng serbisyo; huwag isama ang mga ito sa unang connection test.

Suriin ang availability ng preview para sa iyong account, authenticated na pagpapatakbo, rebisyon ng protocol,
kalidad ng workflow, at pagiging angkop sa production bago ito gamitin.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Dokumentado:** Inililista ng
[project directory ng Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
ang [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
bilang lokal na integrasyon para sa developer na gumagawa ng mga Microsoft 365 app at agent.

**Eksperimento sa pagkatuto:** Magsimula sa isang sintetikong manifest at suriin ang
kasalukuyang workflow ng publisher para sa validation at development. Ihiwalay ang lokal na
mga pagbabago sa project sa mga operasyon ng tenant; huwag mag-upload ng data ng organisasyon o
magbigay ng malawak na mga pahintulot sa Microsoft Graph para sa isang sample.

Suriin ang mga pangalan ng tool, asal ng manifest validation, integrasyon ng tenant, at suporta sa
`2026-07-28` para sa napili mong release.
Hindi sapat na ebidensya para sa mga pahayag na iyon ang sanggunian sa directory lamang.

## Itala ang isang eksperimento sa compatibility

Para sa bawat server na pipiliin mong subukan, itala ang eksaktong release o commit, pinagmulan
ng package, runtime, bersyon ng client, transport, authentication scope, at timestamp.
Para sa modernong protocol, kunin ang aktuwal na `server/discover` response at tiyaking
ini-aanunsyo nito ang nilalayong bersyon. Itala ang kasunod na listahan ng tool at
isang awtorisadong read-only na resulta bilang magkakahiwalay na pagsusuri.

Sa Streamable HTTP, suriin ang mga version at routing header para sa bawat request na inilalarawan
sa [transport specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Huwag mapagkamalang modernong discovery ang isang web GET, matagumpay na pag-sign in, client-side na version setting, o
legacy na handshake. Alisin ang mga credential, token, at
personal na data sa ebidensya.

Kung hindi mapatakbo ang isang hakbang, itala iyon at ibigay ang dahilan. Kung napapatakbo ito
ngunit nabigo, itala ang kabiguan at naobserbahang response; huwag itong tawaging tagumpay
o ipagpalagay na sira ang buong serbisyo. Limitahan ang mga konklusyon sa nasubukang
release, host, transport, at operasyon.

## Subukan ang paghahambing batay sa mga sanggunian

1. Piliin ang Microsoft Learn MCP Server at Playwright MCP Server sa itaas. Buksan ang bawat
   README ng publisher at tukuyin ang isang gawaing inilalarawan nito.
2. Para sa bawat gawain, isulat ang data na maaaring ma-access ng server at kung
   mayroon itong maaaring baguhin. Halimbawa, maaaring makipag-ugnayan ang browser automation sa
   mga page; gumamit ng disposable na profile sa halip na account na naka-sign in.
3. Piliin ang mas angkop para sa paghahanap ng artikulo tungkol sa API, at ipaliwanag kung ano pa ang dapat
   suriin bago ito ikonekta sa iyong host.

**Suriin:** Ang mga dokumentadong search at fetch tool ng Microsoft Learn ay angkop para sa
pagkuha ng artikulo; ang Playwright ay inilaan para sa browser automation. Hindi pinatutunayan ng
paglalarawan sa sanggunian o ng paghahambing na ito ang bersyon ng protocol o
mga pahintulot ng server sa iyong environment.

## Mga karagdagang pagsasanay

1. Ihambing ang dalawang integrasyon para sa isang gawain. Ipaliwanag kung alin ang nangangailangan ng mas kaunting access at
   kung anong ebidensya mula sa sanggunian ang sumusuporta sa pagpili.
2. Magdisenyo ng workflow na may tatlong server at hiwalay na hangganan ng pag-apruba bago
   ang bawat pagsulat. Gumamit ng mga lokal na stub sa halip na aktuwal na panlabas na pagsusulat.
3. Sukatin ang isang read-only na workflow laban sa manu-manong baseline. Itala ang gawain,
   laki ng sample, error rate, at oras sa halip na ipagpalagay na tumaas ang produktibidad.
4. Patakbuhin ang [mga lokal na scenario](samples/python/README.md), pagkatapos ay ipaliwanag kung bakit
   hindi pinatutunayan ng mga pumasa nitong test ang compatibility ng anumang panlabas na server.

## Buod at mga susunod na hakbang

Pumili ng mga integrasyon ayon sa gawain, suriin ang kanilang publisher at mga hinihinging pahintulot,
at hiwalay na suriin ang compatibility at pagpapatakbo para sa iyong environment.

Bumalik sa [Mga aral mula sa maagang paggamit](README.md), o magpatuloy sa
[Module 10: Bumuo ng mga MCP workflow](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->