# C-i# migratsioonikaart

> See õppetund käsitleb [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta seda kaarti C# MCP-partneri üleviimiseks 2025-11-25 versioonilt
2026-07-28 versioonile ametliku C# SDK 2.4.1 abil. See käsitleb versioonide 2.4.0 ja 2.4.1 vahelist
parandusväljalaset, olekuvaba HTTP-d, avastusel põhinevaid kliente, aegunud API-sid ja seda, kus
Tasks-laiendus asub.

## Vali teek

- **Ametlik SDK.** Kasuta C# SDK 2.4.1 koos .NET SDK 10.0.404-ga (käituskeskkond 10.0.15),
  sihtides `net10.0`. C# on
  [SDK loendis](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: majutus, sõltuvussüst ja stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: voogedastatava HTTP serverid
    (`WithHttpTransport` ja `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 tuleb kaasa mõlema paketiga.
- **Üks pakett, mõlemad versioonid.** Erinevalt Javast pole eraldi „modernset”
  paketti. Versiooni valid parameetriga `ProtocolVersion` serveris ja
  kliendi suvanditega.

## Versioonilt 2.4.0 versioonile 2.4.1

[Versioon 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
anti välja 2026-12-04. See on serialiseerimise parandus, mitte protokollimuudatus. Vaade
[võrdle](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
ei puuduta kliendi avastus- ega läbirääkimiskoodi. Kolm muudatust:

- **Annoteeritud sisu
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  Versioonis 2.4.0 ei õnnestunud sisu, mis sisaldas `annotations` ja ressursilinke, mis sisaldasid `icons`
  serialiseerida. Klient sai vastuseks `-32603` „Tekkis tõrge.” Versioon 2.4.1
  parandab selle.
- **Nullväärtusega atribuudid
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Vaikimisi serialiseerimissuvandid kirjutavad nüüd `null` kasutaja määratletud atribuudid
  asukohtades `structuredContent` ja klientide saadetud tööriistaargumentides. Protokolli
  tüübid jätavad nullväärtusega liikmed endiselt välja. Tasks-server kirjutab nüüd alati `ttlMs`
  (`null` tähendab piiramatut), ja versiooni 2.4.0 Tasks-klient ei saa
  `"ttlMs": null`lugeda. Uuenda esmalt Tasks-kliendid või määra salvestile piiratud
  `DefaultTimeToLive`.
- **Meedia sampling'us
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Sampling'u pildi- ja heliandmeid ei kodeerita enam kaks korda base64-vormingusse.

Ükski neist muudatustest ei mõjuta õppetunni näidetes tehtavaid päringuid. Iga C# näidis
koostati versiooniga `0 Warning(s)` ja `0 Error(s)` ning läbis testikomplekti mõlema
versiooniga. Lepingukontrollid failis
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) tõestavad need kaks
parandust. Versioonis 2.4.0 kukuvad need läbi õigel põhjusel:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Server: olekuvaba HTTP on vaikimisi

`HttpServerTransportOptions.SessionMode` vaikimisi on
`HttpServerSessionMode.Stateless` seisuga 2026-07-28 (SEP-2567). `Stateless` on
mugavusomadus parameetri `SessionMode`: `Stateless = true` valib
`HttpServerSessionMode.Stateless`. Õppetunni näidised määravad selle selgesõnaliselt, et
kavatsus oleks nähtav:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28 päringut | `initialize` kliendid |
| --- | --- | --- |
| `Stateless` (vaikimisi) | Teenindatakse iga päring eraldi. Seanssi ei looda `Mcp-Session-Id`; GET, DELETE ja `/sse` on keelatud. | Seanssi pole; iga päring on eraldiseisev. |
| `Stateful` | Keeldutakse veaga `-32022`, mistõttu kahe režiimiga klient läheb üle varuvariandile. | Loo seanss. |
| `StatefulForInitializeClients` | Teenindatakse päringu kaupa samas lõpp-punktis. | Loo seanss. Kasuta seda klientide järkjärguliseks üleviimiseks. |

Olekuvaba režiim ei saa serverilt kliendile päringuid saata. Kasuta selle asemel mitme edasi-tagasi päringuid
päringuid (`input_required`) selle asemel; vaata
[õppetundi 18](../../18-multi-round-trip/README.md). Suvandid, millel on mõtet ainult
seansside korral, näiteks `IdleTimeout`, `MaxIdleSessionCount`ja
`EventStreamStore`, on `MCP9006`.

`McpServerOptions.ProtocolVersion` aegunud. Määrab, milliseid versioone server aktsepteerib:

- `null`: kõiki viit versiooni. `initialize` kliendid saavad soovitud versiooni
  või `2025-11-25`. Avastusklientidele saadetakse `2026-07-28`.
- `"2026-07-28"`: server lükkab tagasi `initialize`.
- Varasem versioon: server lükkab 2026-07-28 versiooni päringupõhised metaandmed tagasi.

## Klient: esmalt avastus, seejärel varuvariant

`McpClientOptions.ProtocolVersion` juhib läbirääkimisi:

- **`null` (vaikimisi).** Klient eelistab versiooni 2026-07-28 ja teeb päringu parameetriga
  `server/discover`. Kui päring ebaõnnestub või aegub, läheb klient üle
  `initialize` käepigistusele ja kasutab madalamat versiooni, mida server toetab.
- **`"2026-07-28"`.** See on nii soovitud kui ka minimaalne versioon.
  Klient ei kasuta kunagi varuvarianti, vaid viskab `McpException` selle asemel erindi. Iga
  päring sisaldab `io.modelcontextprotocol/protocolVersion` versiooni `_meta`.
- **Varasemat versiooni, näiteks `"2025-11-25"`.** Klient jätab proovipäringu vahele
  ja kasutab `initialize`.

Päring ootab `DiscoverProbeTimeout`, vaikimisi 5 sekundit. Külmkäivitusega
stdio alamprotsess, näiteks `dotnet` DLL-i laadimine hõivatud järguagendis, võib selle aja ületada
. Siis viskab fikseeritud versiooniga klient erindi „Server ei toeta soovitud
protokolliversiooni '2026-07-28'” ning fikseerimata versiooniga klient läheb vaikselt üle versioonile
`initialize`. Suurenda külmkäivitusega partnerite puhul ajalõpu väärtust:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

See juhtus versiooni 2.4.1 kontrollimise käigus. Kui mitu testikomplekti töötas korraga,
andsid õppetundide 17 ja 18 stdio SDK klienditestid selle veaga tulemuseks nurjumise. Eraldi käivitades
läbisid mõlemad testikomplektid kaks korda.

## Aegunud API-d annavad kompileerimisaegseid hoiatusi

Roots, sampling ja logging kasutavad sama diagnostilist `MCP9005`sõnumit. Iga sõnum on kujul
„ *funktsioon* on spetsifikatsiooniversioonist 2026-07-28 alates aegunud
ja võidakse tulevases versioonis eemaldada. Lisateavet leiate SEP-2577-st.”
Mõjutatud liikmed:

- Roots: `McpClientHandlers.RootsHandler` ja `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, mõlemad `McpServer.SampleAsync`
  ülekoormused, `McpServer.AsSamplingChatClient`ja
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Käsitle iga hoiatust migratsiooniülesandena. Teisalda serverilt kliendile suunatud päringud
mitme edasi-tagasi päringu kasutamisele, selle asemel et hoiatus maha suruda. Kui pead
vanemate partnerite jaoks päringu alles jätma, kasuta `MCP9005` selle päringu juures. Muud
aegunud API-d, mida tasub otsida: `MCP9004` (pärand-SSE), `MCP9006` (ainult seansiga seotud
HTTP suvandid), ja `MCP9007` (`AuthorizationRedirectDelegate`; kasuta
`AuthorizationCallbackHandler`). Vaata
[diagnostikate loendit](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Selle hoidla C# näidised kompileeritakse ilma hoiatusteta, seega ei
kutsu neist ükski neid API-sid.

## Tasks on eraldi pakett

Tasks-laiendus tarnitakse paketina
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Selle pakett sõltub täpselt versioonist `ModelContextProtocol [2.4.1]`, seega uuenda mõlemat
koos. Seda pole märgitud eksperimentaalseks.

- Server: `WithTasks(store)` annab teada, et toetab `io.modelcontextprotocol/tasks` ja
  teenindab `tasks/get`, `tasks/update`, ning `tasks/cancel`.
- Klient: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, ja
  `CallToolWithPollingAsync`.

Kaks puudujääki, mille pead ise kõrvaldama:

- `InMemoryMcpTaskStore` ei seo ülesannet selle algatanud kliendiga.
- Päringu `tasks/cancel` käsitleja kinnitab päringu isegi siis, kui salvesti
  keeldub sellest. Tühistamisest keeldumiseks peab salvesti erindi viskama.

C [ülesannete# näidis](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
näitab lubamist, küsitlemist, tühistamist ja salvestit, mis seob iga ülesande selle algatanud kliendiga.

## Käivita see

Kasuta .NET SDK 10.0.404 ja Python 3.13.17. Pythoni testid kasutavad ainult
standardteeki. Käivita iga koodiplokk hoidla juurkataloogist.

Olekuvaba tuum
([õppetund 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Mitme edasi-tagasi päringud
([õppetund 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Mooduli 03 suitsutestid ja SDK lepingukontrollid: koosta seitse projekti, mis on loetletud
failis [.NET-i testimisjuhend](../../tests/dotnet/README.md), seejärel käivita:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Versiooni 2.4.1 puhul peaksid tulemused olema järgmised:

- **Koostatakse:** `0 Warning(s)` ja `0 Error(s)` iga projekti jaoks.
- **Õppetunni 17 protokollitest:** `Ran 5 tests` ja `OK`.
- **Õppetunni 17 transkripti test:** `Ran 1 test` ja `OK`. Test taasesitab kõik
  ühise võrgutranskripti üheksa sammu alates
  `first-request-without-discovery` kuni `missing-envelope`.
- **Õppetunni 18 protokollitest:** `Ran 5 tests` ja `OK`.
- **Suitsutestid:** kolm `PASS contract` rida (protokolliversiooni fikseerimine, nullväärtusega
  struktureeritud väljund ja annoteeritud sisu), seejärel
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** viis `PASS` kontrolli, seejärel
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Need kontrollid hõlmavad avastust, päringupõhist ümbrist ja versioonivigu,
vahemälu vihjeid, helistajaga seotud tunnuseid, mitme edasi-tagasi päringuid ja Tasks
laiendust. Need ei hõlma `subscriptions/listen` ega autoriseerimist.

## Käivita vanema partneri katse

See [C# migratsiooni enesetest](../solution/csharp/README.md) käivitab külmutatud
Pythoni partnerid failis [`solution/python`](../solution/python/README.md) SDK-ga
2.4.1. See salvestab võrguliikluse ja tõendab, milline versioon töötas. Vajad Pythonit
versiooniga 3.10 või uuemaga oma `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Tulemuseks peaks olema seitse `PASS` kontrolli, seejärel
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Käivitamine kinnitab eespool kirjeldatud kliendi käitumist ja näitab üksikasju, mida see
kaart mujal ei käsitle:

- **Kõik JSON-RPC vead proovipäringul põhjustavad varuvariandi kasutamise,** sealhulgas `-32601`,
  `-32602`, `-32000`ja loa vea `-32010`. Stdio kaudu saadab
  fikseerimata versiooniga klient `initialize` pärast `-32010`. Labori
  `ConnectAsync` ümbris peatab selle `initialize` enne, kui see võrgule jõuab.
- **HTTP 401 ja 403 ei põhjusta varuvariandi kasutamist.** Need edastatakse edasi kui
  `HttpRequestException`, ja välja saadetakse ainult `server/discover` . Tühi
  HTTP 400 põhjustab varuvariandi kasutamise.
- **Proovipäringu ajalõpu korral saadetakse `notifications/cancelled`,** seejärel `initialize`.
- **Fikseeritud versiooniga klient teeb siiski proovipäringu,** ja viskab siis erindi `McpException` enne
  `initialize`. Pärast `-32010`ütleb teade endiselt, et server „näib
  nõudvat initialize-käepigistust”, seega vaata tegeliku põhjuse leidmiseks jälge.
- **Tühi `{}` avastamistulemus põhjustab erindi `JsonException`** selle asemel et minna
  üle varuvariandile.
- **Klient ei valideeri `structuredContent` seda versiooni `outputSchema`.**
  Valideeri see ise.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->