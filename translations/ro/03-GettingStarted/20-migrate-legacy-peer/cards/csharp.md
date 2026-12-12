# C# card de migrare

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți acest card pentru a migra un peer C# MCP de la revizia 2025-11-25 la
2026-07-28 cu SDK-ul oficial C# 2.4.1. Acoperă versiunea minoră 2.4.0 la 2.4.1
HTTP fără stare, clienți care încep prin descoperire, API-uri depreciate și locul în care
se află extensia Tasks.

## Alegeți biblioteca

- **SDK oficial.** Folosiți C# SDK 2.4.1 pe .NET SDK 10.0.404 (runtime 10.0.15),
  cu ținta `net10.0`. C# este de nivelul 1 în
  [lista SDK-urilor](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: găzduire, injecție de dependențe și stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: servere HTTP Streamable
    (`WithHttpTransport` și `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 este inclusă în ambele pachete.
- **Un singur pachet, ambele revizii.** Spre deosebire de Java, nu există un pachet separat „modern”
  Puteți alege revizia folosind `ProtocolVersion` pe server și
  opțiunile clientului.

## De la 2.4.0 la 2.4.1

[Versiunea 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
a fost lansată pe 2026-12-04. Este o corecție de serializare, nu o modificare a protocolului. Vizualizarea de
[comparare](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
nu afectează codul de descoperire sau negociere al clientului. Cele trei modificări:

- **Conținut adnotat
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  În 2.4.0, conținutul cu `annotations` și legăturile către resurse cu `icons`
  nu se serializau corect. Clientul primea `-32603` „A apărut o eroare.” Versiunea 2.4.1
  remediază problema.
- **Proprietăți nule
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Acum, opțiunile implicite ale serializatorului scriu `null` proprietățile definite de utilizator,
  în `structuredContent` și în argumentele instrumentelor trimise de clienți. Tipurile protocolului
  omit în continuare membrii nuli. Acum, un server Tasks scrie întotdeauna `ttlMs`
  (`null` înseamnă nelimitat), iar un client Tasks 2.4.0 nu poate citi
  `"ttlMs": null`. Actualizați mai întâi clienții Tasks sau configurați o valoare finită pentru stocare
  `DefaultTimeToLive`.
- **Media de eșantionare
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Datele de imagine și audio din eșantionare nu mai sunt codificate de două ori în base64.

Niciuna dintre aceste modificări nu afectează apelurile făcute de exemplele lecției. Fiecare exemplu C# din exemplu
compilat cu `0 Warning(s)` și `0 Error(s)` a trecut suita de teste pe ambele
versiuni. Verificările contractuale din
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) dovedesc cele două
remedieri. În 2.4.0, testele eșuează din motivul corect:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Server: HTTP fără stare este implicit

`HttpServerTransportOptions.SessionMode` are valoarea implicită
`HttpServerSessionMode.Stateless` începând cu 2026-07-28 (SEP-2567). `Stateless` este
o proprietate de conveniență pentru `SessionMode`: `Stateless = true` selectează
`HttpServerSessionMode.Stateless`. Exemplele lecției o setează explicit, astfel încât
intenția să fie vizibilă:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | solicitări 2026-07-28 | `initialize` clienții |
| --- | --- | --- |
| `Stateless` (implicit) | Deservite individual pentru fiecare solicitare. Fără `Mcp-Session-Id`; GET, DELETE și `/sse` sunt dezactivate. | Fără sesiune; fiecare solicitare este independentă. |
| `Stateful` | Refuzată cu `-32022`, astfel încât un client cu ambele căi disponibile face downgrade. | Obține o sesiune. |
| `StatefulForInitializeClients` | Deservită pentru fiecare solicitare la același endpoint. | Obține o sesiune. Folosiți această opțiune pentru a migra treptat clienții. |

Modul fără stare nu poate trimite solicitări de la server la client. Folosiți solicitări cu mai multe
cicluri dus-întors (`input_required`) în schimb; consultați
[lecția 18](../../18-multi-round-trip/README.md). Opțiunile care au sens doar
cu sesiuni, precum `IdleTimeout`, `MaxIdleSessionCount`și
`EventStreamStore`, sunt învechite în `MCP9006`.

`McpServerOptions.ProtocolVersion` determină ce acceptă serverul:

- `null`: toate cele cinci revizii. `initialize` clienții primesc versiunea solicitată
  sau `2025-11-25`. Clienții de descoperire primesc `2026-07-28`.
- `"2026-07-28"`: serverul respinge `initialize`.
- O valoare anterioară: serverul respinge metadatele per solicitare din 2026-07-28.

## Client: mai întâi descoperire, apoi fallback

`McpClientOptions.ProtocolVersion` controlează negocierea:

- **`null` (implicită).** Clientul preferă 2026-07-28 și testează cu
  `server/discover`. Dacă testul dă eroare sau expiră, revine la
  `initialize` negociere și face downgrade la o versiune oferită de server.
- **`"2026-07-28"`.** Aceasta este atât versiunea solicitată, cât și versiunea minimă.
  Clientul nu revine niciodată la o versiune anterioară; în schimb, aruncă `McpException` . Fiecare
  solicitare include `io.modelcontextprotocol/protocolVersion` în `_meta`.
- **O versiune anterioară, precum `"2025-11-25"`.** Clientul omite testul
  și folosește `initialize`.

Testul așteaptă `DiscoverProbeTimeout`, implicit 5 secunde. Un proces copil stdio pornit la rece, precum
care `dotnet` încarcă o DLL pe un agent de compilare ocupat, poate depăși acest timp
limită. Un client cu versiune fixată aruncă atunci „Serverul nu acceptă versiunea de protocol solicitată
«2026-07-28»”, iar un client fără versiune fixată revine discret la
`initialize`. Măriți timpul de așteptare pentru peer-urile pornite la rece:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Acest lucru s-a întâmplat în timpul validării versiunii 2.4.1. Când rulau mai multe suite simultan,
testele clientului SDK stdio din lecțiile 17 și 18 au eșuat cu acea eroare. Rulate
individual, ambele suite au trecut de două ori.

## API-urile depreciate emit avertismente la compilare

Roots, sampling și logging partajează diagnosticul `MCP9005`. Fiecare mesaj spune
„Funcționalitatea *este* depreciată începând cu versiunea 2026-07-28 a specificației
și poate fi eliminată într-o versiune viitoare. Consultați SEP-2577 pentru mai multe informații.”
Membrii afectați:

- Roots: `McpClientHandlers.RootsHandler` și `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, ambele `McpServer.SampleAsync`
  supraîncărcări, `McpServer.AsSamplingChatClient`și
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Tratați fiecare avertisment ca pe o sarcină de migrare. Înlocuiți solicitările de la server la client cu
solicitări cu mai multe cicluri dus-întors, în loc să suprimați avertismentul. Dacă trebuie să
păstrați un apel pentru peer-uri mai vechi, suprimați `MCP9005` doar în jurul acelui apel. Alte
API-uri învechite de căutat: `MCP9004` (SSE vechi), `MCP9006` (doar pentru sesiuni
opțiuni HTTP), și `MCP9007` (`AuthorizationRedirectDelegate`; folosiți
`AuthorizationCallbackHandler`). Consultați
[lista diagnosticelor](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Exemplele C# din acest depozit se compilează fără avertismente, așadar niciunul dintre ele nu
apelează aceste API-uri.

## Tasks este un pachet separat

Extensia Tasks este disponibilă ca
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Dependența pachetului este exact `ModelContextProtocol [2.4.1]`, așadar actualizați-le pe ambele
împreună. Nu este marcată ca experimentală.

- Server: `WithTasks(store)` anunță `io.modelcontextprotocol/tasks` și
  oferă `tasks/get`, `tasks/update`, și `tasks/cancel`.
- Client: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, și
  `CallToolWithPollingAsync`.

Două lacune pe care trebuie să le rezolvați:

- `InMemoryMcpTaskStore` nu asociază o sarcină cu apelantul său.
- Handlerul `tasks/cancel` confirmă solicitarea chiar și atunci când stocarea
  o refuză. Pentru a respinge o anulare, stocarea trebuie să arunce o excepție.

Exemplul [C# pentru Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
demonstrează activarea opțională, interogarea periodică, anularea și o stocare care asociază fiecare sarcină cu apelantul său.

## Rulați-l

Folosiți .NET SDK 10.0.404 și Python 3.13.17. Testele Python folosesc numai biblioteca
standard. Fiecare bloc pornește din rădăcina depozitului.

Nucleu fără stare
([lecția 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Mai multe cicluri dus-întors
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

În 2.4.1, rezultatele așteptate sunt:

- **Se compilează:** `0 Warning(s)` și `0 Error(s)` pentru fiecare proiect.
- **Testul de protocol al lecției 17:** `Ran 5 tests` și `OK`.
- **testul transcriptului lecției 17:** `Ran 1 test` și `OK`. Testul redă toți
  cei nouă pași ai transcriptului partajat pe fir, de la
  `first-request-without-discovery` la `missing-envelope`.
- **Testul de protocol al lecției 18:** `Ran 5 tests` și `OK`.
- **Testele rapide:** trei `PASS contract` linii (fixarea versiunii protocolului, ieșirea structurată nullable
  și conținutul adnotat), apoi
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** cinci `PASS` verificări, apoi
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Aceste verificări acoperă descoperirea, învelișul per solicitare și erorile de versiune,
indicii de cache, handle-urile asociate apelantului, solicitările cu mai multe cicluri dus-întors și
extensia Tasks. Nu acoperă `subscriptions/listen` sau autorizarea.

## Rulați testul cu peer-ul vechi

Auto-testul de migrare [C# din](../solution/csharp/README.md) folosește peer-urile Python înghețate din
Python din [`solution/python`](../solution/python/README.md) cu SDK-ul
2.4.1. Înregistrează traficul pe fir și demonstrează ce revizie a rulat. Aveți nevoie de Python
3.10 sau o versiune ulterioară în `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Așteptați-vă la șapte `PASS` verificări, apoi
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Rularea confirmă comportamentul clientului descris mai sus și arată detalii pe care acest
card nu le acoperă în altă parte:

- **Orice eroare JSON-RPC în timpul testului determină revenirea la versiunea anterioară,** inclusiv `-32601`,
  `-32602`, `-32000`, precum și eroarea de permisiune `-32010`. Prin stdio, clientul fără versiune fixată trimite
  după `initialize` un `-32010`. Învelișul laboratorului oprește această
  `ConnectAsync` solicitare înainte `initialize` să ajungă pe fir.
- **Erorile HTTP 401 și 403 nu determină revenirea la versiunea anterioară.** Ele sunt afișate ca
  `HttpRequestException`, și se trimite doar `server/discover` . Un HTTP 400 gol determină revenirea la versiunea anterioară.
  expirarea solicitării de testare trimite
- **apoi `notifications/cancelled`,** Un client cu versiune fixată testează totuși `initialize`.
- **apoi aruncă o excepție,** înainte de `McpException` . După o
  `initialize`, mesajul spune în continuare că serverul „pare `-32010`să necesite handshake-ul initialize”, așadar consultați urma pentru cauza reală.
  Un rezultat
- **de descoperire gol `{}` aruncă o excepție `JsonException`** în loc să revină la o versiune anterioară
  .
- **Clientul nu validează `structuredContent` în raport cu `outputSchema`.**
  Validați-l dumneavoastră.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->