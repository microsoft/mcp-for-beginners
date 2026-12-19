# karta migrace Rustu

> Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tuto kartu použijte k přechodu Rust MCP peeru z revize 2025-11-25 na
2026-07-28 s oficiálním SDK, `rmcp` Popisuje, jak klient
vybírá revizi, typy odpovědí podporující MRTR a kde se nachází stav serveru.
Neobsahuje cvičení zaměřená na rozšíření.

Odkazy na zdrojový kód míří na
[`rmcp-v3.12.1` tag](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Cesty jsou relativní vzhledem k `crates/rmcp/src`.

## Zvolte vstupní bod

- **Klient.** `ServiceExt::serve` stále používá zastaralý `initialize`
  handshake (`service/client.rs`, řádek 746). Chcete-li komunikovat ve verzi 2026-07-28, zavolejte
  `ClientServiceExt::serve_with_lifecycle` (řádek 768) s
  `ClientLifecycleMode` (řádky 749–762).
  [poznámky k vydání rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  uvádějí, že klienti „se do tohoto životního cyklu zapojí pomocí `serve_with_lifecycle` a
  `ClientLifecycleMode::Discover` nebo `Auto`".
- **Server.** Vraťte podporované verze z
  `ServerHandler::supported_protocol_versions`. Pokud seznam neobsahuje žádnou verzi
  při handshaku, rmcp odmítne `initialize` pomocí `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, řádky 478–505). Přes
  HTTP použijte `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (přejmenované z `with_stateful_mode` v
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Jak Discover a Auto vybírají revizi

Oba režimy nejprve odešlou `server/discover` prostřednictvím `discover_startup`
(`service/client.rs`, řádky 1070–1190):

- Pole `_meta` požadavku označuje každou položku `preferred_versions` postupně.
  Verze uvedená v `ClientConfig::with_protocol_version` se zde nepoužívá.
- U `DiscoverResult`rmcp vybere první preferovanou verzi, kterou
  server uvádí (`select_protocol_version`, řádek 326). Pokud se žádná neshoduje,
  vrátí `NoCompatibleProtocolVersion` (řádek 1126). Prázdný
  `preferred_versions` vrátí `NoPreferredProtocolVersion` (řádek 1083).
- U `-32022`rmcp opakuje požadavek s další preferovanou verzí, kterou
  `data.supported` uvádí, nebo vrátí `NoCompatibleProtocolVersion`
  (řádek 1169).
- Úspěšná odpověď, která není `DiscoverResult`například `{}`, vrátí
  `ExpectedInitResult` (řádek 1143). Ani jeden režim nepoužije záložní variantu.
- Jakákoli jiná korelovaná chyba JSON-RPC označuje peer jako zastaralý (řádek 1187),
  kromě `-32021` a `-32020`, což jsou moderní odmítnutí
  (`is_modern_rejection_code`, řádek 973). Chyby přenosu se vracejí, nejsou
  považovány za zastaralý peer.
- Přes Streamable HTTP se odpověď 4xx na `server/discover` změní na korelovanou chybu
  JSON-RPC. rmcp ponechá chybu serveru, nebo vytvoří `-32600`
  pro prázdné tělo nebo tělo v prostém textu. Odpovědi 401 a 403 zůstávají chybami přenosu
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  řádky 412–454).

Režimy se liší jen tím, co následuje (`service/client.rs`,
řádky 886–964):

- **`Initialize`** nikdy neodešle `server/discover`. Provede `initialize`
  handshake s `ClientConfig` verzí.
- **`Discover { preferred_versions }`** vrátí chybu zastaralého peeru:
  „Režim Discover nepoužívá záložní variantu“ (řádek 902). Nemá vestavěný časový limit,
  takže na neodpovídající peer čeká dál.
- **`Auto { preferred_versions, legacy_version }`** spustí `initialize` po
  odpovědi zastaralého peeru. Pokud se to nezdaří, vrátí `LegacyFallbackFailed` s oběma
  chybami (řádky 924–937). Záložní variantu použije také v případě, že peer neodpoví do
  10 sekund (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, řádek 764), a poté ignoruje
  opožděnou odpověď Discover (řádky 939–951). Záložní varianta `initialize` použije
  `legacy_version` pokud je `Some`, jinak `ClientConfig` verzi
  (řádky 926–928 a 941–943).

Verze `ClientConfig` má výchozí hodnotu `ProtocolVersion::LATEST`, což je
2026-07-28 (`model.rs`, řádky 156–159 a 176). Tato revize nemá
handshake, takže nepřipnutá záložní varianta `Auto` odešle `initialize` s
`"protocolVersion": "2026-07-28"`. Připněte ji pomocí
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, řádek 201). Časový limit 10 sekund nelze nastavit přes
`serve_with_lifecycle` (řádek 862).

### Naměřený výběr

Otestovali jsme všechny režimy vůči zmrazeným peerům této lekce pomocí `lifecycle`
příkladu z
[řešení v Rustu se stavovým jádrem](../../17-stateless-core/solution/rust/README.md).
Prvních pět řádků používá `legacy_peer.py --discover-error <reply>`. Řádky HTTP
používají `http_peer.py --discover-status <status>`. Datum označuje revizi, kterou
nahlásil; cokoli jiného je chyba `peer_info().protocol_version` při spuštění.
se stejným výsledkem s připnutou i nepřipnutou verzí `Auto` Peer odpověď
`legacy_version`.

| Žádný výsledek po 20 s | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 2025-11-25 po 10 s | HTTP 400, prázdné tělo |
| HTTP 401 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 403 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| Rust server 17 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Připnutí má vliv na komunikaci po síti, nikoli na tuto tabulku. Při použití záložní varianty nepřipnutý klient | `-32022` | 2026-07-28 | 2026-07-28 |

odešle `Auto`
s `initialize` , zatímco připnutý klient `"protocolVersion": "2026-07-28"`odešle 2025-11-25. `Auto`
Co to znamená pro vašeho klienta:

přejde na nižší verzi při jakékoli chybě připomínající chybu zastaralého peeru, včetně

- `Auto` a `-32602` , i při pomalé odezvě peeru. Po spuštění zkontrolujte
  `-32000`a zaznamenejte nebo odmítněte přechod na nižší verzi.
  `peer_info().protocol_version` nepřejde na nižší verzi při HTTP 401 nebo 403, takže ji autentizační proxy nemůže přinutit použít
- `Auto` zastaralý handshake.
  nikdy nepřejde na nižší verzi, ale při neodpovídajícím peeru nevyprší časový limit.
- `Discover` Obalte
  do `serve_with_lifecycle` Klient `tokio::time::timeout`.
- nemůže dosáhnout serveru podporujícího pouze verzi 2026-07-28. `Initialize` Stávající HTTP klient v Rustu používá Discover

## V lekci 06 volá

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
s `serve_with_lifecycle` přes
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
řádky 20–27 `StreamableHttpClientTransport` (. Vypisuje vybranou)revizi z
řádků 32 a 40 `peer_info()` (. Jeho)volání
`with_protocol_version(V_2026_07_28)` řádků 14–18 (nemá vliv na) výběr Discover.
Protože nemá záložní variantu, selže u každého zastaralého peeru. U peeru

skončí s
`http_peer.py`pro prázdnou odpověď 400, `-32600` pro `AuthRequired` 401 a
pro 403. Jeho kouřový test ověřuje, že požadavky `InsufficientScope` jsou
, poté `server/discover`, `tools/list`, s `tools/call`, pro každý požadavek
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`a bez `_meta`Typy odpovědí podporující MRTR
`Mcp-Session-Id`.

## Server

- **vrací.** `ServerHandler::call_tool` , nikoli `CallToolResponse`, řádek 639
  `CallToolResult` (`handler/server.rs`a). `get_prompt` vracejí
  `read_resource` a `GetPromptResponse` řádky 511 a 553 `ReadResourceResponse`
  (je). `CallToolResponse` , nebo `Complete`, `InputRequired`, řádky 105–113
  `Task` (`model/mrtr.rs`, a)převádí pomocí `CallToolResult` řádku 115
  `.into()` (. rmcp odesílá)pouze peerům s verzí 2026-07-28 `input_required` , řádky 86–113
  (`handler/server.rs`Klient).
- **zpracovává.** `RunningService::call_tool` kol `input_required` prostřednictvím vašeho
  , maximálně `ClientHandler`a `DEFAULT_MRTR_MAX_ROUNDS` (10)vrátí konečný
  , řádek 2417; `CallToolResult` (`service/client.rs`, řádek 53
  `model/mrtr.rs`odešle jedno kolo a považuje odpověď MRTR nebo úlohy za neočekávanou). `Peer::call_tool` řádek 1832
  . Chcete-li zkontrolovat nezpracovanou odpověď, použijte (řádek 1583)Server z lekce 17 vrací pouze výsledky
  `call_tool_once` (. Netestuje).

ani `Complete` Stav uchovávejte mimo obslužnou rutinu jednotlivých požadavků
`InputRequired` Poznámky k vydání rmcp-v3.0.0 uvádějí: „RMCP pro každý `Task`.

## požadavek vytváří novou obslužnou rutinu, takže trvalý stav musí být uložen mimo ni.“

Dokumentace
dodává, že požadavky z verze 2026-07-28 jsou „vždy
`StreamableHttpServerConfig` obsluhovány bez udržování stavu“ bez ohledu na nastavení zastaralé relace
, řádky 227–230
(`transport/streamable_http_server/tower.rs`Server z lekce 17 uchovává košíky v).

a `Store` (klonuje jej do každé obslužné rutiny ve factory služby
`Arc<Mutex<HashMap>>`) v
(`replica_app` Každé obslužné spojení je svázáno s volajícím, který ho vytvořil, takže klient, který přejde
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

mezi replikami, si zachová svůj košík a ostatní volající ho nemohou použít.
Úrovně a rozšíření

## Rust je na

seznamu SDK zařazen do úrovně 1 [Stránka](https://modelcontextprotocol.io/docs/sdk).
s úrovněmi SDK [uvádí, že SDK úrovně 1 „implementují všechny neexperimentální funkce“ a že](https://modelcontextprotocol.io/community/sdk-tiers)
„rozšíření protokolu
jako Tasks a MCP Apps (nejsou povinná pro žádnou) úroveň“. rmcp 3.12.1 obsahuje typy pro rozšíření
, tato lekce je však netestuje. Na základě této karty netvrďte, že Rust rozšíření `io.modelcontextprotocol/tasks`
podporuje.
Spusťte cvičení se zastaralým peerem

## Cvičení

se zastaralým peerem v Rustu [spouští testy zastaralých a moderních peerů z této lekce vůči zmrazeným peerům v Pythonu. Spusťte](../solution/rust/README.md) testy zastaralého
a moderního peeru/z
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`a očekávejte 13 úspěšných testů ve čtyřech binárních souborech.
`cargo test --locked` Testy potvrzují naměřené výsledky výběru a doplňují:

po odeslání pouze

- **`Discover`** vrátí chybu zastaralého peeru, takže nikdy tiše nepřejde na nižší verzi.
  `server/discover`takže nikdy tiše nepřejde na nižší verzi.
- **`Auto`** odesílá `initialize` a vybírá 2025-11-25 pro `-32601`,
  `-32602`, `-32000`, prázdnou odpověď HTTP 400 a 10 sekund ticha. Také
  použije jako náhradní hodnotu `-32010` z probe. U přísného moderního protějšku to
  končí `LegacyFallbackFailed` oběma chybami.
- Poté, co `Auto` přejde na záložní možnost, `initialize` nemá časový limit, takže spuštění obalte do
  `tokio::time::timeout` v obou režimech.
- rmcp neověřuje `structuredContent` podle `outputSchema` na
  klientovi, takže to v rámci cvičení `try_tool` ověřuje.

## Spusťte kontrolu parity

Použijte Rust 1.100.1 a Python 3.13.17 s `mcp==2.3.0`. Z adresáře
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Očekávejte:

- **Cargo:** `4 passed` (jednotkové testy) a `2 passed` (`tests/wire.rs`).
- **test protokolu:** `Ran 5 tests` a `OK`.
- **test přepisu:** `Ran 1 test` a `OK`. Test znovu přehraje všech devět kroků
  společného záznamu komunikace.

Chcete-li reprodukovat řádek tabulky výběru, spusťte `lifecycle` příklad s
režimem (`initialize`, `discover`, `auto`, nebo `auto-pinned`) a protějškem:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Očekávejte `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Při
`discover`, očekávejte `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` a ukončovací kód 1. Doby se liší.

V případě protějšku HTTP spusťte `http_peer.py` v jednom terminálu. Vypíše
`Serving http://127.0.0.1:<port>/mcp`. Ve druhém terminálu předejte tuto URL:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Chcete-li spustit test základní funkčnosti klienta lekce 06, z
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Očekávejte `1 passed` z `tests/smoke.rs`.

Tyto kontroly pokrývají zjišťování, obálku jednotlivých požadavků a chyby verze,
nápovědy mezipaměti s pevným pořadím nástrojů, popisovač svázaný s volajícím napříč dvěma
replikami a výběr životního cyklu vůči neměnným protějškům. Nepokrývají
MRTR `input_required` kola, `subscriptions/listen`, zdroje ani žádná
rozšíření.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->