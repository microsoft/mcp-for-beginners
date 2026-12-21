# Testování staršího protějšku v Rustu

> Tato lekce se zaměřuje na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tento projekt Cargo spouští cvičení této lekce se starším protějškem/a moderním protějškem pomocí
oficiálního SDK pro Rust, `rmcp` 3.12.1. Testy spouštějí zmrazené protějšky v Pythonu v
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), připojují se pomocí jednotlivých režimů životního cyklu rmcp a zaznamenávají
každou zprávu JSON-RPC. Ověřují, která revize byla spuštěna, selžou při tichém
přechodu na starší verzi a jinak hlásí nepodporovanou funkci než neúspěšnou.
Nejprve si přečtěte [lekci](../../README.md) a
[kartu k migraci na Rust](../../cards/rust.md) .

## Předpoklady

- Rust 1.100.1 (edice 2024, `rust-version = "1.100"`). Crate pevně určuje verzi
  `rmcp = "=3.12.1"`, která je commitnutá, proto vždy předejte `Cargo.lock` .
  `--locked`.
- Python 3.13 na `PATH` jako `python`. Protokoly používají pouze standardní knihovnu,
  takže není třeba nic instalovat. Chcete-li použít jiný interpret, nastavte `PYTHON`
  proměnnou prostředí na jeho cestu.

HTTP testy používají transport reqwest z rmcp bez TLS, takže sestavení
nevyžaduje kompilátor C. V případě nástrojového řetězce Windows GNU postupujte podle
[poznámek k nástrojovému řetězci Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
z lekce 17.

## Spuštění testů

Z této složky spusťte:

```powershell
cargo test --locked
```

Očekávejte čtyři řádky s výsledky, jeden pro každý testovací binární soubor:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` trvá přibližně 13 sekund, protože `Auto` čeká 10 sekund
na protějšek, který mlčí, než přejde na záložní možnost. Každé spuštění má časový limit,
takže nefunkční protějšek způsobí selhání testu, místo aby test uvázl.

## Obsah projektu

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) obsahuje pomocné funkce. Odpovídají
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` obaluje libovolný transport klienta rmcp a zapisuje každou zprávu do
    `Trace`, ve stejném `{"dir", "message"}` formátu jako trasování v Pythonu.
  - `connect` volá `serve_with_lifecycle` uvnitř `tokio::time::timeout`.
  - `refuse_downgrade` selže, pokud rmcp nevybere 2026-07-28.
  - `prove_revision` a `require_modern` určují pouze z trasování, která
    revize byla spuštěna.
  - `try_tool` a `try_resources` vracejí `ok`, `unsupported`, nebo `failed`.
  - `check_output` kontroluje `structuredContent` podle
    `outputSchema`nástroje. Pokrývá `type`, `properties`, `required`a `items`,
    což pro nástroj této lekce stačí. V produkčním prostředí použijte plnohodnotný validátor JSON Schema
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) pokrývá, jak `Discover` vybírají revizi. `Auto`
  pokrývá odpovědi Streamable HTTP.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) pokrývá nepodporované a neúspěšné
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) výsledky a výstupní schéma.
  Protokoly jsou:

Protějšek

| Chování | s |
| --- | --- |
| `auth_error_peer.py` serverem přísně dodržujícím verzi 2026-07-28. Odmítá `WEATHER_TOKEN=let-me-in` | s `initialize` . Bez tokenu `-32022`vrací `get_forecast` zmrazený server verze 2025-11-25, který má pouze schopnost `-32010`. |
| `legacy_peer.py --discover-error <reply>` | . `tools` určuje, jak odpovídá `<reply>` Čte požadavky a nikdy neodpovídá. `server/discover`. |
| `broken_peer.py --mode silent` | Zmrazený server Streamable HTTP verze 2025-11-25, který odpovídá |
| `http_peer.py --discover-status <status>` | s `server/discover` Co každý test ověřuje `<status>`. |

## Test

| Co ověřuje | Pravidlo specifikace | vybere 2026-07-28. Provozní komunikace je |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` , bez `server/discover`, `tools/list`, `tools/call`vrací `initialize`. `get_forecast` odpovídající jeho `structuredContent` , a `outputSchema`přijme trasování. `require_modern` Klient podporující obě éry | BY MĚL "**provést sondu pomocí** před odesláním jakéhokoli jiného požadavku“ `server/discover` stdio ([Vůči](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | , a `-32601`, `-32602`vrátí chybu protějšku poté, co odešle pouze `-32000`, `Discover` odesílá `server/discover`. `Auto` na verzi 2025-11-25 a vybere 2025-11-25, a `initialize` zachytí ji. Výsledek `refuse_downgrade` zastaví oba režimy pomocí `{}` . Vůči modernímu protějšku `ExpectedInitResult`také vybere 2026-07-28. `Auto` „Záložní postup | NESMÍ **být navázán na jeden konkrétní chybový kód“** stdio ([. Klient určený pouze pro moderní verzi selže při připojení ke staršímu serveru: „Na stdio by klienti](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))MĚLI **nejprve odeslat, aby došlo k deterministickému selhání; klient pak uživateli zobrazí srozumitelnou chybu“** versioning `server/discover` Bez ([požádá záložní postup o 2026-07-28, tedy o](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | . Starší protějšek přesto odpoví verzí 2025-11-25. `legacy_version`Chování SDK. Viz `initialize` kartu `ClientConfig` Ochrana trasování odmítne trasování verze 2025-11-25, i když volání nástroje proběhlo úspěšně. Neúspěšné volání | zanechá neověřené trasování, které ochrana také odmítne. [Stejné pravidlo pro správu verzí: zobrazte srozumitelnou chybu, nespouštějte tiše.](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | po 10 sekundách ticha přejde na záložní možnost. `Discover` se samo nevrátí, takže jej zastaví limit volajícího | zde 3 sekundy |
| `silent_peers_are_bounded` | `Auto` . Po přechodu na záložní možnost `Discover` čeká bez vlastního limitu, takže nefunkční protějšek zastaví pouze limit volajícího (zde 13 sekund) Protějšek, který „neodpoví v přiměřené lhůtě“, je starší `Auto` stdio `initialize` Odpověď 401 nebo 403 na (zastaví oba režimy; vrácená). | výzva od ([. Žádný z režimů neodesílá](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Odpovědi 401 a 403 pocházejí z `server/discover` autorizace `WWW-Authenticate` , nikoli ze správy verzí, takže nedokládají éru `auth_challenge()`zásada lekce `initialize`. | rmcp změní prázdnou odpověď 400 na [vrátí ji;](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)přejde na záložní verzi 2025-11-25. (Klient podporující obě éry). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | MŮŽE `-32600`. `Discover` zjistit, kterou éru server implementuje, tak, že nejprve zkusí moderní požadavek. Na `Auto` , klient | BY MĚL "**před přechodem na záložní možnost zkontrolovat tělo odpovědi“** Streamable HTTP `400 Bad Request`Starší protějšek nemá schopnost **ani** nástroj. Obojí je ([, a provozní komunikace neobsahuje](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | a pouze jednu `resources` , pro `get_alerts` Obě strany `unsupported`MUSÍ `resources/list` „Používat pouze schopnosti, které byly úspěšně vyjednány“ `tools/call`životní cyklus 2025-11-25 `get_forecast`. | Bez tokenu **vrátí** . Výsledek je ([, klient zůstane na verzi 2026-07-28 a nic neodešle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | , v obou režimech. `get_forecast` Éru určuje pouze sonda. Neúspěšné volání není důvodem k přechodu na starší verzi `-32010`zásada lekce `failed`Když protějšek odmítne `initialize`s | vrátí (považuje to za starší verzi, odešle). |
| `a_guarded_discover_fails_both_modes` | a vrátí `server/discover` s `-32010`, `Discover` a chybou přísného protějšku `-32010`. `Auto` Cokoli jiného než rozpoznaná moderní chyba „identifikuje starší server“ `initialize`versioning `LegacyFallbackFailed` . Zásady této lekce nepřecházejí na starší verzi při chybě oprávnění; v Rustu použijte `-32010` pro tento případ. `-32022`. | S ([rmcp](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions))vrátí neplatný `Discover` jako úspěch. |
| `output_that_breaks_the_schema_is_a_failure` | hlásí `--bad-output`, v obou érách. `call_tool` „Servery `structuredContent` MUSÍ `try_tool` poskytovat strukturované výsledky odpovídající tomuto schématu. Klienti `failed`BY MĚLI | ověřovat strukturované výsledky podle tohoto schématu“ **tools** Dva jednotkové testy v **ověřují** a to, že ([označí požadavek bez verze 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Co rmcp dělá a nedělá `src/lib.rs` Tato chování jsme pozorovali v rmcp 3.12.1. Řádky zdrojového kódu najdete v `check_output` kartě k migraci na Rust
`prove_revision` se nikdy nevrátí na starší verzi. Vrátí chybu protějšku a nemá vlastní `_meta` časový limit.

## při sondě přejde na záložní možnost při libovolné chybě JSON-RPC, kromě moderních

chyb
[, a](../../cards/rust.md).

- `Discover` . Testy to ukazují pro
  HTTP
- `Auto` , a
  . Na záložní možnost přejde také po `-32022`, `-32021`10 sekundách ticha. Tento časový limit nelze konfigurovat. `-32020`Po přechodu na záložní možnost nemá `-32601`,
  `-32602`, `-32000`, `-32600` (požadavek žádný časový limit. Zabalte)spuštění do `-32010`v obou režimech.
  Úspěšná odpověď, která není
- , například `Auto` , zastaví oba režimy `initialize` pomocí
  . Tabulka stdio v této lekci klasifikuje takovou odpověď jako `tokio::time::timeout` starší verzi, takže
- nepřejde na záložní možnost tam, kde to lekce připouští. `DiscoverResult`Přes HTTP zůstává odpověď 401 nebo 403 chybou transportu, takže `{}`neprovede
  přechod na nižší verzi. `ExpectedInitResult`vrátí
  hodnotu pro obě, `Auto` ale
- platí `Auto` pouze pro 401.
  rmcp nekontroluje `auth_challenge()` podle `WWW-Authenticate` na straně
  klienta. Ověřte ji sami, jak to dělá `is_authorization_required()` . `true` NEOVĚŘENO
- Ostatní platformy `structuredContent` Testy jsme spustili pouze ve Windows s nástrojovým řetězcem `outputSchema` . Sestavení pro Linux, macOS a MSVC nebyla
  spuštěna. `try_tool` Formátování a lintování

## a

- **nebyly nainstalovány v.** ověřovacím nástrojovém řetězci, takže
  `x86_64-pc-windows-gnu` a
  nebyly
- **spuštěny..** `rustfmt` Nepokryto `clippy` Testy neprocvičují
  opakování pokusu, `cargo fmt --check` ani `cargo clippy` na sondě, kola MRTR
  ani rozšíření
- **Tasks. Žádný zmrazený protějšek v této lekci nevytváří takové odpovědi..** Další platformy `-32022` Ověřili jsme pouze testy ve Windows s nástrojovým řetězcem
  `-32020` . Sestavení pro Linux, macOS a MSVC jsme nespouštěli. `-32021` Formátování a lintování `input_required` a
  nebyly v ověřovacím nástrojovém řetězci nainstalovány, proto jsme je nespouštěli.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->