# A példa futtatása

Ez az útmutató a következőhöz készült: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Amit megtudhatsz

Indíts el egy szervert, és vizsgáld meg az eszközét, az erőforrását és a promptját.

## Előfeltételek

Szükséged van a [Node.js](https://nodejs.org/) 26.14.0 LTS-verziójára, amely tartalmazza a `npm` és `npx`. Használj támogatott LTS-kiadást.
Ez a példa az [első szerveredhez](../../README.md). Egy
összeadó eszközt, egy üdvözlő erőforrást és egy kódellenőrző promptot biztosít. Futtasd a parancsokat
az alábbiakban ebből a könyvtárból.

## Fogalmak

Egy eszköz műveletet hajt végre, egy erőforrás adatokat biztosít, egy prompt pedig
újrafelhasználható üzenetet ad. A stdio az MCP-üzeneteket egy folyamat szabványos
bemenetén és kimenetén továbbítja.

## -1- Függőségek telepítése

```bash
npm ci
```

## -2- A példa összeállítása

```bash
npm run build
```

Ez lefordítja a `src/index.ts` -ba `build/index.js`.

## -3- A példa futtatása

```bash
npm start
```

A szerver a stdio átvitelt használja, ezért nem ír ki semmit, és a stdin-en várja az ügyfelet. A leállításához nyomd meg a `Ctrl+C` billentyűt.

## -4- A példa tesztelése

Nem kell futva hagynod a 3. lépésben elindított szervert: az Inspector elindítja a saját példányát. Futtasd a következő parancsot:

```bash
npm run inspector
```

Ezzel el kell indulnia egy webszervernek, amelynek vizuális felületén tesztelheted a példát.

Miután a szerver csatlakozott:

- próbáld meg kilistázni az eszközöket, és futtasd a `add`-t 2 és 4 argumentummal; az eredményben a 6-ot kell látnod.
- lépj az erőforrások és erőforrás-sablonok részhez, majd válaszd ki a `greeting`-t; írj be egy nevet, és meg kell jelennie egy üdvözlésnek a megadott névvel.
- lépj a promptokhoz, és válaszd ki a `review-code`-t; írj be némi kódot, és meg kell jelennie egy, a kód ellenőrzésére kérő promptnak.

### Tesztelés CLI-módban

Az általad elindított Inspector egy Node.js-alkalmazás. CLI-módban is elindíthatod a következő parancs futtatásával:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Ez kilistázza a szerver eszközeit. A kimenet tartalmaz egy `add` eszközt, amelynek numerikus
`a` és `b` bemenetei vannak, az alábbihoz hasonlóan; további metaadatok is megjelenhetnek:

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

Eszköz meghívásához írd be:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

A visszaadott szöveg tartalmazza a `3`-t, az alábbihoz hasonlóan; további metaadatok
is megjelenhetnek:

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

Az üdvözlő erőforrás beolvasásához írd be:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

A visszaadott tartalom egy üdvözlést tartalmaz, az alábbihoz hasonlóan; további
metaadatok is megjelenhetnek:

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> További információ a következőről: [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Hibaelhárítás

Ha az npm-regiszterben nem található az Inspector 2.18.0, használd a
[forrásból történő összeállításra vonatkozó útmutatót](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
a CLI összeállításához. A forrásból összeállított CLI különálló a webes felülettől.

## Ellenőrizd, mit tanultál

Az Inspector futásban igényli a 3. lépésben elindított szervert? Nem. Az Inspector
elindítja a saját szerverét.

## Összefoglalás

A szerver egy eszközt, egy erőforrás-sablont és egy promptot tesz elérhetővé stdio-n keresztül.

## Mi következik?

Folytasd ezzel: [az első kliensed](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->