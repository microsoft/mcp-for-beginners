# Pagpapatakbo sa sample na ito

Para sa araling ito, kailangan ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Mga matututuhan mo

Magsimula ng server at suriin ang tool, resource, at prompt nito.

## Mga paunang kailangan

Kailangan mo ng [Node.js](https://nodejs.org/) 26.14.0 LTS, na may kasamang `npm` npm `npx`. Gumamit ng sinusuportahang LTS release.
Kasama sa sample na ito ang [iyong unang server](../../README.md). Nagbibigay ito ng
tool para sa pagdaragdag, resource para sa pagbati, at prompt para sa pagsusuri ng code. Patakbuhin ang mga command
sa ibaba mula sa direktoryong ito.

## Mga konsepto

Nagsasagawa ng aksyon ang isang tool, nagbibigay ng data ang isang resource, at nagbibigay ng
magagamit-muling mensahe ang isang prompt. Ipinapadala ng stdio ang mga mensahe ng MCP sa karaniwang
input at output ng isang proseso.

## -1- I-install ang mga dependency

```bash
npm ci
```

## -2- Buuin ang sample

```bash
npm run build
```

Kino-compile nito ang `src/index.ts` papunta sa `build/index.js`.

## -3- Patakbuhin ang sample

```bash
npm start
```

Gumagamit ang server ng stdio transport, kaya wala itong inililimbag at naghihintay ito ng client sa stdin. Pindutin ang `Ctrl+C` para ihinto ito.

## -4- Subukan ang sample

Hindi mo kailangang panatilihing tumatakbo ang server mula sa hakbang 3: nagsisimula ang inspector ng sarili nitong kopya ng server. Patakbuhin ang sumusunod na command:

```bash
npm run inspector
```

Dapat nitong simulan ang isang web server na may biswal na interface para masubukan mo ang sample na ito.

Kapag nakakonekta na ang server:

- subukang ilista ang mga tool at patakbuhin ang `add`, gamit ang mga argumentong 2 at 4; dapat lumabas ang 6 sa resulta.
- pumunta sa resources at resource templates at piliin ang `greeting`, maglagay ng pangalan at dapat kang makakita ng pagbating may pangalang inilagay mo.
- pumunta sa prompts at piliin ang `review-code`, maglagay ng code at dapat kang makakita ng prompt na humihiling na suriin ito.

### Pagsubok sa CLI mode

Node.js app ang inspector na pinatakbo mo. Maaari mo rin itong ilunsad sa CLI mode sa pamamagitan ng pagpapatakbo ng sumusunod na command:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Inililista nito ang mga tool ng server. Kasama sa output ang isang `add` tool na may mga numerong
`a` at `b` input, gaya ng sumusunod; maaari ring lumitaw ang karagdagang metadata:

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

Para tumawag ng tool, i-type ang:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Kasama sa ibinalik na teksto ang `3`, gaya ng sumusunod; maaaring lumitaw ang karagdagang metadata
rin:

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

Para basahin ang greeting resource, i-type ang:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

May kasamang pagbati ang ibinalik na nilalaman, gaya ng sumusunod; maaari ring lumitaw ang karagdagang
metadata:

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> Magbasa pa tungkol sa [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Pag-troubleshoot

Kung hindi mahanap ng npm registry ang Inspector 2.18.0, gamitin ang
[mga tagubilin sa pagbuo mula sa source](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
para buuin ang CLI nito. Hiwalay ang CLI na binuo mula sa source sa web UI.

## Suriin ang iyong pagkaunawa

Kailangan bang patuloy na tumatakbo ang server mula sa hakbang 3 para magamit ang Inspector? Hindi. Sinisimulan ng Inspector
ang sarili nitong server.

## Buod

Nagbibigay ang server ng tool, resource template, at prompt sa pamamagitan ng stdio.

## Ano ang susunod

Magpatuloy sa [iyong unang client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->