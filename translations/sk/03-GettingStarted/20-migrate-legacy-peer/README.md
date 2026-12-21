# Migrujte novembrového partnera a overte, ktorý protokol sa použil

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aktualizácia SDK vám nepovie, ktorý protokol používa vaše pripojenie. Klient
vytvorený pre 2026-07-28 môže stále komunikovať so starým serverom cez
2025-11-25 a nič nezlyhá. V tomto laboratórnom cvičení preveríte starých aj nových partnerov, prejdete na novembrovú revíziu
iba vtedy, keď ste to povolili, a zaznamenáte trasu komunikácie
dokazujúcu, ktorá revízia sa použila.

Predstavte si telefonát, ktorý začnete otázkou: „Hovoríte novým
nárečím?“ Ak odpovedia v ňom, pokračujete. Ak povedia: „Áno, ale iba
v týchto verziách,“ vyberiete jednu z nich a zostanete pri novom nárečí. Ak sú
zmätení alebo neodpovedia, prejdete na staré nárečie, ale iba ak na to
máte povolenie. A ak povedia: „Na toto číslo nemáte povolené volať,“
neprepnete na iné nárečie. Získate povolenie.

## Ciele vzdelávania

- Porovnať komunikáciu cez pripojenie 2025-11-25 a 2026-07-28 na úrovni prenosu.
- Otestovať pomocou `server/discover` a spracovať všetky výsledky definované špecifikáciou.
- Vytvoriť klienta, ktorý vyžaduje 2026-07-28 a hlasno zlyhá namiesto prechodu na staršiu verziu.
- Chyby oprávnení nezahlcovať logikou prechodu na staršiu verziu.
- Nepodporovanú funkciu hlásiť inak než zlyhanie.
- Nájsť rozdiely pri migrácii pre Python, TypeScript, C#, Javu a Rust a
  porovnať každý jazyk s jedným spoločným záznamom komunikácie.

## Predpoklady

Najprv dokončite [bezstavové požiadavky a explicitné identifikátory](../17-stateless-core/README.md)
. Najprv sa v nej predstavia `server/discover`, pre každú požiadavku `_meta`a spoločný
záznam komunikácie, ktorý toto laboratórne cvičenie opätovne využíva.

| Jazyk | Prostredie | Pripnutá verzia SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Riešenie v Pythone](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Riešenie v TypeScripte](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [Riešenie v C# riešenie](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Riešenie v Ruste](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Riešenie v Jave](solution/java/README.md) |

Laboratórne cvičenie funguje offline. Každý partner je lokálny proces a nepotrebujete cloudové zdroje ani
prihlasovacie údaje. Hlavnou cestou je Python a zmrazené pythonové partnerské procesy
v [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) obsluhujú všetky jazyky. Riešenia v TypeScripte,
C#, Ruste a Jave používajú tie isté partnerské procesy s vlastným SDK a
zaznamenávajú vlastnú trasu. Java SDK 2.2.0 nemá automatický prechod na staršiu verziu, takže riešenie v Jave ho
vykonáva explicitne. Každý jazyk má aj svoju
[migračnú kartu](#language-deltas). Go je len referenčná poznámka.

## Čo sa zmenilo medzi revíziami

V [zázname zmien 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
sa odstraňuje `initialize` handshake a relácie (SEP-2575, SEP-2567). Tieto
riadky zachytávajú zmeny viditeľné v komunikácii:

| | 2025-11-25 (predtým) | 2026-07-28 (potom) |
| --- | --- | --- |
| Otvorenie | `initialize`, potom `notifications/initialized` | Voliteľné `server/discover` testovanie |
| Kde sa nachádza verzia | V handshaku, raz na pripojenie | V `_meta` pri každej požiadavke |
| Identita servera | `serverInfo` v `initialize` odpovedi | `io.modelcontextprotocol/serverInfo` v odpovedi `_meta` |
| Stav | Jedna relácia na pripojenie (`Mcp-Session-Id` cez HTTP) | Žiadny; každá požiadavka je samostatná ([životný cyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Výsledky | Jednoduché objekty výsledkov | Obsahujú `resultType`, napríklad `"complete"` (SEP-2322); zoznamy výsledkov obsahujú aj `ttlMs` a `cacheScope` (SEP-2549) |
| Nezhoda verzií | Server vyberie verziu vo svojej odpovedi | `-32022` `UnsupportedProtocolVersionError` s `data.supported` ([spravovaním verzií](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

V Pythone je zmena na strane servera malá. `MCPServer` nahrádza `FastMCP`, pričom
ten istý proces naďalej prijíma handshake starého klienta. Preto jeden server vytvoril
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), čím vznikli záznamy pred
a po zmene, ktoré vidíte nižšie:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Práve v zmene klienta sa skrýva prechod na staršiu verziu. Vlastnoručne vytvorené vrstvy naďalej komunikujú
cez 2025-11-25 pri SDK 2.3.0. `Client` predvolene testuje:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Karta pre [Python](cards/python.md) obsahuje úplný stav pred zmenou aj po nej spolu s tabuľkou
režimov a zaznamenanými trasami.

## Prečítajte si komunikáciu: pred zmenou, po nej a pri prechode na staršiu verziu

Toto je anotovaný záznam z laboratórneho cvičenia. Vychádza z troch potvrdených
záznamov v [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Každý `→` alebo `←`
riadok je jedna správa JSON-RPC v kompaktnom tvare, pričom `…` označuje skrátené polia.
`→` označuje smer od klienta k serveru a `←` od servera ku klientovi.

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

Súbory so záznamami obsahujú aj `event` záznamy, ako napríklad `probe` a `negotiated`.
To sú poznámky klienta, nie správy prenášané po sieti. `prove_revision()` ignoruje
ich a obdobie určuje iba zo samotných správ.

> [!TIP]
> Tento záznam slúži na čítanie. Strojovo overovaná verzia sa nachádza
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) v
> lekcii o bezstavovom jadre. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> opätovne prehráva záznam voči serveru v ľubovoľnom jazyku, ako je ukázané v časti
> [Overte každý jazyk pomocou jedného záznamu](#check-every-language-against-one-transcript).

## Rozhodnite, kedy prejsť na staršiu verziu

Pravidlá [spätnej kompatibility pre stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
hovoria, že klient podporujúci obe obdobia **BY MAL** vykonať test pomocou `server/discover`
pred akoukoľvek ďalšou požiadavkou. Výsledok určuje obdobie:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

Prechod na staršiu verziu **NESMIE** závisieť od jediného konkrétneho kódu chyby, pretože staršie
servery odpovedajú na neznámu požiadavku pred`initialize` chybami definovanými implementáciou
– bežne (alebo `-32601` – `-32602`) alebo vôbec neodpovedajú
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Výsledky cez stdio

| Výsledok testu | Rozhodnutie špecifikácie | Toto laboratórne cvičenie `negotiate()` | SDK 2.3.0 `mode="auto"` | Test |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Moderné. Vyberie verziu z `supportedVersions`. | Moderné | Moderné | `test_discover_success_runs_modern` |
| (b) `-32022` so spoločnou podporovanou verziou | Moderné. Použite uvedenú verziu; neprechádzajte na staršiu. | Zopakuje požiadavku raz s danou verziou | Zopakuje raz | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, bez spoločnej verzie | Moderné. Neprechádzať na staršiu verziu. | `NoMutualVersionError` | Vyvolá chybu, ak `supported` uvádza iba moderné verzie; inak prejde na staršiu | `test_no_mutual_version_never_falls_back` |
| `-32020` alebo `-32021` | Rozpoznané moderné chyby identifikujú moderný server | `ModernPeerError` | Prejde na staršiu verziu | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, inú chybu alebo výsledok, ktorý nie je `DiscoverResult` | Staršie. Prejsť na staršiu verziu. | Prejde na staršiu verziu iba vtedy, ak je to povolené | Prejde na staršiu verziu | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Žiadna odpoveď v časovom limite | Staršie. Prejsť na staršiu verziu. | Prejde na staršiu verziu iba vtedy, ak je to povolené; časový limit možno zadať | Prejde na staršiu verziu po 10 sekundách | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Chyba oprávnení (`-32010`, kód definovaný implementáciou, ktorý toto laboratórne cvičenie používa) | Podľa doslovného znenia ide o „akúkoľvek inú chybu“, teda starší server | `PermissionDeniedError`; nikdy neprechádza na staršiu verziu | Prejde na staršiu verziu | `test_permission_error_on_the_probe_never_falls_back` |

Údaje v stĺpci SDK pochádzajú z `negotiate_auto` v
`mcp/client/_probe.py` (L52-114). SDK opakuje požiadavku pri spoločnej `-32022` (L72-77)
a pri každej inej chybe JSON-RPC odošle `initialize` pre každú inú chybu JSON-RPC (L80-81). Časový limit testu
je `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Riadok o oprávneniach je jedinou zámernou odchýlkou tohto laboratórneho cvičenia od doslovného znenia
špecifikácie. Stránka o
[správe verzií](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
uvádza, že čokoľvek okrem rozpoznanej modernej chyby „identifikuje starší
server“. Laboratórne cvičenie považuje chybu oprávnení za nedostatok dôkazov na obe strany a
zastaví sa. Klient sa tak môže rozhodnúť vždy: klient určený iba pre modernú verziu tu aj tak zlyhá
a požiadavka `initialize` odoslaná bez oprávnenia problém s
oprávneniami nevyrieši.

### Výsledky cez Streamable HTTP

Klient pre obe obdobia môže pri HTTP **VYSKÚŠAŤ** najprv modernú požiadavku. Pri
`400 Bad Request`sa **MAL** pozrieť na telo odpovede: rozpoznaná moderná chyba
znamená, že treba požiadavku zopakovať alebo opraviť; prázdne alebo nerozpoznané telo znamená
prechod na staršiu verziu
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Odpoveď | Toto laboratórne cvičenie | Test |
| --- | --- | --- |
| 400 s prázdnym telom | Možný starší server. Prejde na staršiu verziu iba vtedy, ak je to povolené. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 alebo 403 | `PermissionDeniedError`, aj keď je prechod na staršiu verziu povolený | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx alebo časový limit | `PeerUnavailableError`. Výpadok nie je dôkazom o období. | Zachytené kódom politiky; bez zmrazeného partnerského procesu |

Pravidlo pre HTTP sa týka `400` tiel odpovedí. Odpoveď `401` alebo `403` súvisí s
[autorizáciou](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
a nie so správou verzií, takže laboratórne cvičenie ju nikdy nepovažuje za údaj o období. Rovnaké rozhodnutie používa aj
politika testovania v TypeScript SDK. SDK 2.3.0 to však `mode="auto"` nerobí: cez HTTP
sa holá odpoveď 401 zmení na chybu JSON-RPC a klient prejde na staršiu verziu.
`test_sdk_auto_mode_downgrades_on_a_bare_401` zaznamenáva toto správanie, aby ste
videli, prečo ho laboratórne cvičenie obalí.

> [!IMPORTANT]
> Prechod na staršiu verziu spôsobený chýbajúcim tokenom zakryje skutočný problém. Klient
> sa pripojí cez 2025-11-25 a neskôr zlyhá alebo funguje s menším počtom funkcií, pričom
> nikto nekontroluje prihlasovacie údaje. Skôr než začnete zvažovať
> obdobie, vyvolajte chybu oprávnení.

## Zabráňte tichému prechodu na staršiu verziu

Matica kompatibility v špecifikácii hovorí, že klient určený iba pre modernú verziu zlyhá voči staršiemu
serveru a klient **BY MAL** najprv vykonať test, aby zlyhanie nastalo
deterministicky a „používateľ dostal konkrétnu informáciu, ako problém vyriešiť“
([správa verzií](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Laboratórne cvičenie to vynucuje dvoma spôsobmi:

1. **Pri pripájaní.** `negotiate(allow_legacy=False)` vyvolá chybu
   `DowngradeRefusedError` keď test označí server za starší.
2. **V zázname.** `require_modern(records)` vyvolá chybu `SilentDowngradeError`
   pokiaľ komunikácia nepreukazuje úspešné `server/discover` a každá neskoršia
   požiadavka neobsahovala `2026-07-28` v `_meta`. Použite to ako kontrolu v CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` pokrýva oba prípady.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` ukazuje
prečo je druhá kontrola dôležitá: `Client(mode="2026-07-28")` neodosiela test, takže
starý partnerský proces vykoná požiadavku `tools/call` skôr, než SDK odmietne odpoveď. Záznam
ukazuje, že volanie prebehlo, a `require_modern` označí ho.

## Nepodporované neznamená neúspešné

Keď partner neoznamuje určitú schopnosť alebo neuvádza nástroj, laboratórne cvičenie
hlási `unsupported` a nič neodosiela. Neúspešný `failed` znamená, že požiadavka
bola odoslaná a niečo sa pokazilo: chyba JSON-RPC, `isError`, alebo výsledok, ktorý
porušuje nástrojovú `outputSchema`. Tieto dva prípady vyžadujú odlišné riešenia. Nepodporovaný
znamená, že si vyberiete inú cestu. Pri neúspechu treba zistiť príčinu.

Špecifikácia [nástrojov](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
uvádza, že servery **MUSIA** vracať štruktúrované výsledky, ktoré zodpovedajú výstupnej
schéme, a klienti **BY MALI** ich overovať. SDK 2.3.0 ich overuje pri
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) a vyvolá chybu „Invalid structured content returned by tool“ (L1154). Laboratórium to
uvádza ako `failed`, v oboch obdobiach.

| Prípad | Výsledok | Test |
| --- | --- | --- |
| `structuredContent` zodpovedá `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` porušuje `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Starší partner bez podpory schopnosti resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Rozdiely medzi jazykmi

Každá súprava SDK si niekde ponecháva 2025-11-25 ako predvolenú hodnotu, takže samotná aktualizácia vás môže
ponechať pri starej revízii. Táto tabuľka ukazuje, čo treba zmeniť. Každá karta obsahuje
podrobnosti a riadky zdrojového kódu.

| Jazyk | Predtým (v štýle 2025-11-25) | Potom (2026-07-28) | Pasca pri návrate na staršiu verziu | Zdroj | Karta |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` s `mode="auto"` alebo `mode="2026-07-28"` | Pri HTTP `mode="auto"` sa pri holom 401 vracia na staršiu verziu; pri pripnutí sa neposiela žiadna sonda | [Migrácia na v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Klient, server a jadro 2.4.0 plus `@modelcontextprotocol/node` 2.1.2; `serveStdio()` alebo `createMcpHandler()` s `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Predvolená hodnota `connect()` stále používa nadviazanie spojenia z roku 2025 | [Podpora 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Stavové HTTP; `ProtocolVersion` ponechané na staršej revízii | `ProtocolVersion = "2026-07-28"` v možnostiach servera aj klienta; `WithHttpTransport(o => o.Stateless = true)` | Nepripnutý klient sa po 5 sekundách vráti na staršiu verziu `DiscoverProbeTimeout`, čo sa pri studenom štarte nemusí zachytiť | [vydanie v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` a `.client`, vrátane staršieho bezstavového servera | `io.modelcontextprotocol.modern.server.McpServer` a `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Starší bezstavový režim nie je 2026-07-28; Spring AI zostáva v staršom režime, ak sa nenastaví príslušná voľba | [vydanie v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` s `ClientLifecycleMode::Discover` alebo `Auto`; `with_legacy_session_mode(false)` | `serve()` stále používa `initialize` | [vydanie rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go a Ruby nie sú súčasťou tohto kurzu. Poznámky
[k referenciám pre Go a Ruby](cards/reference-go-ruby.md) sa týkajú predplatného
`StreamableHTTPOptions.Stateless` Go 1.9.0 a zbernice predplatného v Ruby 1.13.0.

> [!NOTE]
> Riadky s rozdielmi vychádzajú z poznámok k označeným vydaniam a zo zdrojového kódu jednotlivých súprav SDK. Nasledujúci
> spoločný prepis bol spustený v každom jazyku 2026-12-04. Na každej karte
> je uvedené, ktoré z ďalších ukážok jej autor spustil.

### Overte každý jazyk pomocou jedného prepisu

Bezstavový základný server každého jazyka prehrá rovnaký deväťkrokový
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) s
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Spustite každý z nich z
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Jazyk | Priečinok | Zostavenie | Test prepisu | Spustiť tu |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Áno: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` potom `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Áno, s obchádzkovým riešením pre stdio (pozri nižšie) |
| C# | `dotnet` | `dotnet restore` potom `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Áno: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Áno: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Áno: `Ran 1 test`, `OK` |

Príkazy používajú cesty pre Windows. V systémoch macOS alebo Linux použite lomky dopredu.
Ukážkové spustenie CI používa rovnaký prepis pre všetkých päť jazykov.

Prepis odhalil jednu odchýlku súpravy SDK. Súprava TypeScript SDK 2.4.0 `serveStdio`
prestane kontrolovať verziu protokolu po prvej modernej požiadavke, takže na server dorazila
nepodporovaná verzia namiesto vrátenia `-32022`. Riešenie pre TypeScript pridáva označenú kontrolu pri každej požiadavke. Karta
pre TypeScript
[pre TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
to vysvetľuje.

Matica [schopností](capability-matrix.md) uvádza pre každú funkciu a
jazyk test, ktorý ju overuje, prípady, pri ktorých sa očakáva, že nebudú
podporované, a dôvod, prečo je bunka označená ako UNVERIFIED.

Voliteľné [vzdialené pozorovanie s dátumom](remote-observations/README.md) ukazuje
prečo je tento rozdiel dôležitý: 5. decembra Microsoft Learn odmietol moderné
zisťovanie, zatiaľ čo samostatne vybraté staršie pripojenie dohodlo verziu 2025-06-18.
Záznamy nemenia júlový cieľ kurzu. Bežné laboratórne cvičenie zostáva offline.

## Úrovne a nástroje odpovedajú na odlišné otázky

- **Úrovne SDK.** V [zozname SDK](https://modelcontextprotocol.io/docs/sdk),
  sú Rust a Ruby na úrovni 1 a Java na úrovni 2. Úroveň nezaručuje
  podporu rozšírení: stránka [úrovní SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  uvádza, že rozšírenia, ako napríklad Tasks, „nie sú povinné pre žiadnu úroveň“.
- **Tri kontroly, tri otázky.** Obnovenie balíkov odpovedá na otázku „Vyriešia sa pripnuté
  verzie?“ Úspech [nástroja Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  odpovedá na otázku „Odpovedal tento server tomuto konkrétnemu klientovi?“ Úspešný
  [scenár zhody so špecifikáciou](https://github.com/modelcontextprotocol/conformance)
  odpovedá na otázku „Správa sa server tak, ako tento scenár očakáva?“
  Conformance v0.1.16 bola vydaná 2026-03-27, pred revíziou
  2026-07-28, preto skontrolujte, či scenár pokrýva revíziu, na ktorú cielite. Ani jedna
  z týchto troch vecí vám nepovie, ktorú revíziu použilo konkrétne pripojenie. To ukáže
  trasovanie.

## Spustenie laboratória

V [`solution/python`](solution/python/README.md), nainštalujte pripnutú súpravu SDK
a vyskúšajte moderného partnera a potom staršieho:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Očakávaný výstup:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

Druhý príkaz zámerne skončí s kódom 1. Riešenie
[v jazyku Python](solution/python/README.md) uvádza aj ďalších partnerov: takého, ktorý mlčí
, takého, ktorý posiela nezmysly, a takého, ktorý odmietne požiadavku s chybou oprávnení.

## Overenie

V `solution/python`, spustite:

```powershell
python -W error -m unittest -v test_migration
```

Očakávajte `Ran 25 tests` a `OK`. Súprava testov nepotrebuje sieť a testy
čakajúce na tichého partnera prejdú po uplynutí časového limitu 0,5 sekundy namiesto čakania. Kontroluje sa
aj to, že:

- Potvrdené trasovania pred zmenou, po zmene a po návrate dokazujú verzie 2025-11-25,
  2026-07-28 a zámerný návrat na staršiu verziu; nový záznam sa s nimi zhoduje
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 odmieta `x-mcp-header` anotáciu `float` parametra
  pri registrácii nástroja (`test_x_mcp_header_is_validated_at_registration`).
  Špecifikácia [nástrojov](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  povoľuje anotáciu iba pri parametroch typu celé číslo, reťazec a boolean.

Súbor README riešenia [v jazyku Python](solution/python/README.md#verify) priraďuje všetkých 25
testov k tomu, čo dokazujú.

## Pôvod zdrojov

- Špecifikácia 2026-07-28:
  [spätná kompatibilita stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [spätná kompatibilita Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [správa verzií](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [životný cyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [nástroje](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  a [zoznam zmien](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, a
  `src/mcp/server/mcpserver/tools/base.py`. Poznámky k vydaniu
  [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  opisujú overovanie pri registrácii `x-mcp-header` nástroja (#3620).
- Zdroje pre TypeScript, C#, Java, Rust, Go a Ruby sú uvedené na každej
  [karte](#language-deltas).
- Zmrazené partnerské programy v `solution/python` používajú na vytvorenie svojich bajtov wire iba štandardnú knižnicu,
  takže aktualizácia súpravy SDK nemôže zmeniť to, čo odosielajú.

Vráťte sa na [vzdelávaciu cestu modulu](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->