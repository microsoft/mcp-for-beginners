# Mga low-level na handler ng tool

Itinatampok sa araling ito ang [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Magpatakbo ng lokal na server na may naka-type na registry ng tool at mga low-level na handler ng request.

## Mga matututunan mo

Maglista ng mga tool at patunayan ang mga argumento ng mga ito bago tawagin ang isang handler.

## Mga kinakailangan

Gumamit ng Node.js 26.14.0 LTS at modular SDK 2.4.0. Pinananatili ng halimbawang ito ang isang naka-type na
registry ng tool at nag-i-install ng mga low-level na handler para sa mga string method para sa `tools/list`
at `tools/call` sa pamamagitan ng `McpServer.server`. Pinapatunayan ng Zod ang mga argumento bago
patakbuhin ang mga callback; idinaragdag ng SDK ang modernong envelope ng request at response.
Repasuhin muna ang [aralin tungkol sa advanced na server](../../README.md) .

## Mag-install, mag-build, at magpatakbo

Mula sa direktoryong ito:

```sh
npm ci
npm run build
npm start
```

Isinusulat ng server ang mga diagnostic sa pagsisimula sa stderr at naghihintay ng JSON-RPC sa
stdin. Hindi nangangahulugang may problema kapag walang output sa stdout. Ihinto ito gamit ang **Ctrl+C**.

## Subukan

```sh
npm test
```

Binubuo ng test ang sample, sinusuri ang mga arithmetic callback at JSON schema,
at tinatawag ang parehong tool sa pamamagitan ng opisyal na SDK client na naka-pin sa `2026-07-28`.

Gamit ang Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Kasama sa listahan ang `add` at `subtract`, na parehong nangangailangan ng numerikong `a` at `b`.
Nagbabalik ang tawag ng resulta ng text na naglalaman ng sagot ng callback `3`.
Kasama rin sa resulta ng tool ang mga ibinigay na argumento; gumamit ng mga hindi sensitibong
halaga kapag sinusubukan ang halimbawa.

Gamitin ang `--tool-name add2` para subukan ang hindi kilalang tool, o `--tool-arg a=1 c=2`
para hindi isama ang kinakailangang `b`. Maaaring tanggihan ng Inspector ang mga hindi kilalang pangalan bago ipadala ang tawag;
direktang maaabot ng tawag ang resulta ng `isError: true` . Ang mga di-wastong
argumento ay nagbabalik ng error ng tool na may diagnostic ng Zod, hindi ng matagumpay na
resulta ng arithmetic.

Tingnan ang [shared na suite ng protocol](../../../tests/javascript/README.md) para sa
mga raw na pagsusuri sa wire at ang fallback ng Inspector mula sa opisyal na source kapag wala sa registry
ang naka-pin na release.

## Pag-troubleshoot

Kung hindi mahanap ng isang command ang nabuong file o package, patakbuhin ang `npm ci` at
`npm run build` sa direktoryong ito bago subukang muli.

## Suriin ang iyong pagkaunawa

Ano ang mangyayari kapag hindi ibinigay ng tumatawag ang kinakailangang argumento? Nag-uulat ang validator ng
error ng tool sa halip na magbalik ng resulta ng arithmetic.

## Buod

Inilalarawan ng registry ang mga tool at pinapatunayan ang mga argumento ng mga ito bago ipadala ang tawag.

## Ano ang susunod

Bumalik sa [aralin tungkol sa advanced na server](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->