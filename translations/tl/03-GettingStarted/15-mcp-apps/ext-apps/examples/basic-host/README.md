# Example: Basic Host

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Isang lokal na reference host na kumokonekta sa mga kasalukuyang MCP server at nagre-render ng
mga tool UI sa pamamagitan ng isang iframe sandbox na may hiwalay na origin. Hindi ito isang pang-production na
hangganan ng seguridad para sa mga arbitraryong application na hindi pinagkakatiwalaan.

Ang basic host na ito ay maaari ring gamitin para subukan ang MCP Apps sa panahon ng lokal na pag-develop.

## Ang Matututuhan Mo

Ikonekta ang host sa isang lokal na server ng app at suriin kung paano nito nirender ang UI ng tool.

## Mga Paunang Kailangan

Gumamit ng Node.js 26.14.0 LTS at isang browser. Magsimula sa isang kumpletong clone ng repository at
suriin ang [aralin sa MCP Apps](../../../README.md).

## Key Files

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - React host
  para sa pagpili ng tool, mga parameter, at pamamahala ng iframe.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Panlabas na
  proxy ng iframe na may pagpapatunay at dalawahang-direksiyong pagpapasa ng mensahe.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Koneksyon sa server,
  pagtawag sa tool, at pagse-set up ng AppBridge.

## Getting Started

Patakbuhin `npm test` para sa pagsusuri ng regression ng tema gamit ang Vitest 4, at
`npm run build` upang i-type-check at i-bundle ang parehong host page.
Buuin muna at simulan ang [App server](../../../code/typescript/README.md).
Pagkatapos, mula sa direktoryong ito, simulan ang host:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Bilang default, kumokonekta ang host sa `http://127.0.0.1:3001/mcp` gamit ang naka-pin na
`2026-07-28` discovery, nang walang SSE o legacy fallback. Dapat bakante ang parehong port ng host na
8080 at 8081. Nagbi-bind lang ang mga server sa `127.0.0.1` at tinatanggihan ang
mga hindi nakalistang Host at Origin. I-configure ang iba't ibang endpoint ng MCP gamit ang isang JSON
array sa `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

Sa browser, piliin ang server at `get-time` tool, pagkatapos ay piliin ang **Tumawag ng
Tool**. Suriin ang ibinalik na timestamp at ang na-render na interface; ang timestamp
ay nag-iiba.

## Architecture

Gumagamit ang halimbawang ito ng pattern ng sandbox na may dalawang iframe upang ihiwalay ang UI:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Bakit dalawang iframe?**

- Tumatakbo ang panlabas na iframe sa hiwalay na origin (port 8081), kaya napipigilan ang direktang
  pag-access sa host.
- Tumatanggap ng HTML ang panloob na iframe sa pamamagitan ng `srcdoc` at nililimitahan ng sandbox
  mga attribute.
- Dumadaan ang mga mensahe sa panlabas na iframe, na bine-verify at ipinapasa ang mga ito.

Binabawasan ng paghihiwalay ng origin at mga paghihigpit sa sandbox ang access sa host DOM.
Suriin ang validation ng message, CSP, mga pinapayagang domain ng resource, at authorization,
at configuration ng deployment bago pagkatiwalaan ang content ng external app.

## Pag-troubleshoot

Kung hindi makakonekta ang host, tiyaking tumatakbo ang app server sa
`http://127.0.0.1:3001/mcp` at bakante ang mga port na 8080 at 8081.
Kung hindi lumitaw ang interface, suriin ang resulta ng tool at buuing muli ang app
UI ng server.

## Suriin ang iyong pagkaunawa

Pinapalitan ba ng mga paghihigpit sa iframe ang pagsusuri sa mga kontrol sa seguridad ng app? Hindi.
Suriin din ang pagpapatunay ng mga mensahe, mga pahintulot, at mga setting ng deployment.

## Buod

Kumokonekta ang host sa isang MCP server at ipinapakita ang naka-link na resource ng app nito.

## Ano ang susunod

Bumalik sa [aralin sa MCP Apps](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->