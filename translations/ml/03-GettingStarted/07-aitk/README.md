# Visual Studio Code-നുള്ള Microsoft Foundry Toolkit ഉപയോഗിച്ച് ഒരു സെർവർ ഉപയോഗിക്കൽ

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**നില:** തുടക്കക്കാർ; ഐച്ഛികം. **ആസൂത്രിത സമയം:** 45–90 മിനിറ്റ്,
സജ്ജീകരണ സമയം ഒഴികെ. **മുൻവ്യവസ്ഥ:** [നിങ്ങളുടെ ആദ്യ സെർവർ](../01-first-server/README.md).

**ഐച്ഛിക പാത:** ആദ്യം [നിങ്ങളുടെ ആദ്യ സെർവർ](../01-first-server/README.md);
തുടർന്ന് [പഠനപാതയിലേക്ക് മടങ്ങുക](../README.md#your-learning-path).

ഒരു AI ഏജന്റ് നിർമ്മിക്കുമ്പോൾ, ബുദ്ധിപരമായ മറുപടികൾ സൃഷ്ടിക്കുന്നതിൽ മാത്രം കാര്യമില്ല; ഏജന്റിന് പ്രവർത്തനങ്ങൾ ചെയ്യാനുള്ള കഴിവ് നൽകുന്നതും പ്രധാനമാണ്. അവിടെയാണ് Model Context Protocol (MCP) പ്രയോജനപ്പെടുന്നത്. ബാഹ്യ ഉപകരണങ്ങളും സേവനങ്ങളും സ്ഥിരതയുള്ള രീതിയിൽ ഉപയോഗിക്കാൻ MCP ഏജന്റുകളെ എളുപ്പത്തിൽ പ്രാപ്തരാക്കുന്നു. നിങ്ങളുടെ ഏജന്റിന് *യഥാർത്ഥത്തിൽ* ഉപയോഗിക്കാനാകുന്ന ഒരു ടൂൾബോക്സിലേക്ക് അതിനെ ബന്ധിപ്പിക്കുന്നതുപോലെ കരുതുക.
ഇത് ഒരു ഉപമ മാത്രമാണ്; Microsoft Foundry Toolbox ഉൽപ്പന്നമല്ല. കാണുക:
[Toolkit-ഉം Toolbox-ഉം bridge-ഉം തമ്മിലുള്ള വ്യത്യാസം](#toolkit-vs-toolbox-vs-bridge).

നിങ്ങൾ ഒരു ഏജന്റിനെ calculator MCP server-ലേക്ക് ബന്ധിപ്പിക്കുന്നുവെന്ന് കരുതുക. അപ്പോൾ “47-നെ 89 കൊണ്ട് ഗുണിച്ചാൽ എത്ര?” എന്നതുപോലുള്ള ഒരു prompt ലഭിച്ചാൽ മാത്രം നിങ്ങളുടെ ഏജന്റിന് ഗണിതപ്രവർത്തനങ്ങൾ ചെയ്യാനാകും—ലോജിക് ഹാർഡ്‌കോഡ് ചെയ്യുകയോ കസ്റ്റം API-കൾ നിർമ്മിക്കുകയോ വേണ്ട.

## അവലോകനം

ഒരു calculator MCP server-നെ ഏജന്റുമായി എങ്ങനെ ബന്ധിപ്പിക്കാമെന്ന് ഈ പാഠം വിശദീകരിക്കുന്നു; ഇതിനായി
[Visual Studio Code-നുള്ള Microsoft Foundry Toolkit](https://aka.ms/AIToolkit),
ഉപയോഗിച്ച് സ്വാഭാവിക ഭാഷയിലൂടെ ഗണിതപ്രവർത്തനങ്ങൾ നടത്താൻ നിങ്ങളുടെ ഏജന്റിനെ പ്രാപ്തമാക്കുന്നു.

പ്രാദേശികമായും ക്ലൗഡിൽ ഹോസ്റ്റ് ചെയ്തതുമായ മോഡലുകൾ ഉപയോഗിച്ച് ജനറേറ്റീവ്
AI ആപ്ലിക്കേഷനുകൾ വികസിപ്പിക്കുന്നതും പരീക്ഷിക്കുന്നതും Microsoft Foundry Toolkit എളുപ്പമാക്കുന്നു.

*കുറിപ്പ്*: Toolkit നിലവിൽ Python, TypeScript MCP ടെംപ്ലേറ്റുകളെ പിന്തുണയ്ക്കുന്നു.

## Toolkit-ഉം Toolbox-ഉം bridge-ഉം തമ്മിലുള്ള വ്യത്യാസം

സമാനമായ മൂന്ന് പേരുകൾക്ക് വ്യത്യസ്ത അർത്ഥങ്ങളാണുള്ളത്
([പദാവലി](../../00-Introduction/glossary.md#foundry-toolkit)).

| പേര് | എന്താണ് | എപ്പോൾ ഉപയോഗിക്കാം | കൂടുതൽ അറിയുക |
| --- | --- | --- | --- |
| **Foundry Toolkit** | ഈ പാഠത്തിൽ ഉപയോഗിക്കുന്ന VS Code വിപുലീകരണം | നിങ്ങളുടെ എഡിറ്ററിൽ ഏജന്റുകളും MCP സെർവറുകളും വികസിപ്പിക്കുന്നു | [Toolkit അവലോകനം](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | MCP സെർവറുകൾ, OpenAPI, A2A, വെബ് തിരയൽ എന്നിവയുൾപ്പെടെ നിരവധി ഉപകരണങ്ങൾക്കായി Foundry പ്രോജക്റ്റിലെ നിയന്ത്രിത MCP endpoint | നിരവധി ഏജന്റുകൾക്ക് ഒരൊറ്റ നിയന്ത്രിത endpoint ആവശ്യമാണ്; Azure വേണം (പണമടച്ചുള്ള ഉറവിടങ്ങൾ) | [Toolbox അവലോകനം](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | ഒരു കോഴ്‌സ് മാതൃക: നിങ്ങളുടെ ഹോസ്റ്റ് കോഡ്, Foundry ഏജന്റിന് function tools ആയി MCP ടൂളുകൾ നൽകുന്നു | ഓരോ കോൾ അംഗീകരിക്കുകയും പ്രവർത്തിപ്പിക്കുകയും ചെയ്യുന്നത് നിങ്ങളുടെ കോഡായിരിക്കണം | [പാഠം 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) ഒപ്പം [function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolbox-നായി തുടക്ക കോഡ് സൃഷ്ടിക്കാൻ Toolkit-ന് കഴിയും. Toolbox ടൂൾ
`require_approval=always` തടയുന്നില്ല `tools/call`എന്നതിനാൽ, നിങ്ങളുടെ ഏജന്റിന്റെ കോഡ്
[ആദ്യം ഉപയോക്താവിനോട് ചോദിക്കണം](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **പ്രോട്ടോക്കോൾ കുറിപ്പ്:** MCP 2026-07-28-നോടുള്ള Toolbox പൊരുത്തം
> പരീക്ഷിച്ചിട്ടില്ല; ഈ കോഴ്‌സ് പൊരുത്തത്തെക്കുറിച്ച് അവകാശവാദമൊന്നും ഉന്നയിക്കുന്നില്ല. ഇതിൽ പിന്തുടരുക
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## പഠന ലക്ഷ്യങ്ങൾ

ഈ പാഠത്തിന്റെ അവസാനം, നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:

- Microsoft Foundry Toolkit ഉപയോഗിച്ച് ഒരു MCP സെർവർ ഉപയോഗിക്കുക.
- MCP സെർവർ നൽകുന്ന ടൂളുകൾ കണ്ടെത്താനും ഉപയോഗിക്കാനും ഏജന്റ് കോൺഫിഗറേഷൻ ക്രമീകരിക്കുക.
- സ്വാഭാവിക ഭാഷയിലൂടെ MCP ടൂളുകൾ ഉപയോഗിക്കുക.

## സമീപനം

ഉയർന്ന തലത്തിൽ ഇതിനെ സമീപിക്കേണ്ട വിധം ഇതാണ്:

- ഒരു ഏജന്റ് സൃഷ്ടിച്ച് അതിന്റെ system prompt നിർവചിക്കുക.
- calculator ടൂളുകളുള്ള ഒരു MCP സെർവർ സൃഷ്ടിക്കുക.
- Agent Builder-നെ MCP സെർവറുമായി ബന്ധിപ്പിക്കുക.
- സ്വാഭാവിക ഭാഷയിലൂടെ ഏജന്റിന്റെ ടൂൾ അഭ്യർത്ഥന പരീക്ഷിക്കുക.

ശരി, ഇപ്പോൾ പ്രവാഹം മനസ്സിലായതിനാൽ, MCP വഴി ബാഹ്യ ടൂളുകൾ ഉപയോഗിക്കാൻ ഒരു AI ഏജന്റിനെ ക്രമീകരിച്ച് അതിന്റെ കഴിവുകൾ മെച്ചപ്പെടുത്താം!

## മുൻവ്യവസ്ഥകൾ

- [Visual Studio Code](https://code.visualstudio.com/)
- [Visual Studio Code-നുള്ള Microsoft Foundry Toolkit](https://aka.ms/AIToolkit)
- Python 3.13.17-ഉം മോഡൽ വിന്യസിച്ചിട്ടുള്ള Microsoft Foundry പ്രോജക്റ്റും.
  മോഡൽ അഭ്യർത്ഥനകൾക്ക് നിരക്കുകൾ ഈടാക്കിയേക്കാം.

## പരിശീലനം: ഒരു സെർവർ ഉപയോഗിക്കൽ

ഈ പരിശീലനത്തിൽ, നിങ്ങൾ ടൂളുകളുള്ള ഒരു AI ഏജന്റ് നിർമ്മിക്കുകയും പ്രവർത്തിപ്പിക്കുകയും മെച്ചപ്പെടുത്തുകയും ചെയ്യും; ടൂളുകൾ ലഭിക്കുന്നത്
Visual Studio Code-നുള്ളിലെ ഒരു MCP സെർവറിൽ നിന്നാണ്, Microsoft Foundry Toolkit ഉപയോഗിച്ചുകൊണ്ട്.

### -0- പ്രാരംഭ ഘട്ടം: Microsoft Foundry GPT-5.1 വിന്യസിക്കൽ ചേർക്കുക

ഒരു Microsoft Foundry റിസോഴ്‌സ് സൃഷ്ടിച്ച് വിന്യസിക്കുക **GPT-5.1**, വിന്യസിക്കൽ ചേർക്കുക
ഇതിലേക്ക് **My Models**. വിന്യസിക്കൽ തിരഞ്ഞെടുക്കുമ്പോൾ
[മോഡൽ വിരമിക്കൽ സമയക്രമം](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
പരിശോധിക്കുക.

1. തുറക്കുക **Microsoft Foundry Toolkit** ഇതിൽ നിന്ന് **Activity Bar**.
1. ഇതിലെ **Catalog** വിഭാഗത്തിൽ, തിരഞ്ഞെടുക്കുക **Models** തുറക്കാൻ **Model Catalog**. തിരഞ്ഞെടുക്കുമ്പോൾ **Models** തുറക്കുന്നത് **Model Catalog** പുതിയ എഡിറ്റർ ടാബിലാണ്.
1. നിങ്ങളുടെ Microsoft Foundry പ്രോജക്റ്റുമായി ബന്ധിപ്പിച്ച് നിങ്ങളുടെ **GPT-5.1** വിന്യസിക്കൽ തിരഞ്ഞെടുക്കുക.
1. ക്ലിക്ക് ചെയ്യുക **+ Add** വിന്യസിക്കൽ ചേർക്കാൻ **My Models** പട്ടികയിലേക്ക്.
1. ൽ **Activity Bar**, വിന്യസിക്കൽ പട്ടികയിൽ കാണുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക.

### -1- ഒരു ഏജന്റ് സൃഷ്ടിക്കുക

ഇവിടെയുള്ള **Agent (Prompt) Builder** നിങ്ങളുടെ സ്വന്തം AI-ശക്തിയുള്ള ഏജന്റുകൾ സൃഷ്ടിക്കാനും ഇഷ്ടാനുസൃതമാക്കാനും സഹായിക്കുന്നു. ഈ വിഭാഗത്തിൽ, നിങ്ങൾ ഒരു പുതിയ ഏജന്റ് സൃഷ്ടിച്ച് സംഭാഷണം പ്രവർത്തിപ്പിക്കാൻ ഒരു മോഡൽ നിയോഗിക്കും.

1. തുറക്കുക **Microsoft Foundry Toolkit** ഇതിൽ നിന്ന് **Activity Bar**.
1. ഇതിലെ **Tools** വിഭാഗത്തിൽ, തിരഞ്ഞെടുക്കുക **Agent (Prompt) Builder**. തിരഞ്ഞെടുക്കുമ്പോൾ **Agent (Prompt) Builder** തുറക്കുന്നത് **Agent (Prompt) Builder** പുതിയ എഡിറ്റർ ടാബിലാണ്.
1. ക്ലിക്ക് ചെയ്യുക **+ New Agent** ബട്ടൺ. വിപുലീകരണം **Command Palette**.
1. പേര് നൽകുക **Calculator Agent** അമർത്തുക **Enter**.
1. ൽ **Agent (Prompt) Builder**, നിങ്ങളുടെ **GPT-5.1** Foundry വിന്യസിക്കൽ തിരഞ്ഞെടുക്കുക.

### -2- ഏജന്റിനായി ഒരു system prompt സൃഷ്ടിക്കുക

ഏജന്റിന്റെ അടിസ്ഥാന രൂപം തയ്യാറായതോടെ, അതിന്റെ വ്യക്തിത്വവും ലക്ഷ്യവും നിർവചിക്കാം. ഈ വിഭാഗത്തിൽ, ഏജന്റിന്റെ ഉദ്ദേശിച്ച പെരുമാറ്റം—ഇവിടെ ഒരു calculator ഏജന്റ്—വിവരിക്കാൻ നിങ്ങൾ **Generate system prompt** സവിശേഷത ഉപയോഗിക്കും; തുടർന്ന് മോഡൽ നിങ്ങൾക്കായി system prompt എഴുതും.

1. യിലെ **Prompts** വിഭാഗത്തിൽ, ക്ലിക്ക് ചെയ്യുക **Generate system prompt** ബട്ടൺ. ഏജന്റിനായി AI ഉപയോഗിച്ച് system prompt സൃഷ്ടിക്കുന്ന prompt builder ഈ ബട്ടൺ തുറക്കുന്നു.
1. യിലെ **Generate a prompt** ജാലകത്തിൽ, താഴെ പറയുന്നവ നൽകുക: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. ക്ലിക്ക് ചെയ്യുക **Generate** ബട്ടൺ. system prompt സൃഷ്ടിച്ചുകൊണ്ടിരിക്കുകയാണെന്ന് സ്ഥിരീകരിക്കുന്ന അറിയിപ്പ് താഴെ വലത് മൂലയിൽ പ്രത്യക്ഷപ്പെടും. prompt സൃഷ്ടിക്കൽ പൂർത്തിയായാൽ, prompt **System prompt** ഫീൽഡിൽ പ്രത്യക്ഷപ്പെടും; ഇത് **Agent (Prompt) Builder**.
1. പരിശോധിക്കുക **System prompt** ആവശ്യമെങ്കിൽ തിരുത്തുക.

### -3- ഒരു MCP സെർവർ സൃഷ്ടിക്കുക

ഏജന്റിന്റെ പെരുമാറ്റത്തെയും മറുപടികളെയും നയിക്കുന്ന system prompt നിർവചിച്ചുകഴിഞ്ഞു—ഇപ്പോൾ പ്രായോഗിക കഴിവുകൾ നൽകാം. ഈ വിഭാഗത്തിൽ, കൂട്ടൽ, കുറയ്ക്കൽ, ഗുണനം, ഹരണം എന്നിവ ചെയ്യാനുള്ള ടൂളുകളുള്ള calculator MCP സെർവർ നിങ്ങൾ സൃഷ്ടിക്കും. സ്വാഭാവിക ഭാഷയിലുള്ള prompt-ുകൾക്ക് മറുപടിയായി തത്സമയം ഗണിതപ്രവർത്തനങ്ങൾ നടത്താൻ ഈ സെർവർ ഏജന്റിനെ പ്രാപ്തമാക്കും.

![Visual Studio Code-നുള്ള Microsoft Foundry Toolkit-ലെ Calculator Agent ഇന്റർഫേസിന്റെ താഴത്തെ ഭാഗത്തിന്റെ സ്ക്രീൻഷോട്ട്.](../../../../translated_images/ml/aitk-add-mcp-server.9742cfddfe808353.webp)

MCP സെർവറുകൾ സൃഷ്ടിക്കാനുള്ള ടെംപ്ലേറ്റുകൾ Microsoft Foundry Toolkit-ൽ ഉൾപ്പെടുന്നു. നാം
calculator MCP സെർവറിനായി Python ടെംപ്ലേറ്റ് ഉപയോഗിക്കും.

ഈ പ്രാദേശിക പരിശീലനത്തിനായി സെർവർ loopback-ലേക്ക് മാത്രം ബന്ധിപ്പിച്ചുവയ്ക്കുക. രഹസ്യവിവരങ്ങൾ
prompt-ുകളിൽ അയയ്ക്കുകയോ ക്രെഡൻഷ്യലുകൾ പങ്കിടുകയോ അരുത്; മോഡൽ ദാതാവിന് prompt-ുകൾ ലഭിക്കും.

*കുറിപ്പ്*: Toolkit നിലവിൽ Python, TypeScript MCP ടെംപ്ലേറ്റുകളെ പിന്തുണയ്ക്കുന്നു.

1. ലെ **Tools** വിഭാഗത്തിൽ **Agent (Prompt) Builder**, ക്ലിക്ക് ചെയ്യുക **+ MCP Server** ബട്ടൺ. വിപുലീകരണം **Command Palette**.
1. തിരഞ്ഞെടുക്കുക **+ Add Server**.
1. തിരഞ്ഞെടുക്കുക **Create a New MCP Server**.
1. തിരഞ്ഞെടുക്കുക **python-weather** ടെംപ്ലേറ്റായി.
1. തിരഞ്ഞെടുക്കുക **Default folder** MCP സെർവർ ടെംപ്ലേറ്റ് സംരക്ഷിക്കാൻ.
1. സെർവറിന് താഴെ പറയുന്ന പേര് നൽകുക: **Calculator**
1. ഒരു പുതിയ Visual Studio Code വിൻഡോ തുറക്കും. തിരഞ്ഞെടുക്കുക **Yes, I trust the authors**.
1. ടെർമിനൽ ഉപയോഗിച്ച് (**Terminal** > **New Terminal**)ഒരു virtual environment സൃഷ്ടിക്കുക: `python -m venv .venv`
1. ടെർമിനൽ ഉപയോഗിച്ച് virtual environment സജീവമാക്കുക:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. തുറക്കുക **pyproject.toml** ഇതിലെ `mcp` ഈ പാഠത്തിൽ ഉപയോഗിച്ച 2.x Python SDK-യിലേക്കാണ് dependency പിൻ ചെയ്തിരിക്കുന്നതെന്ന് ഉറപ്പാക്കുക: `"mcp[cli]>=2.3.0,<3"`.
1. ടെർമിനൽ ഉപയോഗിച്ച് dependencies ഇൻസ്റ്റാൾ ചെയ്യുക: `pip install -e .[dev]`
1. ലെ **Explorer** കാഴ്ചയിൽ **Activity Bar**, വിപുലീകരിച്ച് **src** ഡയറക്ടറി തിരഞ്ഞെടുത്ത് **server.py** ഫയൽ എഡിറ്ററിൽ തുറക്കുക.
1. ലെ കോഡ് മാറ്റി പകരം **server.py** ഫയലിൽ താഴെ പറയുന്നവ ചേർത്ത് സംരക്ഷിക്കുക:

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. തുറക്കുക **src/\_\_init\_\_.py**. mcp 2.x-ൽ, `host` ഒപ്പം `port` ഇവ `server.run()` ൽ സജ്ജീകരിക്കുന്നതിനുപകരം അതിലേക്ക് കൈമാറുന്നു `server.settings`. ടെംപ്ലേറ്റിൽ `server.settings.port = port` ഒപ്പം `server.settings.host = "127.0.0.1"`ഉണ്ടെങ്കിൽ, ആ രണ്ട് വരികൾ നീക്കി `server.run(...)` അതേ ശാഖയിലെ കോൾ മാറ്റുക; അങ്ങനെ സെർവർ Streamable HTTP ട്രാൻസ്‌പോർട്ട് (endpoint `/mcp`) ഉപയോഗിക്കും, പഴയ SSE ട്രാൻസ്‌പോർട്ടിന് പകരം:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. തുറക്കുക **.aitk/mcp.json**. സെർവർ എൻട്രിയിൽ `"type": "sse"` ഇതിൽ അവസാനിക്കുന്ന URL ഉപയോഗിച്ചിട്ടുണ്ടെങ്കിൽ `/sse`, Agent Builder Streamable HTTP endpoint-ലേക്ക് ബന്ധിപ്പിക്കുന്നവിധം മാറ്റുക (ടെംപ്ലേറ്റ് സൃഷ്ടിച്ച സെർവർ പേരും പോർട്ടും മാറ്റരുത്):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- calculator MCP സെർവറുപയോഗിച്ച് ഏജന്റ് പ്രവർത്തിപ്പിക്കുക

ഇപ്പോൾ നിങ്ങളുടെ ഏജന്റിന് ടൂളുകളുണ്ട്; അവ ഉപയോഗിക്കാം! ഈ വിഭാഗത്തിൽ, calculator MCP സെർവറിൽ നിന്നുള്ള ഉചിതമായ ടൂൾ ഏജന്റ് ഉപയോഗിക്കുന്നുണ്ടോയെന്ന് പരിശോധിച്ച് ഉറപ്പാക്കാൻ ഏജന്റിന് prompt-ുകൾ നൽകും.

![Microsoft Foundry Toolkit-ൽ MCP calculator ടൂളുകൾ ഉപയോഗിക്കുന്ന Calculator Agent-ന്റെ സ്ക്രീൻഷോട്ട്.](../../../../translated_images/ml/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

calculator MCP സെർവർ നിങ്ങളുടെ പ്രാദേശിക കമ്പ്യൂട്ടറിൽ പ്രവർത്തിപ്പിക്കും. ഈ **Agent
Builder** അതുമായി ബന്ധിപ്പിക്കുന്ന MCP ക്ലയന്റിനെ ഹോസ്റ്റ് ചെയ്യുന്നു.

1. അമർത്തുക `F5` MCP സെർവറിന്റെ ഡീബഗ്ഗിംഗ് ആരംഭിക്കാൻ. തുടർന്ന് **Agent (Prompt) Builder** പുതിയ എഡിറ്റർ ടാബിൽ തുറക്കും. ടെർമിനലിൽ സെർവറിന്റെ നില കാണാം.
1. ലെ **User prompt** ഫീൽഡിൽ **Agent (Prompt) Builder**, താഴെ പറയുന്ന prompt നൽകുക: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. ക്ലിക്ക് ചെയ്യുക **Run** ഏജന്റിന്റെ മറുപടി സൃഷ്ടിക്കാൻ ബട്ടൺ.
1. ഏജന്റിന്റെ ഔട്ട്പുട്ട് പരിശോധിക്കുക. ശരിയായ ഗണിതഫലം **$55**.
1. ആണ്. ടൂൾ-കോൾ വിശദാംശങ്ങൾ പരിശോധിക്കുക. മോഡൽ വ്യത്യസ്ത ടൂളുകൾ തിരഞ്ഞെടുക്കുകയോ മറുപടി നൽകുകയോ ചെയ്യാം
   ടൂൾ ഉപയോഗിക്കാതെ. ടൂൾ ഉപയോഗിച്ചുള്ള ഒരു പ്രവർത്തനം ഇങ്ങനെ നടന്നേക്കാം:
    - ഏജന്റ് തിരഞ്ഞെടുക്കുന്നത് **multiply** ഒപ്പം **subtract** ടൂളുകളാണ്.
    - അതാത് `a` ഒപ്പം `b` മൂല്യങ്ങൾ **multiply** ടൂളിന് നൽകുന്നു.
    - അതാത് `a` ഒപ്പം `b` മൂല്യങ്ങൾ **subtract** ടൂളിന് നൽകുന്നു.
    - ഓരോ ടൂളിന്റെയും മറുപടി അതത് **Tool Response**.
    - മോഡലിന്റെ അന്തിമ ഔട്ട്പുട്ട് അന്തിമ **Model Response**.
1. ഏജന്റിനെ കൂടുതൽ പരീക്ഷിക്കാൻ അധിക prompt-ുകൾ സമർപ്പിക്കുക. നിലവിലുള്ള prompt മാറ്റാൻ **User prompt** ഫീൽഡിൽ ക്ലിക്ക് ചെയ്ത് നിലവിലുള്ള prompt മാറ്റി പുതിയതെഴുതുക.
1. ഏജന്റിന്റെ പരിശോധന പൂർത്തിയായാൽ, **terminal** ൽ **CTRL/CMD+C** നൽകി സെർവർ നിർത്താം.

## ട്രബിൾഷൂട്ടിംഗ്

dependency ഇൻസ്റ്റാളേഷൻ പരാജയപ്പെട്ടാൽ, Python പതിപ്പും ടെർമിനൽ
ഔട്ട്പുട്ടും പരിശോധിക്കുക; തുടർന്ന് virtual environment സജീവമാക്കിയശേഷം വീണ്ടും ശ്രമിക്കുക. ഏജന്റിന്
ബന്ധിപ്പിക്കാനാകുന്നില്ലെങ്കിൽ, സൃഷ്ടിച്ച പോർട്ടും സെർവറിന്റെ ടെർമിനൽ ഔട്ട്പുട്ടും പരിശോധിക്കുക.

## അസൈൻമെന്റ്

നിങ്ങളുടെ **server.py** ഫയലിലേക്ക് ഒരു അധിക ടൂൾ എൻട്രി ചേർക്കാൻ ശ്രമിക്കുക (ഉദാ: ഒരു സംഖ്യയുടെ വർഗമൂലം നൽകുക). പുതിയ ടൂൾ (അല്ലെങ്കിൽ നിലവിലുള്ള ടൂളുകൾ)ഉപയോഗിക്കാൻ ഏജന്റിന് ആവശ്യമായ അധിക prompt-ുകൾ സമർപ്പിക്കുക. പുതുതായി ചേർത്ത ടൂളുകൾ ലോഡ് ചെയ്യാൻ സെർവർ വീണ്ടും ആരംഭിക്കുക.

## പരിഹാരം

[പരിഹാരം](./solution/README.md)

## പ്രധാന കാര്യങ്ങൾ

ഈ അധ്യായത്തിലെ പ്രധാന കാര്യങ്ങൾ ഇവയാണ്:

- Microsoft Foundry Toolkit-ന് MCP സെർവറുകളും അവയിലെ ടൂളുകളും ഉപയോഗിക്കാനാകും.
- പുതിയ ടൂളുകൾ MCP സെർവറുകളിലേക്ക് ചേർത്ത്, മാറുന്ന ആവശ്യങ്ങൾക്കനുസരിച്ച് ഏജന്റിന്റെ കഴിവുകൾ വിപുലീകരിക്കാം.
- കസ്റ്റം ടൂളുകൾ സൃഷ്ടിക്കാൻ Microsoft Foundry Toolkit-ൽ MCP സെർവർ ടെംപ്ലേറ്റുകൾ ഉൾപ്പെടുന്നു.

## നിങ്ങളുടെ അറിവ് പരിശോധിക്കുക

പ്രവർത്തിച്ചുകൊണ്ടിരിക്കുന്ന സെർവറിലേക്ക് ഒരു ടൂൾ ചേർത്താൽ, എന്താണ് ചെയ്യേണ്ടത്?
സെർവർ പുനരാരംഭിക്കുക; തുടർന്ന് ഹോസ്റ്റ് പുതിയ ടൂൾ കണ്ടെത്തുകയും ഉപയോഗിക്കുകയും ചെയ്യുന്നുണ്ടെന്ന് പരിശോധിക്കുക.

## കൂടുതൽ വിഭവങ്ങൾ

- [Microsoft Foundry Toolkit ഡോക്യുമെന്റേഷൻ](https://aka.ms/AIToolkit/doc)

## അടുത്തത്

മടങ്ങുക [പഠനപാതയിലേക്ക്](../README.md#your-learning-path) തുടരാൻ
പ്രധാന പാഠങ്ങളും സുരക്ഷാ ഘട്ടവും.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->