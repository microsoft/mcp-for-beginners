# Cvičenie so starým peerom v Rust

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tento projekt Cargo spúšťa cvičenie lekcie so starým peerom/a moderným peerom pomocou
oficiálneho Rust SDK, `rmcp` 3.12.1. Testy spúšťajú zmrazené Python peery v
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), pripájajú sa pomocou jednotlivých režimov životného cyklu rmcp a zaznamenávajú
každú správu JSON-RPC. Dokazujú, ktorá revízia sa použila, zlyhajú pri tichom
prechode na staršiu verziu a odlíšia nepodporovanú funkciu od zlyhania.
Najprv si prečítajte [lekciu](../../README.md) a
[kartičku k migrácii na Rust](../../cards/rust.md) .

## Predpoklady

- Rust 1.100.1 (edícia 2024, `rust-version = "1.100"`). Crate pripína
  `rmcp = "=3.12.1"`a `Cargo.lock` je zahrnutý v commite, preto vždy odovzdávajte
  `--locked`.
- Python 3.13 v `PATH` ako `python`. Peery používajú iba štandardnú knižnicu,
  takže nič netreba inštalovať. Ak chcete použiť iný interpret, nastavte premennú `PYTHON`
  prostredia na jeho cestu.

Testy HTTP používajú transport reqwest v rmcp bez TLS, takže pri zostavení
netreba kompilátor C. V prípade nástrojového reťazca Windows GNU postupujte podľa
[pokynov k nástrojovému reťazcu Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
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
na tichého peera, kým prejde na záložný režim. Každé spustenie má časový limit,
takže chybný peer spôsobí zlyhanie testu namiesto toho, aby ho zablokoval.

## Čo projekt obsahuje

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) obsahuje pomocné funkcie. Zrkadlia
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` obaľuje ľubovoľný transport klienta rmcp a zapisuje každú správu do súboru
    `Trace`, v rovnakom `{"dir", "message"}` formáte ako trasovania Pythonu.
  - `connect` volá `serve_with_lifecycle` v rámci `tokio::time::timeout`.
  - `refuse_downgrade` zlyhá, ak rmcp nevybral 2026-07-28.
  - `prove_revision` a `require_modern` určujú iba podľa trasovania, ktorá
    revízia sa použila.
  - `try_tool` a `try_resources` vracajú `ok`, `unsupported`, alebo `failed`.
  - `check_output` kontroluje `structuredContent` podľa
    `outputSchema`. Pokrýva `type`, `properties`, `required`a `items`,
    čo postačuje pre nástroj v tejto lekcii. V produkčnom prostredí použite úplný validátor schém JSON
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) vysvetľuje, ako `Discover` a `Auto`
  vyberajú revíziu.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) vysvetľuje odpovede Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) vysvetľuje nepodporované a neúspešné
  výsledky aj výstupnú schému.

Peery sú:

| Peer | Správanie |
| --- | --- |
| `auth_error_peer.py` s `WEATHER_TOKEN=let-me-in` | Prísny server 2026-07-28. Odmieta požiadavky `initialize` s `-32022`. Bez tokenu `get_forecast` vracia `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Zmrazený server 2025-11-25, ktorý podporuje iba `tools` funkciu. `<reply>` určuje, ako odpovedá `server/discover`. |
| `broken_peer.py --mode silent` | Číta požiadavky a nikdy neodpovedá. |
| `http_peer.py --discover-status <status>` | Zmrazený server Streamable HTTP 2025-11-25, ktorý odpovedá `server/discover` s `<status>`. |

## Čo dokazuje každý test

| Test | Čo dokazuje | Pravidlo špecifikácie |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` vyberie 2026-07-28. Prenos obsahuje `server/discover`, `tools/list`, `tools/call`, bez `initialize`. `get_forecast` vracia `structuredContent` zodpovedajúcu jeho `outputSchema`, a `require_modern` prijme trasovanie. | Klient podporujúci obe obdobia "**SHOULD** vykonať sondu pomocou `server/discover` pred odoslaním akejkoľvek inej požiadavky“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | V prípade `-32601`, `-32602`a `-32000`, `Discover` vracia chybu peera po odoslaní iba `server/discover`. `Auto` odošle `initialize` pri 2025-11-25 a vyberie 2025-11-25; `refuse_downgrade` ju zachytí. Výsledok `{}` zastaví oba režimy s chybou `ExpectedInitResult`. V prípade moderného peera `Auto` tiež vyberie 2026-07-28. | „Záložný režim **MUST NOT** byť podmienený jedným konkrétnym kódom chyby“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Klient určený iba pre modernú verziu zlyhá pri staršom serveri: „Klienti používajúci stdio **SHOULD** najprv odoslať `server/discover` a tak deterministicky zlyhať; klient potom používateľovi zobrazí zrozumiteľnú chybu“ ([verziovania](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Bez `legacy_version`záložný režim `initialize` žiada o 2026-07-28, teda o `ClientConfig` verziu. Starší peer stále odpovedá s verziou 2025-11-25. | Správanie SDK. Pozrite si [kartičku](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Ochrana trasovania odmietne trasovanie 2025-11-25, aj keď volanie nástroja prebehlo úspešne. Neúspešné volanie `Discover` zanechá neoverené trasovanie, ktoré ochrana tiež odmietne. | Rovnaké pravidlo verziovania: zobrazte zrozumiteľnú chybu, nespúšťajte ho potichu. |
| `silent_peers_are_bounded` | `Auto` po 10 sekundách ticha prejde na záložný režim. `Discover` samo od seba nikdy nevráti výsledok, takže časový limit volajúceho ((tu 3 sekundy)) ho zastaví. Po prechode na záložný režim `Auto` čaká na `initialize` bez vlastného časového limitu, takže nefunkčného peera zastaví iba časový limit volajúceho ((tu 13 sekúnd)). | Peer, ktorý „neodpovie v primeranom časovom limite“, sa považuje za starší ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Odpoveď 401 alebo 403 na `server/discover` zastaví oba režimy s výzvou `WWW-Authenticate` z `auth_challenge()`. Ani jeden neodošle `initialize`. | Odpovede 401 a 403 pochádzajú z [autorizácie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nie z verziovania, preto nedokazujú použitie určitého obdobia (pravidlo lekcie). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp zmení prázdnu odpoveď 400 na `-32600`. `Discover` ju vráti; `Auto` prejde na 2025-11-25. | Klient podporujúci obe obdobia "**MAY** zistiť, ktoré obdobie server používa, tak, že najprv skúsi modernú požiadavku. V prípade `400 Bad Request`klient **SHOULD** pred prechodom na staršiu verziu skontrolovať telo odpovede“ ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Starší peer nemá funkciu `resources` ani nástroj `get_alerts` . Obe sú `unsupported`, a prenos neobsahuje `resources/list` a obsahuje iba jedno `tools/call`, pre `get_forecast`. | Obe strany **MUST** „Používať iba funkcie, ktorých vyjednávanie prebehlo úspešne“ ([životný cyklus 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Bez tokenu `get_forecast` vracia `-32010`. Výsledok je `failed`, klient zostáva pri 2026-07-28 a nič neodošle `initialize`, v žiadnom z režimov. | Obdobie určuje iba sonda. Neúspešné volanie neznamená, že sa obdobie podarilo zistiť (pravidlo lekcie). |
| `a_guarded_discover_fails_both_modes` | Keď peer odmietne `server/discover` s `-32010`, `Discover` vráti `-32010`. `Auto` považuje to za staršiu verziu, odošle `initialize`a vráti `LegacyFallbackFailed` s `-32010` a prísny peer odpovie `-32022`. | Čokoľvek okrem rozpoznanej modernej chyby „identifikuje starší server“ ([verziovania](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Pravidlá lekcie neumožňujú prechod na staršiu verziu pri chybe oprávnení; v Ruste na to použite `Discover` . |
| `output_that_breaks_the_schema_is_a_failure` | Pri `--bad-output`rmcp `call_tool` vráti neplatný `structuredContent` ako úspešný výsledok. `try_tool` hlási `failed`, v oboch obdobiach. | „Servery **MUST** poskytovať štruktúrované výsledky, ktoré zodpovedajú tejto schéme. Klienti **SHOULD** overovať, či štruktúrované výsledky zodpovedajú tejto schéme“ ([nástrojov](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Dva jednotkové testy v `src/lib.rs` kontrolujú `check_output` a to, že
`prove_revision` označí požiadavku bez verzie 2026-07-28 `_meta` .

## Čo rmcp robí a čo nie

Tieto správania sme pozorovali v rmcp 3.12.1. Odkazy na zdrojový kód nájdete v
[kartičke k migrácii na Rust](../../cards/rust.md).

- `Discover` nikdy neprejde na staršiu verziu. Vráti chybu peera a nemá vlastný
  časový limit.
- `Auto` pri sonde prejde na staršiu verziu pri každej chybe JSON-RPC okrem moderných
  chýb `-32022`, `-32021`a `-32020`. Testy to dokazujú pre `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)a `-32010`. Prejde tiež na staršiu verziu po
  10 sekundách ticha. Tento časový limit sa nedá konfigurovať.
- Po tom, čo `Auto` prejde na staršiu verziu, nemá `initialize` požiadavka žiadny časový limit. Obaľte
  spustenie do `tokio::time::timeout` v oboch režimoch.
- Úspešná odpoveď, ktorá nie je `DiscoverResult`, napríklad `{}`, zastaví oba režimy
  s `ExpectedInitResult`. Tabuľka pre stdio v lekcii klasifikuje túto odpoveď ako
  staršiu verziu, preto `Auto` neprejde na staršiu verziu v prípadoch, keď to lekcia povoľuje.
- Cez HTTP zostáva odpoveď 401 alebo 403 chybou transportu, preto `Auto` neprejde
  na staršiu verziu. `auth_challenge()` vracia `WWW-Authenticate` hodnotu pre obe,
  ale `is_authorization_required()` iba v prípade 401. `true` platí iba pre 401.
- rmcp nekontroluje `structuredContent` podľa `outputSchema` na strane
  klienta. Overte ju sami, tak ako to robí `try_tool` .

## NEOVERENÉ

- **Ďalšie platformy.** Testy sme spustili iba v systéme Windows s nástrojovým reťazcom
  `x86_64-pc-windows-gnu` . Zostavenia pre Linux, macOS a MSVC sme
  nespustili.
- **Formátovanie a lintery.** `rustfmt` a `clippy` neboli nainštalované v
  nástrojovom reťazci na overenie, preto sme `cargo fmt --check` a `cargo clippy` nespustili.
  —
- **Nepokryté prípady.** Testy neoverujú `-32022` opakovanie pokusu,
  `-32020` ani `-32021` kolá MRTR `input_required` ani rozšírenie
  Tasks. V tejto lekcii žiadny zmrazený peer takéto odpovede neposkytuje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->