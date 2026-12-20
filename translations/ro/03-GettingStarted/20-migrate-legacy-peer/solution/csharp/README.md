# Migrarea unui peer din noiembrie cu C# SDK

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rulați aceiași peer-i MCP vechi și noi, înghețați, ca în
[soluția Python](../python/README.md) cu oficialul C# SDK,
`ModelContextProtocol` 2.4.1 și demonstrați pe baza traficului ce revizie a rulat. Citiți
prezentarea [lecției](../../README.md) și [fișa# C](../../cards/csharp.md)
mai întâi.

Autotestul răspunde la aceleași întrebări pentru C# la care răspund testele
pentru Python:

- Ajunge clientul la 2026-07-28 fără `initialize` handshake?
- Revine la 2025-11-25 numai când îi permiteți?
- Eșuează explicit o retrogradare silențioasă?
- Sunt diferențiate cazurile „unsupported” și „failed”?

## Cerințe preliminare

- **.NET SDK 10.0.404.** Proiectul vizează `net10.0`.
- **Python 3.10 sau o versiune ulterioară** pe `PATH` precum `python`. CI folosește versiunea 3.13.17. Peer-ii
  folosesc doar biblioteca standard Python, deci nu este nevoie să instalați nimic
  cu pip. Pentru a folosi un alt interpretor, setați variabila de mediu `PYTHON` ,
  de exemplu `$env:PYTHON = "py"`.

Singurul pachet NuGet este `ModelContextProtocol` 2.4.1. După instalare, `dotnet restore`,
autotestul nu are nevoie de rețea: fiecare peer rulează pe calculatorul dvs., iar peer-ul HTTP
ascultă pe `127.0.0.1`.

## Ce se află în acest dosar

| Fișier | Rol |
| --- | --- |
| `MigrationLab.csproj` | Aplicație consolă. Tratează avertismentele ca erori. |
| `Program.cs` | Punct de intrare. Rulează autotestul. `--trace-dir <folder>` scrie și o urmă JSON Lines pentru fiecare scenariu. |
| `SelfTest.cs` | Cele șapte verificări. Afișează `PASS` sau `FAIL` pentru fiecare dintre ele și se încheie cu codul 1 dacă eșuează vreo verificare. |
| `LabPolicy.cs` | Regulile laboratorului aplicate peste SDK: `ProveRevision`, protecția urmei, `RequireModern` și `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`, precum și un mic `outputSchema` verificator. |
| `Wire.cs` | Înregistratoarele și lansatoarele peer-ilor. |

Peer-ii nu sunt copiați. Autotestul pornește peer-ii înghețați din
[`../python`](../python/README.md) cu `python`, astfel încât fiecare limbaj comunică folosind
aceiași octeți:

| Peer | Utilizat ca |
| --- | --- |
| `auth_error_peer.py` | Peer-ul modern: un server strict pentru 2026-07-28. Cu `WEATHER_TOKEN=let-me-in`, `get_forecast` funcționează. Fără acesta, apelul eșuează cu `-32010`. `--guard-discover` refuză și el testul. |
| `legacy_peer.py` | Un server înghețat pentru 2025-11-25. `--discover-error` stabilește cum răspunde `server/discover`. |
| `broken_peer.py` | Un peer mort, care nu răspunde niciodată (`--mode silent`) sau scrie date care nu sunt JSON (`--mode garbage`). |
| `http_peer.py` | Un server Streamable HTTP înghețat pentru 2025-11-25, care răspunde `server/discover` cu 400, 401 sau 403. |

## Rulare

Din rădăcina depozitului:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Rezultatul așteptat. Prima linie afișează calea completă de pe calculatorul dvs., iar valorile
de timp variază:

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
are o limită: testarea peer-ilor silențioși expiră după 0,5 secunde, peer-ii morți eșuează
în cel mult 6 secunde, iar fiecare scenariu are un termen-limită de 30 de secunde.

Pentru a păstra urmele traficului, transmiteți un dosar:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Fiecare fișier conține câte un obiect JSON pentru fiecare mesaj, cu `seq`, `dir`
(`client->server` sau `server->client`), codul de stare HTTP pentru scenariile HTTP,
și JSON-RPC `message`. Urmele C# nu sunt incluse în depozit, deoarece fiecare rulare
verifică aceleași lucruri. Ștergeți dosarul când ați terminat.

## Cum se înregistrează traficul

SDK-ul nu înregistrează traficul pentru dvs., așa că laboratorul îl înregistrează sub client:

- **stdio.** `RecordingClientTransport` încapsulează `StdioClientTransport`. Acesta
  înregistrează fiecare `JsonRpcMessage` mesaj trimis de client și fiecare mesaj pe care SDK-ul îl
  citește.
- **HTTP.** `RecordingHandler`, un `DelegatingHandler` pe `HttpClient` care îl
  `HttpClientTransport` folosește, înregistrează corpul fiecărei cereri și
  codul de stare și corpul răspunsului.

`ProveRevision` apoi stabilește epoca doar pe baza acestor mesaje. O
`initialize` reușită `server/discover`, urmată numai de
cereri care conțin `io.modelcontextprotocol/protocolVersion` în `_meta`,
demonstrează utilizarea versiunii moderne. Orice altceva rămâne nedovedit.

Urma modernă, prescurtată. Nu se `initialize` trimite, iar fiecare cerere
conține versiunea:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Urma de rezervă către `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Ce demonstrează fiecare verificare

Regulile **cu caractere aldine** citează specificația. Rândurile marcate cu *practică* reprezintă alegeri de inginerie ale acestui
laborator, nu cerințe ale specificației.

| Verificare | Ce demonstrează | Regulă |
| --- | --- | --- |
| 1. Peer modern, fără `initialize` | Cu `ProtocolVersion` lăsat `null`, clientul negociază 2026-07-28 cu `auth_error_peer.py`. Traficul este exact `server/discover`, `tools/list`, `tools/call`. Fiecare cerere conține versiunea în `_meta`. `structuredContent` corespunde cu `outputSchema`, iar `RequireModern` reușește. | Un client care acceptă ambele epoci **AR TREBUI SĂ** testeze cu `server/discover` înaintea oricărei alte cereri ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Peer-ul vechi permite revenirea | `-32601`, `-32602`, iar `-32000` la testare duc fiecare la `initialize`. `NegotiatedProtocolVersion` continuă să funcționeze, `2025-11-25`, `get_forecast` indică utilizarea versiunii vechi și `ProveRevision` aruncă `RequireModern` . Un rezultat de descoperire gol aruncă `SilentDowngradeException`și nu trimite niciun `{}` rezultat de descoperire aruncă `JsonException` și nu trimite niciun `initialize`. | Mecanismul de revenire **NU TREBUIE** să depindă de un anumit cod de eroare ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Clientul fixat refuză retrogradarea | Cu `ProtocolVersion = "2026-07-28"`, clientul aruncă `McpException` („nu acceptă versiunea de protocol solicitată «2026-07-28»”) după testare și înainte de `initialize`. Traficul conține doar `server/discover`, iar dovada rămâne neconcludentă. | Un client care acceptă doar versiunea modernă **AR TREBUI SĂ** testeze mai întâi, astfel încât să eșueze în mod determinist și să „afișeze utilizatorului o eroare care permite luarea unor măsuri” ([pentru gestionarea versiunilor](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. Peer-ii silențioși și morți au limite de timp | Un peer care ignoră testul primește `notifications/cancelled` după testarea de 0,5 secunde `DiscoverProbeTimeout`, apoi `initialize`, după care revine la 2025-11-25. Dacă este fixat, același peer eșuează cu `McpException`. Un peer mort, care nu răspunde sau scrie date invalide, eșuează cu `TimeoutException` în cel mult 6 secunde, iar urma sa rămâne neconcludentă. | Serverele vechi răspund cu „erori definite de implementare, (de obicei `-32601` sau `-32602`) sau nu răspund deloc” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Limita de 6 secunde este o *practică*. |
| 5. Autentificarea nu selectează o epocă | În HTTP, codurile 401 și 403 la testare aruncă `HttpRequestException`, iar se trimite doar `server/discover` . Un răspuns 400 gol revine la 2025-11-25, iar un client fixat îl refuză. Prin stdio, SDK-ul răspunde la un `-32010` test trimițând `initialize`. `LabPolicy.ConnectAsync` blochează acel mesaj `initialize` înainte să ajungă la trafic, dar permite totuși unui `-32601` peer să revină la versiunea veche. | Un client compatibil cu ambele epoci **POATE** încerca mai întâi o cerere modernă și, în cazul `400 Bad Request` acestuia, **AR TREBUI SĂ** inspecteze corpul ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). Codurile 401 și 403 țin de [autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nu de gestionarea versiunilor. Refuzul revenirii după `-32010` este o *practică*: prin care laboratorul se abate în mod deliberat de la formularea literală a specificației. |
| 6. „Unsupported” nu înseamnă „failed” | În cazul peer-ului vechi, `resources` este nesuportat deoarece `ServerCapabilities.Resources` este `null`, iar niciun `resources/list` nu este trimis. `get_alerts` este nesuportat deoarece `tools/list` nu îl include, iar niciun `tools/call` nu este trimis. Un `get_forecast` apel fără token eșuează cu `-32010`, iar clientul rămâne la 2026-07-28 fără să trimită `initialize`. | *Practica.* Nesuportat înseamnă să alegi o altă cale. Eșuat înseamnă să investighezi. |
| 7. Caz negativ pentru schema de ieșire | Cu `--bad-output`, ambii peer-i returnează `"temperature_c": "warm"` și niciun `conditions`. `CallToolAsync` nu returnează acel rezultat ca eroare, în niciuna dintre epoci. `TryToolAsync` îl verifică în raport cu `outputSchema` și raportează `failed`. | Serverele **TREBUIE SĂ** returneze rezultate structurate care respectă schema de ieșire, iar clienții **AR TREBUI SĂ** le valideze ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Fiecare verificare eșuează din motivul corect. Când au fost dezactivate verificarea permisiunilor din
`RefusePermissionDowngrade` și verificarea schemei, verificările 5 și 7
au eșuat, iar rularea s-a încheiat cu codul 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Comportamentul SDK-ului 2.4.1

Aceste comportamente reies din rulările de mai sus și din
[`McpClientImpl.cs` din versiunea v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
Autotestul le verifică pe fiecare, astfel încât o modificare a SDK-ului care le schimbă va face să eșueze
rularea.

- **Orice eroare JSON-RPC la testare declanșează revenirea,** cu excepția `-32020`, `-32021`,
  și `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Asta include `-32010`. SDK-ul nu tratează separat o eroare de permisiune,
  motiv pentru care laboratorul încapsulează `ConnectAsync`.
- **Codurile HTTP 400 și 404 declanșează revenirea. Celelalte coduri de stare nu o fac**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Un răspuns 401 sau 403 este afișat ca `HttpRequestException`, așadar, prin HTTP, SDK-ul
  refuză deja să interpreteze o eroare de permisiune drept o epocă.
- **Expirarea timpului de testare declanșează revenirea**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Clientul trimite și `notifications/cancelled` pentru testare.
- **Un client fixat testează în continuare,** apoi aruncă `McpException` înainte de
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Mesajul spune că serverul „pare să necesite handshake-ul initialize”,
  chiar și atunci când testarea a fost refuzată cu `-32010`. Consultați urma pentru a găsi
  cauza reală.
- **Un rezultat de descoperire gol nu declanșează revenirea.** `{}` aruncă
  `JsonException` deoarece lipsesc membrii `DiscoverResult` obligatorii. Tabelul stdio din
  lecție consideră „un rezultat care nu este un `DiscoverResult`” drept
  versiune veche, iar laboratorul Python revine la ea. Clientul C# eșuează explicit.
- **Clientul nu validează `structuredContent`.** `CallToolAsync`
  returnează conținut care nu respectă `outputSchema` fără să semnaleze o eroare. Validați-l
  dumneavoastră, așa cum `TryToolAsync` face.
- **Cititorul stdio elimină liniile care nu sunt JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Un nod care scrie date fără sens pare la fel ca unul care tace, iar recorderul
  nu poate vedea acele linii, deoarece se află deasupra parserului.

`SchemaCheck` în `LabPolicy.cs` acoperă doar cuvintele-cheie folosite de schemele laboratorului:
`type`, `enum`, `required`, `properties`, `items`, precum și schema `false` schemei.
În producție, utilizați un validator complet JSON Schema 2020-12.

## NEVERIFICAT

Aceste cazuri nu sunt testate, așa că acest README nu face nicio afirmație despre ele, în afară de
ceea ce spune codul sursă al SDK-ului:

- **`-32022` cu o versiune comună sau fără o versiune comună.** Nodurile predefinite
  acceptă doar o versiune modernă, așa că nu pot declanșa calea de
  reîncercare
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` și `-32021` la sondă.** Niciun nod predefinit nu le trimite. Codul sursă
  aruncă din nou ambele excepții fără o soluție de rezervă
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, redirecționări și expirări HTTP.** `http_peer.py` răspunde doar
  răspunde cu 400, 401 și 403.
- **Linux și macOS.** Testul autonom a trecut doar pe Windows. CI îl execută pe
  `ubuntu-24.04`, lucru care nu a fost încă observat pentru acest proiect.
- **Pornirile la rece.** Nodurile care răspund primesc un interval de 10 secunde
  `DiscoverProbeTimeout`, așa cum [C# fișa](../../cards/csharp.md) sugerează.
  Testul autonom nu a fost măsurat pe un agent de compilare suprasolicitat.
- **OAuth și `subscriptions/listen`.** Laboratorul nu le acoperă pe niciuna.

Reveniți la [prezentarea generală a lecției](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->