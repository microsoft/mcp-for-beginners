# Kutatuza hitilafu kwa kutumia MCP Inspector

Somo hili linahusu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Mwanzo. **Makadirio ya muda:** Dakika 30–45, bila kujumuisha usanidi.
**Sharti la awali:** [Seva yako ya kwanza](../01-first-server/README.md) na
[Streamable HTTP](../06-http-streaming/README.md).

**Safari:** [Iliyotangulia: Streamable HTTP](../06-http-streaming/README.md) |
[Inayofuata: Usalama wa MCP](../../02-Security/README.md).

> [!NOTE]
> Mifano ya mtandao katika mwongozo huu hutumia **Streamable HTTP** usafirishaji
> (`--transport http`) na `/mcp` mwisho wa seva. HTTP+SSE ya zamani
> usafirishaji (`/sse` mwisho) uliondolewa katika vipimo vya MCP `2025-03-26`; tumia
> `--transport sse` tu kujaribu seva za zamani ambazo bado hazijahama.

MCP Inspector **MCP Inspector** ni zana muhimu ya utatuzi inayokuwezesha kujaribu na kutatua matatizo ya seva zako za MCP kwa maingiliano, bila kuhitaji programu kamili ya seva pangishi ya AI. Ifikirie kama "Postman ya MCP" - hutoa kiolesura cha kuona cha kutuma maombi, kuona majibu na kuelewa jinsi seva yako inavyofanya kazi.

## Utajifunza nini

Unganisha Inspector kwenye seva, kagua zana na majibu yake, na utumie maelezo ya hitilafu
kutatua tatizo la ombi.

## Kwa nini utumie MCP Inspector?

Unapounda seva za MCP, mara nyingi utakumbana na changamoto hizi:

- **"Je, seva yangu inafanya kazi kweli?"** - Inspector huonyesha hali ya muunganisho
- **"Je, zana zangu zimesajiliwa ipasavyo?"** - Inspector huorodhesha zana zote zinazopatikana
- **"Muundo wa jibu ni upi?"** - Inspector huonyesha majibu kamili ya JSON
- **"Kwa nini zana hii haifanyi kazi?"** - Inspector huonyesha ujumbe wa hitilafu wenye maelezo

## Masharti ya awali

- Node.js 26.14.0 LTS (hutumika kwa ukaguzi wa mstari wa amri)
- npm (huja pamoja na Node.js)
- Seva ya MCP ya kujaribu (tazama [Moduli ya 3.1 - Seva ya Kwanza](../01-first-server/README.md))

## Usakinishaji

Inspector 2.17.0 imeathiriwa na [taarifa ya usalama kutoka kwa mradi wa chanzo](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Tumia toleo lililorekebishwa la 2.18.0 badala yake.

Amri hizi zinahitaji Inspector 2.18.0 ipatikane kutoka kwenye sajili yako ya npm.
Ikiwa sajili haiwezi kupata toleo hilo, tumia
[maelekezo ya kujenga kutoka kwenye msimbo chanzo](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
badala yake kwa chaguo la CLI pekee, badala ya kutumia toleo la zamani.

### Chaguo la 1: Endesha kwa npx (Inapendekezwa kwa Majaribio ya Haraka)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Chaguo la 2: Sakinisha Kimataifa

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Chaguo la 3: Ongeza kwenye Mradi Wako

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Ongeza kwenye `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Kuunganisha kwenye Seva Yako

Chagua enzi ya itifaki **ya kisasa** kwenye kiolesura. Amri za CLI lazima zijumuishe
`--protocol-era modern`; lengwa la muda linaweza kutumia enzi ya zamani kwa chaguomsingi.
Chaguo la kujenga kutoka kwenye msimbo chanzo lililo hapo juu linahusu CLI, si kiolesura cha wavuti.

Kwa mfano kamili wa ndani, fuata
[mwongozo wa TypeScript wa seva ya kwanza](../01-first-server/solution/typescript/README.md):
isakinishe na uijenge, kisha utumie amri yake ya Inspector CLI kuorodhesha `add`
zana. Amri zilizo hapa chini zinatumia njia za seva za mfano; zibadilishe kwa njia
za seva yako mwenyewe.

### Seva za stdio (Mchakato wa Ndani)

Kwa seva zinazowasiliana kupitia ingizo la kawaida/na matokeo:

Inspector huanzisha seva kwa mazingira ya kiwango cha chini, kwa hiyo vigeu vya ganda
havipitishwi kiotomatiki. Tumia `-e` kwa thamani zisizo nyeti pekee.
Kwa seva zinazohitaji vitambulisho, tumia utaratibu salama wa vitambulisho
unaofaa kwa mazingira yako badala ya kuweka siri kwenye hoja za amri.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Hoja za amri zinaweza kuonekana katika orodha za michakato na historia ya ganda. Usiweke
vitambulisho halisi kwenye mstari wa amri.

### Seva za Streamable HTTP (Mtandao)

Kwa seva zinazoendeshwa kama huduma za HTTP:

1. Anzisha seva yako kwanza:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Zindua Inspector na uunganishe:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Muhtasari wa Kiolesura cha Inspector

Mchoro wa dhana ufuatao unaonyesha kipindi cha Inspector; si
picha halisi ya skrini ya kiolesura cha sasa:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Kujaribu Zana

### Kuorodhesha Zana Zinazopatikana

Skima ya ingizo hueleza vigezo vinavyokubaliwa na zana.

1. Bofya **Zana** kichupo
2. Inspector huita kiotomatiki `tools/list`
3. Utaona zana zote zilizosajiliwa pamoja na:
   - Jina la zana
   - Maelezo
   - Skima ya ingizo (vigezo)

### Kuendesha Zana

1. Chagua zana kutoka kwenye orodha
2. Jaza vigezo vinavyohitajika kwenye fomu
3. Bofya **Endesha Zana**
4. Tazama jibu kwenye paneli ya matokeo

**Mfano: Kujaribu zana ya kikokotoo**

Haya ni matokeo ya mfano; maandishi halisi hutegemea seva.

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### Kutatuza Hitilafu za Zana

Zana inaposhindwa, Inspector huonyesha:

Ifuatayo ni hitilafu ya itifaki ya mfano. Baadhi ya hitilafu za zana badala yake
hurejesha matokeo ya zana yenye `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Misimbo ya hitilafu ya kawaida:
| Msimbo | Maana |
|------|---------|
| -32700 | Hitilafu ya uchanganuzi (JSON batili) |
| -32600 | Ombi batili |
| -32601 | Mbinu haijapatikana |
| -32602 | Vigezo batili |
| -32603 | Hitilafu ya ndani |

---

## Kujaribu Rasilimali

### Kuorodhesha Rasilimali

URI hutambulisha rasilimali; aina yake ya MIME hueleza aina ya maudhui ambayo
inarudisha, kama vile `application/json`.

1. Bofya **Rasilimali** kichupo
2. Inspector huita `resources/list`
3. Utaona:
   - URI za rasilimali
   - Majina na maelezo
   - Aina za MIME

### Kusoma Rasilimali

1. Chagua rasilimali
2. Bofya **Soma Rasilimali**
3. Tazama maudhui yaliyorejeshwa

**Matokeo ya mfano:** Rasilimali na maudhui ya seva yako yatakuwa tofauti.

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## Kujaribu Vidokezo

### Kuorodhesha Vidokezo

1. Bofya **Vidokezo** kichupo
2. Inspector huita `prompts/list`
3. Tazama violezo vya vidokezo vinavyopatikana

### Kupata Kidokezo

1. Chagua kidokezo
2. Jaza hoja zozote zinazohitajika
3. Bofya **Pata Kidokezo**
4. Tazama ujumbe wa kidokezo ulioundwa

---

## Uchambuzi wa Kumbukumbu ya Ujumbe

Kumbukumbu ya ujumbe huonyesha ujumbe wa itifaki ya MCP. `2026-07-28` haina
`initialize` mabadilishano ya kupeana mkono, na si lazima ombi lolote litangulie. Kila seva LAZIMA
itekeleze `server/discover`; mteja ANAWEZA kuiita, au ANAWEZA kutuma ombi la kawaida
kwanza, kwa sababu kila ombi hubeba toleo na uwezo wake yenyewe
katika `_meta`.

Nakala mbili za mawasiliano hapa chini ni **mifano ya mpangilio mbili halali**, si kanuni
inayofuatwa na Inspector au mteja mwingine yeyote. Zimefupishwa: zinaacha
metadata ya lazima ya ombi na maudhui kwa ajili ya urahisi wa kusoma. Tumia mfano kamili wa
[HTTP wa mwongozo](../08-testing/README.md#manual-testing) kwa maombi ghafi.

**Mfano A: mteja huyu hugundua kwanza.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Mfano B: mteja huyu huruka ugunduzi.** `tools/list` ndilo ombi la kwanza la kisasa
na linafanikiwa:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

Hatua ya `first-request-without-discovery` katika nakala ya pamoja ya
[mawasiliano ya 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) hukagua
Mfano B dhidi ya seva halisi. Iendeshe kwa
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Unachopaswa Kutafuta

- **Ombi/jozi za majibu**: Kila `→` inapaswa kuwa na inayolingana `←`
- **Ujumbe wa hitilafu**: Tafuta `"error"` katika majibu
- **Muda**: Vipindi virefu vinaweza kuashiria matatizo ya utendaji
- **Toleo la itifaki**: Ya kila ombi `_meta` hutangaza toleo kutoka kwa seva ya `supportedVersions`; toleo lisilotumika hurudisha hitilafu `-32022`

---

## Muunganisho wa VS Code

Unaweza kuendesha Inspector moja kwa moja kutoka VS Code:

### Kutumia launch.json

Fungua sampuli iliyojengwa ya [seva ya kwanza ya TypeScript](../01-first-server/solution/typescript/README.md)
kama nafasi ya kazi ya VS Code. Mipangilio ifuatayo hutumia
`build/index.js`yake; jenga sampuli kwanza.

Kwanza, tengeneza tokeni mpya ya nasibu `MCP_INSPECTOR_API_TOKEN` kwenye mazingira
yanayotumika kuanzisha VS Code. Kwa mfano, kwenye ganda lenye Node.js:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Anzisha VS Code kutoka kwenye mazingira hayo ili kazi zake na usanidi wa uzinduzi
virithi thamani hiyo hiyo. Usishiriki tokeni.

Ongeza kwenye `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### Kutumia Tasks

Ongeza kwenye `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

Task na kivinjari hutumia tokeni ileile iliyotolewa na mazingira. Task huzima
dirisha lake la kivinjari la Inspector; `endsPattern` husubiri ujumbe wa huduma ya wavuti wa kuwa tayari. Weka tokeni na URL ya ndani kuwa
za faragha.

---

## Matukio ya Kawaida ya Utatuzi

### Tukio la 1: Seva Haiwezi Kuunganisha

**Dalili:** Inspector huonyesha "Imetenganishwa" au hukwama kwenye "Inaunganisha..."

**Orodha ya ukaguzi:**
1. ✅ Je, amri ya seva ni sahihi?
2. ✅ Je, vitegemezi vyote vimesakinishwa?
3. ✅ Je, njia ya seva ni kamili au inahusiana na saraka ya sasa?
4. ✅ Je, vigeu vya mazingira vinavyohitajika vimewekwa?

**Hatua za utatuzi:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Tukio la 2: Zana Hazionekani

**Dalili:** Kichupo cha Zana kinaonyesha orodha tupu

**Sababu zinazowezekana:**
1. Zana hazikusajiliwa wakati wa uanzishaji wa seva
2. Seva ilianguka baada ya kuanza
3. `tools/list` kidhibiti kinachorejesha safu tupu

**Hatua za utatuzi:**
1. Angalia kumbukumbu ya ujumbe kutafuta `tools/list` jibu
2. Ongeza kumbukumbu kwenye msimbo wa usajili wa zana yako
3. Thibitisha kuwa `@mcp.tool()` viambishi vya mapambo vipo (Python)

### Tukio la 3: Zana Hurejesha Hitilafu

**Dalili:** Wito wa zana hurejesha jibu la hitilafu

**Mbinu ya utatuzi:**
1. Soma ujumbe wa hitilafu kwa makini
2. Hakikisha aina za vigezo zinalingana na skima
3. Ongeza try/catch yenye ujumbe wa hitilafu wenye maelezo
4. Angalia kumbukumbu za seva kutafuta ufuatiliaji wa mrundikano

**Mfano wa ushughulikiaji bora wa hitilafu:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Tukio la 4: Maudhui ya Rasilimali ni Tupu

**Dalili:** Rasilimali inarejeshwa lakini maudhui ni tupu au null

**Orodha ya ukaguzi:**
1. ✅ Njia ya faili au URI ni sahihi
2. ✅ Seva ina ruhusa ya kusoma rasilimali
3. ✅ Maudhui ya rasilimali yanarejeshwa ipasavyo

---

## Vipengele vya Kina vya Inspector

### Vichwa Maalum (HTTP na SSE)

Amri hizi hutumia tokeni ya mfano. Epuka kupitisha vitambulisho halisi kwenye
mstari wa amri, ambako michakato mingine au historia ya ganda vinaweza kuvifichua.

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Ufuatiliaji wa Mrundikano kwa Hitilafu za Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (au `DEBUG`) hufanya Inspector ichapishe ufuatiliaji kamili wa mrundikano inaposhindwa. Ili kuona seva yako inachofanya, angalia matokeo yake ya stderr, ambayo Inspector huonyesha kwenye kiolesura cha wavuti, na ujumbe kwenye paneli ya historia.

### Kurekodi Vipindi

Inspector inaweza kuhamisha kumbukumbu za ujumbe kwa ajili ya uchambuzi wa baadaye:
1. Bofya **Hamisha Kumbukumbu** kwenye paneli ya ujumbe
2. Hifadhi faili ya JSON
3. Kabla ya kushiriki, ondoa vitambulisho, tokeni, data binafsi na taarifa nyingine
   nyeti kwenye kumbukumbu.

---

## Mbinu Bora

1. **Jaribu mapema na mara kwa mara** - Tumia Inspector wakati wa uendelezaji, si matatizo yanapotokea tu
2. **Anza kwa urahisi** - Jaribu muunganisho wa msingi kabla ya miito changamano ya zana
3. **Angalia skima** - Hitilafu nyingi hutokana na kutolingana kwa aina za vigezo
4. **Soma ujumbe wa hitilafu** - Hitilafu za MCP kwa kawaida hueleza tatizo
5. **Acha Inspector ikiwa wazi** - Husaidia kugundua matatizo unapounda

---

## Muhtasari

Inspector hukusaidia kugundua na kuita vipengele vya seva na kuchunguza
majibu. Tumia hali ya itifaki ya kisasa kwa mifano ya somo hili.

## Kagua uelewa wako

1. Inspector huonyesha nini unapoorodhesha zana?
2. Je, wito wa zana wa ndani uliofanikiwa unathibitisha kuwa utumaji wa mbali ni salama?

Orodha ya zana hueleza zana zinazopatikana kwenye seva. Wito uliofanikiwa husaidia
kukagua utendaji, lakini hauthibitishi usalama wa utumaji wa mbali.

## Kinachofuata

Endelea hadi [Usalama wa MCP](../../02-Security/README.md). Kisha jifunze
[uthibitishaji rahisi](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), na
[usalama wa Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
Baada ya hapo, rudi kwenye [majaribio](../08-testing/README.md) na
[utumaji](../09-deployment/README.md).

---

## Nyenzo za Ziada

- [Hazina ya MCP Inspector kwenye GitHub](https://github.com/modelcontextprotocol/inspector)
- [Vipimo vya MCP - Ujumbe wa Itifaki](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Vipimo vya JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->