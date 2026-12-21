# Rust-számológép-kliens

Ez a lecke az [MCP 2026-07-28-as specifikációra összpontosít](https://modelcontextprotocol.io/specification/2026-07-28).

Ez a példa a hivatalos Rust SDK-t használja `rmcp` 3.12.1.

Indíts el egy klienst, amely egy helyi Rust-számológép-kiszolgálót indít.

## Amit megtanulsz

Fedezd fel a kiszolgálót, és hívd meg az összeadási eszközét stdio-n keresztül.

## Előfeltételek

Használj Rust 1.100.1-et (2024-es kiadás). Ez a kliens elindítja az
[első Rust-kiszolgálót](../../../01-first-server/solution/rust/README.md) a következővel:
`cargo run --quiet --locked`; .NET-telepítésre nincs szükség.
Klónozd le a teljes tárolót, és a parancsokat ebből a könyvtárból futtasd.
Tekintsd át az [első kliensről szóló leckét](../../README.md).

## -1- Függőségek telepítése és a projekt összeállítása

```bash
cargo build --locked
```

## -2- A példa futtatása

```bash
cargo run --locked
```

Nem kell saját kezűleg elindítanod a kiszolgálót. A kliens felsorolja az `add` eszközt
és jelenti a `Result: 5`; a kiszolgáló naplói az stderr kimeneten is megjelennek. A felderítés egyéb
részletei a kiszolgálótól függenek.

A kliens kifejezetten a felderítési módot választja az SDK örökölt
inicializálási módja helyett. Minden kérés tartalmazza a verzióját és a kliens képességeit;
a kiszolgáló elutasítja a nem támogatott verziókat.

## -3- A példa tesztelése

```bash
cargo test --locked
```

A gyorsellenőrző teszt elindítja ezt a klienst, amely felderíti a valódi Rust-kiszolgálót, felsorolja az
eszközeit, és meghívja az `add`.

## Amit megtanultál

Indíts el egy gyermekfolyamatként futó kiszolgálót, és használd a felderítést, az eszközök felsorolását és az eszközhívásokat
stdio-n keresztül.

## Hibaelhárítás

Ha a kliens nem tudja elindítani a kiszolgálót, ellenőrizd, hogy a Rust és a Cargo elérhető-e,
és hogy a tárolóklónod tartalmazza-e az első kiszolgálóhoz tartozó megoldást.

## Ellenőrizd, hogy megértetted-e

Külön kell elindítanod a kiszolgálót? Nem. A kliens gyermekfolyamatként
indítja el.

## Összefoglalás

A kliens elindít egy Rust-kiszolgálót, és meghívja az összeadási eszközét.

## Mi következik?

Folytasd az [LLM-kliensről szóló leckével](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->