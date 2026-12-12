# Migrați un peer din noiembrie și demonstrați ce protocol a fost folosit

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Actualizarea unui SDK nu vă spune ce protocol folosește conexiunea. Un
client creat pentru 2026-07-28 poate ajunge totuși să comunice folosind 2025-11-25 cu un
server vechi, fără să apară vreo eroare. În acest laborator, testați peers vechi și noi, reveniți
la revizia din noiembrie numai dacă ați permis acest lucru și înregistrați o urmă de comunicație
care demonstrează ce revizie a fost folosită.

Gândiți-vă la asta ca la un apel telefonic în care începeți întrebând: „Vorbiți noul
dialect?” Dacă răspund afirmativ, continuați. Dacă spun „Da, dar numai
aceste versiuni”, alegeți una dintre ele și păstrați noul dialect. Dacă sunt
nedumeriți sau nu răspund, treceți la dialectul vechi, dar numai dacă aveți
permisiunea. Iar dacă spun „Nu aveți voie să sunați la acest număr”, nu
schimbați dialectul. Obțineți permisiunea.

## Obiective de învățare

- Comparați pe fir o conexiune 2025-11-25 cu una 2026-07-28.
- Testați cu `server/discover` și gestionați fiecare rezultat definit de specificație.
- Creați un client care necesită 2026-07-28 și care eșuează explicit, fără să revină la o versiune anterioară.
- Excludeți erorile de permisiune din logica de revenire.
- Raportați diferit o funcționalitate nesuportată față de una care a eșuat.
- Găsiți diferențele de migrare pentru Python, TypeScript, C#, Java și Rust și
  verificați fiecare variantă față de o transcriere comună a comunicației.

## Cerințe preliminare

Parcurgeți mai întâi [cererile fără stare și handle-urile explicite](../17-stateless-core/README.md)
. Aceasta introduce `server/discover`, per cerere, `_meta`și transcrierea comună a comunicației pe care o reutilizează acest laborator.
transcrierea comunicației pe care o reutilizează acest laborator.

| Limbaj | Runtime | SDK fixat | Instrucțiuni |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [soluție Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [soluție TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [soluție C# soluție](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [soluție Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [soluție Java](solution/java/README.md) |

Laboratorul funcționează offline. Fiecare peer este un proces local și nu sunt necesare resurse cloud sau
credențiale. Python este parcursul principal, iar peer-urile Python înghețate
din [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) deservesc toate limbajele. Soluțiile TypeScript,
C#, Rust și Java folosesc aceleași peer-uri cu propriul SDK și
își înregistrează propria urmă. SDK-ul Java 2.2.0 nu are revenire automată, așa că soluția
Java face revenirea explicită. Fiecare limbaj primește și un
[card de migrare](#language-deltas). Go este doar o notă de referință.

## Ce s-a schimbat între revizii

Jurnalul de modificări [din 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
elimină `initialize` handshake-ul și sesiunile (SEP-2575, SEP-2567). Aceste
rânduri prezintă modificările vizibile pe fir:

| | 2025-11-25 (înainte) | 2026-07-28 (după) |
| --- | --- | --- |
| Deschidere | `initialize`, apoi `notifications/initialized` | Testare opțională `server/discover` sondă |
| Unde se află versiunea | În handshake, o dată pe conexiune | În `_meta` la fiecare cerere |
| Identitatea serverului | `serverInfo` în `initialize` rezultat | `io.modelcontextprotocol/serverInfo` în rezultat `_meta` |
| Stare | O sesiune per conexiune (`Mcp-Session-Id` pe HTTP) | Niciuna; fiecare cerere este independentă ([ciclu de viață](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Rezultate | Obiecte de rezultat simple | Include `resultType`, precum `"complete"` (SEP-2322); rezultatele de tip listă includ și `ttlMs` și `cacheScope` (SEP-2549) |
| Nepotrivire de versiune | Serverul alege o versiune în răspuns | `-32022` `UnsupportedProtocolVersionError` cu `data.supported` ([versionare](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

În Python, modificarea serverului este minoră. `MCPServer` înlocuiește `FastMCP`, iar
același proces acceptă în continuare handshake-ul unui client vechi. De aceea, un singur server,
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), a produs atât urmele de dinainte
cât și cele de după, prezentate mai jos:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Modificarea clientului este locul unde se ascunde revenirea la versiuni anterioare. Straturile construite manual încă folosesc
2025-11-25 cu SDK-ul 2.3.0. `Client` testează implicit cu o sondă:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Cardul [Python](cards/python.md) conține varianta completă de dinainte și de după, cu tabelul
modurilor și urmele capturate.

## Citiți comunicația: înainte, după și revenire

Aceasta este transcrierea adnotată a laboratorului. Este construită din cele trei
urme incluse în [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Fiecare `→` sau `←`
linie este un mesaj JSON-RPC, condensat, cu `…` în locul câmpurilor eliminate.
`→` indică mesajele de la client la server, iar `←` indică mesajele de la server la client.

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

Fișierele cu urme conțin și `event` înregistrări precum `probe` și `negotiated`.
Acestea sunt notele clientului, nu mesaje de pe fir. `prove_revision()` le ignoră
și stabilește perioada doar pe baza mesajelor.

> [!TIP]
> Această transcriere este destinată lecturii. Cea verificată automat se află
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) în lecția de bază
> fără stare. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> o redă în raport cu serverul oricărui limbaj, după cum se arată în
> [Verificați fiecare limbaj față de o singură transcriere](#check-every-language-against-one-transcript).

## Decideți când să reveniți la o versiune anterioară

Regulile [de compatibilitate inversă pentru stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
prevăd că un client care acceptă ambele perioade **AR TREBUI SĂ** testeze cu `server/discover`
înaintea oricărei alte cereri. Rezultatul stabilește perioada:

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

Revenirea **NU TREBUIE SĂ** depindă de un anumit cod de eroare, deoarece serverele vechi răspund la o cerere pre-
necunoscută`initialize` cu erori „definite de implementare
în mod obișnuit (sau `-32601` sau nu răspund deloc” `-32602`) stdio
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Rezultate stdio

| Rezultatul sondei | Regula specificației | SDK-ul `negotiate()` | 2.3.0 din acest laborator `mode="auto"` | Testare |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Modern. Selectați o versiune din `supportedVersions`. | Modern | Modern | `test_discover_success_runs_modern` |
| (b) `-32022` cu o versiune comună | Modern. Folosiți o versiune listată; nu reveniți la una anterioară. | Reîncearcă o dată cu acea versiune | Reîncearcă o dată | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, fără versiune comună | Modern. Nu reveniți la o versiune anterioară. | `NoMutualVersionError` | Generează o eroare dacă `supported` listează numai versiuni moderne; altfel revine la o versiune anterioară | `test_no_mutual_version_never_falls_back` |
| `-32020` sau `-32021` | Erorile moderne recunoscute identifică un server modern | `ModernPeerError` | Revine la o versiune anterioară | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, o altă eroare sau un rezultat care nu este `DiscoverResult` | Vechi. Reveniți la o versiune anterioară. | Revine la o versiune anterioară numai dacă este permis | Revine la o versiune anterioară | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Niciun răspuns în intervalul de timeout | Vechi. Reveniți la o versiune anterioară. | Revine la o versiune anterioară numai dacă este permis; timeout-ul poate fi injectat | Revine la o versiune anterioară după 10 secunde | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Eroare de permisiune (`-32010`, un cod definit de implementare folosit de acest laborator) | Conform interpretării literale, „orice altă eroare”, deci vechi | `PermissionDeniedError`; nu revine niciodată la o versiune anterioară | Revine la o versiune anterioară | `test_permission_error_on_the_probe_never_falls_back` |

Coloana SDK este bazată pe `negotiate_auto` din
`mcp/client/_probe.py` (L52-114). SDK-ul reîncearcă la o versiune comună `-32022` (L72-77)
și trimite `initialize` pentru orice altă eroare JSON-RPC (L80-81). Timeout-ul sondei
este de `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Rândul privind permisiunile reprezintă singura abatere deliberată a laboratorului de la formularea literală a
specificației. Pagina despre
[versionare](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
spune că orice altceva decât o eroare modernă recunoscută „identifică un server
vechi”. Laboratorul tratează o eroare de permisiune ca pe o lipsă de dovezi în oricare direcție și
se oprește. Clientul poate proceda astfel în orice caz: un client care acceptă numai versiuni moderne eșuează aici
oricum, iar o `initialize` trimisă fără permisiune nu rezolvă problema de
permisiune.

### Rezultate pentru Streamable HTTP

Pe HTTP, un client compatibil cu ambele perioade **POATE** încerca mai întâi o cerere modernă. Pe
`400 Bad Request`, acesta **AR TREBUI SĂ** inspecteze corpul: o eroare modernă recunoscută
înseamnă că cererea trebuie reîncercată sau corectată, iar un corp gol sau nerecunoscut înseamnă
revenire la o versiune anterioară
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Răspuns | Acest laborator | Testare |
| --- | --- | --- |
| 400 cu un corp gol | Posibil server vechi. Revine la o versiune anterioară numai dacă este permis. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 sau 403 | `PermissionDeniedError`, chiar și atunci când revenirea la o versiune anterioară este permisă | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx sau timeout | `PeerUnavailableError`. O întrerupere de serviciu nu este o dovadă privind perioada. | Acoperit de codul de politică; nu există un peer înghețat |

Regula HTTP se referă la `400` corpuri. Un `401` sau `403` provine din
[autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, nu din versionare, așa că laboratorul nu îl interpretează niciodată ca pe un indiciu al perioadei. Politica sondei din SDK-ul TypeScript ia aceeași decizie. SDK-ul 2.3.0
nu procedează astfel: prin HTTP, `mode="auto"` un 401 simplu devine o eroare JSON-RPC, iar clientul revine la o versiune anterioară.
înregistrează acest comportament, ca să
`test_sdk_auto_mode_downgrades_on_a_bare_401` puteți vedea de ce laboratorul îl încadrează într-un înveliș.
puteți vedea de ce laboratorul îl încadrează într-un înveliș.

> [!IMPORTANT]
> O revenire cauzată de lipsa unui token ascunde problema reală. Clientul
> se conectează la 2025-11-25, apoi eșuează mai târziu sau funcționează cu mai puține funcționalități, iar
> nimeni nu verifică datele de autentificare. Verificați erorile de permisiune înainte să luați în calcul
> perioada.

## Faceți ca revenirea silențioasă să eșueze

Matricea de compatibilitate din specificație spune că un client numai pentru versiuni moderne eșuează în fața unui server
vechi, iar clientul **AR TREBUI SĂ** testeze mai întâi cu o sondă, astfel încât să eșueze
în mod determinist și „să afișeze utilizatorului o eroare pentru care poate lua măsuri”
([versionare](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Laboratorul impune acest lucru în două moduri:

1. **La conectare.** `negotiate(allow_legacy=False)` generează o eroare
   `DowngradeRefusedError` când sonda indică un server vechi.
2. **Din urma de comunicație.** `require_modern(records)` generează o eroare `SilentDowngradeError`
   dacă urma nu arată un `server/discover` reușit și fiecare cerere ulterioară nu a inclus
   în `2026-07-28` . Folosiți-l ca verificare CI. `_meta`în

`test_client_requiring_modern_fails_loudly_on_old_peer` le acoperă pe ambele.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` arată
de ce contează a doua verificare: `Client(mode="2026-07-28")` nu trimite nicio sondă, așa că
peer-ul vechi execută apelul `tools/call` înainte ca SDK-ul să respingă răspunsul. Urma
arată că apelul a fost executat, iar `require_modern` semnalează acest lucru.

## Nesuportat nu înseamnă eșuat

Când un peer nu anunță o capabilitate sau nu listează un instrument, laboratorul
raportează `unsupported` și nu trimite nimic. Un `failed` rezultat înseamnă că solicitarea
a fost trimisă și ceva nu a funcționat: o eroare JSON-RPC, `isError`, sau un rezultat care
încalcă `outputSchema`regulile instrumentului. Cele două necesită remedieri diferite. Nesuportat
înseamnă că alegi o altă cale. Eșuat înseamnă că investighezi.

Specificația [instrumentelor](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
spune că serverele **TREBUIE** să returneze rezultate structurate conforme cu schema de ieșire, iar clienții
iar clienții **AR TREBUI SĂ** le valideze. SDK 2.3.0 validează la
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) și generează eroarea „Invalid structured content returned by tool” (L1154). Laboratorul
raportează acest lucru ca `failed`, în ambele perioade.

| Caz | Rezultat | Test |
| --- | --- | --- |
| `structuredContent` corespunde `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` încalcă `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Peer vechi fără capabilitatea resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Diferențe între limbaje

Fiecare SDK păstrează undeva versiunea 2025-11-25 ca valoare implicită, așa că simpla actualizare te poate
lăsa la vechea revizie. Tabelul arată ce trebuie schimbat. Fiecare fișă conține
detaliile și liniile-sursă.

| Limbaj | Înainte (stilul 2025-11-25) | După (2026-07-28) | Capcana retrocompatibilității | Sursă | Fișă |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` cu `mode="auto"` sau `mode="2026-07-28"` | Prin HTTP, `mode="auto"` revine la versiunea anterioară la un 401 simplu; fixarea versiunii nu trimite nicio sondă | [Migrarea la v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Clientul, serverul și nucleul 2.4.0 plus `@modelcontextprotocol/node` 2.1.2; `serveStdio()` sau `createMcpHandler()` cu `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | O valoare implicită `connect()` folosește în continuare negocierea inițială din 2025 | [Compatibilitate cu 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP cu stare; `ProtocolVersion` rămas la o revizie anterioară | `ProtocolVersion = "2026-07-28"` în opțiunile serverului și clientului; `WithHttpTransport(o => o.Stateless = true)` | Un client fără versiune fixată revine la versiunea anterioară după 5 secunde `DiscoverProbeTimeout`, un interval pe care o pornire la rece îl poate depăși | [versiunea v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` și `.client`, inclusiv serverul vechi fără stare | `io.modelcontextprotocol.modern.server.McpServer` și `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Serverul vechi fără stare nu folosește 2026-07-28; Spring AI rămâne la versiunea veche dacă nu este configurat | [versiunea v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` cu `ClientLifecycleMode::Discover` sau `Auto`; `with_legacy_session_mode(false)` | `serve()` rulează în continuare `initialize` | [versiunea rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go și Ruby nu sunt incluse în acest curs. Notele de referință pentru
[Go și Ruby](cards/reference-go-ruby.md) acoperă
`StreamableHTTPOptions.Stateless` magistrala de abonamente din Ruby 1.13.0.

> [!NOTE]
> Rândurile cu diferențe provin din notele de lansare și codul-sursă al versiunilor etichetate ale fiecărui SDK. Transcrierea comună de mai jos a fost rulată în toate limbajele pe 2026-12-04. Fiecare fișă
> precizează care dintre celelalte fragmente ale sale au fost rulate de autor.
> precizează care dintre celelalte fragmente ale sale au fost rulate de autor.

### Verifică fiecare limbaj folosind aceeași transcriere

Serverul-nucleu fără stare din fiecare limbaj redă aceiași nouă pași ai
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) cu
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Rulează fiecare pornind de la
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Limbaj | Dosar | Compilare | Testul transcrierii | Rulează aici |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Da: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` apoi `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Da, cu o soluție alternativă pentru stdio (vezi mai jos) |
| C# | `dotnet` | `dotnet restore` apoi `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Da: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Da: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Da: `Ran 1 test`, `OK` |

Comenzile folosesc căi Windows. Pe macOS sau Linux, folosește bare oblice.
Rulările CI de exemplu folosesc aceeași transcriere pentru toate cele cinci limbaje.

Transcrierea a identificat o abatere a SDK-ului. SDK-ul TypeScript 2.4.0 `serveStdio`
nu mai verifică versiunea protocolului după prima solicitare modernă, astfel că o
versiune nesuportată a ajuns la server în loc să returneze `-32022`. Soluția TypeScript adaugă o verificare etichetată pentru fiecare solicitare. Fișa
TypeScript
[explică acest lucru.](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
explică acest lucru.

Matricea [capabilităților](capability-matrix.md) enumeră, pentru fiecare funcționalitate și
limbaj, testul care o verifică, cazurile care se consideră
nesuportate și motivul pentru care o celulă este NEVERIFICATĂ.

Observația opțională [la distanță, datată,](remote-observations/README.md) arată
de ce contează această distincție: pe 5 decembrie, Microsoft Learn a refuzat
descoperirea modernă, în timp ce o conexiune veche selectată separat a negociat versiunea 2025-06-18.
Capturile nu schimbă ținta din iulie a cursului. Laboratorul obișnuit rămâne offline.

## Nivelurile și instrumentele răspund la întrebări diferite

- **Nivelurile SDK.** În lista [SDK-urilor](https://modelcontextprotocol.io/docs/sdk),
  Rust și Ruby sunt de nivelul 1, iar Java este de nivelul 2. Un nivel nu garantează
  compatibilitatea cu extensiile: pagina despre [nivelurile SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  spune că extensii precum Tasks „nu sunt obligatorii pentru niciun nivel”.
- **Trei verificări, trei întrebări.** Restaurarea pachetelor răspunde la întrebarea „Se rezolvă
  versiunile fixate?” Un rezultat pozitiv în [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  răspunde la întrebarea „A răspuns acest server acestui client anume?” Un scenariu
  [de conformitate din amonte](https://github.com/modelcontextprotocol/conformance)
  care trece răspunde la întrebarea „Se comportă serverul așa cum se așteaptă scenariul?”
  Conformance v0.1.16 a fost publicat pe 2026-03-27, înainte de revizia 2026-07-28,
  așa că verifică dacă un scenariu acoperă revizia vizată. Niciuna dintre
  cele trei verificări nu îți spune ce revizie a folosit o anumită conexiune. Urmărirea
  o face.

## Rulează laboratorul

Din [`solution/python`](solution/python/README.md), instalează SDK-ul fixat
și încearcă mai întâi un peer modern, apoi unul vechi:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Rezultatul așteptat:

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

A doua comandă se termină intenționat cu codul 1. Soluția
[Python](solution/python/README.md) enumeră ceilalți peer-i: unul care nu răspunde, unul cu date invalide și unul care refuză accesul cu o eroare de permisiune.
enumeră ceilalți peer-i: unul care nu răspunde, unul cu date invalide și unul care refuză accesul cu o eroare de permisiune.

## Verificare

Din `solution/python`, rulează:

```powershell
python -W error -m unittest -v test_migration
```

Așteaptă-te la `Ran 25 tests` și la `OK`. Suita nu are nevoie de rețea, iar testele
care așteaptă un peer care nu răspunde trec după un timeout de 0,5 secunde, în loc să doarmă. De asemenea, suita
verifică și că:

- Urmele salvate pentru înainte, după și revenire la versiunea anterioară dovedesc versiunile 2025-11-25,
  2026-07-28 și o revenire intenționată, iar o captură nouă corespunde acestora
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 respinge o adnotare `x-mcp-header` pe un `float` parametru când
  înregistrezi instrumentul (`test_x_mcp_header_is_validated_at_registration`).
  Specificația [instrumentelor](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  permite adnotarea numai pentru parametri întregi, șiruri și booleeni.

README-ul soluției [Python](solution/python/README.md#verify) asociază toate cele 25 de
teste cu ceea ce demonstrează.

## Proveniența surselor

- Specificația 2026-07-28:
  [compatibilitate retroactivă pentru stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [compatibilitate retroactivă pentru Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [versiuni](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [ciclu de viață](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [instrumente](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  și [jurnalul modificărilor](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, și
  `src/mcp/server/mcpserver/tools/base.py`. Notele de lansare
  [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  descriu validarea `x-mcp-header` la înregistrare (#3620).
- Sursele TypeScript, C#, Java, Rust, Go și Ruby sunt enumerate în fiecare
  [fișă](#language-deltas).
- Peer-ii înghețați din `solution/python` folosesc numai biblioteca standard pentru
  octeții transmiși, astfel încât o actualizare a SDK-ului nu le poate schimba conținutul trimis.

Revino la [traseul de învățare al modulului](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->