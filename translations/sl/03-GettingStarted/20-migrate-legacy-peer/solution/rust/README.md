# Vaja s starejšim vrstnikom v Rustu

> Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta projekt Cargo izvaja vajo lekcije s starejšim vrstnikom in/sodobnim vrstnikom z uporabo
uradnega SDK-ja za Rust, `rmcp` 3.12.1. Preizkusi zaženejo zamrznjene vrstnike Python v
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), se povežejo z vsakim načinom življenjskega cikla rmcp in zabeležijo
vsako sporočilo JSON-RPC. Dokazujejo, katera revizija je bila uporabljena, ne uspejo ob tihem
prehodu na starejšo različico in drugače poročajo o nepodprti funkciji kot o neuspešni.
Najprej preberite [lekcijo](../../README.md) in
[kartico za migracijo Rust](../../cards/rust.md) .

## Predpogoji

- Rust 1.100.1 (izdaja 2024, `rust-version = "1.100"`). Crate zaklene različice z
  `rmcp = "=3.12.1"`, zato vedno podajte `Cargo.lock` je vključena v repozitorij, zato vedno podajte
  `--locked`.
- Python 3.13 v `PATH` kot `python`. Vrstniki uporabljajo samo standardno knjižnico,
  zato ni treba ničesar namestiti. Če želite uporabiti drug interpreter, nastavite `PYTHON`
  okoljsko spremenljivko na njegovo pot.

Preizkusi HTTP uporabljajo transport reqwest v rmcp brez TLS, zato gradnja
ne potrebuje prevajalnika C. Za orodno verigo Windows GNU upoštevajte
[opombe za orodno verigo Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
iz lekcije 17.

## Zagon preizkusov

V tej mapi zaženite:

```powershell
cargo test --locked
```

Pričakujte štiri vrstice rezultatov, po eno za vsako binarno datoteko preizkusa:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` traja približno 13 sekund, ker `Auto` čaka 10 sekund
na tihega vrstnika, preden uporabi rezervno možnost. Vsak zagon se izvede znotraj časovne omejitve,
zato okvarjen vrstnik povzroči neuspeh preizkusa, namesto da bi ta obstal.

## Vsebina projekta

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) vsebuje pomožne funkcije. Posnemajo
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` ovije kateri koli transport odjemalca rmcp in vsako sporočilo zapiše v
    `Trace`, v enaki `{"dir", "message"}` obliki kot sledi Python.
  - `connect` pokliče `serve_with_lifecycle` znotraj `tokio::time::timeout`.
  - `refuse_downgrade` ne uspe, če rmcp ne izbere 2026-07-28.
  - `prove_revision` in `require_modern` na podlagi same sledi določita, katera
    revizija je bila uporabljena.
  - `try_tool` in `try_resources` vrneta `ok`, `unsupported`, ali `failed`.
  - `check_output` preveri `structuredContent` glede na orodjevo
    `outputSchema`. Zajema `type`, `properties`, `required`, in `items`,
    kar zadostuje za orodje v tej lekciji. V produkciji uporabite poln validator JSON Schema
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) pokriva, kako `Discover` izbereta revizijo. `Auto`
  pokriva odgovore Streamable HTTP.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) pokriva nepodprte in neuspešne
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) izide ter izhodno shemo.
  Vrstniki so:

Vrstnik

| Delovanje | z |
| --- | --- |
| `auth_error_peer.py` Strežnik za 2026-07-28 s strogim preverjanjem. Zavrne `WEATHER_TOKEN=let-me-in` | z `initialize` . Brez žetona `-32022`vrne `get_forecast` Zamrznjeni strežnik 2025-11-25, ki ima samo zmožnost `-32010`. |
| `legacy_peer.py --discover-error <reply>` | . `tools` določa, kako odgovarja `<reply>` Prebere zahteve in nikoli ne odgovori. `server/discover`. |
| `broken_peer.py --mode silent` | Zamrznjeni strežnik Streamable HTTP 2025-11-25, ki odgovori |
| `http_peer.py --discover-status <status>` | z `server/discover` Kaj dokazuje posamezni preizkus `<status>`. |

## Preizkus

| Kaj dokazuje | Pravilo specifikacije | izbere 2026-07-28. Prenos je |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` , brez `server/discover`, `tools/list`, `tools/call`vrne `initialize`. `get_forecast` , ki se ujema z njegovo `structuredContent` , in `outputSchema`sprejme sled. `require_modern` Odjemalec, združljiv z obema obdobjema | MORA "**pred pošiljanjem katere koli druge zahteve preveriti z** " `server/discover` stdio ([Proti](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | , in `-32601`, `-32602`vrne napako vrstnika, potem ko pošlje samo `-32000`, `Discover` pošlje `server/discover`. `Auto` za 2025-11-25 in izbere 2025-11-25, ter `initialize` jo prestreže. Rezultat `refuse_downgrade` ustavi oba načina z `{}` . Proti sodobnemu vrstniku tudi `ExpectedInitResult`izbere 2026-07-28. `Auto` "Rezervna možnost | NE SME **biti vezana na eno določeno kodo napake"** stdio ([. Odjemalec, ki podpira samo sodobno različico, ob uporabi s starejšim strežnikom odpove: "Pri stdio odjemalci](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))MORAJO **najprej poslati** za determinističen neuspeh; odjemalec nato uporabniku prikaže uporabno napako" `server/discover` versioning ([Brez](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | se rezervna možnost `legacy_version`za 2026-07-28, `initialize` različico. Starejši vrstnik še vedno odgovori z 2025-11-25. `ClientConfig` Delovanje SDK-ja. Oglejte si | kartico [Varovalo sledi zavrne sled 2025-11-25, čeprav je klic orodja uspel. Neuspešen](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | pusti sled, ki ni dokazana, zato jo varovalo prav tako zavrne. `Discover` Isto pravilo za versioning: prikažite uporabno napako, ne izvajajte tiho. | po 10 sekundah tišine uporabi rezervno možnost. |
| `silent_peers_are_bounded` | `Auto` se ne vrne sam od sebe, zato ga ustavi časovna omejitev klicatelja `Discover` tukaj 3 sekunde (. Po tem ko) uporabi rezervno možnost, čaka na `Auto` brez lastne časovne omejitve, zato neodzivnega vrstnika ustavi samo časovna omejitev klicatelja `initialize` tukaj 13 sekund (Vrstnik, ki se »ne odzove v razumnem časovnem okviru«, je starejši). | stdio ([Odgovor 401 ali 403 na](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | ustavi oba načina, z `server/discover` izzivom iz `WWW-Authenticate` . Nobeden ne pošlje `auth_challenge()`Odgovora 401 in 403 izvirata iz `initialize`. | avtorizacije [, ne iz versioning, zato nista dokaz o obdobju](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)pravila lekcije (rmcp pretvori prazen 400 v). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | ga vrne; `-32600`. `Discover` uporabi rezervno možnost za 2025-11-25. `Auto` Odjemalec, združljiv z obema obdobjema | LAHKO "**ugotovi, katero obdobje izvaja strežnik, tako da najprej poskusi sodobno zahtevo. Pri** , odjemalec `400 Bad Request`MORA **pred uporabo rezervne možnosti pregledati telo odgovora"** Streamable HTTP ([Starejši vrstnik nima zmožnosti](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | in nima `resources` orodja. Oboje je `get_alerts` , prenos pa nima `unsupported`in ima samo en `resources/list` , za `tools/call`Obe strani `get_forecast`. | MORATA **»Uporabljati samo zmožnosti, katerih pogajanje je bilo uspešno«** življenjski cikel 2025-11-25 ([Brez žetona](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | vrne `get_forecast` . Izid je `-32010`, odjemalec ostane pri 2026-07-28 in nič ne pošlje `failed`, v obeh načinih. `initialize`Obdobje določi samo preverjanje. Neuspešen klic pomeni, da preverjanje ni uspelo | pravila lekcije (Ko vrstnik zavrne). |
| `a_guarded_discover_fails_both_modes` | z `server/discover` vrne `-32010`, `Discover` ga obravnava kot starejšo različico, pošlje `-32010`. `Auto` in vrne `initialize`z `LegacyFallbackFailed` ter odgovor strogega vrstnika `-32010` Vse, kar ni prepoznana sodobna napaka, »označuje starejši strežnik« `-32022`. | versioning ([. Pravila lekcije ne uporabijo rezervne možnosti ob napaki dovoljenj; v Rustu za to uporabite](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). `Discover` Z |
| `output_that_breaks_the_schema_is_a_failure` | rmcp `--bad-output`vrne neveljaven `call_tool` kot uspeh. `structuredContent` poroča `try_tool` , v obeh obdobjih. `failed`»Strežniki | MORAJO **zagotoviti strukturirane rezultate, skladne s to shemo. Odjemalci** NAJ **preverijo skladnost strukturiranih rezultatov s to shemo«** tools ([Dva preizkusa enot v](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

preverjata `src/lib.rs` in to, da `check_output` označi zahtevo brez različice 2026-07-28.
`prove_revision` Kaj rmcp počne in česa ne `_meta` Ta vedenja smo opazili v rmcp 3.12.1. Vrstice izvorne kode so navedene v

## kartici za migracijo Rust

. Nikoli ne uporabi rezervne možnosti. Vrne napako vrstnika in nima lastne
[časovne omejitve.](../../cards/rust.md).

- `Discover` uporabi rezervno možnost ob vsaki napaki JSON-RPC, razen ob sodobnih
  napakah
- `Auto` , in
  . Preizkusi to pokažejo za `-32022`, `-32021`HTTP `-32020`, in `-32601`,
  `-32602`, `-32000`, `-32600` (. Rezervno možnost uporabi tudi po)10 sekundah tišine. Te časovne omejitve ni mogoče nastaviti. `-32010`Po tem ko
  uporabi rezervno možnost, zahteva nima časovne omejitve. Ovijte
- zagon v `Auto` v obeh načinih. `initialize` Uspeh, ki ni
  , na primer `tokio::time::timeout` , ustavi oba načina
- z `DiscoverResult`. Pravilo tabele stdio v lekciji ta odgovor obravnava kot `{}`starejšo različico, zato
  ne uporabi rezervne možnosti v primerih, ko lekcija pravi, da jo lahko. `ExpectedInitResult`Pri HTTP odgovor 401 ali 403 ostane napaka transporta, zato
  ne `Auto` preide na starejšo različico.
- vrne vrednost `Auto` za oboje,
  vendar je `auth_challenge()` samo za 401. `WWW-Authenticate` rmcp ne preverja
  glede na `is_authorization_required()` na strani `true` odjemalca. Preverite ga sami, kot to počne
- . `structuredContent` NEPREVERJENO `outputSchema` Druge platforme
  Preizkuse smo izvedli samo v sistemu Windows z orodno verigo `try_tool` . Gradnje za Linux, macOS in MSVC niso bile

## izvedene.

- **Oblikovanje in statična analiza.** ter
  `x86_64-pc-windows-gnu` nista bila nameščena v orodni verigi za
  preverjanje, zato
- **in.** `rustfmt` nista bila `clippy` izvedena.
  Ni zajeto `cargo fmt --check` Preizkusi ne preverjajo `cargo clippy` ponovnega poskusa,
  ali
- **pri preverjanju, krogov MRTR.** niti razširitve `-32022` Tasks. V tej lekciji noben zamrznjeni vrstnik ne ustvari takih odgovorov.
  `-32020` XXX `-32021` XXX `input_required` XXX
  XXX

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->