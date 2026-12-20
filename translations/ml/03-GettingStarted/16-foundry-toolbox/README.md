# Foundry Toolbox എന്താണ്?

**ഐച്ഛികം – ക്ലൗഡ് ആവശ്യമാണ്.** ഈ പാഠം സൗജന്യ തുടക്കക്കാരുടെ പഠനപാതയുടെ ഭാഗമല്ല.

**നില:** ഇടത്തരം; ഐച്ഛികം. **ആസൂത്രിത സമയം:** ഇതിനായി 15 മിനിറ്റ്
നിങ്ങൾക്ക് ഇതിനകം toolbox ഉണ്ടെങ്കിൽ പ്രായോഗിക ഘട്ടങ്ങൾക്ക്, കൂടാതെ
വായന ഉൾപ്പെടെ 30–45 മിനിറ്റ്. **മുൻവ്യവസ്ഥ:** [ഒരു ക്ലയന്റ് സൃഷ്ടിക്കുക](../02-client/README.md),
[ഒരു സെർവർ പരിശോധിച്ച് ഡീബഗ് ചെയ്യുക](../13-mcp-inspector/README.md), കൂടാതെ
[Toolkit vs Toolbox vs bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**ഐച്ഛിക പാത:** ശേഷം [ഒരു സെർവർ പരിശോധിച്ച് ഡീബഗ് ചെയ്യുക](../13-mcp-inspector/README.md);
പിന്നീട് തിരിച്ചുപോകുക [പഠനപാതയിലേക്ക്](../README.md#your-learning-path).

> [!WARNING]
> **Azure ആവശ്യമാണ് (പണമടച്ചുള്ള വിഭവങ്ങൾ).** നിങ്ങൾക്ക് ഒരു Azure സബ്‌സ്‌ക്രിപ്ഷനും
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> toolbox ഉള്ള പ്രോജക്റ്റും വിന്യസിച്ച മോഡലും ആവശ്യമാണ്. ഈ വിഭവങ്ങൾ നിലനിൽക്കുന്ന സമയത്ത് പണം ചെലവാകാം
> സൗജന്യ തുടക്കക്കാരുടെ പഠനപാതയാണ് പിന്തുടരുന്നതെങ്കിൽ ഈ പാഠം ഒഴിവാക്കുക; കോഴ്‌സിലെ പിന്നീടുള്ള ഒന്നിനും ഇതിനെ ആശ്രയിക്കുന്നില്ല.
> ഈ പാഠത്തെ ആശ്രയിക്കുന്നില്ല.

<!-- Separate callouts. -->

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ഹോസ്റ്റ് ചെയ്ത എൻഡ്‌പോയിന്റിനെക്കുറിച്ചുള്ള മുന്നറിയിപ്പ്:** ആ ലക്ഷ്യം ഈ കോഴ്‌സിന്റെ പ്രാദേശിക കോഡിനും
ടൂളിങ്ങിനും ബാധകമാണ്; Microsoft-ന്റെ ഹോസ്റ്റ് ചെയ്ത സേവനത്തിനല്ല. ഹോസ്റ്റ് ചെയ്ത Foundry Toolbox എൻഡ്‌പോയിന്റ് ഏത് MCP
പതിപ്പാണ് ഉപയോഗിക്കുന്നതെന്ന് ഈ പാഠം സാക്ഷ്യപ്പെടുത്തുന്നില്ല; കോഴ്‌സും ആ എൻഡ്‌പോയിന്റ്
ഇതിനെതിരെ പരിശോധിച്ചിട്ടില്ല `2026-07-28`. ഏതെങ്കിലും `2026-07-28`
പെരുമാറ്റത്തെ ആശ്രയിക്കുന്നതിന് മുമ്പ്, പരിശോധിക്കുക
[Foundry Toolbox documentation](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
നിങ്ങളുടെ ക്ലയന്റ് യഥാർത്ഥത്തിൽ ചർച്ച ചെയ്ത് തീരുമാനിക്കുന്ന പ്രോട്ടോക്കോൾ പതിപ്പും;
[ഘട്ടം 3-ലെ സ്ക്രിപ്റ്റ്](#step-3-list-tools-with-python) അത് പ്രിന്റ് ചെയ്യുന്നു. പുരോഗതി രേഖപ്പെടുത്തുക
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## പൂർത്തിയാക്കിയശേഷം വൃത്തിയാക്കുക

ഈ പാഠം toolbox-ൽ നിന്ന് വായിക്കുക മാത്രമാണ് ചെയ്യുന്നത്, അതിനാൽ വിഭവങ്ങളൊന്നും സൃഷ്ടിക്കുന്നില്ല. ഈ പാഠത്തിനായി മാത്രം നിങ്ങൾ ഒരു
toolbox അല്ലെങ്കിൽ പ്രോജക്റ്റ് സൃഷ്ടിച്ചിട്ടുണ്ടെങ്കിൽ, പണം ചെലവാകുന്നത് നിർത്താൻ ശേഷം അത് ഇല്ലാതാക്കുക:
പണം ചെലവാകുന്നത് നിർത്താൻ:

1. നിങ്ങളുടെ ഷെല്ലിൽ നിന്ന് ആക്സസ് ടോക്കൺ നീക്കുക (കാണുക [ഘട്ടം 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShell-ൽ, അല്ലെങ്കിൽ `unset TOKEN` bash-ൽ.
2. ഇത് ഉപയോഗിച്ച് toolbox ഇല്ലാതാക്കുക
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 അല്ലെങ്കിൽ അതിന് ശേഷമുള്ള പതിപ്പും `microsoft.foundry` എക്സ്റ്റൻഷനും), അല്ലെങ്കിൽ അത് ഇല്ലാതാക്കുക
   Foundry Toolkit-ലെ Toolboxes ടാബിൽ നിന്ന്:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   ഒരു toolbox ഇല്ലാതാക്കിയാൽ, അതിന്റെ എൻഡ്‌പോയിന്റ് പ്രവർത്തനം നിർത്തും.
3. ഈ പാഠത്തിനായി മാത്രം ഒരു റിസോഴ്‌സ് ഗ്രൂപ്പ് സൃഷ്ടിച്ചിട്ടുണ്ടെങ്കിൽ, Azure പോർട്ടലിൽ ആ റിസോഴ്‌സ്
   ഗ്രൂപ്പ് ഇല്ലാതാക്കുക, അല്ലെങ്കിൽ പ്രോജക്റ്റ് ഫോൾഡറിൽ നിന്ന് `azd down` റൺ ചെയ്യുക; അത്
   സൃഷ്ടിച്ചതാണ്. `azd down` ആ റിസോഴ്‌സ് ഗ്രൂപ്പിലുള്ള എല്ലാം ശാശ്വതമായി ഇല്ലാതാക്കുന്നു
   അതിനാൽ പങ്കിട്ടതോ നിലവിലുള്ളതോ ആയ പ്രോജക്റ്റിൽ ഇത് പ്രവർത്തിപ്പിക്കരുത്. കാണുക
   [വിഭവങ്ങൾ വൃത്തിയാക്കുക](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## നിങ്ങൾ പഠിക്കുന്നത്

ഈ പാഠം അവസാനിക്കുമ്പോഴേക്കും, നിങ്ങൾക്ക് ചെയ്യാൻ കഴിയുക:

- Foundry toolbox എന്താണെന്നും അതിൽ ഏതെല്ലാം തരത്തിലുള്ള ടൂളുകൾ കൂട്ടിച്ചേർക്കാമെന്നും വിശദീകരിക്കുക.
- ഏജന്റുകൾ toolbox-ലേക്ക് എങ്ങനെ കണക്റ്റ് ചെയ്യുന്നു എന്ന് വിവരിക്കുക.
- Microsoft Entra ID ഉപയോഗിച്ച് സൈൻ ഇൻ ചെയ്ത് MCP Inspector
  ഉം Python MCP ക്ലയന്റും ഉപയോഗിച്ച് toolbox-ലെ ടൂളുകളുടെ പട്ടിക നേടുക.
- എന്തുകൊണ്ടെന്ന് വിശദീകരിക്കുക `require_approval=always` തനിയെ ഒരു ടൂൾ കോൾ നിർത്തുന്നില്ല.

## Toolkit, Toolbox, bridge എന്നിവ വ്യത്യസ്ത കാര്യങ്ങളാണ്

**Foundry Toolkit** ഒരു VS Code എക്സ്റ്റൻഷനാണ്. **Foundry Toolbox** ഒരു മാനേജ് ചെയ്യപ്പെടുന്ന
Foundry പ്രോജക്റ്റിലെ MCP എൻഡ്‌പോയിന്റാണ്; ഈ പാഠം ഇതിനെക്കുറിച്ചാണ്. എന്നാൽ
**MCP bridge** ലെ [പാഠം 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
നിങ്ങളുടെ സ്വന്തം കോഡ് MCP ടൂളുകൾ ഒരു ഏജന്റിന് കൈമാറുന്ന കോഴ്‌സ് മാതൃകയാണ്. കാണുക
ഇവ [താരതമ്യ പട്ടിക](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) യും
പദാവലി [യും](../../00-Introduction/glossary.md#foundry-toolbox).

## ഒരു toolbox എന്താണ്?

ഒരു [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
Foundry പുറത്തുവിടുന്ന തിരഞ്ഞെടുത്ത ടൂളുകളുടെ കൂട്ടമാണ് **ഒരൊറ്റ MCP-അനുയോജ്യമായ
എൻഡ്‌പോയിന്റ്**. നിങ്ങൾ അത് ഒരു Foundry പ്രോജക്റ്റിൽ ഒരിക്കൽ നിർമ്മിക്കുന്നു; ആക്സസ് ഉള്ള ഏത് ഏജന്റിനും MCP ക്ലയന്റിനും
അതിലെ ടൂളുകൾ കണ്ടെത്തി ഉപയോഗിക്കാം. ഓരോ ടൂളിനുമുള്ള ക്രെഡൻഷ്യലുകൾ
നിങ്ങളുടെ ഏജന്റിന്റെ കോഡിലല്ല, പ്രോജക്റ്റ് കണക്ഷനുകളിലാണ് സൂക്ഷിക്കുന്നത്.

ഒരു toolbox-ലുള്ള ഓരോ മാറ്റവും മാറ്റാനാകാത്ത ഒരു **പതിപ്പ്**. ആദ്യ പതിപ്പ്
ആയിത്തീരുന്നു `default_version`; ഏജന്റുമാർ കാണുന്നതിന് മുമ്പ് പിന്നീടുള്ള പതിപ്പുകൾ പ്രമോട്ട് ചെയ്യണം
.

### ഒരു toolbox-ൽ കൂട്ടിച്ചേർക്കാവുന്ന ടൂൾ തരങ്ങൾ

പിന്തുണയ്ക്കുന്ന [ടൂളുകളുടെ പട്ടിക](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
പ്രകാരം, ഒരു toolbox-ൽ ഇവ ഒരുമിപ്പിക്കാം:

- [MCP സെർവറുകൾ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  ഇവ ഉൾപ്പെടെ [connector namespaces നൽകുന്ന മാനേജ് ചെയ്യപ്പെടുന്ന MCP സെർവറുകൾ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**പ്രിവ്യൂ**)
- [OpenAPI ടൂളുകൾ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [ഏജന്റ്-ടു-ഏജന്റ് (A2A) ടൂളുകൾ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [വെബ് തിരയൽ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), കോഡ് ഇന്റർപ്രിറ്റർ, ഫയൽ തിരയൽ, ബ്രൗസർ
  ഓട്ടോമേഷൻ, Fabric IQ, Work IQ, റിമൈൻഡർ ടൂൾ എന്നിവ
- [ടൂൾ തിരയൽ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  ഇവ ചേർക്കുന്നത് `tool_search` യും `call_tool` വലിയ toolbox-ുകൾക്കുള്ള സഹായികളും
- [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**പ്രിവ്യൂ**)

ചില ഏജന്റ് ടൂളുകൾ toolbox-ൽ ഉൾപ്പെടുത്താനാവില്ല; ഉദാഹരണത്തിന്
[ഫംഗ്ഷൻ കോളിംഗ്](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
എല്ലാ പ്രദേശങ്ങളിലും എല്ലാ മോഡലുകളിലും എല്ലാ ടൂൾ തരങ്ങളും ലഭ്യമല്ല.

## ഒരു toolbox ഏജന്റുകളുമായി ബന്ധിപ്പിക്കുന്ന രീതി

Streamable HTTP വഴി എത്തിച്ചേരുന്ന ഒരു MCP സെർവറാണ് toolbox. അഭ്യർത്ഥനകൾ അയയ്ക്കാൻ വിളിക്കുന്നവർ
scope-നുള്ള Microsoft Entra bearer token ഉപയോഗിക്കുന്നു `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*വാചകരൂപത്തിലുള്ള വിവരണം:* ഒരു ഏജന്റോ MCP ക്ലയന്റോ Entra
ടോക്കൺ ഉപയോഗിച്ച് ഒരു toolbox എൻഡ്‌പോയിന്റിലേക്ക് MCP അഭ്യർത്ഥനകൾ അയയ്ക്കുന്നു. toolbox ഓരോ കോളും അനുയോജ്യമായ
MCP സെർവർ, OpenAPI ടൂൾ, A2A ഏജന്റ്, അല്ലെങ്കിൽ ബിൽറ്റ്-ഇൻ ടൂളിലേക്ക്, ക്രെഡൻഷ്യലുകൾ ഉപയോഗിച്ച് കൈമാറുന്നു
അവ പ്രോജക്റ്റിന്റെ കണക്ഷനുകളിൽ സൂക്ഷിച്ചിരിക്കുന്നു.

കണക്റ്റ് ചെയ്യാനുള്ള സാധാരണ വഴികൾ:

- **ഹോസ്റ്റ് ചെയ്ത ഏജന്റുകൾ** Microsoft പരിപാലിക്കുന്ന
  [Python, .NET ഇന്റഗ്രേഷനുകൾ ഉപയോഗിച്ച്](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (കാണുക [ഹോസ്റ്റ് ചെയ്ത ഏജന്റുകൾ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** ഉപയോഗിച്ച് [Foundry Toolbox-നൊപ്പം LangChain ഉപയോഗിക്കുക](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **ഏതെങ്കിലും MCP ക്ലയന്റ്**, MCP Inspector അല്ലെങ്കിൽ ഈ പാഠത്തിലെ Python ക്ലയന്റ് പോലുള്ളത്
  ഒരു toolbox ഏതെല്ലാം ടൂളുകൾ പുറത്തുവിടുന്നു എന്ന് പരിശോധിക്കാൻ.

ഒരു toolbox-ന് രണ്ട് [എൻഡ്‌പോയിന്റ് മാതൃകകളുണ്ട്](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| പങ്ക് | എൻഡ്‌പോയിന്റ് | ഉപയോഗം |
| --- | --- | --- |
| ഉപഭോക്താവ് | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | ഏജന്റുകളെ കണക്റ്റ് ചെയ്യുക; എപ്പോഴും നൽകുന്നത് `default_version` |
| ഡെവലപ്പർ | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | പ്രമോട്ട് ചെയ്യുന്നതിന് മുമ്പ് ഒരു നിർദ്ദിഷ്ട പതിപ്പ് പരിശോധിക്കുക |

`{project_endpoint}` ഇങ്ങനെയാണ് കാണപ്പെടുന്നത്
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### അംഗീകാരം നൽകേണ്ടത് നിങ്ങളുടെ ഏജന്റിന്റെ ചുമതലയാണ്

ഒരു toolbox-ന് ഒരു ടൂളിനെ ഇങ്ങനെ അടയാളപ്പെടുത്താം `require_approval=always`. എൻഡ്‌പോയിന്റ് **ആ ടൂളിനായി കോൾ
തടയുന്നില്ല** `tools/call` : ആരോടും ചോദിക്കാതെ തന്നെ ഒരു ഏജന്റിന് അത് വിളിക്കാനാകും.
ഏജന്റിന്റെ സ്വന്തം കോഡ് ഉപയോക്താവിന് ടൂളിന്റെ പേരും
ആർഗ്യുമെന്റുകളും കാണിച്ച്, സമ്മതം കാത്തിരുന്നശേഷം മാത്രം കോൾ ചെയ്യണം. ഒരു system prompt മാത്രം
ഇത് നിർബന്ധമാക്കുന്നില്ല. കാണുക
[ടൂൾ അംഗീകാരം നിർബന്ധമാക്കുക](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
അംഗീകാരത്തെക്കുറിച്ചുള്ള മാർഗ്ഗനിർദ്ദേശം [നിങ്ങളുടെ ക്ലയന്റിലേക്ക് ഒരു LLM ചേർക്കുക](../03-llm-client/README.md),
എന്നതിലെ ടൈപ്പ് ചെയ്ത-`yes` അംഗീകാരവും
[പാഠം 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

ടൂളുകളുടെ പട്ടിക നേടുന്നത് അവ പ്രവർത്തിപ്പിക്കുന്നില്ല. ഈ പാഠത്തിലെ ഉദാഹരണങ്ങൾ ടൂളുകളുടെ പട്ടിക നേടുക മാത്രമാണ് ചെയ്യുന്നത്.

## ആരംഭിക്കുന്നതിന് മുമ്പ്

നിങ്ങൾക്ക് വേണ്ടത്:

- ഇതിനകം ഒരു toolbox ഉള്ള നിലവിലുള്ള Foundry പ്രോജക്റ്റ്. ഒന്ന് സൃഷ്ടിക്കാൻ, പിന്തുടരുക
  [ഒരു toolbox സൃഷ്ടിക്കുകയും മാനേജ് ചെയ്യുകയും ചെയ്യുക](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  അല്ലെങ്കിൽ [toolbox ദ്രുതാരംഭം](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- പ്രോജക്റ്റിൽ **Foundry User** റോൾ
  ([മുൻവ്യവസ്ഥകൾ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- കൂടാതെ [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  ഉപയോഗിച്ച് സൈൻ ഇൻ ചെയ്തിരിക്കണം `az login` പ്രോജക്റ്റ് ഉടമസ്ഥതയിലുള്ള ടെനന്റിലേക്ക്.
- MCP Inspector-നായി Node.js 26.14.0 LTS, Python ക്ലയന്റിനായി Python 3.13.

### toolbox എൻഡ്‌പോയിന്റ് നേടുക

ഉപയോഗിക്കുക **ഉപഭോക്തൃ** എൻഡ്‌പോയിന്റ്. താഴെപ്പറയുന്നവയിൽ ഏതെങ്കിലും ഒന്ന്:

- VS Code-ൽ തിരഞ്ഞെടുക്കുക **Activity Bar-ൽ** My Resources-ന്റെ കീഴിൽ
  **നിങ്ങളുടെ പ്രോജക്റ്റ്**, വികസിപ്പിക്കുക, തുടർന്ന് **Tools**. ലെ **Toolboxes**
  ടാബിൽ, ഇതിലെ മൂല്യം പകർത്തുക **Endpoint URL** കോളത്തിൽ.
- അല്ലെങ്കിൽ പ്രവർത്തിപ്പിച്ച് `azd ai toolbox show <toolbox-name>` മുകളിലെ ഉപഭോക്തൃ മാതൃകയിൽ നിന്ന് URL നിർമ്മിക്കുക.
  മുകളിലെ ഉപഭോക്തൃ മാതൃക.

അത് ഒരു പരിസ്ഥിതി വേരിയബിളിൽ സൂക്ഷിക്കുക. PowerShell-ൽ:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

bash-ൽ:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## ഘട്ടം 1: സൈൻ ഇൻ ചെയ്ത് ടോക്കൺ നേടുക

Inspector-ന് ഒരു bearer token വേണം. Foundry-ക്കായി ഹ്രസ്വകാല Entra ടോക്കൺ നേടി
അത് ഒരു പരിസ്ഥിതി വേരിയബിളിൽ സൂക്ഷിക്കുക. URL-ൽ ഒരിക്കലും ടോക്കൺ ഇടരുത്.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> ടോക്കണിനെ പാസ്‌വേഡ് പോലെ കൈകാര്യം ചെയ്യുക. അത് പ്രിന്റ് ചെയ്യുകയോ പങ്കിടുകയോ commit ചെയ്യുകയോ അരുത്.
> കമാൻഡ് ലൈനിൽ ടൈപ്പ് ചെയ്യുന്ന ടോക്കണുകൾ ഷെൽ ചരിത്രത്തിലോ പ്രോസസ്
> ലിസ്റ്റുകളിലോ വന്നേക്കാം; അതിനാൽ പൂർത്തിയാക്കുമ്പോൾ വേരിയബിൾ നീക്കുക (കാണുക
> [വൃത്തിയാക്കുക](#clean-up-when-you-finish)).

## ഘട്ടം 2: MCP Inspector ഉപയോഗിച്ച് ടൂളുകളുടെ പട്ടിക നേടുക

toolbox-നെതിരെ പിൻ ചെയ്ത Inspector CLI പ്രവർത്തിപ്പിക്കുക. അത് അയയ്ക്കുന്നത് `tools/list` യും
ഫലം പ്രിന്റ് ചെയ്യുന്നു.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

ഫലത്തിലെ ഓരോ ടൂളിനും ഒരു `name`, ഒരു `description`, ഒരു `inputSchema`, കൂടാതെ,
toolbox ടൂളുകൾക്ക്, ഒരു `_meta.tool_configuration.require_approval` മൂല്യമുണ്ട്. ഈ
പ്രിന്റ് ചെയ്യുമ്പോൾ Inspector രഹസ്യ ഹെഡറുകൾ മറയ്ക്കുന്നു. Inspector-ന്റെ കൂടുതൽ
ഓപ്ഷനുകൾക്കായി കാണുക [ഒരു സെർവർ പരിശോധിച്ച് ഡീബഗ് ചെയ്യുക](../13-mcp-inspector/README.md).

## ഘട്ടം 3: Python ഉപയോഗിച്ച് ടൂളുകളുടെ പട്ടിക നേടുക

ഈ [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) സ്ക്രിപ്റ്റ് സൈൻ ഇൻ ചെയ്യാൻ ഉപയോഗിക്കുന്നത്
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
ഇത് നിങ്ങളുടെ `az login` സെഷൻ വീണ്ടും ഉപയോഗിക്കുന്നു. ഇത് toolbox-ലേക്ക് കണക്റ്റ് ചെയ്ത് എല്ലാ ടൂളുകളും പട്ടികപ്പെടുത്തുന്നു
; ഓരോ ടൂളിന്റെയും പേര്, അംഗീകാര ക്രമീകരണം, വിവരണം എന്നിവ പ്രിന്റ് ചെയ്യുന്നു. ഇത് ഒരിക്കലും
ടൂൾ വിളിക്കുകയോ ടോക്കൺ പ്രിന്റ് ചെയ്യുകയോ ഇല്ല.

ഈ `16-foundry-toolbox/python` ഫോൾഡറിൽ നിന്ന്:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

സ്ക്രിപ്റ്റ് വായിക്കുന്നത് `TOOLBOX_ENDPOINT` പരിസ്ഥിതിയിൽ നിന്നാണ്. പകരം നിങ്ങൾക്ക് പകർത്താം
`.env.example` ലേക്ക് `.env` എൻഡ്‌പോയിന്റ് അവിടെ ഒട്ടിക്കാം; `.env` ഇത് അവഗണിക്കുന്നത്
Git ആണ്. വേരിയബിൾ ഇല്ലെങ്കിൽ, സൈൻ ഇൻ ചെയ്യുന്നതിന് മുമ്പ് സ്ക്രിപ്റ്റ് നിർത്തും.

സ്ക്രിപ്റ്റിന്റെ മുഖ്യഭാഗം ടോക്കൺ ഒരു ഹെഡറായി അയച്ച് ടൂളുകൾ ആവശ്യപ്പെടുന്നു:

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` സെർവറിന് ആവശ്യമുള്ളപ്പോൾ പഴയ കണക്ഷൻ ഹാൻഡ്‌ഷേക്ക് ഉപയോഗിക്കാൻ ക്ലയന്റിനെ അനുവദിക്കുന്നു
ആവശ്യമുണ്ട്. ക്ലയന്റ് യഥാർത്ഥത്തിൽ ചർച്ച ചെയ്ത് തീരുമാനിച്ച പ്രോട്ടോക്കോൾ പതിപ്പ് സ്ക്രിപ്റ്റ് പ്രിന്റ് ചെയ്യുന്നു
; അതിനാൽ നിങ്ങളുടെ toolbox ഏത് പതിപ്പാണ് ഉപയോഗിച്ചതെന്ന് കാണാം.

ഉദാഹരണ ഔട്ട്പുട്ട് (വിവരണാർത്ഥം മാത്രം; നിങ്ങളുടെ ടൂളുകളുടെ പേരുകളും പതിപ്പും വിവരണങ്ങളും
വ്യത്യസ്തമായിരിക്കും):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

എങ്കിൽ `send_email` ഒരു ഏജന്റ് ഉപയോഗിച്ചിരുന്നെങ്കിൽ, അതിന്റെ കോഡ്
വിളിക്കുന്നതിന് മുമ്പ് ഉപയോക്താവിനോട് ചോദിക്കേണ്ടതുണ്ടായിരുന്നു.

## മറ്റ് ഭാഷകൾ

toolbox ഇന്റഗ്രേഷനുകൾ Microsoft പരിപാലിക്കുന്നത് **Python, .NET എന്നിവയ്ക്ക്** മാത്രമാണ്; അതിനാൽ ഈ
പാഠത്തിൽ TypeScript, Java, Rust ഉദാഹരണങ്ങളില്ല. മറ്റൊരു ഭാഷയിൽ നിന്ന് toolbox വിളിക്കാൻ,
സാധാരണ MCP Streamable HTTP ക്ലയന്റ് ഉപയോഗിക്കുകയും സ്വന്തം
Entra ടോക്കൺ നേടുകയും `https://ai.azure.com/.default`ഹോസ്റ്റ് ചെയ്ത ഏജന്റിന്റെ
റൺടൈം കരാർ സ്വയം നടപ്പിലാക്കുകയും വേണം
([ഹോസ്റ്റ് ചെയ്ത ഏജന്റിനൊപ്പം toolbox ഉപയോഗിക്കുക](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
ഇഷ്ടാനുസൃത സൈൻ-ഇൻ കോഡില്ലാതെ അത് കാണിക്കാനാകുമ്പോൾ മറ്റ് ഭാഷകൾക്കായുള്ള
ഉദാഹരണങ്ങൾ ആസൂത്രണം ചെയ്തിട്ടുണ്ട്.

## പ്രശ്നപരിഹാരം

| ലക്ഷണം | എന്താണ് പരിശോധിക്കേണ്ടത് |
| --- | --- |
| HTTP 401 | ടോക്കൺ കാലഹരണപ്പെട്ടു അല്ലെങ്കിൽ തെറ്റായ scope ഉപയോഗിച്ചു. ഇതിനായി പുതിയ ടോക്കൺ നേടുക `https://ai.azure.com/.default`. |
| HTTP 403 | രണ്ട് ആക്സസ് പരിശോധനകളുണ്ട്: toolbox വിളിക്കുന്ന നിങ്ങളുടെ ഐഡന്റിറ്റിയും, toolbox ഓരോ ഡൗൺസ്ട്രീം ടൂളിനെയും വിളിക്കുന്നതും. ആദ്യം പ്രോജക്റ്റും പതിപ്പും നിങ്ങളുടെ റോളും പരിശോധിക്കുക; കാണുക [Toolbox authentication](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| ടൂളുകളൊന്നുമില്ല, അല്ലെങ്കിൽ പ്രതീക്ഷിച്ചതിലും കുറവ് | toolbox-ന്റെ പേരും ഡിഫോൾട്ട് പതിപ്പിൽ ടൂളുകൾ ഉണ്ടെന്നും പരിശോധിക്കുക. MCP, A2A, OpenAPI ടൂളുകൾക്കായി അവയുടെ കണക്ഷനുകളും അനുമതികളും പരിശോധിക്കുക. ബിൽറ്റ്-ഇൻ ടൂളുകൾ സജ്ജീകരിക്കപ്പെടുകയായിരിക്കാം; കുറച്ച് സെക്കൻഡ് കാത്തിരുന്ന് വീണ്ടും ശ്രമിക്കുക. |
| പുതിയ പതിപ്പിലെ ഉപകരണങ്ങൾ ദൃശ്യമാകുന്നില്ല | ഉപഭോക്തൃ എൻഡ്‌പോയിന്റ് സ്ഥിരസ്ഥിതി പതിപ്പ് മാത്രമാണ് നൽകുന്നത്. [പതിപ്പ് പ്രമോട്ട് ചെയ്യുക](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), അല്ലെങ്കിൽ ഡെവലപ്പർ എൻഡ്‌പോയിന്റ് ഉപയോഗിച്ച് അത് പരീക്ഷിക്കുക. |
| മറ്റെന്തെങ്കിലും | പിന്തുടരുക [പ്രശ്‌നപരിഹാരം കാണുക](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) ഒപ്പം [കണ്ടെത്തൽ പരാജയങ്ങൾ കണ്ടെത്തുക](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). പിന്തുണാ അഭ്യർത്ഥനകളിൽ ഒരിക്കലും ടോക്കണുകൾ ഉൾപ്പെടുത്തരുത്. |

## നിങ്ങളുടെ ധാരണ പരിശോധിക്കുക

1. ഏതാണ് മാനേജ് ചെയ്യപ്പെടുന്ന MCP എൻഡ്‌പോയിന്റ്: Foundry Toolkit ആണോ Foundry Toolbox ആണോ?
   *Foundry Toolbox. Foundry Toolkit VS Code എക്സ്റ്റൻഷനാണ്.*
2. ഒരു ഉപകരണം ഇങ്ങനെ അടയാളപ്പെടുത്തിയിരിക്കുന്നു `require_approval=always`. Toolbox നിരസിക്കുമോ
   `tools/call` ആരും അംഗീകരിക്കാത്തത്? *ഇല്ല. നിങ്ങളുടെ ഏജന്റിന്റെ കോഡ് ഉപയോക്താവിനോട് ചോദിക്കണം
   ആദ്യം.*
3. ഏജന്റുകളിൽ ഉപഭോക്തൃ എൻഡ്‌പോയിന്റ് ഉപയോഗിക്കുന്നത് എന്തിന്? *അത് എപ്പോഴും സ്ഥിരസ്ഥിതി
   പതിപ്പാണ് നൽകുന്നത്, അതിനാൽ ഏജന്റിന്റെ കോഡ് മാറ്റാതെ പുതിയ പതിപ്പ് പ്രമോട്ട് ചെയ്യാം.*

## സംഗ്രഹവും അടുത്ത ഘട്ടവും

Foundry toolbox പലതരം ഉപകരണങ്ങളെ ഒരു MCP എൻഡ്‌പോയിന്റിന് പിന്നിൽ ലഭ്യമാക്കുന്നു; ഇതിൽ സൈൻ ഇൻ ചെയ്തിരിക്കുന്നത്
Microsoft Entra ID ഉപയോഗിച്ചാണ്. Inspector, Python എന്നിവ ഉപയോഗിച്ച് അതിലെ ഉപകരണങ്ങൾ പട്ടികപ്പെടുത്തി
അവയിലൊന്നും പ്രവർത്തിപ്പിക്കാതെ. ഓർക്കുക, [വൃത്തിയാക്കുക](#clean-up-when-you-finish),
തുടർന്ന് മടങ്ങുക [പഠന പാതയിലേക്ക്](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->