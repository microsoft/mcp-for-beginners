# Több oda-vissza fordulós bemenet TypeScriptben

Ez a lecke a következőre épül: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ismerd meg a típusos elicitation-segédfüggvényeket, az aláírt állapotot, a kifejezett felhasználói bemenetet és az újrapróbálkozást
új azonosítóval. Olvasd el az [azonossági és visszajátszási határokat](../../README.md#protect-continuation-state).

## Előfeltételek és beállítás

A szabványos könyvtárat használó tesztfuttatóhoz a Node.js 26.14.0-s és a Python 3.13.17-es verzióját használd.
Ebben a könyvtárban:

```powershell
npm ci
npm run build
```

Moduláris kliens/szerver/alapcsomagjai a 2.4.0-s verzióhoz, a Node-adapter pedig a következő verzióhoz van rögzítve:
2.1.2, a Zod a 4.6.7-es, a TypeScript pedig a 6.0.3-as verzióhoz van rögzítve. A moduláris SDK támogatási alsó határa
2.0.0; ez a példa az újabb repócélverziót használja.

A `cross-spawn` felülbírálás az upstream 7.1.1-es kiadás commitjára rögzít
`f408280b07671b1c24d22c7282259016da80403a`, a repóban követett konvenció szerint,
a javított Windows-folyamatindítási függőséghez. Az npm ellenőrzi a
lockfile archívumának integritását; nincs szükség TLS-megkerülésre.

## Futtatás

```powershell
npm run client
```

A várt eredmény: `input_required: original request has ended`. Írd be `brief` amikor
a rendszer kéri. A `complete:` tartalomtömb a következőt tartalmazza: `brief note about MCP`.
Ismételd meg a következővel: `decline` vagy `cancel`; megjegyzés nélküli hibaeredményt kell kapnod.

HTTP használata esetén hagyd futni ezt a szervert:

```powershell
npm start -- --http
```

Egy másik terminálban:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Az interakció ugyanaz. Állítsd le a szervert a Ctrl+C billentyűkombinációval.

## Ellenőrzés

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Öt sikeres tesztre és a következőre számíts: `preview_note` eszköz. A tesztek elindítják, majd leállítják
a saját szervereiket. Az Inspector ellenőrzi a felderítést; az SDK-kliens tesztjei a teljes oda-vissza folyamatot ellenőrzik. Lásd:
a teljes oda-vissza folyamatot. Lásd: [API-források és bizonyítékok](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->