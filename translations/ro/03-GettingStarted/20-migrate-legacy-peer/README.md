# Migrează un peer din noiembrie și demonstrează ce versiune a protocolului a fost folosită

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Actualizarea unui SDK nu îți spune ce protocol folosește conexiunea. Un
client creat pentru 2026-07-28 poate ajunge totuși să comunice prin 2025-11-25 cu un
server vechi, fără ca nimic să eșueze. În acest laborator, testezi peerii vechi și noi, revii
la versiunea din noiembrie numai dacă ai permis acest lucru și înregistrezi o urmă a comunicației
care demonstrează ce versiune a fost folosită.

Imaginează-ți un apel telefonic pe care îl începi întrebând: „Vorbești noul
dialect?” Dacă ți se răspunde în el, continui. Dacă ți se spune: „Da, dar numai
aceste versiuni”, alegi una dintre ele și păstrezi noul dialect. Dacă interlocutorul este
confuz sau nu răspunde, treci la dialectul vechi, dar numai dacă ai
permisiunea. Iar dacă ți se spune: „Nu ai voie să apelezi acest număr”,
nu schimbi dialectul. Te duci să obții permisiunea.

## Obiective de învățare

- Compară, la nivelul comunicației, o conexiune 2025-11-25 cu una 2026-07-28.
- Testează cu `server/discover` și gestionează toate rezultatele definite de specificație.
- Fă ca un client care necesită 2026-07-28 să eșueze explicit, în loc să treacă la o versiune mai veche.
- Exclude erorile de permisiune din logica de revenire la versiunea veche.
- Raportează o funcționalitate neacceptată diferit de una care a eșuat.
- Identifică diferențele de migrare pentru Python, TypeScript, C#, Java și Rust și
  verifică-le pe fiecare în raport cu o transcriere comună a comunicației.

## Cerințe preliminare

Parcurge mai întâi [cereri fără stare și handle-uri explicite](../17-stateless-core/README.md)
. Acea lecție prezintă `server/discover`, `_meta`pentru fiecare cerere și transcrierea comună a
comunicației reutilizată în acest laborator.

| Limbaj | Mediu de execuție | Versiune SDK fixată | Instrucțiuni |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Soluția Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Soluția TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# soluția](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Soluția Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Soluția Java](solution/java/README.md) |

Laboratorul funcționează offline. Fiecare peer este un proces local și nu sunt necesare resurse cloud sau
date de autentificare. Python este traseul principal, iar peerii Python cu versiuni fixe
din [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) deservesc toate limbajele. Soluțiile TypeScript,
C#, Rust și Java folosesc aceiași peeri cu propriul SDK și
își înregistrează propriile urme. Java SDK 2.2.0 nu are revenire automată, așa că soluția Java
face din trecerea la versiunea veche o alegere explicită. Fiecare limbaj are și o
[fișă de migrare](#language-deltas). Go este doar o notă de referință.

## Ce s-a schimbat între versiuni

În [jurnalul de modificări pentru 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
se elimină `initialize` handshake-ul și sesiunile (SEP-2575, SEP-2567). Aceste
rânduri prezintă modificările vizibile în comunicație:

| | 2025-11-25 (înainte) | 2026-07-28 (după) |
| --- | --- | --- |
| Inițiere | `initialize`, apoi `notifications/initialized` | Testare opțională cu `server/discover` ca sondă |
| Unde se află versiunea | În handshake, o dată pe conexiune | În `_meta` la fiecare cerere |
| Identitatea serverului | `serverInfo` în rezultatul `initialize` respectiv | `io.modelcontextprotocol/serverInfo` în rezultat `_meta` |
| Stare | O sesiune pentru fiecare conexiune (`Mcp-Session-Id` pe HTTP) | Niciuna; fiecare cerere este independentă ([ciclul de viață](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Rezultate | Obiecte de rezultat simple | Conțin `resultType`, precum `"complete"` (SEP-2322); rezultatele de tip listă conțin și `ttlMs` și `cacheScope` (SEP-2549) |
| Versiuni incompatibile | Serverul alege o versiune în răspuns | `-32022` `UnsupportedProtocolVersionError` cu `data.supported` ([gestionarea versiunilor](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

În Python, modificarea serverului este mică. `MCPServer` înlocuiește `FastMCP`, iar
același proces acceptă în continuare handshake-ul unui client vechi. De aceea, un singur server,
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), a produs atât urmele de dinainte,
cât și pe cele de după, prezentate mai jos:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

În modificarea clientului se ascund trecerile la versiuni mai vechi. Straturile construite manual comunică în continuare prin
2025-11-25 pe SDK 2.3.0. `Client` testează implicit:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Fișa [Python](cards/python.md) prezintă integral situațiile de dinainte și de după, împreună cu
tabelul modurilor și urmele capturate.

## Citește comunicația: înainte, după și revenirea la versiunea veche

Aceasta este transcrierea adnotată a laboratorului. Este construită din cele trei
urme incluse în [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Fiecare linie `→` sau `←`
este un mesaj JSON-RPC compactat, cu `…` acolo unde au fost eliminate câmpuri.
`→` înseamnă de la client la server, iar `←` înseamnă de la server la client.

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

Fișierele cu urme conțin și înregistrări `event` precum `probe` și `negotiated`.
Acestea sunt note ale clientului, nu mesaje din comunicație. `prove_revision()` le ignoră
și stabilește generația doar pe baza mesajelor.

> [!TIP]
> Această transcriere este pentru lectură. Cea verificată automat este
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) din
> lecția de bază despre comunicarea fără stare. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> o redă către un server în orice limbaj, după cum se arată în
> [Verifică fiecare limbaj în raport cu o singură transcriere](#check-every-language-against-one-transcript).

## Decide când să revii la versiunea veche

Conform [regulilor de compatibilitate cu versiunile anterioare pentru stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
, un client care acceptă ambele generații **AR TREBUI** să testeze cu `server/discover`
înaintea oricărei alte cereri. Rezultatul determină generația:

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

Revenirea la versiunea veche **NU TREBUIE** să depindă de un anumit cod de eroare, deoarece serverele vechi
răspund la o cerere necunoscută de dinainte de`initialize` cu „erori definite de implementare
(de regulă (precum `-32601` sau `-32602`) ) ori nu răspund deloc”
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Rezultate stdio

| Rezultatul testării | Prevederea specificației | Implementarea din acest laborator: `negotiate()` | SDK 2.3.0: `mode="auto"` | Test |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Modern. Selectează o versiune din `supportedVersions`. | Modern | Modern | `test_discover_success_runs_modern` |
| (b) `-32022` cu o versiune comună | Modern. Folosește o versiune din listă; nu reveni la cea veche. | Reîncearcă o dată cu acea versiune | Reîncearcă o dată | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, fără versiune comună | Modern. Nu reveni la versiunea veche. | `NoMutualVersionError` | Produce o eroare dacă `supported` listează numai versiuni moderne; altfel revine la versiunea veche | `test_no_mutual_version_never_falls_back` |
| `-32020` sau `-32021` | Erorile moderne recunoscute identifică un server modern | `ModernPeerError` | Revine la versiunea veche | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, altă eroare sau un rezultat care nu este un `DiscoverResult` | Vechi. Revino la versiunea veche. | Revine la versiunea veche numai dacă este permis | Revine la versiunea veche | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Niciun răspuns în intervalul de așteptare | Vechi. Revino la versiunea veche. | Revine la versiunea veche numai dacă este permis; timpul de așteptare poate fi injectat | Revine la versiunea veche după 10 secunde | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Eroare de permisiune (`-32010`, un cod definit de implementare pe care îl folosește acest laborator) | Strict după text, „orice altă eroare”, deci vechi | `PermissionDeniedError`; nu revine niciodată la versiunea veche | Revine la versiunea veche | `test_permission_error_on_the_probe_never_falls_back` |

Coloana SDK provine din `negotiate_auto` din
`mcp/client/_probe.py` (L52-114). SDK-ul reîncearcă dacă există o versiune comună în `-32022` (L72-77)
și trimite `initialize` pentru orice altă eroare JSON-RPC (L80-81). Timpul de așteptare
pentru testarea sa este `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Rândul despre permisiuni este singura abatere deliberată a laboratorului de la litera
specificației.
[Pagina despre gestionarea versiunilor](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
spune că orice altceva decât o eroare modernă recunoscută „identifică un server
vechi”. Laboratorul tratează o eroare de permisiune ca nefiind o dovadă în niciun sens și
se oprește. Un client poate face întotdeauna acest lucru: un client exclusiv modern eșuează aici
oricum, iar un `initialize` trimis fără permisiune nu rezolvă
problema permisiunii.

### Rezultate Streamable HTTP

Pe HTTP, un client compatibil cu ambele generații **POATE** încerca mai întâi o cerere modernă. La
`400 Bad Request`, **AR TREBUI** să examineze corpul: o eroare modernă recunoscută
înseamnă reîncercarea sau corectarea cererii, iar un corp gol sau nerecunoscut înseamnă
revenirea la versiunea veche
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Răspuns | Acest laborator | Test |
| --- | --- | --- |
| 400 cu un corp gol | Posibil server vechi. Revine la versiunea veche numai dacă este permis. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 sau 403 | `PermissionDeniedError`, chiar și când versiunea veche este permisă | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx sau expirarea timpului de așteptare | `PeerUnavailableError`. O întrerupere nu dovedește generația. | Acoperit de codul politicii; fără peer cu versiune fixă |

Regula HTTP se referă la corpurile `400` . Un răspuns `401` sau `403` provine din
[autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
nu din gestionarea versiunilor, așa că laboratorul nu îl interpretează niciodată ca indiciu al generației. Politica de testare a SDK-ului TypeScript
ia aceeași decizie. În SDK 2.3.0, `mode="auto"` nu procedează astfel: prin HTTP,
un 401 simplu devine o eroare JSON-RPC, iar clientul trece la versiunea veche.
`test_sdk_auto_mode_downgrades_on_a_bare_401` înregistrează acest comportament pentru ca tu
să înțelegi de ce laboratorul îl încapsulează.

> [!IMPORTANT]
> O trecere la versiunea veche cauzată de lipsa unui token ascunde problema reală. Clientul
> se conectează la 2025-11-25, apoi eșuează mai târziu sau funcționează cu mai puține funcționalități, iar
> nimeni nu verifică datele de autentificare. Semnalează erorile de permisiune înainte de a lua în considerare
> generația.

## Fă ca o trecere silențioasă la versiunea veche să eșueze

Matricea de compatibilitate a specificației spune că un client exclusiv modern conectat la un server
vechi eșuează, iar clientul **AR TREBUI** să testeze mai întâi, astfel încât să eșueze
în mod determinist și „să afișeze utilizatorului o eroare pe baza căreia poate acționa”
([gestionarea versiunilor](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Laboratorul impune acest lucru în două locuri:

1. **La conectare.** `negotiate(allow_legacy=False)` produce o eroare
   `DowngradeRefusedError` când testarea indică un server vechi.
2. **Din urmă.** `require_modern(records)` produce o eroare `SilentDowngradeError`
   dacă urma nu arată un `server/discover` reușit și că fiecare cerere
   ulterioară a inclus `2026-07-28` în `_meta`. Folosește-l ca verificare în CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` le acoperă pe ambele.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` arată
de ce este importantă a doua verificare: `Client(mode="2026-07-28")` nu trimite nicio testare, așa că
peerul vechi execută `tools/call` înainte ca SDK-ul să respingă răspunsul. Urma
arată că apelul a fost executat, iar `require_modern` îl semnalează.

## Neacceptat nu înseamnă eșuat

Când un peer nu anunță o capabilitate sau nu listează un instrument, laboratorul
raportează `unsupported` și nu trimite nimic. Un `failed` rezultat eșuat înseamnă că solicitarea
a fost trimisă și ceva nu a funcționat: o eroare JSON-RPC, `isError`sau un rezultat care
încalcă `outputSchema`contractul instrumentului
indică faptul că trebuie să alegi o altă cale. Eșecul înseamnă că trebuie să investighezi.

Specificația pentru [instrumente](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
spune că serverele **MUST** returneze rezultate structurate conforme cu
schema de ieșire, iar clienții **SHOULD** să le valideze. SDK 2.3.0 validează în
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) și generează eroarea „Invalid structured content returned by tool” (L1154). Laboratorul
raportează acest lucru ca `failed`UNSUPPORTED

| Caz | Rezultat | Test |
| --- | --- | --- |
| `structuredContent` corespunde `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` încalcă `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Peer legacy fără capabilitatea resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Diferențe între limbaje

Fiecare SDK păstrează undeva 2025-11-25 ca valoare implicită, așa că simpla actualizare poate
să te lase la vechea revizie. Acest tabel arată ce trebuie schimbat. Fiecare fișă conține
detaliile și liniile-sursă.

| Limbaj | Înainte (stilul 2025-11-25) | După (2026-07-28) | Capcană la retrogradare | Sursă | Fișă |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` cu `mode="auto"` sau `mode="2026-07-28"` | Prin HTTP, `mode="auto"` revine la versiunea anterioară la un 401 simplu; fixarea versiunii nu trimite nicio sondă | [Migrarea la v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server și core 2.4.0 plus `@modelcontextprotocol/node` 2.1.2; `serveStdio()` sau `createMcpHandler()` cu `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | O valoare implicită `connect()` rămâne handshake-ul din 2025 | [Suport pentru 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP cu stare; `ProtocolVersion` rămas la o revizie anterioară | `ProtocolVersion = "2026-07-28"` pentru opțiunile serverului și clientului; `WithHttpTransport(o => o.Stateless = true)` | Un client fără versiune fixată revine la versiunea anterioară după o așteptare de 5 secunde `DiscoverProbeTimeout`, pe care o pornire la rece o poate rata | [versiunea v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` și `.client`, inclusiv serverul legacy fără stare | `io.modelcontextprotocol.modern.server.McpServer` și `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Serverul legacy fără stare nu este 2026-07-28; Spring AI rămâne la versiunea legacy fără această setare | [versiunea v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` cu `ClientLifecycleMode::Discover` sau `Auto`; `with_legacy_session_mode(false)` | `serve()` rulează în continuare `initialize` | [versiunea rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go și Ruby nu fac parte din traseul acestui curs. Notele de referință pentru
[Go și Ruby](cards/reference-go-ruby.md) acoperă
`StreamableHTTPOptions.Stateless` pentru Go 1.9.0 și magistrala de abonamente din Ruby 1.13.0.

> [!NOTE]
> Rândurile cu diferențe provin din notele de lansare și din codul-sursă al fiecărui SDK. Transcriptul
> comun de mai jos a fost rulat în fiecare limbaj la 2026-12-04. Fiecare fișă
> specifică ce alte fragmente a rulat autorul ei.

### Verifică fiecare limbaj folosind același transcript

Serverul core fără stare al fiecărui limbaj redă aceeași secvență de nouă pași
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) cu
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Rulează fiecare din
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Limbaj | Dosar | Compilare | Test transcript | Rulează aici |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Da: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` apoi `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Da, cu o soluție temporară pentru stdio (vezi mai jos) |
| C# | `dotnet` | `dotnet restore` apoi `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Da: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Da: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Da: `Ran 1 test`, `OK` |

Comenzile folosesc căi Windows. Pe macOS sau Linux, folosește bare oblice.
CI-ul de exemplu rulează același transcript pentru toate cele cinci limbaje.

Transcriptul a identificat o abatere a SDK-ului. TypeScript SDK 2.4.0 `serveStdio`
nu mai verifică versiunea protocolului după prima solicitare modernă, astfel încât o versiune
nesuportată a ajuns la server în loc să returneze `-32022`UNSUPPORTED
Soluția TypeScript adaugă o verificare etichetată pentru fiecare solicitare. Fișa
[TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
o explică.

Matricea de [capabilități](capability-matrix.md) listează pentru fiecare funcționalitate și
limbaj testul care o validează, cazurile care sunt așteptate să nu fie
suportate și motivul pentru care o celulă este UNVERIFIED.

Observația opțională [la distanță, datată](remote-observations/README.md) arată
de ce contează această distincție: pe 5 decembrie, Microsoft Learn a refuzat
descoperirea modernă, în timp ce o conexiune legacy selectată separat a negociat 2025-06-18.
Capturile nu modifică obiectivul cursului pentru iulie. Laboratorul obișnuit rămâne offline.

## Nivelurile și instrumentele răspund la întrebări diferite

- **Nivelurile SDK-urilor.** În [lista SDK-urilor](https://modelcontextprotocol.io/docs/sdk),
  Rust și Ruby sunt de nivelul 1, iar Java este de nivelul 2. Un nivel nu garantează
  suport pentru extensii: pagina despre [nivelurile SDK-urilor](https://modelcontextprotocol.io/community/sdk-tiers)
  spune că extensiile precum Tasks „nu sunt obligatorii pentru niciun nivel”.
- **Trei verificări, trei întrebări.** Restaurarea unui pachet răspunde la întrebarea „Se rezolvă versiunile fixate?” Un
  răspuns reușit al [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  răspunde la întrebarea „A răspuns acest server acestui client?” Un
  [scenariu de conformitate în amonte](https://github.com/modelcontextprotocol/conformance)
  care trece răspunde la întrebarea „Se comportă serverul așa cum se așteaptă scenariul respectiv?”
  Conformance v0.1.16 a fost publicat la 2026-03-27, înainte de revizia
  2026-07-28, așadar verifică dacă un scenariu acoperă revizia pe care o vizezi. Niciuna
  dintre cele trei verificări nu îți spune ce revizie a folosit o anumită conexiune. Urmărirea
  o face.

## Rulează laboratorul

Din [`solution/python`](solution/python/README.md), instalează SDK-ul cu versiunea fixată
și încearcă mai întâi un peer modern, apoi unul legacy:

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

A doua comandă se încheie intenționat cu codul 1. Soluția
[Python](solution/python/README.md) enumeră ceilalți peer-i: unul care nu răspunde, unul cu date invalide și unul care refuză accesul cu o eroare de permisiune.
Verifică

## Verifică

Din `solution/python`, rulează:

```powershell
python -W error -m unittest -v test_migration
```

Așteaptă-te la `Ran 25 tests` și `OK`. Suita nu are nevoie de rețea, iar testele
care așteaptă un peer care nu răspunde trec după o expirare de 0,5 secunde, în loc să doarmă. De asemenea,
verifică și că:

- Urmele salvate pentru înainte, după și revenirea intenționată demonstrează 2025-11-25,
  2026-07-28 și o revenire intenționată, iar o captură nouă se potrivește cu ele
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 respinge o `x-mcp-header` adnotare de `float` parametru atunci când
  înregistrezi instrumentul (`test_x_mcp_header_is_validated_at_registration`).
  Specificația pentru [instrumente](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  permite adnotarea doar pentru parametrii întregi, șir și boolean.

README-ul soluției [Python](solution/python/README.md#verify) asociază toate cele 25 de
teste cu ceea ce demonstrează.

## Proveniența surselor

- Specificația 2026-07-28:
  [compatibilitate retroactivă pentru stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [compatibilitate retroactivă pentru Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [versionare](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [ciclu de viață](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [instrumente](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  și [jurnalul modificărilor](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, și
  `src/mcp/server/mcpserver/tools/base.py`. Notele de lansare
  [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  descriu validarea la `x-mcp-header` înregistrare (#3620).
- Sursele TypeScript, C#, Java, Rust, Go și Ruby sunt enumerate în fiecare
  [fișă](#language-deltas).
- Peer-ii înghețați din `solution/python` folosesc doar biblioteca standard pentru
  octeții lor de protocol, astfel încât actualizarea SDK-ului nu poate schimba ce trimit.

Revino la [traseul de învățare al modulului](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->