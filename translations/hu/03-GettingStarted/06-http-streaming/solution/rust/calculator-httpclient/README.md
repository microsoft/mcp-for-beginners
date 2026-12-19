# Rust Streamable HTTP-ügyfél

Ez a lecke a következő verzióhoz készült: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Futtasson egy Rust-klienst egy különálló, helyi számológépszerverrel.

## Amit megtanul

Fedezzen fel és hívjon meg egy MCP-eszközt Streamable HTTP-n keresztül.

## Előfeltételek

Használja a hivatalos Rust SDK-t `rmcp` 3.12.1-et és egy teljes tárolóklónt, amely tartalmazza
a testvérszervert.
Használja a Rust 1.100.1-et (2024-es kiadással).
Tekintse át a [Streamable HTTP-leckét](../../../README.md).

## -1- A Streamable HTTP-szerver elindítása

Ebben az ügyfélkönyvtárban nyisson meg egy terminált, és futtassa a következőt:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Hagyja nyitva a szerver terminálját. Nyisson meg egy másik terminált ebben az ügyfélkönyvtárban
a következő lépésekhez.

## -2- A függőségek telepítése és a projekt összeállítása

```bash
cargo build --locked
```

## -3- A példa futtatása

```bash
cargo run --locked
```

Az ügyfél felsorolja az `add` eszközt, és jelenti a következőt: `Result: 5`. A további felderítési
részletek a szervertől függenek.

Az alapértelmezett végpont: `http://127.0.0.1:8000/mcp`. Másik helyi szerver
megadásához adja át annak URL-jét: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Az ügyfél kifejezetten a felderítési módot választja. Az SDK minden kérésben elküldi a protokollverziót és az ügyfél képességeit
minden kéréshez tartozó `_meta`, valamint a szokásos
`Mcp-Method` és `Mcp-Name` fejléceket. Nincs inicializálási kézfogás, és nem használ munkamenet-azonosítót
.

## -4- A példa tesztelése

```bash
cargo test --locked
```

A teszt ezt az ügyfelet egy loopback tesztkörnyezettel futtatja, és ellenőrzi a tényleges
kérés metaadatait és fejléceit, a felderítést, a felsorolást és az összeadást.

## Amit megtanult

Eszközök felderítése és meghívása állapot nélküli Streamable HTTP-n keresztül.

## Hibaelhárítás

Ha az ügyfél nem tud csatlakozni, ellenőrizze, hogy a testvérszerver fut-e azon az
URL-en, amelyet megadott az ügyfélnek, és hogy a portot nem használja-e másik folyamat.

## Ellenőrizze, hogy megértette-e

Elindítja az HTTP-ügyfél a szervert? Nem. Indítsa el a szervert egy külön
terminálban, mielőtt futtatja az ügyfelet.

## Összefoglalás

Az ügyfél HTTP-n keresztül felderít és meghív egy számológépszervert.

## Mi következik?

Folytassa ezzel: [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->