# Rust Streamable HTTP-kiszolgáló

Ez a lecke a következő specifikációt veszi alapul: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Futtasson helyben egy Rust-számológépkiszolgálót Streamable HTTP-n keresztül.

## Amit megtanul

Eszköz kiszolgálása és tesztelése HTTP-n keresztül.

## Előfeltételek

Használja a hivatalos Rust SDK-t `rmcp` 3.12.1-et és a Node.js-t az Inspectorhoz.
Használja a Rust 1.100.1-et (2024-es kiadással).
Az alábbi parancsokat ebből a könyvtárból futtassa.
Tekintse át a következőt: [Streamable HTTP-lecke](../../../README.md).

## -1- A függőségek telepítése és a projekt összeállítása

```bash
cargo build --locked
```

## -2- A minta futtatása

```bash
cargo run --locked
```

A kiszolgáló ezen figyel `http://127.0.0.1:8000` és MCP-t szolgál ki Streamable HTTP-n keresztül
a következő címen: `/mcp`. Készítse elő a forrásból összeállított Inspector 2.18.0 CLI-t az itt leírtak szerint:
[az első kiszolgálóra vonatkozó útmutató](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
majd tesztelje modern protokollmódban:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Az eszközhívás szöveget ad vissza `6` a következővel `isError: false`. PowerShellben használja a következőt:
`$env:INSPECTOR_CLI` a következő helyett: `"$INSPECTOR_CLI"` és minden záró
`\` karaktert cseréljen backtickre.

Ez helyi, hitelesítés nélküli tanulási példa, nem éles környezetbe szánt telepítés.
Kizárólag a loopback interfészhez kötődik, és ellenőrzi a `Host` fejlécet. Az ilyen fejlécet tartalmazó böngészőkéréseket
`Origin` elutasítja; a fejlécet nem tartalmazó parancssori kliensek `Origin` használata engedélyezett.

Minden kérés a saját protokollkontextusát a `_meta` és a szabványos
`Mcp-Method` fejlécben küldi el (`Mcp-Name` az eszközhívásokhoz). A kiszolgáló állapot nélküli
válaszokat használ, nem inicializálási kézfogást, munkamenet-azonosítókat vagy GET-eseményfolyamot.

## -3- A minta tesztelése

```bash
cargo test --locked
```

A tesztek egy szabad loopback porthoz kötődnek, és az adatfelderítést, a listázást és az összeadást tesztelik
a hivatalos Rust-klienssel és nyers HTTP-kérésekkel. Ellenőrzik az eredménytípusokat,
a lista gyorsítótárazási jelzéseit, a nem támogatott verziókat, az elutasított böngésző-eredeteket és gazdagépeket,
valamint azt, hogy nincs munkamenet-azonosító és GET-végpont.

## Amit megtanult

Számológépeszköz kiszolgálása állapot nélküli Streamable HTTP-n keresztül, kérésenkénti kontextussal.

## Hibaelhárítás

Ha az Inspector nem tud csatlakozni, ellenőrizze, hogy a kiszolgáló fut-e a 8000-es porton, és
hogy más folyamat nem használja-e ezt a portot.

## Ellenőrizze, mit tanult

Éles környezetbe szánt telepítés a loopback kiszolgáló? Nem. Nem hitelesíti a hívókat,
és helyi tanulásra szolgál.

## Összefoglalás

A kiszolgáló HTTP-n keresztül egy helyi, hitelesítés nélküli összeadó eszközt tesz elérhetővé.

## Mi következik?

Folytassa ezzel: [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->