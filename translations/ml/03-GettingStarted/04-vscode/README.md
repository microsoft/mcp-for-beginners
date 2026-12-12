# GitHub Copilot Agent mode-ൽ ഒരു server ഉപയോഗിക്കൽ

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**നില:** തുടക്കക്കാർക്ക്. **കണക്കാക്കിയ സമയം:** സജ്ജീകരണം ഒഴികെ 45–90 മിനിറ്റ്.
**മുൻവ്യവസ്ഥ:** [ഒരു client സൃഷ്ടിക്കുക](../02-client/README.md), ഒരു പ്രാദേശിക MCP
server, Visual Studio Code, GitHub Copilot extension എന്നിവ.
ഈ അഭ്യാസത്തിന് Node.js 26.14.0 LTS-ഉം repository-യുടെ പൂർണ്ണ clone-ഉം ആവശ്യമാണ്.

**പഠനയാത്ര:** [മുമ്പത്തേത്: LLM ഉള്ള client](../03-llm-client/README.md) |
[അടുത്തത്: stdio transport](../05-stdio-server/README.md).

GitHub Copilot ഉള്ള Visual Studio Code ഒരു MCP host ആണ്. ഓരോ server-നും host ഒരു
MCP client സൃഷ്ടിച്ച്, ആ server-ന്റെ tools നിങ്ങളുടെ
editor-ൽ ലഭ്യമാക്കുന്നു. ഉദാഹരണത്തിന്, ഒരു GitHub MCP server വഴി നിങ്ങൾക്ക് GitHub-ൽ പ്രവർത്തിക്കാം; എല്ലാ കമാൻഡുകളും terminal-ൽ ടൈപ്പ് ചെയ്യുന്നതിന് പകരം
prompts ഉപയോഗിച്ച്.

## അവലോകനം

Visual Studio Code-ലെ Copilot session-ലേക്ക് ഒരു MCP server എങ്ങനെ ബന്ധിപ്പിക്കാമെന്ന്
ഈ പാഠം വിശദീകരിക്കുന്നു.

## പഠനലക്ഷ്യങ്ങൾ

ഈ പാഠത്തിന്റെ അവസാനം, നിങ്ങൾക്ക് ചെയ്യാനാകുന്നത്:

- Visual Studio Code വഴി ഒരു MCP Server ഉപയോഗിക്കുക.
- GitHub Copilot വഴി tools പോലുള്ള കഴിവുകൾ പ്രവർത്തിപ്പിക്കുക.
- നിങ്ങളുടെ MCP Server കണ്ടെത്താനും നിയന്ത്രിക്കാനും Visual Studio Code ക്രമീകരിക്കുക.

## ഉപയോഗം

Copilot session-ലേക്ക് server ചേർക്കാൻ VS Code ഇന്റർഫേസ് ഉപയോഗിക്കുക. ആരംഭിക്കുന്നതിന് മുമ്പ്
server-ന്റെ കമാൻഡും അനുമതികളും പരിശോധിക്കുക.

### മുമ്പത്തെ ഇന്റർഫേസ് ഉദാഹരണങ്ങൾ

ഈ സ്ക്രീൻഷോട്ടുകൾ മുമ്പത്തെ ഒരു ഇന്റർഫേസ് കാണിക്കുന്നു. Copilot sessions-നായി താഴെയുള്ള
നിലവിലെ ഘട്ടങ്ങൾ പിന്തുടരുക.

![Agent തിരഞ്ഞെടുത്തിരിക്കുന്ന പഴയ chat mode മെനു.](../../../../translated_images/ml/chat-mode-agent.729a22473f822216.webp)
![fetch, memory server tools കാണിക്കുന്ന പഴയ tool selector.](../../../../translated_images/ml/agent-mode-select-tools.522c7ba5df0848f8.webp)
![നിർത്തിയിട്ടുള്ള fetch, memory servers കാണിക്കുന്ന പഴയ server ലിസ്റ്റ്.](../../../../translated_images/ml/mcp-list-servers.fce89eefe3f30032.webp)

അടുത്ത ഭാഗങ്ങളിൽ ദൃശ്യ ഇന്റർഫേസ് എങ്ങനെ ഉപയോഗിക്കുന്നുവെന്ന് കൂടുതൽ ചർച്ച ചെയ്യാം.

## സമീപനം

ഉയർന്ന തലത്തിൽ നമ്മുടെ സമീപനം ഇങ്ങനെയാണ്:

- നമ്മുടെ MCP Server കണ്ടെത്താൻ ഒരു ഫയൽ ക്രമീകരിക്കുക.
- ആരംഭിക്കുക/അതിന്റെ കഴിവുകൾ ലഭ്യമാക്കാൻ ആ server-ലേക്ക് ബന്ധിപ്പിക്കുക.
- GitHub Copilot Chat ഇന്റർഫേസ് വഴി ആ കഴിവുകൾ ഉപയോഗിക്കുക.

ശരി, ഇപ്പോൾ പ്രവർത്തനക്രമം മനസ്സിലായതിനാൽ, Visual Studio Code വഴി ഒരു MCP Server ഉപയോഗിക്കുന്ന അഭ്യാസം പരീക്ഷിക്കാം.

## അഭ്യാസം: ഒരു server ഉപയോഗിക്കൽ

ഈ അഭ്യാസത്തിൽ, GitHub Copilot Chat ഇന്റർഫേസ് വഴി ഉപയോഗിക്കാനാകുന്നവിധം നിങ്ങളുടെ MCP server കണ്ടെത്താൻ Visual Studio Code ക്രമീകരിക്കും.

### -1- Server നിർമ്മിക്കുക

ഈ ഉദാഹരണം നിങ്ങൾ ഈ repository VS Code-ൽ തുറന്നിട്ടുണ്ടെന്ന് കരുതുന്നു; ഇത്
[TypeScript first server](../01-first-server/solution/typescript/README.md).
ഉപയോഗിച്ചാണ് തുടങ്ങുന്നത്. ആദ്യം, അതിന്റെ സ്വന്തം project folder-ൽ server നിർമ്മിക്കുക:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Copilot-ലേക്ക് server ചേർക്കുക

1. VS Code chat session-ൽ, **Copilot** session target ആയി തിരഞ്ഞെടുക്കുക.
1. Command Palette തുറന്ന് **MCP: Add Server**, പ്രവർത്തിപ്പിക്കുക; തുടർന്ന് **Command
   (stdio)**.
1. എന്ന് തിരഞ്ഞെടുക്കുക. നൽകുക `node` തുടർന്ന് നിർമ്മിച്ച
   `01-first-server/solution/typescript/build/index.js` ഫയലിലേക്കുള്ള നിങ്ങളുടെ checkout-ലെ absolute path നൽകുക.
   പാതയിൽ ഇടങ്ങൾ ഉണ്ടെങ്കിൽ അതിനെ quotes-ൽ നൽകുക.
1. server-ന് ഒരു പേര് നൽകുക `hello-mcp`; തുടർന്ന് തിരഞ്ഞെടുക്കുക **Global** > **Copilot Global**.
   അംഗീകരിക്കുന്നതിന് മുമ്പ് server trust prompt പരിശോധിക്കുക.

ഈ മാർഗനിർദേശമുള്ള സജ്ജീകരണം Copilot-ന്റെ സ്വന്തം configuration ഉപയോഗിക്കുന്നു. പഴയ
`.vscode/mcp.json` `servers` format എഡിറ്റർ നിയന്ത്രിക്കുന്നതാണ്; അത്
deprecated Local harness-ലേതാണ്. നിലവിലുള്ള සුදුසු എൻട്രികൾ ഫോർവേഡ് ചെയ്യാനാകുമെങ്കിലും,
പുതിയ Copilot സജ്ജീകരണത്തിന് സ്ഥിരമായ രീതിയായി ഇത് ഉപയോഗിക്കരുത്. കാണുക:
[configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
workspace പങ്കിടലിനും compatibility-ക്കും.

### -3- ഒരു tool പ്രവർത്തിപ്പിക്കുക

1. Copilot-നോട് `hello-mcp` 22-ഉം 1-ഉം കൂട്ടാൻ addition tool ഉപയോഗിക്കാൻ ആവശ്യപ്പെടുക.
1. ആവശ്യപ്പെട്ടാൽ tool call പരിശോധിച്ച് അംഗീകരിക്കുക. tool-call വിശദാംശങ്ങൾ പരിശോധിച്ച്, അത്
   ആണ് ഉപയോഗിച്ചതെന്നും `add` 23 തിരികെ നൽകിയെന്നും ഉറപ്പാക്കുക.

server ആരംഭിച്ചില്ലെങ്കിൽ absolute path പരിശോധിക്കുക; `node` നിങ്ങളുടെ PATH-ൽ ഉണ്ടെന്ന് ഉറപ്പാക്കുക; കൂടാതെ
server output പരിശോധിക്കാൻ **MCP: List Servers**. ഉപയോഗിക്കുക. കൂടുതൽ
സഹായത്തിന്, കാണുക: [MCP troubleshooting](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## ചുമതല

Copilot-ലേക്ക് server ചേർത്ത്, അതിന്റെ `add` tool വിളിച്ച്, ഫലം പരിശോധിക്കുക.
ആവശ്യമില്ലാതാകുമ്പോൾ server പ്രവർത്തനരഹിതമാക്കുക.

## പരിഹാരം

[പരിഹാരം](./solution/README.md)

## പ്രധാന കാര്യങ്ങൾ

ഈ അധ്യായത്തിലെ പ്രധാന കാര്യങ്ങൾ ഇവയാണ്:

- GitHub Copilot ഉള്ള Visual Studio Code, ബന്ധിപ്പിക്കുന്ന ഓരോ MCP server-നും ഒരു client സൃഷ്ടിക്കുന്ന host ആണ്.
  Servers-നോട് ഇടപഴകാനുള്ള മാർഗമാണ് GitHub Copilot Chat ഇന്റർഫേസ്.
- Copilot-ന്റെ സ്വന്തം configuration, പഴയ എഡിറ്റർ നിയന്ത്രിത format-ിൽ നിന്ന് വ്യത്യസ്തമാണ്.
- പങ്കിടുന്ന configuration ഫയലുകളിൽ API keys ഇടരുത്.
  നിങ്ങളുടെ അറിവ് പരിശോധിക്കുക

## tool call-ഉം chat response-ഉം പരിശോധിക്കേണ്ടത് എന്തുകൊണ്ട്? tool-call വിശദാംശങ്ങൾ

ഏത് MCP tool ആണ് പ്രവർത്തിപ്പിച്ചതെന്നും അത് എന്താണ് തിരികെ നൽകിയതെന്നും കാണിക്കുന്നു.
സാമ്പിളുകൾ

## Java Calculator

- [.NET Calculator](../samples/java/calculator/README.md)
- [JavaScript Calculator](../samples/csharp/README.md)
- [TypeScript Calculator](../samples/javascript/README.md)
- [Python Calculator](../samples/typescript/README.md)
- [കൂടുതൽ വിഭവങ്ങൾ](../samples/python/README.md)

## Visual Studio ഡോക്യുമെന്റുകൾ

- [അടുത്തത് എന്ത്](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## അടുത്തത്:

- stdio Server സൃഷ്ടിക്കൽ [stdio Server സൃഷ്ടിക്കൽ](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->