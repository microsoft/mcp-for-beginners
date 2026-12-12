# Migračná karta pre Rust

> Táto lekcia sa zameriava na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite túto kartu na migráciu Rust MCP peeru z revízie 2025-11-25 na
2026-07-28 s oficiálnym SDK, `rmcp` 3.12.1. Opisuje, ako klient
vyberá revíziu, typy odpovedí podporujúce MRTR a kde sa nachádza stav servera
. Neobsahuje cvičenia s rozšíreniami.

Odkazy na zdrojový kód smerujú na
[`rmcp-v3.12.1` značku](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Cesty sú relatívne k `crates/rmcp/src`.

## Vyberte vstupný bod

- **Klient.** `ServiceExt::serve` stále používa starý `initialize`
  handshake (`service/client.rs`, riadok 746). Ak chcete komunikovať s verziou 2026-07-28, zavolajte
  `ClientServiceExt::serve_with_lifecycle` (riadok 768) s
  `ClientLifecycleMode` (riadky 749–762). V
  [poznámkach k vydaniu rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  sa píše, že klienti „si zvolia tento životný cyklus pomocou `serve_with_lifecycle` a
  `ClientLifecycleMode::Discover` alebo `Auto`".
- **Server.** Vráťte verzie, ktoré podporujete, z
  `ServerHandler::supported_protocol_versions`. Ak zoznam neobsahuje verziu
  počas handshake, rmcp odmietne `initialize` pomocou `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, riadky 478–505). Cez
  HTTP použite `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (premenované z `with_stateful_mode` v
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Ako režimy Discover a Auto vyberajú revíziu

Oba režimy najprv odošlú `server/discover` ako prvý krok cez `discover_startup`
(`service/client.rs`, riadky 1070–1190):

- Pole `_meta` požiadavky označuje každú položku `preferred_versions` postupne.
  Verzia v `ClientConfig::with_protocol_version` sa tu nepoužíva.
- V režime `DiscoverResult`rmcp vyberie prvú preferovanú verziu, ktorú
  uvádza server (`select_protocol_version`, riadok 326). Ak sa žiadna nezhoduje,
  vráti `NoCompatibleProtocolVersion` (riadok 1126). Prázdny
  `preferred_versions` vráti `NoPreferredProtocolVersion` (riadok 1083).
- V režime `-32022`rmcp skúsi ďalšiu preferovanú verziu, ktorú uvádza
  `data.supported` zoznam, alebo vráti `NoCompatibleProtocolVersion`
  (riadok 1169).
- Úspešná odpoveď, ktorá nie je `DiscoverResult`, napríklad `{}`, vráti
  `ExpectedInitResult` (riadok 1143). Ani jeden režim nepoužije záložnú možnosť.
- Každá iná korelovaná chyba JSON-RPC označuje peer ako starý (riadok 1187),
  okrem `-32021` a `-32020`, ktoré predstavujú moderné odmietnutia
  (`is_modern_rejection_code`, riadok 973). Chyby prenosu sa vrátia, nepovažujú sa
  za starý peer.
- Pri použití Streamable HTTP sa odpoveď 4xx na `server/discover` zmení na korelovanú
  chybu JSON-RPC. rmcp zachová vlastnú chybu servera alebo vytvorí `-32600`
  pri prázdnom tele alebo tele s obyčajným textom. Odpovede 401 a 403 zostávajú chybami prenosu
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  riadky 412–454).

Režimy sa líšia iba tým, čo sa stane ďalej (`service/client.rs`,
riadky 886–964):

- **`Initialize`** nikdy neodošle `server/discover`. Vykoná `initialize`
  handshake s `ClientConfig` verziou.
- **`Discover { preferred_versions }`** vráti chybu starého peeru:
  „Režim Discover nepoužije záložnú možnosť“ (riadok 902). Nemá zabudovaný časový limit,
  preto bude čakať na peer, ktorý neodpovedá.
- **`Auto { preferred_versions, legacy_version }`** vykoná `initialize` po
  odpovedi starého peeru. Ak sa to nepodarí, vráti `LegacyFallbackFailed` obe
  chyby (riadky 924–937). Záložnú možnosť použije aj vtedy, ak peer neodpovie do
  10 sekúnd (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, riadok 764), a potom ignoruje
  oneskorenú odpoveď Discover (riadky 939–951). Záložná možnosť `initialize` používa
  `legacy_version` ak je nastavené, inak `Some`hodnotu `ClientConfig` verzie
  (riadky 926–928 a 941–943).

Predvolená `ClientConfig` verzia je `ProtocolVersion::LATEST`, čo je
2026-07-28 (`model.rs`, riadky 156–159 a 176). Táto revízia nemá
handshake, takže záložná možnosť bez pripnutej verzie odošle `Auto` s `initialize` . Pripnite ju pomocou
`"protocolVersion": "2026-07-28"`, riadok 201
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`. Časový limit 10 sekúnd nemožno nastaviť cez)riadok 862
`serve_with_lifecycle` (Meranie výberu).

### Každý režim sme otestovali voči zmrazeným peerom tejto lekcie pomocou

príkladu v `lifecycle`
riešení Rust stateless core
[Prvých päť riadkov používa](../../17-stateless-core/solution/rust/README.md).
. Riadky HTTP `legacy_peer.py --discover-error <reply>`používajú
. Dátum je revízia, ktorú `http_peer.py --discover-status <status>`uviedol; čokoľvek iné je chyba
pri spustení. `peer_info().protocol_version` priniesol rovnaký výsledok s pripnutou aj bez pripnutej
verzie. `Auto` Odpoveď peeru
`legacy_version`.

| Žiadny výsledok po 20 s | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 2025-11-25 po 10 s | HTTP 400, prázdne telo |
| HTTP 401 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 403 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| Rust server 17 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Pripnutie má vplyv na komunikáciu, nie na túto tabuľku. Pri použití záložnej možnosti bez pripnutej verzie | `-32022` | 2026-07-28 | 2026-07-28 |

odošle `Auto`
s `initialize` , zatiaľ čo pripnutá verzia `"protocolVersion": "2026-07-28"`odošle 2025-11-25. `Auto`
Čo to znamená pre vášho klienta:

prejde na nižšiu verziu pri každej chybe, ktorá vyzerá ako chyba starého peeru, vrátane

- `Auto` a `-32602` , aj keď peer odpovedá pomaly. Po spustení skontrolujte
  `-32000`a zaznamenajte alebo odmietnite prechod na nižšiu verziu.
  `peer_info().protocol_version` neprejde na nižšiu verziu pri HTTP 401 ani 403, takže autentifikačný proxy server ho nemôže prinútiť
- `Auto` použiť starý handshake.
  nikdy neprejde na nižšiu verziu, no pri neodpovedajúcom peerovi nevyprší časový limit.
- `Discover` Zabaľte
  do `serve_with_lifecycle` Klient `tokio::time::timeout`.
- nemôže dosiahnuť server, ktorý podporuje iba 2026-07-28. `Initialize` Existujúci HTTP klient Rust používa režim Discover

## v lekcii 06 volá

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
pomocou `serve_with_lifecycle` cez
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
riadky 20–27 `StreamableHttpClientTransport` (. Vypíše vybranú)revíziu z
riadky 32 a 40 `peer_info()` (. Jeho volanie)na
`with_protocol_version(V_2026_07_28)` riadky 14–18 (nemá vplyv na výber režimu Discover.) Keďže nemá záložnú možnosť, zlyhá pri každom starom peerovi. Pri
sa ukončí s chybou

pri prázdnej odpovedi 400,
`http_peer.py`pri `-32600` 401 a `AuthRequired` pri 403. Jeho dymový test overuje, že požiadavky
sú `InsufficientScope` , potom
s `server/discover`, `tools/list`, podľa požiadaviek `tools/call`, a že nie sú prítomné
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`MRTR-aware typy odpovedí `_meta`Server
`Mcp-Session-Id`.

## vracia

- **, nie.** `ServerHandler::call_tool` , riadok 639 `CallToolResponse`a
  `CallToolResult` (`handler/server.rs`vracajú). `get_prompt` a
  `read_resource` riadky 511 a 553 `GetPromptResponse` je `ReadResourceResponse`
  (, alebo). `CallToolResponse` , riadky 105–113 `Complete`, `InputRequired`, a
  `Task` (`model/mrtr.rs`konvertuje pomocou)riadok 115 `CallToolResult` . rmcp ich odosiela
  `.into()` (iba peerom s verziou 2026-07-28), riadky 86–113 `input_required` Klient
  (`handler/server.rs`odpovie).
- **kolami.** `RunningService::call_tool` cez váš `input_required` , maximálne
  , a `ClientHandler`vráti konečný `DEFAULT_MRTR_MAX_ROUNDS` (10), riadok 2417;
  , riadok 53 `CallToolResult` (`service/client.rs`odošle jedno kolo a považuje odpoveď MRTR alebo task za neočakávanú
  `model/mrtr.rs`riadok 1832). `Peer::call_tool` . Ak chcete skontrolovať nespracovanú odpoveď, použite
  riadok 1583 (Server z lekcie 17 vracia iba výsledky). Netestuje
  `call_tool_once` (alebo).

Stav uchovávajte mimo obslužnej funkcie jednotlivých požiadaviek `Complete` V poznámkach k vydaniu rmcp-v3.0.0 sa píše: „RMCP vytvára pre každú
`InputRequired` požiadavku novú obslužnú funkciu, preto sa trvalý stav musí uchovávať mimo nej.“ Dokumentácia `Task`.

## ďalej uvádza, že požiadavky z verzie 2026-07-28 sa „vždy obsluhujú bezstavovo“ bez ohľadu na nastavenie starých relácií

, riadky 227–230
Server z lekcie 17 uchováva svoje košíky v
`StreamableHttpServerConfig` a
ich klonuje do každej obslužnej funkcie vo factory služby
(`transport/streamable_http_server/tower.rs`v).

Každé handle je viazané na volajúceho, ktorý ho vytvoril, takže klient, ktorý sa presúva `Store` (medzi replikami, si zachová košík a ostatní volajúci ho nemôžu použiť.
`Arc<Mutex<HashMap>>`) Úrovne a rozšírenia
(`replica_app` Rust je na úrovni Tier 1 v
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

zozname SDK
Stránka

## úrovní SDK

uvádza, že SDK úrovne Tier 1 „implementujú všetky neexperimentálne funkcie“ a že [„rozšírenia protokolu](https://modelcontextprotocol.io/docs/sdk).
ako Tasks a MCP Apps [nie sú povinné pre žiadnu úroveň“. rmcp 3.12.1 obsahuje typy pre rozšírenie](https://modelcontextprotocol.io/community/sdk-tiers)
, ale táto lekcia ich netestuje. Na základe tejto karty netvrďte, že Rust podporuje rozšírenia.
Spustite cvičenie so starým peerom (Cvičenie Rust so starým peerom) spúšťa testy lekcie pre
starý peer `io.modelcontextprotocol/tasks`
a moderný peer voči zmrazeným peerom Pythonu. V adresári
spustite

## a očakávajte 13 úspešných testov v štyroch binárnych súboroch.

Testy potvrdzujú nameranú tabuľku výberu a navyše overujú, že: [vráti chybu starého peeru po odoslaní iba](../solution/rust/README.md) , takže nikdy potichu neprejde na nižšiu verziu.
???/???
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`???
`cargo test --locked` ???

???

- **`Discover`** ???
  `server/discover`???
- **`Auto`** odosiela `initialize` a pre `-32601`,
  `-32602`, `-32000`, prázdne HTTP 400 a 10 sekúnd ticha. Tiež
  ako náhradnú možnosť použije `-32010` z probe. Pri prísne modernom partnerovi sa to
  končí `LegacyFallbackFailed` oboma chybami.
- Po `Auto` prejde na záložnú možnosť, `initialize` nemá časový limit, preto spustenie obaľte do
  `tokio::time::timeout` v oboch režimoch.
- rmcp neoveruje `structuredContent` voči `outputSchema` na strane
  klientovi, takže cvičenie `try_tool` overuje.

## Spustite kontrolu parity

Použite Rust 1.100.1 a Python 3.13.17 s `mcp==2.3.0`. Z
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Očakávaný výstup:

- **Cargo:** `4 passed` (jednotkové testy) a `2 passed` (`tests/wire.rs`).
- **test protokolu:** `Ran 5 tests` a `OK`.
- **test prepisu:** `Ran 1 test` a `OK`. Test zopakuje všetkých deväť krokov
  zo zdieľaného záznamu komunikácie.

Ak chcete zopakovať riadok tabuľky výberu, spustite `lifecycle` príklad s
režimom (`initialize`, `discover`, `auto`, prípadne `auto-pinned`) a protistranou:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Očakávaný výstup `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Pri
`discover`, očakávajte `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` a návratový kód 1. Časy sa môžu líšiť.

Ak chcete použiť HTTP protistranu, spustite `http_peer.py` v jednom termináli. Vypíše
`Serving http://127.0.0.1:<port>/mcp`. V druhom termináli zadajte túto URL:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Ak chcete spustiť dymový test klienta lekcie 06, v
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Očakávaný výstup `1 passed` z `tests/smoke.rs`.

Tieto kontroly pokrývajú zisťovanie, obálku každej požiadavky a chyby verzie,
tipy pre vyrovnávaciu pamäť s pevným poradím nástrojov, obslužný objekt viazaný na volajúceho naprieč dvoma
replikami a výber životného cyklu voči zmrazeným protistranám. Nepokrývajú
MRTR `input_required` kolá, `subscriptions/listen`, zdroje ani žiadne
rozšírenie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->