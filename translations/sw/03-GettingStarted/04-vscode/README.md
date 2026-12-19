# Kutumia seva kutoka GitHub Copilot Agent mode

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Mwanzo. **Makadirio ya muda:** Dakika 45–90, bila kujumuisha usanidi.
**Sharti la awali:** [Unda mteja](../02-client/README.md), MCP ya ndani
seva, Visual Studio Code, na kiendelezi cha GitHub Copilot.
Zoezi hili linatumia Node.js 26.14.0 LTS na nakala kamili ya hazina.

**Mtiririko:** [Iliyotangulia: Mteja aliye na LLM](../03-llm-client/README.md) |
[Inayofuata: usafirishaji wa stdio](../05-stdio-server/README.md).

Visual Studio Code yenye GitHub Copilot ni mwenyeji wa MCP. Mwenyeji huunda
mteja wa MCP kwa kila seva, na kufanya zana za seva hiyo zipatikane ndani ya
kihariri chako. Kwa mfano, seva ya GitHub MCP inaweza kukuwezesha kufanya kazi na GitHub kupitia
maelekezo badala ya kuandika kila amri kwenye terminal.

## Muhtasari

Somo hili linaeleza jinsi ya kuunganisha seva ya MCP kwenye kipindi cha Copilot katika
Visual Studio Code.

## Malengo ya Kujifunza

Kufikia mwisho wa somo hili, utaweza:

- Kutumia Seva ya MCP kupitia Visual Studio Code.
- Kuendesha uwezo kama vile zana kupitia GitHub Copilot.
- Kusanidi Visual Studio Code ili itafute na kudhibiti Seva yako ya MCP.

## Matumizi

Tumia kiolesura cha VS Code kuongeza seva kwenye kipindi cha Copilot. Kagua amri na ruhusa za
seva kabla ya kuianzisha.

### Mifano ya awali ya kiolesura

Picha hizi za skrini zinaonyesha kiolesura cha awali. Fuata hatua za sasa
zilizo hapa chini kwa vipindi vya Copilot.

![Menyu ya awali ya hali ya mazungumzo, ikiwa Agent imechaguliwa.](../../../../translated_images/sw/chat-mode-agent.729a22473f822216.webp)
![Kiteuzi cha awali cha zana kinachoonyesha zana za seva za fetch na memory.](../../../../translated_images/sw/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Orodha ya awali ya seva inayoonyesha seva za fetch na memory ambazo hazijaanzishwa.](../../../../translated_images/sw/mcp-list-servers.fce89eefe3f30032.webp)

Katika sehemu zinazofuata, tutaeleza zaidi jinsi ya kutumia kiolesura cha picha.

## Mbinu

Hivi ndivyo tunavyopaswa kushughulikia hili kwa muhtasari:

- Sanidi faili ili kupata Seva yetu ya MCP.
- Anzisha/Unganisha kwenye seva hiyo ili ionyeshe uwezo wake.
- Tumia uwezo huo kupitia kiolesura cha GitHub Copilot Chat.

Sawa, kwa kuwa sasa tunaelewa mtiririko huu, tujaribu kutumia Seva ya MCP kupitia Visual Studio Code kwa kufanya zoezi.

## Zoezi: Kutumia seva

Katika zoezi hili, tutasanidi Visual Studio Code ili ipate seva yako ya MCP na iweze kutumiwa kupitia kiolesura cha GitHub Copilot Chat.

### -1- Jenga seva

Mfano huu unadhania kwamba umefungua hazina hii katika VS Code, na unaanza kwa
[seva ya kwanza ya TypeScript](../01-first-server/solution/typescript/README.md).
Jenga seva hiyo kwanza, ndani ya folda yake ya mradi:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Ongeza seva kwenye Copilot

1. Katika kipindi cha mazungumzo cha VS Code, chagua **Copilot** kama lengwa la kipindi.
1. Fungua Command Palette, endesha **MCP: Add Server**, kisha uchague **Command
   (stdio)**.
1. Weka `node` ikifuatiwa na njia kamili ya
   `01-first-server/solution/typescript/build/index.js` faili lililojengwa katika nakala yako ya hazina.
   Weka njia ndani ya alama za nukuu ikiwa ina nafasi.
1. Ipe seva jina `hello-mcp`, kisha uchague **Global** > **Copilot Global**.
   Kagua kidokezo cha uaminifu wa seva kabla ya kukikubali.

Usanidi unaoongozwa hutumia usanidi asilia wa Copilot. Umbizo la zamani la
`.vscode/mcp.json` `servers` linadhibitiwa na kihariri na ni la
Local harness iliyoacha kutumika; vipengee vilivyopo vinavyostahili vinaweza kutumwa mbele, lakini
havipaswi kutumiwa kama chaguo-msingi kwa usanidi mpya wa Copilot. Tazama
[marejeleo ya usanidi](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
kwa kushiriki nafasi ya kazi na uoanifu.

### -3- Endesha zana

1. Mwombe Copilot atumie zana ya `hello-mcp` kujumlisha ili kuongeza 22 na 1.
1. Kagua na uidhinishe mwito wa zana ukiombwa. Angalia maelezo ya mwito wa zana
   ili kuthibitisha kwamba ilitumia `add` zana na kurudisha 23.

Ikiwa seva haitaanza, kagua njia kamili, thibitisha kwamba `node` ipo kwenye
PATH yako, na ukague matokeo ya seva kupitia **MCP: List Servers**. Kwa
usaidizi zaidi, tazama [Utatuzi wa matatizo ya MCP](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Zoezi la Kufanya

Ongeza seva kwenye Copilot, iite zana yake `add` na ukague matokeo.
Kisha izime seva hiyo usipoihitaji tena.

## Suluhisho

[Suluhisho](./solution/README.md)

## Mambo Muhimu ya Kukumbuka

Mambo muhimu ya kukumbuka kutoka katika sura hii ni haya:

- Visual Studio Code yenye GitHub Copilot ni mwenyeji anayeunda mteja kwa
  kila seva ya MCP anayounganisha nayo.
- Kiolesura cha GitHub Copilot Chat ndicho unachotumia kuwasiliana na seva.
- Usanidi asilia wa Copilot ni tofauti na umbizo la zamani lililodhibitiwa na kihariri.
  Usiweke funguo za API kwenye faili za usanidi zinazoshirikiwa.

## Kagua uelewa wako

Kwa nini ukague mwito wa zana pamoja na jibu la mazungumzo? Maelezo ya mwito wa zana
yanaonyesha zana ya MCP iliyoitwa na matokeo iliyorejesha.

## Mifano

- [Kikokotoo cha Java](../samples/java/calculator/README.md)
- [Kikokotoo cha .NET](../samples/csharp/README.md)
- [Kikokotoo cha JavaScript](../samples/javascript/README.md)
- [Kikokotoo cha TypeScript](../samples/typescript/README.md)
- [Kikokotoo cha Python](../samples/python/README.md)

## Nyenzo za Ziada

- [Nyaraka za Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Nini Kinachofuata

- Inayofuata: [Kuunda Seva ya stdio](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->