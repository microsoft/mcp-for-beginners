# Migrarea unui peer din noiembrie cu# SDK-ul

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulează aceiași peers MCP vechi și noi, înghețați, ca în
[soluția Python](../python/README.md) cu SDK-ul oficial pentru# C,
`ModelContextProtocol` 2.4.1 și dovedește, pe baza traficului, ce revizie a rulat. Citește mai întâi
prezentarea [lecției](../../README.md) și [fișa# pentru C](../../cards/csharp.md)
.

Autotestul răspunde la aceleași întrebări pentru C# la care răspund testele Python
pentru Python:

- Ajunge clientul la 2026-07-28 fără o `initialize` negociere inițială?
- Revine la 2025-11-25 numai dacă îi permiți?
- Eșuează clar o retrogradare silențioasă?
- Sunt păstrate distincte stările „unsupported” și „failed”?

## Cerințe preliminare

- **.NET SDK 10.0.404.** Proiectul țintește `net10.0`.
- **Python 3.10 sau o versiune ulterioară** în mediul `PATH` tău `python`. CI folosește 3.13.17. Peers folosesc doar biblioteca standard Python, deci nu trebuie instalat nimic
  cu pip. Pentru a folosi alt interpretor, setează variabila
  de mediu `PYTHON` ,
  de exemplu `$env:PYTHON = "py"`.

Singurul pachet NuGet este `ModelContextProtocol` . După instalare `dotnet restore`,
autotestul nu are nevoie de rețea: fiecare peer rulează pe mașina ta, iar peerul HTTP
ascultă pe `127.0.0.1`.

## Ce se află în acest folder

| Fișier | Rol |
| --- | --- |
| `MigrationLab.csproj` | Aplicație de consolă. Tratează avertismentele ca erori. |
| `Program.cs` | Punctul de intrare. Rulează autotestul. `--trace-dir <folder>` scrie, de asemenea, o urmă JSON Lines pentru fiecare scenariu. |
| `SelfTest.cs` | Cele șapte verificări. Afișează `PASS` sau `FAIL` pentru fiecare și iese cu codul 1 dacă eșuează vreo verificare. |
| `LabPolicy.cs` | Regulile laboratorului, pe lângă SDK: `ProveRevision`, `RequireModern` verificarea urmei `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`și un `outputSchema` verificator simplu. |
| `Wire.cs` | Înregistratoarele și lansatoarele peerilor. |

Peerii nu sunt copiați. Autotestul pornește peerii înghețați în
[`../python`](../python/README.md) folosind `python`, astfel încât fiecare limbaj comunică prin
aceiași octeți:

| Peer | Folosit ca |
| --- | --- |
| `auth_error_peer.py` | Peerul modern: un server strict 2026-07-28. Cu `WEATHER_TOKEN=let-me-in`, `get_forecast` funcționează. Fără acesta, apelul eșuează cu `-32010`. `--guard-discover` refuză și sonda. |
| `legacy_peer.py` | Un server înghețat din 2025-11-25. `--discover-error` alege modul în care răspunde `server/discover`. |
| `broken_peer.py` | Un peer inactiv care nu răspunde niciodată (`--mode silent`) sau scrie date non-JSON (`--mode garbage`). |
| `http_peer.py` | Un server Streamable HTTP înghețat din 2025-11-25, care răspunde `server/discover` cu 400, 401 sau 403. |

## Rulează

Din rădăcina depozitului:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Rezultatul așteptat. Prima linie afișează calea completă de pe mașina ta, iar valorile
variază:

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

Rularea durează aproximativ 10 secunde, în principal din cauza pornirii proceselor Python. Fiecare așteptare
are o limită: peerii silențioși primesc o expirare a sondei de 0,5 secunde, peerii inactivi eșuează
în cel mult 6 secunde, iar fiecare scenariu are un termen-limită de 30 de secunde.

Pentru a păstra urmele traficului, transmite un folder:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Fiecare fișier conține câte un obiect JSON pentru fiecare mesaj, cu `seq`, `dir`
(`client->server` sau `server->client`), starea HTTP pentru scenariile HTTP,
și JSON-RPC `message`. Urmele C# nu sunt incluse în depozit, deoarece fiecare rulare
verifică aceleași lucruri. Șterge folderul când ai terminat.

## Cum este înregistrat traficul

SDK-ul nu înregistrează traficul pentru tine, așa că laboratorul îl înregistrează sub client:

- **stdio.** `RecordingClientTransport` încapsulează `StdioClientTransport`. Acesta
  înregistrează fiecare `JsonRpcMessage` mesaj trimis de client și fiecare mesaj pe care SDK-ul îl
  primește.
- **HTTP.** `RecordingHandler`, un `DelegatingHandler` în `HttpClient` care
  `HttpClientTransport` este folosit, înregistrează fiecare corp de cerere și starea
  și corpul răspunsului.

`ProveRevision` apoi determină epoca doar pe baza acestor mesaje. Un
`initialize` reușit `server/discover`, urmat doar de cereri
care conțin `io.modelcontextprotocol/protocolVersion` în `_meta`,
dovedește că este modern. Orice altceva nu este dovedit.

Urma modernă, prescurtată. Nu este trimis niciun `initialize` , iar fiecare cerere
conține versiunea:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Urma de revenire la versiunea anterioară, către `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Ce dovedește fiecare verificare

Regulile în **aldin** citează specificația. Rândurile marcate cu *practică* reprezintă alegeri inginerești ale
laboratorului, nu cerințe ale specificației.

| Verificare | Ce dovedește | Regulă |
| --- | --- | --- |
| 1. Peer modern, fără `initialize` | Cu `ProtocolVersion` lăsat `null`, clientul negociază 2026-07-28 cu `auth_error_peer.py`. Traficul este exact `server/discover`, `tools/list`, `tools/call`. Fiecare cerere include versiunea în `_meta`. `structuredContent` corespunde cu `outputSchema`, iar `RequireModern` reușește. | Un client care acceptă ambele epoci **AR TREBUI SĂ** sondeze cu `server/discover` înaintea oricărei alte cereri ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Peerul vechi permite revenirea la versiunea anterioară | `-32601`, `-32602`, iar `-32000` în răspunsul la sondă duc fiecare la `initialize`. `NegotiatedProtocolVersion` funcționează în continuare, `2025-11-25`, `get_forecast` indică versiunea veche și `ProveRevision` aruncă `RequireModern` . Un rezultat de descoperire gol aruncă `SilentDowngradeException`și nu trimite niciun `{}` și nu trimite niciun `JsonException` mesaj `initialize`. | Revenirea la versiunea anterioară **NU TREBUIE SĂ** depindă de un anumit cod de eroare ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Clientul fixat refuză retrogradarea | Cu `ProtocolVersion = "2026-07-28"`, clientul aruncă `McpException` („nu acceptă versiunea de protocol solicitată «2026-07-28»”) după sondă și înainte de `initialize`. Traficul conține doar `server/discover`, iar dovada rămâne neconcludentă. | Un client compatibil doar cu versiunea modernă **AR TREBUI SĂ** sondeze mai întâi, astfel încât să eșueze în mod determinist și să „afișeze utilizatorului o eroare utilă” ([versionare](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. Peerii silențioși și inactivi au limite de timp | Un peer care ignoră sonda primește `notifications/cancelled` după `DiscoverProbeTimeout`expirarea de 0,5 secunde, apoi `initialize`, iar negocierea se încheie cu 2025-11-25. Dacă este fixat, același peer eșuează cu `McpException`. Un peer inactiv, care nu răspunde sau scrie date ilizibile, eșuează cu `TimeoutException` în cel mult 6 secunde, iar urma sa rămâne neconcludentă. | Serverele vechi răspund cu „erori definite de implementare, (de obicei `-32601` sau `-32602`) sau nu răspund deloc” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Limita de 6 secunde este *o practică*. |
| 5. Autentificarea nu selectează o epocă | Prin HTTP, răspunsurile 401 și 403 la sondă aruncă `HttpRequestException`, iar este trimis doar `server/discover` . Un răspuns 400 gol permite revenirea la 2025-11-25, iar un client fixat îl refuză. Prin stdio, SDK-ul răspunde la o `-32010` sondă trimițând `initialize`. `LabPolicy.ConnectAsync` blochează mesajul `initialize` înainte să ajungă la trafic și permite totuși unui `-32601` peer să revină la versiunea anterioară. | Un client compatibil cu ambele epoci **POATE** încerca mai întâi o cerere modernă și, la `400 Bad Request` aceasta, **AR TREBUI SĂ** inspecteze corpul ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). Codurile 401 și 403 țin de [autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nu de versionare. Refuzul de a reveni la versiunea anterioară după `-32010` este *o practică*: abaterea deliberată a laboratorului de la litera specificației. |
| 6. „Unsupported” nu înseamnă „failed” | În cazul peerului vechi, `resources` este nesuportat deoarece `ServerCapabilities.Resources` este `null`, iar niciun `resources/list` nu este trimis. `get_alerts` este nesuportat deoarece `tools/list` nu îl include, iar niciun `tools/call` nu este trimis. Un `get_forecast` apel fără token eșuează cu `-32010`, iar clientul rămâne pe 2026-07-28, fără `initialize`. | *o practică.* Nesuportat înseamnă să alegi o altă cale. Eșuat înseamnă că trebuie investigat. |
| 7. Caz negativ pentru schema rezultatului | Cu `--bad-output`, ambii peers returnează `"temperature_c": "warm"` și niciun `conditions`. `CallToolAsync` returnează acel rezultat fără eroare în ambele epoci. `TryToolAsync` îl verifică în raport cu `outputSchema` și raportează `failed`. | Serverele **TREBUIE SĂ** returneze rezultate structurate care respectă schema de ieșire, iar clienții **AR TREBUI SĂ** le valideze ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Fiecare verificare eșuează din motivul corect. Când verificarea permisiunilor din
`RefusePermissionDowngrade` și verificarea schemei au fost dezactivate, verificările 5 și 7
au eșuat, iar rularea s-a încheiat cu codul 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Ce face SDK-ul 2.4.1

Aceste comportamente reies din rulările de mai sus și din
[`McpClientImpl.cs` din versiunea v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
Autotestul verifică fiecare comportament, astfel încât o schimbare a SDK-ului care le modifică face ca
rularea să eșueze.

- **Orice eroare JSON-RPC la sondă permite revenirea la versiunea anterioară,** cu excepția `-32020`, `-32021`,
  și `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Aceasta include `-32010`. SDK-ul nu tratează o eroare de permisiune în mod special,
  motiv pentru care laboratorul încapsulează `ConnectAsync`.
- **Erorile HTTP 400 și 404 permit revenirea la versiunea anterioară. Celelalte stări nu**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Un răspuns 401 sau 403 este afișat ca `HttpRequestException`, așadar, prin HTTP, SDK-ul
  refuză deja să interpreteze o eroare de permisiune ca pe o epocă.
- **Expirarea sondei permite revenirea la versiunea anterioară**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Clientul trimite și `notifications/cancelled` pentru sondă.
- **Un client fixat sondează totuși,** apoi aruncă o eroare `McpException` înainte de
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Mesajul spune că serverul „pare să necesite negocierea inițială”,
  chiar și când sonda a fost refuzată cu `-32010`. Consultă urma pentru a găsi
  cauza reală.
- **Un rezultat de descoperire gol nu este un semnal pentru revenirea la versiunea anterioară.** `{}` aruncă o eroare
  `JsonException` deoarece lipsesc elementele `DiscoverResult` obligatorii. Tabelul stdio din
  lecție tratează „un rezultat care nu este un `DiscoverResult`” drept
  versiune veche, iar laboratorul Python permite revenirea la versiunea anterioară. Clientul C# eșuează clar.
- **Clientul nu validează `structuredContent`.** `CallToolAsync`
  returnează conținut care încalcă `outputSchema` fără eroare. Validați-l
  singur, așa cum `TryToolAsync` face.
- **Cititorul stdio elimină liniile care nu sunt JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Un peer care scrie date fără sens arată la fel ca unul care nu trimite nimic, iar recorderul
  nu poate vedea acele linii, deoarece se află deasupra parserului.

`SchemaCheck` în `LabPolicy.cs` acoperă doar cuvintele-cheie folosite de schemele laboratorului:
`type`, `enum`, `required`, `properties`, `items`, și schema `false` În
producție, folosiți un validator complet JSON Schema 2020-12.

## NEVERIFICAT

Aceste cazuri nu sunt testate, așa că acest README nu face nicio afirmație despre ele, în afară de
ce spune codul sursă al SDK-ului:

- **`-32022` cu o versiune comună sau fără o versiune comună.** peer-urile fixe
  acceptă doar o versiune modernă, așa că nu pot declanșa calea de
  reîncercare a SDK-ului
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` și `-32021` pe sonda.** Niciun peer fix nu le trimite. Codul
  sursă le aruncă din nou pe ambele, fără o soluție de rezervă
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **Erorile HTTP 404, 405, 5xx, redirecționările și expirările HTTP.** `http_peer.py` doar
  răspunde cu 400, 401 și 403.
- **Linux și macOS.** Autotestul a trecut doar pe Windows. CI îl rulează pe
  `ubuntu-24.04`, situație care nu a fost încă observată în acest proiect.
- **Pornirile la rece.** Peer-urile care răspund primesc un timeout de 10 secunde
  `DiscoverProbeTimeout`, așa cum sugerează [fișa# C](../../cards/csharp.md) .
  Autotestul nu a fost măsurat pe un agent de compilare încărcat.
- **OAuth și `subscriptions/listen`.** Laboratorul nu le acoperă pe niciuna.

Reveniți la [prezentarea generală a lecției](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->