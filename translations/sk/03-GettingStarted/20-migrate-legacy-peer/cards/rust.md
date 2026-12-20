# Migračná karta Rust

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Túto kartu použite na migráciu partnera Rust MCP z revízie 2025-11-25 na
2026-07-28 pomocou oficiálneho SDK, `rmcp` 3.12.1. Opisuje, ako klient
vyberá revíziu, typy odpovedí podporujúce MRTR a kde sa nachádza stav servera
Neobsahuje cvičenia s rozšíreniami.

Odkazy na zdrojový kód smerujú na
[`rmcp-v3.12.1` značku](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Cesty sú relatívne k `crates/rmcp/src`.

## Vyberte vstupný bod

- **Klient.** `ServiceExt::serve` stále používa staré `initialize`
  nadviazanie spojenia (`service/client.rs`, riadok 746). Ak chcete používať 2026-07-28, zavolajte
  `ClientServiceExt::serve_with_lifecycle` (riadok 768) s
  `ClientLifecycleMode` (riadkami 749–762).
  [Poznámky k vydaniu rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  uvádzajú, že klienti „sa do tohto životného cyklu zapoja pomocou `serve_with_lifecycle` a
  `ClientLifecycleMode::Discover` alebo `Auto`".
- **Server.** Vráťte verzie, ktoré podporujete, z
  `ServerHandler::supported_protocol_versions`. Ak zoznam neobsahuje verziu
  pri nadviazaní spojenia, rmcp odmietne `initialize` pomocou `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, riadky 478–505). Pri použití
  HTTP použite `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (premenovaný z `with_stateful_mode` v
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Ako Discover a Auto vyberajú revíziu

Oba režimy najprv odošlú `server/discover` prostredníctvom `discover_startup`
(`service/client.rs`, riadky 1070–1190):

- Požiadavka `_meta` označuje každú položku v `preferred_versions` postupne.
  Verzia v `ClientConfig::with_protocol_version` sa tu nepoužíva.
- Pri `DiscoverResult`rmcp vyberie prvú preferovanú verziu, ktorú
  uvádza server (`select_protocol_version`, riadok 326). Ak sa žiadna nezhoduje,
  vráti `NoCompatibleProtocolVersion` (riadok 1126). Prázdny
  `preferred_versions` vráti `NoPreferredProtocolVersion` (riadok 1083).
- Pri `-32022`rmcp skúsi ďalšiu preferovanú verziu uvedenú v
  `data.supported` chyby alebo vráti `NoCompatibleProtocolVersion`
  (riadok 1169).
- Úspešná odpoveď, ktorá nie je `DiscoverResult`, napríklad `{}`, vráti
  `ExpectedInitResult` (riadok 1143). Ani jeden režim nepoužije záložnú možnosť.
- Akákoľvek iná korelovaná chyba JSON-RPC označuje partnera ako starý (riadok 1187),
  okrem `-32021` a `-32020`, ktoré sú modernými odmietnutiami
  (`is_modern_rejection_code`, riadok 973). Chyby prenosu sa vrátia, nepovažujú sa za
  starý protokol.
- Pri použití Streamable HTTP sa odpoveď 4xx na `server/discover` zmení na korelovanú chybu
  JSON-RPC. rmcp zachová vlastnú chybu servera alebo vygeneruje `-32600`
  pre prázdne telo alebo telo v obyčajnom texte. Odpovede 401 a 403 zostávajú chybami prenosu
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  riadky 412–454).

Režimy sa líšia iba tým, čo sa stane ďalej (`service/client.rs`,
riadky 886–964):

- **`Initialize`** nikdy neodošle `server/discover`. Spustí `initialize`
  nadviazanie spojenia s `ClientConfig` verziou.
- **`Discover { preferred_versions }`** vráti chybu starého partnera:
  „Režim Discover nepoužíva záložnú možnosť“ (riadok 902). Nemá zabudovaný časový limit,
  preto stále čaká na partnera, ktorý neodpovedá.
- **`Auto { preferred_versions, legacy_version }`** spustí `initialize` po
  odpovedi starého protokolu. Ak zlyhá, vráti `LegacyFallbackFailed` s oboma
  chybami (riadky 924–937). Záložnú možnosť použije aj vtedy, keď partner neodpovie do
  10 sekúnd (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, riadok 764), a potom ignoruje
  oneskorenú odpoveď Discover (riadky 939–951). Záložná možnosť `initialize` používa
  `legacy_version` ak je k dispozícii, inak `Some`, potom `ClientConfig` verziu
  (riadky 926–928 a 941–943).

Verzia `ClientConfig` je predvolene nastavená na `ProtocolVersion::LATEST`, teda na
2026-07-28 (`model.rs`, riadky 156–159 a 176). Táto revízia nemá
nadviazanie spojenia, preto nepinned `Auto` záložná možnosť odošle `initialize` s
`"protocolVersion": "2026-07-28"`. Nastavte ju explicitne pomocou
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, riadok 201). Časový limit 10 sekúnd nemožno nakonfigurovať cez
`serve_with_lifecycle` (riadok 862).

### Výsledky merania výberu

Každý režim sme otestovali voči zmrazeným partnerom z lekcie pomocou `lifecycle`
príkladu v
[riešení bezstavového jadra Rust](../../17-stateless-core/solution/rust/README.md).
Prvých päť riadkov používa `legacy_peer.py --discover-error <reply>`. Riadky HTTP
používajú `http_peer.py --discover-status <status>`. Dátum označuje revíziu, ktorú
nahlásil; čokoľvek iné je chyba `peer_info().protocol_version` pri spustení
. `Auto` prinieslo rovnaký výsledok s nastavenou verziou aj bez nej
`legacy_version`.

| Odpoveď partnera | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | Po 20 s žiadny výsledok | 2025-11-25 po 10 s |
| HTTP 400, prázdne telo | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| server Rust 17 | `-32022` | 2026-07-28 | 2026-07-28 |

Nastavenie verzie má vplyv na komunikáciu, nie na túto tabuľku. Pri použití záložnej možnosti odošle nepinned `Auto`
s `initialize` a pinned `"protocolVersion": "2026-07-28"`odošle 2025-11-25. `Auto`
Čo to znamená pre vášho klienta:

Prejde na staršiu verziu pri každej chybe, ktorá vyzerá ako chyba starého protokolu, vrátane

- `Auto` a `-32602` , aj pri pomalom partnerovi. Po spustení skontrolujte
  `-32000`a zaznamenajte alebo odmietnite prechod na staršiu verziu.
  `peer_info().protocol_version` Neprejde na staršiu verziu pri HTTP 401 ani 403, takže autentifikačná vrstva ho nemôže prinútiť
- `Auto` použiť staré nadviazanie spojenia.
  Nikdy neprejde na staršiu verziu, no pri partnerovi, ktorý neodpovedá, nemá časový limit.
- `Discover` Zabaľte
  do `serve_with_lifecycle` Klient `tokio::time::timeout`.
- nemôže kontaktovať server, ktorý podporuje iba 2026-07-28. `Initialize` Existujúci klient Rust HTTP používa Discover

## v lekcii 06 volá

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
s `serve_with_lifecycle` cez
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
riadky 20–27 `StreamableHttpClientTransport` (. Vypíše vybranú)revíziu z
riadky 32 a 40 `peer_info()` (. Jeho)volanie
`with_protocol_version(V_2026_07_28)` riadky 14–18 (nemá vplyv na) výber Discover.
Keďže nemá záložnú možnosť, zlyhá pri každom partnerovi so starým protokolom. Pri

sa ukončí s chybou
`http_peer.py`pre prázdnu odpoveď 400, `-32600` pre `AuthRequired` 401 a
pre 403. Jeho test dymovou skúškou kontroluje, či požiadavky `InsufficientScope` sú
, potom `server/discover`, `tools/list`a následne `tools/call`s
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, pre každú požiadavku `_meta`a bez
`Mcp-Session-Id`.

## Typy odpovedí podporujúce MRTR

- **Server.** `ServerHandler::call_tool` vráti `CallToolResponse`, nie
  `CallToolResult` (`handler/server.rs`, riadok 639). `get_prompt` a
  `read_resource` vrátia `GetPromptResponse` a `ReadResourceResponse`
  (riadky 511 a 553). `CallToolResponse` je `Complete`, `InputRequired`, alebo
  `Task` (`model/mrtr.rs`, riadky 105–113), a prevedie ich pomocou `CallToolResult` riadok 115
  `.into()` (. rmcp ich odošle)iba partnerom používajúcim 2026-07-28 `input_required` , riadky 86–113
  (`handler/server.rs`Klient).
- **odpovedá.** `RunningService::call_tool` kolami `input_required` prostredníctvom vášho
  , najviac `ClientHandler`, a `DEFAULT_MRTR_MAX_ROUNDS` (10)vráti konečnú
  , riadok 2417; `CallToolResult` (`service/client.rs`, riadok 53
  `model/mrtr.rs`odošle jedno kolo a považuje odpoveď MRTR alebo úlohy za neočakávanú). `Peer::call_tool` riadok 1832
  . Ak chcete skontrolovať nespracovanú odpoveď, použite (riadok 1583)Server z lekcie 17 vracia iba
  `call_tool_once` (výsledky. Netestuje).

ani `Complete` Udržujte stav mimo obslužnej rutiny jednotlivých požiadaviek
`InputRequired` Poznámky k vydaniu rmcp-v3.0.0 uvádzajú: „RMCP vytvára novú obslužnú rutinu pre každú `Task`.

## požiadavku, preto musí byť trvalý stav uložený mimo obslužnej rutiny.“ Dokumentácia

dodáva, že požiadavky 2026-07-28 „sa vždy obsluhujú bezstavovo“ bez ohľadu na nastavenie starých relácií
, riadky 227–230
`StreamableHttpServerConfig` Server z lekcie 17 uchováva svoje košíky v
a klonuje ho do každej obslužnej rutiny vo výrobnej funkcii služby
(`transport/streamable_http_server/tower.rs`v).

Každý handle je naviazaný na volajúceho, ktorý ho vytvoril, takže klient, ktorý sa presúva `Store` (medzi replikami, si zachová svoj košík a ostatní volajúci k nemu nemajú prístup.
`Arc<Mutex<HashMap>>`) Úroveň a rozšírenia
(`replica_app` Rust je na úrovni 1 v
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

zozname SDK
Na stránke

## úrovní SDK

sa uvádza, že SDK úrovne 1 „implementujú všetky neexperimentálne funkcie“ a že [„rozšírenia protokolu](https://modelcontextprotocol.io/docs/sdk).
ako Tasks a MCP Apps [nie sú povinné pre žiadnu](https://modelcontextprotocol.io/community/sdk-tiers)
úroveň“. rmcp 3.12.1 obsahuje typy pre
rozšírenie, túto lekciu ich však netestuje. Na základe tejto karty netvrďte, že Rust podporuje rozšírenia (.) Spustite cvičenie so starým partnerom
Cvičenie Rust so starým partnerom `io.modelcontextprotocol/tasks`
spúšťa testy lekcie pre
starého partnera

## a moderného partnera voči zmrazeným partnerom Python. V adresári

spustite [a očakávajte 13 úspešných testov v štyroch binárnych súboroch.](../solution/rust/README.md) Testy potvrdzujú tabuľku nameraných výsledkov výberu a dopĺňajú:
vráti chybu starého partnera po odoslaní iba/, takže nikdy potichu neprejde na staršiu verziu.
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`starý partner
`cargo test --locked` moderný partner

testy

- **`Discover`** prejde na staršiu verziu pri ľubovoľnej chybe, ktorá vyzerá ako chyba starého protokolu, vrátane
  `server/discover`iba
- **`Auto`** odosiela `initialize` a vyberá dátum 2025-11-25 pre `-32601`,
  `-32602`, `-32000`, prázdnu odpoveď HTTP 400 a 10 sekúnd ticha. Zároveň
  použije ako záložnú hodnotu `-32010` z probe. Pri prísnom modernom peerovi sa to
  skončí `LegacyFallbackFailed` s oboma chybami.
- Keď `Auto` prejde na záložnú možnosť, `initialize` nemá časový limit, preto spustenie obaľte do
  `tokio::time::timeout` v oboch režimoch.
- rmcp nekontroluje `structuredContent` voči `outputSchema` na
  klientovi, takže to robí cvičenie `try_tool` robí.

## Spustite kontrolu zhody

Použite Rust 1.100.1 a Python 3.13.17 s `mcp==2.3.0`. Od
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Očakávajte:

- **Cargo:** `4 passed` (jednotkové testy) a `2 passed` (`tests/wire.rs`).
- **Test protokolu:** `Ran 5 tests` a `OK`.
- **Test prepisu:** `Ran 1 test` a `OK`. Test prehráva všetkých deväť krokov
  spoločného záznamu komunikácie.

Ak chcete reprodukovať riadok tabuľky výberu, spustite `lifecycle` príklad s
režimom (`initialize`, `discover`, `auto`, alebo `auto-pinned`) a protistranou:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Očakávajte `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Pri
`discover`, očakávajte `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` a ukončovacím kódom 1. Časy sa líšia.

Pre HTTP peer spustite `http_peer.py` v jednom termináli. Vypíše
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

Očakávajte `1 passed` z `tests/smoke.rs`.

Tieto kontroly zahŕňajú zisťovanie, obálku každej požiadavky a chyby verzie,
nápovedy vyrovnávacej pamäte s pevným poradím nástrojov, handle viazaný na volajúceho naprieč dvoma
replikami a výber životného cyklu voči zmrazeným protistranám. Nepokrývajú
MRTR `input_required` kolami, `subscriptions/listen`, zdroje ani žiadne
rozšírenie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->