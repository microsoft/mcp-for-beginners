# Senų partnerių bandymas su Rust

> Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Šis Cargo projektas vykdo pamokos senų partnerių/ir šiuolaikinių partnerių bandymą su
oficialiu Rust SDK, `rmcp` 3.12.1. Testai paleidžia užšaldytus Python partnerius iš
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), prisijungia kiekvienu rmcp gyvavimo ciklo režimu ir užfiksuoja
kiekvieną JSON-RPC pranešimą. Jie įrodo, kuri versija buvo naudojama, aptinka tylų
perėjimą prie senesnės versijos ir skirtingai praneša apie nepalaikomą funkciją bei nesėkmingą užklausą.
Pirmiausia perskaitykite [pamoką](../../README.md) ir
[Rust migravimo kortelę](../../cards/rust.md) .

## Būtinosios sąlygos

- Rust 1.100.1 (leidimas 2024, `rust-version = "1.100"`). Crate užfiksuoja
  `rmcp = "=3.12.1"`, ir `Cargo.lock` yra įtrauktas į versijų kontrolę, todėl visada nurodykite
  `--locked`.
- Python 3.13 sistemoje `PATH` kaip `python`. Partneriai naudoja tik standartinę biblioteką,
  todėl nieko nereikia įdiegti. Norėdami naudoti kitą interpretatorių, nustatykite `PYTHON`
  aplinkos kintamąjį į jo kelią.

HTTP testuose naudojamas rmcp reqwest transportas be TLS, todėl kompiliavimui nereikia
C kompiliatoriaus. Windows GNU įrankių grandinėje vadovaukitės
[Windows GNU įrankių grandinės pastabomis](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
iš 17 pamokos.

## Testų vykdymas

Šiame aplanke paleiskite:

```powershell
cargo test --locked
```

Turėtumėte matyti keturias rezultatų eilutes – po vieną kiekvienam testų dvejetainiui failui:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` trunka apie 13 sekundžių, nes `Auto` laukia 10 sekundžių
tylaus partnerio, prieš pereidamas prie atsarginio varianto. Kiekvienas paleidimas vykdomas su laiko apribojimu,
todėl sugedęs partneris užbaigia testą nesukeldamas jo strigimo.

## Kas įtraukta į projektą

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) yra pagalbinės funkcijos. Jos atkartoja
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` apgaubia bet kurį rmcp kliento transportą ir įrašo kiekvieną pranešimą į
    `Trace`, tokios pačios `{"dir", "message"}` formos kaip Python pėdsakai.
  - `connect` kviečia `serve_with_lifecycle` viduje `tokio::time::timeout`.
  - `refuse_downgrade` nepraeina, nebent rmcp pasirinko 2026-07-28.
  - `prove_revision` ir `require_modern` nustato vien iš pėdsako, kuri
    versija buvo naudojama.
  - `try_tool` ir `try_resources` grąžina `ok`, `unsupported`, arba `failed`.
  - `check_output` tikrina `structuredContent` pagal įrankio
    `outputSchema`. Apima `type`, `properties`, `required`ir `items`,
    kurios pakanka šios pamokos įrankiui. Gamyboje naudokite visavertį JSON Schema tikrintuvą
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) apima, kaip `Discover` ir `Auto`
  pasirenka versiją.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) apima Streamable HTTP atsakymus.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) apima nepalaikytas ir nesėkmingas
  baigtis bei išvesties schemą.

Partneriai yra:

| Partneris | Elgsena |
| --- | --- |
| `auth_error_peer.py` su `WEATHER_TOKEN=let-me-in` | Griežtas 2026-07-28 serveris. Jis atmeta `initialize` su `-32022`. Be žetono, `get_forecast` grąžina `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Užšaldytas 2025-11-25 serveris, palaikantis tik `tools` galimybę. `<reply>` nustato, kaip jis atsako `server/discover`. |
| `broken_peer.py --mode silent` | Skaito užklausas ir niekada neatsako. |
| `http_peer.py --discover-status <status>` | Užšaldytas 2025-11-25 Streamable HTTP serveris, atsakantis `server/discover` su `<status>`. |

## Ką įrodo kiekvienas testas

| Testas | Ką jis įrodo | Specifikacijos taisyklė |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` pasirenka 2026-07-28. Laide yra `server/discover`, `tools/list`, `tools/call`, be `initialize`. `get_forecast` grąžina `structuredContent` atitinkančią jo `outputSchema`, ir `require_modern` priima pėdsaką. | Dviejų versijų klientas "**TURĖTŲ** patikrinti palaikomą versiją naudodamas `server/discover` prieš siųsdamas bet kurią kitą užklausą“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Prieš `-32601`, `-32602`ir `-32000`, `Discover` grąžina partnerio klaidą, išsiuntęs tik `server/discover`. `Auto` siunčia `initialize` su 2025-11-25, pasirenka 2025-11-25 ir `refuse_downgrade` ją užfiksuoja. Rezultatas `{}` sustabdo abu režimus su `ExpectedInitResult`. Prieš šiuolaikinį partnerį, `Auto` taip pat pasirenka 2026-07-28. | „Atsarginis perėjimas **NEGALIMA** susieti su vienu konkrečiu klaidos kodu“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Šiuolaikiškas klientas, naudojamas su senu serveriu, neveikia: „Naudodami stdio klientai **TURĖTŲ** siųsti `server/discover` pirmiausia, kad nesėkmė būtų deterministinė; tada klientas pateikia naudotojui aiškią klaidą“ ([versijavimo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Be `legacy_version`atsarginis perėjimas `initialize` prašo 2026-07-28, t. y. `ClientConfig` versijos. Senasis partneris vis tiek atsako 2025-11-25. | SDK elgsena. Žr. [kortelę](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Pėdsako apsauga atmeta 2025-11-25 pėdsaką, nors įrankio iškvietimas pavyko. Nesėkmingas `Discover` palieka neįrodytą pėdsaką, kurį apsauga taip pat atmeta. | Ta pati versijavimo taisyklė: pateikite aiškią klaidą, o ne veikite tyliai. |
| `silent_peers_are_bounded` | `Auto` po 10 sekundžių tylos pereina prie atsarginio varianto. `Discover` savaime niekada negrįžta, todėl iškvietėjo nustatyta riba (čia – 3 sekundės) jį sustabdo. Po to, kai `Auto` pereina prie atsarginio varianto, laukia `initialize` be savo laiko apribojimo, todėl nepasiekiamą partnerį sustabdo tik iškvietėjo nustatyta riba (čia – 13 sekundžių). | Partneris, kuris „neatsako per protingą laiką“, laikomas senu ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | 401 arba 403 atsakymas per `server/discover` sustabdo abu režimus, pateikdamas `WWW-Authenticate` iššūkį iš `auth_challenge()`. Nė vienas nesiunčia `initialize`. | 401 ir 403 kyla iš [autorizacijos](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), o ne versijavimo, todėl jie neįrodo versijos (pamokos politika). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp tuščią 400 paverčia į `-32600`. `Discover` jį grąžina; `Auto` pereina prie 2025-11-25. | Dviejų versijų klientas "**GALI** nustatyti, kurią versiją įgyvendina serveris, pirmiausia bandydamas šiuolaikinę užklausą. Naudojant `400 Bad Request`, klientas **TURĖTŲ** prieš pereidamas prie atsarginio varianto patikrinti atsakymo turinį“ ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Senasis partneris neturi `resources` galimybės ir neturi `get_alerts` įrankio. Abu yra `unsupported`, o laide nėra `resources/list` ir yra tik vienas `tools/call`, skirta `get_forecast`. | Abi pusės **PRIVALO** „Naudoti tik tas galimybes, dėl kurių sėkmingai susitarta“ ([2025-11-25 gyvavimo ciklas](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Be žetono, `get_forecast` grąžina `-32010`. Rezultatas yra `failed`, klientas lieka prie 2026-07-28 ir niekas nesiunčia `initialize`, abiem režimais. | Versiją nustato tik zondas. Nesėkmingas iškvietimas nėra tyrimas (pamokos politika). |
| `a_guarded_discover_fails_both_modes` | Kai partneris atmeta `server/discover` su `-32010`, `Discover` grąžina `-32010`. `Auto` laiko tai senu protokolu, siunčia `initialize`ir grąžina `LegacyFallbackFailed` su `-32010` ir griežtojo partnerio `-32022`. | Viskas, išskyrus atpažintą šiuolaikinę klaidą, „nurodo seną serverį“ ([versijavimas](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Pagal pamokos politiką leidimo klaidos atveju negrįžtama prie atsarginio varianto; Rust kalboje tam naudokite `Discover` . |
| `output_that_breaks_the_schema_is_a_failure` | Su `--bad-output`rmcp `call_tool` grąžina netinkamą `structuredContent` kaip sėkmingą atsakymą. `try_tool` praneša `failed`, abiejose versijose. | „Serveriai **PRIVALO** pateikti struktūruotus rezultatus, atitinkančius šią schemą. Klientai **TURĖTŲ** tikrinti struktūruotus rezultatus pagal šią schemą“ ([įrankiai](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Du vienetų testai faile `src/lib.rs` tikrina `check_output` ir tai, kad
`prove_revision` pažymi užklausą be 2026-07-28 `_meta` versijos.

## Ką rmcp daro ir ko nedaro

Šį elgesį pastebėjome rmcp 3.12.1 versijoje. Šaltinio kodo eilutės pateiktos
[Rust migravimo kortelėje](../../cards/rust.md).

- `Discover` niekada nepereina prie atsarginio varianto. Grąžina partnerio klaidą ir neturi savo
  laiko apribojimo.
- `Auto` pereina prie zondo esant bet kokiai JSON-RPC klaidai, išskyrus šiuolaikines
  klaidas `-32022`, `-32021`, ir `-32020`. Testai tai parodo naudojant `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)ir `-32010`. Taip pat pereina prie atsarginio varianto po
  10 sekundžių tylos. Šio laiko apribojimo nustatyti negalima.
- Perėjus `Auto` prie atsarginio varianto, `initialize` užklausa neturi laiko apribojimo. Apgaubkite
  paleidimą `tokio::time::timeout` abiem režimais.
- Sėkmingas atsakymas, kuris nėra `DiscoverResult`, pavyzdžiui, `{}`, sustabdo abu režimus
  su `ExpectedInitResult`. Pamokos stdio lentelėje šis atsakymas laikomas senu, todėl
  ne `Auto` pereina prie atsarginio varianto ten, kur pamoka tai leidžia.
- Per HTTP 401 arba 403 lieka transporto klaida, todėl `Auto` ne
  pereina prie senesnės versijos. `auth_challenge()` grąžina `WWW-Authenticate` reikšmę abiem atvejais, tačiau
  yra `is_authorization_required()` tik `true` 401 atveju.
- rmcp netikrina `structuredContent` pagal `outputSchema` kliento
  pusėje. Patikrinkite patys, kaip tai `try_tool` daro.

## NEPATIKRINTA

- **Kitos platformos.** Testus vykdėme tik Windows sistemoje, naudodami
  `x86_64-pc-windows-gnu` įrankių grandinę. Linux, macOS ir MSVC komponavimai nebuvo
  vykdyti.
- **Formatavimas ir lint patikros.** `rustfmt` ir `clippy` nebuvo įdiegti
  tikrinimo įrankių grandinėje, todėl `cargo fmt --check` ir `cargo clippy` nebuvo
  vykdyti.
- **Neaprėpta.** Testai neapima `-32022` pakartojimo,
  `-32020` arba `-32021` zondo metu, MRTR `input_required` etapų ar
  Tasks plėtinio. Šioje pamokoje nė vienas užšaldytas partneris nepateikia tokių atsakymų.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->