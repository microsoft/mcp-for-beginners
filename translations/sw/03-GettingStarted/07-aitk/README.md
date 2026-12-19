# Kutumia seva yenye Microsoft Foundry Toolkit kwa Visual Studio Code

Somo hili linahusu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Mwanzo; hiari. **Makadirio ya muda:** dakika 45–90, bila kujumuisha
usanidi. **Sharti la awali:** [Seva yako ya kwanza](../01-first-server/README.md).

**Njia ya hiari:** Kutoka kwa [seva yako ya kwanza](../01-first-server/README.md);
kisha rudi kwenye [njia ya kujifunza](../README.md#your-learning-path).

Unapounda wakala wa AI, si suala la kuzalisha majibu mahiri tu; pia ni kuhusu kumpa wakala wako uwezo wa kuchukua hatua. Hapo ndipo Model Context Protocol (MCP) inapohusika. MCP hurahisisha mawakala kufikia zana na huduma za nje kwa njia thabiti. Fikiria kama kuunganisha wakala wako kwenye kisanduku cha zana ambacho anaweza *kwa kweli* kutumia.
Huo ni mfano tu, si bidhaa ya Microsoft Foundry Toolbox; tazama
[Toolkit dhidi ya Toolbox dhidi ya daraja](#toolkit-vs-toolbox-vs-bridge).

Tuseme umeunganisha wakala kwenye seva yako ya kikokotoo ya MCP. Ghafla, wakala wako anaweza kufanya hesabu kwa kupokea tu kidokezo kama “47 mara 89 ni ngapi?”—hakuna haja ya kuweka mantiki moja kwa moja kwenye msimbo au kujenga API maalum.

## Muhtasari

Somo hili linaeleza jinsi ya kuunganisha seva ya kikokotoo ya MCP kwenye wakala kwa kutumia
[Microsoft Foundry Toolkit kwa Visual Studio Code](https://aka.ms/AIToolkit),
ili kumwezesha wakala wako kufanya hesabu kupitia lugha ya kawaida.

Microsoft Foundry Toolkit hurahisisha uundaji na majaribio ya programu za uzalishaji za
AI zenye modeli zinazoendeshwa ndani ya kompyuta na kwenye wingu.

*Dokezo*: Kwa sasa, Toolkit inatumia violezo vya MCP vya Python na TypeScript.

## Toolkit dhidi ya Toolbox dhidi ya daraja

Majina matatu yanayofanana yanamaanisha vitu tofauti
([kamusi ya istilahi](../../00-Introduction/glossary.md#foundry-toolkit)).

| Jina | Ni nini | Itumie lini | Pata maelezo zaidi |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Kiendelezi cha VS Code kinachotumika katika somo hili | Unatengeneza mawakala na seva za MCP kwenye kihariri chako | [Muhtasari wa Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Mwisho wa MCP unaosimamiwa katika mradi wa Foundry kwa zana nyingi: seva za MCP, OpenAPI, A2A, utafutaji wa wavuti na mengineyo | Mawakala kadhaa wanahitaji mwisho mmoja unaosimamiwa; Azure inahitajika (rasilimali zinazolipiwa) | [Muhtasari wa Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **Daraja la MCP** | Muundo wa kozi: msimbo wa mwenyeji wako hutoa zana za MCP kwa wakala wa Foundry kama zana za utendaji | Unataka msimbo wako uidhinishe na kutekeleza kila mwito | [Somo la 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) na [miito ya utendaji](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit inaweza kuunda msimbo wa kuanzia wa toolbox. Zana ya Toolbox iliyowekwa alama ya
`require_approval=always` haizuii `tools/call`, kwa hivyo msimbo wa wakala wako lazima
[umuulize mtumiaji kwanza](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Dokezo kuhusu itifaki:** Ulinganifu wa Toolbox na MCP 2026-07-28 haujafanyiwa
> majaribio; kozi hii haitoi dai lolote kuhusu ulinganifu. Fuatilia suala hilo katika
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Malengo ya Kujifunza

Mwisho wa somo hili, utaweza:

- Kutumia seva ya MCP kwa Microsoft Foundry Toolkit.
- Kusanidi usanidi wa wakala ili uweze kugundua na kutumia zana zinazotolewa na seva ya MCP.
- Kutumia zana za MCP kupitia lugha ya kawaida.

## Mbinu

Hivi ndivyo tunavyopaswa kushughulikia hili kwa mtazamo wa juu:

- Unda wakala na ufafanue kidokezo chake cha mfumo.
- Unda seva ya MCP yenye zana za kikokotoo.
- Unganisha Agent Builder na seva ya MCP.
- Jaribu mwito wa zana wa wakala kupitia lugha ya kawaida.

Sawa, sasa kwa kuwa tunaelewa mtiririko, tusanidi wakala wa AI atumie zana za nje kupitia MCP ili kuboresha uwezo wake!

## Mahitaji ya awali

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit kwa Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 na mradi wa Microsoft Foundry wenye uwekaji wa modeli.
  Maombi ya modeli yanaweza kutozwa ada.

## Zoezi: Kutumia seva

Katika zoezi hili, utaunda, utaendesha na kuboresha wakala wa AI wenye zana kutoka
kwenye seva ya MCP ndani ya Visual Studio Code kwa kutumia Microsoft Foundry Toolkit.

### -0- Hatua ya awali, ongeza uwekaji wa Microsoft Foundry GPT-5.1

Unda rasilimali ya Microsoft Foundry, weka **GPT-5.1**, kisha ongeza uwekaji huo
kwenye **My Models**. Kagua
[ratiba ya kuondoa modeli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
unapochagua uwekaji.

1. Fungua **Microsoft Foundry Toolkit** kutoka kwenye **Upau wa Shughuli**.
1. Katika sehemu ya **Katalogi** chagua **Modeli** ili kufungua **Katalogi ya Modeli**. Kuchagua **Modeli** hufungua **Katalogi ya Modeli** katika kichupo kipya cha kihariri.
1. Unganisha mradi wako wa Microsoft Foundry na uchague uwekaji wako wa **GPT-5.1** .
1. Bofya **+ Ongeza** ili kuongeza uwekaji kwenye orodha yako ya **My Models** .
1. Katika **Upau wa Shughuli**, thibitisha kuwa uwekaji unaonekana kwenye orodha.

### -1- Unda wakala

Agent **Wakala (Kidokezo) Builder** hukuwezesha kuunda na kubinafsisha mawakala wako mwenyewe wanaotumia AI. Katika sehemu hii, utaunda wakala mpya na kumteua modeli itakayoendesha mazungumzo.

1. Fungua **Microsoft Foundry Toolkit** kutoka kwenye **Upau wa Shughuli**.
1. Katika sehemu ya **Zana** chagua **Agent (Prompt) Builder**. Kuchagua **Agent (Prompt) Builder** hufungua **Agent (Prompt) Builder** katika kichupo kipya cha kihariri.
1. Bofya kitufe cha **+ New Agent** . Kiendelezi kitaanzisha mchawi wa usanidi kupitia **Paleti ya Amri**.
1. Weka jina **Calculator Agent** kisha ubonyeze **Enter**.
1. Katika **Agent (Prompt) Builder**, chagua uwekaji wako wa Foundry wa **GPT-5.1** .

### -2- Unda kidokezo cha mfumo cha wakala

Baada ya kuunda muundo wa wakala, ni wakati wa kufafanua hulka na madhumuni yake. Katika sehemu hii, utatumia kipengele cha **Generate system prompt** kueleza tabia inayokusudiwa ya wakala—katika hali hii, wakala wa kikokotoo—kisha uifanye modeli ikuandikie kidokezo cha mfumo.

1. Katika sehemu ya **Prompts** bofya kitufe cha **Generate system prompt** . Kitufe hiki hufungua prompt builder inayotumia AI kutengeneza kidokezo cha mfumo cha wakala.
1. Katika dirisha la **Generate a prompt** weka yafuatayo: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Bofya kitufe cha **Generate** . Arifa itaonekana kwenye kona ya chini kulia ikithibitisha kuwa kidokezo cha mfumo kinatengenezwa. Baada ya utengenezaji wa kidokezo kukamilika, kidokezo kitaonekana kwenye sehemu ya **System prompt** ya **Agent (Prompt) Builder**.
1. Kagua **System prompt** na ukibadilishe ikihitajika.

### -3- Unda seva ya MCP

Sasa kwa kuwa umefafanua kidokezo cha mfumo cha wakala wako—kinachoongoza tabia na majibu yake—ni wakati wa kumpa wakala uwezo wa vitendo. Katika sehemu hii, utaunda seva ya kikokotoo ya MCP yenye zana za kufanya hesabu za kuongeza, kutoa, kuzidisha na kugawanya. Seva hii itamwezesha wakala wako kufanya hesabu za papo hapo akijibu vidokezo vya lugha ya kawaida.

![Picha ya skrini ya sehemu ya chini ya kiolesura cha Calculator Agent katika Microsoft Foundry Toolkit kwa Visual Studio Code.](../../../../translated_images/sw/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit ina violezo vya kuunda seva za MCP. Tutatumia
kiolezo cha Python kwa seva ya kikokotoo ya MCP.

Iache seva ikiwa imefungwa kwenye loopback kwa zoezi hili la ndani. Usitume data nyeti
kwenye vidokezo wala kushiriki vitambulisho; mtoa huduma wa modeli hupokea vidokezo.

*Dokezo*: Kwa sasa, Toolkit inatumia violezo vya MCP vya Python na TypeScript.

1. Katika sehemu ya **Zana** ya **Agent (Prompt) Builder**, bofya kitufe cha **+ MCP Server** . Kiendelezi kitaanzisha mchawi wa usanidi kupitia **Paleti ya Amri**.
1. Chagua **+ Add Server**.
1. Chagua **Create a New MCP Server**.
1. Chagua **python-weather** kama kiolezo.
1. Chagua **Default folder** ili kuhifadhi kiolezo cha seva ya MCP.
1. Weka jina lifuatalo la seva: **Calculator**
1. Dirisha jipya la Visual Studio Code litafunguka. Chagua **Yes, I trust the authors**.
1. Kwa kutumia terminali (**Terminal** > **New Terminal**), unda mazingira pepe: `python -m venv .venv`
1. Kwa kutumia terminali, washa mazingira pepe:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Fungua **pyproject.toml** na uhakikishe kuwa `mcp` utegemezi umebainishwa kuwa SDK ya Python ya toleo la 2.x inayotumika katika somo hili: `"mcp[cli]>=2.3.0,<3"`.
1. Kwa kutumia terminali, sakinisha vitegemezi: `pip install -e .[dev]`
1. Katika mwonekano wa **Explorer** wa **Upau wa Shughuli**, panua saraka ya **src** kisha uchague **server.py** ili kufungua faili kwenye kihariri.
1. Badilisha msimbo katika faili ya **server.py** kwa yafuatayo kisha uhifadhi:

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

1. Fungua **src/\_\_init\_\_.py**. Katika mcp 2.x, `host` na `port` hupitishwa kwa `server.run()` badala ya kuwekwa kwenye `server.settings`. Ikiwa kiolezo kina `server.settings.port = port` na `server.settings.host = "127.0.0.1"`, ondoa mistari hiyo miwili na ubadilishe mwito wa `server.run(...)` katika tawi hilo hilo ili seva itumie usafirishaji wa Streamable HTTP (mwisho `/mcp`) badala ya usafirishaji wa SSE uliopitwa na wakati:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Fungua **.aitk/mcp.json**. Ikiwa ingizo la seva linatumia `"type": "sse"` lenye URL inayoishia kwa `/sse`, libadilishe ili Agent Builder iunganishwe kwenye mwisho wa Streamable HTTP (hifadhi jina la seva na mlango vilivyotengenezwa na kiolezo):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Endesha wakala pamoja na seva ya kikokotoo ya MCP

Sasa kwa kuwa wakala wako ana zana, ni wakati wa kuzitumia! Katika sehemu hii, utatuma vidokezo kwa wakala ili kujaribu na kuthibitisha kama anatumia zana inayofaa kutoka kwenye seva ya kikokotoo ya MCP.

![Picha ya skrini ya Calculator Agent akiita zana za kikokotoo za MCP katika Microsoft Foundry Toolkit.](../../../../translated_images/sw/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Utaendesha seva ya kikokotoo ya MCP kwenye kompyuta yako ya ndani. Agent **Wakala
Builder** huendesha mteja wa MCP unaounganishwa nayo.

1. Bonyeza `F5` ili kuanza kutatua hitilafu za seva ya MCP. Agent **Wakala (Kidokezo) Builder** itafunguka katika kichupo kipya cha kihariri. Hali ya seva inaonekana kwenye terminali.
1. Katika sehemu ya **User prompt** ya **Agent (Prompt) Builder**, weka kidokezo kifuatacho: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Bofya kitufe cha **Run** ili kuzalisha jibu la wakala.
1. Kagua matokeo ya wakala. Jibu sahihi la hesabu ni **$55**.
1. Kagua maelezo ya mwito wa zana. Huenda modeli ikachagua zana tofauti au ikajibu
   bila kutumia zana yoyote. Uendeshaji unaotumia zana unaweza kufuata hatua hizi:
    - Wakala anachagua zana za **kuzidisha** na **kutoa** .
    - Thamani husika za `a` na `b` zinawekwa kwa zana ya **kuzidisha** .
    - Thamani husika za `a` na `b` zinawekwa kwa zana ya **kutoa** .
    - Jibu kutoka kwa kila zana huwasilishwa katika **Tool Response**.
    - Matokeo ya mwisho kutoka kwa modeli huwasilishwa katika **Model Response**.
1. Tuma vidokezo vingine ili kuendelea kujaribu wakala. Unaweza kurekebisha kidokezo kilichopo katika sehemu ya **User prompt** kwa kubofya sehemu hiyo na kubadilisha kidokezo kilichopo.
1. Ukimaliza kumjaribu wakala, unaweza kusimamisha seva kupitia **terminali** kwa kuandika **CTRL/CMD+C** ili kuondoka.

## Utatuzi wa matatizo

Usakinishaji wa vitegemezi ukishindwa, angalia toleo la Python na matokeo ya
terminali, kisha ujaribu tena baada ya kuwasha mazingira pepe. Ikiwa wakala
hawezi kuunganisha, angalia mlango uliotengenezwa na matokeo ya terminali ya seva.

## Kazi

Jaribu kuongeza ingizo jingine la zana kwenye faili yako ya **server.py** kwa mfano, kurudisha mzizi wa mraba wa nambari (. Tuma vidokezo vingine ambavyo vitahitaji wakala kutumia zana yako mpya)au zana zilizopo (. Hakikisha umeanzisha upya seva ili kupakia zana zilizoongezwa.)Suluhisho

## Suluhisho

[Mambo Muhimu ya Kukumbuka](./solution/README.md)

## Mambo muhimu ya sura hii ni kama yafuatayo:

Microsoft Foundry Toolkit inaweza kutumia seva za MCP na zana zake.

- Unaweza kuongeza zana mpya kwenye seva za MCP, na kupanua uwezo wa wakala ili kukidhi mahitaji yanayobadilika.
- Microsoft Foundry Toolkit ina violezo vya seva za MCP vya kuunda zana maalum.
- Jipime

## Baada ya kuongeza zana kwenye seva inayoendeshwa, unapaswa kufanya nini? Anzisha upya

seva, kisha uhakikishe kuwa mwenyeji anagundua na kutumia zana mpya.
Nyenzo za Ziada

## Nyaraka za Microsoft Foundry Toolkit

- [Hatua Inayofuata](https://aka.ms/AIToolkit/doc)

## Rudi kwenye

njia ya kujifunza [ili kuendelea na](../README.md#your-learning-path) .
masomo ya msingi na hatua ya usalama.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->