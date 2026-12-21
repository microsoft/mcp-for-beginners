# Vježba sa starim peerom u Rustu

> Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovaj Cargo projekt pokreće lekcijsku vježbu sa starim peerom/i modernim peerom koristeći
službeni Rust SDK, `rmcp` 3.12.1. Testovi pokreću zamrznute Python peerove iz
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), povezuju se koristeći svaki način rada rmcp životnog ciklusa i bilježe
svaku JSON-RPC poruku. Dokazuju koja je revizija pokrenuta, otkrivaju neprimjetno
vraćanje na stariju verziju i razlikuju nepodržanu značajku od neuspješne.
Prvo pročitajte [lekciju](../../README.md) i
[karticu za migraciju na Rust](../../cards/rust.md) .

## Preduvjeti

- Rust 1.100.1 (izdanje 2024., `rust-version = "1.100"`). Paket fiksira verziju
  `rmcp = "=3.12.1"`, a `Cargo.lock` je predana u repozitorij, stoga uvijek navedite
  `--locked`.
- Python 3.13 na `PATH` kao `python`. Peerovi koriste samo standardnu biblioteku,
  pa ne treba ništa instalirati. Za korištenje drugog interpretera postavite `PYTHON`
  varijablu okruženja na njegovu putanju.

HTTP testovi koriste rmcp-ov reqwest transport bez TLS-a, pa za izgradnju nije
potreban C prevoditelj. Za Windows GNU alatni lanac slijedite upute za
[Windows GNU alatni lanac](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
iz lekcije 17.

## Pokretanje testova

U ovoj mapi pokrenite:

```powershell
cargo test --locked
```

Očekujte četiri retka s rezultatima, po jedan za svaku testnu binarnu datoteku:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` traje oko 13 sekundi jer `Auto` čeka 10 sekundi
na peer koji ne odgovara prije prelaska na stariju verziju. Svako pokretanje ima vremensko ograničenje,
pa će neispravan peer uzrokovati pad testa, a ne njegovo beskonačno čekanje.

## Sadržaj projekta

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) sadrži pomoćne funkcije. One oponašaju
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` omata svaki rmcp klijentski transport i zapisuje svaku poruku u
    `Trace`, u istom `{"dir", "message"}` obliku kao Pythonovi zapisi praćenja.
  - `connect` poziva `serve_with_lifecycle` unutar `tokio::time::timeout`.
  - `refuse_downgrade` ne uspijeva ako rmcp nije odabrao 2026-07-28.
  - `prove_revision` i `require_modern` određuju samo na temelju zapisa praćenja koja je
    revizija pokrenuta.
  - `try_tool` i `try_resources` vraćaju `ok`, `unsupported`, odnosno `failed`.
  - `check_output` provjerava `structuredContent` u odnosu na alatov
    `outputSchema`. Obuhvaća `type`, `properties`, `required`, kao i `items`,
    što je dovoljno za alat u ovoj lekciji. U produkciji koristite potpuni validator JSON sheme
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) obuhvaća kako `Discover` i `Auto`
  odabiru reviziju.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) obuhvaća odgovore Streamable HTTP-a.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) obuhvaća nepodržane i neuspješne
  ishode te izlaznu shemu.

Peerovi su:

| Peer | Ponašanje |
| --- | --- |
| `auth_error_peer.py` s `WEATHER_TOKEN=let-me-in` | Strogi poslužitelj za 2026-07-28. Odbija `initialize` s `-32022`. Bez tokena, `get_forecast` vraća `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Zamrznuti poslužitelj za 2025-11-25 sa samo mogućnošću `tools` . `<reply>` određuje kako odgovara `server/discover`. |
| `broken_peer.py --mode silent` | Čita zahtjeve i nikad ne odgovara. |
| `http_peer.py --discover-status <status>` | Zamrznuti poslužitelj Streamable HTTP-a za 2025-11-25 koji odgovara `server/discover` s `<status>`. |

## Što svaki test dokazuje

| Test | Što dokazuje | Pravilo specifikacije |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` odabire 2026-07-28. Poruke na žici su `server/discover`, `tools/list`, `tools/call`, bez `initialize`. `get_forecast` vraća `structuredContent` koji odgovara njegovu `outputSchema`, a `require_modern` prihvaća zapis praćenja. | Klijent za obje ere "**TREBAO BI** ispitati pomoću `server/discover` prije slanja bilo kojeg drugog zahtjeva" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | U odnosu na `-32601`, `-32602`, i `-32000`, `Discover` vraća pogrešku peera nakon slanja samo `server/discover`. `Auto` šalje `initialize` za 2025-11-25 i odabire 2025-11-25 te `refuse_downgrade` hvata je. Rezultat `{}` zaustavlja oba načina rada s `ExpectedInitResult`. U odnosu na moderni peer, `Auto` također odabire 2026-07-28. | „Vraćanje na stariju verziju **NE SMIJE** ovisiti o jednom određenom kodu pogreške” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Klijent namijenjen samo modernoj verziji ne uspijeva s naslijeđenim poslužiteljem: „Na stdio klijenti **TREBALI BI** prvo poslati `server/discover` kako bi deterministički zakazali; klijent zatim korisniku prikazuje konkretnu poruku o pogrešci” ([verzioniranje](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Bez `legacy_version`, vraćanje na stariju verziju `initialize` traži 2026-07-28, `ClientConfig` verziju. Naslijeđeni peer i dalje odgovara za 2025-11-25. | ponašanje SDK-a. Pogledajte [karticu](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Zaštita zapisa praćenja odbacuje zapis za 2025-11-25 čak i ako je poziv alata uspio. Neuspjeli poziv `Discover` ostavlja nedokazan zapis praćenja, koji zaštita također odbacuje. | Isto pravilo verzioniranja: prikažite konkretnu poruku o pogrešci, nemojte neprimjetno nastaviti s radom. |
| `silent_peers_are_bounded` | `Auto` vraća se na stariju verziju nakon 10 sekundi tišine. `Discover` nikad se sam ne vraća, pa ga ograničenje pozivatelja (ovdje 3 sekunde) zaustavlja. Nakon što se `Auto` vrati na stariju verziju, čeka na `initialize` bez vlastitog vremenskog ograničenja, pa se neispravan peer zaustavlja samo ograničenjem pozivatelja (ovdje 13 sekundi). | Peer koji „ne odgovori unutar razumnog vremenskog ograničenja” smatra se naslijeđenim ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Odgovor 401 ili 403 na `server/discover` zaustavlja oba načina rada, uz `WWW-Authenticate` izazov za provjeru autentičnosti iz `auth_challenge()`. Nijedan ne šalje `initialize`. | Odgovori 401 i 403 proizlaze iz [autorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), a ne verzioniranja, stoga ne dokazuju eru (pravilo lekcije). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp pretvara prazan odgovor 400 u `-32600`. `Discover` ga vraća; `Auto` vraća se na 2025-11-25. | Klijent za obje ere "**MOŽE** utvrditi koju eru poslužitelj implementira tako da najprije pokuša poslati moderni zahtjev. Na `400 Bad Request`, klijent **TREBAO BI** pregledati tijelo odgovora prije vraćanja na stariju verziju” ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Naslijeđeni peer nema mogućnost `resources` niti alat `get_alerts` . Oba su `unsupported`, a poruke na žici nemaju `resources/list` i sadrže samo jedan `tools/call`, za `get_forecast`. | Obje strane **MORAJU** „Koristiti samo mogućnosti koje su uspješno dogovorene” ([životni ciklus za 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Bez tokena, `get_forecast` vraća `-32010`. Ishod je `failed`, klijent ostaje na 2026-07-28 i ništa ne šalje `initialize`, ni u jednom načinu rada. | Eru određuje samo ispitivanje. Neuspjeli poziv znači da provjera nije uspjela (pravilo lekcije). |
| `a_guarded_discover_fails_both_modes` | Kad peer odbije `server/discover` s `-32010`, `Discover` vraća `-32010`. `Auto` tretira to kao naslijeđenu verziju, šalje `initialize`i vraća `LegacyFallbackFailed` s `-32010` te strogi peerov `-32022`. | Sve osim prepoznate moderne pogreške „označava naslijeđeni poslužitelj” ([verzioniranje](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Pravilo lekcije ne dopušta vraćanje na stariju verziju zbog pogreške s dozvolama; u Rustu za to koristite `Discover` . |
| `output_that_breaks_the_schema_is_a_failure` | Uz `--bad-output`, rmcp `call_tool` vraća neispravan `structuredContent` kao uspjeh. `try_tool` prijavljuje `failed`, u obje ere. | „Poslužitelji **MORAJU** davati strukturirane rezultate koji su u skladu s ovom shemom. Klijenti **TREBALI BI** provjeravati jesu li strukturirani rezultati u skladu s ovom shemom” ([alati](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Dva jedinična testa u `src/lib.rs` provjeravaju `check_output` te da
`prove_revision` označava zahtjev bez verzije 2026-07-28 `_meta` .

## Što rmcp radi, a što ne

Ta smo ponašanja uočili u rmcp-u 3.12.1. Izvorne retke potražite u
[kartici za migraciju na Rust](../../cards/rust.md).

- `Discover` nikad se ne vraća na stariju verziju. Vraća pogrešku peera i nema vlastito
  vremensko ograničenje.
- `Auto` vraća se na stariju verziju nakon bilo koje JSON-RPC pogreške pri ispitivanju, osim modernih
  pogrešaka `-32022`, `-32021`, kao i `-32020`. Testovi to prikazuju za `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), te `-32010`. Vraća se i nakon
  10 sekundi tišine. To se vremensko ograničenje ne može konfigurirati.
- Nakon što se `Auto` vrati na stariju verziju, `initialize` zahtjev nema vremensko ograničenje. Omotajte
  pokretanje `tokio::time::timeout` u oba načina rada.
- Uspješan odgovor koji nije `DiscoverResult`, primjerice `{}`, zaustavlja oba načina rada
  s `ExpectedInitResult`. Tablica za stdio u lekciji klasificira taj odgovor kao
  naslijeđenog, stoga `Auto` se ne vraća na stariju verziju u slučaju u kojemu lekcija to dopušta.
- Preko HTTP-a, odgovor 401 ili 403 ostaje pogreška transporta, pa se `Auto` ne
  vraća na stariju verziju. `auth_challenge()` vraća vrijednost `WWW-Authenticate` za oba,
  ali `is_authorization_required()` se odnosi `true` samo na 401.
- rmcp ne provjerava `structuredContent` u odnosu na `outputSchema` na
  klijentu. Provjerite je sami, kao što to `try_tool` čini.

## NIJE PROVJERENO

- **Ostale platforme.** Testove smo pokrenuli samo u sustavu Windows s
  `x86_64-pc-windows-gnu` alatnim lancem. Nismo
  ih pokrenuli u sustavima Linux i macOS ni u MSVC-u.
- **Formatiranje i statičke provjere.** `rustfmt` te `clippy` nisu bili instalirani u
  alatnom lancu za provjeru, pa `cargo fmt --check` ih `cargo clippy` nismo
  pokrenuli.
- **Nije obuhvaćeno.** Testovi ne provjeravaju `-32022` ponovni pokušaj,
  `-32020` niti `-32021` u ispitivanju, krugove MRTR `input_required` ni proširenje
  Tasks. Nijedan zamrznuti peer u ovoj lekciji ne daje takve odgovore.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->