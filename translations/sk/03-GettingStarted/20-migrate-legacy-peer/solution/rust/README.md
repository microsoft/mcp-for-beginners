# Cvičenie so starým peerom v Ruste

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tento projekt Cargo spúšťa cvičenie lekcie so starým peerom/a moderným peerom pomocou
oficiálneho SDK pre Rust, `rmcp` 3.12.1. Testy spúšťajú zmrazené peers v Pythone v
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), pripájajú sa pomocou každého režimu životného cyklu rmcp a zaznamenávajú
každú správu JSON-RPC. Dokazujú, ktorá revízia sa spustila, zlyhajú pri tichom
prechode na nižšiu verziu a nepodporovanú funkciu nahlásia inak než zlyhanie.
Najprv si prečítajte [lekciu](../../README.md) a
[kartu migrácie Rustu](../../cards/rust.md) .

## Predpoklady

- Rust 1.100.1 (vydanie 2024, `rust-version = "1.100"`). Crate pripína
  `rmcp = "=3.12.1"`a `Cargo.lock` je commitnutý, preto vždy odovzdajte
  `--locked`.
- Python 3.13 na `PATH` ako `python`. Peers používajú iba štandardnú knižnicu,
  takže netreba nič inštalovať. Ak chcete použiť iný interpreter, nastavte `PYTHON`
  premennú prostredia na jeho cestu.

HTTP testy používajú transport reqwest rmcp bez TLS, takže zostavenie
nevyžaduje kompilátor C. V prípade Windows GNU toolchain postupujte podľa
[poznámok k Windows GNU toolchainu](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
z lekcie 17.

## Spustenie testov

V tomto priečinku:

```powershell
cargo test --locked
```

Očakávajte štyri riadky s výsledkami, po jednom pre každý testovací binárny súbor:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` trvá približne 13 sekúnd, pretože `Auto` čaká 10 sekúnd
na tichý peer, kým prejde na záložný postup. Každé spustenie je časovo obmedzené,
takže chybný peer spôsobí zlyhanie testu namiesto jeho nekonečného čakania.

## Obsah projektu

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) obsahuje pomocné funkcie. Zodpovedajú
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` obalí ľubovoľný klientsky transport rmcp a zapíše každú správu do
    `Trace`, v rovnakom `{"dir", "message"}` tvare ako záznamy Pythonu.
  - `connect` volá `serve_with_lifecycle` v rámci `tokio::time::timeout`.
  - `refuse_downgrade` zlyhá, pokiaľ rmcp nevybral 2026-07-28.
  - `prove_revision` a `require_modern` určujú len zo záznamu, ktorá
    revízia sa spustila.
  - `try_tool` a `try_resources` vracajú `ok`, `unsupported`, alebo `failed`.
  - `check_output` overuje `structuredContent` podľa nástroja
    `outputSchema`. Zahŕňa `type`, `properties`, `required`a `items`,
    čo pre nástroj v tejto lekcii stačí. V produkčnom prostredí použite plnohodnotný validátor JSON Schema
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) ukazuje, ako `Discover` a `Auto`
  vyberajú revíziu.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) pokrýva odpovede cez Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) pokrýva nepodporené a neúspešné
  výsledky a schému výstupu.

Peermi sú:

| Peer | Správanie |
| --- | --- |
| `auth_error_peer.py` s `WEATHER_TOKEN=let-me-in` | Prísny server 2026-07-28. Odmieta `initialize` s `-32022`. Bez tokenu `get_forecast` vracia `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Zmrazený server 2025-11-25, ktorý má iba `tools` schopnosť. `<reply>` určuje, ako odpovedá `server/discover`. |
| `broken_peer.py --mode silent` | Číta požiadavky a nikdy neodpovedá. |
| `http_peer.py --discover-status <status>` | Zmrazený server Streamable HTTP 2025-11-25, ktorý odpovedá `server/discover` s `<status>`. |

## Čo dokazuje každý test

| Test | Čo dokazuje | Pravidlo špecifikácie |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` vyberá 2026-07-28. Prenos má tvar `server/discover`, `tools/list`, `tools/call`, bez `initialize`. `get_forecast` vracia `structuredContent` zodpovedajúci jeho `outputSchema`a `require_modern` prijíma záznam. | Klient pre obe obdobia "**BY MAL** pred odoslaním akejkoľvek inej požiadavky najprv overiť pomocou `server/discover` " ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | V prípade `-32601`, `-32602`a `-32000`, `Discover` vracia chybu peeru po odoslaní iba `server/discover`. `Auto` odosiela `initialize` pri 2025-11-25 a vyberá 2025-11-25 a `refuse_downgrade` ju zachytí. Výsledok `{}` zastaví oba režimy s `ExpectedInitResult`. V prípade moderného peeru `Auto` vyberá aj 2026-07-28. | "Záložný postup **NESMIE** byť naviazaný na jediný konkrétny kód chyby" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Klient určený iba pre modernú verziu zlyhá pri staršom serveri: "Pri stdio by klienti **MALI** najprv odoslať `server/discover` a deterministicky zlyhať; klient potom používateľovi zobrazí zrozumiteľnú chybu, podľa ktorej môže konať" ([verziovania](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Bez `legacy_version`záložný postup `initialize` požaduje 2026-07-28, teda `ClientConfig` verziu. Starší peer stále odpovedá ako 2025-11-25. | Správanie SDK. Pozrite si [kartu](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Kontrola záznamu odmietne záznam 2025-11-25, hoci volanie nástroja prebehlo. Neúspešné `Discover` zanechá neoverený záznam, ktorý kontrola tiež odmietne. | Rovnaké pravidlo verziovania: zobrazte zrozumiteľnú chybu, nekračujte potichu ďalej. |
| `silent_peers_are_bounded` | `Auto` prejde na záložný postup po 10 sekundách ticha. `Discover` sa nikdy nevráti samovoľne, takže limit volajúceho (tu 3 sekundy) ho zastaví. Po `Auto` prechode na záložný postup čaká na `initialize` bez vlastného limitu, takže nefunkčného peera zastaví iba limit volajúceho (tu 13 sekúnd). | Peer, ktorý „neodpovie v primeranom čase“, je starý ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Odpoveď 401 alebo 403 cez `server/discover` zastaví oba režimy pomocou `WWW-Authenticate` výzvy z `auth_challenge()`. Ani jeden neodošle `initialize`. | 401 a 403 pochádzajú z [autorizácie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nie z verziovania, takže nedokazujú obdobie (zásady lekcie). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp zmení prázdnu odpoveď 400 na `-32600`. `Discover` ju vráti; `Auto` prejde na 2025-11-25. | Klient pre obe obdobia "**MÔŽE** zistiť, ktoré obdobie server používa, tým, že najprv skúsi modernú požiadavku. Pri `400 Bad Request`klient **BY MAL** pred prechodom na záložný postup skontrolovať telo odpovede" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Starší peer nemá `resources` schopnosť ani `get_alerts` nástroj. Obe chýbajú a prenos neobsahuje `unsupported`a iba jedno `resources/list` , pre `tools/call`Obe strany `get_forecast`. | MUSIA **"Používať iba schopnosti, ktoré boli úspešne dohodnuté"** životný cyklus 2025-11-25 ([Bez tokenu](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | vracia `get_forecast` . Výsledok je `-32010`, klient zostáva pri 2026-07-28 a nič neodošle `failed`, v žiadnom z režimov. `initialize`O období rozhoduje iba overovacia požiadavka. Neúspešné volanie znamená, že obdobie nebolo zistené | zásady lekcie (Keď peer odmietne). |
| `a_guarded_discover_fails_both_modes` | s `server/discover` vracia `-32010`, `Discover` považuje to za starý peer, odosiela `-32010`. `Auto` a vracia `initialize`s `LegacyFallbackFailed` a odpoveď prísneho peeru `-32010` Čokoľvek iné než rozpoznaná moderná chyba „identifikuje starý server“ `-32022`. | verziovania ([. Zásady tejto lekcie neprechádzajú na staršiu verziu pri chybe oprávnení; v Ruste na to použite](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). `Discover` Pri |
| `output_that_breaks_the_schema_is_a_failure` | rmcp `--bad-output`vracia nesprávny `call_tool` ako úspech. `structuredContent` nahlási `try_tool` , v oboch obdobiach. `failed`"Servery | MUSIA **poskytovať štruktúrované výsledky zodpovedajúce tejto schéme. Klienti** BY MALI **overovať štruktúrované výsledky podľa tejto schémy"** nástrojov ([Dva jednotkové testy v](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

overujú `src/lib.rs` a to, že `check_output` označí požiadavku bez verzie 2026-07-28.
`prove_revision` Čo rmcp robí a čo nerobí `_meta` Tieto správania sme pozorovali v rmcp 3.12.1. Riadky zdrojového kódu nájdete v

## karte migrácie Rustu

.
[nikdy neprechádza na záložnú verziu. Vráti chybu peeru a nemá vlastný](../../cards/rust.md).

- `Discover` časový limit.
  prechádza na záložnú verziu pri akejkoľvek chybe JSON-RPC z overovacej požiadavky okrem moderných
- `Auto` chýb
  , a `-32022`, `-32021`. Testy to ukazujú pre `-32020`HTTP `-32601`,
  `-32602`, `-32000`, `-32600` (, a). Prechádza na záložnú verziu aj po `-32010`10 sekundách ticha. Tento časový limit sa nedá nastaviť.
  Po
- prechode na záložnú verziu nemá `Auto` požiadavka žiadny časový limit. Oba režimy obalte pri `initialize` spúšťaní pomocou
  . `tokio::time::timeout` Úspešná odpoveď, ktorá nie je
- , napríklad `DiscoverResult`, zastaví oba režimy `{}`s
  . Tabuľka stdio v tejto lekcii označuje takúto odpoveď za starú verziu, takže `ExpectedInitResult`neprejde na záložnú verziu tam, kde to lekcia povoľuje.
  Cez HTTP zostáva odpoveď 401 alebo 403 chybou transportu, takže `Auto` neprejde na nižšiu verziu.
- vracia `Auto` hodnotu v oboch prípadoch,
  ale `auth_challenge()` iba pri 401. `WWW-Authenticate` rmcp nekontroluje
  podľa `is_authorization_required()` na strane `true` klienta. Overte ho sami, ako to robí
- NEOVERENÉ `structuredContent` Ostatné platformy `outputSchema` Testy sme spustili iba vo Windows s
  toolchainom. Zostavenia pre Linux, macOS a MSVC sme `try_tool` nespustili.

## Formátovanie a linty

- **ani.** neboli nainštalované vo
  `x86_64-pc-windows-gnu` overovacom toolchaine, preto sme ich
  ani
- **nespustili..** `rustfmt` Nepokryté `clippy` Testy nevykonávajú
  opakovanie, `cargo fmt --check` ani `cargo clippy` počas overovacej požiadavky, kolá MRTR
  ani rozšírenie
- **Tasks. Žiadny zmrazený peer v tejto lekcii tieto odpovede nevytvára..** Ďalšie platformy `-32022` na nástrojoch
  `-32020` Krok 0 `-32021` Krok 1 `input_required` Krok 2
  Krok 3

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->