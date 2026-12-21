# VS Code-konfigurációs példa

Ez a lecke a következőt célozza: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Állíts be egy helyi kiszolgálót a Copilothoz a VS Code-ban, majd hasonlítsd össze az örökölt
szerkesztő által kezelt konfigurációs formátummal.

## Amit megtanulsz

Adj hozzá egy stdio-kiszolgálót, és ellenőrizd egy eszközhívás eredményét.

## Előfeltételek

Használd a Copilotot tartalmazó VS Code-ot és a [TypeScript első kiszolgálót](../../01-first-server/solution/typescript/README.md)
amelyet egy teljes tárolóklónban hoztál létre.

## A Copilot jelenlegi beállítása

Hozd létre a [TypeScript első kiszolgálót](../../01-first-server/solution/typescript/README.md).
Egy Copilot-munkamenetben futtasd a **MCP: Add Server**, parancsot, majd válaszd a **Command (stdio)**,
lehetőséget, és add meg a `node` értéket, amelyet a lefordított fájl abszolút elérési útja követ `build/index.js`.
Nevezd el `hello-mcp` néven, majd válaszd a **Global** > **Copilot Global**. Kérd meg a Copilotot,
hogy használja a `add` eszközét, majd ellenőrizd az eredményt. A teljes folyamatot lásd a [leckében](../README.md)
.

## Örökölt konfigurációs példa

Az alábbi konfiguráció egy régebbi, szerkesztő által kezelt példa az elavult
Local harnesshez. A megfelelő bejegyzések továbbíthatók a Copilotnak, de a
helyi specifikus beviteli prompt a .NET-példában nem továbbítható. Lásd a
[konfigurációs referenciát](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
mielőtt újra felhasználnád.

### Örökölt, szerkesztő által kezelt mcp.json

Íme egy referenciaként használható fájl, a [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Másold be egy olyan `.vscode` munkaterületi mappába, amelyet megnyitsz a VS Code-ban.

Szükség szerint módosítsd a kiszolgáló bejegyzését úgy, hogy a saját kiszolgálódra mutasson, beleértve a futtatásához szükséges teljes parancsot is. Használj abszolút elérési utat, vagy `${workspaceFolder}`: például a relatív elérési út `build/index.js` csak akkor működik, ha a megnyitott munkaterület maga a kiszolgáló mappája.

A fent hivatkozott példafájlban a kiszolgáló bejegyzése így néz ki. Feltételezi, hogy ezt a tárolót nyitottad meg munkaterületként, és a TypeScript-kiszolgálót innen indítja el: [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), ezért először fordítsd le ezt a kiszolgálót:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

Előfordulhat, hogy meg kell adnod a GitHub-tároló gyökérmappáját, amely a paranccsal kérhető le: `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

A node.js-bejegyzés a következő futtatásának felel meg: `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. A .NET-bejegyzés ezzel is működik: `${workspaceFolder}` helyett `${input:repository-root}` ha a tárolót nyitottad meg munkaterületként.

- Módosítsd ezt a kiszolgálóbejegyzést a kiszolgálófájl helyének megfelelően, vagy úgy, hogy a választott futtatókörnyezettől és a kiszolgáló helyétől függően szükséges legyen a kiszolgáló elindításához.

## Az örökölt kiszolgáló funkcióinak használata

- Kattints a `play` ikonra, miután hozzáadtad a *mcp.json* fájlt a *.vscode* mappához.

    Figyeld meg, hogy az eszköztár ikonja megváltozik, és több eszköz válik elérhetővé. Az eszköztár ikonja a GitHub Copilot csevegőmezője fölött található.

## Eszköz futtatása az örökölt felületen

- Írj a csevegőablakba egy olyan promptot, amely megfelel az eszköz leírásának. Például az eszköz aktiválásához `add` írj valami ilyesmit: „adj hozzá 3-at a 20-hoz”.

    Ekkor egy, az eszköz futtatására szolgáló elemnek kell megjelennie a csevegőmező fölött, amelyet az alábbi ábrán láthatsz:

    ![A korábbi csevegőfelület jóváhagyást kér az összeadás eszköz futtatásához.](../../../../../translated_images/hu/vscode-agent.d5a0e0b897331060.webp)

    Az eszköz kiválasztásakor egy számnak, a „23”-nak kell megjelennie eredményként, ha a korábban említett promptot használtad.

## Hibaelhárítás

Ha a Copilot nem tudja elindítani a kiszolgálót, ellenőrizd, hogy lefordítottad-e a kiszolgálót, és hogy a
beállított abszolút elérési út erre mutat-e: `build/index.js`.

## Ellenőrizd, hogy megértetted-e

Mire utal a `${workspaceFolder}` az örökölt, szerkesztő által kezelt példában? Ez az a
mappa, amelyet megnyitottál a VS Code-ban, ezért a kiszolgáló elérési útjának ehhez a
mappához képest relatívnak kell lennie. A natív Copilot-konfiguráció más formátumot használ.

## Összefoglalás

A Copilot jelenlegi beállítása és az örökölt, szerkesztő által kezelt konfiguráció különböző
formátumot használ a kiszolgáló regisztrálásához.

## Következő lépés

Folytasd a [stdio-átvitellel](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->