# Praktikal na pagpapatupad

[![Bumuo, sumubok, at mag-deploy ng mga MCP application](../../../translated_images/tl/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Gamitin ang source sa ibaba na may partikular na bersyon kapag mas lumang SDK syntax ang ipinapakita sa video.

Ginagawang mga gumaganang tool, resource, prompt, at
client ng kabanatang ito ang mga konsepto ng MCP. Magsimula sa isang lokal na halimbawa, subukan ang asal nito sa protocol, at pagkatapos ay
isaalang-alang ang mga karagdagang kontrol na kailangan para sa remote deployment.

Ang araling ito ay nakabatay sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Katamtaman. **Tinatayang oras ng pagsasanay:** 60–120 minuto,
hindi kasama ang setup, mga download, at cloud provisioning.

## Bago magsimula

Tapusin muna ang mga aralin tungkol sa [pagsubok](../03-GettingStarted/08-testing/README.md) at
[deployment](../03-GettingStarted/09-deployment/README.md) .
Dapat ay kaya mong magpatakbo ng lokal na server, gumamit ng client para tumawag ng tool, at
ipaliwanag kung bakit kailangan ng authentication at authorization ang remote access. Pumili ng
isang wikang nababasa mo; hindi mo kailangang i-install ang bawat runtime.

Ang **SDK** (software development kit) ay isang hanay ng mga library para sa pagbuo ng
software. Ang **stdio** (standard input/output) ay nagbibigay-daan sa client na makipagpalitan ng mga mensahe
sa prosesong sinisimulan nito. Ang **cache** ay nag-iimbak ng resulta para posibleng magamit muli;
sinasabi ng cache metadata sa client kung maaari nitong gamitin muli ang resulta at kung gaano katagal. Ang
**gateway** ay nasa pagitan ng client at server at maaaring magsuri o magruta ng mga network
request.

## Mga layunin sa pagkatuto

Sa pagtatapos ng araling ito, magagawa mong:

- Magpatupad ng mga feature ng MCP gamit ang isang opisyal na SDK.
- Mag-debug at sumubok ng aktuwal na interaksiyon ng client at server.
- Bumuo ng mga tool, resource, at prompt na magagamit muli.
- Magdisenyo ng workflow na pinagsasama ang ilang tool.
- Ipaliwanag ang pagination, paghawak ng pagkabigo, at mga hangganan ng remote deployment.

## Pagsasanay: pumili ng isang halimbawa

1. Pumili ng isang row at sundin ang mga tagubilin nito para sa setup at pagsubok. Ang Python ay
   isang kapaki-pakinabang na panimulang punto kung gusto mong makita nang magkasama ang server at client.
2. Hanapin ang isang nakarehistrong tool at sundan ang mga input nito sa pagtawag ng client
   hanggang sa resulta. Pagkatapos, maghanap ng resource o prompt, kung mayroon nito ang halimbawang iyon.
3. Magpatakbo ng pagsusuri para sa di-wastong input sa mga test ng halimbawa. Tukuyin kung ang
   pagkabigo ay error sa validation, error sa tool, o problema sa koneksyon.
4. Bumalik dito para sa pagsasanay at pagsusuri ng kaalaman sa ibaba.

Gumagamit ng mga PowerShell command ang mga README ng halimbawa; patakbuhin ang mga ito mula sa mga nakasaad na
directory. Nag-iiba ang setup at mga dependency ayon sa wika.

| Halimbawa | Target na SDK | Target na runtime | Pokus |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | HTTP server at lokal na Aspire orchestration |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Spring integration at mga hangganan ng provider |
| [JavaScript](samples/javascript/README.md) | Modular na server/client `2.4.0` | Node.js `26.14.0` | Completion tool, resource template, mga event |
| [TypeScript](samples/typescript/README.md) | Modular na server/client `2.4.0` | Node.js `26.14.0` | Katumbas na bersyong may mga type at mga ibinabahaging protocol test |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Mga tool, resource, prompt, kumpletong client |
| [Pagination](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Mga pahina ng katalogo na may limitasyon at mga na-validate na cursor |
| [Caching](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` at `cacheScope` mga pahiwatig, cache mode, mga ibinabahaging store |

Mga target sa validation ang mga ito, hindi pangakong sinusuportahan ng bawat external na host o
service ang rebisyong ito. Magkaiba ang mga numero ng bersyon ng SDK release at ng mga rebisyon ng
protocol. Sundin ang sariling setup at ebidensya ng bawat halimbawa.

Gumagamit ang mga completion tool sa Node at Python ng `demo-model` at mga kunwaring tugon.
Hindi sila tumatawag ng provider o nagpapatunay ng aktuwal na kalidad ng modelo, latency, o paggamit ng
token. Nag-iinject ang mga test ng mga hangganan ng provider kung naaangkop; ang mga live na cloud call
ay nananatiling magkakahiwalay na pagsusuri.

Mga opisyal na sanggunian:

- [Pangkalahatang-ideya ng SDK](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Kasalukuyang espesipikasyon](https://modelcontextprotocol.io/specification/2026-07-28/)

## Ipatupad ang mga primitive ng server

**Mga resource** ay naglalantad ng konteksto sa pamamagitan ng mga URI. Ilista ang mga resource o resource template,
pagkatapos ay basahin ang isang partikular na URI. Inilalantad ng halimbawa sa Python ang `models://` at isang
`greeting://{name}` template. Kailangan pa rin ng authorization para sa access sa resource kapag
hindi pampubliko ang data.

**Mga prompt** ay nagbibigay ng mga mensaheng magagamit muli na maaaring iharap ng isang application sa isang
modelo. Ang Python `review_code` prompt ay naglalagay ng ibinigay na code sa isang
kahilingan sa review; hindi nito pinapatakbo ang code o isinasagawa mismo ang review.

**Mga tool** ay naglalantad ng mga operasyong maaaring tawagin na may mga input schema. Maaaring magmungkahi ang isang modelo ng
pagtawag, ngunit ang host ang kumokontrol sa pagpapatupad, pag-apruba ng user, at access. I-validate
ang mga argumento, pahintulutan ang hinihinging operasyon, at magbalik ng nakikitang error kapag
nabigo. Ang schema validation lamang ay hindi nagpapahintulot sa isang aksyon.

Basahin ang naka-link na source sa halip na kopyahin ang mga lumang fragment ng `.tool(...)`, initialization,
o callback mula server patungong client. Gumagamit ang mga halimbawa sa Node ng modular na SDK
registration at ng makabagong `serveStdio` entrypoint. Pinipin ng Python client
ang rebisyon at tahasang ipinapadala ang discovery, kaya naiiwasan ang synthetic na
pinned-discovery cache ng SDK nito.

## Subukan ang asal ng protocol

Hindi ginagamit ng makabagong protocol ang `initialize`,
`notifications/initialized`, o `Mcp-Session-Id`. Bawat request ay may dalang
bersyon at metadata ng client. Ipinapatupad ng mga server ang `server/discover`, ibinabalik ang
metadata ng server, at tinatanggihan ang mga hindi suportadong rebisyon.

Nagpapasimula ang mga test ng mga totoong client at server. Ang ilan ay nagpapalitan ng mga mensahe sa pagitan ng
mga proseso sa pamamagitan ng stdio; ang iba naman ay nagpapadala ng mga HTTP request sa isang loopback address, na
nananatili sa sarili mong makina. Sinusuri rin ng ilang test ang mga orihinal na mensahe,
kabilang ang uri ng resulta at cache metadata, sa halip na ang naka-format na display lamang ng
Inspector.

Ini-install ng shared suite ng Node ang parehong baryante ng wika, binubuo ang TypeScript,
at tumatakbo nang isang beses mula sa JavaScript. Inilulunsad din ng Python suite ang mga programang pang-pagination
at caching. Sundin ang mga README ng mga ito para sa eksaktong mga command.

Huwag maglagay ng mga log sa stdout para sa mga stdio server. Suriin ang sanhi ng pagkabigo bago subukang muli;
ang muling pagsubok ng write nang walang application operation key at reconciliation ay maaaring
umulit sa side effect nito. Ang operation key ay isang identifier na ginagamit ng application
upang makilala ang mga muling pagsubok ng parehong write; dapat itong suriin at itala ng server
para gumana ang proteksyong iyon. Ang reconciliation ay nangangahulugang pagsuri kung ang
write ay nagkabisa na bago magpasya kung ano ang susunod na gagawin. Para sa mas malalaking
listahan, sundin ang [pagsasanay sa pagination](pagination/README.md).

## Setup ng Inspector CLI

Ang Inspector ay isang opsyonal na tool para sa pagpapadala ng mga request sa isang MCP server; hindi ito
kailangan ng mga test ng halimbawa. Sundin ang [mga tagubilin sa pagbuo mula sa source](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
upang buuin ang Inspector `2.18.0`, pagkatapos ay itakda ang CLI path sa PowerShell:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Bumalik sa napiling directory ng halimbawa at patakbuhin ang mga nakadokumentong CLI command nito.
Palaging tukuyin ang `--protocol-era modern`: kung hindi, ang mga ad-hoc command ay magde-default sa
legacy. Ang `--connect-timeout 15000` ay tumatanggap ng mga millisecond. Gumamit ng isang variadic na
`--tool-arg` opsyon para sa ilang `key=value` argumento.

Binubuo nito ang CLI, hindi ang interactive na web application. Gumamit lamang ng
hindi sensitibong sample data, at suriin ang mga dependency bago gumamit ng pribadong data.

## I-secure ang isang remote deployment

Umaasa ang mga lokal na stdio halimbawa sa pinagkakatiwalaang paglulunsad ng proseso. Ang paglalagay ng isa sa likod ng
network listener ay hindi awtomatikong nagdaragdag ng authentication o authorization.
Para sa Streamable HTTP, bawat request ay nangangailangan ng katugmang `Mcp-Method` at, kung
kinakailangan, mga `Mcp-Name` header. Dapat panatilihin ng gateway ang body at kinakailangang
metadata, i-validate o ipasa ang naaangkop na authentication challenge, at
huwag muling ipakilala ang inalis na session-ID o ang legacy na `/sse` flow.

Ang Azure API Management ay isang halimbawa ng gateway. Maaari itong magpatupad ng mga patakaran at
limitahan ang rate ng mga request, ngunit dapat pa ring suriin ng server kung ang token ay inilabas
para rito at kung maaaring isagawa ng tumatawag ang hinihinging operasyon. Huwag direktang ipasa ang
token na para sa ibang resource sa isang downstream service.
Alisin ang mga credential at sensitibong request body mula sa mga log.

Gamitin ang pagsasanay sa deployment na ito matapos pumasa ang lokal na halimbawa:

1. Piliin ang HTTP halimbawa at idokumento ang aktuwal na port, endpoint, at runtime nito.
2. I-package ang kasalukuyang source, hindi ang isang lumang external na template na ipinapalagay na
   tugma sa protocol. Panatilihin ang mga secret sa secret store ng platform.
3. I-configure ang HTTPS at authorization bago buksan ang pampublikong access. Suriing
   ang token ay para sa server na ito at ibinibigay lamang ang mga pahintulot na
   kailangan ng tumatawag.
4. I-configure ang paghawak ng gateway sa request/header at mga limitasyon sa laki ng request,
   oras ng pagpapatupad, at mga rate.
5. Mula sa isang totoong SDK client, i-verify ang discovery at isang pinahihintulutang operasyon sa pamamagitan ng
   gateway. I-verify rin na nabibigo ang mga request na may nawawalang token, maling audience, hindi sapat na
   pahintulot, at magkasalungat na method/name header.
6. Subukan ang cleanup, pag-rotate ng credential, at observability nang hindi nagla-log ng
   mga token o hilaw na pribadong nilalaman.

Hindi kino-configure ng mga lokal na halimbawa ang isang remote deployment, identity provider,
o gateway policy. I-verify ang bawat isa nang hiwalay bago maglantad ng service.
Maaaring magkaroon ng gastos sa pag-provision ng mga resource; gumamit ng test subscription at linisin
ang mga resource.

Tingnan ang [espesipikasyon ng authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
at [mga aralin sa seguridad](../02-Security/README.md) bago mag-deploy.

## Pagsasanay

Magdisenyo ng workflow para sa isang problema sa iyong domain:

1. Tukuyin ang tatlo o apat na kapaki-pakinabang na operasyon at ang mga pahintulot na kailangan ng mga ito.
2. Iguhit kung paano nakikipag-ugnayan ang host, model provider, MCP client, at server.
3. Ipatupad ang isang operasyon gamit ang aktuwal na SDK pattern ng isang halimbawang maaaring patakbuhin.
4. Magdagdag ng prompt na naglalarawan kung paano ito gamitin nang hindi nagbibigay ng dagdag na awtoridad.
5. Subukan ang matagumpay na pagpapatupad, di-wastong input, pagtanggi, at paulit-ulit na request.
6. Magpasya kung aling state ang nangangailangan ng tahasang handle, expiry, o operation key.

## Suriin ang iyong pagkaunawa

1. Ano ang pagkakaiba ng tool, resource, at prompt?
2. Bakit hindi sapat ang schema validation lamang upang pahintulutan ang pagtawag ng tool?
3. Ano ang dapat gawin ng client sa isang pagination cursor?

**Sagot:** Nagsasagawa ng operasyon ang tool, nagbibigay ng konteksto ang resource, at
nagbibigay ng mga mensaheng magagamit muli ang prompt. Hiwalay na nagpapasya ang authorization kung
maaaring isagawa ng tumatawag ang operasyon. Ibalik ang cursor nang hindi binabago hanggang
sa wala nang ibalik na susunod na cursor ang server.

## Buod at mga susunod na hakbang

Nasundan mo ang isang lokal na operasyon ng MCP at napag-isipan kung ano ang nagbabago sa hangganan ng
network. Magpatuloy sa [pagination](pagination/README.md) at
[caching](caching/README.md) para sa mga nakatuong opsyonal na pagsasanay, pagkatapos ay ilapat ang
iyong natutuhan sa
[mga pinakamahusay na kasanayan](../08-BestPractices/README.md) at
[mga case study](../09-CaseStudy/README.md). Para sa mas malalim na opsyonal na sangay, tingnan ang
[mga advanced na paksa](../05-AdvancedTopics/README.md).

**Nakaraang aralin:** [Pag-deploy ng mga MCP server](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->