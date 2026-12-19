# A példa futtatása

Ez a lecke a következő specifikációhoz igazodik: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Futtass egy olyan klienst, amely elindít egy helyi MCP-kiszolgálót, és kommunikál vele.

## Amit megtanulsz

Prompt lekérése, erőforrás beolvasása és eszköz meghívása.

## Előfeltételek

Szükséged van [Node.js](https://nodejs.org/) 26.14.0 LTS-re. Használj támogatott LTS-kiadást.
Ez a példa a [kliensleckét](../../README.md).
Az alábbi parancsokat ebből a könyvtárból futtasd.

## -1- A függőségek telepítése

```bash
npm ci
```

## -2- A példa összeállítása

```bash
npm run build
```

Ez lefordítja a kiszolgálót (`src/index.ts`) és az ügyfelet (`src/client.ts`)
a következőbe: `build/`.

## -3- Az ügyfél futtatása

```sh
npm run client
```

Az ügyfél a szabványos bemeneten és kimeneten keresztül indítja el a kiszolgálót ((stdio)), ezért nem
kell külön kiszolgálóterminál. Lekér egy promptot (egy újrafelhasználható üzenetet),
felsorolja az erőforrás-sablonokat (az erőforrás-címek mintáit), beolvassa az
`greeting://hello` erőforrást, meghívja az `add` eszközt, majd kilép.

Az alábbihoz hasonló eredményt kell látnod:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Az eszköz eredménye további metaadatokat is tartalmazhat.

## Hibaelhárítás

Ha az ügyfél nem találja a kiszolgálót, először futtasd `npm ci` és `npm run build` ebben a
könyvtárban. Az ügyfél elindítja `build/index.js` saját magát.

## Ellenőrizd, hogy megértetted-e

Szükséged van külön kiszolgálóterminálra? Nem. Az ügyfél indítja el a stdio-kiszolgálót.

## Összefoglalás

Az ügyfél elindít egy kiszolgálót, használja annak promptját, erőforrását és eszközét, majd bezárja.

## Mi következik?

Folytasd a [LLM-kliensleckével](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->