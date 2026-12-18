# Audit ng pagpapatunay sa kurikulum ng MCP

> **Makasaysayang batayan, Disyembre 2, 2026:** Pinananatili ng bahagyang ulat na ito ang
> mga orihinal na snapshot ng audit at mga kinalabasan ng sample; hindi ito ulat ng kasalukuyang
> katayuan ng migration o sertipikasyon ng seguridad. Tingnan ang
> [ulat ng remediation](./REMEDIATION_REPORT.md) para sa mga sumunod na pagbabago, kasalukuyang saklaw ng
> beripikasyon, at mga natitirang hadlang. Inihahatid nang hiwalay ang kasamang ulat na ito sa
> PR [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> kailangang maisama ang PR na iyon upang gumana ang kaugnay nitong link.
>
> **Pagwawasto, Disyembre 3, 2026:** Nalaman sa pagsisiyasat ng koordinadong audit sa
> aktuwal na estado ng bawat tala na may
> **184 na bukas na alerto** (21 kritikal, 45 mataas, 96 katamtaman, 22 mababa) at isang katamtamang
> alertong naayos na noong Oktubre 23, bago ang audit na ito. Kinumpirma ng isang hiwalay at
> pahinang query ang mga estadong ito. Tama ang banner na nagsasaad ng 184 na alerto; hindi nangangahulugan ang
> 185 ibinalik na tala na may 185 bukas na alerto. Walang pagsasara ng alerto sa live na sistema ang
> ikinredito sa mga iminungkahing patch. Pinananatili sa ibaba ang mga orihinal na bilang
> bilang makasaysayang ulat, hindi bilang itinamang kabuuan ng kasalukuyang estado; tingnan ang
> [ulat ng remediation](./REMEDIATION_REPORT.md) para sa pinal na pagtutugma.
> Mga na-dismiss na alerto ng Dependabot
> mga bukas na alerto ng code-scanning, at mga advisory ng repository ay nagbalik lahat ng
> sero; hindi pinatutunayan ng mga bilang na ito ang saklaw ng scanner. Nagbalik ang secret scanning ng
> HTTP 404, at nagbalik ang mga setting ng seguridad ng HTTP 403/404, kaya hindi
> pa beripikado ang mga ito **HINDI BERIPIKADO**. Hindi pa isinasara sa live na sistema ang mga alerto sa pamamagitan ng mga patch sa mga bukas na PR.

## Buod na ehekutibo

**Katayuan: bahagyang ulat; hindi sertipikasyon ng seguridad.** Nagsimula ang audit na ito sa
`main` noong `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` Disyembre 2,
2026. Hindi isinama ang mga nabuong salin at isinaling larawan.
Tumutukoy ang mga paglalarawan ng pag-aayos sa mga inihandang pull request, hindi sa mga pagbabagong na
merge sa `main`.

Nananatili pa rin ang kasalukuyang espesipikasyon sa **2026-07-28**. Ilan sa mga sinubok na halimbawa
ang gumagamit ng rebisyong iyon; walong sinubok na JavaScript/at TypeScript server pa rin ang nakikipagkasundo sa
2025-11-25. Mga halimbawa ito ng legacy compatibility, hindi mga implementasyon ng kasalukuyang protocol.
mga implementasyon.

Parehong naglalaman ang mga GitHub snapshot na may pagination ng **185 bukas na alerto ng Dependabot**.
Walang alertong na-dismiss, walang pull request na na-merge, at walang lihim na
ini-rotate. Hindi ma-access ang secret scanning; hindi pinatutunayan ng walang laman na tugon ng alerto ng code-scanning
na sinasaklaw ng CodeQL ang repository.

| Kalubhaan | Bukas bago | Bukas pagkatapos | Bagong wala na sa orihinal na saklaw sa lokal na pagsusuri | Malinis na sa na-audit na main | Apektado pa rin o hindi pa na-upgrade sa lokal na pagsusuri |
|---|---:|---:|---:|---:|---:|
| Kritikal | 21 | 21 | 4 | 2 | 15 |
| Mataas | 45 | 45 | 36 | 0 | 9 |
| Katamtaman | 97 | 97 | 89 | 1 | 7 |
| Mababa | 22 | 22 | 20 | 0 | 2 |
| Kabuuan | 185 | 185 | 149 | 3 | 33 |

Mga bilang ito ng **mga alertong indibidwal**, hindi ng mga natatanging kahinaan. Ang lokal na
paghahambing ng saklaw ay hindi katumbas ng mga resolusyon ng GitHub, bagong komprehensibong pag-scan sa mga advisory,
o patunay ng pagiging mapagsasamantalahan. Hindi magbabago ang mga bilang ng GitHub hangga't hindi
ini-merge ng mga tagapangasiwa ang mga naaangkop na pagbabago at muling kinakalkula ng GitHub ang mga alerto.

Naglalaman ang pinaghihigpitang kasamang ulat ng Alert Register na may 185 hilera, ang orihinal
at panghuling paghahambing ng bersyon, mga identifier ng advisory, mga pangkat ng pag-aayos, mga indibidwal na
hadlang, at kumpletong imbentaryo. Sadyang hindi
isinama sa pampublikong repository ang mga hilaw na authenticated na export ng alerto at **mga redaktadong posibleng lihim
na ito**, alinsunod sa [SECURITY.md](./SECURITY.md).
Nananatili ang kasamang ulat at ebidensiya ng mga command kasama ng sesyon ng audit.

## Batayan

Sinuri ang mga opisyal na mapagkukunan noong **2026-12-02 UTC**. Ang bersyon ng package ay hindi
bersyon ng protocol, at hindi patunay na nabubuo ang isang sample ang anunsyo ng release.

| Kumponente | Pinakabagong matatag na bersyong nakita | Pinagmulan at kwalipikasyon |
|---|---|---|
| Espesipikasyon ng MCP | 2026-07-28 | [Espesipikasyon](https://modelcontextprotocol.io/specification), [release](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Walang mas bagong release o RC sa kumpletong kasaysayan ng release na may pagination; nauna ang 2026-07-28-RC sa pinal na release. |
| Python `mcp` | 2.3.0 | [Opisyal na release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 o mas bago. |
| Hating TypeScript SDK | 2.4.0 | [Opisyal na release](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); magkakahiwalay ang mga package ng client, server, core, at server-legacy. Ang release ng Node adapter ay 2.1.2. |
| Monolitikong TypeScript `@modelcontextprotocol/sdk` | 1.32.2 | [Opisyal na release](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Huwag mag-install ng hindi umiiral na monolitikong SDK 2.4.0. |
| C# `ModelContextProtocol` | 2.4.0 | [Opisyal na release](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Hindi pa beripikado rito ang runtime execution. |
| Java SDK | 2.2.0 | [Opisyal na release](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Opisyal na release](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Magkaiba ang mga numero ng bersyon ng Spring AI at ng pinagbabatayang Java SDK. |
| Rust `rmcp` | 3.12.1 | [Opisyal na release](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Wala | Walang nahanap na sinusubaybayang Go dependency manifest sa mga na-audit na English module. |
| MCP Inspector | release 2.17.0 | [Opisyal na release](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Iniulat ng naka-configure na npm mirror ang 2.16.0; HINDI BERIPIKADO ang pagkakapantay-pantay ng publikasyon at pagpapatakbo ng Inspector 2.17.0 **HINDI BERIPIKADO**. |
| Awtorisasyon | 2026-07-28 | [Mga opisyal na kinakailangan sa awtorisasyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Pinakamahuhusay na kasanayan sa seguridad | 2026-07-28 | [Opisyal na gabay sa seguridad](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Rehistro ng mga Alerto

May isang hilera ang pinaghihigpitang rehistro para sa bawat live na alerto, kasama ang pinagmulan,
numero, GHSA/CVE, kalubhaan at ibinigay na marka ng CVSS, package, ecosystem, manifest,
module, apektadong saklaw, nilagyang bersyon ng patch, ugnayan at saklaw ng dependency,
PR ng Dependabot, edad sa mga araw ng UTC, mga batayang bersyon, mga pinal na bersyon, at disposisyon.
Nilalagyan ng **HINDI BERIPIKADO**, ang mga nawawalang field; hindi hinuhulaan ang mga ito.

Kasama sa export ang lahat ng pahina ng mga bukas at na-dismiss na alerto ng Dependabot, mga bukas na
alerto ng code-scanning, at mga advisory ng repository. Ito ang ibinalik ng dalawang snapshot:

| Pinagmulan | Nakitang resulta |
|---|---|
| Mga bukas na alerto ng Dependabot | 185: 179 npm, 2 pip, 4 Rust |
| Mga na-dismiss na alerto ng Dependabot | 0 |
| Mga bukas na alerto ng code-scanning | 0; hindi beripikado ang pagpapagana ng scanner at saklaw ng mga wika |
| Mga bukas na alerto ng secret-scanning | **HINDI BERIPIKADO: HTTP 404**, naka-disable o hindi ma-access |
| Mga advisory ng seguridad ng repository | 0 |
| Mga bukas na PR ng Dependabot | 0; walang PR ng Dependabot na susuriin o imi-merge |

Luma na ang tatlong live na alerto kumpara sa mga na-audit na `main` lockfile. Itinatala ng
pinaghihigpitang apendiks ang eksaktong ebidensiya at nagrerekomenda ng muling pagkalkula bago
isaalang-alang ang `inaccurate` pag-dismiss. Hindi ibinilang ang mga ito bilang bahagi ng mga pag-aayos na ito.
May nakatalagang tungkulin ng may-ari, tahasang hadlang, at pansamantalang mitigasyon ang iba pang hindi pa nareresolbang pangkat;
walang indibidwal na may-ari na itinalaga ng repository.

### Mga inihandang pull request

| Saklaw | Pull request | Bilang ng orihinal na alertong indibidwal na bagong natugunan | Mga limitasyon |
|---|---|---:|---|
| Module 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Pumasa ang lahat ng 12 auth test; hindi ito pahayag na malinis ang npm audit. |
| Module 03 npm at mga calculator | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Bumagsak ang dalawang placeholder test command; nahahadlangan ang malinis na pag-install ng basic-host; hindi pa kumpleto ang migration ng legacy SDK. |
| Mga lock ng Module 10 lab | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Inalis din ang dalawang naulilang entry ng lock na na-patch na noon; hindi isinagawa ang mga panlabas na aksyon sa/Git desktop. |

Ginamit ang resolusyon ng native na package manager. Pinanatili ang mga umiiral na SHA512 integrity value
para sa mga hindi binagong npm artifact. Pinananatili ng mga Python lock ang orihinal nilang
pampublikong URL at hash ng artifact; tumutugma ang mga dependency graph nito sa native na `uv`
muling pagbuo. Hindi sinadyang magpasok ng mga URL ng registry na partikular sa mirror.
Walang netong pagbabago sa dependency ng Module 04: hindi nalutas ng sinubukang update
ang mga natitira nitong alerto.

## Imbentaryo

Naglalaman ang static na imbentaryo ng **77 kandidato para sa sample/na ugat ng lab** at **46
mga dependency manifest** sa mga module 00 hanggang 12. May ilang ugat na mga araling umbrella
o lab na may naka-embed na code; hindi ito pahayag na may 77 magkakahiwalay na mapapatakbong
application o kumpletong talaan ng bawat fenced snippet.

<!-- audit:inventory-summary -->

| Nakitang uri | Mga kandidatong ugat |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/mga naka-embed na snippet | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

Ibinibigay ng pinaghihigpitang imbentaryo ang mga hiniling na field sa bawat ugat: module, path,
wika, idineklarang runtime, deklarasyon ng MCP SDK at nalutas na bersyon kung
mayroon, mga binanggit at nakitang bersyon ng protocol, mga palatandaan ng transportasyon, katayuan ng pagsusuri sa
auth, pagtukoy sa test, katayuan ng pagsusuri sa README/sa hakbang ng pagpapatakbo, at bilang ng mga alerto ayon sa kalubhaan
Keyword match ang mga ito at hindi patunay ng wastong asal ng awtorisasyon
o transportasyon.

### Mga pin at pasya sa compatibility

- Naresolba sa SDK 2.4.0 ang mga kasalukuyang modular na TypeScript package sa auth sample;
  tugma rito ang mga saklaw ng bersyon sa manifest.
- Legacy pa rin ang mga sinubok na halimbawa ng monolitikong SDK 1.x. Panatilihin ang mga label ng mga ito hanggang
  magkasabay na mailipat ang mga import, API, manifest, client, at pagsusuri ng protocol; hindi sapat ang
  pagpasa lamang sa TypeScript build.
- Pinangangalagaan ng Python `<2` cap sa case study ang compatibility ng Chainlit/sa Semantic Kernel
  Compatibility. Pumasa ang bagong constrained na resolusyon `pip-audit`. Ang pag-aalis sa
  cap nang hindi sinusubukan ang integration ay **HINDI BERIPIKADO**.
- Rust `rmcp` Nahuhuli sa matatag na 3.12.1 ang mga deklarasyong 2.1.0. Nahuhuli naman sa 2.1.0 ang mga Java halimbawang gumagamit ng Spring
  AI 2.0.2. Kailangan ang mga nawawalang toolchain upang matiyak ang compatibility at remediation sa ilalim ng mga limitasyong iyon; walang hindi nasubok na major upgrade na inilapat.
  sa ilalim ng mga limitasyong iyon; walang hindi nasubok na major upgrade na inilapat.
- C# tumutugma ang mga deklarasyon sa baseng SDK na nakita sa 2.4.0, ngunit nananatiling
  HINDI BERIPIKADO ang pag-restore ng package, mga build, test, at pagpapatakbo ng protocol **HINDI BERIPIKADO**.
- May mas luma at prerelease na bahagi ng SDK ang mga dependency ng Inspector. Dahil sa
  pagkakaiba ng mirror, hindi matitiyak na na-install ang pinakabagong Inspector.

Kasama sa pinaghihigpitang apendiks ang indeks ng mga pin sa mga source line at mga pasya.
Hindi awtomatikong itinuturing na mahigpit na cap sa dependency ang mga pagbanggit sa teksto.

## Pagsunod sa espesipikasyon

Para sa **binanggit na ebidensiya**, ang mga katayuang nasa ibaba, hindi para sa bawat paglitaw sa
repository. Naiiba ang wastong dokumentasyon sa pagsunod ng runtime.

<!-- audit:conformance -->

| Kinakailangan | Pagtatasa | Ebidensiya sa file/at linya | Paglilinaw |
|---|---|---|---|
| Stateless na core at metadata ng request | Tama sa gabay; nananatili ang legacy code | `01-CoreConcepts/mcp-2026-07-28.md:73` | Pumasa ang pitong modernong Python discovery check; gumagamit pa rin ng legacy handshake ang walong sinubok na target ng JS/at TS. |
| Discovery at mga error sa bersyon | Tama sa gabay at sa sinubok na modernong subset | `01-CoreConcepts/mcp-2026-07-28.md:73` | Tinanggihan ng pitong target ang hindi sinusuportahang bersyon gamit ang -32022. |
| Mga routing header at inalis na GET/kakayahang ipagpatuloy | Tama sa gabay; HINDI BERIPIKADO ang iba pang HTTP sample | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Pumasa ang mga auth HTTP test; walang pahayag ng pagsunod sa HTTP sa buong repository. |
| Mga request at tugon ng input ng MRTR | Itinama ang maling halimbawa | `01-CoreConcepts/mcp-2026-07-28.md:106` | Gumagamit na ngayon ang halimbawa ng method/params at object schema; pinagtibay ang InputRequiredResult laban sa mga uri ng MCP 2.3.0. |
| Kinakailangang resultType | Idinagdag ang nawawalang paliwanag; tama ang sinubok na subset | `01-CoreConcepts/mcp-2026-07-28.md:135` | Kumpleto ang lahat ng naobserbahang matagumpay na modernong smoke response. |
| Inalis ang ping at logging/setLevel | Idinagdag ang nawawalang paliwanag | `01-CoreConcepts/mcp-2026-07-28.md:151` | Nakadokumento ang antas ng log sa bawat request; hindi lubusang sinubok ang kawalan ng mga method na ito. |
| Mga task at extension | Tama sa gabay; itinama ang mga label sa study guide | `01-CoreConcepts/mcp-2026-07-28.md:170` | Hindi lubusang naisagawa ang mga pang-eksperimentong integration ng Tasks. |
| Mga field ng cache at deterministikong listahan | Itinama ang hindi kumpletong paliwanag; naobserbahan sa sinubok na subset | `01-CoreConcepts/mcp-2026-07-28.md:144` | Sinuri ang mga modernong cacheable na smoke response; nanatiling pareho ang pagkakasunod-sunod ng paulit-ulit na listahan ng tool sa bawat proseso. |
| Error na -32602 para sa nawawalang resource | Tama sa gabay; HINDI BERIPIKADO ang saklaw ng runtime error | `01-CoreConcepts/mcp-2026-07-28.md:225` | Hindi ipinapahayag na nasubukan ang sangay para sa nawawalang resource sa bawat server. |
| 3.14 Sampling | Tamang abiso sa paghinto ng suporta at kapalit | `03-GettingStarted/14-sampling/README.md:4` | UNVERIFIED ang mga tawag sa kapalit na sinusuportahan ng provider kapag walang mga kredensyal. |
| 5.4 Roots | Tamang abiso sa paghinto ng suporta at kapalit | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Tahasan na hindi mekanismo ng pagkontrol sa access ang Roots. |
| 5.6 Sampling | Tamang abiso sa paghinto ng suporta at kapalit | `05-AdvancedTopics/mcp-sampling/README.md:4` | Pag-aayos/hindi lubusang naisagawa ang mga halimbawa ng provider. |
| Mga tahasang handle para sa magkakaibang tawag | Tama sa gabay; idinagdag ang paglilinaw tungkol sa pahintulot | `01-CoreConcepts/mcp-2026-07-28.md:93` | Nakadokumento ang pagkakaugnay sa tumatawag, pahintulot sa bawat operasyon, pag-expire, at pagbawi. |
| Host/client/server/terminolohiya ng modelo | Tama sa mga piling pangunahing depinisyon; UNVERIFIED ang pangkalahatang pagsusuri | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Gumagawa ang host ng mga bahagi ng client; hindi mismo bumubuo ng implementasyon ng MCP transport ang layunin ng modelo. |

<!-- /audit:conformance -->

Tinanggap ng pitong Python target ang discovery noong 2026-07-28 at tinanggihan ang hindi suportadong
bersyon na may `-32022`; nakipagnegosasyon naman ang walong JavaScript/TypeScript target sa halip para sa legacy
katumbas. May matatag na pagkakasunod-sunod ang mga inulit na `tools/list` kahilingan sa loob ng
bawat prosesong sinubukan. Hindi nito pinatutunayan ang pagkakasunod-sunod sa magkakaibang instance o ang lahat ng
sitwasyon sa conformance suite.

## Mga resulta ng sample

**PASS** sa ibaba ay nangangahulugang pumasa ang pinangalanang pagsusuri, hindi na pumasa ang bawat hiniling na
end-to-end na sitwasyon. **FIXED** tumutukoy sa naulit at naitama nang
depekto. **FAIL** nangangahulugang bumagsak ang isinagawang pagsusuri. **BLOCKED** nangangahulugang hindi kumpleto ang kinakailangang
saklaw. Kasunod ang kumpletong matrix para sa bawat root.

<!-- audit:sample-results -->

| Root | Mga isinagawang pagsusuri | Katayuan | Paglilinaw |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | Pumasa ang npm bundle | BLOCKED | Pumasa ang mga pagsusuri sa build/at install; hindi pa kumpleto ang buong sample/na saklaw ng integration |
| `03-GettingStarted/01-first-server/solution/dotnet` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/01-first-server/solution/java` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/01-first-server/solution/python` | Pumasa ang stdio (2026-07-28) | BLOCKED | Pumasa ang stdio smoke test; hindi ito buong pagpapatunay sa README/cloud/HTTP |
| `03-GettingStarted/01-first-server/solution/rust` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/01-first-server/solution/typescript` | Pumasa ang npm bundle; pumasa ang stdio (2025-11-25) | BLOCKED | Pumasa ang stdio smoke test; hindi ito buong pagpapatunay sa README/cloud/HTTP |
| `03-GettingStarted/02-client` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/02-client/solution/dotnet` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/02-client/solution/java` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/02-client/solution/python` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/02-client/solution/rust` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/02-client/solution/server` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/02-client/solution/typescript` | Pumasa ang npm bundle; pumasa ang stdio (2025-11-25) | BLOCKED | Pumasa ang stdio smoke test; hindi ito buong pagpapatunay sa README/cloud/HTTP |
| `03-GettingStarted/03-llm-client/solution/dotnet` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/03-llm-client/solution/java` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/03-llm-client/solution/python` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/03-llm-client/solution/rust` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/03-llm-client/solution/typescript` | Pumasa ang npm bundle; pumasa ang stdio (2025-11-25) | BLOCKED | Pumasa ang stdio smoke test; hindi ito buong pagpapatunay sa README/cloud/HTTP |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/05-stdio-server/solution/python` | Pumasa ang stdio (2026-07-28) | BLOCKED | Pumasa ang stdio smoke test; hindi ito buong pagpapatunay sa README/cloud/HTTP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Pumasa ang npm bundle; pumasa ang stdio (2025-11-25) | BLOCKED | Pumasa ang stdio smoke test; hindi ito buong pagpapatunay sa README/cloud/HTTP |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/06-http-streaming/solution/python` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/10-advanced/code/python` | Pumasa ang stdio (2026-07-28) | BLOCKED | Pumasa ang stdio smoke test; hindi ito buong pagpapatunay sa README/cloud/HTTP |
| `03-GettingStarted/10-advanced/code/typescript` | Bumagsak ang npm bundle | FAIL | Pumasa ang build; placeholder na bumabagsak ang idineklarang test |
| `03-GettingStarted/11-simple-auth/code/basic/python` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | Pumasa ang npm bundle | BLOCKED | Pumasa ang mga pagsusuri sa build/at install; hindi pa kumpleto ang buong sample/na saklaw ng integration |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | Pumasa ang npm bundle | BLOCKED | Pumasa ang mga pagsusuri sa build/at install; hindi pa kumpleto ang buong sample/na saklaw ng integration |
| `03-GettingStarted/11-simple-auth/solution/python` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/11-simple-auth/solution/typescript` | Pumasa ang npm bundle | BLOCKED | Pumasa ang mga pagsusuri sa build/at install; hindi pa kumpleto ang buong sample/na saklaw ng integration |
| `03-GettingStarted/14-sampling/code/python` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/14-sampling/solution/python` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | Bumagsak ang npm bundle | FAIL | Pumasa ang build; placeholder na bumabagsak ang idineklarang test |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | Bumagsak ang npm bundle | BLOCKED | Naantala ang malinis na pag-install dahil hindi available ang kinakailangang artifact mula sa mirror |
| `03-GettingStarted/samples/csharp/src` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/samples/java/calculator` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/samples/javascript` | Pumasa ang npm bundle; pumasa ang stdio (2025-11-25) | FIXED | Naulit at naitama ang pagkabigo sa stdout protocol; pumasa ang regression test para sa arithmetic at paghahati sa zero |
| `03-GettingStarted/samples/python` | Pumasa ang stdio (2026-07-28); pumasa ang 2 pytest test at mga direktang pagsusuri sa/function ng protocol | PASS | Pumasa ang mga pagsusuri sa Calculator stdio; hindi ito pangkalahatang sertipikasyon ng conformance |
| `03-GettingStarted/samples/rust` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `03-GettingStarted/samples/typescript` | Pumasa ang npm bundle; pumasa ang stdio (2025-11-25) | FIXED | Naulit at naitama ang pagkabigo sa stdout protocol; pumasa ang regression test para sa arithmetic at paghahati sa zero |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `04-PracticalImplementation/samples/java/containerapp` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `04-PracticalImplementation/samples/javascript` | Pumasa ang npm bundle; pumasa ang stdio (2025-11-25) | BLOCKED | Pumasa ang stdio smoke test; hindi ito buong pagpapatunay sa README/cloud/HTTP |
| `04-PracticalImplementation/samples/python` | Pumasa ang stdio (2026-07-28) | BLOCKED | Pumasa ang stdio smoke test; hindi ito buong pagpapatunay sa README/cloud/HTTP |
| `04-PracticalImplementation/samples/typescript` | Pumasa ang npm bundle; pumasa ang stdio (2025-11-25) | BLOCKED | Pumasa ang stdio smoke test; hindi ito buong pagpapatunay sa README/cloud/HTTP |
| `05-AdvancedTopics` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `05-AdvancedTopics/mcp-oauth2-demo` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `05-AdvancedTopics/web-search-mcp` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `08-BestPractices/reliability-sidecars/python` | Pumasa ang 6 na unittest case | PASS | Sinubukan ang dokumentadong lokal na pagsubok sa reliability; walang inaangking integration sa hosted service |
| `09-CaseStudy/docs-mcp/solution/python` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | Pumasa ang stdio (2026-07-28) | BLOCKED | Pumasa ang stdio smoke test; hindi ito buong pagpapatunay sa README/cloud/HTTP |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | Pumasa ang npm bundle | BLOCKED | Pumasa ang mga pagsusuri sa build/at install; hindi pa kumpleto ang buong sample/na saklaw ng integration |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | Na-block ang stdio (2026-07-28) | BLOCKED | Pumasa ang Discovery/ng mock weather; sadyang hindi tinawag ang mga panlabas na Git at VS Code tool |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | Pumasa ang npm bundle | BLOCKED | Pumasa ang mga pagsusuri sa build/at install; hindi pa kumpleto ang buong sample/na saklaw ng integration |
| `11-MCPServerHandsOnLabs/00-Introduction` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `11-MCPServerHandsOnLabs/01-Architecture` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `11-MCPServerHandsOnLabs/02-Security` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `11-MCPServerHandsOnLabs/03-Setup` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `11-MCPServerHandsOnLabs/04-Database` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | UNVERIFIED ang runtime; static na imbentaryo lamang | BLOCKED | Hindi lubusang nasubukan ang kinakailangang setup na README lamang sa malinis na kapaligiran, mga runtime/tool call, o integration |
| `11-MCPServerHandsOnLabs/06-Tools` | Hindi na-verify ang runtime; static na imbentaryo lamang | NAHARANGAN | Hindi ganap na nasubukan ang kinakailangang malinis na setup na README lang ang batayan, mga runtime/tawag sa tool, o integrasyon |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | Hindi na-verify ang runtime; static na imbentaryo lamang | NAHARANGAN | Hindi ganap na nasubukan ang kinakailangang malinis na setup na README lang ang batayan, mga runtime/tawag sa tool, o integrasyon |
| `11-MCPServerHandsOnLabs/08-Testing` | Hindi na-verify ang runtime; static na imbentaryo lamang | NAHARANGAN | Hindi ganap na nasubukan ang kinakailangang malinis na setup na README lang ang batayan, mga runtime/tawag sa tool, o integrasyon |
| `11-MCPServerHandsOnLabs/09-VS-Code` | Hindi na-verify ang runtime; static na imbentaryo lamang | NAHARANGAN | Hindi ganap na nasubukan ang kinakailangang malinis na setup na README lang ang batayan, mga runtime/tawag sa tool, o integrasyon |
| `11-MCPServerHandsOnLabs/10-Deployment` | Hindi na-verify ang runtime; static na imbentaryo lamang | NAHARANGAN | Hindi ganap na nasubukan ang kinakailangang malinis na setup na README lang ang batayan, mga runtime/tawag sa tool, o integrasyon |
| `11-MCPServerHandsOnLabs/11-Monitoring` | Hindi na-verify ang runtime; static na imbentaryo lamang | NAHARANGAN | Hindi ganap na nasubukan ang kinakailangang malinis na setup na README lang ang batayan, mga runtime/tawag sa tool, o integrasyon |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | Hindi na-verify ang runtime; static na imbentaryo lamang | NAHARANGAN | Hindi ganap na nasubukan ang kinakailangang malinis na setup na README lang ang batayan, mga runtime/tawag sa tool, o integrasyon |

<!-- /audit:sample-results -->

### Mga command at naobserbahang output

| Pagsusuri | Mga command | Naobserbahang ebidensiya |
|---|---|---|
| Mga pagsusuri sa npm project | Sa bawat isa sa 17 proyekto: `npm ci --ignore-scripts --no-audit --no-fund`, idineklarang build, mga idineklarang test kung mayroon | Pumasa ang 14 na bundle ng command; nabigo ang 3. Karamihan sa mga proyekto ay walang mga test. Sadyang hindi pinagana ang mga lifecycle script, kaya hindi ito literal na pagpapatupad ng bawat pamamaraan ng setup sa README. |
| Pagsusuri ng regression sa calculator | JavaScript `npm test`; TypeScript `npm test` binuo at saka pinatakbo ang magkakaparehong test | Parehong pumasa. Bago ang pag-aayos, naging sanhi ng pagkabigo sa pag-parse ng JSON ang text ng startup sa stdout. Sinusuri ang lahat ng apat na arithmetic tool at ang paghahati sa sero. |
| Pagpapatotoo sa TypeScript | `npm run build` at `npm test` | Pumasa ang build at 12 test. Hindi sinubukan ang pag-sign in sa panlabas na provider ng awtorisasyon. |
| Calculator sa Python | `python -m pytest -q`; umiiral na `test_calculator.py` | Dalawang pytest test at direktang pagsusuri sa protocol/ng function ang pumasa. |
| Sidecar para sa pagiging maaasahan | `python -m unittest discover` sa direktoryo ng halimbawa nito | Pumasa ang anim na test, kabilang ang mga kaso ng pagkabigo/at pag-restart/at concurrency. |
| Smoke test ng Stdio protocol | Lokal sa session `smoke-stdio.py` sinisimulan ang bawat server at nagpapadala ng JSON-RPC | 14 PUMASA, 1 NAHARANGAN. Sinubukan ang discovery o legacy initialization, paulit-ulit na paglilista ng tool, sinuring ligtas na mga tawag sa tool, mga resource na inilantad/at mga template at prompt. Sinuri ang kinakailangang modernong `resultType` mga field at cache. |
| Sintaks ng Python | I-parse ang lahat ng sinusubaybayang English Python file gamit ang `ast.parse` | Na-parse ang 39 na file. Hindi nito pinatutunayan ang kawastuhan sa runtime. |
| Pagpapanumbalik ng lock sa lab | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Naibalik ang parehong pinal at canonical na lock; tig-38 package bawat isa. Ginamit ng mga smoke check ang mga eksaktong kapaligirang ito ng lab. |

Nabu-build ang mga advanced na TypeScript at MCP Apps na my-app project, ngunit mga placeholder na pumapalya ang idineklarang
test script ng mga ito. Hindi makumpleto ng Basic-host ang malinis na
pag-install dahil 404 ang ibinabalik ng naka-configure na mirror para sa kinakailangang artifact.
Huwag tahimik na alisin ang mga pagkabigong ito o sabihing lubos nang nasubukan ang mga sample.

Ginamit ang Node 24.23.0 at Python 3.13.14 sa mga nakahiwalay na tool para sa audit. May runtime ng .NET ang host
ngunit walang .NET SDK, at walang Java/Maven o Rust/toolchain ng Cargo.
Ang mga build, test, native scanner, at live na pagsusuri sa protocol na iyon ay **HINDI NA-VERIFY**.
Walang ginawang pandaigdigang pagbabago sa runtime sa pinagsasaluhang makina.

Code na nakadepende sa cloud, pagreretiro ng modelo/pagiging available ng deployment, Azure
configuration, live na daloy ng OAuth-provider, paghihiwalay ng database gamit ang RLS, pakikipag-ugnayan sa VS Code
at gawi ng HTTP sa labas ng mga auth test ay nananatiling **HINDI NA-VERIFY**.
Walang ibinigay na kredensyal. Hindi dapat ipalagay na mga canonical na model ID ang mga deployment alias.
Hindi pinagsama-sama o ikinumpara sa implementasyon nito ang bawat snippet sa README, at hindi idinagdag ang mga nawawalang smoke test sa lahat ng lab.
at hindi idinagdag ang mga nawawalang smoke test sa lahat ng lab.

## Mga natuklasan sa seguridad

### Pagsusuri ng nilalaman

Ang [gabay sa seguridad ng source](./02-Security/mcp-security-best-practices.md)
ay sumasaklaw na sa pagpapatunay ng token audience, walang passthrough, mga handle na nakatali sa tumatawag,
pinakamababang pribilehiyo, mga hangganan ng input, mga pagbabago sa depinisyon ng tool, at pahintulot sa proxy.
Ang [sample ng auth](./02-Security/samples/cimd-dcr-auth/README.md) ay nagtatangi sa
pagpapatunay ng resource-server mula sa mga responsibilidad ng/authorization-server,
mas pinipili ang CIMD, nagdodokumento ng mga kontrol para sa PKCE at SSRF, at may mga nasubukang JWT at
scope test. Hindi kumakatawan ang mga obserbasyong ito sa ganap na pagsusuri sa bawat snippet ng seguridad.

<!-- audit:security-coverage -->

| Paksa | Pagtatasa | File/ebidensiya ng linya |
|---|---|---|
| OAuth 2.1 / PKCE | Nasa setup ng auth; HINDI NA-VERIFY ang live na daloy ng provider | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metadata ng protektadong resource at mga resource indicator | Nasa gabay sa auth; HINDI NA-VERIFY ang interoperability sa iba’t ibang provider | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Pagpapatunay ng audience / walang passthrough | Nasa sample; pumasa ang mga JWT/at scope test sa auth sample | `02-Security/mcp-security-best-practices.md:42` |
| Pagpapatunay ng issuer ayon sa RFC 9207 | Naayos ang kondisyong tuntunin kapag nawawala ang issuer; HINDI NA-VERIFY ang daloy ng browser ng client | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| Mas pinipili ang CIMD / Hindi na ginagamit ang DCR | Nasa gabay; nasubukan ang pag-uuri ng mekanismo | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Nalilitong kinatawan | Nasa gabay; HINDI NA-VERIFY ang kumpletong implementasyon ng proxy | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Idinokumento bilang responsibilidad ng authorization-server; HINDI NA-VERIFY ang lawak ng implementasyon | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Pang-aagaw ng session at handle | Nasa gabay para sa mga handle; HINDI NA-VERIFY ang lahat ng pinanatiling legacy session | `02-Security/mcp-security-best-practices.md:56` |
| Pag-iniksyon ng prompt, pagkalason at rug pull | Mga hangganan/may mga kontrol para sa pagbabago ng metadata; HINDI NA-VERIFY ang bisa | `02-Security/mcp-security-best-practices.md:76` |
| Pinakamababang pribilehiyo at pagpapatunay ng input | Nasa gabay; hindi patunay na ipinapatupad ng bawat naka-embed na halimbawa ang mga ito | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / Muling pagbibigkis ng DNS | HINDI NA-VERIFY sa lahat ng halimbawa ng HTTP | `03-GettingStarted/11-simple-auth/README.md:235` |
| Pangangasiwa sa sikreto at token/Pag-log ng PII | Bahagyang saklaw ng scanner; HINDI NA-VERIFY ang history at lahat ng landas ng pag-log | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID at RLS ng database | Sinuri ang piling teksto; HINDI NA-VERIFY ang paghihiwalay ng tenant at live na daloy ng identity | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Ipinapaliwanag ng itinamang panturo na teksto ang kondisyong kawalan ng`iss` pagtanggi,
state ng MRTR na protektado ang integridad, at awtorisasyon sa bawat operasyon ng handle.
Kailangan pa rin ng pagsusuri sa runtime at isa-isang linya ang database, advanced na OAuth, Entra ID, at iba pang malalaking naka-embed na halimbawa
ayon sa semantika. Walang sinasabing
ligtas ang lahat ng pag-awtorisa, shell, SQL, file path, Origin, pag-log ng token, o pangangasiwa sa PII
.

### Saklaw ng pagsusuri ng code

Tumatanggap lamang ang pantulong sa pagsusuri ng seguridad na available sa kapaligirang ito ng mga binagong
file at tumanggi sa pagsusuri ng baseline nang walang laman ang unang diff. Kaya
ang tugon nito para sa walang-lamang diff ay **hindi** pagtatasa ng mga kahinaan sa baseline.
Walang ipinapahayag dito na bagong kahinaan sa source ng baseline na nakumpirma nang hiwalay.

| # | Tindi | File | Mga linya | Kahinaan | Kumpiyansa |
|---|----------|------|-------|---------------|------------|

Nakatala sa isang walang-lamang talahanayan ang **hindi kumpletong pagsusuri ng baseline,**, hindi ang kawalan ng panganib sa repositoryo.
Lubos na nakatala sa limitadong Alert Register ang mga kilalang alerto sa dependency.
Dapat iulat sa MSRC, hindi sa mga pampublikong issue, ang mga natuklasan sa source na maaaring sensitibo.

### Mga scanner ng dependency at sikreto

| Scanner | Resulta | Mga limitasyon ng saklaw |
|---|---|---|
| `npm audit --package-lock-only --json` | Sinubukan sa lahat ng 17 npm manifest; malawakang naharang ng HTTP 429 mula sa naka-configure na serbisyo ng audit | Nag-uulat pa rin ng hindi pa nareresolbang kilalang advisory ang mas huling matagumpay na audit ng auth project. Nabigo ang direktang pag-access sa registry dahil sa TLS. Ang pagkabigo ay hindi nangangahulugang walang kahinaan; hindi pa nabe-verify ang saklaw para sa mga bagong advisory. |
| `pip-audit` | Walang kilalang kahinaan sa lahat ng limang Python manifest/target ng resolution ang sinuri | Kapaligiran ng Calculator, mga advanced na requirement, mga requirement ng limitadong case study, at ang dalawang eksaktong nakapirming kapaligiran ng lab. In-upgrade ang una’y lipas nang pip ng tooling sa loob ng nakahiwalay na kapaligiran at muling sinuri. Mga bagong resolution o pagsusuri sa eksaktong kapaligiran ang mga ito, ayon sa pagkakakilanlan, hindi pag-scan sa lahat ng dating lock. |
| Native scan ng NuGet | **HINDI NA-VERIFY** | `dotnet list package --vulnerable --include-transitive` nangangailangan ng SDK na wala rito. |
| OWASP dependency-check | **HINDI NA-VERIFY** | Wala ang Java/at Maven tooling. |
| `cargo audit` | **HINDI NA-VERIFY** | Wala ang Rust/at Cargo tooling. Nananatiling nakadokumento ang apat na Rust alert. |
| `govulncheck` | Hindi naaangkop | Walang natukoy na Go manifest. |
| Gitleaks 8.30.1 | Tatlong kandidato sa gumaganang puno na ni-redact | Natukoy sa pribadong triage ang isang shell substitution na hindi sikreto at dalawang nag-expire na JWT sa dokumentasyon. Hindi pa nabe-verify ang bisa ng pirma at kung tinatanggap pa ngayon ang mga token na iyon; wala sa mga ito ang nakumpirmang aktibong kredensyal. Hindi isinama ang mga nabuong salin, dependency, at build. Hindi ini-scan ang Git history. |

Walang nakumpirmang bagong advisory sa application na natukoy bukod sa mga nasa aktibong rehistro
sa pamamagitan ng mga nakumpletong karagdagang scan. Dahil hindi kumpleto ang mga native scan, hindi ito
patunay na natagpuan ng GitHub ang bawat isyu. Kung tunay na kredensyal ang isang kandidato, ituring
itong nakompromiso: dapat agad itong palitan ng may-ari at magpasya tungkol sa muling
pagsulat ng history. Huwag kopyahin ang mga halaga ng token sa mga issue, PR, o ulat na ito.

### Mga setting ng seguridad ng repositoryo

Sinuri lamang ang mga setting; walang binago.

| Setting | Obserbasyon | Inirerekomendang aksiyon |
|---|---|---|
| Mga alerto ng Dependabot | May gumaganang read access sa 185 aktibong alerto; HTTP 404 ang endpoint ng mga setting | Dapat kumpirmahin ng administrator ang mga setting at pahintulutan ang muling pagkalkula pagkatapos ng mga merge. |
| Mga update sa seguridad | **HINDI NA-VERIFY: HTTP 404** | Kinakailangan ang beripikasyon ng administrator; hindi patunay na naka-disable ang mga update ang kawalan ng bukas na Dependabot PR. |
| Mga update sa bersyon | Walang sinusubaybayang `.github/dependabot.yml` o `.yaml` na natagpuan | Magdagdag ng saklaw para sa bawat direktoryo ng manifest at ecosystem pagkatapos ng pagsusuri ng maintainer. |
| Default na setup ng CodeQL/mga wika | **HINDI NA-VERIFY: HTTP 403**, kinakailangan ang pahintulot ng administrator; walang natagpuang sinusubaybayang workflow ng CodeQL | Kumpirmahin ang aktuwal na configuration at saklaw para sa mga wikang naroroon. |
| Pag-scan ng sikreto/proteksiyon sa push | **HINDI NA-VERIFY**: 404 ang alert endpoint; wala sa tugon ang mga setting ng seguridad ng repositoryo | Dapat tukuyin ng administrator kung naka-disable ang mga feature o kulang lamang ang access. |
| Pribadong pag-uulat ng kahinaan | Tahasan na ibinalik ng API ang `enabled: false` | Kumpirmahin ang patakaran sa mga maintainer; ang MSRC ang nakadokumentong paraan ng pag-uulat. Huwag mag-enable ng kakompetensiyang paraan ng pag-uulat nang walang pag-apruba. |

## Mga isyu sa dokumentasyon

Sinuri ng checker ng link ang **158 English Markdown file**, at nakakita ng **599 lokal na
paglitaw ng link** at **601 natatanging panlabas na target** bago ang bagong ulat.
Nakakita ito ng 583 umiiral na lokal na path at 16 na paglitaw ng nawawalang path. Sa mga panlabas na link,
530 ang naaabot, 34 ang HTTP 404/410 kandidato ang kinumpirma sa GET,
27 tugon sa HTTP ang hindi na-verify, 9 ang pagkabigo sa network, at 1 halimbawa ang nilaktawang/lokal na URL.
Maaaring hindi nangangahulugang lipas na ang resource ang 404 na nangangailangan ng pagpapatotoo o nakadepende sa konteksto.

<!-- audit:links -->

| Pinagmulan | Target | Natuklasan |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Nawawalang path (4 na paglitaw) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Nawawalang path (2 paglitaw) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Nawawalang path (2 paglitaw) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Nawawalang path (4 na paglitaw) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Nawawalang path (2 paglitaw) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Nawawalang path (2 paglitaw) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | 404 sa GET; HINDI NA-VERIFY ang kapalit |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | 404 sa GET; HINDI NA-VERIFY ang kapalit |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | 404 sa GET; HINDI NA-VERIFY ang kapalit |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | 404 sa GET; HINDI NA-VERIFY ang kapalit |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | 404 sa GET; HINDI NA-VERIFY ang kapalit |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | 404 sa GET; HINDI NA-VERIFY ang kapalit |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | 404 sa GET; HINDI NA-VERIFY ang kapalit |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | 404 sa GET; HINDI NA-VERIFY ang kapalit |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | 404 sa GET; HINDI NA-VERIFY ang kapalit |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | 404 sa GET; HINDI NA-VERIFY ang kapalit |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | 404 sa GET; HINDI NA-VERIFY ang kapalit |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | 404 sa GET; HINDI NA-VERIFY ang kapalit |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | 404 sa GET; HINDI NA-VERIFY ang kapalit |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | 404 sa GET; HINDI NA-VERIFY ang kapalit |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; hindi napatunayan ang kapalit |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; hindi napatunayan ang kapalit |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; hindi napatunayan ang kapalit |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; hindi napatunayan ang kapalit |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; hindi napatunayan ang kapalit |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; hindi napatunayan ang kapalit |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; hindi napatunayan ang kapalit |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; hindi napatunayan ang kapalit |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; hindi napatunayan ang kapalit |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; hindi napatunayan ang kapalit |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; hindi napatunayan ang kapalit |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; hindi napatunayan ang kapalit |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; hindi napatunayan ang kapalit |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; hindi napatunayan ang kapalit |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; hindi napatunayan ang kapalit |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; hindi napatunayan ang kapalit |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; hindi napatunayan ang kapalit |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; hindi napatunayan ang kapalit |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; hindi napatunayan ang kapalit |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; hindi napatunayan ang kapalit |

<!-- /audit:links -->

Hindi lubusang nasuri ang mga raw HTML link, anchor ng heading, dynamic na binuong URL, at mga URL sa loob ng
mga fenced na halimbawa. Nananatili sa pinaghihigpitang ebidensya ang
lahat ng pagmamapa ng URL/sa pinagmulan. Walang hinulaang kapalit na URL para lamang mapatahimik ang isang
pagsusuri.

Naglalaman na ngayon ang root README at study guide ng link papunta sa audit na ito at naghihiwalay sa mga legacy na
halimbawa at sa kasalukuyang availability ng SDK. Itinatala ng changelog ang mga pagwawastong ito.
Inilalarawan ng dalawang calculator README ang aktuwal nilang legacy protocol, mga kinakailangan sa pagsubok, at sa
stderr. Hindi pa lubusang naitugma ang iba pang snippet at ang buong talahanayan ng kurikulum
sa bawat binagong dependency.

Itinataas ng PR #1279 ang minimum na bersyon ng TypeScript sa README para sa first-server, client, at LLM-client
patungong Node.js 20, na tumutugma sa naka-lock na Hono adapter sa halip na mangakong tugma ito sa
Node.js 18. Tumatanggap ng 20.0.0 ang lahat ng naka-lock na hanay ng bersyon ng Node sa mga proyektong iyon; isa itong pagsusuri ng metadata, hindi pagpapatakbo sa Node.js 20.
at hindi pagpapatakbo sa Node.js 20.

## Mga remedyo ayon sa prayoridad

| Prayoridad | Hakbang | Module na may-ari/tungkulin | Pagsisikap |
|---|---|---|---|
| Kritikal | Suriin at i-merge ang tatlong saklaw na PR, saka muling tingnan ang mga alerto; huwag ipagpalagay na awtomatikong maisasara ang mga ito | Mga tagapangasiwa ng Modules 02, 03, 10 | M |
| Kritikal | Lutasin ang natitirang mga pangkat ng advisory at patunayan ang bawat apektadong landas; nasa pinaghihigpitang talaan ang mga hadlang | Mga tagapangasiwa ng Modules 03, 04, 10 at Rust sample | L |
| Mataas | Pribadong siyasatin ang mga posibleng lihim at alerto sa pag-scan ng lihim na hindi ma-access; palitan lang ang mga credential kung may matukoy na tunay na credential | May-ari ng seguridad ng repository, mga may-ari ng credential | M |
| Mataas | Kumpletuhin ang batayang pagsusuri sa seguridad ng source, mga native na ecosystem scan, mga pagsusuri sa HTTP, mga pagsusuri sa cloud/at database, at mga malinis na installation na README lang ang gabay | Lahat ng may-ari ng sample | L |
| Mataas | Ilipat ang mga legacy na SDK sample gamit ang mga regression test sa antas ng protocol; panatilihin ang tahasang mga label na legacy hangga't hindi napapatunayan | Modules 03, 04, 09, 10 | L |
| Katamtaman | Palitan ang mga pumapalya at placeholder na test at magdagdag ng nawawalang smoke test; kumpletuhin ang ebidensya ng pagpapatakbo para sa bawat sample | Module 03 at mga natitirang lab | L |
| Katamtaman | Itugma ang tatlong lumang alerto sa mga dependency graph ng default branch bago magpawalang-bisa ng alinman, kung may sapat na batayan | Tagapangasiwa ng seguridad ng repository | S |
| Katamtaman | Kumpirmahin ang mga setting ng seguridad at magdagdag ng saklaw para sa mga update ng bersyon sa ilalim ng pagsusuri ng tagapangasiwa | Mga tagapangasiwa ng repository | M |
| Mababa | Ayusin ang mga kumpirmadong lokal na link at beripikahin ang mga kapalit para sa mga panlabas na URL na posibleng magbalik ng 404 | Modules 02 hanggang 12 at root navigation | M |
| Mababa | Buuing muli ang mga salin pagkatapos ma-merge ang mga inaprubahang pagbabago sa pinagmulang tekstong Ingles | Mga may-ari ng automation ng pagsasalin | S |

## Mga pasyang kailangan ng tao

- Magtalaga ng mga mananagot na may-ari para sa mga hindi pa nalulutas na pangkat ng alerto at hindi kumpletong pagpapatakbo ng sample
  ; ang mga tungkulin ng may-ari sa ulat na ito ay hindi pagtatalaga sa mga pinangalanang indibidwal.
- Pagpasiyahan kung pananatilihin ang mga legacy na aralin o popondohan ang ganap na napatunayang paglilipat sa SDK.
- Ibalik ang access sa mga hindi makuhang artifact na may patch, o pumili ng mga sinusuportahang
  kapalit matapos suriin ang pagiging tugma. Huwag laktawan ang mga pagsusuri ng sertipiko.
- Magpasya lang tungkol sa pagpapawalang-bisa ng mga alerto matapos suriin ang pinaghihigpitang ebidensya ng pagiging naaangkop;
  walang isinagawa rito.
- Kung tunay ang alinmang posibleng lihim, palitan ito at pagpasiyahan kung kailangang
  muling isulat ang history. Walang ginawang pagpapalit ng credential o mapanirang operasyon sa history.
- Ipatsek sa isang administrator ang mga setting ng scanner na hindi ma-access at pagpasiyahan kung
  sinadya ang hindi pagpapagana ng pribadong pag-uulat alinsunod sa patakaran ng MSRC.
- Magbigay ng mga aprubadong cloud/at database na kapaligiran sa pagsubok, pati mga credential, sa pamamagitan ng
  mga ligtas na channel para sa natitirang live validation.

## Ebidensya at hatol

Nasa audit session ang mga alert export na may timestamp bago/at pagkatapos, mga error sa API,
opisyal na metadata ng release, JSON ng imbentaryo at mga naka-pin na bersyon, mga log ng npm command,
`pip-audit` mga output, eksaktong resulta ng pagsusuri sa request at stdio, mga resulta ng link, at isang
pinasimpleng ulat ng Gitleaks. Tinutukoy ng pinaghihigpitang kasamang dokumento ang mga artifact na ito
nang hindi nagko-commit ng mga credential o hilaw na rekord ng seguridad na may autentikasyon.

**Naaayon sa pinakabagong detalye ng MCP: bahagya. Gumagana ang lahat ng sample:
hindi pa napatutunayan. Ligtas: hindi pa napatutunayan.** Napapanahon ang batayang pagsusuri at
naayos ang ilang partikular na depekto sa pagtuturo at calculator, ngunit walo sa mga naobserbahang
server ang gumagamit pa rin ng legacy na protocol at hindi pa napatutunayan ang malaking bahagi ng saklaw ng seguridad/sa pagpapatakbo.
Hindi pa rin nalulutas sa huling live na query ang **185 bukas na alerto ng Dependabot:
21 kritikal, 45 mataas, 97 katamtaman, at 22 mababa**. Inililipat ng tatlong PR ang 149 na orihinal na
instance ng alerto palabas sa mga iniulat na hanay ng mga ito sa lokal na pagsusuri; tatlo pang live na alerto
ang wala na sa naka-audit na main dati pa, at 33 ang nananatiling apektado o hindi pa naaayos
nang lokal. Hindi alam ang bilang ng mga alerto sa pag-scan ng lihim, hindi ito zero.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->