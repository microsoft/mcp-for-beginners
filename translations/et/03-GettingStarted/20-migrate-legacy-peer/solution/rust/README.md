# Vana partneri harjutus Rustis

> See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See Cargo projekt käivitab õppetunni vana partneri/uue partneriga harjutuse, kasutades
ametlikku Rusti SDK-d, `rmcp` 3.12.1. Testid käivitavad külmutatud Pythoni partnerid
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), loovad ühenduse iga rmcp elutsüklirežiimiga ja salvestavad
iga JSON-RPC-sõnumi. Need tõestavad, milline versioon käivitati, nurjuvad vaikse
tagasilanguse korral ning eristavad toetamata funktsiooni ebaõnnestunud funktsioonist.
Lugege kõigepealt [õppetundi](../../README.md) ja
[Rusti migreerimiskaarti](../../cards/rust.md) .

## Eeltingimused

- Rust 1.100.1 (väljaanne 2024, `rust-version = "1.100"`). Crate määrab versiooniks
  `rmcp = "=3.12.1"`, ja `Cargo.lock` on sisse kantud, seega edastage alati
  `--locked`.
- Python 3.13 versiooniga `PATH` nagu `python`. Partnerid kasutavad ainult standardteeki,
  seega pole midagi installida. Teise interpretaatori kasutamiseks seadke `PYTHON`
  keskkonnamuutuja selle teele.

HTTP-testid kasutavad rmcp-i TLS-ita reqwest-transporti, seega kompileerimiseks pole vaja
C-kompilaatorit. Windowsi GNU tööriistaahela korral järgige
[Windowsi GNU tööriistaahela juhiseid](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
õppetunnist 17.

## Testide käivitamine

Käivitage selles kaustas:

```powershell
cargo test --locked
```

Oodake nelja tulemusrida, üks iga testibinaari kohta:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` kestab umbes 13 sekundit, sest `Auto` ootab 10 sekundit
vaikiva partneri puhul enne varurežiimile lülitumist. Iga käivitus toimub ajalimiidi piires,
seega põhjustab rikkis partner testi nurjumise, mitte selle lõputu ootamise.

## Projekti sisu

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) sisaldab abifunktsioone. Need jäljendavad
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` ümbritseb mis tahes rmcp-i klienditransporti ja kirjutab iga sõnumi
    `Trace`faili, samas `{"dir", "message"}` vormingus nagu Pythoni jäljed.
  - `connect` kutsub `serve_with_lifecycle` sees `tokio::time::timeout`.
  - `refuse_downgrade` nurjub, kui rmcp ei valinud versiooni 2026-07-28.
  - `prove_revision` ja `require_modern` otsustavad ainult jälje põhjal, milline
    versioon käivitati.
  - `try_tool` ja `try_resources` tagastavad `ok`, `unsupported`, või `failed`.
  - `check_output` kontrollib `structuredContent` tööriista
    `outputSchema`vastu. See hõlmab `type`, `properties`, `required`, ning `items`,
    millest selle õppetunni tööriista jaoks piisab. Kasutage tootmiskeskkonnas täielikku JSON Schema valideerijat
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) kirjeldab, kuidas `Discover` ja `Auto`
  valivad versiooni.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) kirjeldab Streamable HTTP vastuseid.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) kirjeldab toetamata ja ebaõnnestunud
  tulemusi ning väljundi skeemi.

Partnerid on järgmised:

| Partner | Käitumine |
| --- | --- |
| `auth_error_peer.py` koos `WEATHER_TOKEN=let-me-in` | Range 2026-07-28 server. See keeldub `initialize` koos `-32022`. Ilma märgita `get_forecast` tagastab `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Külmutatud 2025-11-25 server, millel on ainult `tools` võimekus. `<reply>` määrab, kuidas see vastab `server/discover`. |
| `broken_peer.py --mode silent` | Loeb päringuid ega vasta kunagi. |
| `http_peer.py --discover-status <status>` | Külmutatud 2025-11-25 Streamable HTTP server, mis vastab `server/discover` koos `<status>`. |

## Mida iga test tõestab

| Test | Mida see tõestab | Spetsifikatsiooni reegel |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` valib versiooni 2026-07-28. Juhtmeprotokoll on `server/discover`, `tools/list`, `tools/call`, ilma `initialize`. `get_forecast` tagastab `structuredContent` mis vastab selle `outputSchema`, ja `require_modern` aktsepteerib jälje. | Kahe versiooniga klient "**PEAKS** sondeerima päringuga `server/discover` enne mis tahes muu päringu saatmist" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Vastu `-32601`, `-32602`, ja `-32000`, `Discover` tagastab partneri vea pärast ainult `server/discover`. `Auto` saatmist `initialize` versiooniga 2025-11-25 ning valib versiooni 2025-11-25, ja `refuse_downgrade` püüab selle kinni. Tulemus `{}` peatab mõlemad režiimid veaga `ExpectedInitResult`. Uue partneri puhul `Auto` valib samuti versiooni 2026-07-28. | "Varurežiimi **EI TOHI** siduda ühe kindla veakoodiga" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Ainult uut versiooni toetav klient pärandserveri vastu nurjub: "stdio korral PEAKSID kliendid **PEAKSID** saatma `server/discover` kõigepealt, et nurjumine oleks deterministlik; seejärel kuvab klient kasutajale selge vea" ([versioonimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Ilma `legacy_version`ta proovib varurežiimis `initialize` versiooni 2026-07-28, mis on `ClientConfig` versioon. Pärandpartner vastab siiski versiooniga 2025-11-25. | SDK käitumine. Vt [kaarti](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Jäljekontroll lükkab tagasi versiooni 2025-11-25 jälje, isegi kui tööriistakutse õnnestus. Ebaõnnestunud `Discover` jätab tõendamata jälje, mille kontroll samuti tagasi lükkab. | Sama versioonimisreegel: esitage kasutajale selge viga, ärge jätkake vaikselt. |
| `silent_peers_are_bounded` | `Auto` lülitub pärast 10 sekundit vaikust varurežiimile. `Discover` ei tagasta kunagi iseseisvalt, seega helistaja ajalimiit (siin 3 sekundit) peatab selle. Pärast seda, kui `Auto` lülitub varurežiimile, ootab see `initialize` ilma enda ajalimiidita, seega peatab surnud partneri ainult helistaja ajalimiit (siin 13 sekundit). | Partner, mis "ei vasta mõistliku ajalimiidi jooksul", on pärandpartner ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | 401 või 403 vastus `server/discover` peatab mõlemad režiimid, esitades `WWW-Authenticate` päringu aadressile `auth_challenge()`. Kumbki ei saada `initialize`. | 401 ja 403 tulenevad [autentimisest](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), mitte versioonimisest, seega ei tõenda need versioonierinevust (õppetunni reeglistik). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp muudab tühja 400 vastuse kujule `-32600`. `Discover` tagastab selle; `Auto` lülitub tagasi versioonile 2025-11-25. | Kahe versiooniga klient "**VÕIB** tuvastada serveri rakendatava versiooni, proovides kõigepealt uut päringut. Protokolli `400 Bad Request`korral peaks klient **PEAKS** enne varurežiimile lülitumist vastuse sisu kontrollima" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Pärandpartneril puudub `resources` võimekus ja `get_alerts` tööriist. Mõlemad on `unsupported`, ning juhtmeprotokollis pole `resources/list` ja on ainult üks `tools/call`, järgmistel põhjustel `get_forecast`. | Mõlemad pooled **PEAVAD** "Kasutama ainult võimekusi, mille läbirääkimine õnnestus" ([2025-11-25 elutsükkel](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Ilma märgita `get_forecast` tagastab `-32010`. Tulemuseks on `failed`, klient jääb versioonile 2026-07-28 ja kumbki ei saada `initialize`, kummaski režiimis. | Versiooni määrab ainult sond. Ebaõnnestunud kutse ei anna uurimiseks alust (õppetunni reeglistik). |
| `a_guarded_discover_fails_both_modes` | Kui partner keeldub `server/discover` päringust `-32010`, `Discover` tagastab `-32010`. `Auto` käsitleb klient seda pärandversioonina, saadab `initialize`ja tagastab `LegacyFallbackFailed` koos `-32010` ning range partneri `-32022`. | Kõik muud vead peale tuvastatud uue versiooni vea "tähistavad pärandserverit" ([versioonimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Õppetunni reeglistik ei lülitu õiguste puudumise vea korral varurežiimile; kasutage Rustis selleks `Discover` . |
| `output_that_breaks_the_schema_is_a_failure` | Kui kasutatakse `--bad-output`, tagastab rmcp-i `call_tool` vigase `structuredContent` eduka tulemusena. `try_tool` annab teada `failed`, mõlema versiooni korral. | "Serverid **PEAVAD** tagama struktureeritud tulemused, mis vastavad sellele skeemile. Kliendid **PEAKSID** kontrollima struktureeritud tulemuste vastavust sellele skeemile" ([tööriistad](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Kaks ühikutesti failis `src/lib.rs` kontrollivad `check_output` ning seda, et
`prove_revision` märgib päringu, milles puudub versioon 2026-07-28. `_meta` versioon.

## Mida rmcp teeb ja mida mitte

Vaatlesime rmcp 3.12.1 käitumist. Lähtekoodi read leiate
[Rusti migreerimiskaardilt](../../cards/rust.md).

- `Discover` ei lülitu kunagi varurežiimile. See tagastab partneri vea ja sellel pole oma
  ajalimiiti.
- `Auto` lülitub sondi puhul varurežiimile iga JSON-RPC vea korral, välja arvatud uue versiooni
  vead `-32022`, `-32021`, ning `-32020`. Testid näitavad seda `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP korral), ja `-32010`. Samuti lülitub see varurežiimile pärast
  10 sekundit vaikust. Seda ajalimiiti ei saa seadistada.
- Pärast seda, kui `Auto` lülitub varurežiimile, pole `initialize` päringul ajalimiiti. Ümbritsege
  käivitus `tokio::time::timeout` ajalimiidiga mõlemas režiimis.
- Edukas vastus, mis pole `DiscoverResult`, näiteks `{}`, peatab mõlemad režiimid
  veaga `ExpectedInitResult`. Õppetunni stdio tabel käsitleb seda vastust pärandvastusena, seega
  ei lülitu varurežiimile olukorras, kus õppetund seda lubab. `Auto` ei lülitu varurežiimile seal, kus õppetunni järgi võib seda teha.
- HTTP kaudu jäävad 401 ja 403 transpordivigadeks, seega `Auto` ei
  lülitu vanale versioonile. `auth_challenge()` tagastab mõlema puhul `WWW-Authenticate` väärtuse,
  aga `is_authorization_required()` on saadaval `true` ainult 401 puhul.
- rmcp ei kontrolli `structuredContent` vastavust `outputSchema` kliendi
  poolel. Kontrollige seda ise, nagu `try_tool` teeb.

## KONTROLLIMATA

- **Muud platvormid.** Käivitasime testid ainult Windowsis, kasutades
  `x86_64-pc-windows-gnu` tööriistaahelat. Linuxi, macOS-i ega MSVC järke ei
  käivitatud.
- **Vormindus ja lintimine.** `rustfmt` ja `clippy` polnud
  valideerimise tööriistaahelasse paigaldatud, seega `cargo fmt --check` ja `cargo clippy` ei olnud
  käivitatud.
- **Ei käsitleta.** Testid ei hõlma `-32022` korduskatset,
  `-32020` ega `-32021` MRTR-i voore sondi ajal `input_required` ega
  Tasks-laiendust. Ükski selle õppetunni külmutatud partner ei väljasta selliseid vastuseid.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->