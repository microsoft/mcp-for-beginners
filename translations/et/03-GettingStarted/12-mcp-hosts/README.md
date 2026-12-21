# Populaarsete MCP hostirakenduste seadistamine

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Algaja; valikuline. **Eeldatav kestus:** 45–90 minutit, millele lisandub
seadistamine. **Eeldus:** [Sinu esimene server](../01-first-server/README.md).

**Valikuline õpitee:** Alusta [oma esimesest serverist](../01-first-server/README.md);
ja jätka siis [õpiteed](../README.md#your-learning-path).

> [!NOTE]
> Selle juhendi HTTP-näidetes kasutatakse **Streamable HTTP** transporti, mida pakutakse aadressil
> serveri `/mcp` lõpp-punkt (näiteks `http://localhost:8080/mcp`).
> Varasem HTTP+SSE transport (`/sse` lõpp-punkt) on MCP spetsifikatsioonis aegunuks tunnistatud
> `2025-03-26`; kasuta seda ainult pärandserveritega, mida pole veel üle viidud.
> Näited `localhost` on mõeldud ainult kohalikuks kasutuseks. Kaugserverid vajavad HTTPS-i ning
> sobivat autentimist ja autoriseerimist.

Selles juhendis käsitletakse MCP-serverite seadistamist ja kasutamist populaarsetes tehisintellekti hostrakendustes.
Iga host kasutab oma seadistusviisi. Kontrolli selle
dokumentatsioonist, kas serveri protokolliversioon ja funktsioonid on toetatud.

## Mida õpid

Tee kindlaks host ja selle MCP-kliendid, vali kohalik või HTTP-ühendus ning
vaata enne ühenduse loomist üle serveri jaoks vajalikud õigused.

## Mis on MCP host?

MCP **host** on tehisintellekti rakendus, mis loob iga
ühendatava serveri jaoks MCP-kliendi. Host on sinu kasutatav liides; kliendid
vahetavad sõnumeid serveritega, mis pakuvad tööriistu ja andmeid.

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

## Eeldused

- MCP-server, millega ühenduda (vaata [Moodul 3.1 – esimene server](../01-first-server/README.md))
- Hostrakendus on sinu süsteemi installitud
- JSON-i seadistusfailide põhiteadmised

---

## 1. Claude Desktop

**Claude Desktop** on Anthropicu ametlik töölauarakendus, mis toetab MCP-d algselt.

### Claude Desktopi installimine

1. Laadi Claude Desktop alla aadressilt [claude.ai/download](https://claude.ai/download)
2. Installi rakendus ja logi sisse oma Anthropic kontoga

### Claude Desktopi seadistamine

Claude Desktop kasutab MCP-serverite määratlemiseks JSON-i seadistusfaili.
Allolevad failiteed ja näidisserverite nimed on kohatäited; asenda need
installitud serverite käskudega. Vaata iga käsk enne käivitamist üle.

**Seadistusfaili asukoht:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Seadistuse näide:**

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

### Seadistussuvandid

| Väli | Kirjeldus | Näide |
|-------|-------------|---------|
| `command` | Käivitatav programm | `"python"`, `"node"`, `"npx"` |
| `args` | Käsurea argumendid | `["-m", "my_server"]` |
| `env` | Keskkonnamuutujad | `{"API_KEY": "xxx"}` |
| `cwd` | Töökataloog | `"/path/to/server"` |

> **Kaugserverid:** `claude_desktop_config.json` käivitab kohalikud (stdio)
> serverid. Claude Desktopi ühendamiseks kaugserveriga, mis kasutab Streamable HTTP-d, ava
> **Sätted → Ühendused → Lisa kohandatud ühendus** ja sisesta serveri
> `https://.../mcp` URL. Vt [Ühendumine kaug-MCP-serveritega](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Seadistuse testimine

1. Salvesta seadistusfail
2. Taaskäivita Claude Desktop täielikult (sulge rakendus ja ava see uuesti)
3. Ava uus vestlus
4. Otsi 🔌 ikooni, mis näitab ühendatud servereid
5. Palu Claude'il mõnda oma tööriista kasutada

### Claude Desktopi tõrkeotsing

**Serverit ei kuvata:**
- Kontrolli seadistusfaili süntaksit JSON-i valideerijaga
- Veendu, et käsu tee on õige
- Kontrolli Claude Desktopi logisid: Abi → Kuva logid

**Server jookseb käivitamisel kokku:**
- Testi kõigepealt serverit käsitsi terminalis
- Kontrolli, kas keskkonnamuutujad on õigesti määratud
- Veendu, et kõik sõltuvused on installitud

---

## 2. VS Code GitHub Copilotiga

VS Code toetab MCP-d GitHub Copilot Chati laienduste kaudu.

### VS Code'i eeldused

1. VS Code 1.99+ on installitud
2. GitHub Copiloti laiendus on installitud
3. GitHub Copilot Chati laiendus on installitud

### VS Code'i seadistamine

Uue Copiloti seansi jaoks järgi [VS Code'i õppetundi](../04-vscode/README.md)
ja kasuta Copiloti algupärast seadistust. Allolevates näidetes kasutatakse vanemat
redaktori hallatavat vormingut, mis on mõeldud aegunud Local-harnessile; sobilikud olemasolevad
kirjed saab Copilotile edastada. Vt [seadistuse viidet](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
erinevate vormingute ja piirangute kohta.

**Pärandvormingus tööruumi seadistus** (`.vscode/mcp.json`):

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

Kasuta `"type": "http"` serverite puhul, mis kasutavad Streamable HTTP transporti, ja `"type": "sse"` ainult serverite puhul, mis kasutavad endiselt pärandtransporti HTTP+SSE.

**Pärandvormingus kasutaja seadistus:** redaktori hallatavad kasutajakirjed kasutavad sama
`servers` vormingut, näiteks:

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

Vt [MCP-serverite kasutamine VS Code'is](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) kõigi suvandite kohta.

### MCP kasutamine VS Code'is

1. Ava vestlus ja vali **Copilot** vestluse sihtmärgiks.
2. Vali **Konfigureeri tööriistu** vestluse sisestusväljal, et vaadata MCP-tööriistu ning neid lubada või keelata
3. Kasuta tööriistade käivitamiseks tavakeelt: „Arvuta 25 * 48 kalkulaatoriga“

### VS Code'i tõrkeotsing

**MCP-serverid ei laadi:**
- Kontrolli vealogisid paanil Väljund → „MCP“
- Laadi aken uuesti: Ctrl+Shift+P → „Developer: Reload Window“
- Kontrolli esmalt, kas server töötab eraldi

---

## 3. Cursor

**Cursor** on tehisintellektipõhine koodiredaktor, millel on sisseehitatud MCP-tugi.

### Cursori installimine

1. Laadi Cursor alla aadressilt [cursor.com](https://cursor.com)
2. Installi rakendus ja logi sisse

### Cursori seadistamine

Cursor kasutab Claude Desktopiga sarnast seadistusvormingut.

**Seadistusfaili asukoht:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Seadistuse näide:**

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

Kirje `github` kasutab GitHubi ametlikku kaug-MCP-serverit ([github/github-mcp-server](https://github.com/github/github-mcp-server)); vanem `@modelcontextprotocol/server-github` npm-pakett on arhiveeritud ja seda enam ei hooldata. `${env:GITHUB_PAT}` loeb GitHubi isikliku juurdepääsutõendi keskkonnamuutujast, nii et tõendit ei salvestata faili.

### MCP kasutamine Cursoris

1. Ava Cursori tehisintellekti vestlus (Ctrl+L / Cmd+L)
2. MCP-tööriistad ilmuvad soovitustes automaatselt
3. Palu tehisintellektil teha ülesandeid ühendatud serverite abil

---

## 4. Cline

**Cline** on avatud lähtekoodiga kodeerimisagent, mis töötab VS Code'i laiendusena, JetBrainsi pluginana ja käsureatööriistana. Kõik need toetavad MCP-d ühtemoodi. Allolevates jaotistes kasutatakse CLI-d.

### Cline'i installimine

```bash
npm install -g cline
```

### Cline'i seadistamine

Logi esmalt sisse või seadista mudelipakkuja:

```bash
cline auth
```

Lisa MCP-serverid interaktiivse viisardi abil. stdio-serveri puhul on kõik pärast `--` käsk ja selle argumendid; kaugserverite puhul tuleb määrata transport ja URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

Viisardi kasutamiseks on vaja interaktiivset terminali (TTY).

### Cline'i kasutamine

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Vaata `cline --help` ja [cline.bot](https://cline.bot) kõigi suvandite kohta.

---

## 5. Windsurf

**Windsurf** on veel üks tehisintellektil põhinev koodiredaktor, mis toetab MCP-d.

### Windsurfi seadistamine

Windsurf kuulub nüüd Devin Desktopi juurde ning selle MCP seadistamine on muutunud. MCP-serverid seadistatakse failis `mcp_config.json` kas projekti jaoks (mis on lisatud hoidlasse) või kasutaja jaoks. Failide asukohti ja vormingut kirjeldab [MCP dokumentatsioon](https://docs.windsurf.com/windsurf/cascade/mcp). Toetatud on stdio, Streamable HTTP ja SSE transpordid.

---

## Transporditüüpide võrdlus

Kontrolli hosti ajakohasest dokumentatsioonist toetatud transpordiviise ja protokolli
versioone. MCP määratleb kaks standardset transpordiviisi:

- **stdio** (standardne sisend/ja väljund) ühendab hosti selle käivitatud kohaliku protsessiga.
- **Streamable HTTP** võimaldab ühenduda kohaliku või kaugserveriga (lõpp-punkt tavaliselt
  `/mcp`).

Pärandvormingus HTTP+SSE (`/sse`) on aegunud. Mõned hostid toetavad seda endiselt vanemate
serverite puhul, kuid uued serverid peaksid kasutama Streamable HTTP-d.

---

## Levinud tõrkeotsing

### Server ei käivitu

1. **Testi esmalt serverit käsitsi:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Kontrolli käsu teed:**
   - Kasuta võimaluse korral absoluutseid teid
   - Veendu, et käivitatav fail on PATH-is

3. **Kontrolli sõltuvusi:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Server ühendub, kuid tööriistad ei tööta

1. **Kontrolli serveri logisid** - Enamikul hostidel on logimise suvandid
2. **Kontrolli tööriistade registreerimist** - Kasuta testimiseks MCP Inspectorit
3. **Kontrolli õigusi** - Mõned tööriistad vajavad juurdepääsu failidele/ja võrgule

### Keskkonnamuutujaid ei edastata

- Mõned hostid puhastavad keskkonnamuutujad
- Kasuta `env` seadistusvälja selgesõnaliselt
- Ära pane konfidentsiaalseid andmeid seadistusfailidesse (kasuta saladuste haldust)

---

## Turvalisuse parimad tavad

1. **Ära kunagi lisa API-võtmeid** seadistusfailidesse
2. **Kasuta keskkonnamuutujaid** konfidentsiaalsete andmete jaoks
3. **Piira serveri õigusi** ainult vajalikuga
4. **Vaata serveri kood üle** enne süsteemile juurdepääsu andmist
5. **Kasuta lubatud loendeid** failisüsteemile ja võrgule juurdepääsuks

## Kontrolli oma arusaamist

Miks tuleks server enne hostile lisamist üle vaadata? Serveri tööriistadel võib olla juurdepääs
failidele või võrkudele, kasutades sinu masinas antud õigusi.

## Kokkuvõte

MCP host ühendub iga serveriga kliendi kaudu. Vali transpordiviis, mida
mõlemad pooled toetavad, ja vaata enne ühenduse loomist üle serveri õigused.

---

## Mis järgmiseks?

Naase [õpiteele](../README.md#your-learning-path). Seotud
materjalide kohta vaata [MCP Inspectorit](../13-mcp-inspector/README.md),
[oma esimest serverit](../01-first-server/README.md)või
[edasijõudnute teemasid](../../05-AdvancedTopics/README.md).

---

## Lisaressursid

- [Claude Desktopi MCP dokumentatsioon](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [MCP-serverite kasutamine VS Code'is](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP spetsifikatsioon – transpordid](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursori MCP dokumentatsioon](https://cursor.com/docs/context/mcp)
- [Ametlik MCP-serverite register](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->