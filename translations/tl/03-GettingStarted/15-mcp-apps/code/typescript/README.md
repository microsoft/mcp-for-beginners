# Patakbuhin ang sample na MCP App

Para sa bersiyon ng [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Magpatakbo ng lokal na MCP server na nagbibigay ng mga interactive na interface ng app sa isang
host na compatible dito.

## Mga matututunan mo

Simulan ang server, kumonekta sa isang host, at suriin ang resulta ng tool at interface nito.

## Mga kinakailangan

Kumpletuhin ang [aralin tungkol sa MCP Apps](../../README.md), gumamit ng Node.js 26.14.0 LTS, at
magsimula sa isang buong clone ng repository. Kakailanganin mo ang VS Code na may Copilot o ang
kasamang basic host at isang browser.

## Mag-install

1. Pumunta sa *my-app* folder
1. Patakbuhin ang `npm ci` para i-install ang naka-lock na mga dependency ng frontend at backend.

Buuin ang mga deklarasyon ng backend at ang UI ng frontend bago simulan ang server:

```sh
npm run build
```

Sinusuri ng build ang mga uri ng backend at isinusulat ang UI bundle sa `dist/mcp-app.html`.
Hindi kino-commit ang nabuong output. Patakbuhin ang `npm test` para buuing muli at subukan ang
server na walang host na may kakayahang magpakita ng UI.

## Patakbuhin ang backend

`npm start` nagpapatakbo ng dalawang proseso: muling binubuo ng Vite ang UI ng app (`mcp-app.html`)
kapag may mga pagbabago, at `tsx` nagpapatakbo ng server (`main.ts`). Gumagana rin ang script sa
Windows.

May dalawang bahagi ang app na ito: isang bahagi ng backend at isang bahagi ng host.

Simulan ang backend sa pamamagitan ng pagtawag sa:

```sh
npm start
```

Sinisimulan nito ang backend sa `http://127.0.0.1:3001/mcp`. Inilalantad nito ang `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`, at ang application
tool na pinangalanang `ping` (hindi ang inalis nang protocol ping method). Lahat maliban sa `ping`
ay nagli-link sa isang UI resource (`ui://...`) na ipinapakita ng host.

Para lamang sa loopback ang sample at pinapayagan nito ang mga browser origin `http://127.0.0.1:8080`
at `http://localhost:8080`. Huwag gawing pampubliko ang forwarded port. Ang remote
deployment ay nangangailangan ng tahasang pinagkakatiwalaang mga setting ng Host/at Origin, HTTPS, at
authentication; hindi bahagi ng lokal na pagsasanay na ito ang deployment.

## Opsyon 1: Subukan ang app sa Visual Studio Code

Habang tumatakbo ang backend, piliin ang **Copilot** bilang target na session sa VS Code.
Patakbuhin ang **MCP: Add Server**, piliin ang **HTTP**, at ilagay ang
`http://127.0.0.1:3001/mcp`. Pangalanan ang server, piliin ang **Global** >
**Copilot Global**, at suriin ang anumang mga prompt tungkol sa tiwala.

Hilingin kay Copilot na gamitin ang `get-faq` tool ng server at suriin ang resulta ng tool.
Maaaring ipakita ng host na may kakayahan sa MCP Apps ang kaugnay na interface, gaya ng
naunang halimbawa sa VS Code:

![Interface ng FAQ na nagpapakita ng tugon tungkol sa warranty at isang field para sa query.](../../../../../../translated_images/tl/vscode-ui.f2771dcfce25ca0f.webp)

## Opsyon 2: Subukan ang app gamit ang host

May kasama sa araling ito na kopya ng basic host mula sa
<https://github.com/modelcontextprotocol/ext-apps> sa
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Ini-install at binubuo ito nang mag-isa, kaya hindi mo kailangang i-clone ang upstream
repository. May iba pang host sa repository na iyon kung gusto mong sumubok ng iba.

Panatilihing tumatakbo ang backend mula sa naunang hakbang, pagkatapos ay magbukas ng hiwalay na terminal:

1. Pumunta sa *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. I-install ang mga dependency:

    ```sh
    npm ci
    ```

1. Buuin at simulan ang host:

    ```sh
    npm start
    ```

    Inihahatid nito ang host sa `http://localhost:8080` (at ang sandbox nito sa port
    8081). Buksan ito sa browser; kumokonekta ito sa backend sa
    `http://127.0.0.1:3001/mcp`. Nagpapakita ang host ng tagapili ng server at tool:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/tl/mcp-app.50dd20a779bea32f.webp)

Naka-pin sa bersiyon ang kasamang host sa `2026-07-28` at hindi ito muling sumusubok gamit ang legacy na SSE
transport. Gumamit ng Node.js 26.14.0 LTS at isang host ng MCP Apps na sumusuporta sa rebisyong ito ng
protocol.

## Subukan ang app

Subukan ang app sa ganitong paraan:

- Piliin ang **button na** habang napili ang `get-time` . Nag-iiba ang ibinalik na
  timestamp:

    ![Resulta ng tool na nagpapakita ng timestamp at indicator ng paglo-load para sa interface.](../../../../../../translated_images/tl/tool-result.cfec4814ce8e0146.webp)

Suriin ang resulta ng tool at ang ipinakitang interface bago magpatuloy.

## Pag-troubleshoot

Kung hindi makakonekta ang host, tiyaking tumatakbo pa rin ang backend sa
`http://127.0.0.1:3001/mcp`. Kung hindi lumitaw ang interface, tiyaking
sinusuportahan ng host mo ang MCP Apps at suriin ang resulta ng tool.

## Suriin ang iyong pagkaunawa

Nagbibigay ba ng production authentication ang halimbawa ng lokal na app? Hindi. Nakabind ito sa
loopback at nangangailangan ng mga karagdagang kontrol bago ang remote deployment.

## Buod

Maaaring ipakita ng host ng MCP Apps ang UI resource na kaugnay ng isang tool.

## Ano ang susunod

Suriin ang [basic host](../../ext-apps/examples/basic-host/README.md) upang matutunan
kung paano ito nagpapakita ng mga interface ng app.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->