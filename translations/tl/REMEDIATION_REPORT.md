<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Ulat sa remediation ng kurikulum ng MCP

## Hatol at saklaw

**Na-update ang status noong Disyembre 3, 2026, batay sa `main` noong
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Ang mga migration PR na inilalarawan sa ibaba
(#1277 hanggang #1302) at ang mga PR para sa paglalakbay ng baguhan (#1318 hanggang #1332) ay
na-merge sa `main`; wala nang ibang bukas na PR nang tingnan ang status na ito. Nakatuon ang mga halimbawa ng first-party sa MCP
mga halimbawa sa `2026-07-28`, na may katutubong ebidensiya ng offline na pagpapatupad para sa mga
saklaw sa ibaba. Hindi ito **pahintulot sa seguridad o sertipikasyon ng bawat
SDK, deployment, panlabas na integrasyon, o snippet ng dokumentasyon**.

Nagsimula ang orihinal na audit sa `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. Ang
pinagsamang rebisyon ng pagpapatunay ng source ay
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Itinala ang ebidensiya sa bawat module sa ibaba
batay sa mga rebisyong iyon bago ang merge at **pangkasaysayan**; ang kasalukuyang
naka-host na ebidensiya ay nasa [CI, saklaw ng mga update at
reproduksiyon](#ci-update-coverage-and-reproduction). Pinapalitan ng ulat na ito ang mga pahayag tungkol sa status ng
migration sa may petsang [makasaysayang audit](AUDIT_REPORT.md); hindi nito
binabago ang mga orihinal na resulta ng audit na iyon.

Saklaw ang mga module **00 hanggang 12** . Hindi binago o ibinilang bilang mga programang first-party ang mga nabuong `translations/` at
`translated_images/` .
Nananatili sa mga pinaghihigpitang artifact ng session, hindi sa pampublikong repositoryong ito, ang mga hilaw na authenticated na export ng seguridad, kumpletong rehistro ng mga alert, ebidensiya ng seguridad mula sa source, at detalyadong log ng mga command.
Nananatili sa mga pinaghihigpitang artifact ng session, hindi sa pampublikong repositoryong ito, ang mga hilaw na authenticated na export ng seguridad, kumpletong rehistro ng mga alert, ebidensiya ng seguridad mula sa source, at detalyadong log ng mga command.
Nananatili sa mga pinaghihigpitang artifact ng session, hindi sa pampublikong repositoryong ito, ang mga hilaw na authenticated na export ng seguridad, kumpletong rehistro ng mga alert, ebidensiya ng seguridad mula sa source, at detalyadong log ng mga command.

## Opisyal na batayan

Mga opisyal na release/Sinuri ang mga source ng espesipikasyon noong Disyembre 2–3, 2026. Walang mas bagong stable na rebisyon o
mas bagong RC sa kumpletong kasaysayan ng mga release ng espesipikasyon.
Ang mas lumang `2026-07-28-RC` ay hindi ang pinal na rebisyon.

| Bahagi                            | Naobserbahang target                                          | Opisyal na ebidensiya                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, pinal                                      | [Espesipikasyon][spec], [release][spec-release], [tala ng mga pagbabago][spec-changelog]                |
| Python SDK                           | `mcp==2.3.0`                                             | [Release][python-release]                                                                  |
| TypeScript SDK                       | Modular na client/server/core `2.4.0`; Node adapter `2.1.2` | [Release][typescript-release]                                                              |
| Legacy na monolitikong TypeScript package | `@modelcontextprotocol/sdk` release `1.32.2`             | [Release][legacy-typescript-release]; hindi monolitikong SDK `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [Release][csharp-release]                                                                  |
| Java SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust SDK                             | `rmcp` `3.12.1`                                          | [Release][rust-release]                                                                    |
| Go                                   | Hindi naaangkop                                           | Walang sinusubaybayang Go source o `go.mod` na saklaw                                                  |
| MCP Inspector                        | Opisyal na source release `2.17.0`                         | [Release][inspector-release]; pagpapatakbo ng source, hindi matagumpay na pag-install ng npm artifact |
| Seguridad / awtorisasyon             | Rebisyon `2026-07-28`                                    | [Gabay sa seguridad][security-spec], [awtorisasyon][authorization-spec]                    |

Ang mga toolchain na sinubukan ay Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`, at Rust `1.100.1`.
Ang mga ito ay **mga sinubok na bersyon**, hindi ebidensiyang gumagana ang bawat minimum na runtime na idineklara
Inihiwalay ang mga tool at kapaligiran; walang binago sa mga global na runtime, kredensyal,
setting ng seguridad, o pagpapatunay ng certificate.

## Makasaysayang snapshot ng mga alert sa seguridad at lokal na pagiging naaangkop

> **Makasaysayang snapshot, hindi kasalukuyang status ng mga alert.** Ang lahat ng nasa seksiyong ito
> ay tinipon noong Disyembre 3, 2026, mula humigit-kumulang 02:00 hanggang 02:32 UTC, bago
> na-merge ang mga migration PR. Hindi muling sinuri para sa ulat na ito ang kasalukuyang estado ng alert,
> at walang pahayag dito tungkol dito. Hindi pinatutunayan ng mga na-merge na pagbabago na
> naisara ang alinmang alert ng GitHub. Dapat suriin ng awtorisadong tagapangasiwa ang tab na Security
> at muling patakbuhin ang mga naka-pahinang query (tingnan ang [natitirang gawain ng
> operator](#documentation-and-remaining-operator-work)).

Ang huling pangongolekta ng API na naka-pahinang resulta noong **Disyembre 3, 2026, bandang 02:00
UTC**, ay unang nagbalik ng kaparehong **185 ID ng tala** gaya ng orihinal na
pangongolekta. Nakuha ang lahat ng pahina. Mahalaga, ang endpoint na tinanong gamit ang
`state=open` ay may **isang tala na minarkahan nang naayos noong Oktubre 23**. Kinumpirma ng isang
hiwalay at inulit na query ang pagkakaibang ito. Nang bilangin ang aktuwal na estado ng mga tala, lumabas na may
alert na bukas **na 184**, hindi 185. Pinanatili ang makasaysayang export
nang hindi palihim na inaalis ang naayos nang tala. Nagbalik ang huling query noong **02:32 UTC**
ng **182 bukas na tala at ng naayos na dati nang tala**. Kinumpirma ng mga direktang indibidwal na pagbasa sa
API na naayos na ang dalawa pang kritikal na tala na luma na ang status sa batayan
noong 02:28 UTC. Walang pagsasara na iniuugnay sa mga migration PR, na hindi pa
na-merge noong panahong iyon.

| Kalubhaan  | Dating bukas | Pinal na bukas | Bagong lumabas sa orihinal na saklaw, ayon sa lokal na pagsusuri | Mga tala na luma na ang status sa batayan ngunit naayos habang nag-audit | Nananatili sa orihinal na saklaw ayon sa lokal na pagsusuri |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Kritikal  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Mataas      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Katamtaman    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Mababa       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Kabuuan** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Mga bilang ito ng **mga pagkakataon ng alert**, hindi natatanging advisory o napatunayang landas ng pagsasamantala
Inihambing sa reconciliation ang saklaw na ibinigay para sa bawat advisory sa orihinal
at sa mga lockfile ng integrasyon na na-commit:

- **75** pagkakataon ang may mga package na nananatili sa labas ng orihinal na saklaw.
- **98** pagkakataon ang may mga package na wala sa muling nabuong dependency tree.
- **9** pagkakataon ang tumutukoy sa mga inalis na lumang manifest ng naka-bundle na dependency.
- **2 tala na unang bukas** ay wala na sa isyu sa batayan at
  minarkahan ng GitHub bilang naayos habang kinukuha ang snapshot.
- **1 karagdagang tala na naayos** ay wala na rin sa isyu sa batayan.

Hindi katumbas ng resulta ng pagsubok ang kawalan ng isang bagay: hiwalay na itinatala ang ebidensiya para sa mga pumalit na programa.
Ang lokal na paghahambing ng saklaw ay hindi bagong pag-scan sa lahat ng advisory, pagtatanggal ng alert, o pagsasara ng GitHub.
Tugma ang bilang sa banner ng push sa kani-kanilang aktuwal na bukas na estado, hindi sa bilang ng lahat ng ibinalik na row.
Tugma ang bilang sa banner ng push sa kani-kanilang aktuwal na bukas na estado, hindi sa bilang ng lahat ng ibinalik na row.

| Source o setting                  | Naobserbahang resulta ((snapshot))                   | Natitirang aksiyon                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Mga bukas na alert ng Dependabot / na-dismiss        | `182` / `0`; may isa pang naayos na tala na ibinalik | Muling patakbuhin ang naka-pahinang query at suriin ang mga estado ngayong na-merge na ang mga PR                  |
| Mga bukas na alert ng code scanning          | `0`                                          | Huwag ipagpalagay na kumpleto ang configuration ng scanner batay sa walang laman na listahan                            |
| Mga advisory ng repository              | `0`                                          | Hindi ito patunay na walang mga hindi isiniwalat na depekto                                               |
| Mga alert ng secret scanning             | **HINDI NAPATUNAYAN**, HTTP `404`                   | Dapat alamin ng administrator kung hindi available ang access o naka-disable ang pag-scan                  |
| Mga bukas na PR na ginawa ng Dependabot       | `0`                                          | Manu-manong inihanda ang mga PR ng remediation, hindi mga PR ng bot                                   |
| Configuration ng default setup ng CodeQL | **HINDI NAPATUNAYAN**, HTTP `403`                   | Dapat suriin ng administrator ang aktuwal na mga setting                                             |
| Mga update sa seguridad / mga setting ng alert | **HINDI NAPATUNAYAN**, HTTP `404`                   | Walang binagong setting                                                                  |
| Pribadong pag-uulat                  | Nagbalik ang API ng `enabled: false`                | Sundin ang [SECURITY.md](SECURITY.md) at MSRC; huwag mag-enable ng alternatibo nang walang pag-apruba |

Pinananatili ng pribadong **Rehistro ng Alerto na may 185 row** ang lahat ng 182 tala na bukas noong
snapshot, pati ang tatlong tala na naayos na ngunit luma ang status sa batayan. Kasama rito ang source/ID,
GHSA/CVE, CVSS, package/ecosystem, manifest at mga linya ng batayan, sample, apektadong
saklaw, unang bersyong may patch, ugnayan ng dependency, status ng bot-PR, edad ayon sa UTC,
mga bersyon sa/batayan at kasalukuyan, estado sa GitHub, pangkat ng pag-aayos, at disposisyon. Tahasang
minarkahan bilang **HINDI NAPATUNAYAN**. ang nawawalang datos ng API. Hindi
iniuugnay sa mga pagbabagong ito ang tatlong tala na luma ang status sa batayan, at hindi sila na-dismiss. Walang pagsasara habang aktibo na iniuugnay sa
gawaing ito.

### Mga pangkat ng remediation ng dependency

Na-merge sa `main` noong Disyembre 3, 2026, ang lahat ng walong PR sa ibaba.

| Saklaw                     | Mga orihinal na pagkakataong bagong natugunan | Security PR     | Kasalukuyang migration |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Module 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Module 03, kasama ang Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Module 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Module 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

Kumpleto ang migration ng Module 04 at (#1301) pinapalitan nito ang kaunting update lang ng legacy dependency
na (#1282); parehong na-merge. Ang mga bilang ng pagkakataon ay ang reconciliation batay sa orihinal na saklaw na
naitala sa snapshot sa itaas, at hindi bilang ng kasalukuyang alert.

## Tracker ng migration at katutubong pagpapatupad

Na-merge sa `main` (noong Disyembre 3, 2026). Naitala ang lokal na
ebidensiya sa source ng bawat PR bago ang merge, hindi sa `main`; inilalarawan sa ilalim ng
ang sumunod na naka-host na pagtakbo noong `main` sa seksiyong [CI, saklaw ng mga update at
reproduksiyon](#ci-update-coverage-and-reproduction). **PUMASA** ay nangangahulugang pumasa ang pinangalanang
lokal na pagsusuri sa naitalang source nito. Sinusubok ng mga mock ng provider ang integrasyon ng SDK
nang hindi pinatutunayan ang live na access sa provider. Huwag pagsamahin ang mga shared suite at magkakapatong na
katutubong pagsusuri ng/Inspector bilang magkakahiwalay na bilang ng aplikasyon.
Huwag pagsamahin ang mga shared suite at magkakapatong na katutubong pagsusuri ng Inspector bilang magkakahiwalay na bilang ng aplikasyon.

| Module | Aksiyon at ebidensiya                                                                                                                                                                                                                   | Na-merge na PR       | Tahasan na hangganan                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Itinama ang host/na client/mga papel ng modelo, pagtuklas, MRTR, federasyon at mga pahayag tungkol sa kontrol ng datos; pumasa ang apat na lokal na sanggunian at may-saklaw na Markdown lint                                                                                           | [#1293][pr1293] | Sinuri ang source ng tatlong diagram, ngunit hindi ni-render                                                                                  |
| 01     | Pinalitan ang mga gawa-gawang/lumang API para sa apat na wika; C#/compile ng Java, Python/pag-load ng JS/pagsusuri ng syntax; 36 na limitadong palitan sa totoong wire; mga huling pagsusuri ng JSON schema                                                                                | [#1302][pr1302] | Hiwa-hiwalay na sinubukan ang mga inline na halimbawa; hindi sertipikado ang ganap na pagsunod sa upstream                                                    |
| 02     | Kasalukuyang seguridad ng OAuth/mga aral at protektadong sample ng opisyal na SDK; malinis na npm install/build, 21 pagsubok, hiwalay na protektadong listahan ng Inspector/dalawang tawag                                                                                      | [#1284][pr1284] | Browser/provider/CIMD/hindi pa napatutunayan ang integrasyon sa cloud at huling pag-refresh ng advisory                                          |
| 03     | Na-restore ang lahat ng 14 npm root; 13 build kasama ang JS syntax, anim na nakatuong suite at 14 sentral na protocol check; pitong .NET build/shared na smoke test; anim na Java root/19 na pagsubok; anim na katutubong Rust group; 46 na pagsusuri sa Python                              | [#1289][pr1289] | Nagkaroon ng timeout sa pagsisimula ng Python child; pumasa ang kumpletong muling pagtakbo nang walang pagbabago; mga live na modelo/pagkakakilanlan/editor/hindi napatunayan ang deployment |
| 04     | JS/apat na tunay na protocol test sa TS; Python/limang pagsusuri sa pagination at dalawang dokumentadong client; standalone na .NET at HTTP smoke test na pinamahalaan ng Aspire; tatlong Java test at malinis na verify; walong operasyon ng Inspector                                | [#1301][pr1301] | Hayagang ginaya ang datos ng pagkumpleto; hindi napatunayan ang deployment sa cloud at huling pag-refresh ng npm audit                              |
| 05     | Pinalitan ang mga legacy na backchannel ng tahasang kasalukuyang daloy, mga tawag na pagmamay-ari ng provider at mga maipapatupad na halimbawa; 31 pagsusuri sa Python, apat na Java test, offline na pagsusuri ng notebook at limang operasyon ng Inspector                                      | [#1285][pr1285] | Live na Azure/Foundry/search/mga broker/hindi napatunayan ang kalidad at pag-scan ng NVD                                                             |
| 06     | Pinalitan ang mga inimbentong API ng karaniwang library para sa/ambag ng limitadong tunay na CSV server; anim na pagsubok, dokumentadong client at listahan ng Inspector/pumasa ang tawag na filter                                                                                   | [#1296][pr1296] | Walang access sa URL o/file; hindi napatunayan ang paglalathala at iba pang platform                                                                 |
| 07     | Pinalitan ang mga hindi suportadong API/mga estadistika/mga pahayag sa pagsunod ng tatlong sintetikong sitwasyong nakabatay sa pinagmulan; siyam na pagsusuri, listahan ng client at Inspector/pasa sa tawag na decimal&#45;loss                                                                  | [#1298][pr1298] | Walang klinikal na bisa o live na EHR/pananalapi/hindi napatunayan ang suporta ng provider claim para sa rebisyon ng panlabas na server                          |
| 08     | Pinalitan ang hindi kumpletong pseudocode ng kasalukuyang paghahanap ng dokumento at workflow ng client; pitong bagong pagsusuri, anim na nanatiling SQLite&#45;sidecar na pagsusuri at listahan ng Inspector/pasa sa tawag na lookup                                                               | [#1297][pr1297] | Karaniwang Python helper ang Sidecar, hindi MCP endpoint                                                                     |
| 09     | Inalis ang Chainlit/Semantic Kernel `mcp<2` sagabal; kasalukuyang lokal na stdio/default na HTTP at CLI para sa limitadong study plan; pumasa ang 11 pagsusuri ng unittest, compilation at mga nakadokumentong command                                                           | [#1286][pr1286] | Tinanggihan ng pampublikong Learn endpoint ang makabagong discovery; hiwalay ang opsyonal na tahasang legacy interoperability                        |
| 10     | Pinag&#45;isa ang mga lab ng kasalukuyang SDK at inalis ang mga laos na naka&#45;bundle na puno ng Inspector; 17 pagsusuri sa hash&#45;locked na pip at frozen na uv environment; mga totoong listener, Chromium, pansamantalang Git at nakuhang paglulunsad ng editor; patunay ng CLI at aktuwal na Inspector GUI | [#1290][pr1290] | Live na inference, authenticated Toolkit/hindi napatunayan ang Copilot UI, panlabas na clone at aktuwal na editor GUI                             |
| 11     | Nagdagdag ng iisang canonical database/RAG app para sa 13 aralin; pumasa ang 39 na pagsusuri, isang nilaktawang live&#45;database na pagsusuri; regression sa aktuwal na discovery at mga pagsusuri ng Inspector tool                                                                                 | [#1283][pr1283] | Live na PostgreSQL/hindi napatunayan ang RLS, identity, embeddings, deployment at load                                                     |
| 12     | Itinama ang setup ng tooling at compatibility/mga hangganan ng seguridad; pumasa ang mga lokal at panlabas na destinasyon; pumasa ang mga kasalukuyang pagsusuri ng calculator at raw modern                                                                                   | [#1288][pr1288] | UI ng kasalukuyang app/OAuth/hindi naisagawa ang mga hakbang sa cloud                                                                                 |

Dinadagdagan ng kasalukuyang limitadong imbentaryo ang orihinal na 77 kandidatong root
ng mga bagong ipinakilalang shared suite at pamalit na halimbawa&#46; Itinatala nito
nang magkahiwalay ang mga idineklarang dependency, nasubok na runtime at naobserbahang wire
na gawi&#46; Hindi iniuulat bilang mga server na tumatakbo nang hiwalay ang mga araling dokumentaryo, pinagsama&#45;samang root, notebook, helper, client at
inalis na bundle ng paglulunsad&#46;
Pinananatili ang mga deklarasyon ng kasalukuyang SDK at mga lockfile para sa muling paggawa batay sa
naitalang native na ebidensiya, hindi bilang mga permanenteng garantiya ng compatibility&#46; Inalis ang
lumang `mcp<2` limitasyon ng default ng Module 09&#46; Walang nanatiling deklarasyon
na humahadlang sa pag&#45;aayos ng orihinal na mga saklaw ng alerto; hindi kapalit ng konklusyong iyon ang
mga naharang na bagong advisory scan&#46; Tinutukoy ng pribadong imbentaryo ng mga desisyon sa pin
ang mga aktuwal na deklarasyon ng SDK mula sa mga resulta ng malawakang paghahanap sa mga pangalan o
property ng proyekto&#46;

## Mga pagbabago sa protocol at gabay sa seguridad

| Kinakailangan             | Ipinatupad o sinubukan                                                                                                             | Limitasyon                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Stateless na core          | Tunay na discovery; kahilingan `_meta`, pagkakakilanlan ng server, kumpletong resulta; walang legacy handshake/header ng session sa mga nasubok na modernong path        | Hindi ito komprehensibong upstream SDK conformance suite                                                            |
| Transport               | Mga native na stdio at Streamable HTTP client/server; modernong pagruruta ng HTTP/mga pagsusuri ng resulta                                                  | Kailangang patunayan ayon sa partikular na kapaligiran ang production proxy, browser, deployment at mga patakaran sa origin              |
| MRTR                    | Aktuwal na paglutas ng input na pag&#45;aari ng client/integrasyon ng provider, mga typed response at protektadong state sa mga naaangkop na sample                 | Ang integrity ay hindi nangangahulugan ng minsanang paggamit o idempotency ng epekto; maaaring maulit ang epekto sa eksaktong awtorisadong replay |
| Ebidensiya ng discovery      | Tahasan na nagpapadala ng discovery ang mga Python client, nagpapatunay sa `DiscoverResult`, at saka gumagamit nito                                                   | Ang sapilitang mode `discover()` lamang ay maaaring magbalik ng sintetikong naka&#45;cache na datos at hindi patunay ng wire                       |
| Gawi ng/result cache   | Saklaw ng mga raw na pagsusuri ang `resultType`, mga field ng cache, pagkakakilanlan ng server, deterministikong paglilista at mga di&#45;wasto/o nawawalang input sa mga pinangalanang suite       | Hindi patunay ang normalisasyon ng Inspector para sa bawat raw na field                                                 |
| Pagination              | Hindi nagbabagong katalogo ng 12 resource, mga pahinang may tig&#45;aapat na item, pagpapatunay ng cursor, mga nababasang entry at mga luma o/di&#45;wastong cursor error                  | Walang pahayag tungkol sa snapshot semantics ng production na may maraming writer                                                      |
| Mga hindi na ginagamit na feature     | Sampling/Roots/Mga pagkakaiba sa logging, kasalukuyang kapalit, mga subscription na kailangang piliin/paglalabel sa progress at Tasks&#45;extension                | Walang pahayag na na&#45;deploy o sinubukan ang bawat opsyonal na extension                                            |
| OAuth at awtorisasyon | Mga responsibilidad ng resource&#45;server kumpara sa client/provider, audience/issuer/mga pagsusuri ng scope, walang pagpapasa ng token, CIMD/PKCE/gabay sa SSRF | Hindi napatunayan ang integrasyon ng interactive na issuer at mga kontrol sa production na multi&#45;tenant                              |
| Tiwala at mga side effect  | Awtorisasyong nakatali sa tumatawag, limitadong input, pinakamababang pribilehiyo, hindi pinagkakatiwalaang nilalaman ng tool at gabay sa pag&#45;aayos                      | Walang pangkalahatang pahayag na nagpapatupad ng awtorisasyon ang mga handle, annotation o filter ng nilalaman                         |

Nagbunga ng **19** tugma ang paghahanap ng mga lumang pattern sa sinusubaybayang source; ikinlasipika ang mga ito sa halip na
alisin nang walang pagsusuri&#58; apat na wastong tawag sa C# stdio&#45;builder, anim na assertion na
wala ang mga header ng session, isang naka&#45;embed na assertion ng sampling method ng MRTR, isang pagsisimula ng RSA
key&#45;generator, at pitong paggamit ng/klase ng SDK sa mga pagsusuri&#46; Hindi pinatutunayan ng mga ito ang legacy na gawi ng wire&#46; Nanatiling sadyang nilagyan ng label ang mga makasaysayang paghahambing, `ClientSession`
tahasang external compatibility mode, alias ng CLI at mga paliwanag tungkol sa hindi na ginagamit na feature&#46;
Nanatiling sadyang nilagyan ng label ang mga makasaysayang paghahambing,
tahasang external compatibility mode, alias ng CLI at mga paliwanag tungkol sa hindi na ginagamit na feature&#46;

Iniulat sa isang nakatuong, independiyenteng static review ng binagong mga trust boundary sa production
na **walang bagong kahinaan sa source na may mataas na kumpiyansa sa saklaw na sinuri nito
&#42;&#42;**. Hindi ito pagtatasa sa buong baseline, runtime, dependency, deployment o pormal na seguridad&#46; Pinananatili sa limitadong ebidensiya ang mga limitasyon sa edge case ng SDK; walang
natuklasang sensitibong isyu na inilathala bilang pampublikong advisory&#46;
Ebidensiya at mga kakulangan ng scanner

## Ebidensiya at mga kakulangan ng scanner

| Pagsusuri                           | Kasalukuyang ebidensiya                                                                                                              | Paglilinaw                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Mga orihinal na saklaw ng alerto sa GitHub    | Nagkasundo ang lahat ng 185 orihinal na ID sa snapshot noong Dis 3&#58; 182 bukas at tatlong baseline&#45;stale na naayos na; 182 ang bagong nalutas nang lokal       | Makasaysayang datos, hindi kasalukuyang estado ng alerto; hindi saklaw ng mga bagong advisory o pagsasara ng live na alertong ibinibilang sa gawaing ito         |
| Mga npm audit                      | Pumasa ang ilang audit na may limitadong saklaw; nagbalik ng HTTP ang ilang huling pag&#45;refresh `429`; napanatili ang mga direktang pagkabigo ng TLS sa endpoint            | **HINDI NAPATUNAY** kung saan nabigo; hindi resulta ng audit sa modernong migration ang naunang mga graph na para lamang sa seguridad             |
| NuGet                           | Iniulat ng labindalawang scan ng proyekto na walang kilalang kahinaan sa mga pagsusuri ng compiled&#45;owner                                           | Hindi patunay ng seguridad ng lahat ng application                                                                        |
| Cargo                           | Pumasa ang anim na native audit matapos ayusin; pinanatili ang mga babalang nagbibigay&#45;impormasyon tungkol sa pagpapanatili                                       | Magkaibang sukatan ang mga tugma sa advisory at bilang ng mga instance ng alerto sa GitHub                                     |
| Java dependency-check           | NVD database/Hindi kumpleto ang access sa API                                                                                            | **HINDI NAPATUNAY**, hindi malinis na scan                                                                             |
| Python                          | Napanatili ang naunang ebidensiya ng native audit; naibalik at pumasa ang mga bagong pinned na environment `pip check`                                  | Hindi katumbas ng pag&#45;scan para sa kahinaan ang pagkakapare&#45;pareho ng dependency; hindi pinatutunayan ng mga naunang resulta ang bawat pinal na environment |
| Opsyonal na source build ng Inspector | Mga tahasang override ng Module 10: zero ang resulta ng mga audit sa root, web at launcher; nabigo ang pag-refresh ng hiwalay na CLI subproject `429`/TLS | Magkakahiwalay na pahayag ang source release, publikasyon sa npm, CLI, GUI at audit ng buong puno                           |
| CodeQL                          | Pumasa ang mga PR check ng Module 03 sa limang pagsusuri ng wika; ang [`main` run sa `5fea3b7`][main-codeql] ay pumasa sa lahat ng anim (nagdaragdag ng Actions)   | Hindi patunay ng konfigurasyon sa buong repository ang mga naobserbahang run; ang mga setting ng default-setup ay **HINDI NAPATUNAYAN**       |
| Mga lihim                         | May natagpuan ang huling redacted na scan ng working tree na isang hindi nagbagong JWT ng lab na paso na; walang kumpirmadong aktibong kredensyal; hindi naa-access ang API         | Hindi ito pagsusuri sa bisa ng kredensyal o kumpletong pag-scan sa history; walang ginawang pag-rotate o muling pagsulat sa history                      |

Ginamit sa mga pagsusuri ng Inspector CLI ang opisyal na source commit
`2069a1a4d8c777360621f4c90c04017012bd5fae`. Itinatag ang bersyon `2.17.0` mula sa source na iyon ang
pagpapatupad. Hindi naging available ang pagtutugma sa publikasyon sa npm.
Inilalarawan sa Module 10 ang makitid at nauulit na mga override para sa opsyonal na tool, at hiwalay na
patunay ng GUI; hindi pinatutunayan ng mga resultang iyon ang malinis na CLI tree na ginamit sa ibang bahagi.

## CI, saklaw ng mga update at muling paggawa

[PR #1281][pr1281] nagdagdag ng native na validation na may path filter, pagtuklas ng manifest,
mga dependency edge ng shared suite, at saklaw ng Dependabot. Na-merge ito sa
`main`.

### Kasalukuyang naka-host na ebidensya sa `main`

Sa `main` commit `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, na kinabibilangan ng lahat ng
PR para sa migration at paglalakbay ng baguhan:

- Ang [sample validation run][main-ci] (push event; [kahulugan ng
  workflow](.github/workflows/samples-ci.yml)) **ay nagtagumpay: 29 sa 29 na job
  ang pumasa**. Kabilang dito ang selection job at **28 native na execution unit**
  (6 Cargo, 8 Maven, 3 npm, 2 NuGet at 9 pip). Walang na-skip.
- Ang [CodeQL run][main-codeql] ay pumasa sa lahat ng **anim na** analysis job: Rust,
  Actions, Python, JavaScript,/TypeScript, Java,/Kotlin at C#. Iniulat ng GitHub na
  ang event nito ay `dynamic`; nananatiling HINDI NAPATUNAYAN ang aktuwal na konfigurasyon ng default-setup
  **HINDI NAPATUNAYAN** (tingnan ang [talahanayan ng mga setting](#historical-security-alert-snapshot-and-local-applicability)).
- Pumasa ang lokal na muling pagtakbo sa parehong commit sa **50** mga regression sa imprastraktura
  (naitala ng naunang snapshot sa ibaba ang 49). Muli ring
  natuklasan ng buong ulat ng selection ang **71** entry ng direktoryo sa mga ecosystem/na sumasaklaw sa **99** mga sinusubaybayang
  manifest at lock file, **28** mga executable unit at **43** miyembro na saklaw
  ng shared suite.

Karamihan sa mga sumunod na PR para sa paglalakbay ng baguhan ay dokumentasyon, ngunit apat sa mga ito ay
(#1323, #1325, #1329 at #1332) nagbago rin ng mga notebook, code o test, at
binago ng PR #1332 ang sample registry. Naganap ang mga pagbabagong iyon matapos ang ebidensya ng tracker ng module na nauna sa merge; ang matagumpay na naka-host na run sa
ay sumasaklaw sa mga ito. `main` Hindi pinatutunayan ng run na iyon ang aktibong access ng provider, paggana ng graphical tool o assistive technology, pagkapribado ng Windows token file, o bawat halimbawa ng inline na
dokumentasyon.
Walang naka-host na execution unit ang Modules 00, 01 at 12; ang ebidensya ng mga ito ay ang
naunang lokal at inline na pagsusuring nakatala sa itaas, hindi ang naka-host na matrix.
Makasaysayang ebidensya bago ang merge
Sa naunang pinagsamang snapshot ng source

### nananatili ang mga tahasang klasipikasyon ng mga orihinal na audit candidate.

Saklaw ng mga entry ng direktoryo sa mga natuklasang ecosystem ang (`a76d99d1…`):

- **77** mga sinusubaybayang manifest
- **71** at lock file./Sinasaklaw ng mga native na execution unit ang sarili ng mga ito at ang **99** mga miyembro ng shared suite; walang isa man sa 71 entry na iyon ang tahimik na inalis.
  Pumasa ang mga regression sa imprastraktura, kabilang ang aktuwal na saklaw ng Dependabot-YAML,
- **28** pagination ng standalone client, **43** routing ng helper
  at mga sinusubaybayang solution path.
- **49** Natagpuan sa muling ginawang static inventory ang
  mga deklarasyon ng dependency at/mga na-parse na/Python file. Hindi nangangahulugan ang pag-parse ng syntax na naipatupad ang program.
  Gumagamit ang mga bilang ng magkakaiba at tahasang denominator. Hindi inuulit ang shared suite para sa bawat production project. Hindi lahat ng inline na halimbawa ng Markdown ay pinapatakbo ng
- workflow; hindi dapat ilarawan ang hiwalay na ebidensya ng apat na wika ng Module 01 bilang saklaw ng naka-host na matrix. **72** Pinananatili ang eksaktong array ng mga argumentong install
  build **96** at test para sa bawat unit sa

sample registry
at ipinapaliwanag sa
dokumentasyon ng runner
. Itinuturing na pagkabigo ang mga nawawalang command, nonzero na exit at walang natuklasang test, sa halip na maging mga skip.

Gumagawa ang command sa itaas ng lokal na ulat ng selection; huwag i-commit ang mga nabuong log/o mga authenticated na export. Hindi packaging build ang pag-compile ng syntax ng Python,/at hindi katumbas ng matagumpay na application matrix ang matagumpay na selector.
[Ang](../../.github/samples.json) unang integration run
[ay bumagsak dahil sa maling solution path ng Module 04](.github/scripts/README.md)at nawawalang 10 na manifest ng naunang Module 08. Ibinigay ang mga huling ito ng
kanilang mga migration. Kinumpirma ng ikalawang run ang depekto sa solution path. Itinama ito sa PR

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

1281, kasama ang regression na bumibigo bago gawin ang pagwawasto. Pumasa ang
ikalawang run sa 28 iba pa nitong job, kabilang ang 10 kapalit ng Module 08.
Ang

naayos na pinagsamang source run [ay nag-validate sa rebisyon bago ang merge][initial-ci] TAGUMPAY, pumasa ang 29 sa 29 na job
Binubuo ang mga ito ng discovery/at infrastructure job, kasama ang lahat ng
28 native na execution unit
Walang job na #nakabinbin, kinansela, bumagsak o na-skip nang basahin ang huling resulta. Umiiral pa rin ang mga nakadokumentong skip sa test case, gaya ng kaso ng live database; hindi pinatutunayan ng matagumpay na mga job ang saklaw ng live integration o bawat halimbawa sa inline na dokumentasyon.
Kasaysayan ng integration/Inihanda ang mga PR ng module bilang mga native stack at hiwalay na PR, pagkatapos ay na-merge sa
noong Disyembre 3, 2026. Pinanatili ang dating pagkakasunod-sunod ng pagsusuri bilang [sanggunian:][final-ci] Native stack
`a76d99d1…`: **pagkatapos**. Native stack
, pagkatapos **ginagamit ng .NET suite ng Module 04 ang helper ng Module 03.**. Native stack
pagkatapos
hiwa-hiwalay ang natitirang mga PR ng module. Nasa
ang mga update sa makasaysayang dokumento ng root; nasa

### ang ulat na ito at ang imprastraktura ng CI

sinuri ang mga guard ng base ng stack
at pagkakasunod-sunod ng `main` head
at queue bago ang pagpaparehistro, at ang eksaktong

- Opsyonal na source build ng Inspector **1287**: [#1278][pr1278] Mga tahasang override ng Module 10: zero ang resulta ng mga audit sa root, web at launcher; nabigo ang pag-refresh ng hiwalay na CLI subproject [#1284][pr1284].
- TLS **1299**: [#1279][pr1279], [#1289][pr1289]Magkakahiwalay na pahayag ang source release, publikasyon sa npm, CLI, GUI at audit ng buong puno [#1301][pr1301];
  CodeQL
- Pumasa ang mga PR check ng Module 03 sa limang pagsusuri ng wika; ang **1300**: [#1277][pr1277] run sa [#1290][pr1290].
- ay pumasa sa lahat ng anim
  nagdaragdag ng Actions [#1280][pr1280]Hindi patunay ng konfigurasyon sa buong repository ang mga naobserbahang run; ang mga setting ng default-setup ay
  [#1281][pr1281].

Stack base/pagkakasunod-sunod/ulo/mga queue guard
na-verify ang mga postcondition pagkatapos. Ang pagpaparehistro ng stack ay **hindi** mismo nag-merge
ng mga PR, nag-enable ng auto-merge, nag-dismiss ng mga alerto, nag-rebase ng mga branch ng ibang may-ari, o nagbago
mga setting. Nakatala ang mga kasunod na merge sa kasaysayan ng PR.

## Dokumentasyon at natitirang gawain ng operator

Ang mga orihinal na kumpirmadong nawawalang lokal na sanggunian at retiradong destinasyon ay
inayos o inalis sa pamamagitan ng mga PR ng kani-kanilang module. Sinuri ang mga kapalit na link; hindi ito hinulaan. Nananatiling
hindi beripikado ang mga destinasyong may paghihigpit sa pag-access na/nakadepende sa mga kundisyon
at tahasang hindi beripikado. Hindi nangangahulugan ang ebidensiya mula sa limitadong lint na malinis ang buong repositoryo: isiniwalat sa mga indibidwal na PR ang mga natitirang isyu sa pag-format, lalo na ang mahahabang linya sa Modules 01
04 at/02/ilang advanced na materyal. Sa isang kumpletong pagsusuri ng mga Markdown link bago ang merge, nalutas ang
818 lokal na sanggunian
sa **mga dokumento** Sa **174
449 na panlabas na target**. nagtagumpay ang **; nananatiling hindi beripikado ang walo**, **441** dahil sa mga tinanggihang
kondisyonal na tugon, pag-timeout ng network, o dalawang/pahinang pang-nabigasyon ng GitHub na nagbalik ng hindi awtorisadong HTTP 404. Hindi pinatunayan ang mga anchor, raw HTML, URL sa runtime, at asal ng UI kapag naka-sign in. Sa hiwalay na lokal-lamang na pagsusuri
sa mga dokumentong Ingles sa refresh na ito
sa labas ng
at (natukoy ang `translations/` 1,520 lokal na sanggunian sa file
`translated_images/`) sa **175 dokumento** at walang talagang nawawalang target; false positive sa code fence ang nag-iisang na-flag na item **sa**
. Gumamit ito ng ibang paraan ng pagbibilang kumpara sa mga makasaysayang bilang sa itaas, kaya hindi maihahambing ang dalawang pangkat; hindi rin nito muling sinuri ang mga panlabas na link, na nananatiling
HINDI BERIPIKADO `03-GettingStarted/10-advanced/README.md`para sa pinagsamang estado.
Kailangang muling isalin, pagkatapos ng pagsusuri, ang bawat binagong English Markdown source. Nakalista sa PR ng bawat module at beginner-journey ang mga eksaktong source path nito; nasa pinaghihigpitang
final **ang pinagsamang listahan para sa mga PR ng migration. Binabago rin ng refresh na ito ang**
at

Huwag mano-manong i-edit ang mga nabuong salin. Sa
commit
, walang commit na `retranslation-paths.json` nakabago sa
mula noong Disyembre 2, 2026, kaya nahuhuli ang mga isinaling kopya sa mga pinagsamang pagbabagong Ingles. Tanging `README.md`, `changelog.md` ang sinusubaybayan sa ilalim ng `REMEDIATION_REPORT.md`.
; wala sa checkout na ito ang workflow ng pagsasalin na `main` tumutukoy sa `5fea3b7`. Kailangang kumpirmahin ng mga maintainer ang pinananatiling proseso ng Co-op Translator sa halip na ipagpalagay na naisagawa ang muling pagbuo.
Nangangailangan ang mga natitirang hakbang ng awtorisadong maintainer o aprubadong kapaligiran: `translations/` Ngayong na-merge na ang mga PR, patakbuhin muli ang lahat ng naka-pahinang pag-export ng alerto at mga bagong native advisory scan, at ihambing ang mga ito sa makasaysayang snapshot sa itaas.
Huwag ituring na sarado na ang mga alerto dahil lang na-merge ang mga patch. Itugma muna ang tatlong `samples-ci.yml` tala sa baseline na luma na bago mag-dismiss ng anuman.
`.github/workflows/`Kumpirmahin ang secret scanning, push protection, mga setting ng security update, at aktuwal na saklaw ng CodeQL. Sundin ang MSRC para sa sensitibong pag-uulat. `AGENTS.md` Kumpletuhin ang mga live na pagsusuri sa issuer
PKCE
CIMD, database

RLS, modelo, cloud

1. proxy, UI at
   deployment gamit ang mga aprubadong resource at kredensyal. Huwag ituring na katumbas ng mga integrasyong iyon ang mga mock o loopback fixture.
   Siyasatin ang mga limitasyon ng upstream SDK at ebidensiya ng scanner na na-block, at tiyakin ang kumpletong conformance suite bago magpahayag ng ganap na conformance.
   Muling buuin ang mga salin gamit ang pinananatiling proseso at kumpirmahing
2. naisagawa ito, dahil hindi pa makikita sa mga salin ang pinagsamang mga pagbabagong Ingles.
   Buod
3. na-merge na sa/. Sa/, matagumpay ang hosted Sample validation/para sa 29 sa 29 na trabaho/at ang anim sa anim na pagsusuri ng CodeQL
   ; may mga kasalukuyan at gumaganang offline na kapalit na ngayon ang mga halimbawang panturo ng first party
   , at naitala ang mga natitirang kakulangan. Hindi muling sinuri para sa ulat na ito ang kasalukuyang estado ng Security tab: nauna pa sa mga merge ang 182 bukas na alerto sa makasaysayang snapshot, at hindi ito kasalukuyang bilang.
4. Hindi pa naitatatag ang ganap na sertipikasyon sa deployment, scanner at protocol
   .
5. at
   .

**.:** .
`main`. `5fea3b7`. (.) .
(.) .
.
.
.
. **.**.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->