# C# migracijos atmintinė

> Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite šią atmintinę, kad perkeltumėte C# MCP lygiavertį mazgą iš 2025-11-25 peržiūros į
2026-07-28 naudodami oficialų C# SDK 2.4.1. Joje aptariamas 2.4.0–2.4.1
pataisų leidimas, būsenos neturintis HTTP, pirmiausia aptikimą atliekantys klientai, pasenusios API ir vieta, kur yra
Tasks plėtinys.

## Pasirinkite biblioteką

- **Oficialusis SDK.** Naudokite C# SDK 2.4.1 su .NET SDK 10.0.404 (vykdymo aplinka 10.0.15),
  orientuojantis į `net10.0`. C# priklauso 1-ajai pakopai pagal
  [SDK sąrašą](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1 versija: priegloba, priklausomybių įterpimas ir stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1 versija: Streamable HTTP serveriai
    (`WithHttpTransport` ir `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 versija įdiegiama per abu paketus.
- **Vienas paketas, abi peržiūros.** Skirtingai nei „Java“, nėra atskiro „moderniojo“
  paketo. Peržiūrą pasirenkate naudodami `ProtocolVersion` serveryje ir
  kliento parinktis.

## Nuo 2.4.0 iki 2.4.1

[2.4.1 versija](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
išleista 2026-12-04. Tai serializavimo pataisa, o ne protokolo pakeitimas. Palyginimo
[rodinyje](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
nekeičiama kliento aptikimo ar derybų logika. Trys pakeitimai:

- **Anotuotas turinys
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  2.4.0 versijoje turinys su `annotations` ir išteklių nuorodos su `icons`
  nebuvo serializuojami. Klientas gaudavo pranešimą `-32603` „Įvyko klaida.“ 2.4.1 versijoje
  tai ištaisyta.
- **Null savybės
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Numatytosios serializatoriaus parinktys dabar įrašo `null` naudotojo apibrėžtas savybes,
  į `structuredContent` ir į klientų siunčiamus įrankių argumentus. Protokolo
  tipuose vis tiek praleidžiami null nariai. Tasks serveris dabar visada įrašo `ttlMs`
  (`null` reiškia neribotą reikšmę), o 2.4.0 Tasks klientas negali nuskaityti
  `"ttlMs": null`. Pirmiausia atnaujinkite Tasks klientus arba nustatykite saugyklai baigtinę reikšmę
  `DefaultTimeToLive`.
- **Sampling medija
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Sampling vaizdo ir garso duomenys nebėra du kartus koduojami base64 formatu.

Nė vienas iš šių pakeitimų nedaro poveikio iškvietimams, kuriuos atlieka pamokos pavyzdžiai. Visi C# pavyzdžiai
sukurti naudojant `0 Warning(s)` ir `0 Error(s)` ir sėkmingai išlaikė testų rinkinį abiejose
versijose. Sutarties patikros, esančios
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) įrodo šiuos du
pataisymus. 2.4.0 versijoje jos nepavyksta dėl tinkamos priežasties:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Serveris: būsenos neturintis HTTP naudojamas pagal numatytuosius nustatymus

`HttpServerTransportOptions.SessionMode` pagal numatytuosius nustatymus naudojama
`HttpServerSessionMode.Stateless` nuo 2026-07-28 (SEP-2567). `Stateless` yra
patogumo savybė, paremta `SessionMode`: `Stateless = true` pasirenka
`HttpServerSessionMode.Stateless`. Pamokos pavyzdžiuose ji nustatoma aiškiai, kad būtų matomas
tikslas:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28 užklausos | `initialize` klientams |
| --- | --- | --- |
| `Stateless` (numatytoji reikšmė) | Aptarnaujama kiekviena užklausa. Nėra `Mcp-Session-Id`; GET, DELETE ir `/sse` išjungti. | Sesijos nėra; kiekviena užklausa yra savarankiška. |
| `Stateful` | Atmetama su `-32022`, todėl dviejų kelių klientas pereina prie atsarginio varianto. | Gaunama sesija. |
| `StatefulForInitializeClients` | Aptarnaujama kiekviena užklausa tame pačiame galiniame taške. | Gaunama sesija. Naudokite tai klientams palaipsniui perkelti. |

Būsenos neturintis režimas negali siųsti užklausų iš serverio klientui. Vietoj jų naudokite kelių apsikeitimų
užklausas (`input_required`) ; žr.
[18 pamoką](../../18-multi-round-trip/README.md). Parinktys, kurios prasmingos tik
esant sesijoms, pvz., `IdleTimeout`, `MaxIdleSessionCount`ir
`EventStreamStore`, yra pasenusios, kai `MCP9006`.

`McpServerOptions.ProtocolVersion` nustato, ką serveris priima:

- `null`: visos penkios peržiūros. `initialize` klientai gauna jų prašomą versiją
  arba `2025-11-25`. Aptikimą atliekantys klientai gauna `2026-07-28`.
- `"2026-07-28"`: serveris atmeta `initialize`.
- Ankstesnė reikšmė: serveris atmeta 2026-07-28 vienos užklausos metaduomenis.

## Klientas: pirmiausia aptikimas, tada atsarginis variantas

`McpClientOptions.ProtocolVersion` valdo derybas:

- **`null` (numatytoji reikšmė).** Klientas teikia pirmenybę 2026-07-28 ir atlieka zondavimo užklausą su
  `server/discover`. Jei zondavimo užklausa pateikia klaidą arba baigiasi jos laikas, klientas grįžta prie
  `initialize` derybų patvirtinimo ir pereina prie serverio siūlomos versijos.
- **`"2026-07-28"`.** Tai yra ir prašoma, ir minimali versija.
  Klientas niekada negrįžta prie atsarginės versijos; vietoj to išmeta `McpException` . Kiekvienoje
  užklausoje yra `io.modelcontextprotocol/protocolVersion` esanti `_meta`.
- **ankstesnė versija, pvz., `"2025-11-25"`.** Klientas praleidžia zondavimo užklausą
  ir naudoja `initialize`.

Zondavimo užklauka laukia `DiscoverProbeTimeout`, pagal numatytuosius nustatymus 5 sekundes. Šaltai paleistas
stdio antrinis procesas, pvz., `dotnet` DLL įkėlimas apkrautame komponavimo agente, gali nespėti
atsakyti. Tada fiksuotos versijos klientas išmeta „Serveris nepalaiko prašomos
protokolo versijos „2026-07-28““, o versijos nefiksavęs klientas tyliai pereina prie
`initialize`. Padidinkite skirtąjį laiką, kai lygiaverčiai mazgai paleidžiami šaltai:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Tai nutiko tikrinant 2.4.1 versiją. Kai vienu metu veikė keli testų rinkiniai,
17 ir 18 pamokų stdio SDK kliento testai nepavyko su šia klaida. Paleisti
atskirai, abu testų rinkiniai buvo sėkmingi du kartus.

## Pasenusios API kompiliavimo metu pateikia įspėjimus

Roots, sampling ir logging naudoja diagnostinę `MCP9005`. Kiekviename pranešime rašoma
„Funkcija *“* laikoma pasenusia nuo 2026-07-28 protokolo versijos
ir gali būti pašalinta būsimoje versijoje. Daugiau informacijos žr. SEP-2577.“
Paveikti nariai:

- Roots: `McpClientHandlers.RootsHandler` ir `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, abu `McpServer.SampleAsync`
  perkrovimai, `McpServer.AsSamplingChatClient`, ir
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Kiekvieną įspėjimą laikykite migracijos užduotimi. Vietoj įspėjimo slopinimo perkelkite serverio ir kliento užklausas į
kelių apsikeitimų užklausas. Jei būtinai reikia
palikti iškvietimą senesniems lygiaverčiams mazgams, slopinkite `MCP9005` tik aplink tą iškvietimą. Kitos
pasenusios API, kurių verta ieškoti: `MCP9004` (senasis SSE), `MCP9006` (tik sesijoms skirtos
HTTP parinktys), ir `MCP9007` (`AuthorizationRedirectDelegate`; naudokite
`AuthorizationCallbackHandler`). Žr.
[diagnostikos sąrašą](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Šios saugyklos C# pavyzdžiai sudaromi be įspėjimų, todėl nė viename iš jų
šios API neiškviečiamos.

## Tasks yra atskiras paketas

Tasks plėtinys pateikiamas kaip
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Jo paketas priklauso tik nuo `ModelContextProtocol [2.4.1]`, todėl atnaujinkite abu
kartu. Jis nepažymėtas kaip eksperimentinis.

- Serveris: `WithTasks(store)` paskelbia `io.modelcontextprotocol/tasks` ir
  aptarnauja `tasks/get`, `tasks/update`, ir `tasks/cancel`.
- Klientas: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, ir
  `CallToolWithPollingAsync`.

Dvi spragos, kurias reikia pašalinti patiems:

- `InMemoryMcpTaskStore` nesusieja užduoties su jos iškvietėju.
- Užklausos `tasks/cancel` apdorojimo priemonė patvirtina užklausą net tada, kai saugykla
  ją atmeta. Norėdama atmesti atšaukimą, saugykla turi išmesti išimtį.

C [C# Tasks pavyzdys](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
parodo pasirinktinį įjungimą, apklausą, atšaukimą ir saugyklą, kuri susieja kiekvieną užduotį su jos iškvietėju.

## Paleiskite

Naudokite .NET SDK 10.0.404 ir Python 3.13.17. Python testuose naudojama tik
standartinė biblioteka. Kiekvieną kodo bloką vykdykite iš saugyklos šakninio katalogo.

Būsenos neturintis pagrindas
([17 pamoka](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Kelių apsikeitimų užklausos
([18 pamoka](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

03 modulio dūmų testai ir SDK sutarties patikros: sukurkite septynis projektus, išvardytus
šiame [.NET testavimo vadove](../../tests/dotnet/README.md), tada paleiskite:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

2.4.1 versijoje tikėkitės šių rezultatų:

- **Sukuriami projektai:** `0 Warning(s)` ir `0 Error(s)` kiekvienam projektui.
- **17 pamokos protokolo testas:** `Ran 5 tests` ir `OK`.
- **17 pamokos transkripto testas:** `Ran 1 test` ir `OK`. Testas atkuria visus
  devynis bendrojo perdavimo žurnalo žingsnius nuo
  `first-request-without-discovery` iki `missing-envelope`.
- **18 pamokos protokolo testas:** `Ran 5 tests` ir `OK`.
- **Dūmų testai:** tris `PASS contract` eilutes (protokolo versijos fiksavimą, nullable
  struktūrizuotą išvestį ir anotuotą turinį), tada
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** penkias `PASS` patikras, tada
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Šios patikros apima aptikimą, vienos užklausos apvalkalą ir versijos klaidas,
talpyklos užuominas, su iškvietėju susietas nuorodas, kelių apsikeitimų užklausas ir Tasks
plėtinį. Jos neapima `subscriptions/listen` arba autorizavimo.

## Atlikite senos lygiavertės versijos bandymą

C [C# migracijos savitikra](../solution/csharp/README.md) valdo užfiksuotus
Python lygiaverčius mazgus, esančius [`solution/python`](../solution/python/README.md) su SDK
2.4.1 versija. Ji įrašo perdavimo duomenis ir patvirtina, kuri peržiūra buvo naudojama. Jums reikia Python
3.10 arba naujesnės versijos jūsų `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Tikėkitės septynių `PASS` patikrų, tada
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Šis bandymas patvirtina pirmiau aprašytą kliento elgseną ir atskleidžia detalių, kurių
kitaip ši atmintinė neaptaria:

- **Bet kuri JSON-RPC klaida atliekant zondavimo užklausą lemia grįžimą prie atsarginio varianto,** įskaitant `-32601`,
  `-32602`, `-32000`ir leidimo klaidą `-32010`. Naudojant stdio,
  versijos nefiksavęs klientas siunčia `initialize` po `-32010`. Laboratorijos
  `ConnectAsync` apvalkalas sustabdo šią užklausą `initialize` prieš jai pasiekiant perdavimo kanalą.
- **HTTP 401 ir 403 klaidos nelemia grįžimo prie atsarginio varianto.** Jos pateikiamos kaip
  `HttpRequestException`, o siunčiama tik `server/discover` . Tuščias
  HTTP 400 atsakymas lemia grįžimą prie atsarginio varianto.
- **Pasibaigus zondavimo užklausos laikui, siunčiama `notifications/cancelled`,** tada `initialize`.
- **Fiksuotos versijos klientas vis tiek atlieka zondavimo užklausą,** tada išmeta `McpException` prieš
  `initialize`. Net ir po `-32010`, pranešime vis dar rašoma, kad serveris „tikriausiai reikalauja initialize rankos paspaudimo“, todėl tikrąją priežastį patikrinkite sekimo žurnale.
  privalo atlikti initialize rankos paspaudimą“, todėl tikrąją priežastį patikrinkite sekimo žurnale.
- **Tuščias `{}` aptikimo rezultatas lemia išimtį `JsonException`** užuot grįžus
  prie atsarginio varianto.
- **Klientas nepatikrina `structuredContent` pagal `outputSchema`.**
  Patikrinkite patys.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->