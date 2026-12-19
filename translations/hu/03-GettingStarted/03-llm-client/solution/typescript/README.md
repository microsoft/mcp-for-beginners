# A példa futtatása

Ez a lecke a következőt célozza meg: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ez az ügyfél egy nagy nyelvi modellt (LLM) használ egy szolgáltatótól: felsorolja az
MCP-kiszolgáló eszközeit, átadja őket a modellnek, majd meghívja a modell által kiválasztott eszközt.

## Amit megtanul

MCP-eszközdefiníciók átadása egy modellnek, majd az általa kiválasztott eszköz végrehajtása.

## Előfeltételek

Szüksége lesz a következőkre: [Node.js](https://nodejs.org/) 26.14.0 LTS és egy modelltelepítés a következőben:
Microsoft Foundry (Azure OpenAI). Használjon támogatott Node.js LTS-kiadást.
Az alábbi parancsokat ebből a könyvtárból futtassa. A szolgáltató felé indított kérések költségekkel járhatnak.

## -1- A függőségek telepítése

```bash
npm ci
```

## -2- A Microsoft Foundry konfigurálása

Offline ellenőrzéshez futtassa a következőt: `npm test`. Ez lefordítja a mintát, és helyettesíti a modell
localhoston futó végpontját, valamint teszteli a jóváhagyást és a nem interaktív elutasítást. Ez
nem ellenőrzi az élő Microsoft Foundry-telepítést.

Telepítsen egy aktív modellt, például a következőt: `gpt-5.1` a Microsoft Foundryban, majd állítsa be a következőket:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

PowerShellben ugyanazokat az értékeket az alábbi módon állíthatja be:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Cserélje ki a helyőrzőket a saját értékeire. `AZURE_OPENAI_DEPLOYMENT` a
telepítés neve, amely eltérhet a modell nevétől. Ne véglegesítsen kulcsokat.
A szolgáltató megkapja a promptot és az eszközök leírását. Használjon nem érzékeny
példákat, és tekintse át a szolgáltató adatkezelési irányelveit.

## -3- A minta lefordítása

```bash
npm run build
```

## -4- Az ügyfél futtatása

```sh
npm run client
```

Az ügyfél elindítja a kiszolgálót (`build/index.js`) szabványos bemeneten és
kimeneten (stdio) keresztül, majd kilép, amikor végzett. Ehhez hasonló eredményt kell látnia:
Ha a modell eszközt választ, ellenőrizze az eszköz nevét és argumentumait, majd írja be `y` a
jóváhagyásához. Elutasítás vagy nem interaktív bemenet esetén a művelet biztonságosan meghiúsul. Előfordulhat, hogy a modell
eszköz kiválasztása nélkül válaszol.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Ez a minta kiírja az eszköz eredményét, de nem küldi vissza azt a
modellnek végső válasz készítéséhez. A naplók tartalmazzák az eszköz argumentumait és eredményeit, ezért használjon
nem érzékeny bemeneteket, és megosztás előtt tekintse át a naplókat.

## Hibaelhárítás

Ha az ügyfél azt jelzi, hogy `AZURE_OPENAI_ENDPOINT` és
`AZURE_OPENAI_API_KEY` kötelező, állítsa be mindkettőt abban a terminálban, ahol futtatja
az ügyfelet. Ha a telepítés nem található, ellenőrizze a végpontot és az
`AZURE_OPENAI_DEPLOYMENT` értéket a Foundry-telepítésben.

## Ellenőrizze, mit tanult

Bizonyítja az offline teszt, hogy működik a Foundry-telepítése? Nem. A teszt helyettesíti a
modellvégpontot, és nem ellenőrzi a felhőbeli jogosultságokat.

## Összefoglalás

A modell választ ki egy eszközt, az MCP-ügyfél pedig végrehajtja azt.

## Következő lépés

Folytassa a következővel: [kiszolgáló használata a VS Code-ban](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->