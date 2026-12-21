# Kartica za migraciju Rust

> Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovu karticu upotrijebite za prelazak Rust MCP ravnopravnog čvora s revizije 2025-11-25 na
2026-07-28 uz službeni SDK, `rmcp` 3.12.1. Objašnjava kako klijent
odabire reviziju, tipove odgovora koji podržavaju MRTR i gdje se nalazi stanje poslužitelja
Nema vježbi za proširenja.

Izvorne poveznice vode na
[`rmcp-v3.12.1` oznaku](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Putevi su relativni u odnosu na `crates/rmcp/src`.

## Odaberite ulaznu točku

- **Klijent.** `ServiceExt::serve` i dalje pokreće naslijeđeni `initialize`
  rukovanje povezivanjem (`service/client.rs`, redak 746). Za komunikaciju s verzijom 2026-07-28 pozovite
  `ClientServiceExt::serve_with_lifecycle` (redak 768) s
  `ClientLifecycleMode` (redci 749–762). U
  [napomenama uz izdanje rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  piše da klijenti „uključuju se u ovaj životni ciklus pomoću `serve_with_lifecycle` i
  `ClientLifecycleMode::Discover` ili `Auto`".
- **Poslužitelj.** Vratite podržane verzije iz
  `ServerHandler::supported_protocol_versions`. Ako popis ne sadrži nijednu verziju
  pri rukovanju povezivanjem, rmcp odbija `initialize` pomoću `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, redci 478–505). U slučaju
  HTTP-a upotrijebite `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (preimenovano iz `with_stateful_mode` u
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Kako Discover i Auto odabiru reviziju

Oba načina najprije šalju `server/discover` putem `discover_startup`
(`service/client.rs`, redci 1070–1190):

- Polje `_meta` zahtjeva imenuje svaki unos u `preferred_versions` redom.
  Verzija u `ClientConfig::with_protocol_version` ovdje se ne upotrebljava.
- U načinu `DiscoverResult`rmcp odabire prvu željenu verziju koju
  poslužitelj navodi (`select_protocol_version`, redak 326). Ako se nijedna ne podudara,
  vraća se `NoCompatibleProtocolVersion` (redak 1126). Prazan
  `preferred_versions` vraća se `NoPreferredProtocolVersion` (redak 1083).
- U načinu `-32022`rmcp ponovno pokušava sa sljedećom željenom verzijom koju
  `data.supported` navodi pogreška ili vraća `NoCompatibleProtocolVersion`
  (redak 1169).
- Uspjeh koji nije `DiscoverResult`, primjerice `{}`, vraća se
  `ExpectedInitResult` (redak 1143). Nijedan način ne vraća se na prethodnu mogućnost.
- Svaka druga povezana pogreška JSON-RPC-a označava da je ravnopravni čvor naslijeđeni (redak 1187),
  osim `-32021` i `-32020`, koji predstavljaju moderna odbijanja
  (`is_modern_rejection_code`, redak 973). Pogreške prijenosa vraćaju se, ne
  tretiraju se kao naslijeđene.
- U načinu Streamable HTTP odgovor 4xx na `server/discover` postaje povezana
  pogreška JSON-RPC-a. rmcp zadržava vlastitu pogrešku poslužitelja ili sintetizira `-32600`
  za prazno tijelo ili tijelo s običnim tekstom. Odgovori 401 i 403 ostaju pogreške prijenosa
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  redci 412–454).

Načini se razlikuju samo po tome što se događa nakon toga (`service/client.rs`,
redci 886–964):

- **`Initialize`** nikad ne šalje `server/discover`. Pokreće `initialize`
  rukovanje povezivanjem s `ClientConfig` verzijom.
- **`Discover { preferred_versions }`** vraća pogrešku naslijeđenog ravnopravnog čvora:
  „Način Discover ne vraća se na prethodnu mogućnost” (redak 902). Nema ugrađeno vremensko ograničenje,
  pa čeka ako ravnopravni čvor ne odgovara.
- **`Auto { preferred_versions, legacy_version }`** pokreće se `initialize` nakon naslijeđenog
  odgovora. Ako to ne uspije, vraća se `LegacyFallbackFailed` s obje
  pogreške (redci 924–937). Vraća se na prethodnu mogućnost i ako ravnopravni čvor ne odgovori u roku od
  10 sekundi (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, redak 764), a zatim zanemaruje
  zakašnjeli odgovor načina Discover (redci 939–951). Vraćanje na prethodnu mogućnost `initialize` upotrebljava
  `legacy_version` ako je `Some`, a u suprotnom `ClientConfig` verziju
  (redci 926–928 i 941–943).

Verzija `ClientConfig` zadano je postavljena na `ProtocolVersion::LATEST`, što je
2026-07-28 (`model.rs`, redci 156–159 i 176). Ta revizija nema
rukovanje povezivanjem, pa nezaštićeni `Auto` povratni pokušaj šalje `initialize` s
`"protocolVersion": "2026-07-28"`. Postavite je pomoću
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, redak 201). Vremensko ograničenje od 10 sekundi ne može se konfigurirati putem
`serve_with_lifecycle` (retka 862).

### Izbor izmjeren u testiranju

Svaki smo način isprobali sa zamrznutim ravnopravnim čvorovima iz lekcije, koristeći `lifecycle`
primjer iz
[rješenja Rust stateless core](../../17-stateless-core/solution/rust/README.md).
Prvih pet redaka koristi `legacy_peer.py --discover-error <reply>`. Redci za HTTP
koriste `http_peer.py --discover-status <status>`. Datum je revizija koju je
prijavio; sve ostalo je `peer_info().protocol_version` pogreška pri pokretanju.
je dao isti rezultat sa zaštićenom i nezaštićenom `Auto` verzijom
`legacy_version`.

| Odgovor ravnopravnog čvora | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | Nema rezultata nakon 20 s | 2025-11-25 nakon 10 s |
| HTTP 400, prazno tijelo | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| poslužitelj Rust 17 | `-32022` | 2026-07-28 | 2026-07-28 |

Postavljanje verzije važno je na žici, ali ne u ovoj tablici. Pri povratku na prethodnu mogućnost nezaštićeni `Auto`
šalje `initialize` s `"protocolVersion": "2026-07-28"`, a zaštićeni `Auto`
šalje 2025-11-25.

Što to znači za vaš klijent:

- `Auto` vraća se na stariju verziju pri svakoj pogrešci koja izgleda naslijeđeno, uključujući `-32602` i
  `-32000`, kao i kad je ravnopravni čvor spor. Nakon pokretanja provjerite
  `peer_info().protocol_version` i zabilježite ili odbijte vraćanje na stariju verziju.
- `Auto` ne vraća se na stariju verziju pri HTTP 401 ili 403, pa ga posrednik za autentifikaciju ne može usmjeriti
  na naslijeđeno rukovanje povezivanjem.
- `Discover` nikad se ne vraća na stariju verziju, ali nema vremensko ograničenje za ravnopravni čvor koji ne odgovara.
  Omotajte `serve_with_lifecycle` u `tokio::time::timeout`.
- Klijent `Initialize` ne može dosegnuti poslužitelj koji podržava samo 2026-07-28.

## Postojeći Rust HTTP klijent upotrebljava Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
u lekciji 06 poziva `serve_with_lifecycle` s
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
putem `StreamableHttpClientTransport` (redci 20–27). Ispisuje odabranu
reviziju iz `peer_info()` (redci 32 i 40). Njegov
`with_protocol_version(V_2026_07_28)` poziv (redci 14–18) ne utječe na odabir načina
Discover.

Budući da nema povratka na prethodnu mogućnost, ne radi ni s jednim naslijeđenim ravnopravnim čvorom. Pri radu s
`http_peer.py`prekida se uz `-32600` za prazan odgovor 400, `AuthRequired` za
401 i `InsufficientScope` za 403. Njegov test dima provjerava jesu li zahtjevi
zahtjevi `server/discover`, `tools/list`, a zatim `tools/call`, s
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, za svaki zahtjev `_meta`, i bez
`Mcp-Session-Id`.

## Tipovi odgovora koji podržavaju MRTR

- **Poslužitelj.** `ServerHandler::call_tool` vraća `CallToolResponse`, a ne
  `CallToolResult` (`handler/server.rs`, redak 639). `get_prompt` i
  `read_resource` vraćaju `GetPromptResponse` i `ReadResourceResponse`
  (retci 511 i 553). `CallToolResponse` jest `Complete`, `InputRequired`, ili
  `Task` (`model/mrtr.rs`, redci 105–113), i `CallToolResult` pretvara pomoću
  `.into()` (retka 115). rmcp šalje `input_required` samo ravnopravnim čvorovima koji podržavaju 2026-07-28
  (`handler/server.rs`, redci 86–113).
- **Klijent.** `RunningService::call_tool` odgovara `input_required` krugova
  putem vašeg `ClientHandler`, najviše `DEFAULT_MRTR_MAX_ROUNDS` (10), a
  vraća konačni `CallToolResult` (`service/client.rs`, redak 2417;
  `model/mrtr.rs`, redak 53). `Peer::call_tool` šalje jedan krug i tretira odgovor MRTR-a ili zadatka kao neočekivan
  redak 1832 (. Za pregled neobrađenog odgovora upotrijebite)redak 1583
  `call_tool_once` (Poslužitelj iz lekcije 17 vraća samo).

rezultate. Ne koristi `Complete` niti
`InputRequired` Držite stanje izvan rukovatelja pojedinačnog zahtjeva `Task`.

## U napomenama uz izdanje rmcp-v3.0.0 piše: „RMCP stvara novi rukovatelj za svaki

zahtjev, pa trajno stanje mora biti izvan rukovatelja.” U
dokumentaciji se dodaje da se zahtjevi za 2026-07-28 „uvijek
`StreamableHttpServerConfig` obrađuju bez pohrane stanja”, bez obzira na postavku naslijeđene sesije
, redci 227–230
(`transport/streamable_http_server/tower.rs`Poslužitelj iz lekcije 17 čuva svoje košarice u).

i `Store` (te ga klonira u svaki rukovatelj u tvornici usluga
`Arc<Mutex<HashMap>>`) u
(`replica_app` Svaki je rukovatelj vezan uz pozivatelja koji ga je stvorio, pa klijent koji se premješta
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

između replika zadržava svoju košaricu, a drugi je pozivatelji ne mogu upotrebljavati.
Razine i proširenja

## Rust je na 1. razini na

popisu SDK-ova [Na stranici](https://modelcontextprotocol.io/docs/sdk).
s razinama SDK-ova [piše da SDK-ovi 1. razine „implementiraju sve neeksperimentalne značajke” te da](https://modelcontextprotocol.io/community/sdk-tiers)
„proširenja protokola
kao što su Tasks i MCP Apps (nisu obvezna ni za jednu) razinu”. rmcp 3.12.1 ima tipove za proširenje
, ali ova ih lekcija ne testira. Nemojte na temelju ove kartice tvrditi da Rust podržava proširenja. `io.modelcontextprotocol/tasks`
Pokrenite vježbu sa starim ravnopravnim čvorom
Vježba

## sa starim ravnopravnim čvorom za Rust

pokreće testove lekcije za [stari ravnopravni čvor](../solution/rust/README.md) i moderni ravnopravni čvor sa zamrznutim Python ravnopravnim čvorovima. Iz
pokrenite/i očekujte 13 uspješnih testova u četiri binarne datoteke.
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`Testovi potvrđuju tablicu izmjerenog odabira i dodaju sljedeće:
`cargo test --locked` vraća pogrešku naslijeđenog ravnopravnog čvora nakon što pošalje samo

, pa nikad ne izvrši neprimjetno vraćanje na stariju verziju.

- **`Discover`** vrati se na stariju verziju nakon što pošalje samo
  `server/discover`.
- **`Auto`** šalje `initialize` i odabire 2025-11-25 za `-32601`,
  `-32602`, `-32000`, prazan HTTP 400 i 10 sekundi tišine. Također
  vraća se na `-32010` iz probe. U odnosu na strogo suvremeni čvor, to
  završava `LegacyFallbackFailed` s obje pogreške.
- Nakon što `Auto` se vrati na rezervnu vrijednost, `initialize` nema vremensko ograničenje, pa pokretanje omotajte u
  `tokio::time::timeout` u oba načina rada.
- rmcp ne provjerava `structuredContent` u odnosu na `outputSchema` na
  klijentu, pa pomoćna funkcija iz vježbe `try_tool` to provjerava.

## Pokrenite provjeru podudarnosti

Upotrijebite Rust 1.100.1 i Python 3.13.17 s `mcp==2.3.0`. Iz
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Očekivani rezultat:

- **Cargo:** `4 passed` (jedinične testove) i `2 passed` (`tests/wire.rs`).
- **test protokola:** `Ran 5 tests` i `OK`.
- **test prijepisa:** `Ran 1 test` i `OK`. Test ponovno izvodi svih devet koraka
  zajedničkog prijepisa komunikacije.

Da biste reproducirali redak tablice odabira, pokrenite `lifecycle` primjer s
načinom rada (`initialize`, `discover`, `auto`, ili `auto-pinned`) i čvorom:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Očekivani rezultat `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Uz
`discover`, očekujte `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` i izlazni kod 1. Vremena se razlikuju.

Za HTTP čvor pokrenite `http_peer.py` u jednom terminalu. Ispisat će
`Serving http://127.0.0.1:<port>/mcp`. U drugom terminalu proslijedite taj URL:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Da biste pokrenuli smoke test klijenta iz lekcije 06, iz
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Očekivani rezultat `1 passed` iz `tests/smoke.rs`.

Ove provjere obuhvaćaju otkrivanje, omotnicu svakog zahtjeva i pogreške verzije,
savjete predmemorije s fiksnim redoslijedom alata, rukovatelj povezan s pozivateljem kroz dvije
replike te odabir životnog ciklusa u odnosu na zamrznute čvorove. Ne obuhvaćaju
MRTR `input_required` runde, `subscriptions/listen`, resurse ni bilo koje
proširenje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->