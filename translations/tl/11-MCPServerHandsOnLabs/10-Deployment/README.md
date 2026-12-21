# Mga estratehiya sa deployment

Layunin ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gumamit ng CPython **3.13.17**, **mcp 2.3.0**, at opsyonal na Inspector **2.18.0**.
Ipa-package sa yugtong ito ang [shared na lokal na app](../solution/README.md), pagkatapos ay
magtatakda ng hiwalay na pagsasanay sa pagtanggap para sa remote deployment.
Maglaan ng 45–90 minuto, hindi kasama ang setup at provisioning. Basahin muna ang
[pagsubok](../08-Testing/README.md) kailangan munang gawin. Para mabuo ang opsyonal na image, kailangan ang
Docker; para magkaroon ng aktuwal na access sa database, kailangan ang lab 04. Isa itong pagsasanay sa disenyo ng remote deployment na
nangangailangan ng karagdagang implementasyon at mga aprubadong Azure resource.

## Mga layunin sa pagkatuto

- I-package ang server gamit ang multi-stage na container build.
- Planuhin ang deployment sa Azure Container Apps gamit ang ligtas na networking.
- I-configure ang availability at recovery ng PostgreSQL.
- Idisenyo ang mga deployment pipeline at mga gate para sa promotion.
- Mag-scale batay sa nasukat na limitasyon ng resource.
- Subaybayan ang mga deployment at magsanay ng rollback.

## I-package ang stdio app

Basahin ang [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) at
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Gumagamit ang build ng CPython 3.13.17,
ini-install ang mga direktang dependency na naka-pin ang mga bersyon sa isang virtual environment sa build stage,
at ang runtime source lang ang kinokopya sa huling image na hindi gumagamit ng root. Hindi nito isinasama ang `.env`,
mga test file, cache, at lokal na virtual environment.

Mula sa `solution`, sa isang makinang pinili mong lagyan ng Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Ang pangalawang command ay isang stdio process na naghihintay ng MCP client. Hindi ito
naglalathala ng port o gumagawa ng HTTP service. Ipa-launch ito sa isang compatible na host
`docker run --rm --interactive` na nagpapasa ng environment, o magpadala rito ng mga request
sa pamamagitan ng test client. Huwag gumamit ng pseudo-TTY dahil maaari nitong masira ang stdio framing.

Dapat maabot mula sa container ang database route **mula sa container**; ay hindi ang PostgreSQL listener ng host. Gumamit ng aprubadong pribadong
`localhost` koneksyon at wastong configuration ng TLS. Huwag ilantad ang isang shared na database sa
lahat ng interface para lang gumana ang koneksyon ng halimbawa.
Hindi kailangan ng mga health tool ng sales

Ang/schema/ay hindi nangangailangan ng mga kredensyal ng provider. Kailangan din ng container
search ng aprubadong hindi interactive na kredensyal ng Entra o ng
managed identity sa angkop na host. Hindi awtomatikong makikita sa image ang pag-login sa Azure CLI sa host ng developer.
Huwag kailanman mag-embed ng mga kredensyal sa mga layer.

Buuin, patakbuhin, at i-scan ang container sa sarili mong environment. Hindi patunay ang wastong syntax ng
Dockerfile na gagana sa bawat platform ang base image, mga binary wheel, o container network.
sa bawat platform.

## Magdisenyo ng remote deployment sa Container Apps

Inaasahan ng Azure Container Apps ang isang workload na may ingress/listener; ang isang stdio process
ay hindi network server. Huwag i-deploy ang image na ito sa likod ng public ingress at
sabihing gumagana itong MCP endpoint. **Ingress** ang ruta kung saan pumapasok sa isang serbisyo ang mga kahilingan sa network; ang
isang **listener** ang tumatanggap sa mga kahilingang iyon sa isang port.

Para sa remote extension exercise, ipatupad at subukan muna ang
[hangganan ng awtorisasyon ng HTTP](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Gamitin ang kasalukuyang stateless Streamable HTTP app ng opisyal na SDK na may identity na saklaw ng bawat request.
Gawing pampubliko ang metadata ng awtorisasyon ayon sa hinihingi, protektahan ang mga tool route,
at i-validate ang Host/at Origin sa naaangkop na layer. Huwag gumamit ng connection
affinity, session cookie, o tenant na global sa instance para magdala ng awtoridad.

Gamit ang mga aprubadong Azure tool at nirepasong infrastructure template:

1. Piliin ang nilalayong subscription/resource group, rehiyon, pribadong network,
   registry, at badyet. Suriin ang mga iminungkahing pagbabago bago gumawa ng mga resource.
1. Bumuo/at i-scan ang image para sa authenticated HTTP extension; itala ang hindi nagbabagong
   digest nito, resolusyon ng mga dependency, rebisyon ng source, at ebidensya ng protocol.
1. Ilaan ang PostgreSQL Flexible Server gamit ang pribadong koneksyon at TLS,
   paganahin ang aprubadong bersyon ng pgvector extension, at paghiwalayin ang mga identity para sa provisioning,
   ingestion, at runtime na read-only.
1. I-configure ang managed identity para sa access sa Azure OpenAI at mga reference ng secret para sa
   anumang natitirang kredensyal. Huwag mag-imbak ng mga connection string sa source control.
1. I-configure ang listener ng Container Apps/target port, tahasang patakaran sa ingress,
   timeout ng request, limitasyon ng resource, at metadata ng authorization server.
1. I-deploy sa isang pinaghihigpitang staging environment at isagawa ang mga test sa protocol, token,
   Origin/Host, paghihiwalay ng tenant, pagkansela, at pagkabigo ng dependency.
1. Mag-promote lamang kapag pumasa ang mga pagsusuring iyon; panatilihin ang dating image/at configuration
   para sa rollback. Alisin ang mga hindi ginagamit na resource ng exercise ayon sa aprubadong proseso.

Mga gawaing ginagabayan ng operator ang mga ito, hindi mga provisioning command na naisagawa o isang
infrastructure template na handa na para sa production. Walang Azure resource o deployment na may bayad na nagagawa
ng mga default na lab test.

## Limitahan ang scaling at tiyakin ang availability

Kalkulahin ang kabuuang posibleng koneksyon bilang **bilang ng replica na minumultiply sa maximum na pool**,
at maglaan ng puwang para sa administrasyon, migration, at ingestion. Mag-scale batay
sa nasukat na kasabay na trabaho, paghihintay sa pool, latency, at quota ng provider, hindi sa bilang ng CPU
lamang. Iwasan ang sunod-sunod na retry matapos mag-throttle ang provider o mag-failover ang database.

Paganahin ang mataas na availability ng PostgreSQL na hinihingi ng organisasyon (HA),
pag-recover sa isang takdang punto sa nakaraan,
panahon ng maintenance, at pagpapanatili ng backup. Subukan ang restore at failover gamit ang
aktuwal na service tier; hindi garantiya ng kawastuhan ng application ang HA availability.
Kailangan pa rin ng ligtas na patakaran sa retry at
pagkansela ang mga read-only na transaction ng application.

## Magtakda ng deployment pipeline

Gamitin ang CI para i-install/at subukan ang app, i-parse ang SQL/configuration, buuin at i-scan ang
image, at maglathala ng hindi nagbabagong artifact. Panatilihin ang deployment sa isang protektadong yugto
na may tahasang pag-apruba ng environment, limitadong saklaw ng identity, at pamantayan para sa rollback.
Huwag ipasa ang mga protektadong secret sa mga job na nagpapatakbo ng hindi pinagkakatiwalaang code.

Pagkatapos ng deployment, subaybayan ang rate ng error ng tool, p95 latency, paghihintay sa database pool,
pag-throttle ng provider, at mga pagtanggi dahil sa paghihiwalay ng store. Muling tiyakin ang rebisyon ng protocol
sa aktuwal na ingress; hindi pinatutunayan ng lokal na SDK test ang gawi ng gateway.

## Pagsasanay

Gumawa ng tala ng pagtanggap para sa staging deployment: rebisyon ng source, digest ng
image, mga setting ng serbisyo, issuer ng auth/audience/mga scope, papel sa database, replica
at mga limitasyon ng koneksyon, mga isinagawang negatibong test, ebidensya ng restore, at tagapangasiwa ng rollback.
Huwag ilarawan ang deployment bilang handa na para sa production hangga't hindi pa natatapos ang mga kinakailangang
pagsusuri.

Suriin ang iyong pagkaunawa: stdio ang ginagamit ng ibinigay na image at wala itong HTTP
listener. Hindi ito magagawang authenticated MCP server ng public ingress lamang.

## Opsyonal: patakbuhin ang parehong tawag sa dalawang aktuwal na replica

[Patakbuhin ang parehong tawag sa dalawang aktuwal na replica](two-replicas/README.md) (45-60 min)
magpapatakbo ng dalawang magkahiwalay na proseso ng server sa likod ng round-robin proxy na may iisang
shared na store. Ire-recycle mo ang isang replica sa gitna ng sequence, ligtas na magre-retry gamit ang isang
operation key, susundan ang iisang W3C trace sa dalawang replica, at gagawing input sa gastos ang mga nasukat na
bilang. Opsyonal at nililimitahan ng badyet ang Azure Container Apps template;
lokal na isinasagawa ang mga sinusuring check.

## Mga natutuhan mo

Magkakaibang gawain ang pag-package, paghahatid sa network, pagpapatotoo, at pagpapatakbo sa cloud
ang mga ito. [Nakaraan: integrasyon sa VS Code](../09-VS-Code/README.md) |
[Susunod: pagsubaybay](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->