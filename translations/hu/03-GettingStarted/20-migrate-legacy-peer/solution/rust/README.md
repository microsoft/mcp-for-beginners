# Régi partnerrel végzett gyakorlat Rustban

> Ez a lecke a következőt célozza meg: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ez a Cargo-projekt futtatja a lecke régi partnerrel végzett/és modern partnerrel végzett gyakorlatát a
hivatalos Rust SDK-val, `rmcp` 3.12.1-es verzióval. A tesztek elindítják a rögzített Python-partnereket a következővel:
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), mindegyik rmcp-életciklusmóddal csatlakoznak, és rögzítik
az összes JSON-RPC-üzenetet. Bizonyítják, melyik specifikációs verzió futott, hibát jeleznek csendes
visszaminősítés esetén, és a nem támogatott funkciót másként jelentik, mint a sikertelenséget.
Először olvasd el a [leckét](../../README.md) és a
[Rust-migrációs kártyát](../../cards/rust.md) .

## Előfeltételek

- Rust 1.100.1 (2024-es kiadás, `rust-version = "1.100"`). A crate rögzíti a következőt:
  `rmcp = "=3.12.1"`, és `Cargo.lock` verziókezelés alatt van, ezért mindig add meg a
  `--locked`.
- Python 3.13-as verzióját a következő helyen: `PATH` értékként `python`. A partnerek csak a standard könyvtárat használják,
  így semmit sem kell telepíteni. Másik interpreter használatához állítsd be a `PYTHON`
  környezeti változót az elérési útjára.

A HTTP-tesztek az rmcp TLS nélküli reqwest transzportját használják, így a buildhez nincs
szükség C-fordítóra. A Windows GNU toolchain esetén kövesd a
[Windows GNU toolchainre vonatkozó megjegyzéseket](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
a 17. leckéből.

## A tesztek futtatása

Ebből a mappából:

```powershell
cargo test --locked
```

Négy eredménysorra számíts, minden tesztbinárishoz egyre:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` körülbelül 13 másodpercig tart, mert a `Auto` 10 másodpercig vár
a néma partnerre, mielőtt visszavált. Minden indítás időkorlát alatt fut,
így a hibás partner miatt a teszt meghiúsul, nem pedig megakad.

## Mi található a projektben

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) tartalmazza a segédfüggvényeket. Ezek a következőt tükrözik:
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` becsomagol minden rmcp-kliens transzportot, és minden üzenetet egy
    `Trace`fájlba ír, ugyanabban a `{"dir", "message"}` formátumban, mint a Python-nyomvonalak.
  - `connect` meghívja a `serve_with_lifecycle` belsejében `tokio::time::timeout`.
  - `refuse_downgrade` hibát jelez, hacsak az rmcp nem a 2026-07-28-as verziót választotta ki.
  - `prove_revision` és `require_modern` csak a nyomvonal alapján állapítja meg, melyik
    specifikációs verzió futott.
  - `try_tool` és `try_resources` visszaadja a `ok`, `unsupported`értéket, illetve `failed`.
  - `check_output` ellenőrzi a `structuredContent` eszköz
    `outputSchema`ellen. `type`, `properties`, `required`és `items`,
    ami elegendő az ebben a leckében szereplő eszközhöz. Éles környezetben használj teljes JSON Schema-validátort
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) bemutatja, hogyan `Discover` választanak specifikációs verziót. `Auto`
  bemutatja a Streamable HTTP-válaszokat.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) bemutatja a nem támogatott és a sikertelen
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) kimeneteleket, valamint a kimeneti sémát.
  A partnerek a következők:

Partner

| Viselkedés | a következővel: |
| --- | --- |
| `auth_error_peer.py` Szigorú, 2026-07-28-as szerver. Elutasítja a `WEATHER_TOKEN=let-me-in` | használatát a következővel: `initialize` . Token nélkül a `-32022`a következő értéket adja vissza: `get_forecast` Rögzített, 2025-11-25-ös szerver, amely csak a `-32010`. |
| `legacy_peer.py --discover-error <reply>` | képességgel rendelkezik. `tools` meghatározza, hogyan válaszol `<reply>` Kéréseket olvas be, és soha nem válaszol. `server/discover`. |
| `broken_peer.py --mode silent` | Rögzített, 2025-11-25-ös Streamable HTTP-szerver, amely válaszol a |
| `http_peer.py --discover-status <status>` | következővel: `server/discover` Mit bizonyítanak az egyes tesztek `<status>`. |

## Teszt

| Mit bizonyít | Specifikációs szabály | a 2026-07-28-as verziót választja. A hálózaton küldött üzenet |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` , nincs benne `server/discover`, `tools/list`, `tools/call`. A `initialize`. `get_forecast` a saját `structuredContent` verziójának megfelelő választ adja vissza, a `outputSchema`értéket, a kliens pedig `require_modern` elfogadja a nyomvonalat. | Egy mindkét korszakot támogató kliens "**KELL** a következővel próbálkoznia: `server/discover` mielőtt bármilyen más kérést küldene” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Ezzel szemben: `-32601`, `-32602`, és `-32000`, `Discover` a partner hibáját adja vissza, miután csak a következőt küldte el: `server/discover`. `Auto` a következőt küldi el: `initialize` a 2025-11-25-ös verziót, kiválasztja a 2025-11-25-ös verziót, és `refuse_downgrade` elkapja azt. Egy `{}` eredmény mindkét módot leállítja a következővel: `ExpectedInitResult`. A modern partnerrel szemben `Auto` a 2026-07-28-as verziót is kiválasztja. | „A visszaváltás **NEM** függhet egyetlen konkrét hibakódtól” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Egy csak modern verziót támogató kliens régi szerverrel szemben hibát jelez: „stdio esetén a klienseknek **KELLENE** először a következőt küldeniük: `server/discover` az előre meghatározott hibához; ezután a kliens használható hibaüzenetet jelenít meg a felhasználónak” ([verziókezelés](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Nélküle: `legacy_version`, a visszaváltás `initialize` a 2026-07-28-as verziót kéri, vagyis azt a `ClientConfig` verziót. A régi partner továbbra is a 2025-11-25-ös verzióval válaszol. | SDK-viselkedés. Lásd [a kártyát](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | A nyomvonal-ellenőrzés elutasítja a 2025-11-25-ös nyomvonalat akkor is, ha az eszközhívás sikerült. Egy sikertelen `Discover` nem igazolt nyomvonalat hagy maga után, amit az ellenőrzés szintén elutasít. | Ugyanaz a verziókezelési szabály: jeleníts meg használható hibaüzenetet, ne folytasd csendben. |
| `silent_peers_are_bounded` | `Auto` 10 másodpercnyi csend után vált vissza. `Discover` magától soha nem tér vissza, ezért a hívó időkorlátja (itt 3 másodperc) leállítja. A `Auto` visszaváltás után a következőn vár: `initialize` saját időkorlát nélkül, így egy nem válaszoló partner leállításáról csak a hívó időkorlátja gondoskodik (itt 13 másodperc). | Az a partner, amely „észszerű időn belül nem válaszol”, régi partnernek számít ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Egy 401-es vagy 403-as válasz a következőnél: `server/discover` mindkét módot leállítja, a `WWW-Authenticate` kihívással a következőtől: `auth_challenge()`. Egyik mód sem küld `initialize`. | A 401-es és 403-as válasz a következőből ered: [engedélyezés](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nem verziókezelés, ezért nem bizonyítja a korszakot (a lecke szabálya szerint). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | az rmcp üres 400-as válaszból `-32600`. `Discover` adja vissza; `Auto` visszavált a 2025-11-25-ös verzióra. | Egy mindkét korszakot támogató kliens "**MEGPRÓBÁLHATJA** annak megállapítását, hogy a szerver melyik korszakot valósítja meg, először modern kéréssel próbálkozva. A `400 Bad Request`esetében a kliensnek **KELLENE** megvizsgálnia a válasz törzsét, mielőtt visszavált” ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | A régi partner nem rendelkezik a `resources` képességgel, és nincs `get_alerts` eszköze. Mindkettő `unsupported`, és a hálózaton küldött üzenetben nincs `resources/list` és csak egyetlen `tools/call`van, `get_forecast`. | Mindkét fél **KÖTELES** „Csak a sikeresen egyeztetett képességeket használd” ([2025-11-25-ös életciklus](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Token nélkül a `get_forecast` a következőt adja vissza: `-32010`. A kimenetel `failed`, a kliens a 2026-07-28-as verzión marad, és semmi sem küldi el a következőt: `initialize`, egyik módban sem. | A korszakot kizárólag a próba dönti el. Egy sikertelen hívás esetén nem sikerül megállapítani (a lecke szabálya szerint). |
| `a_guarded_discover_fails_both_modes` | Amikor a partner elutasítja a következőt: `server/discover` használatát a következővel: `-32010`, `Discover` a következőt adja vissza: `-32010`. `Auto` régi partnerként kezeli, elküldi a következőt: `initialize`, és visszaadja a `LegacyFallbackFailed` értéket a következővel: `-32010` és a szigorú partner `-32022`. | értékét. Bármi más, mint egy felismert modern hiba, „régi szervert azonosít” ([verziókezelés](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). A lecke szabálya szerint jogosultsági hiba esetén nincs visszaváltás; Rustban erre használd a következőt: `Discover` . |
| `output_that_breaks_the_schema_is_a_failure` | A következővel: `--bad-output`, az rmcp `call_tool` a hibás `structuredContent` értéket sikeres válaszként adja vissza. `try_tool` jelenti `failed`mindkét korszakban. | „A szervereknek **KÖTELEZŐ** olyan strukturált eredményeket szolgáltatniuk, amelyek megfelelnek ennek a sémának. A klienseknek **KELLENE** a strukturált eredményeket e séma szerint ellenőrizniük” ([eszközök](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

A két egységteszt a következőben: `src/lib.rs` ellenőrzi `check_output` és azt, hogy a
`prove_revision` jelzi, ha egy kérésből hiányzik a 2026-07-28-as `_meta` verzió.

## Mit tesz és mit nem tesz az rmcp

Ezeket a viselkedéseket az rmcp 3.12.1-es verziójában figyeltük meg. A forráskódbeli sorokat a
[Rust-migrációs kártya](../../cards/rust.md).

- `Discover` soha nem vált vissza. A partner hibáját adja vissza, és nincs saját
  időkorlátja.
- `Auto` a próba során bármilyen JSON-RPC-hiba esetén visszavált, kivéve a modern
  hibákat `-32022`, `-32021`, valamint a `-32020`hibát. A tesztek ezt a következőknél mutatják be: `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), és `-32010`10 másodpercnyi csend után is visszavált. Ez az időkorlát nem módosítható.
  A
- visszaváltás után a `Auto` kérésnek nincs időkorlátja. Csomagold be a `initialize` indítást a következőbe:
  mindkét módban. `tokio::time::timeout` Az olyan sikeres válasz, amely nem
- , például egy `DiscoverResult`, leállítja mindkét módot `{}`a következővel:
  . A lecke stdio-táblázata ezt a választ `ExpectedInitResult`régi partner válaszának minősíti, ezért az
  nem vált vissza olyan esetben, amikor a lecke szerint megtehetné. `Auto` HTTP-n keresztül a 401-es vagy 403-as válasz transzporthibaként marad meg, így az
- nem `Auto` minősít vissza.
  mindkét esetben a `auth_challenge()` értéket adja vissza, de a `WWW-Authenticate` csak 401-es válasz esetén
  érvényes. `is_authorization_required()` Az rmcp nem ellenőrzi a `true` értéket a
- kliensoldalon a `structuredContent` ellenében. Ellenőrizd magad, ahogyan azt a `outputSchema` is teszi.
  NEM ELLENŐRZÖTT `try_tool` Egyéb platformok

## A teszteket kizárólag Windows rendszeren futtattuk, a

- **toolchain használatával. A Linux-, macOS- és MSVC-buildet nem.** futtattuk.
  `x86_64-pc-windows-gnu` Formázás és lintelés
  és
- **nem volt telepítve az.** `rustfmt` ellenőrzési toolchainben, ezért a `clippy` és a
  futtatását sem végeztük el. `cargo fmt --check` Nincs lefedve `cargo clippy` A tesztek nem vizsgálják a következőket:
  újrapróbálkozás,
- **illetve.** a próbán, az MRTR `-32022` körökön vagy a
  `-32020` Tasks-bővítményen. Ebben a leckében egyik rögzített partner sem állít elő ilyen válaszokat. `-32021` a próba során `input_required` a körökben
  a Tasks-bővítmény

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->