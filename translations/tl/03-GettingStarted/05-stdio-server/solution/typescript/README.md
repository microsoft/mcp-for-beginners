# TypeScript na stdio server

Nakatuon ang araling ito sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Magpatakbo ng lokal na MCP server na nakikipag-ugnayan sa pamamagitan ng karaniwang input at output.
Sinisimulan ng host ang server bilang subprocess at nagpapalitan ito ng mga nakaayos na JSON-RPC
request at response sa pamamagitan ng mga stream na iyon.

## Mga matututuhan mo

Tumuklas at tumawag ng mga tool gamit ang stdio transport.

## Mga paunang kailangan

Gamitin ang Node.js 26.14.0 LTS at ang modular SDK 2.4.0.
Kasama ang halimbawang ito sa [aralin tungkol sa stdio](../../README.md).

## Mag-set up at magpatakbo

Mula sa direktoryong ito:

```sh
npm ci
npm run build
npm run inspector
```

Piliin ang modernong panahon ng protocol sa Inspector. Para sa pagsusuring CLI lang:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Kasama sa listahan ng mga tool ang `add`, `multiply`, `get_greeting`, at `get_server_info`.
Halimbawa, `add` na may `a` nakatalaga sa `2` at `b` nakatalaga sa `3` ibinabalik ang
`2 + 3 = 5`.

Kung hindi makita ng registry ng package mo ang Inspector 2.18.0, gamitin ang
[mga tagubilin sa pagbuo mula sa source](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
bilang alternatibong CLI lang.

Tawagin ang `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, at `get_server_info()`.
`serveStdio(createServer)` namamahala sa pagtuklas at sa mga modernong request envelope
(impormasyong kasama sa bawat request). Nagdaragdag ang SDK ng mga field na pang-wire `resultType`
at pang-cache upang ilarawan ang pagiging kumpleto at muling paggamit ng mga response; hindi nag-i-initialize ng MCP session ang mga tumatawag.
Napupunta sa stderr ang mga diagnostic sa pagsisimula, hindi kailanman sa stdout.

`npm start` naghihintay ng JSON-RPC input at hindi nagbubukas ng HTTP port. Karaniwang
sinisimulan mismo ng host ang prosesong ito. Gumamit ng host na sumusuporta sa `2026-07-28`
pagtuklas at i-pin ang bersiyong iyon sa halip na ipagpalagay ang default ng SDK.

## Pag-troubleshoot

Kung hindi masimulan ng Inspector ang server, tiyaking `npm ci` at `npm run build`
ay nakumpleto sa direktoryong ito bago subukang muli.

## Suriin kung naunawaan mo

Nagbubukas ba ng HTTP port ang `npm start` ? Hindi. Naghihintay ang server ng mga stdio message.

## Buod

Sinisimulan ng MCP host ang server bilang subprocess at nagpapalitan ng mga mensahe sa pamamagitan ng stdio.

## Ano ang susunod

Magpatuloy sa [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->