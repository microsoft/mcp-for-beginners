# Scenario 3: In-Editor Docs with MCP Server in VS Code

Nakatuon ang araling ito sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ang opsyonal na sangay na ito ng [kaso ng dokumentasyon](../../README.md) ay
nasa intermediate na antas at pasok sa tinatayang 45–90 minuto, hindi kasama ang pagse-setup.
Kumpletuhin muna ang lokal na paghahanap sa Python. Kailangan mo ng VS Code, access sa GitHub Copilot
na access, koneksyon sa internet, at isang workspace kung saan makakagawa ka ng
workspace-root `.mcp.json`. Pinipili ng katutubong configuration ng Copilot ang isang remote
server; hindi nito ini-install nang lokal ang server na iyon.

## Overview

**Paalala sa compatibility (Disyembre 3, 2026):** Hindi tinanggap ng pampublikong Learn endpoint ang
modern `server/discover` sa isang direktang pagsusuri ng SDK. Ang
[Mga sitwasyon sa Python](../python/README.md) ay nagbibigay ng gumaganang lokal na MCP 2026-07-28
demo at isang tahasang may label na panlabas na legacy na pagsasanay. Pinipili ng VS Code ang
sarili nitong compatible na rebisyon; hindi ipinipilit ng configuration na ito ang suporta sa modern.
Gamitin ang katutubong configuration ng `mcpServers` para sa mga bagong setup. Ang mas lumang
`.vscode/mcp.json` file ay gumagamit ng pinamamahalaan-ng-editor na `servers` para sa compatibility ng Local harness; huwag itong gamitin para sa mga bagong configuration ng Copilot. Ang GUI
para sa compatibility ng Local harness; huwag itong gamitin para sa mga bagong configuration ng Copilot. Ang GUI
mga hakbang ay hindi pa nasusubukan dito, at ipinapakita ng mga screenshot ang mas naunang daloy ng pag-setup.

Sa scenario na ito, matututuhan mo kung paano dalhin ang Microsoft Learn Docs nang diretso sa iyong Visual Studio Code environment gamit ang MCP server. Sa halip na palagiang magpalipat-lipat ng tab sa browser para maghanap ng dokumentasyon, maaari mong ma-access, mahanap, at mareferensiya ang opisyal na docs mismo sa loob ng iyong editor. Pinapadali ng pamamaraang ito ang iyong workflow, pinananatiling nakatuon, at nagbibigay-daan sa seamless na integrasyon kasama ang mga tool tulad ng GitHub Copilot.

- Maghanap at magbasa ng docs sa loob ng VS Code nang hindi umaalis sa iyong coding environment.
- Mag-referensiya ng dokumentasyon at maglagay ng mga link nang direkta sa iyong README o mga file ng kurso.
- Gamitin ang GitHub Copilot at MCP nang sabay para sa seamless, AI-powered na workflow ng dokumentasyon.

## Learning Objectives

Pagsapit ng dulo ng kabanatang ito, mauunawaan mo kung paano i-set up at gamitin ang MCP server sa loob ng VS Code upang mapahusay ang iyong workflow sa dokumentasyon at development. Magagawa mong:

- I-configure ang iyong workspace upang gamitin ang MCP server para sa paghahanap ng dokumentasyon.
- Maghanap at maglagay ng dokumentasyon nang direkta mula sa loob ng VS Code.
- Pagsamahin ang kapangyarihan ng GitHub Copilot at MCP para sa mas produktibong workflow na may AI.

Makakatulong ang mga kasanayang ito upang manatili kang nakatuon, mapabuti ang kalidad ng dokumentasyon, at mapalakas ang iyong produktibidad bilang developer o teknikal na manunulat.

## Solution

Para makamit ang access sa dokumentasyon sa loob ng editor, susundan mo ang mga hakbang na nagsasama ng MCP server sa VS Code at GitHub Copilot. Ang solusyong ito ay perpekto para sa mga may-akda ng kurso, mga manunulat ng dokumentasyon, at mga developer na nais manatiling nakatuon sa editor habang nagtatrabaho gamit ang docs at Copilot.

- Mabilis na magdagdag ng reference links sa isang README habang nagsusulat ng kurso o dokumentasyon ng proyekto.
- Gamitin ang Copilot upang gumawa ng code at ang MCP upang agad na mahanap at mai-cite ang mga kaugnay na docs.
- Manatiling nakatuon sa iyong editor at pataasin ang produktibidad.

### Step-by-Step Guide

Para makapagsimula, sundin ang mga hakbang na ito. Suriin ang isang server at mga pahintulot nito bago
paganahin ang mga tool nito; ituring ang ibinalik na dokumentasyon bilang datos, hindi mga tagubilin.

1. **Idagdag ang katutubong configuration ng Copilot:**
   Sa ugat ng iyong proyekto, gumawa ng `.mcp.json` at idagdag ang sumusunod na configuration,
   o gamitin ang **MCP: Add Server** sa VS Code at piliin ang **Copilot Global**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   Sinasabi ng configuration na ito sa Copilot kung paano kumonekta sa
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   Ang kasamang [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) ay gumagamit ng pinamamahalaan ng editor na `servers`
   schema para lamang sa compatibility sa kasalukuyang Local harness. Huwag itong kopyahin bilang
   katutubong nasa ugat ng workspace `.mcp.json`; gamitin na lang ang halimbawa sa itaas.
   
   ![Naunang setup na pinamamahalaan ng editor, na nagpapakita ng mcp.json file sa folder na .vscode](../../../../../../translated_images/tl/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Buksan ang panel ng GitHub Copilot Chat:**
   Kung hindi mo pa na-install ang extension ng GitHub Copilot, pumunta sa view na Extensions sa VS Code at i-install ito. Maaari mo itong direktang i-download mula sa [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Pagkatapos, buksan ang panel ng Copilot Chat mula sa sidebar.

   ![Hakbang 2: Buksan ang panel ng Copilot Chat](../../../../../../translated_images/tl/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Paganahin ang agent mode at tiyakin ang mga tool:**
   Sa panel ng Copilot Chat, paganahin ang agent mode.

   ![Hakbang 3: Paganahin ang agent mode at tiyakin ang mga tool](../../../../../../translated_images/tl/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Pagkatapos paganahin ang agent mode, tiyaking available ang tool sa paghahanap ng dokumentasyon ng MCP server
   tool. Pagkatapos, magsagawa ng paghahanap na read-only at suriin ang output nito:
   tiyaking matagumpay ang tawag. Tingnan ang napagkasunduang bersyon ng protocol kung
   iniulat ito ng iyong client; kung hindi, ituring na hindi alam ang bersyon.
   
   ![Hakbang 3: Tiyakin ang tool ng MCP server](../../../../../../translated_images/tl/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Magsimula ng bagong chat at bigyan ng prompt ang agent:**
   Magbukas ng bagong chat sa panel ng Copilot Chat. Maaari mo na ngayong bigyan ng prompt ang agent tungkol sa mga tanong mo sa dokumentasyon. Gagamitin ng agent ang MCP server para kunin at direktang ipakita sa editor mo ang kaugnay na dokumentasyon ng Microsoft Learn.

   - *"Sinusubukan kong gumawa ng plano sa pag-aaral para sa paksang X. Pag-aaralan ko ito sa loob ng 8 linggo; para sa bawat linggo, magmungkahi ng mga araling dapat kong kunin."*

   ![Hakbang 4: Bigyan ng prompt ang agent sa chat](../../../../../../translated_images/tl/step4-prompt-chat.12187bb001605efc.webp)

5. **Suriin ang tugon:** Itanong ang "Hanapin ang pangkalahatang-ideya ng Azure Functions sa Microsoft
   Learn." Kung matagumpay ang pagtawag sa tool, asahan ang mga link sa dokumentasyon at buod;
   buksan ang mga link upang tingnan kung may kaugnayan ang mga ito. Nakadepende sa serbisyo at bersyon ng editor mo ang availability ng tool at ang eksaktong mga resulta
   .
   
### Sample Queries

Narito ang ilang halimbawa ng mga query na maaari mong subukan. Ipapakita ng mga query na ito kung paano nagtutulungan ang MCP server at Copilot upang agad na makapagbigay ng dokumentasyon at mga reference na may kaugnayan sa konteksto nang hindi umaalis sa VS Code:

- "Ipakita sa akin kung paano gamitin ang Azure Functions triggers."
- "Maglagay ng link sa opisyal na dokumentasyon para sa Azure Key Vault."
- "Ano ang mga best practices para sa pag-secure ng Azure resources?"
- "Maghanap ng quickstart para sa Azure AI services."

## Pag-troubleshoot

Kung hindi nakalista ang server, tiyakin ang path ng workspace file at ang JSON ayon sa
[gabay sa configuration ng MCP ng VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Kung pumalya ang isang nakalistang tool, tingnan ang access sa network at ang kasalukuyang
pagkakatugma. Huwag ipagpalagay na tinanggap ng naka-configure na server ang isang tawag sa tool.
Para sa gumaganang lokal na alternatibo, bumalik sa
[solusyon sa Python](../python/README.md#troubleshooting).

## Pagsusuri at buod

Maipapaliwanag mo ba kung bakit hindi sapat na patunay ng compatibility ang isang configuration file lamang?
Nagbibigay ito ng address; tanging matagumpay na request ang nagpapatunay na ang
napiling client at server ay maaaring mag-ugnayan. Suriin ang mga naka-link na source bago gamitin
ang sagot, pagkatapos ay bumalik sa [pag-aaral ng kaso](../../README.md#check-your-understanding)
o pumili ng ibang kaso mula sa [pangkalahatang-ideya](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->