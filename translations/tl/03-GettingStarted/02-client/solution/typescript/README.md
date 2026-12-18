# Pagpapatakbo sa halimbawang ito

Para sa araling ito, kailangan ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Magpatakbo ng client na nagsisimula at nakikipag-ugnayan sa isang lokal na MCP server.

## Mga matututuhan mo

Kumuha ng prompt, magbasa ng resource, at tumawag ng tool.

## Mga kinakailangan

Kailangan mo ng [Node.js](https://nodejs.org/) 26.14.0 LTS. Gumamit ng sinusuportahang LTS release.
Kasama sa halimbawang ito ang [aralin tungkol sa client](../../README.md).
Patakbuhin ang mga command sa ibaba mula sa direktoryong ito.

## -1- I-install ang mga dependency

```bash
npm ci
```

## -2- Buuin ang sample

```bash
npm run build
```

Kinokompila nito ang server (`src/index.ts`) at ang client (`src/client.ts`)
sa `build/`.

## -3- Patakbuhin ang client

```sh
npm run client
```

Sinisimulan ng client ang server sa pamamagitan ng standard input at output (stdio), kaya hindi mo
kailangan ng hiwalay na terminal para sa server. Kumuha ito ng prompt (isang mensaheng magagamit muli),
naglilista ng mga template ng resource (mga pattern para sa mga address ng resource), binabasa ang
`greeting://hello` resource, tinatawag ang `add` tool, at pagkatapos ay lalabas.

Dapat kang makakita ng resultang katulad nito:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Maaaring may karagdagang metadata ang resulta ng tool.

## Pag-troubleshoot

Kung hindi mahanap ng client ang server, patakbuhin ang `npm ci` at `npm run build` sa direktoryong ito
muna. Inilulunsad ng client ang `build/index.js` sarili nito.

## Suriin ang iyong pagkaunawa

Kailangan ba ng hiwalay na terminal para sa server? Hindi. Sinisimulan ng client ang stdio server.

## Buod

Sinisimulan ng client ang server, ginagamit ang prompt, resource, at tool nito, at pagkatapos ay isinasara ito.

## Ano ang susunod

Magpatuloy sa [aralin tungkol sa LLM client](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->