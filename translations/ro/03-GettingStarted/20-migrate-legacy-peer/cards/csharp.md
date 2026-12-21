# C# card de migrare

> Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți acest card pentru a migra un peer# MCP de la revizia 2025-11-25 la
2026-07-28 cu SDK-ul oficial C# 2.4.1. Acoperă actualizarea de la 2.4.0 la 2.4.1
un patch, HTTP fără stare, clienți care încep cu descoperirea, API-uri depreciate și locul unde
se află extensia Tasks.

## Alegeți biblioteca

- **SDK oficial.** Folosiți C# SDK 2.4.1 pe .NET SDK 10.0.404 (runtime 10.0.15),
  care vizează `net10.0`. C# este de nivel 1 pe
  [lista SDK-urilor](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: găzduire, injectarea dependențelor și stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: servere HTTP Streamable
    (`WithHttpTransport` și `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 este inclus în ambele pachete.
- **Un singur pachet, ambele revizii.** Spre deosebire de Java, nu există un pachet „modern” separat. Alegeți revizia cu
  Nu există un pachet separat. Alegeți revizia cu `ProtocolVersion` pe server și
  opțiunile clientului.

## De la 2.4.0 la 2.4.1

[Versiunea 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
a fost lansată pe 2026-12-04. Este un patch de serializare, nu o modificare de protocol. Vizualizarea
[comparativă](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
nu modifică codul de descoperire sau de negociere al clientului. Cele trei modificări:

- **Conținut adnotat
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  În 2.4.0, conținutul cu `annotations` și linkurile către resurse cu `icons`
  nu se serializau. Clientul primea `-32603` „A apărut o eroare.” 2.4.1
  remediază problema.
- **Proprietăți nule
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Opțiunile implicite ale serializatorului scriu acum `null` proprietățile definite de utilizator,
  în `structuredContent` și în argumentele instrumentelor trimise de clienți. Tipurile de
  protocol omit în continuare membrii nuli. Un server Tasks scrie acum întotdeauna `ttlMs`
  (`null` înseamnă nelimitat), iar un client Tasks 2.4.0 nu poate citi
  `"ttlMs": null`. Actualizați mai întâi clienții Tasks sau configurați pentru depozit o valoare finită
  `DefaultTimeToLive`.
- **Date media pentru Sampling
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Datele de imagine și audio pentru Sampling nu mai sunt codificate de două ori în base64.

Niciuna dintre aceste modificări nu afectează apelurile folosite de exemplele lecției. Fiecare exemplu C# compilat
cu `0 Warning(s)` și `0 Error(s)` a trecut suita de teste pentru ambele
versiuni. Verificările contractuale din
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) demonstrează cele două
remedieri. În 2.4.0 eșuează din motivul corect:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Server: HTTP fără stare este implicit

`HttpServerTransportOptions.SessionMode` are implicit valoarea
`HttpServerSessionMode.Stateless` începând cu 2026-07-28 (SEP-2567). `Stateless` este
o proprietate de conveniență pentru `SessionMode`: `Stateless = true` selectează
`HttpServerSessionMode.Stateless`. Exemplele lecției o setează explicit, astfel încât
intenția să fie clară:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | cererile 2026-07-28 | `initialize` clienți |
| --- | --- | --- |
| `Stateless` (implicit) | Deservite per cerere. Fără `Mcp-Session-Id`; GET, DELETE și `/sse` sunt dezactivate. | Fără sesiune; fiecare cerere este independentă. |
| `Stateful` | Refuzat cu `-32022`, astfel încât un client cu două căi revine la varianta inferioară. | Obțineți o sesiune. |
| `StatefulForInitializeClients` | Deservite per cerere la același endpoint. | Obțineți o sesiune. Folosiți această opțiune pentru a migra treptat clienții. |

Modul fără stare nu poate trimite cereri de la server la client. Folosiți cereri cu mai multe schimburi
în schimb; consultați (`input_required`) lecția
[18](../../18-multi-round-trip/README.md). Opțiunile care au sens doar
în cazul sesiunilor, precum `IdleTimeout`, `MaxIdleSessionCount`și
`EventStreamStore`, sunt învechite în modul `MCP9006`.

`McpServerOptions.ProtocolVersion` determină ce acceptă serverul:

- `null`: toate cele cinci revizii. `initialize` clienții primesc versiunea solicitată
  sau `2025-11-25`. Clienții care fac descoperirea primesc `2026-07-28`.
- `"2026-07-28"`: serverul respinge `initialize`.
- O valoare anterioară: serverul respinge metadatele per cerere din 2026-07-28.

## Client: mai întâi descoperirea, apoi revenirea la o variantă compatibilă

`McpClientOptions.ProtocolVersion` controlează negocierea:

- **`null` (implicit).** Clientul preferă 2026-07-28 și verifică disponibilitatea cu
  `server/discover`. Dacă verificarea dă eroare sau expiră, revine la
  `initialize` handshake și trece la o versiune oferită de server.
- **`"2026-07-28"`.** Aceasta este atât versiunea solicitată, cât și versiunea minimă.
  Clientul nu revine niciodată la o versiune anterioară; în schimb, aruncă `McpException` . Fiecare
  cerere include `io.modelcontextprotocol/protocolVersion` în `_meta`.
- **O versiune anterioară, precum `"2025-11-25"`.** Clientul omite verificarea
  și folosește `initialize`.

Verificarea așteaptă `DiscoverProbeTimeout`, implicit 5 secunde. Un proces stdio pornit la rece, precum
care `dotnet` încarcă un DLL pe un agent de compilare ocupat, poate depăși acest interval. Un client cu versiune fixată aruncă apoi eroarea „The server does not support the requested
protocol version '2026-07-28'”, iar un client fără versiune fixată revine în tăcere la
. Măriți timpul de așteptare pentru peer-uri pornite la rece:
`initialize`Acest lucru s-a întâmplat în timpul validării versiunii 2.4.1. Când rulau simultan mai multe suite,

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

testele clientului SDK stdio din lecțiile 17 și 18 au eșuat cu acea eroare. Rulate
separat, ambele suite au trecut de două ori.
API-urile depreciate emit avertismente la compilare

## Roots, Sampling și Logging folosesc același diagnostic

. Fiecare mesaj spune `MCP9005`„The
feature *feature is deprecated as of specification version 2026-07-28* and may be removed in a future version. See SEP-2577 for more information.”
Membrii afectați:
Roots:

- și `McpClientHandlers.RootsHandler` Sampling: `McpServer.RequestRootsAsync`.
- , ambele `McpClientHandlers.SamplingHandler`suprasarcini, `McpServer.SampleAsync`
  și `McpServer.AsSamplingChatClient`, precum și
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Tratați fiecare avertisment ca pe o sarcină de migrare. Mutați cererile de la server la client la
cereri cu mai multe schimburi, în loc să suprimați avertismentul. Dacă trebuie să
păstrați un apel pentru peer-uri mai vechi, suprimați `MCP9005` doar în jurul acelui apel. Alte
API-uri învechite de căutat: `MCP9004` (SSE vechi), `MCP9006` (doar pentru sesiune
opțiuni HTTP), și `MCP9007` (`AuthorizationRedirectDelegate`; folosiți
`AuthorizationCallbackHandler`). Consultați
[lista diagnosticelor](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Exemplele C# din acest depozit se compilează fără avertismente, deci niciunul dintre ele nu
apelează aceste API-uri.

## Tasks este un pachet separat

Extensia Tasks este livrată ca
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Pachetul său depinde exact de `ModelContextProtocol [2.4.1]`, deci actualizați-le pe ambele
împreună. Nu este marcată ca experimentală.

- Server: `WithTasks(store)` anunță `io.modelcontextprotocol/tasks` și
  deservește `tasks/get`, `tasks/update`, iar `tasks/cancel`.
- Client: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, și
  `CallToolWithPollingAsync`.

Două lacune pe care trebuie să le acoperiți singuri:

- `InMemoryMcpTaskStore` nu asociază o sarcină cu apelantul acesteia.
- Handlerul `tasks/cancel` confirmă primirea cererii chiar și atunci când depozitul
  o refuză. Pentru a refuza o anulare, depozitul trebuie să arunce o excepție.

Exemplul [C# pentru Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
demonstrează activarea opțională, interogarea periodică, anularea și un depozit care asociază fiecare sarcină cu apelantul ei.

## Rulați-l

Folosiți .NET SDK 10.0.404 și Python 3.13.17. Testele Python folosesc doar biblioteca standard. Fiecare bloc pornește din rădăcina depozitului.
Fiecare bloc pornește din rădăcina depozitului.

Nucleu fără stare
([lecția 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Cu mai multe schimburi
([lecția 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Testele rapide ale modulului 03 și verificările contractuale ale SDK-ului: compilați cele șapte proiecte enumerate
în [ghidul de testare .NET](../../tests/dotnet/README.md), apoi rulați:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Așteptați-vă la următoarele rezultate în 2.4.1:

- **Se compilează:** `0 Warning(s)` și `0 Error(s)` pentru fiecare proiect.
- **Testul de protocol al lecției 17:** `Ran 5 tests` și `OK`.
- **Testul de transcriere al lecției 17:** `Ran 1 test` și `OK`. Testul redă toți cei
  nouă pași ai transcrierii de wire comune, de la
  `first-request-without-discovery` la `missing-envelope`.
- **Testul de protocol al lecției 18:** `Ran 5 tests` și `OK`.
- **Testele rapide:** trei `PASS contract` linii (fixarea versiunii protocolului, rezultatul nullable
  ieșirea structurată și conținutul adnotat), apoi
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** cinci `PASS` verificări, apoi
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Aceste verificări acoperă descoperirea, anvelopa per cerere și erorile de versiune,
indicii de cache, handle-uri asociate apelantului, cereri cu mai multe schimburi și
extensia Tasks. Nu acoperă `subscriptions/listen` sau autorizarea.

## Rulați exercițiul cu peer-ul vechi

Auto-testul de migrare [C# pentru migrare](../solution/csharp/README.md) folosește peer-urile Python înghețate
din [`solution/python`](../solution/python/README.md) cu SDK-ul
2.4.1. Înregistrează traficul wire și demonstrează ce revizie a fost folosită. Aveți nevoie de Python
3.10 sau o versiune ulterioară pe `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Așteptați-vă la șapte `PASS` verificări, apoi
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Rularea confirmă comportamentul clientului descris mai sus și prezintă detalii pe care acest
card nu le acoperă în altă parte:

- **Fiecare eroare JSON-RPC la verificare determină revenirea la o versiune anterioară,** inclusiv `-32601`,
  `-32602`, `-32000`și eroarea de permisiune `-32010`. Prin stdio, clientul fără versiune fixată trimite
  după un `initialize` în urma unui `-32010`. Wrapperul laboratorului
  `ConnectAsync` oprește acel `initialize` înainte să ajungă pe wire.
- **Erorile HTTP 401 și 403 nu determină revenirea la o versiune anterioară.** Ele sunt afișate ca
  `HttpRequestException`, iar singurul lucru trimis este `server/discover` . Un
  HTTP 400 gol determină revenirea la o versiune anterioară.
- **O expirare a timpului de așteptare la verificare trimite `notifications/cancelled`,** apoi `initialize`.
- **Un client cu versiune fixată tot verifică disponibilitatea,** apoi aruncă o excepție `McpException` înainte de
  `initialize`. După un `-32010`, mesajul spune în continuare că serverul „pare
  să necesite handshake-ul initialize”, așa că verificați trasarea pentru cauza reală.
- **Un rezultat `{}` de descoperire gol aruncă o excepție `JsonException`** în loc să revină
  la o versiune anterioară.
- **Clientul nu validează `structuredContent` față de `outputSchema`.**
  Validați-l singuri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->