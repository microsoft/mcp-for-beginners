# MCP Apps

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Abanse; opsyonal. **Tinatayang oras sa pagpaplano:** 60–120 minuto, hindi kasama ang
pagse-set up. **Paunang kailangan:** Bumuo at sumubok ng server sa
[pangunahing landas ng pag-aaral](../README.md#your-learning-path).

**Opsyonal na landas:** Galugarin ang
[pangangalap ng MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) o
bumalik sa [landas ng pagkatuto](../README.md#your-learning-path).

Binibigyang-daan ng MCP Apps ang isang server na magbigay ng interactive na interface kasabay ng isang tool
na resulta. Maaaring ipakita ng isang compatible na host ang interface na iyon, kaya makagagawa ang isang mag-aaral
gamit ang resulta nang hindi bumubuo ng hiwalay na frontend.

## Overview

Ipinapakilala ng araling ito ang extension ng MCP Apps at ipinapakita kung paano bumuo at
subukan ang isang simpleng app sa isang katugmang host.

## Learning Objectives

Para sa kumpletong TypeScript sample sa `code/typescript/my-app`, patakbuhin
`npm ci` na sinusundan ng `npm test` mula sa direktoryong iyon. Binubuo ng test ang UI
at gumagamit ng opisyal na SDK client sa pamamagitan ng stdio upang tawagin ang bawat tool at basahin ang bawat
resource. Ginagamit ng mga sample ang modular SDK 2.4.0, MCP Apps extension 2.0.4,
at protocol `2026-07-28`.

Pagkatapos ng araling ito, magagawa mo nang:

- Ipaliwanag kung ano ang MCP Apps.
- Kailan gagamitin ang MCP Apps.
- Bumuo at mag-integrate ng sarili mong MCP Apps.

## MCP Apps - paano ito gumagana

Ang ideya sa MCP Apps ay magbigay ng tugon na sa diwa nito ay isang component na ire-render. Maaaring magkaroon ang naturang component ng mga biswal na elemento at interaktibidad, gaya ng mga pag-click sa button, input ng user, at iba pa. Magsimula tayo sa panig ng server at sa ating MCP Server. Para makagawa ng MCP App component, kailangan mong gumawa ng tool at pati na rin ng application resource. Magkaugnay ang dalawang bahaging ito sa pamamagitan ng resourceUri. 
Gamitin ang
[kumpletong halimbawa](./code/typescript/README.md) para sa lahat ng import, resource
na pagpaparehistro at mga tagubilin sa pagsisimula.

Narito ang isang halimbawa. Subukan nating i-visualize kung ano ang kasangkot at kung aling bahagi ang gumagawa ng ano:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Ipinapakita ng visual na ito ang arkitektura para sa paggawa ng isang component at ang kanyang lohika.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Irehistro ang mga tool: registerAppTool()"]
    C["Irehistro ang pinagkukunan ng bahagi: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Magulang na Web Page]
    H[Host na aplikasyon]
    IFRAME[Container ng IFrame]
    H -->|I-inject ang MCP App UI| IFRAME
  end

  subgraph Frontend[Frontend: MCP App sa loob ng IFrame]
    UI["Interface ng gumagamit: mcp-app.html"]
    EH["Mga tagahawak ng kaganapan: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Pag-click na nagpapagana ng tawag sa server tool| T
  T -->|Data ng resulta ng tool| EH
  EH -->|Magpadala ng mensahe sa magulang na pahina| H
```

Subukan nating ilarawan ang mga responsibilidad para sa backend at frontend nang magkahiwalay.

### Ang backend

Dalawang bagay ang kailangan nating gawin dito:

- Irehistro ang mga tool na nais nating makipag-ugnayan.
- I-defina ang component. 

**Pagrehistro ng tool**

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

Ang code sa itaas ay naglalarawan ng behavior, kung saan nag-eexpose ito ng isang tool na tinatawag na `get-time`. Wala itong tinatanggap na inputs ngunit nagbabalik ng kasalukuyang oras. May kakayahan tayong mag-defina ng `inputSchema` para sa mga tool na kailangan tumanggap ng user input.

**Pagrehistro ng component**

Sa parehong file, kailangan din nating irehistro ang component:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Irehistro ang resource, na nagbabalik ng pinagsamang HTML/JavaScript para sa UI.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```

Pansinin kung paano binanggit ang `resourceUri` para i-connect ang component sa mga tool nito. Mahalaga rin ang callback kung saan niloload ang UI file at nire-return ang component.

### Ang component frontend

Tulad ng backend, may dalawang bahagi dito:

- Isang frontend na nakasulat sa purong HTML.
- Code na humahandle ng mga events at kung ano ang gagawin, halimbawa pagtawag sa mga tool o pagpapadala ng mensahe sa parent window.

**User interface**

Tingnan natin ang user interface.

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```

**Event wireup**

Ang huling bahagi ay ang event wireup. Ibig sabihin nito ay tinutukoy natin kung aling bahagi ng UI ang nangangailangan ng event handlers at kung ano ang gagawin kapag may na-raise na events:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Kunin ang mga sanggunian ng elemento
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Gumawa ng app instance
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Pangasiwaan ang mga resulta ng tool mula sa server. Itakda bago ang `app.connect()` upang maiwasan
// ang pagkawala ng unang resulta ng tool.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// I-wire ang pag-click ng button
getTimeBtn.addEventListener("click", async () => {
  // Pinapayagan ng `app.callServerTool()` ang UI na humiling ng bagong data mula sa server
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Kumonekta sa host
app.connect();
```

Makikita mo sa itaas na ito ay karaniwang code para i-hook ang mga DOM elements sa mga events. Mahalaga rin ang tawag sa `callServerTool` na nagtatawag ng isang tool sa backend.

## Mga host na sumusuporta at hindi sumusuporta sa MCP Apps

Ang MCP Apps ay isang opsyonal at matatag na extension na tinatawag na `io.modelcontextprotocol/ui`.
Inaanunsyo ng host na sumusuporta rito ang extension sa
`io.modelcontextprotocol/clientCapabilities` sa bawat kahilingan. Ang
[pangkalahatang-ideya ng mga extension](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
ay nagsasabing ituring na hindi suportado ang extension kapag hindi ito isinama, at na ang server na nag-aalok ng
mga tool na pinahusay ng UI ay dapat pa ring magbalik ng makabuluhang nilalamang teksto para sa mga kliyenteng
hindi sumusuporta sa extension ng UI.

| Hakbang | Host na nag-a-advertise ng `io.modelcontextprotocol/ui` | Host na walang extension |
| --- | --- | --- |
| Paglilista ng mga tool | Binabasa `_meta.ui.resourceUri` at maaaring paunang i-load ang `ui://` resource. | Nakakakita ng karaniwang tool at walang silbi rito ang metadata ng UI. |
| Pagtawag sa tool | Ire-render ang resource ng UI, karaniwan sa isang sandboxed iframe na naglalapat ng `_meta.ui.csp`, at ipinapasa rito ang resulta. | Ipinapakita lamang ang output ng tool na `content`, gaya ng string ng oras mula sa `get-time`. |
| Mga kasunod na pagkilos | Tinatawag ng app ang `callServerTool()` sa pamamagitan ng host. | Direktang tumatawag ng mga tool ang modelo o user. |
| Mga maaaring ipagpalagay ng server | Tanging na-advertise ang extension. Maaari pa ring magpasya ang host na huwag mag-render. | Walang anumang katiyakan tungkol sa pag-render. Dapat maging sapat sa sarili ang resulta ng teksto. |

Bawat tool sa sample ng araling ito ay nagbabalik ng resultang text, kaya gumagana pa rin ito sa
isang host na hindi kayang mag-render ng interface. Ang
[pagsubok sa server ng sample](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) ay gumagamit ng karaniwang SDK client
na hindi nag-aanunsyo ng UI extension, tumatawag sa bawat tool, at sumusuri sa text
sa bawat resulta. Bilang pagsasanay, huwag maglagay ng impormasyon sa interface lamang, at
huwag ituring ang suporta sa protocol `2026-07-28` bilang suporta sa MCP Apps; sa halip, tingnan ang
ina-advertise nitong extension.

## Paano humandle ng user input

Sa ngayon, nakita na natin ang isang component na may button na kapag na-click ay tumatawag ng tool. Tingnan natin kung maaari tayong magdagdag ng higit pang UI elements tulad ng input field at tingnan kung pwede tayong magpadala ng arguments sa tool. Gagawa tayo ng FAQ functionality. Ganito ang dapat na proseso:

- Dapat may button at input element kung saan magta-type ang user ng keyword para maghanap, halimbawa "Shipping". Tatawagin nito ang tool sa backend na naghahanap sa FAQ data.
- Isang tool na sumusuporta sa nabanggit na FAQ search.

Idagdag muna natin ang kinakailangang suporta sa backend:

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

Ang nakikita natin dito ay kung paano pinupunan ang `inputSchema` at binibigyan ng isang `zod` schema tulad nito:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

Sa schema sa itaas, dineklara natin na may input parameter na tinatawag na `query` at ito ay optional na may default na halaga na "shipping".

Sige, lumipat tayo sa *mcp-app.html* para tingnan kung anong UI ang kailangan nating likhain para dito:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Tinutukoy ng nakikitang label ang input. Susunod, ikonekta ang mga event sa
*mcp-app.ts*:

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

Sa code sa itaas, ginawa natin ang mga sumusunod:

- Gumawa ng references sa interactive UI elements.
- Hinandle ang pag-click ng button para kunin ang value ng input element at tumawag rin ng `app.callServerTool()` na may `name` at `arguments` kung saan ang huli ay nagpapasa ng `query` bilang value.

Ang nangyayari kapag tinawag mo ang `callServerTool` ay nagpapadala ito ng mensahe sa parent window at ang window na iyon ay nagtatawag ng MCP Server.

### Subukan ito

Sa pagsubok nito, dapat makita na natin ang sumusunod:
Inilalarawan ng mga larawang ito ang halimbawa; maaaring magkaiba ang mga interface ng host.

![Patlang para sa query sa FAQ na may sagot habang naglo-load at button na Kunin ang Sagot sa FAQ](../../../../translated_images/tl/faq.f78abe6b2cc68c83.webp)

at ito ang resulta kapag gumawa tayo ng input tulad ng "warranty"

![Tanong tungkol sa warranty na nagpapakita ng tugon para sa isang taong warranty at oras ng server](../../../../translated_images/tl/faq-input.3e276f1c3d7e061e.webp)

Para patakbuhin ang code na ito, pumunta sa [Code section](./code/README.md)

## Pagsubok sa Visual Studio Code

Habang tumatakbo ang sample server, piliin ang **Copilot** bilang target ng session sa VS Code
. Patakbuhin ang **MCP: Add Server**, piliin ang **HTTP**, at ilagay ang
`http://127.0.0.1:3001/mcp`. Pangalanan ang server, pagkatapos ay piliin ang **Global** >
**Copilot Global**. . Suriin ang anumang prompt ng pagtitiwala bago tanggapin ang mga ito. Tingnan ang
[sanggunian sa configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para sa iba pang destinasyon ng configuration.

Hilingin sa host na gamitin ang `get-faq` at siyasatin ang mga detalye ng pagtawag sa tool. Maaaring mag-iba ang
pagpili ng modelo at interface ng host:

![Humihingi ang VS Code ng pahintulot na patakbuhin ang tool na Search FAQ.](../../../../translated_images/tl/vscode-run.16cbab9436499f32.webp)

Halimbawa, maaaring i-render ng host ang interface ng FAQ:

![Interface ng FAQ sa VS Code na nagpapakita ng sagot tungkol sa warranty.](../../../../translated_images/tl/vscode-ui.f2771dcfce25ca0f.webp)

## Assignment

Gumawa ng rock paper scissor game. Dapat itong magkaroon ng mga sumusunod:

UI:

- isang drop down list na may mga pagpipilian
- isang button para isumite ang pagpili
- isang label na nagpapakita kung sino ang pumili ng ano at kung sino ang nanalo

Server:

- dapat mayroong tool na rock paper scissor na tumatanggap ng "choice" bilang input. Dapat nitong ipakita rin ang pinili ng computer at tukuyin ang nanalo

## Solution

[Solution](./assignment/README.md)

## Summary

Nagbibigay-daan ang MCP Apps sa isang server na mag-alok ng interface kasama ng data nito. Maaaring
ipakita ng isang host ang interface sa isang iframe at ipasa ang mga mensahe nito sa server.
Nakakatulong ang mga library para sa JavaScript at React na pamahalaan ang komunikasyong iyon.

## Key Takeaways

Narito ang mga natutunan mo:

- Ang MCP Apps ay isang bagong pamantayan na maaaring maging kapaki-pakinabang kapag nais mong maghatid ng parehong data at mga feature ng UI.
- Maaaring ihiwalay ng mga host ang mga interface ng app sa isang iframe. Hindi sapat ang paghihiwalay lamang upang
  mapalitan ang pagsusuri sa app, sa mga pahintulot nito, at sa mga kontrol sa seguridad ng host.

## Suriin ang iyong pagkaunawa

Nagiging ligtas bang pagkatiwalaan ang isang app dahil lang inilagay ito sa iframe? Hindi. Suriin
ang app, mga pahintulot, paghawak sa mga mensahe, at mga kontrol sa seguridad ng host.

## What's Next

Bumalik sa [landas ng pagkatuto](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->