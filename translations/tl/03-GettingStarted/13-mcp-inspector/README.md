# Pag-debug gamit ang MCP Inspector

Para sa araling ito, kailangan ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Baguhan. **Tinatayang oras:** 30–45 minuto, hindi kasama ang pag-setup.
**Kinakailangan muna:** [Ang una mong server](../01-first-server/README.md) at
[Streamable HTTP](../06-http-streaming/README.md).

**Paglalakbay:** [Nakaraan: Streamable HTTP](../06-http-streaming/README.md) |
[Susunod: Seguridad ng MCP](../../02-Security/README.md).

> [!NOTE]
> Gumagamit ang mga halimbawa ng network sa gabay na ito ng **Streamable HTTP** transport
> (`--transport http`) at ng `/mcp` endpoint ng server. Hindi na ginagamit ang mas lumang HTTP+SSE
> transport (`/sse` endpoint) na hindi na ginagamit sa MCP spec `2025-03-26`; gamitin ito
> `--transport sse` lamang para subukan ang mga legacy server na hindi pa lumilipat.

Ang **MCP Inspector** ay mahalagang tool sa pag-debug na nagbibigay-daan sa iyong subukan at i-troubleshoot nang interaktibo ang mga MCP server mo nang hindi nangangailangan ng kumpletong AI host application. Isipin ito bilang “Postman para sa MCP” — nagbibigay ito ng biswal na interface para magpadala ng mga request, tumingin ng mga tugon, at maunawaan ang gawi ng server mo.

## Ang matututuhan mo

Ikonekta ang Inspector sa isang server, siyasatin ang mga tool at tugon nito, at gamitin ang mga detalye ng error
para i-troubleshoot ang isang request.

## Bakit Gagamitin ang MCP Inspector?

Habang gumagawa ng mga MCP server, madalas mong mararanasan ang mga hamong ito:

- **"Tumatakbo ba talaga ang server ko?"** — Ipinapakita ng Inspector ang katayuan ng koneksyon
- **"Nairehistro ba nang tama ang mga tool ko?"** — Inililista ng Inspector ang lahat ng available na tool
- **"Ano ang format ng tugon?"** — Ipinapakita ng Inspector ang buong mga JSON response
- **"Bakit hindi gumagana ang tool na ito?"** — Nagpapakita ang Inspector ng mga detalyadong mensahe ng error

## Mga Kinakailangan

- Node.js 26.14.0 LTS (ginagamit para sa mga pagsusuri sa command line)
- npm (kasama ito sa Node.js)
- Isang MCP server na susubukan (tingnan ang [Module 3.1 - First Server](../01-first-server/README.md))

## Pag-install

Apektado ang Inspector 2.17.0 ng isang [abiso sa seguridad mula sa upstream](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Sa halip, gamitin ang na-patch na bersyong 2.18.0.

Kailangang available mula sa npm registry mo ang Inspector 2.18.0 para magamit ang mga command na ito.
Kung hindi mahanap ng registry ang bersyong iyon, gamitin ang
[mga tagubilin sa pagbuo mula sa source](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
bilang alternatibong CLI lang, sa halip na gumamit ng mas lumang bersyon.

### Opsyon 1: Patakbuhin gamit ang npx (Inirerekomenda para sa Mabilisang Pagsubok)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Opsyon 2: I-install sa Buong Sistema

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Opsyon 3: Idagdag sa Proyekto Mo

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Idagdag sa `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Pagkonekta sa Server Mo

Piliin ang panahon ng protocol **moderno** sa UI. Dapat isama sa mga CLI command ang
`--protocol-era modern`; maaaring legacy ang default para sa ad-hoc na target.
Sinasaklaw ng alternatibong pagbuo mula sa source sa itaas ang CLI, hindi ang web UI.

Para sa kumpletong lokal na halimbawa, sundin ang
[gabay sa TypeScript na unang server](../01-first-server/solution/typescript/README.md):
i-install at buuin ito, pagkatapos ay gamitin ang Inspector CLI command nito para ilista ang `add`
tool. Gumagamit ang mga command sa ibaba ng mga placeholder na path ng server; palitan ang mga ito ng mga path
para sa sarili mong server.

### Mga stdio Server (Lokal na Proseso)

Para sa mga server na nakikipag-ugnayan sa pamamagitan ng karaniwang input/at output:

Sinisimulan ng Inspector ang server gamit ang pinakamababang environment, kaya hindi awtomatikong ipinapasa ang mga variable ng shell. Gamitin ang
para lamang sa mga value na hindi sensitibo. `-e` Para sa mga server na nangangailangan ng mga kredensyal, gumamit ng ligtas na mekanismo ng kredensyal
na angkop sa environment mo sa halip na ilagay ang mga sikreto sa mga argumento.
Maaaring makita ang mga argumento ng command sa mga listahan ng proseso at kasaysayan ng shell. Huwag

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

ilagay ang mga totoong kredensyal sa command line.
Mga Streamable HTTP Server

### Network (Para sa mga server na tumatakbo bilang mga serbisyo ng HTTP:)

Simulan muna ang server mo:

1. Ilunsad ang Inspector at kumonekta:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Pangkalahatang-ideya ng Interface ng Inspector
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Ipinapakita ng sumusunod na konseptuwal na diagram ang isang session ng Inspector; hindi ito

eksaktong screenshot ng kasalukuyang UI:
Pagsubok sa mga Tool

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

## Paglilista ng mga Available na Tool

### Inilalarawan ng input schema ang mga parameter na tinatanggap ng isang tool.

I-click ang

1. tab na **Mga Tool** Awtomatikong tinatawag ng Inspector ang
2. Makikita mo ang lahat ng nakarehistrong tool kasama ang: `tools/list`
3. Pangalan ng tool
   - Paglalarawan
   - Input schema
   - mga parameter (Pagtawag sa isang Tool)

### Pumili ng tool mula sa listahan

1. Punan ang mga kinakailangang parameter sa form
2. I-click ang
3. Patakbuhin ang Tool **Tingnan ang tugon sa panel ng mga resulta**
4. Halimbawa: Pagsubok sa isang tool ng calculator

**Halimbawa lamang ang resultang ito; nakadepende ang eksaktong teksto sa server.**

Pag-debug ng mga Error sa Tool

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

### Kapag pumalya ang isang tool, ipinapakita ng Inspector ang:

Halimbawa lamang ng protocol error ang sumusunod. Sa halip, may ilang pagkabigo ng tool na

nagbabalik ng resulta ng tool na may
Mga karaniwang error code: `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Code
| Kahulugan | Error sa pag-parse |
|------|---------|
| -32700 | di-wastong JSON (Di-wastong request) |
| -32600 | Hindi nahanap ang method |
| -32601 | Di-wastong mga parameter |
| -32602 | Panloob na error |
| -32603 | Pagsubok sa mga Resource |

---

## Paglilista ng mga Resource

### Tinutukoy ng URI ang isang resource; inilalarawan naman ng MIME type nito ang uri ng nilalamang

ibinabalik nito, gaya ng
I-click ang `application/json`.

1. tab na **Mga Resource** Tinatawag ng Inspector ang
2. Makikita mo ang: `resources/list`
3. Mga URI ng resource
   - Mga pangalan at paglalarawan
   - Mga MIME type
   - Pagbasa ng isang Resource

### Pumili ng resource

1. I-click ang
2. Basahin ang Resource **Tingnan ang ibinalik na nilalaman**
3. Halimbawang output

**Magkakaiba ang resource at nilalaman ng server mo.:** Pagsubok sa mga Prompt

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

## Paglilista ng mga Prompt

### I-click ang

1. tab na **Mga Prompt** Tinatawag ng Inspector ang
2. Tingnan ang mga available na template ng prompt `prompts/list`
3. Pagkuha ng Prompt

### Pumili ng prompt

1. Punan ang anumang kinakailangang argumento
2. I-click ang
3. Kunin ang Prompt **Tingnan ang mga na-render na mensahe ng prompt**
4. Pagsusuri sa Log ng Mensahe

---

## Ipinapakita ng log ng mensahe ang mga mensahe ng MCP protocol.

walang `2026-07-28` handshake, at hindi kailangang mauna ang isang request. DAPAT ipatupad ng bawat server ang
`initialize` ; MAAARI itong tawagin ng client, o MAAARI itong magpadala muna ng karaniwang
request `server/discover`dahil dala ng bawat request ang sarili nitong bersyon at mga kakayahan
sa
Ang dalawang transcript sa ibaba ay `_meta`.

mga halimbawa ng dalawang wastong pagkakasunod-sunod **hindi isang tuntunin**, na sinusunod ng Inspector o ng iba pang client. Pinaikli ang mga ito: hindi isinama ang
kinakailangang metadata ng request at nilalaman para mas madaling basahin. Gamitin ang kumpletong
halimbawang manual na HTTP
[para sa mga raw request.](../08-testing/README.md#manual-testing) Halimbawa A: unang tumuklas ang client na ito

**Halimbawa B: nilaktawan ng client na ito ang pagtuklas.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**ang unang modernong.** `tools/list` request, at nagtagumpay ito:
Ang

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

hakbang sa pinagsasaluhang `first-request-without-discovery` 3.17 wire transcript
[sinusuri ang](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) Halimbawa B laban sa totoong server. Patakbuhin ito gamit ang
Mga Dapat Tingnan
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Mga pares ng

- **Request/at Response**: Ang bawat `→` isa ay dapat may katugmang `←`
- **Mga mensahe ng error**: Hanapin ang `"error"` sa mga tugon
- **Pagtatakda ng oras**: Maaaring magpahiwatig ng mga isyu sa performance ang malalaking agwat
- **Bersyon ng protocol**: Ipinapahayag ng bawat `_meta` request ang bersyong mula sa server na `supportedVersions`; nagbabalik ng error ang hindi sinusuportahang bersyon `-32022`

---

## Integrasyon sa VS Code

Maaari mong patakbuhin ang Inspector nang direkta mula sa VS Code:

### Paggamit ng launch.json

Buksan ang binuong [halimbawang TypeScript na unang server](../01-first-server/solution/typescript/README.md)
bilang workspace ng VS Code. Ginagamit ng mga sumusunod na configuration ang
`build/index.js`nito; buuin muna ang halimbawa.

Bumuo muna ng bagong random na `MCP_INSPECTOR_API_TOKEN` sa environment
na ginagamit para simulan ang VS Code. Halimbawa, sa shell na may available na Node.js:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Simulan ang VS Code mula sa environment na iyon para mamana ng mga task at launch configuration nito
ang kaparehong value. Huwag ibahagi ang token.

Idagdag sa `.vscode/launch.json`:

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

### Paggamit ng mga Task

Idagdag sa `.vscode/tasks.json`:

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

Gumagamit ng iisang token mula sa environment ang task at browser. Pinapatay ng task
ang sariling browser window ng Inspector; ang `endsPattern` nito ay naghihintay sa mensaheng handa na ang web
service. Panatilihing pribado ang token at lokal na URL.

---

## Mga Karaniwang Sitwasyon sa Pag-debug

### Sitwasyon 1: Hindi Makakonekta ang Server

**Mga Sintomas:** Ipinapakita ng Inspector ang “Disconnected” o natitigilan sa “Connecting...”

**Checklist:**
1. ✅ Tama ba ang command ng server?
2. ✅ Naka-install ba ang lahat ng dependency?
3. ✅ Absolute ba ang path ng server o kaugnay ito ng kasalukuyang direktoryo?
4. ✅ Nakatakda ba ang mga kinakailangang variable ng environment?

**Mga hakbang sa pag-debug:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Sitwasyon 2: Hindi Lumalabas ang mga Tool

**Mga Sintomas:** Walang laman ang listahan sa tab na Mga Tool

**Mga posibleng sanhi:**
1. Hindi nairehistro ang mga tool habang sinisimulan ang server
2. Nag-crash ang server pagkatapos magsimula
3. `tools/list` nagbabalik ng walang laman na array ang handler

**Mga hakbang sa pag-debug:**
1. Suriin kung may `tools/list` response sa log ng mensahe
2. Magdagdag ng logging sa code ng pagpaparehistro ng tool
3. Tiyaking naroon ang mga `@mcp.tool()` decorator (Python)

### Sitwasyon 3: Nagbabalik ng Error ang Tool

**Mga Sintomas:** Nagbabalik ng error response ang tawag sa tool

**Paraan ng pag-debug:**
1. Basahing mabuti ang mensahe ng error
2. Tingnan kung tugma sa schema ang mga uri ng parameter
3. Magdagdag ng try/catch na may mga detalyadong mensahe ng error
4. Suriin ang mga log ng server para sa mga stack trace

**Halimbawa ng pinahusay na paghawak ng error:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Sitwasyon 4: Walang Nilalaman ang Resource

**Mga Sintomas:** Nagbabalik ang resource pero walang laman o null ang nilalaman

**Checklist:**
1. ✅ Tama ang path ng file o URI
2. ✅ May pahintulot ang server na basahin ang resource
3. ✅ Naibabalik nang tama ang nilalaman ng resource

---

## Mga Advanced na Feature ng Inspector

### Mga Custom na Header (HTTP at SSE)

Gumagamit ang mga command na ito ng placeholder na token. Iwasang ipasa ang totoong mga kredensyal sa
command line, kung saan maaaring makita ang mga ito ng ibang proseso o sa kasaysayan ng shell.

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

### Mga Stack Trace para sa mga Error ng Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (o `DEBUG`) nagpapalabas ng buong stack trace ang Inspector kapag pumalya ito. Para makita kung ano ang ginagawa ng server mo, tingnan ang output nito sa stderr, na ipinapakita ng Inspector sa web UI, at ang mga mensahe sa panel ng kasaysayan.

### Pagre-record ng mga Session

Maaaring mag-export ang Inspector ng mga log ng mensahe para masuri sa ibang pagkakataon:
1. I-click ang **I-export ang Log** sa panel ng mensahe
2. I-save ang JSON file
3. Bago ibahagi, alisin sa log ang mga kredensyal, token, personal na data, at iba pang
   sensitibong impormasyon.

---

## Pinakamahuhusay na Kasanayan

1. **Subukan nang maaga at madalas** — Gamitin ang Inspector habang nagde-develop, hindi lang kapag may nasira
2. **Magsimula sa simple** — Subukan muna ang pangunahing koneksyon bago ang mga komplikadong tawag sa tool
3. **Suriin ang schema** — Maraming error ang sanhi ng hindi pagtutugma ng uri ng parameter
4. **Basahin ang mga mensahe ng error** — Karaniwang naglalarawan nang malinaw ang mga MCP error
5. **Panatilihing nakabukas ang Inspector** — Nakakatulong ito para makita ang mga isyu habang nagde-develop ka

---

## Buod

Tinutulungan ka ng Inspector na tumuklas at tumawag sa mga feature ng server at magsiyasat ng mga
tugon. Gamitin ang modernong protocol mode para sa mga halimbawa sa araling ito.

## Suriin ang pagkaunawa mo

1. Ano ang ipinapakita ng Inspector kapag naglista ka ng mga tool?
2. Pinatutunayan ba ng matagumpay na lokal na tawag sa tool na ligtas ang isang remote deployment?

Inilalarawan ng listahan ng tool ang mga available na tool ng server. Nakakatulong ang matagumpay na tawag para
suriin ang gawi nito, pero hindi nito napapatunayan ang seguridad ng remote deployment.

## Ano ang Susunod

Magpatuloy sa [Seguridad ng MCP](../../02-Security/README.md). Pagkatapos, gawin ang mga hakbang sa
[simpleng pagpapatotoo](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), at
[seguridad ng Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
Pagkatapos nito, bumalik sa [pagsubok](../08-testing/README.md) at
[deployment](../09-deployment/README.md).

---

## Mga Karagdagang Mapagkukunan

- [MCP Inspector GitHub Repository](https://github.com/modelcontextprotocol/inspector)
- [MCP Specification - Protocol Messages](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0 Specification](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->