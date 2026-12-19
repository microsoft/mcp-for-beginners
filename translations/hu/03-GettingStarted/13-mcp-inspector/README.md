# Hibakeresés az MCP Inspectorral

Ez a lecke a következőket célozza: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Kezdő. **Becsült idő:** 30–45 perc, a beállítás nélkül.
**Előfeltétel:** [Az első szervered](../01-first-server/README.md) és
[Streamable HTTP](../06-http-streaming/README.md).

**Útvonal:** [Előző: Streamable HTTP](../06-http-streaming/README.md) |
[Következő: MCP-biztonság](../../02-Security/README.md).

> [!NOTE]
> Az útmutató hálózati példái a következőt használják: **Streamable HTTP** átvitelt
> (`--transport http`) és a szerver `/mcp` végpontját. A régebbi HTTP+SSE
> átvitel (`/sse` végpontját) elavulttá nyilvánították az MCP-specifikációban `2025-03-26`; csak
> `--transport sse` olyan régi szerverek tesztelésére használd, amelyek még nem tértek át.

Az **MCP Inspector** nélkülözhetetlen hibakereső eszköz, amellyel interaktívan tesztelheted és hibaelháríthatod az MCP-szervereidet anélkül, hogy teljes AI-gazdaalkalmazásra lenne szükséged. Gondolj rá úgy, mint az „MCP Postmanjére”: vizuális felületet biztosít kérések küldéséhez, válaszok megtekintéséhez és a szerver működésének megértéséhez.

## Amit megtanulsz

Csatlakoztasd az Inspectort egy szerverhez, vizsgáld meg az eszközeit és válaszait, és használd a hiba
részleteit a kérések hibaelhárításához.

## Miért használd az MCP Inspectort?

MCP-szerverek készítésekor gyakran találkozhatsz a következő kihívásokkal:

- **"Egyáltalán fut a szerverem?"** – Az Inspector megjeleníti a kapcsolat állapotát
- **"Helyesen vannak regisztrálva az eszközeim?"** – Az Inspector felsorolja az összes elérhető eszközt
- **"Milyen a válasz formátuma?"** – Az Inspector megjeleníti a teljes JSON-választ
- **"Miért nem működik ez az eszköz?"** – Az Inspector részletes hibaüzeneteket jelenít meg

## Előfeltételek

- Node.js 26.14.0 LTS (parancssori ellenőrzésekhez használjuk)
- npm (a Node.js része)
- Egy tesztelhető MCP-szerver (lásd: [3.1. modul – Első szerver](../01-first-server/README.md))

## Telepítés

Az Inspector 2.17.0 verzióját érinti egy [felsőbb szintű biztonsági figyelmeztetés](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Használd helyette a javított 2.18.0-s kiadást.

Ezekhez a parancsokhoz az Inspector 2.18.0-nak elérhetőnek kell lennie az npm-regisztrációs adatbázisodban.
Ha a regisztrációs adatbázis nem találja ezt a verziót, használd a
[forrásból történő buildelés útmutatóját](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
csak parancssori megoldásként, ahelyett hogy egy régebbi verzióval helyettesítenéd.

### 1. lehetőség: futtatás npx-szel (Gyors teszteléshez ajánlott)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### 2. lehetőség: globális telepítés

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### 3. lehetőség: hozzáadás a projekthez

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Add hozzá a következőhöz: `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Csatlakozás a szerverhez

Válaszd ki a protokoll korszakát **modern** a felületen. A CLI-parancsoknak tartalmazniuk kell a következőt:
`--protocol-era modern`; alkalmi célpont esetén az alapértelmezés a régi protokoll lehet.
A fenti, forrásból történő buildelési megoldás a CLI-t fedi le, nem a webes felületet.

Teljes helyi példáért kövesd a
[TypeScript-alapú első szerver útmutatóját](../01-first-server/solution/typescript/README.md):
telepítsd és buildeld, majd használd az Inspector CLI-parancsát az eszköz felsorolásához. `add`
Az alábbi parancsok helyőrző szerverútvonalakat használnak; cseréld le ezeket a saját szervered
útvonalaira.

### stdio-szerverek (Helyi folyamat)

Azoknál a szervereknél, amelyek szabványos bemeneten és/kimeneten keresztül kommunikálnak:

Az Inspector minimális környezettel indítja el a szervert, ezért a rendszerhéj változói
nem kerülnek át automatikusan. Csak nem érzékeny értékekhez használd a `-e` következőt.
Hitelesítő adatokat igénylő szerverekhez használj a környezetednek megfelelő
biztonságos hitelesítőadat-kezelési módszert ahelyett, hogy titkokat tennél az argumentumokba.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

A parancsargumentumok megjelenhetnek a folyamatlistákban és a rendszerhéj előzményeiben. Ne
adj meg valódi hitelesítő adatokat a parancssorban.

### Streamable HTTP-szerverek (Hálózat)

Futó HTTP-szolgáltatásként működő szerverek esetén:

1. Először indítsd el a szervert:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Indítsd el az Inspectort, és csatlakozz:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Az Inspector felületének áttekintése

A következő fogalmi ábra egy Inspector-munkamenetet szemléltet; nem
a jelenlegi felület pontos képernyőképe:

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

## Eszközök tesztelése

### Az elérhető eszközök felsorolása

A bemeneti séma leírja az eszköz által elfogadott paramétereket.

1. Kattints az **Eszközök** fülre
2. Az Inspector automatikusan meghívja a következőt: `tools/list`
3. Megjelenik az összes regisztrált eszköz, a következőkkel:
   - Eszköz neve
   - Leírás
   - Bemeneti séma (paraméterek)

### Eszköz meghívása

1. Válassz ki egy eszközt a listából
2. Töltsd ki az űrlap kötelező paramétereit
3. Kattints a **Eszköz futtatása**
4. Tekintsd meg a választ az eredménypanelen

**Példa: egy számológépeszköz tesztelése**

Ez csak szemléltető eredmény; a pontos szöveg a szervertől függ.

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

### Eszközhibák hibakeresése

Ha egy eszköz hibát jelez, az Inspector megjeleníti a következőket:

Az alábbi példa szemléltető protokollhiba. Egyes eszközhibák ehelyett
olyan eszközeredményt adnak vissza, amely tartalmazza a következőt: `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Gyakori hibakódok:
| Kód | Jelentés |
|------|---------|
| -32700 | Elemzési hiba (érvénytelen JSON) |
| -32600 | Érvénytelen kérés |
| -32601 | Nem található metódus |
| -32602 | Érvénytelen paraméterek |
| -32603 | Belső hiba |

---

## Erőforrások tesztelése

### Erőforrások felsorolása

Az URI azonosít egy erőforrást; a MIME-típusa leírja a tartalom jellegét, amelyet
visszaad, például `application/json`.

1. Kattints az **Erőforrások** fülre
2. Az Inspector meghívja a következőt: `resources/list`
3. A következőket fogod látni:
   - Erőforrás URI-k
   - Nevek és leírások
   - MIME-típusok

### Erőforrás olvasása

1. Válassz ki egy erőforrást
2. Kattints az **Erőforrás olvasása**
3. Tekintsd meg a visszaadott tartalmat

**Szemléltető kimenet:** A szerver erőforrása és tartalma eltérő lesz.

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

## Promptok tesztelése

### Promptok felsorolása

1. Kattints a **Promptok** fülre
2. Az Inspector meghívja a következőt: `prompts/list`
3. Tekintsd meg az elérhető prompt-sablonokat

### Prompt lekérése

1. Válassz ki egy promptot
2. Töltsd ki a szükséges argumentumokat
3. Kattints a **Prompt lekérése**
4. Tekintsd meg a megjelenített promptüzeneteket

---

## Üzenetnapló elemzése

Az üzenetnapló az MCP-protokoll üzeneteit jeleníti meg. `2026-07-28` nem rendelkezik
`initialize` kézfogással, és nem szükséges, hogy előbb kérés érkezzen. Minden szervernek kötelező
megvalósítania a következőt: `server/discover`; az ügyfél meghívhatja, vagy előbb küldhet egy szokásos
kérést, mivel minden kérés tartalmazza a saját verzióját és képességeit
a következőben: `_meta`.

Az alábbi két átirat **két érvényes sorrendre mutat példát**, nem pedig szabály arra,
hogy az Inspector vagy bármely más ügyfél hogyan jár el. Rövidítettek: az olvashatóság kedvéért kihagyják a
kötelező kérésmetaadatokat és -tartalmakat. Nyers kérésekhez használd a teljes
[kézi HTTP-példát](../08-testing/README.md#manual-testing) .

**A példa: ez az ügyfél először felderítést végez.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**B példa: ez az ügyfél kihagyja a felderítést.** `tools/list` az első modern
kérés, és sikeres:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

A `first-request-without-discovery` lépést a közös
[3.17-es vezetékes átirat](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ellenőrzi
a B példát egy valódi szerveren. Futtasd a következővel:
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Mire figyelj

- **Kérés/válasz párok**: Minden egyes `→` elemhez tartozzon megfelelő `←`
- **Hibaüzenetek**: Keresd a következőt: `"error"` a válaszokban
- **Időzítés**: A nagy eltérések teljesítményproblémákra utalhatnak
- **Protokollverzió**: Minden kérés `_meta` mezője a szerver által támogatott verziót jelöl; nem támogatott verzió esetén hiba `supportedVersions`érkezik `-32022`

---

## VS Code-integráció

Az Inspectort közvetlenül a VS Code-ból is futtathatod:

### A launch.json használata

Nyisd meg a lefordított [TypeScript-alapú első szervermintát](../01-first-server/solution/typescript/README.md)
VS Code-munkaterületként. Az alábbi konfigurációk az ő
`build/index.js`értékét használják; előbb buildeld a mintát.

Először hozz létre egy új, véletlenszerű `MCP_INSPECTOR_API_TOKEN` értéket a környezetben
amelyből a VS Code-ot elindítod. Például egy Node.js-t elérő rendszerhéjban:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

A VS Code-ot ebből a környezetből indítsd el, hogy a feladatok és az indítási konfiguráció
ugyanezt az értéket örököljék. Ne oszd meg a tokent.

Add hozzá a következőhöz: `.vscode/launch.json`:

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

### Feladatok használata

Add hozzá a következőhöz: `.vscode/tasks.json`:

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

A feladat és a böngésző ugyanazt, a környezetből származó tokent használja. A feladat kikapcsolja
az Inspector saját böngészőablakát; a `endsPattern` vár a webes
szolgáltatás készenléti üzenetére. Tartsd titokban a tokent és a helyi URL-t.

---

## Gyakori hibakeresési helyzetek

### 1. helyzet: a szerver nem csatlakozik

**Tünetek:** Az Inspector „Nincs csatlakoztatva” állapotot mutat, vagy a „Csatlakozás...” üzenetnél várakozik

**Ellenőrzőlista:**
1. ✅ Helyes a szerverparancs?
2. ✅ Minden függőség telepítve van?
3. ✅ A szerver útvonala abszolút, vagy az aktuális könyvtárhoz képest van megadva?
4. ✅ Be vannak állítva a szükséges környezeti változók?

**Hibakeresési lépések:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### 2. helyzet: az eszközök nem jelennek meg

**Tünetek:** Az Eszközök fül listája üres

**Lehetséges okok:**
1. Az eszközök nincsenek regisztrálva a szerver inicializálásakor
2. A szerver az indulás után összeomlott
3. `tools/list` az eszközkezelő üres tömböt ad vissza

**Hibakeresési lépések:**
1. Ellenőrizd az üzenetnaplóban a következőt: `tools/list` válasz
2. Adj naplózást az eszközregisztrációs kódhoz
3. Ellenőrizd, hogy `@mcp.tool()` dekorátorok jelen vannak-e (Python)

### 3. helyzet: az eszköz hibát ad vissza

**Tünetek:** Az eszközhívás hibaválaszt ad vissza

**Hibakeresési módszer:**
1. Olvasd el figyelmesen a hibaüzenetet
2. Ellenőrizd, hogy a paramétertípusok megfelelnek-e a sémának
3. Adj hozzá try/catch blokkot részletes hibaüzenetekkel
4. Ellenőrizd a szervernaplókban a veremnyomokat

**Továbbfejlesztett hibakezelési példa:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### 4. helyzet: az erőforrás tartalma üres

**Tünetek:** Az erőforrás visszatér, de a tartalma üres vagy null

**Ellenőrzőlista:**
1. ✅ A fájl elérési útja vagy URI-je helyes
2. ✅ A szervernek van jogosultsága az erőforrás olvasására
3. ✅ Az erőforrás tartalma megfelelően visszaadódik

---

## Az Inspector speciális funkciói

### Egyéni fejlécek (HTTP és SSE)

Ezek a parancsok helyőrző tokent használnak. Ne adj meg valódi hitelesítő adatokat a
parancssorban, ahol más folyamatok vagy a rendszerhéj előzményei felfedhetik őket.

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

### Veremnyomok az Inspector hibáihoz

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (vagy `DEBUG`) hatására az Inspector teljes veremnyomokat ír ki hiba esetén. Ha látni szeretnéd, mit csinál a szervered, nézd meg a szabványos hibakimenetét, amelyet az Inspector megjelenít a webes felületen, valamint az előzmények panel üzeneteit.

### Munkamenetek rögzítése

Az Inspector üzenetnaplókat tud exportálni későbbi elemzéshez:
1. Kattints az **Napló exportálása** lehetőségre az üzenetpanelen
2. Mentsd el a JSON-fájlt
3. Megosztás előtt távolítsd el a hitelesítő adatokat, tokeneket, személyes adatokat és egyéb
   érzékeny információkat a naplóból.

---

## Bevált módszerek

1. **Tesztelj korán és gyakran** – Használd az Inspectort fejlesztés közben, ne csak akkor, ha valami elromlik
2. **Kezdd egyszerűen** – Összetett eszközhívások előtt teszteld az alapvető kapcsolatot
3. **Ellenőrizd a sémát** – Sok hibát a paramétertípusok eltérése okoz
4. **Olvasd el a hibaüzeneteket** – Az MCP-hibák általában informatívak
5. **Tartsd nyitva az Inspectort** – Segít észrevenni a problémákat fejlesztés közben

---

## Összefoglalás

Az Inspector segít felfedezni és meghívni a szerver funkcióit, valamint megvizsgálni a
válaszokat. A lecke példáihoz használd a modern protokollmódot.

## Ellenőrizd, mit tanultál

1. Mit jelenít meg az Inspector az eszközök felsorolásakor?
2. Bizonyítja-e, hogy egy távoli telepítés biztonságos, ha egy helyi eszközhívás sikeres?

Az eszközlista leírja a szerver elérhető eszközeit. A sikeres hívás segít
ellenőrizni a működést, de nem bizonyítja egy távoli telepítés biztonságosságát.

## Mi következik?

Folytasd a következővel: [MCP-biztonság](../../02-Security/README.md). Ezután haladj végig a
[egyszerű hitelesítésen](../11-simple-auth/README.md),
[OAuthon](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), majd a
[Microsoft Entra biztonságán](../../05-AdvancedTopics/mcp-security-entra/README.md).
Ezt követően térj vissza a [teszteléshez](../08-testing/README.md) és a
[telepítéshez](../09-deployment/README.md).

---

## További források

- [MCP Inspector GitHub-tárház](https://github.com/modelcontextprotocol/inspector)
- [MCP-specifikáció – protokollüzenetek](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0 specifikáció](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->