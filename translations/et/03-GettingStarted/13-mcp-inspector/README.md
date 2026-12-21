# Silumine MCP Inspectoriga

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Algaja. **Hinnanguline kestus:** 30–45 minutit, seadistusaeg välja arvatud.
**Eeldused:** [Sinu esimene server](../01-first-server/README.md) ja
[Streamable HTTP](../06-http-streaming/README.md).

**Teekond:** [Eelmine: Streamable HTTP](../06-http-streaming/README.md) |
[Järgmine: MCP turvalisus](../../02-Security/README.md).

> [!NOTE]
> Selle juhendi võrgunäidetes kasutatakse **Streamable HTTP** transporti
> (`--transport http`) ja serveri `/mcp` lõpp-punkti. Vanem HTTP+SSE
> transport (`/sse` lõpp-punkt) aegus MCP spetsifikatsioonis `2025-03-26`; kasuta
> `--transport sse` ainult nende pärandserverite testimiseks, mida pole veel uuendatud.

on **MCP Inspector** hädavajalik silumistööriist, millega saad oma MCP-servereid interaktiivselt testida ja tõrkeid otsida, ilma et vajaksid täielikku AI-hostrakendust. Mõtle sellest kui „MCP Postmanist“ – see pakub visuaalset liidest päringute saatmiseks, vastuste vaatamiseks ja serveri käitumise mõistmiseks.

## Mida õpid

Loo Inspectoriga ühendus serveriga, tutvu selle tööriistade ja vastustega ning kasuta tõrke
üksikasju päringuga seotud probleemide lahendamiseks.

## Miks kasutada MCP Inspectorit?

MCP-servereid luues puutud sageli kokku järgmiste probleemidega:

- **"Kas mu server üldse töötab?"** – Inspector näitab ühenduse olekut
- **"Kas mu tööriistad on õigesti registreeritud?"** – Inspector loetleb kõik saadaolevad tööriistad
- **"Milline on vastuse vorming?"** – Inspector kuvab täielikud JSON-vastused
- **"Miks see tööriist ei tööta?"** – Inspector kuvab üksikasjalikud tõrketeated

## Eeldused

- Node.js 26.14.0 LTS (kasutatakse käsurea kontrollideks)
- npm (kuulub Node.js-i juurde)
- Testitav MCP-server (vt [Moodul 3.1 – esimene server](../01-first-server/README.md))

## Paigaldamine

Inspector 2.17.0 on mõjutatud [ülesvoolu turvateatest](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Kasuta selle asemel parandatud versiooni 2.18.0.

Need käsud eeldavad, et Inspector 2.18.0 on sinu npm registrist saadaval.
Kui register seda versiooni ei leia, kasuta selle asemel
[lähtekoodist koostamise juhiseid](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ainult CLI-d kasutava alternatiivina, selle asemel et kasutada vanemat versiooni.

### Valik 1: käivita npx-iga (Soovitatav kiireks testimiseks)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Valik 2: paigalda globaalselt

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Valik 3: lisa oma projekti

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Lisa `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Serveriga ühenduse loomine

Vali kasutajaliideses protokolli ajastu **kaasaegne** CLI-käskudes peab sisalduma
`--protocol-era modern`; ajutise sihtmärgi vaikeväärtus võib olla pärandversioon.
Ülaltoodud lähtekoodist koostamise alternatiiv katab CLI, mitte veebiliidese.

Täieliku kohaliku näite saamiseks järgi
[TypeScripti esimese serveri juhendit](../01-first-server/solution/typescript/README.md):
paigalda ja koosta see ning kasuta siis selle Inspector CLI-käsku, et loetleda `add`
tööriist. Allolevates käskudes on serveri teed kohatäitjad; asenda need oma serveri
teedega.

### stdio-serverid (Kohalik protsess)

Serverite puhul, mis suhtlevad standardse sisendi/ja väljundi kaudu:

Inspector käivitab serveri minimaalse keskkonnaga, seega ei edastata shelli muutujaid
automaatselt. Kasuta `-e` ainult mittetundlike väärtuste jaoks.
Mandaatandmeid vajavate serverite puhul kasuta oma keskkonnale sobivat turvalist mandaatandmete mehhanismi
selle asemel, et lisada saladused argumentidesse.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Käsu argumendid võivad olla näha protsessiloendites ja shelli ajaloos. Ära
pane käsureale päris mandaadiandmeid.

### Streamable HTTP-serverid (Võrk)

HTTP-teenustena töötavate serverite puhul:

1. Käivita esmalt server:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Käivita Inspector ja loo ühendus:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Inspectori liidese ülevaade

Järgnev põhimõtteline diagramm kujutab Inspectori seanssi; see pole
praeguse kasutajaliidese täpne kuvatõmmis:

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

## Tööriistade testimine

### Saadaolevate tööriistade loetlemine

Sisendskeem kirjeldab tööriista aktsepteeritavaid parameetreid.

1. Klõpsa vahekaardil **Tööriistad** klõpsa
2. Inspector kutsub automaatselt välja `tools/list`
3. Näed kõiki registreeritud tööriistu koos järgmise teabega:
   - Tööriista nimi
   - Kirjeldus
   - Sisendskeem (parameetrid)

### Tööriista väljakutsumine

1. Vali loendist tööriist
2. Täida vormil nõutud parameetrid
3. Klõpsa nupul **Käivita tööriist**
4. Vaata vastust tulemuste paneelil

**Näide: kalkulaatoritööriista testimine**

See on näitlik tulemus; täpne tekst sõltub serverist.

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

### Tööriista tõrgete silumine

Kui tööriist ebaõnnestub, kuvab Inspector järgmist:

Alljärgnev on näitlik protokollitõrge. Mõned tööriistatõrked tagastavad selle asemel
tööriista tulemuse, mis sisaldab `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Levinud tõrkekoodid:
| Kood | Tähendus |
|------|---------|
| -32700 | Parsiviga (vigane JSON) |
| -32600 | Vigane päring |
| -32601 | Meetodit ei leitud |
| -32602 | Vigased parameetrid |
| -32603 | Sisemine tõrge |

---

## Ressursside testimine

### Ressursside loetlemine

URI identifitseerib ressursi; selle MIME-tüüp kirjeldab tagastatava sisu liiki, näiteks
tagastab näiteks `application/json`.

1. Klõpsa vahekaardil **Ressursid** klõpsa
2. Inspector kutsub välja `resources/list`
3. Näed järgmist:
   - Ressursside URI-d
   - Nimed ja kirjeldused
   - MIME-tüübid

### Ressursi lugemine

1. Vali ressurss
2. Klõpsa nupul **Loe ressurssi**
3. Vaata tagastatud sisu

**Näidisväljund:** Sinu serveri ressurss ja sisu on teistsugused.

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

## Viipade testimine

### Viipade loetlemine

1. Klõpsa vahekaardil **Viibad** klõpsa
2. Inspector kutsub välja `prompts/list`
3. Vaata saadaolevaid viibamalle

### Viiba hankimine

1. Vali viip
2. Täida kõik nõutud argumendid
3. Klõpsa nupul **Hangi viip**
4. Vaata renderdatud viibasõnumeid

---

## Sõnumilogi analüüs

Sõnumilogi kuvab MCP-protokolli sõnumeid. `2026-07-28` ei sisalda
`initialize` käepigistust ja ükski päring ei pea eelnema. Iga server PEAB
rakendama `server/discover`; klient VÕIB seda välja kutsuda või saata kõigepealt tavalise
päringu, sest iga päring sisaldab oma versiooni ja võimalusi
jaotises `_meta`.

Kaks alltoodud transkriptsiooni on **näited kahest kehtivast järjestusest**, mitte reegel
mida Inspector või mõni muu klient järgib. Need on lühendatud: loetavuse huvides on välja jäetud
kohustuslikud päringu metaandmed ja sisu. Kasuta täielikku
[HTTP käsitsi kasutamise näidet](../08-testing/README.md#manual-testing) toorpäringute jaoks.

**Näide A: see klient teeb esmalt avastus päringu.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Näide B: see klient jätab avastamise vahele.** `tools/list` on esimene kaasaegne
päring ja see õnnestub:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

Ühine `first-request-without-discovery` samm
[3.17 juhtmetranskriptis](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) kontrollib
näidet B päris serveri vastu. Käivita see käsuga
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Mida jälgida

- **Päringu/ja vastuse paarid**: Igal `→` peaks olema vastav `←`
- **Tõrketeated**: Otsi vastustest `"error"` elementi
- **Ajastus**: Suured viivitused võivad viidata jõudlusprobleemidele
- **Protokolli versioon**: Iga päringu `_meta` määrab serveri toetatud versiooni `supportedVersions`seast; toetamata versiooni korral tagastatakse tõrge `-32022`

---

## VS Code'i integratsioon

Saad Inspectori käivitada otse VS Code'ist:

### launch.json-i kasutamine

Ava koostatud [TypeScripti esimese serveri näidis](../01-first-server/solution/typescript/README.md)
VS Code'i tööruumina. Järgmistes konfiguratsioonides kasutatakse selle
`build/index.js`; koosta näidis esmalt.

Loo esmalt uus juhuslik `MCP_INSPECTOR_API_TOKEN` keskkonnas
mida kasutatakse VS Code'i käivitamiseks. Näiteks Node.js-iga shellis:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Käivita VS Code sellest keskkonnast, et selle ülesanded ja käivitamiskonfiguratsioon
päriksid sama väärtuse. Ära jaga tokenit.

Lisa faili `.vscode/launch.json`:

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

### Ülesannete kasutamine

Lisa faili `.vscode/tasks.json`:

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

Ülesanne ja brauser kasutavad sama keskkonnast saadud tokenit. Ülesanne lülitab
välja Inspectori enda brauseriakna; selle `endsPattern` ootab veebi
teenuse valmisolekuteadet. Hoia token ja kohalik URL privaatsena.

---

## Levinud silumisstsenaariumid

### Stsenaarium 1: server ei ühendu

**Sümptomid:** Inspector kuvab „Ühendus katkestatud“ või jääb olekusse „Ühendamine...“

**Kontroll-loend:**
1. ✅ Kas serveri käsk on õige?
2. ✅ Kas kõik sõltuvused on paigaldatud?
3. ✅ Kas serveri tee on absoluutne või praeguse kataloogi suhtes suhteline?
4. ✅ Kas nõutud keskkonnamuutujad on määratud?

**Silumise sammud:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Stsenaarium 2: tööriistu ei kuvata

**Sümptomid:** Vahekaardil „Tööriistad“ kuvatakse tühi loend

**Võimalikud põhjused:**
1. Tööriistu ei registreeritud serveri lähtestamisel
2. Server jooksis pärast käivitamist kokku
3. `tools/list` käsitleja tagastab tühja massiivi

**Silumise sammud:**
1. Kontrolli sõnumilogist `tools/list` vastust
2. Lisa tööriistade registreerimise koodi logimine
3. Veendu, et `@mcp.tool()` dekoratsioonid on olemas (Pythonis)

### Stsenaarium 3: tööriist tagastab tõrke

**Sümptomid:** Tööriista väljakutse tagastab tõrkega vastuse

**Silumisviis:**
1. Loe tõrketeadet hoolikalt
2. Kontrolli, kas parameetrite tüübid vastavad skeemile
3. Lisa try/catch koos üksikasjalike tõrketeadetega
4. Kontrolli serveri logidest pinujälgi

**Täiustatud tõrgete käsitlemise näide:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Stsenaarium 4: ressursi sisu on tühi

**Sümptomid:** Ressurss tagastatakse, kuid selle sisu on tühi või null

**Kontroll-loend:**
1. ✅ Faili tee või URI on õige
2. ✅ Serveril on ressursi lugemiseks vajalikud õigused
3. ✅ Ressursi sisu tagastatakse õigesti

---

## Inspectori täpsemad funktsioonid

### Kohandatud päised (HTTP ja SSE)

Nendes käskudes kasutatakse kohatäitetokenit. Ära edasta päris mandaadiandmeid
käsureal, kus teised protsessid või shelli ajalugu võivad need avalikuks teha.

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

### Inspectori tõrgete pinujäljed

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (või `DEBUG`) paneb Inspectori tõrke korral kuvama täielikud pinujäljed. Et näha, mida sinu server teeb, vaata selle stderr-väljundit, mida Inspector kuvab veebiliideses, ning ajaloopaneeli sõnumeid.

### Seansside salvestamine

Inspector saab sõnumilogid hilisemaks analüüsiks eksportida:
1. Klõpsa nupul **Ekspordi logi** sõnumipaneelil
2. Salvesta JSON-fail
3. Enne jagamist eemalda logist mandaadiandmed, tokenid, isikuandmed ja muu
   tundlik teave.

---

## Head tavad

1. **Testi varakult ja sageli** – Kasuta Inspectori arendamise ajal, mitte ainult siis, kui midagi katki läheb
2. **Alusta lihtsalt** – Testi enne keerukate tööriistaväljakutsete tegemist ühenduse põhitoimimist
3. **Kontrolli skeemi** – Paljud vead tulenevad parameetrite tüübi mittevastavusest
4. **Loe tõrketeateid** – MCP tõrked on tavaliselt kirjeldavad
5. **Hoia Inspector avatuna** – See aitab arendamise käigus probleeme märgata

---

## Kokkuvõte

Inspector aitab sul avastada ja välja kutsuda serveri funktsioone ning uurida
vastuseid. Kasuta selle õppetunni näidetes kaasaegset protokollirežiimi.

## Kontrolli oma arusaamist

1. Mida Inspector näitab tööriistade loetlemisel?
2. Kas edukas kohalik tööriistakutse tõestab, et kaugjuurutus on turvaline?

Tööriistade loend kirjeldab serveri saadaolevaid tööriistu. Edukas kutse aitab
käitumist kontrollida, kuid ei tõenda kaugjuurutuse turvalisust.

## Mis järgmiseks

Jätka teemaga [MCP turvalisus](../../02-Security/README.md). Seejärel tutvu
[lihtsa autentimise](../11-simple-auth/README.md),
[ja OAuthiga](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), samuti
[Microsoft Entra turvalisusega](../../05-AdvancedTopics/mcp-security-entra/README.md).
Pärast seda naase [testimise](../08-testing/README.md) ja
[juurutamise juurde](../09-deployment/README.md).

---

## Lisamaterjalid

- [MCP Inspectori GitHubi repositoorium](https://github.com/modelcontextprotocol/inspector)
- [MCP spetsifikatsioon – protokollisõnumid](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0 spetsifikatsioon](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->