# Foundry Toolbox എന്താണ്?

**ഐച്ഛികം – ക്ലൗഡ് ആവശ്യമാണ്.** ഈ പാഠം സൗജന്യ തുടക്കക്കാരുടെ പഠനപാതയുടെ ഭാഗമല്ല.

**നില:** ഇടത്തരം; ഐച്ഛികം. **ആസൂത്രിത സമയം:** ഇതിനായി 15 മിനിറ്റ്
ഇതിനകം toolbox ഉണ്ടെങ്കിൽ പ്രായോഗിക ഘട്ടങ്ങൾക്ക്;
വായന ഉൾപ്പെടെ 30–45 മിനിറ്റ്. **മുൻവ്യവസ്ഥ:** [ഒരു ക്ലയന്റ് സൃഷ്ടിക്കുക](../02-client/README.md),
[ഒരു സെർവർ പരിശോധിച്ച് ഡീബഗ് ചെയ്യുക](../13-mcp-inspector/README.md), കൂടാതെ
[Toolkit vs Toolbox vs bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**ഐച്ഛിക പാത:** ശേഷം [ഒരു സെർവർ പരിശോധിച്ച് ഡീബഗ് ചെയ്യുക](../13-mcp-inspector/README.md);
തുടർന്ന് തിരികെ പോകുക [പഠനപാതയിലേക്ക്](../README.md#your-learning-path).

> [!WARNING]
> **Azure ആവശ്യമാണ് (പണം ഈടാക്കുന്ന വിഭവങ്ങൾ).** നിങ്ങൾക്ക് ഒരു Azure സബ്‌സ്‌ക്രിപ്ഷനും
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> toolbox ഉള്ള ഒരു പ്രോജക്റ്റും വിന്യസിച്ച ഒരു മോഡലും ആവശ്യമാണ്. ഈ വിഭവങ്ങൾ നിലനിൽക്കുന്ന കാലയളവിൽ അവയ്ക്ക് പണം
> ഈടാക്കാം. സൗജന്യ തുടക്കക്കാരുടെ പഠനപാത പിന്തുടരുകയാണെങ്കിൽ ഈ പാഠം ഒഴിവാക്കുക;
> കോഴ്‌സിലെ പിന്നീടുള്ള ഒന്നിനും ഇത് ആശ്രിതമല്ല.

<!-- Separate callouts. -->

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ഹോസ്റ്റ് ചെയ്ത എൻഡ്‌പോയിന്റിനെക്കുറിച്ചുള്ള മുന്നറിയിപ്പ്:** ആ ലക്ഷ്യം ഈ കോഴ്‌സിന്റെ പ്രാദേശിക കോഡിനും
ടൂളിംഗിനുമാണ് ബാധകം; Microsoft-ന്റെ ഹോസ്റ്റ് ചെയ്ത സേവനത്തിനല്ല. ഹോസ്റ്റ് ചെയ്ത Foundry Toolbox എൻഡ്‌പോയിന്റ് ഏത് MCP
പതിപ്പാണ് ഉപയോഗിക്കുന്നതെന്ന് ഈ പാഠം സാക്ഷ്യപ്പെടുത്തുന്നില്ല; കോഴ്‌സും ആ എൻഡ്‌പോയിന്റ്
ഇതിനെതിരെ പരീക്ഷിച്ചിട്ടില്ല `2026-07-28`. ഏതെങ്കിലും `2026-07-28`
പ്രവർത്തനരീതിയെ ആശ്രയിക്കുന്നതിന് മുമ്പ്
[Foundry Toolbox ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
കൂടാതെ നിങ്ങളുടെ ക്ലയന്റ് യഥാർത്ഥത്തിൽ ചർച്ച ചെയ്ത് തീരുമാനിക്കുന്ന പ്രോട്ടോക്കോൾ പതിപ്പും പരിശോധിക്കുക;
[ഘട്ടം 3-ലെ സ്ക്രിപ്റ്റ്](#step-3-list-tools-with-python) അത് പ്രിന്റ് ചെയ്യുന്നു. പുരോഗതി പിന്തുടരുക
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## പൂർത്തിയാക്കിയ ശേഷം വൃത്തിയാക്കുക

ഈ പാഠം ഒരു toolbox-ൽ നിന്ന് മാത്രം വായിക്കുന്നതിനാൽ വിഭവങ്ങളൊന്നും സൃഷ്ടിക്കുന്നില്ല. ഈ പാഠത്തിനായി മാത്രം
ഒരു toolbox-ഓ പ്രോജക്റ്റോ സൃഷ്ടിച്ചെങ്കിൽ, അതിന് പണം നൽകുന്നത്
നിർത്താൻ പിന്നീട് അത് ഇല്ലാതാക്കുക:

1. നിങ്ങളുടെ ഷെല്ലിൽ നിന്ന് ആക്സസ് ടോക്കൺ നീക്കുക (കാണുക [ഘട്ടം 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShell-ൽ, അല്ലെങ്കിൽ `unset TOKEN` bash-ൽ.
2. ഇതുപയോഗിച്ച് toolbox ഇല്ലാതാക്കുക:
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 അല്ലെങ്കിൽ അതിനു ശേഷമുള്ള പതിപ്പും `microsoft.foundry` എക്സ്റ്റൻഷനും), അല്ലെങ്കിൽ അത് ഇല്ലാതാക്കുക
   Foundry Toolkit-ലെ Toolboxes ടാബിൽ നിന്ന്:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   ഒരു toolbox ഇല്ലാതാക്കിയാൽ, അതിന്റെ എൻഡ്‌പോയിന്റ് പ്രവർത്തിക്കാതാകും.
3. ഈ പാഠത്തിനായി മാത്രം ഒരു റിസോഴ്‌സ് ഗ്രൂപ്പ് സൃഷ്ടിച്ചെങ്കിൽ, Azure പോർട്ടലിൽ ആ റിസോഴ്‌സ്
   ഗ്രൂപ്പ് ഇല്ലാതാക്കുക, അല്ലെങ്കിൽ പ്രോജക്റ്റ് ഫോൾഡറിൽ നിന്ന് `azd down` එය സൃഷ്ടിച്ച
   കമാൻഡ് പ്രവർത്തിപ്പിക്കുക. `azd down` ഇത് ആ റിസോഴ്‌സ് ഗ്രൂപ്പിലുള്ള എല്ലാം ശാശ്വതമായി
   ഇല്ലാതാക്കും; അതിനാൽ പങ്കിട്ടതോ നിലവിലുള്ളതോ ആയ ഒരു പ്രോജക്റ്റിൽ ഇത് പ്രവർത്തിപ്പിക്കരുത്. കാണുക:
   [വിഭവങ്ങൾ വൃത്തിയാക്കുക](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## നിങ്ങൾ പഠിക്കുന്നത്

ഈ പാഠത്തിന്റെ അവസാനം നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:

- Foundry toolbox എന്താണെന്നും അതിൽ ഏതു തരം ടൂളുകൾ കൂട്ടിച്ചേർക്കാമെന്നും വിശദീകരിക്കുക.
- ഏജന്റുകൾ ഒരു toolbox-ലേക്ക് എങ്ങനെ ബന്ധപ്പെടുന്നു എന്ന് വിവരിക്കുക.
- Microsoft Entra ID ഉപയോഗിച്ച് സൈൻ ഇൻ ചെയ്ത് MCP Inspector-ഉം
  Python MCP ക്ലയന്റും ഉപയോഗിച്ച് toolbox-ിലെ ടൂളുകൾ പട്ടികപ്പെടുത്തുക.
- എന്തുകൊണ്ട് `require_approval=always` സ്വതന്ത്രമായി ഒരു ടൂൾ കോൾ തടയുന്നില്ലെന്ന് വിശദീകരിക്കുക.

## Toolkit, Toolbox, bridge എന്നിവ വ്യത്യസ്ത കാര്യങ്ങളാണ്

**Foundry Toolkit** ഒരു VS Code എക്സ്റ്റൻഷനാണ്. **Foundry Toolbox** കൈകാര്യം ചെയ്യുന്ന
Foundry പ്രോജക്റ്റിലെ MCP എൻഡ്‌പോയിന്റാണ്; ഈ പാഠം ഇതിനെക്കുറിച്ചാണ്. എന്നാൽ
**MCP bridge** ലെ [പാഠം 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
എന്നത് നിങ്ങളുടെ സ്വന്തം കോഡ് MCP ടൂളുകൾ ഒരു ഏജന്റിന് കൈമാറുന്ന കോഴ്‌സ് മാതൃകയാണ്. കാണുക:
ഈ [താരതമ്യപ്പട്ടിക](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) ഒപ്പം
ഈ [പദാവലി](../../00-Introduction/glossary.md#foundry-toolbox).

## toolbox എന്താണ്?

ഒരു [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
എന്നത് Foundry പുറത്തുവിടുന്ന, തിരഞ്ഞെടുത്ത ടൂളുകളുടെ ഒരു കൂട്ടമാണ്; അത് നൽകുന്നത് **ഒരു MCP-യോട് പൊരുത്തപ്പെടുന്ന
എൻഡ്‌പോയിന്റിലൂടെയാണ്**. Foundry പ്രോജക്റ്റിൽ ഒരിക്കൽ നിർമ്മിച്ചാൽ, ആക്സസ് ഉള്ള ഏതൊരു ഏജന്റിനും MCP ക്ലയന്റിനും അതിലെ ടൂളുകൾ
കണ്ടെത്തി ഉപയോഗിക്കാനാകും. ഓരോ ടൂളിന്റെയും ക്രെഡൻഷ്യലുകൾ നിങ്ങളുടെ ഏജന്റിന്റെ കോഡിലല്ല,
പ്രോജക്റ്റ് കണക്ഷനുകളിലാണ് സൂക്ഷിച്ചിരിക്കുന്നത്.

toolbox-ൽ വരുത്തുന്ന ഓരോ മാറ്റവും മാറ്റാനാകാത്ത ഒരു **പതിപ്പ്**. ആദ്യ പതിപ്പ്
ആകുന്നു `default_version`; дараагийн പതിപ്പുകൾ ഏജന്റുകൾക്ക് കാണുന്നതിന് മുമ്പ് പ്രമോട്ട് ചെയ്യണം
.

### toolbox-ൽ കൂട്ടിച്ചേർക്കാവുന്ന ടൂൾ തരങ്ങൾ

പിന്തുണയ്ക്കുന്ന ടൂളുകളുടെ [പട്ടിക പ്രകാരം](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
ഒരു toolbox-ൽ ഇവ ഒരുമിപ്പിക്കാം:

- [MCP സെർവറുകൾ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  ഇതിൽ ഉൾപ്പെടുന്നു: [connector namespaces ഉപയോഗിച്ച് പ്രവർത്തിക്കുന്ന മാനേജ് ചെയ്ത MCP സെർവറുകൾ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**പ്രിവ്യൂ**)
- [OpenAPI ടൂളുകൾ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [ഏജന്റ്-ടു-ഏജന്റ് (A2A) ടൂളുകൾ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [വെബ് തിരയൽ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), കോഡ് ഇന്റർപ്രിറ്റർ, ഫയൽ തിരയൽ, ബ്രൗസർ
  ഓട്ടോമേഷൻ, Fabric IQ, Work IQ, ഓർമ്മപ്പെടുത്തൽ ടൂൾ എന്നിവ
- [ടൂൾ തിരയൽ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  ഇവ ചേർക്കുന്നു: `tool_search` ഒപ്പം `call_tool` വലിയ toolbox-കൾക്കുള്ള സഹായക ടൂളുകൾ
- [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**പ്രിവ്യൂ**)

ചില ഏജന്റ് ടൂളുകൾ toolbox-ൽ ഉൾപ്പെടുത്താനാവില്ല; ഉദാഹരണത്തിന്
[ഫംഗ്ഷൻ കോളിംഗ്](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
എല്ലാ മേഖലകളിലും എല്ലാ മോഡലുകളിലും എല്ലാ ടൂൾ തരങ്ങളും ലഭ്യമല്ല.

## ഒരു toolbox ഏജന്റുകളുമായി എങ്ങനെ ബന്ധപ്പെടുന്നു

toolbox എന്നത് Streamable HTTP വഴി ലഭ്യമാകുന്ന MCP സെർവറാണ്. വിളിക്കുന്നവർ ഒരു
Microsoft Entra bearer token അയയ്ക്കുന്നു; അതിന്റെ സ്കോപ്പ് `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*ടെക്സ്റ്റ് രൂപത്തിലുള്ള വിവരണം:* ഒരു ഏജന്റോ MCP ക്ലയന്റോ Entra
ടോക്കൺ ഉപയോഗിച്ച് ഒരു toolbox എൻഡ്‌പോയിന്റിലേക്ക് MCP അഭ്യർത്ഥനകൾ അയയ്ക്കുന്നു. toolbox ഓരോ കോൾ അതിന് അനുയോജ്യമായ
MCP സെർവർ, OpenAPI ടൂൾ, A2A ഏജന്റ്, അല്ലെങ്കിൽ ബിൽറ്റ്-ഇൻ ടൂളിലേക്ക്,
പ്രോജക്റ്റിന്റെ കണക്ഷനുകളിൽ സൂക്ഷിച്ചിരിക്കുന്ന ക്രെഡൻഷ്യലുകൾ ഉപയോഗിച്ച് കൈമാറുന്നു.

ബന്ധിപ്പിക്കാനുള്ള പൊതുവായ മാർഗങ്ങൾ:

- **ഹോസ്റ്റ് ചെയ്ത ഏജന്റുകൾ** Microsoft പരിപാലിക്കുന്ന
  [Python, .NET സംയോജനങ്ങൾ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (കാണുക [ഹോസ്റ്റ് ചെയ്ത ഏജന്റുകൾ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** ഉപയോഗിച്ച് [Foundry Toolbox LangChain-നൊപ്പം ഉപയോഗിക്കുക](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **ഏതൊരു MCP ക്ലയന്റും**, ഉദാഹരണത്തിന് MCP Inspector അല്ലെങ്കിൽ ഈ
  പാഠത്തിലെ Python ക്ലയന്റ്; toolbox ഏതെല്ലാം ടൂളുകളാണ് പുറത്തുവിടുന്നതെന്ന് പരിശോധിക്കാൻ.

ഒരു toolbox-ന് രണ്ട് [എൻഡ്‌പോയിന്റ് മാതൃകകളുണ്ട്](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| പങ്ക് | എൻഡ്‌പോയിന്റ് | ഉപയോഗം |
| --- | --- | --- |
| ഉപഭോക്താവ് | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | ഏജന്റുകളെ ബന്ധിപ്പിക്കുക; എല്ലായ്പ്പോഴും `default_version` |
| ഡെവലപ്പർ | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | പ്രമോട്ട് ചെയ്യുന്നതിന് മുമ്പ് ഒരു നിർദ്ദിഷ്ട പതിപ്പ് പരിശോധിക്കുക |

`{project_endpoint}` ഇങ്ങനെയാണ് കാണപ്പെടുന്നത്
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### അംഗീകാരം ഉറപ്പാക്കേണ്ടത് നിങ്ങളുടെ ഏജന്റിന്റെ ചുമതലയാണ്

ഒരു toolbox-ൽ ഒരു ടൂളിനെ `require_approval=always`എന്ന് അടയാളപ്പെടുത്താനാകും. എൻഡ്‌പോയിന്റ് **അത്
തടയുന്നില്ല** `tools/call` ആ ടൂളിനുള്ള കോൾ: ആരുടെയും അനുമതി ചോദിക്കാതെ തന്നെ ഒരു ഏജന്റിന് അത് വിളിക്കാം.
നിങ്ങളുടെ ഏജന്റിന്റെ സ്വന്തം കോഡ് ഉപയോക്താവിന് ടൂളിന്റെ പേരും
ആർഗ്യുമെന്റുകളും കാണിച്ച്, സമ്മതം ലഭിക്കുന്നതുവരെ കാത്തിരുന്നശേഷം മാത്രമേ കോൾ ചെയ്യാവൂ. ഒരു സിസ്റ്റം പ്രോംപ്റ്റ് മാത്രം
ഇത് നടപ്പാക്കുന്നില്ല. കാണുക:
[ടൂൾ അംഗീകാരം നിർബന്ധമാക്കുക](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
അംഗീകാര മാർഗനിർദേശം [നിങ്ങളുടെ ക്ലയന്റിലേക്ക് ഒരു LLM ചേർക്കുക](../03-llm-client/README.md),
കൂടാതെ ടൈപ്പ് ചെയ്ത`yes` അംഗീകാരവും
[പാഠം 5.13-ൽ](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

ടൂളുകൾ പട്ടികപ്പെടുത്തുന്നത് അവ പ്രവർത്തിപ്പിക്കുന്നില്ല. ഈ പാഠത്തിലെ ഉദാഹരണങ്ങൾ ടൂളുകൾ പട്ടികപ്പെടുത്തുക മാത്രമാണ് ചെയ്യുന്നത്.

## ആരംഭിക്കുന്നതിന് മുമ്പ്

നിങ്ങൾക്ക് ആവശ്യമായവ:

- toolbox ഇതിനകം ഉള്ള, നിലവിലുള്ള Foundry പ്രോജക്റ്റ്. ഒന്ന് സൃഷ്ടിക്കാൻ, പിന്തുടരുക:
  [ഒരു toolbox സൃഷ്ടിക്കുകയും കൈകാര്യം ചെയ്യുകയും ചെയ്യുക](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  അല്ലെങ്കിൽ [toolbox ദ്രുതാരംഭം](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- പ്രോജക്റ്റിലെ **Foundry User** റോൾ
  ([മുൻവ്യവസ്ഥകൾ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- ഇവയും ആവശ്യമാണ്: [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  സൈൻ ഇൻ ചെയ്തിരിക്കണം `az login` പ്രോജക്റ്റിന്റെ ഉടമസ്ഥതയിലുള്ള ടെനന്റിലേക്ക്.
- MCP Inspector-നായി Node.js 26.14.0 LTS, Python ക്ലയന്റിനായി Python 3.13 എന്നിവ.

### toolbox എൻഡ്‌പോയിന്റ് നേടുക

ഉപയോഗിക്കുക: **ഉപഭോക്തൃ** എൻഡ്‌പോയിന്റ്. താഴെ പറയുന്നവയിൽ ഒന്ന്:

- VS Code-ൽ തിരഞ്ഞെടുക്കുക: **Foundry Toolkit** Activity Bar-ൽ. My Resources-ന് കീഴിൽ
  **നിങ്ങളുടെ പ്രോജക്റ്റ് വികസിപ്പിക്കുക, തുടർന്ന്**, പ്രോജക്റ്റിനുള്ളിൽ **Tools**. ഇതിലെ **Toolboxes**
  ടാബിൽ നിന്ന്, **Endpoint URL** നിരയിലെ മൂല്യം പകർത്തുക.
- അല്ലെങ്കിൽ പ്രവർത്തിപ്പിക്കുക: `azd ai toolbox show <toolbox-name>` മുകളിലെ ഉപഭോക്തൃ മാതൃകയിൽ നിന്ന് URL നിർമ്മിക്കുക.
  മുകളിലെ ഉപഭോക്തൃ മാതൃക ഉപയോഗിച്ച് URL നിർമ്മിക്കുക.

അത് ഒരു പരിസ്ഥിതി വേരിയബിളിൽ സൂക്ഷിക്കുക. PowerShell-ൽ:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

bash-ൽ:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## ഘട്ടം 1: സൈൻ ഇൻ ചെയ്ത് ടോക്കൺ നേടുക

Inspector-ന് ഒരു bearer token ആവശ്യമാണ്. Foundry-ക്കായി ഹ്രസ്വകാല Entra ടോക്കൺ നേടി
അത് ഒരു പരിസ്ഥിതി വേരിയബിളിൽ സൂക്ഷിക്കുക. URL-ൽ ഒരിക്കലും ടോക്കൺ ചേർക്കരുത്.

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
> ലിസ്റ്റുകളിലോ പ്രത്യക്ഷപ്പെടാം; അതിനാൽ പൂർത്തിയാക്കിയാൽ വേരിയബിൾ മായ്ക്കുക (കാണുക
> [വൃത്തിയാക്കുക](#clean-up-when-you-finish)).

## ഘട്ടം 2: MCP Inspector ഉപയോഗിച്ച് ടൂളുകൾ പട്ടികപ്പെടുത്തുക

toolbox-നെതിരെ നിശ്ചിത Inspector CLI പ്രവർത്തിപ്പിക്കുക. അത് അയയ്ക്കുന്നത് `tools/list` ഇതും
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

ഫലത്തിലെ ഓരോ ടൂളിനും `name`ഒരു `description`ഒരു `inputSchema`കൂടാതെ
toolbox ടൂളുകൾക്ക് `_meta.tool_configuration.require_approval` മൂല്യം ഉണ്ടായിരിക്കും. അതിലെ
പ്രിന്റ് ചെയ്യുമ്പോൾ Inspector സെൻസിറ്റീവ് ഹെഡറുകൾ മറയ്ക്കുന്നു. Inspector-ന്റെ കൂടുതൽ
ഓപ്ഷനുകൾക്ക് കാണുക: [ഒരു സെർവർ പരിശോധിച്ച് ഡീബഗ് ചെയ്യുക](../13-mcp-inspector/README.md).

## ഘട്ടം 3: Python ഉപയോഗിച്ച് ടൂളുകൾ പട്ടികപ്പെടുത്തുക

ഈ [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) സ്ക്രിപ്റ്റ് സൈൻ ഇൻ ചെയ്യാൻ ഉപയോഗിക്കുന്നത്
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
നിങ്ങളുടെ നിലവിലെ സെഷൻ വീണ്ടും ഉപയോഗിക്കുന്നു. ഇത് toolbox-ലേക്ക് ബന്ധിപ്പിച്ച്, ഓരോ `az login` ടൂളും പട്ടികപ്പെടുത്തി, ഓരോ ടൂളിന്റെയും പേര്, അംഗീകാര ക്രമീകരണം, വിവരണം എന്നിവ പ്രിന്റ് ചെയ്യുന്നു. ഇത് ഒരിക്കലും
ഒരു ടൂളും വിളിക്കുകയോ ടോക്കൺ പ്രിന്റ് ചെയ്യുകയോ ചെയ്യുന്നില്ല.
ഇത് ഒരിക്കലും

ഫോൾഡറിൽ നിന്ന് `16-foundry-toolbox/python` പ്രവർത്തിപ്പിക്കുക:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

സ്ക്രിപ്റ്റ് വായിക്കുന്നത് `TOOLBOX_ENDPOINT` പരിസ്ഥിതിയിൽ നിന്നാണ്. പകരം നിങ്ങൾക്ക്
`.env.example` എന്നതിലേക്ക് `.env` പകർത്തി എൻഡ്‌പോയിന്റ് അവിടെ ഒട്ടിക്കാം; `.env` ഇത് അവഗണിക്കുന്നത്
Git ആണ്. വേരിയബിൾ ഇല്ലെങ്കിൽ, സൈൻ ഇൻ ചെയ്യുന്നതിന് മുമ്പ് സ്ക്രിപ്റ്റ് നിർത്തും.

സ്ക്രിപ്റ്റിന്റെ പ്രധാന ഭാഗം ടോക്കൺ ഹെഡറായി അയച്ച് ടൂളുകൾ അഭ്യർത്ഥിക്കുന്നു:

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

`mode="auto"` ഒരു സെർവറിന് പഴയ കണക്ഷൻ ഹാൻഡ്‌ഷേക്ക് ആവശ്യമുള്ളപ്പോൾ ക്ലയന്റിന് അതിലേക്ക്
മടങ്ങാൻ ഇത് അനുവദിക്കുന്നു. ക്ലയന്റ് യഥാർത്ഥത്തിൽ ചർച്ച ചെയ്ത് തീരുമാനിച്ച പ്രോട്ടോക്കോൾ പതിപ്പ് സ്ക്രിപ്റ്റ് പ്രിന്റ് ചെയ്യുന്നു; അതിനാൽ നിങ്ങളുടെ toolbox ഏത് പതിപ്പാണ് ഉപയോഗിച്ചതെന്ന്
നിങ്ങൾക്ക് കാണാം.

ഉദാഹരണ ഔട്ട്പുട്ട് (വിവരണത്തിനായി മാത്രം; നിങ്ങളുടെ ടൂളുകളുടെ പേരുകളും പതിപ്പും വിവരണങ്ങളും
വ്യത്യസ്തമായിരിക്കും):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

എങ്കിൽ `send_email` ഒരു ഏജന്റ് ഉപയോഗിച്ചിരുന്നെങ്കിൽ, അത് വിളിക്കുന്നതിന് മുമ്പ് ഏജന്റിന്റെ കോഡ്
ഉപയോക്താവിനോട് ചോദിക്കേണ്ടതുണ്ട്.

## മറ്റ് ഭാഷകൾ

Microsoft toolbox സംയോജനങ്ങൾ പരിപാലിക്കുന്നത് **Python, .NET എന്നിവയ്ക്കായി** മാത്രമാണ്; അതിനാൽ ഈ
പാഠത്തിൽ TypeScript, Java, Rust ഉദാഹരണങ്ങളില്ല. മറ്റൊരു ഭാഷയിൽ നിന്ന് toolbox വിളിക്കാൻ,
നേരിട്ടുള്ള MCP Streamable HTTP ക്ലയന്റ് ഉപയോഗിക്കുകയും സ്വന്തമായി
Entra ടോക്കൺ നേടുകയും `https://ai.azure.com/.default`ഹോസ്റ്റ് ചെയ്ത ഏജന്റ്
റൺടൈം കരാർ സ്വയം നടപ്പാക്കുകയും വേണം
([ഹോസ്റ്റ് ചെയ്ത ഏജന്റിനൊപ്പം toolbox ഉപയോഗിക്കുക](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
ഇഷ്ടാനുസൃത സൈൻ-ഇൻ കോഡ് ആവശ്യമില്ലാതെ അത് കാണിക്കാനാകുമ്പോൾ മറ്റ് ഭാഷകൾക്കുള്ള
സാമ്പിളുകൾ ആസൂത്രണം ചെയ്തിട്ടുണ്ട്.

## പ്രശ്നപരിഹാരം

| ലക്ഷണം | എന്താണ് പരിശോധിക്കേണ്ടത് |
| --- | --- |
| HTTP 401 | ടോക്കൺ കാലഹരണപ്പെട്ടിരിക്കാം അല്ലെങ്കിൽ തെറ്റായ സ്കോപ്പ് ഉപയോഗിച്ചിരിക്കാം. ഇതിനായി പുതിയ ടോക്കൺ നേടുക: `https://ai.azure.com/.default`. |
| HTTP 403 | രണ്ട് ആക്സസ് പരിശോധനകളുണ്ട്: toolbox വിളിക്കുന്ന നിങ്ങളുടെ ഐഡന്റിറ്റിയും, ഓരോ ഡൗൺസ്ട്രീം ടൂളിനെയും toolbox വിളിക്കുന്നതും. ആദ്യം പ്രോജക്റ്റ്, പതിപ്പ്, നിങ്ങളുടെ റോൾ എന്നിവ പരിശോധിക്കുക; കാണുക: [Toolbox പ്രാമാണീകരണം](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| ടൂളുകളൊന്നുമില്ല, അല്ലെങ്കിൽ പ്രതീക്ഷിച്ചതിലും കുറവുണ്ട് | toolbox-ന്റെ പേരും ഡീഫോൾട്ട് പതിപ്പിൽ ടൂളുകൾ ഉണ്ടെന്നും шалгах. MCP, A2A, OpenAPI ടൂളുകൾക്കായി, тэдгээрийн холболтууд болон зөвшөөрлүүдийг шалга. Суурилагдсан хэрэгслүүдийг бэлтгэж байгаа байж магадгүй; хэдэн секунд хүлээгээд дахин оролдоно уу. |
| ഒരു പുതിയ പതിപ്പിന്റെ ടൂളുകൾ ദൃശ്യമാകുന്നില്ല | കൺസ്യൂമർ എൻഡ്‌പോയിന്റ് സ്ഥിരസ്ഥിതി പതിപ്പ് മാത്രമാണ് നൽകുന്നത്. [പതിപ്പ് പ്രമോട്ട് ചെയ്യുക](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), അല്ലെങ്കിൽ ഡെവലപ്പർ എൻഡ്‌പോയിന്റ് ഉപയോഗിച്ച് അത് പരീക്ഷിക്കുക. |
| മറ്റെന്തെങ്കിലും | പിന്തുടരുക [പ്രശ്നപരിഹാരം നടത്തുക](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) കൂടാതെ [കണ്ടെത്തൽ പരാജയങ്ങൾ നിർണയിക്കുക](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). പിന്തുണാ അഭ്യർത്ഥനകളിൽ ഒരിക്കലും ടോക്കണുകൾ ഉൾപ്പെടുത്തരുത്. |

## നിങ്ങൾക്കുള്ള അറിവ് പരിശോധിക്കുക

1. നിയന്ത്രിത MCP എൻഡ്‌പോയിന്റ് ഏതാണ്: Foundry Toolkit ആണോ Foundry Toolbox ആണോ?
   *Foundry Toolbox. Foundry Toolkit എന്നത് VS Code എക്സ്റ്റൻഷനാണ്.*
2. ഒരു ടൂളിന് `require_approval=always`എന്ന് അടയാളപ്പെടുത്തിയിരിക്കുന്നു. ടൂൾബോക്സ് ഒരു
   `tools/call` ആരും അംഗീകരിക്കാത്ത ടൂൾ നിരസിക്കുമോ? *ഇല്ല. നിങ്ങളുടെ ഏജന്റിന്റെ കോഡ് ഉപയോക്താവിനോട് ചോദിക്കേണ്ടത്
   ആദ്യം ആണ്.*
3. ഏജന്റുകളിൽ കൺസ്യൂമർ എൻഡ്‌പോയിന്റ് ഉപയോഗിക്കുന്നത് എന്തിനാണ്? *ഇത് എല്ലായ്പ്പോഴും സ്ഥിരസ്ഥിതി
   പതിപ്പ് നൽകുന്നു, അതിനാൽ ഏജന്റിന്റെ കോഡ് മാറ്റാതെ പുതിയ പതിപ്പ് പ്രമോട്ട് ചെയ്യാം.*

## സംഗ്രഹവും അടുത്ത ഘട്ടവും

ഒരു Foundry Toolbox, Microsoft Entra ID ഉപയോഗിച്ച് സൈൻ ഇൻ ചെയ്ത നിലയിൽ, പലതരം ടൂളുകളെ ഒരു MCP എൻഡ്‌പോയിന്റിന് പിന്നിൽ ലഭ്യമാക്കുന്നു.
Inspector, Python എന്നിവ ഉപയോഗിച്ച് അതിലെ ടൂളുകൾ പ്രവർത്തിപ്പിക്കാതെ തന്നെ നിങ്ങൾ പട്ടികപ്പെടുത്തി
അവയിലൊന്നും പ്രവർത്തിപ്പിക്കാതെ. വൃത്തിയാക്കാൻ [മറക്കരുത്](#clean-up-when-you-finish),
തുടർന്ന് മടങ്ങുക [പഠനപാതയിലേക്ക്.](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->