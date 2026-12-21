# Állapotmentes mag Rustban

> Ez a lecke a következőt célozza meg: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ismerje meg a felfedezést, a hívásonkénti metaadatokat, az explicit kezelőket és a replikák közötti
engedélyezést a hivatalos Rust SDK-val (`rmcp`). Olvassa el a(z)
[lecke és a csak helyi identitásokra vonatkozó figyelmeztetés](../../README.md) részt a HTTP
mód futtatása előtt. Ez a port ugyanazokat az eszközöket, vezetékszintű viselkedést és teszteket tartalmazza, mint a Python-,
TypeScript- és C# megoldások.

## Előfeltételek és beállítás

Használja a Rust 1.100.1-es verzióját ((2024-es kiadás, `rust-version = "1.100"`)). A crate rögzíti a(z)
`rmcp = "=3.12.1"`; `Cargo.lock` értékét, ezért mindig adja meg a(z) `--locked`paramétert. Ebben
a könyvtárban:

```powershell
cargo build --locked
```

A kliens futtatása előtt fordítsa le: elindítja a mellette lévő `server` binárist a(z)
ugyanabból a `target` mappából. Python 3.13.17 és `mcp==2.3.0` csak a
megosztott protokolltesztekhez szükséges a(z) [Ellenőrzés](#verify).

## Futtassa

```powershell
cargo run --locked --quiet --bin client
```

Várt kimenet:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

HTTP esetén hagyja futva ezt a szervert. Kiírja a(z)
`{"url":"http://127.0.0.1:8017/mcp"}`értéket; adja meg a(z) `--port 0` paramétert egy ideiglenes port használatához.

```powershell
cargo run --locked --quiet --bin server -- --http
```

Egy másik terminálban:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Ugyanezeket a sorokat várja, kivéve, hogy `Created on A; continued on B` (a sorrend
fordított)is lehet. Állítsa le a szervert a Ctrl+C billentyűkombinációval.

## Ellenőrzés

Futtassa ezeket ebből a mappából, miután `cargo build --locked`. macOS vagy Linux rendszeren
használja a(z) `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

A várt eredmény: `4 passed` (egységteszt) és `2 passed` (`tests/wire.rs`) a Cargótól származó, öt
sikeres protokollteszt, egy sikeres átiratteszt, (kilenc vezetékszintű lépés)és két
felsorolt eszköz. Az `tools/call` eredmény tartalmaz egy `basket_id` értéket és egy
`"replica": "stdio"`.

Irányítsa a Python-tesztfuttatókat a lefordított binárisra, ne a(z) `cargo run`értékre. Minden tesztfuttató
15 másodpercet vár válaszonként, és a hideg `cargo run` fordítási idő is beleszámít
ebbe a várakozási időbe.

## Mit tesz és mit nem tesz itt az rmcp

Az rmcp 3.12.1 az alábbiakat biztosítja, a mintában nincs szükség további kódra:

- `server/discover` és kérésenkénti `_meta` ellenőrzéseket. Nem támogatott verzió esetén
  a következő értéket adja vissza: `-32022`; hiányzó metaadatok esetén a következőt adja vissza: `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, gyorsítótárra vonatkozó tippeket tartalmazó mezőket és `Mcp-Method`/`Mcp-Name`
  fejléc-ellenőrzést (`-32020`).
- A kliens életciklusát, a kérésenkénti metaadatokat, az MRTR-fordulókat a(z)
  `RunningService::call_tool`értékben, valamint a szabványos HTTP-fejléceket.
- A loopback `Host` és a(z) `Origin` ellenőrzéseket; csak a(z) `localhost` és a(z) `127.0.0.1` origin fejlécek
  elfogadottak HTTP használatakor.

Ez a minta a következőket valósítja meg:

- **Eszközök sorrendje.** `ToolRouter::list_all()` név szerint rendezi az eszközöket
  (`handler/server/router/tool.rs`), ezért a(z) `list_tools` kézzel van megadva, hogy a(z)
  `create_basket` érték a(z) `add_document`előtt szerepeljen. Beállítja a(z) `ttlMs: 0` és a(z)
  `cacheScope: "private"`.
- **Szándékosan végrehajtott `1900-01-01` próba.** STDIO-n keresztül a kliens felülírja a(z)
  `_meta` értéket egy kéréshez, a következőre: `PeerRequestOptions::with_meta`. HTTP-n keresztül
  nyers POST-kérést küld: az SDK átviteli rétege hozzáadja a(z) `Mcp-Method` értéket, de csak a(z)
  2026-07-28-as verzióhoz vagy újabb verzióhoz (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identitás, replikák és az átjáró.** Az axum middleware kikényszeríti a(z)
  oktatási célú tokenek használatát, és csak loopback Origin fejléceket fogad el. Az rmcp bemásolja a HTTP-kérést
  `Parts` a kérés kontextusába, így olvassa ki a kezelő a hívót.
  A két replika és a körbejáró átjáró axumot használ, nem rmcp-t.
- **Kezelők.** A tároló, a 24 bájtos véletlenszerű kezelők, az ötperces lejárat és a(z)
  100 kosaras korlát a következőben található: `Store`, amelyet egy `Arc`.

Ez a minta nem tesz elérhetővé erőforrásokat, ezért nem ellenőrzi, hogy a(z) `resources/read`
a következőt adja-e vissza: `-32602` hiányzó erőforrás esetén. Nem teszteli az MRTR
`input_required` eredményeit, `subscriptions/listen`sem a Tasks-bővítményt. Az rmcp
mindegyikhez rendelkezik típusokkal, de ez a lecke nem ellenőrzi őket.

### Megjegyzések a Windows GNU eszközláncához

Az ellenőrzést a következővel végeztük: `x86_64-pc-windows-gnu`, mivel az MSVC eszközlánchoz szükséges a(z)
Visual Studio Build Tools. GNU eszközlánc használatakor:

- A(z) `windows-link` függőség igényli a(z) `dlltool`értéket, amelyhez assembler szükséges.
  (`as.exe`) Az eszközlánc
  `dlltool` a saját mappájából futtatja a(z) `as` programot, nem innen: `PATH`, ezért másoljon át egy MinGW-w64
  binutils `as.exe` (csomagot és a mellette lévő DLL-eket ide:) . Újrafuttatáskor a
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`Az újrafuttatás, amely
  értéket helyezett el `as.exe` csak a(z) `PATH` helyen, ezzel végződött: `CreateProcess`.
- A MinGW `dlltool` 260 karakternél hosszabb elérési utak esetén hibát jelez. Ha a fordítás
  a következő hibát írja ki: `Can't open def file`, állítson be rövid `CARGO_TARGET_DIR`értéket, például a(z)
  `C:\t`értéket. A binárisok ekkor oda kerülnek a(z) `target\debug`.

helyett. Ezek a lépések csak a Windows GNU eszközláncára vonatkoznak. Linux, macOS és MSVC alatt
nem végeztük el a fordítást ehhez a mintához.

## Átállási különbségek

Ezek a változtatások egy 2025-11-25 körüli rmcp 2.x-es szerverről és kliensről erre a
2026-07-28-as mintára való átállás során történtek. Az rmcp 3.0.0 volt az első, a 2026-07-28-at támogató kiadás.

- **A kliens indítása.** Az rmcp 2.x-ben a(z) `client_config.serve(transport)` futtatja a(z)
  `initialize`, majd a(z) `notifications/initialized`Ehelyett ez a kliens a következőt hívja meg:
  `serve_with_lifecycle` a(z)
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  segítségével küldi el a kérést, és az első előnyben részesített verziót választja ki, amelyet a(z) `server/discover` szerver felsorol.
  Kézfogás
- **Egyeztetés.** Egy 2025-11-25-ös munkamenetről egyszer történik egyeztetés. A 2026-07-28-as verzióban nincs
  kézfogás. Ez a szerver csak a 2026-07-28-as verziót sorolja fel, ezért az rmcp elutasít egy régi
  `initialize` értéket a következővel: `-32022`.
- **Kérésmetaadatok.** A 2025-11-25-ös verzióban a munkamenet tartalmazza a verziót és a(z)
  képességeket. Mostantól minden kérés tartalmazza a(z) `_meta` értéket a protokollverzióval,
  a kliens adataival és a kliens képességeivel. A szerver elutasítja a nem támogatott
  verziót (`-32022`) vagy a hiányzó mezőket (`-32602`).
- **HTTP.** A 2025-11-25-ös szerverek a következőket használják: `Mcp-Session-Id`, egy GET-adatfolyamot és
  `with_stateful_mode`. Ez a szerver nem küld munkamenetfejlécet. A következőt használja:
  `with_legacy_session_mode(false)` (átnevezve erről: `with_stateful_mode`) és
  `with_stateless_protocol_metadata_required(true)`.
- **Szerverállapot.** A kezelő állapota korábban egy munkamenet idejéig élt. HTTP esetén az rmcp
  most minden kéréshez új kezelőt hoz létre, ezért a kosártároló azon kívül él,
  hogy a kezelő.
- **Eszközeredmények.** `call_tool` korábban a következőt adta vissza: `CallToolResult`Most már a következőt adja vissza:
  MRTR-kompatibilis `CallToolResponse`; `.into()` egy
  `CallToolResult`.
- **Verzióházirend.** A verzió korábban implicit volt. Most a(z)
  `supported_protocol_versions()` és a(z) `get_info().with_protocol_version(...)`
  a 2026-07-28-as verziót jelzi. A kliens a következőt használja: `Discover`, nem pedig a(z) `Auto`, ezért egy régi partner
  hibát eredményez, nem pedig észrevétlen visszaminősítést.

Arról, hogy hogyan `Discover` és `Auto` válasszon protokollt, lásd a(z)
[Rust-átállási útmutatót](../../../20-migrate-legacy-peer/cards/rust.md). A módok
saját összehasonlításához futtassa a(z) `lifecycle` példát egy partnerrel:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Várt kimenet: `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. A(z)
módok a következők: `initialize`, `discover`, `auto`, valamint `auto-pinned`. HTTP-
partner esetén adja meg a(z) `http <url>` parancs helyett.

Források:

- [rmcp-v3.0.0 kiadási megjegyzések](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  és a(z) [RMCP 3.0-ás átállási útmutató](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 kiadás](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  és annak [változásnaplója](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- A specifikáció [változásnaplója](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [életciklusa](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  és a(z) [Streamable HTTP-átviteli réteg](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->