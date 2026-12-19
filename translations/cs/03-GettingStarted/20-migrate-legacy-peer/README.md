# Migrace listopadového peeru a prokázání použitého protokolu

> Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aktualizace SDK vám neřekne, který protokol vaše připojení používá. Klient
vytvořený pro 2026-07-28 může stále komunikovat se starým serverem pomocí
verze 2025-11-25, aniž by došlo k chybě. V tomto laboratorním cvičení prověříte staré i nové peery, přejdete zpět
na listopadovou revizi pouze tehdy, když jste to povolili, a zaznamenáte trasu
komunikace, která prokáže, která revize se použila.

Představte si to jako telefonát, který zahájíte otázkou: „Mluvíte novým
dialektem?“ Pokud odpoví ano, pokračujete. Pokud řeknou „Ano, ale pouze
v těchto verzích,“ vyberete jednu z nich a zůstanete u nového dialektu. Pokud
jsou zmatení nebo neodpoví, přepnete na starý dialekt, ale jen pokud k tomu
máte oprávnění. A pokud řeknou „Na toto číslo nesmíte volat,“
dialekt nepřepínáte. Získáte povolení.

## Cíle výuky

- Porovnat komunikaci verze 2025-11-25 s verzí 2026-07-28 na úrovni přenosu.
- Provést sondu pomocí `server/discover` a zpracovat všechny výsledky definované specifikací.
- Vytvořit klienta, který vyžaduje 2026-07-28 a při nepodporované verzi hlasitě selže, místo aby přešel na starší verzi.
- Chyby oprávnění nezahrnovat do logiky přechodu na starší verzi.
- Nepodporovanou funkci odlišit od selhání.
- Najít rozdíly při migraci pro Python, TypeScript, C#, Javu a Rust a
  ověřit každý jazyk podle společného přepisu komunikace.

## Předpoklady

Nejprve dokončete lekci [bezstavové požadavky a explicitní handly](../17-stateless-core/README.md)
. Představuje `server/discover`, pro každý požadavek `_meta`a společný
přepis komunikace, který toto cvičení znovu používá.

| Jazyk | Runtime | Připnutá verze SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Řešení v Pythonu](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Řešení v TypeScriptu](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [Řešení v C# řešení](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Řešení v Rustu](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Řešení v Javě](solution/java/README.md) |

Cvičení probíhá offline. Každý peer je místní proces a nejsou potřeba žádné cloudové zdroje ani
přihlašovací údaje. Hlavní postup je v Pythonu a zmrazené Python peery
ve složce [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) slouží všem jazykům. Řešení v TypeScriptu,
C#, Rustu a Javě používají stejné peery se svými vlastními SDK a
zaznamenávají vlastní trasu. Java SDK 2.2.0 nemá automatický přechod na starší verzi, proto řešení v Javě
provádí tento přechod explicitně. Každý jazyk má také svou
[migrační kartu](#language-deltas). Go je pouze referenční poznámka.

## Co se mezi revizemi změnilo

Protokol [změn 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
odstraňuje `initialize` handshake a relace (SEP-2575, SEP-2567). Následující
řádky ukazují změny viditelné v komunikaci:

| | 2025-11-25 (předtím) | 2026-07-28 (poté) |
| --- | --- | --- |
| Zahájení | `initialize`, poté `notifications/initialized` | Volitelná `server/discover` sonda |
| Kde se uvádí verze | V handshaku, jednou za připojení | V `_meta` u každého požadavku |
| Identita serveru | `serverInfo` v `initialize` odpovědi | `io.modelcontextprotocol/serverInfo` v odpovědi `_meta` |
| Stav | Jedna relace na připojení (`Mcp-Session-Id` přes HTTP) | Žádný; každý požadavek je samostatný ([životní cyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Výsledky | Prosté objekty výsledků | Obsahují `resultType`, například `"complete"` (SEP-2322); seznamové výsledky také obsahují `ttlMs` a `cacheScope` (SEP-2549) |
| Neshoda verzí | Server ve své odpovědi vybere verzi | `-32022` `UnsupportedProtocolVersionError` s `data.supported` ([verzováním](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Změna na straně serveru je v Pythonu malá. `MCPServer` nahrazuje `FastMCP`a
stejný proces stále přijímá handshake starého klienta. Proto jeden server
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), vytvořil obě níže uvedené trasy – před změnou
i po ní:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Právě ve změně klienta se skrývá přechod na starší verzi. Ručně sestavené vrstvy stále komunikují
pomocí 2025-11-25 v SDK 2.3.0. `Client` ve výchozím nastavení provádí sondu:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Karta pro [Python](cards/python.md) obsahuje úplné srovnání před změnou a po ní, tabulku
režimů i zachycené trasy.

## Čtěte komunikaci: před změnou, po ní a při přechodu na starší verzi

Toto je anotovaný přepis z laboratorního cvičení. Vychází ze tří potvrzených
tras v [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Každý řádek `→` nebo `←`
je jedna zpráva JSON-RPC, zhuštěná; `…` označuje pole, která byla zkrácena.
`→` znamená směr od klienta k serveru a `←` od serveru ke klientovi.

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

Soubory tras obsahují také `event` záznamy, například `probe` a `negotiated`.
. Jde o poznámky klienta, nikoli o zprávy přenášené po síti. `prove_revision()` ignoruje
je a určuje éru pouze z vlastních zpráv.

> [!TIP]
> Tento přepis slouží ke čtení. Strojově ověřovaný přepis je
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) v lekci
> o bezstavovém jádru. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> znovu jej přehraje proti serveru libovolného jazyka, jak ukazuje část
> [Ověřte všechny jazyky podle jednoho přepisu](#check-every-language-against-one-transcript).

## Rozhodněte, kdy přejít na starší verzi

Pravidla [zpětné kompatibility pro stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
říkají, že klient podporující obě éry **BY MĚL** provést sondu pomocí `server/discover`
před jakýmkoli jiným požadavkem. Výsledek určuje éru:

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

Přechod na starší verzi **NESMÍ** být podmíněn jediným konkrétním kódem chyby, protože starší
servery na neznámý požadavek před`initialize` odpovídají „chybami definovanými implementací,
běžně (nebo `-32601` případně `-32602`) vůbec neodpoví“
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Výsledky stdio

| Výsledek sondy | Rozhodnutí specifikace | SDK 2.3.0 `negotiate()` | v tomto cvičení `mode="auto"` | Test |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Moderní. Vybere verzi z `supportedVersions`. | Moderní | Moderní | `test_discover_success_runs_modern` |
| (b) `-32022` se vzájemně podporovanou verzí | Moderní. Použije uvedenou verzi; nepřechází na starší. | Jednou zopakuje požadavek s touto verzí | Jednou zopakuje požadavek | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, bez vzájemně podporované verze | Moderní. Nepřecházet na starší. | `NoMutualVersionError` | Vrátí chybu, pokud `supported` uvádí pouze moderní verze; jinak přejde na starší | `test_no_mutual_version_never_falls_back` |
| `-32020` nebo `-32021` | Rozpoznané moderní chyby označují moderní server | `ModernPeerError` | Přejde na starší verzi | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, jiná chyba nebo výsledek, který není `DiscoverResult` | Starší. Přejít na starší verzi. | Přejde na starší jen tehdy, pokud je to povoleno | Přejde na starší verzi | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Žádná odpověď před vypršením časového limitu | Starší. Přejít na starší verzi. | Přejde na starší jen tehdy, pokud je to povoleno; časový limit lze nastavit | Přejde na starší po 10 sekundách | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Chyba oprávnění (`-32010`, chybový kód definovaný implementací, který toto cvičení používá) | Při doslovném výkladu jde o „jakoukoli jinou chybu“, tedy starší server | `PermissionDeniedError`; nikdy nepřejde na starší verzi | Přejde na starší verzi | `test_permission_error_on_the_probe_never_falls_back` |

Sloupec SDK vychází z `negotiate_auto` v
`mcp/client/_probe.py` (L52-114). SDK opakuje požadavek při vzájemně podporované `-32022` (verzi v L72-77)
a odesílá `initialize` při každé jiné chybě JSON-RPC (v L80-81). Časový limit sondy
je nastaven na `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Řádek týkající se oprávnění je jedinou záměrnou odchylkou tohoto cvičení od doslovného znění
specifikace. Stránka
[o verzování](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
říká, že cokoli jiného než rozpoznaná moderní chyba „označuje starší
server“. Cvičení považuje chybu oprávnění za nedostatek důkazů pro obě možnosti a
zastaví se. Klient k tomu může vždy přistoupit: klient podporující pouze moderní verze zde
tak jako tak selže a `initialize` odeslaný bez oprávnění problém s
oprávněním nevyřeší.

### Výsledky Streamable HTTP

Klient podporující obě éry může při HTTP **ZKUSIT** nejprve moderní požadavek. V případě
`400 Bad Request`by **MĚL** zkontrolovat tělo odpovědi: rozpoznaná moderní chyba
znamená, že je třeba požadavek zopakovat nebo opravit; prázdné či nerozpoznané tělo znamená
přechod na starší verzi
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Odpověď | Toto cvičení | Test |
| --- | --- | --- |
| 400 s prázdným tělem | Možný starší server. Přechod na starší jen tehdy, pokud je povolen. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 nebo 403 | `PermissionDeniedError`, i když je přechod na starší verzi povolen | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx nebo vypršení časového limitu | `PeerUnavailableError`. Výpadek není důkazem použité éry. | Zpracováno kódem zásad; bez zmrazeného peeru |

Pravidlo HTTP se týká `400` těl odpovědí. Chyba `401` nebo `403` souvisí s
[autorizací](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, nikoli s verzováním, proto ji cvičení nikdy nepovažuje za údaj o éře. Stejné rozhodnutí dělá
zásada sondy SDK pro TypeScript. SDK 2.3.0 to `mode="auto"` nedělá: při HTTP
se z prosté odpovědi 401 stane chyba JSON-RPC a klient přejde na starší verzi.
`test_sdk_auto_mode_downgrades_on_a_bare_401` Toto chování
zaznamenává, abyste viděli, proč ho cvičení obaluje.

> [!IMPORTANT]
> Přechod na starší verzi způsobený chybějícím tokenem skrývá skutečný problém. Klient
> se připojí pomocí 2025-11-25 a později selže, případně funguje s méně funkcemi, a
> nikdo nekontroluje přihlašovací údaje. Než začnete zvažovat éru, vyvolejte chybu oprávnění.
> nejprve.

## Zajistěte, aby tichý přechod na starší verzi selhal

Matice kompatibility ve specifikaci říká, že klient podporující pouze moderní verze při komunikaci se starším
serverem selže a klient **BY MĚL** nejprve provést sondu, aby selhání bylo
deterministické a „zobrazilo uživateli použitelnou chybu“
([o verzování](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Cvičení to vynucuje dvěma způsoby:

1. **Při připojení.** `negotiate(allow_legacy=False)` vyvolá chybu
   `DowngradeRefusedError` když sonda zjistí starší server.
2. **V trase.** `require_modern(records)` vyvolá chybu `SilentDowngradeError`
   pokud komunikace neukazuje úspěšné `server/discover` a každý pozdější
   požadavek neobsahoval `2026-07-28` v `_meta`. Použijte to jako kontrolu v CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` Pokrývá oba případy.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` Ukazuje
proč je druhá kontrola důležitá: `Client(mode="2026-07-28")` neodesílá sondu, takže
starý peer provede volání, než SDK odmítne odpověď. Trasa `tools/call` ukazuje, že volání proběhlo, a
to označí. `require_modern` Nepodporované neznamená neúspěšné

## Když peer neoznamuje funkci nebo neuvádí nástroj, cvičení

.
hlásí `unsupported` a nic neodesílá. Výsledek `failed` znamená, že požadavek
byl odeslán a něco se pokazilo: chyba JSON-RPC, `isError`, nebo výsledek, který
porušuje `outputSchema`nástroje. Tyto dva případy vyžadují různé opravy. Nepodporováno
znamená, že zvolíte jiný postup. Selhání znamená, že budete problém zkoumat.

Specifikace [nástrojů](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
říká, že servery **MUST** vracet strukturované výsledky odpovídající výstupnímu
schématu a klienti **SHOULD** je ověřovat. SDK 2.3.0 je ověřuje při
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) a vyvolá chybu „Invalid structured content returned by tool“ (L1154). Laboratoř
to v obou obdobích uvádí jako `failed`, v obou obdobích.

| Případ | Výsledek | Test |
| --- | --- | --- |
| `structuredContent` odpovídá `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` porušuje `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Starší protějšek bez schopnosti resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Rozdíly mezi jazyky

Každé SDK si někde ponechává jako výchozí hodnotu 2025-11-25, takže samotná aktualizace
vás může ponechat na staré revizi. Tato tabulka ukazuje, co změnit. Každá karta obsahuje
podrobnosti a řádky zdrojového kódu.

| Jazyk | Předtím (styl 2025-11-25) | Poté (2026-07-28) | Úskalí při přechodu na starší verzi | Zdroj | Karta |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` s `mode="auto"` nebo `mode="2026-07-28"` | Přes HTTP, `mode="auto"` přejde na starší verzi při prosté odpovědi 401; připnutí verze neodesílá sondu | [Migrace na v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Klient, server a jádro 2.4.0 plus `@modelcontextprotocol/node` 2.1.2; `serveStdio()` nebo `createMcpHandler()` s `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Výchozí hodnota `connect()` stále odpovídá handshake z roku 2025 | [Podpora 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Stavový HTTP; `ProtocolVersion` ponecháno na starší revizi | `ProtocolVersion = "2026-07-28"` v nastaveních serveru a klienta; `WithHttpTransport(o => o.Stateless = true)` | Nepřipnutý klient přejde na starší verzi po 5sekundovém `DiscoverProbeTimeout`, který může při studeném startu proběhnout bez povšimnutí | [Vydání v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` a `.client`, včetně staršího bezstavového serveru | `io.modelcontextprotocol.modern.server.McpServer` a `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Starší bezstavová verze není 2026-07-28; Spring AI zůstává ve starší verzi, pokud toto nastavení nepoužijete | [Vydání v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` s `ClientLifecycleMode::Discover` nebo `Auto`; `with_legacy_session_mode(false)` | `serve()` stále běží `initialize` | [Vydání rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go a Ruby nejsou součástí tohoto kurzu. Poznámky
[k referencím pro Go a Ruby](cards/reference-go-ruby.md) pokrývají odběrnou sběrnici verze 1.9.0 pro Go
`StreamableHTTPOptions.Stateless` a verze 1.13.0 pro Ruby.

> [!NOTE]
> Řádky se změnami vycházejí z poznámek k vydáním a zdrojového kódu jednotlivých SDK. Níže uvedený
> společný přepis byl spuštěn ve všech jazycích 2026-12-04. Na každé kartě
> je uvedeno, které další ukázky její autor spustil.

### Ověřte každý jazyk pomocí jediného přepisu

Bezstavový základní server každého jazyka přehrává stejný devítikrokový přepis
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) s
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Spusťte každý z nich z
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Jazyk | Složka | Sestavení | Test přepisu | Spustit zde |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Ano: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` poté `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Ano, s náhradním řešením pro stdio (viz níže) |
| C# | `dotnet` | `dotnet restore` poté `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Ano: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Ano: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Ano: `Ran 1 test`, `OK` |

Příkazy používají cesty systému Windows. V systému macOS nebo Linux použijte lomítka.
Ukázkové běhy CI používají stejný přepis pro všech pět jazyků.

Přepis odhalil jednu odchylku SDK. V TypeScript SDK 2.4.0 `serveStdio`
se po prvním moderním požadavku přestane kontrolovat verze protokolu, takže na server dorazila
nepodporovaná verze místo toho, aby byla vrácena chyba `-32022`. Řešení pro
TypeScript přidává označenou kontrolu pro každý požadavek. V kartě
[TypeScriptu](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
je to vysvětleno.

Matice [schopností](capability-matrix.md) uvádí pro každou funkci a
jazyk test, který ji ověřuje, případy, u nichž se očekává, že nebudou
podporovány, a důvod, proč je buňka označena jako UNVERIFIED.

Volitelné [pozorování vzdáleného systému s datem](remote-observations/README.md) ukazuje,
proč na tomto rozlišení záleží: 5. prosince Microsoft Learn odmítl moderní
zjišťování, zatímco samostatně zvolené starší připojení vyjednalo 2025-06-18.
Záznamy nemění červencový cíl kurzu. Běžná laboratorní práce zůstává offline.

## Úrovně a nástroje odpovídají na různé otázky

- **Úrovně SDK.** V [seznamu SDK](https://modelcontextprotocol.io/docs/sdk),
  jsou Rust a Ruby na úrovni 1 a Java na úrovni 2. Úroveň nezaručuje
  podporu rozšíření: stránka [úrovní SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  uvádí, že rozšíření, jako jsou Tasks, „nejsou povinná pro žádnou úroveň“.
- **Tři kontroly, tři otázky.** Obnovení balíčků odpovídá na otázku „Lze vyřešit připnuté
  verze?“ Úspěch [Inspectoru 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  odpovídá na otázku „Odpověděl tento server tomuto konkrétnímu klientovi?“ Úspěšný
  [scénář shody](https://github.com/modelcontextprotocol/conformance)
  odpovídá na otázku „Chová se server podle očekávání tohoto scénáře?“
  Conformance v0.1.16 byla vydána 2026-03-27, před revizí 2026-07-28,
  proto ověřte, zda scénář pokrývá revizi, na kterou cílíte. Ani jedna
  z těchto tří věcí vám neřekne, kterou revizi použilo konkrétní připojení. To ukáže
  záznam trasování.

## Spuštění laboratorní úlohy

V adresáři [`solution/python`](solution/python/README.md), nainstalujte připnuté SDK
a vyzkoušejte moderního a potom staršího protějška:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Očekávaný výstup:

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

Druhý příkaz záměrně skončí s kódem 1. Řešení pro
[Python](solution/python/README.md) uvádí další protějšky: takový, který mlčí,
takový, který odesílá nesmyslná data, a takový, který odmítne požadavek s chybou oprávnění.

## Ověření

V adresáři `solution/python`, spusťte:

```powershell
python -W error -m unittest -v test_migration
```

Očekávejte `Ran 25 tests` a `OK`. Sada testů nevyžaduje síť a testy
čekající na mlčícího protějška projdou po vypršení časového limitu 0,5 sekundy, aniž by se čekalo. Ověřuje také, že:
Dále ověřuje, že:

- Uložené záznamy trasování před změnou, po ní a po návratu na starší verzi dokazují revize 2025-11-25,
  2026-07-28 a záměrný návrat na starší verzi; nový záznam jim odpovídá
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 odmítá anotaci `x-mcp-header` u `float` parametru, když
  registrujete nástroj (`test_x_mcp_header_is_validated_at_registration`).
  Specifikace [nástrojů](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  povoluje anotaci pouze u celočíselných, řetězcových a logických parametrů.

Soubor README řešení pro [Python](solution/python/README.md#verify) přiřazuje všech 25
testů k tomu, co ověřují.

## Původ zdrojů

- Specifikace 2026-07-28:
  [zpětná kompatibilita stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [zpětná kompatibilita Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [správa verzí](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [životní cyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [nástroje](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  a [seznam změn](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, a
  `src/mcp/server/mcpserver/tools/base.py`. Poznámky k vydání
  [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  popisují validaci `x-mcp-header` při registraci (#3620).
- Zdroje pro TypeScript a C#, Javu, Rust, Go a Ruby jsou uvedeny na každé
  [kartě](#language-deltas).
- Zmrazení protějšci v `solution/python` používají pro bajty přenášené po síti pouze standardní knihovnu,
  takže aktualizace SDK nemůže změnit, co odesílají.

Zpět na [studijní cestu modulem](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->