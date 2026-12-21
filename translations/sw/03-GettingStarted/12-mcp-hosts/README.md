# Kusanidi Programu Maarufu za Mwenyeji wa MCP

Somo hili linahusu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Mwanzo; si lazima. **Makadirio ya muda:** dakika 45–90, bila kujumuisha
usanidi. **Sharti la awali:** [Seva yako ya kwanza](../01-first-server/README.md).

**Njia ya hiari:** Kutoka kwenye [seva yako ya kwanza](../01-first-server/README.md);
kisha rudi kwenye [njia ya kujifunza](../README.md#your-learning-path).

> [!NOTE]
> Mifano ya HTTP katika mwongozo huu hutumia usafirishaji wa **Streamable HTTP** unaotolewa kwenye
> mwisho wa seva wa `/mcp` endpoint (kwa mfano `http://localhost:8080/mcp`). Usafirishaji wa
> HTTP+SSE wa zamani (`/sse` endpoint) ulitangazwa kuwa umepitwa na wakati katika vipimo vya MCP
> `2025-03-26`; uutumie tu kwa seva za zamani ambazo bado hazijahamia.
> Mifano hii `localhost` ni ya ndani pekee. Seva za mbali zinahitaji HTTPS na
> uthibitishaji na uidhinishaji unaofaa.

Mwongozo huu unaeleza jinsi ya kusanidi na kutumia seva za MCP katika programu maarufu za mwenyeji wa AI
. Kila programu mwenyeji ina mbinu yake ya usanidi. Angalia
hati zake ili kuona ikiwa zinaunga mkono toleo la itifaki na vipengele vya seva.

## Utachojifunza

Tambua programu mwenyeji na wateja wake wa MCP, chagua muunganisho wa ndani au wa HTTP, na
kagua ruhusa zinazohitajika na seva kabla ya kuiunganisha.

## Programu Mwenyeji ya MCP ni Nini?

Programu **mwenyeji ya MCP** ni programu ya AI inayounda mteja wa MCP kwa kila
seva inayounganisha nayo. Programu mwenyeji ndiyo kiolesura unachotumia; wateja
hubadilishana ujumbe na seva, ambazo hutoa zana na data.

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## Mahitaji ya Awali

- Seva ya MCP ya kuunganisha nayo (tazama [Moduli ya 3.1 - Seva ya Kwanza](../01-first-server/README.md))
- Programu mwenyeji iliyosakinishwa kwenye mfumo wako
- Uelewa wa msingi wa faili za usanidi za JSON

---

## 1. Claude Desktop

**Claude Desktop** ni programu rasmi ya kompyuta ya mezani ya Anthropic inayotumia MCP moja kwa moja.

### Sakinisha Claude Desktop

1. Pakua Claude Desktop kutoka [claude.ai/download](https://claude.ai/download)
2. Isakinishe na uingie ukitumia akaunti yako ya Anthropic

### Sanidi Claude Desktop

Claude Desktop hutumia faili ya usanidi ya JSON kufafanua seva za MCP.
Njia na majina ya mfano ya seva hapa chini ni vihifadhi nafasi; vibadilishe na
amri za seva ulizosakinisha. Kagua kila amri kabla ya kuiendesha.

**Mahali pa faili ya usanidi:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Mfano wa usanidi:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### Chaguo za Usanidi

| Sehemu | Maelezo | Mfano |
|-------|-------------|---------|
| `command` | Programu inayotekelezwa | `"python"`, `"node"`, `"npx"` |
| `args` | Hoja za mstari wa amri | `["-m", "my_server"]` |
| `env` | Vigeu vya mazingira | `{"API_KEY": "xxx"}` |
| `cwd` | Saraka ya kufanya kazi | `"/path/to/server"` |

> **Seva za mbali:** `claude_desktop_config.json` huanzisha seva za ndani za (stdio)
> . Ili kuunganisha Claude Desktop na seva ya mbali ya Streamable HTTP, fungua
> **Mipangilio → Viunganishi → Ongeza kiunganishi maalum** na uweke
> `https://.../mcp` URL ya seva. Tazama [Unganisha kwenye seva za MCP za mbali](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Kujaribu Usanidi Wako

1. Hifadhi faili ya usanidi
2. Anzisha upya Claude Desktop kikamilifu (ifunge kisha uifungue tena)
3. Fungua mazungumzo mapya
4. Tafuta ikoni ya 🔌 inayoonyesha seva zilizounganishwa
5. Jaribu kumwomba Claude atumie mojawapo ya zana zako

### Kutatua Matatizo ya Claude Desktop

**Seva haionekani:**
- Kagua sintaksia ya faili ya usanidi kwa kutumia kithibitishaji cha JSON
- Hakikisha njia ya amri ni sahihi
- Kagua kumbukumbu za Claude Desktop: Msaada → Onyesha Kumbukumbu

**Seva inaacha kufanya kazi wakati wa kuanza:**
- Jaribu kwanza kuendesha seva mwenyewe kwenye terminal
- Hakikisha vigeu vya mazingira vimewekwa kwa usahihi
- Hakikisha vitegemezi vyote vimesakinishwa

---

## 2. VS Code pamoja na GitHub Copilot

VS Code hutumia MCP kupitia viendelezi vya GitHub Copilot Chat.

### Mahitaji ya Awali ya VS Code

1. VS Code 1.99+ imesakinishwa
2. Kiendelezi cha GitHub Copilot kimesakinishwa
3. Kiendelezi cha GitHub Copilot Chat kimesakinishwa

### Sanidi VS Code

Kwa kipindi kipya cha Copilot, fuata [somo la VS Code](../04-vscode/README.md)
na utumie usanidi asilia wa Copilot. Mifano iliyo hapa chini hutumia umbizo la zamani
linalosimamiwa na kihariri kwa Local harness iliyoacha kutumika; maingizo yaliyopo yanayostahiki
yanaweza kuelekezwa kwa Copilot. Tazama [marejeleo ya usanidi](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
kwa umbizo na vikwazo tofauti.

**Usanidi wa zamani wa nafasi ya kazi** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

Tumia `"type": "http"` kwa seva zinazotumia usafirishaji wa Streamable HTTP, na `"type": "sse"` kwa seva zinazotumia usafirishaji wa zamani wa HTTP+SSE pekee.

**Usanidi wa zamani wa mtumiaji:** maingizo ya mtumiaji yanayosimamiwa na kihariri hutumia
`servers` umbizo lilelile, kwa mfano:

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

Tazama [Tumia seva za MCP katika VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) kwa chaguo zote.

### Kutumia MCP katika VS Code

1. Fungua kipindi cha mazungumzo na uchague **Copilot** kama lengwa la kipindi.
2. Chagua **Sanidi Zana** katika sehemu ya kuingiza ujumbe ili kuona zana za MCP na kuziwezesha au kuzizima
3. Tumia lugha ya kawaida kuita zana: "Kokotoa 25 * 48 kwa kutumia kikokotoo"

### Kutatua Matatizo ya VS Code

**Seva za MCP hazipakii:**
- Kagua paneli ya Output → "MCP" ili kuona kumbukumbu za hitilafu
- Pakia upya dirisha: Ctrl+Shift+P → "Developer: Reload Window"
- Thibitisha kwanza kuwa seva inafanya kazi kivyake

---

## 3. Cursor

**Cursor** ni kihariri cha msimbo kinacholenga AI na chenye usaidizi wa MCP uliojengewa ndani.

### Sakinisha Cursor

1. Pakua Cursor kutoka [cursor.com](https://cursor.com)
2. Isakinishe na uingie

### Sanidi Cursor

Cursor hutumia umbizo la usanidi linalofanana na la Claude Desktop.

**Mahali pa faili ya usanidi:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Mfano wa usanidi:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

Ingizo la `github` hutumia seva rasmi ya mbali ya MCP ya GitHub ([github/github-mcp-server](https://github.com/github/github-mcp-server)); kifurushi cha zamani cha `@modelcontextprotocol/server-github` npm kimehifadhiwa kwenye kumbukumbu na hakitunzwii tena. `${env:GITHUB_PAT}` husoma tokeni ya ufikiaji binafsi ya GitHub kutoka kwenye mazingira yako, kwa hiyo tokeni haihifadhiwi kwenye faili.

### Kutumia MCP katika Cursor

1. Fungua mazungumzo ya AI ya Cursor (Ctrl+L / Cmd+L)
2. Zana za MCP huonekana kiotomatiki katika mapendekezo
3. Iombe AI itekeleze kazi kwa kutumia seva zilizounganishwa

---

## 4. Cline

**Cline** ni wakala huria wa uandishi wa msimbo unaotumika kama kiendelezi cha VS Code, programu-jalizi ya JetBrains na zana ya mstari wa amri. Vyote vinatumia usaidizi uleule wa MCP. Sehemu zilizo hapa chini zinahusu CLI.

### Sakinisha Cline

```bash
npm install -g cline
```

### Sanidi Cline

Ingia au usanidi kwanza mtoa huduma wa modeli:

```bash
cline auth
```

Ongeza seva za MCP kwa kutumia kichawi shirikishi. Kwa seva ya stdio, kila kitu baada ya `--` ndicho amri na hoja zake; seva za mbali huhitaji usafirishaji na URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

Kichawi hiki kinahitaji terminal shirikishi (TTY).

### Kutumia Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Tazama `cline --help` na [cline.bot](https://cline.bot) kwa chaguo zote.

---

## 5. Windsurf

**Windsurf** ni kihariri kingine cha msimbo kinachotumia AI na chenye usaidizi wa MCP.

### Sanidi Windsurf

Windsurf sasa ni sehemu ya Devin Desktop, na usanidi wake wa MCP umebadilika. Seva za MCP husanidiwa katika faili ya `mcp_config.json` faili, ama ya mradi (iliyohifadhiwa kwenye hazina) au ya mtumiaji. Maeneo na umbizo la faili yamefafanuliwa katika [hati za MCP](https://docs.windsurf.com/windsurf/cascade/mcp). Inasaidia usafirishaji wa stdio, Streamable HTTP na SSE.

---

## Ulinganisho wa Aina za Usafirishaji

Angalia hati za sasa za programu mwenyeji ili kujua usafirishaji na matoleo ya itifaki
inayounga mkono. MCP inafafanua usafirishaji mbili za kawaida:

- **stdio** (ingizo la kawaida/na towe la kawaida) huunganisha programu mwenyeji na mchakato wa ndani unaoanzishwa nayo.
- **Streamable HTTP** inaweza kuunganisha kwenye seva ya ndani au ya mbali (endpoint kwa kawaida
  `/mcp`).

HTTP+SSE ya zamani (`/sse`) imepitwa na wakati. Baadhi ya programu mwenyeji bado hukubali usafirishaji huu kwa
seva za zamani, lakini seva mpya zinapaswa kutumia Streamable HTTP.

---

## Kutatua Matatizo ya Kawaida

### Seva haianzi

1. **Jaribu kwanza kuendesha seva mwenyewe:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Kagua njia ya amri:**
   - Tumia njia kamili inapowezekana
   - Hakikisha programu inayotekelezwa imo kwenye PATH yako

3. **Thibitisha vitegemezi:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Seva inaunganishwa lakini zana hazifanyi kazi

1. **Kagua kumbukumbu za seva** - Programu nyingi mwenyeji zina chaguo za kumbukumbu
2. **Thibitisha usajili wa zana** - Tumia MCP Inspector kujaribu
3. **Kagua ruhusa** - Baadhi ya zana zinahitaji ufikiaji wa faili au/mtandao

### Vigeu vya mazingira havipitishwi

- Baadhi ya programu mwenyeji huchuja vigeu vya mazingira
- Tumia sehemu ya usanidi ya `env` kwa uwazi
- Epuka kuweka data nyeti kwenye faili za usanidi (tumia usimamizi wa siri)

---

## Mbinu Bora za Usalama

1. **Usiwahi kuweka funguo za API kwenye hazina** ndani ya faili za usanidi
2. **Tumia vigeu vya mazingira** kwa data nyeti
3. **Punguza ruhusa za seva** ziwe zile zinazohitajika pekee
4. **Kagua msimbo wa seva** kabla ya kuipa ufikiaji wa mfumo wako
5. **Tumia orodha zinazoruhusiwa** kwa ufikiaji wa mfumo wa faili na mtandao

## Jipime

Kwa nini unapaswa kukagua seva kabla ya kuiongeza kwenye programu mwenyeji? Zana za seva zinaweza kufikia
faili au mitandao kwa kutumia ruhusa zilizopewa kwenye mashine yako.

## Muhtasari

Programu mwenyeji ya MCP huunganisha kwa kila seva kupitia mteja. Chagua usafirishaji
unaoungwa mkono na pande zote mbili na kagua ruhusa za seva kabla ya kuiunganisha.

---

## Nini Kinachofuata

Rudi kwenye [njia ya kujifunza](../README.md#your-learning-path). Kwa
nyenzo zinazohusiana, tazama [MCP Inspector](../13-mcp-inspector/README.md),
[seva yako ya kwanza](../01-first-server/README.md), au
[mada za kina](../../05-AdvancedTopics/README.md).

---

## Nyenzo za Ziada

- [Hati za MCP za Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Tumia seva za MCP katika VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [Vipimo vya MCP - Usafirishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Hati za MCP za Cursor](https://cursor.com/docs/context/mcp)
- [Sajili Rasmi ya Seva za MCP](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->