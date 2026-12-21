# Paggamit ng server mula sa GitHub Copilot Agent mode

Itinatampok ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Baguhan. **Tinatayang oras:** 45–90 minuto, hindi kasama ang pag-setup.
**Kinakailangan muna:** [Gumawa ng client](../02-client/README.md), isang lokal na MCP
server, Visual Studio Code, at ang GitHub Copilot extension.
Ginagamit sa pagsasanay ang Node.js 26.14.0 LTS at isang buong clone ng repository.

**Daloy:** [Nakaraan: Client na may LLM](../03-llm-client/README.md) |
[Susunod: stdio transport](../05-stdio-server/README.md).

Ang Visual Studio Code na may GitHub Copilot ay isang MCP host. Gumagawa ang host ng
MCP client para sa bawat server, kaya nagiging available sa iyong
editor ang mga tool ng server na iyon. Halimbawa, maaaring pahintulutan ka ng isang GitHub MCP server na magtrabaho sa GitHub sa pamamagitan ng
mga prompt sa halip na i-type ang bawat command sa terminal.

## Pangkalahatang-ideya

Tatalakayin sa araling ito kung paano ikonekta ang isang MCP server sa isang Copilot session sa
Visual Studio Code.

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng araling ito, magagawa mong:

- Gumamit ng MCP Server sa pamamagitan ng Visual Studio Code.
- Magpatakbo ng mga kakayahan gaya ng mga tool sa pamamagitan ng GitHub Copilot.
- I-configure ang Visual Studio Code para mahanap at mapamahalaan ang iyong MCP Server.

## Paggamit

Gamitin ang interface ng VS Code para idagdag ang server sa isang Copilot session. Suriin ang
command at mga pahintulot ng server bago ito simulan.

### Mga naunang halimbawa ng interface

Ipinapakita ng mga screenshot na ito ang naunang interface. Sundin ang kasalukuyang mga hakbang
sa ibaba para sa mga Copilot session.

![Naunang menu ng chat mode na napili ang Agent.](../../../../translated_images/tl/chat-mode-agent.729a22473f822216.webp)
![Naunang tagapili ng tool na naglilista ng mga tool ng fetch at memory server.](../../../../translated_images/tl/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Naunang listahan ng server na nagpapakita ng mga nakahintong fetch at memory server.](../../../../translated_images/tl/mcp-list-servers.fce89eefe3f30032.webp)

Pag-usapan pa natin kung paano ginagamit ang biswal na interface sa mga susunod na seksyon.

## Pamamaraan

Ganito ang pangkalahatang paraan na gagamitin natin:

- I-configure ang isang file para mahanap ang ating MCP Server.
- Simulan/Ikonekta sa server na iyon para mailista nito ang mga kakayahan nito.
- Gamitin ang mga kakayahang iyon sa interface ng GitHub Copilot Chat.

Ngayong nauunawaan na natin ang daloy, subukan nating gumamit ng MCP Server sa pamamagitan ng Visual Studio Code sa isang pagsasanay.

## Pagsasanay: Paggamit ng server

Sa pagsasanay na ito, iko-configure natin ang Visual Studio Code para mahanap ang iyong MCP server upang magamit ito mula sa interface ng GitHub Copilot Chat.

### -1- Buuin ang server

Ipinapalagay ng halimbawang ito na binuksan mo ang repositoryong ito sa VS Code, at sisimulan nito ang
[unang server na TypeScript](../01-first-server/solution/typescript/README.md).
Buuin muna ang server na iyon sa sarili nitong folder ng proyekto:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Idagdag ang server sa Copilot

1. Sa isang VS Code chat session, piliin ang **Copilot** bilang target ng session.
1. Buksan ang Command Palette, patakbuhin ang **MCP: Add Server**, at piliin ang **Command
   (stdio)**.
1. Ilagay ang `node` na susundan ng ganap na path papunta sa nabuong
   `01-first-server/solution/typescript/build/index.js` file sa iyong checkout.
   Ilagay ang path sa loob ng panipi kung may mga puwang ito.
1. Pangalanan ang server `hello-mcp`, at piliin ang **Global** > **Copilot Global**.
   Suriin ang prompt para sa pagtitiwala sa server bago ito tanggapin.

Ginagamit ng gabay na pag-setup ang likas na configuration ng Copilot. Ang mas lumang
`.vscode/mcp.json` `servers` format ay pinamamahalaan ng editor at bahagi ng
hindi na ginagamit na Local harness; maaaring ipasa ang mga kwalipikadong kasalukuyang entry, pero
hindi ito dapat gamitin bilang default para sa bagong pag-setup ng Copilot. Tingnan ang
[sanggunian sa configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para sa pagbabahagi sa workspace at pagiging tugma.

### -3- Magpatakbo ng tool

1. Hilingin sa Copilot na gamitin ang `hello-mcp` addition tool para idagdag ang 22 at 1.
1. Suriin at aprubahan ang tawag sa tool kung hihilingin. Tingnan ang mga detalye ng tawag sa tool
   para makumpirmang ginamit nito ang `add` tool at ibinalik ang 23.

Kung hindi magsisimula ang server, tingnan ang ganap na path at tiyaking `node` ay nasa
iyong PATH, at siyasatin ang output ng server sa pamamagitan ng **MCP: List Servers**. Para sa
karagdagang tulong, tingnan ang [Pag-troubleshoot ng MCP](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Takdang Gawain

Idagdag ang server sa Copilot, tawagin ang `add` tool nito, at siyasatin ang resulta.
Pagkatapos, huwag paganahin ang server kapag hindi mo na ito kailangan.

## Solusyon

[Solusyon](./solution/README.md)

## Mahahalagang Punto

Narito ang mahahalagang puntong natutuhan sa kabanatang ito:

- Ang Visual Studio Code na may GitHub Copilot ay isang host na gumagawa ng client para sa
  bawat MCP server na kinokonekta nito.
- Ang interface ng GitHub Copilot Chat ang ginagamit mo para makipag-ugnayan sa mga server.
- Magkaiba ang likas na configuration ng Copilot at ang mas lumang format na pinamamahalaan ng editor.
  Huwag maglagay ng mga API key sa mga configuration file na ibinabahagi.

## Suriin ang iyong pagkaunawa

Bakit kailangang suriin ang tawag sa tool bukod pa sa tugon sa chat? Ipinapakita ng mga detalye ng tawag sa tool
kung aling MCP tool ang tinawag at kung ano ang ibinalik nito.

## Mga Halimbawa

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../samples/csharp/README.md)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../samples/python/README.md)

## Mga Karagdagang Mapagkukunan

- [Dokumentasyon ng Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Ano ang Susunod

- Susunod: [Paggawa ng stdio Server](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->