# Állapotmentes mag TypeScriptben

Ez a lecke a [MCP 2026-07-28-as specifikációját](https://modelcontextprotocol.io/specification/2026-07-28).

Ismerje meg a modern egyeztetést, a hívásonkénti metaadatokat, az explicit kezelőket és a körkörös
útválasztást. Olvassa el a [leckét és a csak helyi használatra vonatkozó identitásfigyelmeztetést](../../README.md)
mielőtt HTTP-módban futtatná.

## Előfeltételek és beállítás

A szabványos könyvtárat használó tesztfuttatóhoz a Node.js 26.14.0-s és a Python 3.13.17-es verzióját használja.
Ebben a könyvtárban:

```powershell
npm ci
npm run build
```

Moduláris kliens/kiszolgáló/magcsomagjai a 2.4.0-s verzióra vannak rögzítve, a Node-adapter pedig a
2.1.2-es, a Zod a 4.6.7-es, a TypeScript pedig a 6.0.3-as verzióra. A moduláris SDK támogatott legalacsonyabb verziója
a 2.0.0-s; a példa az újabb repository-célt használja.

A `cross-spawn` felülírás a upstream 7.1.1-es kiadás commitját rögzíti
`f408280b07671b1c24d22c7282259016da80403a`, a repository konvencióját követve
a javított Windows-folyamatindítási függőséghez. Az npm ellenőrzi a
lockfile-archívum integritását; nincs szükség TLS-ellenőrzés megkerülésére.

## Futtatás

```powershell
npm run client
```

A kliens egy valódi STDIO-kiszolgálón próbálja ki a csak modern módot támogató automatikus egyeztetést.
A felfedezési eredményeket, a két eszköz nevét és egy eredményt várjon, amely tartalmazza ezt: `guide`.

HTTP-módhoz hagyja futni ezt a kiszolgálót:

```powershell
npm start -- --http
```

Egy másik terminálban:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Ezt várja: `guide` az eredményben. A tesztek ellenőrzik, hogy a visszaadott replika különbözik-e
a létrehozáskor kapott replikától. Állítsa le a kiszolgálót a Ctrl+C billentyűkombinációval.

## Ellenőrzés

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Öt sikeres tesztet várjon ettől: `test_protocol.py`, majd egy sikeres tesztet ettől:
a közös `test_transcript.py`része, valamint két felsorolt eszköz. A tesztek elindítják és leállítják
a saját kiszolgálóikat. Az API eredetéről és a bizonyítékok korlátairól a [leckében](../../README.md#inspector-and-source-provenance).

## Miért burkolja be a kiszolgáló a STDIO-átvitelt?

A specifikáció szerint a kiszolgáló **KÖTELES** válaszolni egy olyan kérésre, amelynek protokollverzióját
nem implementálja, a következő hibával: `UnsupportedProtocolVersionError` (`-32022`), és azt is előírja, hogy
minden egyes kérést külön-külön fogadjon el vagy utasítson el
([Protokollverzió-egyeztetés](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
Az SDK 2.4.0-s verziójának `serveStdio` csak a kapcsolat megnyitásakor ellenőrzi a verziót.
Az első modern kérés után ellenőrzés nélkül továbbítja a későbbi kéréseket.

`server.ts` ezért egy kis `VersionCheckedStdio` átvitelt ad át a
`serveStdio`következőt adja vissza: `-32022` minden olyan kérésre, amely nem támogatott verziót jelez
verziót, a többit pedig továbbítja. A közös átirat
`unsupported-version` lépése enélkül meghiúsul. A HTTP-kezelő már minden
kérést ellenőriz, ezért nincs szüksége burkolóra. A
[TypeScript-migrációs kártya](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
részletesen ismerteti ezeket.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->