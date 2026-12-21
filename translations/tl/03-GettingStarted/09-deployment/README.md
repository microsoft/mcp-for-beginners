# Pag-de-deploy ng mga MCP server

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Panggitna. **Tinatayang oras ng pagpaplano:** 60–120 minuto, hindi kasama ang pagse-set up
at paglalaan ng mga resource. **Paunang kailangan:** [Pagsubok](../08-testing/README.md) at ang
yugto ng seguridad na inilalarawan sa [landas ng pagkatuto](../README.md#your-learning-path).

**Paglalakbay:** [Nakaraan: Pagsubok](../08-testing/README.md) |
[Susunod: Praktikal na pagpapatupad](../../04-PracticalImplementation/README.md).

I-package muna ang kasalukuyang MCP server bago pumili ng platform para sa pagho-host. Ang pag-upgrade ng package
lamang ay hindi sapat: kailangang gumamit ang mga naka-deploy na client ng modernong discovery at
magpadala ng metadata ng request at mga header ng pagruruta ng HTTP sa bawat tawag.

## Mga layunin sa pagkatuto

- Pumili sa pagitan ng lokal na subprocess at serbisyo sa network.
- I-package sa container ang kasalukuyang server na nasa repository.
- Tukuyin ang mga kontrol sa awtorisasyon at network na kailangan bago i-deploy sa cloud.

## Mga lokal na subprocess

Sinisimulan ng isang stdio host ang server mismo. Buuin ang
[server na TypeScript-first](../01-first-server/solution/typescript/README.md)
gamit ang Node.js 26.14.0 LTS:
Patakbuhin ang mga command na ito mula sa `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

I-configure ang host upang ilunsad `node` gamit ang ganap na path patungo sa `build/index.js`.
Gumamit ng host na sumusuporta sa `2026-07-28`; dapat i-pin ng mga custom na client ang rebisyong iyon.
Huwag ilagay sa stdout ang mga diagnostic sa pagsisimula.

## Mga Lokal na HTTP Container

Gamitin ang naka-check-in na [Java calculator](../samples/java/calculator/README.md),
na nagpapatupad ng modernong MCP sa halip na isang walang kaugnayang legacy weather server.
Binubuo ng Dockerfile nito ang image gamit ang Java 25 at Maven 3.9.16.

Mula sa `03-GettingStarted/samples/java/calculator`, patakbuhin:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Pinapahintulutan ng override ng address ang serbisyo na makatanggap ng trapiko **sa loob ng container**.
Mananatiling loopback-only ang host port. Huwag baguhin ang binding ng host port para maging
`0.0.0.0` o ilantad ito sa internet: hindi ito isang
remote service na napatunayan ang pagkakakilanlan.

Kumonekta sa Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Gumagamit ang modernong Streamable HTTP ng mga self-contained na POST request, hindi `/sse`,
`initialize`, mga session ID, o isang hiwalay na GET notification stream. Ang SDK
ay nagtatakda `MCP-Protocol-Version`, `Mcp-Method`, at, para sa mga pinangalanang operasyon,
`Mcp-Name`, alinsunod sa JSON-RPC body.

## Pag-deploy sa cloud

Ang mga serbisyo ng container, Kubernetes, at angkop na serverless platform ay kayang mag-host ng
parehong protocol. Bago ilantad ang lokal na halimbawang ito, ipatupad at beripikahin ang:

1. HTTPS at awtorisasyong sumusunod sa
   [kasalukuyang mga kinakailangan sa awtorisasyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Eksaktong mga pinagkakatiwalaang patakaran sa Host at Origin para sa naka-deploy na endpoint.
1. Pag-iimbak ng mga sikreto, pagpapatunay sa audience ng token, at awtorisasyon sa bawat operasyon.
1. Mga limitasyon sa kahilingan, pagkansela, mga timeout, mga probe para sa kalusugan, at pag-log sa stderr o telemetry.
1. Pinagsasaluhang matibay na storage para sa mga tahasang application handle kapag kinakailangan, na may
   pag-uugnay sa tumatawag, pag-expire, at awtorisasyon sa bawat operasyon.

Huwag gamitin ang mga session ng protocol bilang pagkakakilanlan o awtorisasyon. I-configure ang
client para sa naka-deploy na `/mcp` endpoint at tiyakin ang discovery, bawat inilalantad na
tool, pagtanggi sa routing-header, at error para sa hindi sinusuportahang bersyon `-32022`.

**Mga limitasyon sa validation:** tumatakbo ang mga lokal na Java protocol test nang walang cloud resources.
pagbuo ng Docker image, paglalaan ng platform, pampublikong ingress, at live cloud
kailangan pa ring suriin ang awtorisasyon sa iyong environment.
Hindi bahagi ng pagsasanay na ito ang deployment sa cloud o paggawa ng mga resource na may bayad.

## Pag-troubleshoot

Kung hindi makapagsimula ang lokal na container, tingnan ang output ng Docker at kung ang port
8080 ay ginagamit na. Kung hindi makakonekta ang Inspector, tingnan kung tumatakbo ang container
at naka-bind sa loopback ang host port.

## Suriin ang iyong pagkaunawa

1. Bakit itinatali ng halimbawa ng container ang port ng host sa `127.0.0.1`?
2. Mekanismo ba ng pagpapatotoo ang isang sesyon ng protocol ng MCP?

Nililimitahan ng loopback binding ang pag-access mula sa ibang mga host. Hindi
mekanismo ng pagpapatotoo ang mga session ng protocol; sa halip, maglapat ng awtorisasyon sa bawat operasyon.

## Buod

Magpatakbo ng mga lokal na server nang may limitadong pagkakalantad, at tiyakin ang transportasyon at awtorisasyon
mga kontrol bago mag-deploy ng server para sa malayuang pag-access.

## Mga Karagdagang Mapagkukunan

- [Pangkalahatang-ideya ng Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Mga kinakailangan sa transportasyon ng MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Pinakamahuhusay na kasanayan sa seguridad ng MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Ano ang susunod

Magpatuloy sa [praktikal na implementasyon](../../04-PracticalImplementation/README.md).
Para sa opsyonal na mas malalim na pag-aaral, tuklasin ang [mga advanced na paksa tungkol sa server](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->