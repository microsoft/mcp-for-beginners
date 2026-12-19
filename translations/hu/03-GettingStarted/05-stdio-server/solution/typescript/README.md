# TypeScript stdio-kiszolgáló

Ez a lecke a következő specifikációhoz igazodik: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Futtass egy helyi MCP-kiszolgálót, amely szabványos bemeneten és kimeneten kommunikál.
A gazdagép alfolyamatként indítja el a kiszolgálót, és strukturált JSON-RPC-
kéréseket és válaszokat cserél ezeken az adatfolyamokon keresztül.

## Amit megtanulsz

Eszközök felderítése és meghívása stdio-átvitellel.

## Előfeltételek

Használd a Node.js 26.14.0 LTS-t és a moduláris SDK 2.4.0-s verzióját.
Ez a példa a következő [stdio-leckéhez kapcsolódik](../../README.md).

## Beállítás és futtatás

Ebből a könyvtárból:

```sh
npm ci
npm run build
npm run inspector
```

Válaszd ki az Inspectorban a modern protokollkorszakot. Csak CLI-vel végzett ellenőrzéshez:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Az eszközök listájában szerepel a(z) `add`, `multiply`, `get_greeting`, valamint a(z) `get_server_info`.
Például a(z) `add` esetén a(z) `a` értéke `2` , a(z) `b` értéke pedig `3` esetén ezt adja vissza:
`2 + 3 = 5`.

Ha a csomagregisztered nem találja az Inspector 2.18.0-t, használd a következő
[forrásból történő buildelési útmutatót](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
CLI-alapú alternatívaként.

Hívd meg a(z) `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, valamint a(z) `get_server_info()`.
`serveStdio(createServer)` kezeli a felderítést és a modern kérésburkokat
((az egyes kéréseket kísérő információkat)). Az SDK vezeték- `resultType`
és gyorsítótár-mezőket ad hozzá a válasz teljességének és újrafelhasználásának leírásához; a hívóknak nem kell
MCP-munkamenetet inicializálniuk. Az indítási diagnosztika az stderrre kerül, soha nem az stdoutra.

`npm start` JSON-RPC-bemenetre vár, és nem nyit HTTP-portot. Egy gazdagép
rendszerint maga indítja el ezt a folyamatot. Olyan gazdagépet használj, amely támogatja a `2026-07-28`
felderítést, és rögzítsd ezt a verziót ahelyett, hogy az SDK alapértelmezéséből indulnál ki.

## Hibaelhárítás

Ha az Inspector nem tudja elindítani a kiszolgálót, ellenőrizd, hogy a(z) `npm ci` és a(z) `npm run build`
sikeresen lefutott-e ebben a könyvtárban, mielőtt újrapróbálkozol.

## Ellenőrizd, hogy megértetted-e

Nyit-e a(z) `npm start` HTTP-portot? Nem. A kiszolgáló stdio-üzenetekre vár.

## Összefoglalás

Az MCP-gazdagép alfolyamatként indítja el a kiszolgálót, és stdio-n keresztül cserél üzeneteket.

## Mi következik?

Folytasd ezzel: [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->