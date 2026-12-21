# C# migracijska kartica

> Ova lekcija namijenjena je [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Upotrijebite ovu karticu za prijelaz C# MCP peera s revizije 2025-11-25 na
2026-07-28 uz službeni C# SDK 2.4.1. Obuhvaća zakrpu od 2.4.0 do 2.4.1
HTTP bez stanja, klijente koji najprije otkrivaju mogućnosti, zastarjele API-je i mjesto na kojem se nalazi proširenje
Tasks.

## Odaberite biblioteku

- **Službeni SDK.** Koristite C# SDK 2.4.1 na .NET SDK-u 10.0.404 (izvršno okruženje 10.0.15),
  s ciljem `net10.0`. C# ima razinu Tier 1 na
  [popisu SDK-ova](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hostiranje, ubrizgavanje ovisnosti i stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: poslužitelji Streamable HTTP
    (`WithHttpTransport` i `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 dolazi u oba paketa.
- **Jedan paket, obje revizije.** Za razliku od Jave, ne postoji zaseban „moderni”
  paket. Reviziju odabirete pomoću `ProtocolVersion` na poslužitelju i
  opcija klijenta.

## Od 2.4.0 do 2.4.1

[Verzija 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
objavljena je 2026-12-04. Riječ je o zakrpi za serijalizaciju, a ne o promjeni protokola. Prikaz
[usporedbe](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
ne zadire u kod za otkrivanje mogućnosti ni pregovaranje klijenta. Tri promjene:

- **Sadržaj s anotacijama
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  U verziji 2.4.0 sadržaj s `annotations` i poveznice na resurse s `icons`
  nisu se mogli serijalizirati. Klijent je dobivao poruku `-32603` „Došlo je do pogreške.” Verzija 2.4.1
  to ispravlja.
- **Svojstva null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Zadane opcije serijalizatora sada zapisuju `null` svojstva koja definira korisnik,
  u `structuredContent` i argumentima alata koje šalju klijenti. Polja protokola
  i dalje izostavljaju članove s vrijednošću null. Poslužitelj Tasks sada uvijek zapisuje `ttlMs`
  (`null` znači neograničeno), a klijent Tasks 2.4.0 ne može čitati
  `"ttlMs": null`. Najprije nadogradite klijente Tasks ili dodijelite spremištu konačno
  `DefaultTimeToLive`.
- **Mediji za uzorkovanje
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Podaci slike i zvuka za uzorkovanje više se ne kodiraju dvaput u Base64.

Nijedna od ovih promjena ne utječe na pozive iz primjera u lekciji. Svaki C# primjer
izrađen s `0 Warning(s)` i `0 Error(s)` uspješno je prošao svoj skup testova na obje
verzije. Provjere ugovora u
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) dokazuju te dvije
ispravke. U verziji 2.4.0 padaju iz očekivanog razloga:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Poslužitelj: HTTP bez stanja zadani je način rada

`HttpServerTransportOptions.SessionMode` zadano je
`HttpServerSessionMode.Stateless` od 2026-07-28 (SEP-2567). `Stateless` je
praktično svojstvo koje obuhvaća `SessionMode`: `Stateless = true` odabire
`HttpServerSessionMode.Stateless`. Primjeri u lekciji izričito ga postavljaju kako bi
namjera bila jasna:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | zahtjevi 2026-07-28 | `initialize` klijente |
| --- | --- | --- |
| `Stateless` (zadani) | Opslužuje se po zahtjevu. Nema `Mcp-Session-Id`; GET, DELETE i `/sse` su isključeni. | Nema sesije; svaki je zahtjev samostalan. |
| `Stateful` | Odbija se s `-32022`, pa klijent s dvije putanje prelazi na stariju verziju. | Uspostavite sesiju. |
| `StatefulForInitializeClients` | Opslužuje se po zahtjevu na istoj krajnjoj točki. | Uspostavite sesiju. Koristite ovo za postupnu migraciju klijenata. |

Način rada bez stanja ne može slati zahtjeve od poslužitelja klijentu. Umjesto toga koristite zahtjeve s više povratnih putovanja
zahtjeve (`input_required`) ; pogledajte
[lekciju 18](../../18-multi-round-trip/README.md). Opcije koje imaju smisla samo
uz sesije, kao što su `IdleTimeout`, `MaxIdleSessionCount`i
`EventStreamStore`, zastarjele su u načinu rada u kojem `MCP9006`.

`McpServerOptions.ProtocolVersion` određuje što poslužitelj prihvaća:

- `null`: svih pet revizija. `initialize` klijenti dobivaju verziju koju zatraže
  ili `2025-11-25`. Klijenti za otkrivanje mogućnosti dobivaju `2026-07-28`.
- `"2026-07-28"`: poslužitelj odbija `initialize`.
- Raniju vrijednost: poslužitelj odbija metapodatke na razini zahtjeva za 2026-07-28.

## Klijent: najprije otkrivanje mogućnosti, zatim pričuvna opcija

`McpClientOptions.ProtocolVersion` upravlja pregovaranjem:

- **`null` (zadano).** Klijent daje prednost verziji 2026-07-28 i ispituje poslužitelj pomoću
  `server/discover`. Ako ispitivanje izazove pogrešku ili istekne vrijeme čekanja, prelazi na pričuvnu opciju
  `initialize` rukovanja i vraća se na verziju koju poslužitelj nudi.
- **`"2026-07-28"`.** Ovo je i zatražena i minimalna verzija.
  Klijent nikad ne prelazi na stariju verziju; umjesto toga javlja `McpException` . Svaki
  zahtjev sadrži `io.modelcontextprotocol/protocolVersion` u `_meta`.
- **Ranija verzija, kao što je `"2025-11-25"`.** Klijent preskače ispitivanje
  i koristi `initialize`.

Ispitivanje čeka `DiscoverProbeTimeout`, zadano je 5 sekundi. Podređeni proces stdio koji se pokreće hladnim startom, kao što je
učitavanje `dotnet` DLL-a na zauzetom agentu za izgradnju može potrajati dulje od toga
. Tada prikvačeni klijent javlja „Poslužitelj ne podržava zatraženu
verziju protokola '2026-07-28'”, a neprikvačeni klijent tiho se vraća na
`initialize`. Povećajte vrijeme čekanja za peere koji se pokreću hladnim startom:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

To se dogodilo tijekom provjere verzije 2.4.1. Dok se istodobno izvodilo nekoliko skupova testova,
testovi SDK klijenta stdio u lekcijama 17 i 18 pali su s tom pogreškom. Pokrenuti
zasebno, oba su skupa testova prošla dva puta.

## Zastarjeli API-ji daju upozorenja tijekom kompilacije

Roots, sampling i logging dijele dijagnostički `MCP9005`. Svaka poruka glasi
„Značajka *je* zastarjela od verzije specifikacije 2026-07-28
i može biti uklonjena u budućoj verziji. Više informacija potražite u SEP-2577.”
Zahvaćeni članovi:

- Roots: `McpClientHandlers.RootsHandler` i `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, oba `McpServer.SampleAsync`
  preopterećenja, `McpServer.AsSamplingChatClient`, i
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Smatrajte svako upozorenje zadatkom za migraciju. Umjesto potiskivanja upozorenja, premjestite zahtjeve od poslužitelja klijentu u
zahtjeve s više povratnih putovanja. Ako morate
zadržati poziv za starije peere, potisnite upozorenje za `MCP9005` samo taj poziv. Potražite i druge
zastarjele API-je: `MCP9004` (zastarjeli SSE), `MCP9006` (samo za sesije
opcije HTTP-a), i `MCP9007` (`AuthorizationRedirectDelegate`; koristite
`AuthorizationCallbackHandler`). Pogledajte
[popis dijagnostičkih poruka](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Primjeri C# u ovom repozitoriju izgrađuju se bez upozorenja, pa nijedan od njih
ne poziva te API-je.

## Tasks je zaseban paket

Proširenje Tasks dolazi u paketu
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Njegov paket ovisi isključivo o `ModelContextProtocol [2.4.1]`, pa nadogradite oba
zajedno. Nije označeno kao eksperimentalno.

- Poslužitelj: `WithTasks(store)` oglašava `io.modelcontextprotocol/tasks` i
  poslužuje `tasks/get`, `tasks/update`, te `tasks/cancel`.
- Klijent: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, te
  `CallToolWithPollingAsync`.

Dvije praznine koje morate sami popuniti:

- `InMemoryMcpTaskStore` ne povezuje zadatak s njegovim pozivateljem.
- Obrađivač `tasks/cancel` potvrđuje zahtjev čak i kad spremište
  ga odbije. Da biste odbili otkazivanje, spremište mora izazvati iznimku.

Uzorak [C# za Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
prikazuje uključivanje, anketiranje, otkazivanje i spremište koje svaki zadatak povezuje s njegovim pozivateljem.

## Pokrenite ga

Koristite .NET SDK 10.0.404 i Python 3.13.17. Testovi Pythona koriste samo
standardnu biblioteku. Svaki blok pokreće se iz korijena repozitorija.

Jezgra bez stanja
([lekcija 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

S više povratnih putovanja
([lekcija 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Testovi provjere rada modula 03 i provjere ugovora SDK-a: izgradite sedam projekata navedenih
u [vodiču za testiranje .NET-a](../../tests/dotnet/README.md), a zatim pokrenite:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

U verziji 2.4.1 očekujte ove rezultate:

- **Izgrađuje se:** `0 Warning(s)` i `0 Error(s)` za svaki projekt.
- **Test protokola za lekciju 17:** `Ran 5 tests` i `OK`.
- **Test transkripta za lekciju 17:** `Ran 1 test` i `OK`. Test ponovno izvodi svih
  devet koraka zajedničkog prijepisa razmjene, od
  `first-request-without-discovery` do `missing-envelope`.
- **Test protokola za lekciju 18:** `Ran 5 tests` i `OK`.
- **Testovi provjere rada:** tri `PASS contract` retka (prikvačenje protokola, izlaz sa strukturom koji dopušta null
  i sadržaj s anotacijama), a zatim
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** pet `PASS` provjera, a zatim
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Te provjere obuhvaćaju otkrivanje mogućnosti, omotnicu zahtjeva i pogreške verzije za svaki zahtjev,
savjete za predmemoriju, rukovatelje vezane uz pozivatelja, zahtjeve s više povratnih putovanja i
proširenje Tasks. Ne obuhvaćaju `subscriptions/listen` ni autorizaciju.

## Pokrenite provjeru sa starim peerom

Samotestiranje migracije [C# za migraciju](../solution/csharp/README.md) pokreće zamrznute
peere Pythona u [`solution/python`](../solution/python/README.md) sa SDK-om
2.4.1. Zapisuje razmjenu i dokazuje koja je revizija pokrenuta. Potreban vam je Python
3.10 ili noviji u vašem `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Očekujte sedam `PASS` provjera, a zatim
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Pokretanje potvrđuje ponašanje klijenta opisano iznad i prikazuje pojedinosti koje ova
kartica inače ne obuhvaća:

- **Svaka pogreška JSON-RPC-a pri ispitivanju uzrokuje povratak na stariju verziju,** uključujući `-32601`,
  `-32602`, `-32000`, i pogrešku dozvole `-32010`. Preko stdio-a
  neprikvačeni klijent šalje `initialize` nakon `-32010`. Omotač laboratorija
  `ConnectAsync` zaustavlja taj `initialize` zahtjev prije nego što stigne do razmjene.
- **HTTP 401 i 403 ne uzrokuju povratak na stariju verziju.** Prikazuju se kao
  `HttpRequestException`, a šalje se samo `server/discover` . Prazan
  HTTP 400 uzrokuje povratak na stariju verziju.
- **Istek vremena čekanja pri ispitivanju šalje `notifications/cancelled`,** a zatim `initialize`.
- **Prikvačeni klijent ipak ispituje poslužitelj,** i zatim javlja `McpException` prije
  `initialize`. Nakon `-32010`, poruka i dalje kaže da poslužitelj „izgleda
  kao da zahtijeva rukovanje initialize”, stoga stvarni uzrok potražite u tragu.
- **Prazan rezultat `{}` otkrivanja mogućnosti izaziva `JsonException`** umjesto povratka na stariju
  verziju.
- **Klijent ne provjerava `structuredContent` u odnosu na `outputSchema`.**
  Provjerite to sami.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->