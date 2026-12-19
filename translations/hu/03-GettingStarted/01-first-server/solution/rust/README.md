# Első Rust-szerver

Ez a lecke a következő specifikációra épül: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ez a példa a hivatalos Rust SDK-t használja `rmcp` 3.12.1.

Futtass egy helyi Rust-szervert, amely egy összeadás eszközt tesz elérhetővé.

## Amit megtanulsz

Indítsd el a szervert stdio-n keresztül, és vizsgáld meg az eszközét.

## Előfeltételek

Használj Rust 1.100.1-et ((2024-es kiadás)); lásd [rustup](https://rustup.rs/). Az Inspector
parancsokhoz a [Node.js](https://nodejs.org/).
Az alábbi parancsokat ebből a könyvtárból futtasd.
Tekintsd át az [első szerverről szóló leckét](../../README.md).

## -1- Függőségek telepítése és a projekt felépítése

```bash
cargo build --locked
```

## -2- A példa futtatása

```bash
cargo run --locked
```

A szerver a stdio átvitelt használja, és a stdin-en várja a klienst. A Cargo esetleg
kiírja a buildinformációkat. A leállításához nyomd meg a `Ctrl+C` billentyűt.

## -3- A példa tesztelése

Futtasd az aritmetikai, a hivatalos SDK-klienssel végzett és a nyers protokollteszteket:

```bash
cargo test --locked
```

A kliens a `server/discover`, majd minden
kérésében `_meta`. Nincs szükség inicializálási kézfogásra. A tesztek azt is ellenőrzik, hogy
`resultType`, megjelenítik a lista gyorsítótárára vonatkozó jelzéseket, és elutasítják a nem támogatott protokollverziót.

### Az MCP Inspector 2.18.0 előkészítése

Az alábbi parancsok az
[Inspector 2.18.0 hivatalos forrásából készített CLI-t](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Ha a megfelelő npm-csomag nem érhető el a registryben, fordítsd le forrásból.
Egy külön tools könyvtárban futtasd:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

PowerShellben használd a [forrásból történő buildelési útmutatót](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
majd állítsd be a `$env:INSPECTOR_CLI = $inspector`Használd a `$env:INSPECTOR_CLI` helyett
a `"$INSPECTOR_CLI"` alább, és cserélj le minden, a sor végén álló `\` backticket egy backtickre.
Az Inspector parancsainak futtatása előtt térj vissza a Rust-példa könyvtárába.
Az Inspector szűri a szerver környezetét. Ha a Rust telepítése csak az adott munkamenetre vonatkozik, add tovább a
telepítés esetén add tovább a `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, valamint a
`CARGO_TARGET_DIR` is külön, ismételt `-e KEY=VALUE` opciókkal a `--`.

Az Inspector elindítja a szerver saját példányát, ezért nem kell futva hagynod azt, amelyet
a 2. lépésben indítottál el.

Az eszközök listázásához futtasd:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

A következőt kell látnod: `add` nevű eszközt, amelynek paraméterei: `a` és `b` szám típusú paraméterekkel.

Az eszköz meghívásához futtasd:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

A visszaadott eszköztartalomnak tartalmaznia kell a `3` értéket, és jeleznie kell, hogy nem történt eszközhiba.

Az Inspector az eszköztartalmat jeleníti meg, nem a teljes vezetéken továbbított burkot. A nyers
protokolltesztek külön ellenőrzik a `resultType: "complete"`értéket. A
`--protocol-era modern` opció a felfedezésen alapuló protokollt választja ki.

## Amit megtanultál

Tegyél elérhetővé egy típusos kalkulátorieszközt stdio-n keresztül, és fedezd fel egy
önálló MCP-kéréssel.

## Hibaelhárítás

Ha az Inspector nem tudja elindítani a szervert, ellenőrizd, hogy telepítve van-e a Rust és a Cargo,
illetve hogy a `cargo build --locked` sikeresen lefut-e ebben a könyvtárban.

## Ellenőrizd, hogy érted-e

Tovább kell futnia a 2. lépésben elindított szervernek? Nem. A bemutatott
Inspector-parancsok elindítják a saját szerverüket.

## Összefoglalás

Az Inspector elindítja a szervert, és stdio-n keresztül meghívja az összeadás eszközét.

## Mi következik?

Folytasd ezzel: [az első kliensed](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->