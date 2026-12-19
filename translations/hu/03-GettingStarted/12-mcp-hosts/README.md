# Népszerű MCP-gazdaalkalmazások beállítása

Ez a lecke a következőre vonatkozik: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Kezdő; opcionális. **Becsült idő:** 45–90 perc, a
beállítás nélkül. **Előfeltétel:** [Az első szervered](../01-first-server/README.md).

**Opcionális útvonal:** Az [első szerveredtől](../01-first-server/README.md);
majd térj vissza [a tanulási útvonalhoz](../README.md#your-learning-path).

> [!NOTE]
> Az útmutató HTTP-példái a **Streamable HTTP** átvitelt használják, amely itt érhető el:
> a szerver `/mcp` végpontja (például `http://localhost:8080/mcp`). A
> régebbi HTTP+SSE-átvitel (`/sse` végpontja) az MCP specifikációjában elavulttá vált
> `2025-03-26`; csak olyan régi szerverekkel használd, amelyek még nem tértek át.
> A `localhost` példák csak helyi használatra valók. A távoli szerverekhez HTTPS és
> megfelelő hitelesítésre és jogosultságkezelésre van szükség.

Ez az útmutató bemutatja, hogyan konfigurálhatók és használhatók az MCP-szerverek népszerű AI-gazdaalkalmazásokkal.
Minden gazdaalkalmazás másképp konfigurálható. Ellenőrizd a dokumentációjában,
hogy támogatja-e a szerver protokolljának verzióját és funkcióit.

## Amit megtanulsz

Azonosítsd a gazdaalkalmazást és annak MCP-klienseit, válassz helyi vagy HTTP-kapcsolatot, és
kapcsolódás előtt tekintsd át a szerver által igényelt engedélyeket.

## Mi az az MCP-gazdaalkalmazás?

Az **MCP-gazdaalkalmazás** olyan AI-alkalmazás, amely minden egyes csatlakoztatott
szerverhez létrehoz egy MCP-klienst. A gazdaalkalmazás az általad használt felület; a kliensek
üzeneteket váltanak a szerverekkel, amelyek eszközöket és adatokat biztosítanak.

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

## Előfeltételek

- Egy MCP-szerver, amelyhez csatlakozhatsz (lásd: [3.1. modul – Első szerver](../01-first-server/README.md))
- A gazdaalkalmazás telepítve van a rendszereden
- Alapvető jártasság a JSON-konfigurációs fájlok kezelésében

---

## 1. Claude Desktop

**A Claude Desktop** az Anthropic hivatalos asztali alkalmazása, amely natívan támogatja az MCP-t.

### A Claude Desktop telepítése

1. Töltsd le a Claude Desktopot innen: [claude.ai/letöltés](https://claude.ai/download)
2. Telepítsd, majd jelentkezz be az Anthropic-fiókoddal

### A Claude Desktop konfigurálása

A Claude Desktop JSON-konfigurációs fájllal határozza meg az MCP-szervereket.
Az alábbi elérési utak és példában szereplő szervernevek helyőrzők; cseréld ki őket
a telepített szerverek parancsaira. Futtatás előtt ellenőrizd az egyes parancsokat.

**A konfigurációs fájl helye:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Példakonfiguráció:**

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

### Konfigurációs beállítások

| Mező | Leírás | Példa |
|-------|-------------|---------|
| `command` | A futtatandó végrehajtható fájl | `"python"`, `"node"`, `"npx"` |
| `args` | Parancssori argumentumok | `["-m", "my_server"]` |
| `env` | Környezeti változók | `{"API_KEY": "xxx"}` |
| `cwd` | Munkakönyvtár | `"/path/to/server"` |

> **Távoli szerverek:** `claude_desktop_config.json` helyi (stdio)
> szervereket indít el. Ha távoli Streamable HTTP-szerverhez szeretnéd csatlakoztatni a Claude Desktopot, nyisd meg a
> **Beállítások → Csatlakozók → Egyéni csatlakozó hozzáadása** menüpontot, és add meg a szerver
> `https://.../mcp` URL-címét. Lásd: [Csatlakozás távoli MCP-szerverekhez](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### A beállítás tesztelése

1. Mentsd a konfigurációs fájlt
2. Indítsd újra teljesen a Claude Desktopot (lépj ki, majd nyisd meg újra)
3. Nyiss új beszélgetést
4. Keresd a csatlakoztatott szervereket jelző 🔌 ikont
5. Kérd meg Claude-ot, hogy használja valamelyik eszközödet

### A Claude Desktop hibaelhárítása

**A szerver nem jelenik meg:**
- JSON-validátorral ellenőrizd a konfigurációs fájl szintaxisát
- Ellenőrizd, hogy helyes-e a parancs elérési útja
- Ellenőrizd a Claude Desktop naplóit: Súgó → Naplók megjelenítése

**A szerver indításkor összeomlik:**
- Először teszteld manuálisan a szervert a terminálban
- Ellenőrizd, hogy helyesen vannak-e beállítva a környezeti változók
- Győződj meg róla, hogy minden függőség telepítve van

---

## 2. VS Code a GitHub Copilottal

A VS Code a GitHub Copilot Chat bővítményein keresztül támogatja az MCP-t.

### A VS Code előfeltételei

1. A VS Code 1.99-es vagy újabb verziója telepítve
2. A GitHub Copilot bővítmény telepítve
3. A GitHub Copilot Chat bővítmény telepítve

### A VS Code konfigurálása

Új Copilot-munkamenethez kövesd a [VS Code-leckét,](../04-vscode/README.md)
és használd a Copilot natív konfigurációját. Az alábbi példák a régebbi,
szerkesztő által kezelt, elavult Local harness-formátumot használják; a jogosult meglévő
bejegyzések továbbíthatók a Copilotnak. Lásd a [konfigurációs referenciát](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
a különböző formátumokról és korlátozásokról.

**Régi munkaterület-konfiguráció** (`.vscode/mcp.json`):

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

Használd a `"type": "http"` Streamable HTTP-átvitelt használó szerverekhez, a `"type": "sse"` pedig csak azokhoz, amelyek még a régi HTTP+SSE-átvitelt használják.

**Régi felhasználói konfiguráció:** a szerkesztő által kezelt felhasználói bejegyzések ugyanazt a
`servers` formátumot használják, például:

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

Lásd: [MCP-szerverek használata a VS Code-ban](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) az összes lehetőségért.

### Az MCP használata a VS Code-ban

1. Nyiss meg egy csevegési munkamenetet, és válaszd ki a **Copilotot** a munkamenet céljaként.
2. Válaszd ki a **Eszközök konfigurálása** lehetőséget a csevegési beviteli mezőben az MCP-eszközök megtekintéséhez, illetve engedélyezéséhez vagy letiltásához
3. Használd természetes nyelven az eszközöket: „Számítsd ki, hogy 25 * 48 mennyi a számológéppel”

### A VS Code hibaelhárítása

**Az MCP-szerverek nem töltődnek be:**
- Ellenőrizd a Kimenet panel → „MCP” részt a hibanaplókért
- Ablak újratöltése: Ctrl+Shift+P → „Developer: Reload Window”
- Először ellenőrizd, hogy önállóan fut-e a szerver

---

## 3. Cursor

**A Cursor** egy AI-központú kódszerkesztő beépített MCP-támogatással.

### A Cursor telepítése

1. Töltsd le a Cursort innen: [cursor.com](https://cursor.com)
2. Telepítsd, majd jelentkezz be

### A Cursor konfigurálása

A Cursor a Claude Desktopéhoz hasonló konfigurációs formátumot használ.

**A konfigurációs fájl helye:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Példakonfiguráció:**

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

A `github` bejegyzés a GitHub hivatalos távoli MCP-szerverét használja ([github/github-mcp-server](https://github.com/github/github-mcp-server)); a régebbi `@modelcontextprotocol/server-github` npm-csomag archiválva van, és már nem tartják karban. `${env:GITHUB_PAT}` a környezetből olvassa be a GitHub személyes hozzáférési tokenjét, így az nem kerül a fájlba.

### Az MCP használata a Cursorban

1. Nyisd meg a Cursor AI-csevegését (Ctrl+L / Cmd+L)
2. Az MCP-eszközök automatikusan megjelennek a javaslatok között
3. Kérd meg az AI-t, hogy a csatlakoztatott szerverekkel hajtson végre feladatokat

---

## 4. Cline

**A Cline** egy nyílt forráskódú kódolóügynök, amely VS Code-bővítményként, JetBrains-bővítményként és parancssori eszközként fut. Mindegyik ugyanazt az MCP-támogatást használja. Az alábbi szakaszok a parancssori felületet ismertetik.

### A Cline telepítése

```bash
npm install -g cline
```

### A Cline konfigurálása

Először jelentkezz be, vagy konfigurálj egy modell-szolgáltatót:

```bash
cline auth
```

Interaktív varázslóval adj hozzá MCP-szervereket. stdio-szerver esetén a `--` utáni rész a parancs és annak argumentumai; távoli szervereknél átviteli módot és URL-címet kell megadni:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

A varázsló használatához interaktív terminálra van szükség (TTY).

### A Cline használata

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Lásd: `cline --help` és [cline.bot](https://cline.bot) az összes lehetőségért.

---

## 5. Windsurf

**A Windsurf** egy másik, MCP-t támogató, AI-alapú kódszerkesztő.

### A Windsurf konfigurálása

A Windsurf mostantól a Devin Desktop része, és megváltozott az MCP beállítása. Az MCP-szerverek egy `mcp_config.json` fájlban konfigurálhatók, akár egy projekthez (amelyet a verziókezelő-tárba mentenek,) akár a felhasználóhoz. A fájlok helyét és formátumát az [MCP-dokumentáció](https://docs.windsurf.com/windsurf/cascade/mcp)ismerteti. A stdio, Streamable HTTP és SSE átviteli módokat támogatja.

---

## Az átviteli módok összehasonlítása

Az átviteli módok és a protokollverziók támogatásáról tájékozódj a gazdaalkalmazás
aktuális dokumentációjában. Az MCP két szabványos átviteli módot határoz meg:

- **stdio** (standard bemenet/és kimenet) a gazdaalkalmazás és az általa elindított helyi folyamat között teremt kapcsolatot.
- **Streamable HTTP** helyi vagy távoli szerverhez is csatlakozhat (a végpont általában
  `/mcp`).

A régi HTTP+SSE (`/sse`) elavult. Néhány gazdaalkalmazás még támogatja a régebbi
szerverekhez, de az új szervereknek Streamable HTTP-t kell használniuk.

---

## Gyakori hibaelhárítás

### A szerver nem indul el

1. **Először teszteld manuálisan a szervert:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Ellenőrizd a parancs elérési útját:**
   - Ha lehet, használj abszolút elérési utakat
   - Győződj meg róla, hogy a végrehajtható fájl szerepel a PATH-ban

3. **Ellenőrizd a függőségeket:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### A szerver csatlakozik, de az eszközök nem működnek

1. **Ellenőrizd a szerver naplóit** - A legtöbb gazdaalkalmazásban vannak naplózási lehetőségek
2. **Ellenőrizd az eszközök regisztrációját** - Teszteld az MCP Inspectorral
3. **Ellenőrizd az engedélyeket** - Egyes eszközöknek fájl- és/hálózati hozzáférésre van szükségük

### A környezeti változók nem kerülnek átadásra

- Egyes gazdaalkalmazások megtisztítják a környezeti változókat
- Használd a `env` konfigurációs mezőt kifejezetten erre a célra
- Ne tárolj bizalmas adatokat a konfigurációs fájlokban (használj titokkezelő megoldást)

---

## Biztonsági bevált módszerek

1. **Soha ne véglegesíts API-kulcsokat** konfigurációs fájlokban
2. **Használj környezeti változókat** a bizalmas adatokhoz
3. **Korlátozd a szerver engedélyeit** a szükséges minimumra
4. **Ellenőrizd a szerver kódját** mielőtt hozzáférést adnál a rendszeredhez
5. **Használj engedélyezési listákat** a fájlrendszer- és hálózati hozzáféréshez

## Ellenőrizd a tudásodat

Miért kell ellenőrizni a szervert, mielőtt hozzáadod egy gazdaalkalmazáshoz? A szerver eszközei hozzáférhetnek
a gépeden megadott engedélyekkel elérhető fájlokhoz vagy hálózatokhoz.

## Összefoglalás

Az MCP-gazdaalkalmazás kliensen keresztül csatlakozik minden szerverhez. Válassz mindkét fél által
támogatott átviteli módot, és csatlakozás előtt ellenőrizd a szerver engedélyeit.

---

## Mi következik?

Térj vissza ide: [tanulási útvonal](../README.md#your-learning-path). Kapcsolódó
anyagok: [MCP Inspector,](../13-mcp-inspector/README.md),
[az első szervered](../01-first-server/README.md)vagy
[haladó témák](../../05-AdvancedTopics/README.md).

---

## További források

- [Claude Desktop MCP-dokumentáció](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [MCP-szerverek használata a VS Code-ban](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP-specifikáció – Átvitelek](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursor MCP-dokumentáció](https://cursor.com/docs/context/mcp)
- [Hivatalos MCP-szerverregiszter](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->