# Takdang-Aralin sa App na Bato-Papel-Gunting

Ang araling ito ay para sa [Espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Isa itong stdio starter, hindi isang hanay ng mga file na kokopyahin papunta sa ibang proyekto.

## Ang Matututuhan Mo

Palawakin ang pagpapakita ng resulta ng isang tool sa isang MCP App.

## Mga Paunang Kailangan

Suriin ang [aralin sa MCP Apps](../../README.md) at gamitin ang Node.js 26.14.0 LTS
kasama ang kumpletong clone ng repositoryo.

## Buuin at patakbuhin

Mula sa direktoryong ito:

```sh
cd my-app
npm ci
npm run build
```

Mula sa `my-app`, mag-configure ng modernong host na may kakayahan sa MCP Apps upang simulan ang server
gamit ang `node --import tsx main.ts`, o gamitin ang Inspector upang simulan at tawagin ito:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Iniuulat ng resulta kung panalo, talo, o tabla; random ang pinipili ng server.
Sinisimulan ng host o Inspector ang server sa pamamagitan ng standard input at output
(stdio), kaya huwag magpatakbo ng hiwalay na `npm start` para sa koneksiyong iyon.

## Palawakin ang app

Ang `play-rps` tool ay nagli-link sa naka-bundle na `ui://get-time/mcp-app.html` resource.
Palawakin ang presentasyon ng resulta sa `src/mcp-app.ts`, pagkatapos ay buuing muli. Gamitin ang
[kumpletong halimbawa ng HTTP](../../code/typescript/README.md) upang ikonekta ang
kasamang browser host sa halip na mag-configure ng desktop stdio host.

## Pag-troubleshoot

Kung hindi ma-load ang resource ng UI, muling buuin mula sa `my-app` upang mabuo ang HTML nito.
Kung hindi ma-install ang Inspector mula sa iyong registry, tingnan ang
[alternatibong pagbuo mula sa source](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Suriin ang iyong pagkaunawa

Kasama ba sa stdio starter na ito ang browser host? Hindi. Gamitin ang naka-link na HTTP
halimbawa at ang host nito para sa pagsubok sa browser.

## Buod

Ipinapakita ng host ang resource ng isang app na naka-link sa `play-rps` tool.

## Ano ang susunod?

Ihambing ang iyong mga pagbabago sa [kumpletong halimbawa ng HTTP](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->