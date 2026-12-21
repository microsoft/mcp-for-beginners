# C# kartica za migracijo

> Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

S to kartico lahko C# vrstnika MCP premaknete z revizije 2025-11-25 na
2026-07-28 z uradnim C# SDK 2.4.1. Zajema popravek 2.4.0 na 2.4.1
brez sprememb različice, brezstanjni HTTP, odjemalce, ki najprej odkrijejo zmogljivosti, zastarele API-je in mesto, kjer
je razširitev Tasks.

## Izberite knjižnico

- **Uradni SDK.** Uporabite C# SDK 2.4.1 v .NET SDK 10.0.404 (izvajalno okolje 10.0.15),
  z uporabo ciljnega okolja `net10.0`. C# je v
  [seznamu SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: gostovanje, vbrizgavanje odvisnosti in stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: strežniki Streamable HTTP
    (`WithHttpTransport` in `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 je na voljo v obeh paketih.
- **En paket, obe reviziji.** V nasprotju z Javo ni ločenega »modernega«
  paketa. Revizijo izberete z možnostjo `ProtocolVersion` na strežniku in z možnostmi
  odjemalca.

## Od 2.4.0 do 2.4.1

[Različica 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
je izšla 2026-12-04. Gre za popravek serializacije, ne za spremembo protokola. Pogled
[primerjave](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
ne posega v odkrivanje zmogljivosti ali pogajanje odjemalca. Tri spremembe:

- **Označena vsebina
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  V 2.4.0 se vsebina z `annotations` in povezave do virov z `icons`
  niso serializirale. Odjemalec je prejel `-32603` »Prišlo je do napake.« Različica 2.4.1
  to odpravi.
- **Lastnosti z vrednostjo null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Privzete možnosti serializatorja zdaj zapisujejo `null` uporabniško določene lastnosti,
  v `structuredContent` in v argumentih orodij, ki jih pošiljajo odjemalci. Vrste
  protokola še vedno izpuščajo člane z vrednostjo null. Strežnik Tasks zdaj vedno zapiše `ttlMs`
  (`null` pomeni neomejeno), odjemalec Tasks 2.4.0 pa ne more prebrati
  `"ttlMs": null`. Najprej nadgradite odjemalce Tasks ali pa shrambi določite končno vrednost
  `DefaultTimeToLive`.
- **Predstavnostni podatki vzorčenja
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Podatki slik in zvoka pri vzorčenju niso več dvakrat kodirani v base64.

Nobena od teh sprememb ne vpliva na klice, ki jih uporablja vzorec v lekciji. Vsak vzorec C# vzorčni program
je bil zgrajen z `0 Warning(s)` in `0 Error(s)` ter uspešno prestal preizkuse v obeh
različicah. Pogodbeni preizkusi v
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) dokazujejo oba
popravka. V 2.4.0 odpovejo iz pravega razloga:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Strežnik: brezstanjni HTTP je privzeta možnost

`HttpServerTransportOptions.SessionMode` je privzeto nastavljen na
`HttpServerSessionMode.Stateless` od 2026-07-28 (SEP-2567). `Stateless` je
priročna lastnost za `SessionMode`: `Stateless = true` izbere
`HttpServerSessionMode.Stateless`. Vzorčni programi v lekciji to nastavijo izrecno, da je
namen jasen:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | zahteve 2026-07-28 | `initialize` odjemalcem |
| --- | --- | --- |
| `Stateless` (privzeta vrednost) | Obravnava se na zahtevo. Brez `Mcp-Session-Id`; GET, DELETE in `/sse` so izklopljeni. | Brez seje; vsaka zahteva je samostojna. |
| `Stateful` | Zavrnjeno z `-32022`, zato odjemalec z dvojno potjo preklopi na starejšo možnost. | Vzpostavite sejo. |
| `StatefulForInitializeClients` | Obravnava se na zahtevo na isti končni točki. | Vzpostavite sejo. To uporabite za postopno migracijo odjemalcev. |

Brezstanjni način ne more pošiljati zahtev od strežnika do odjemalca. Namesto tega uporabite zahteve z več krožnimi izmenjavami
zahteve (`input_required`) namesto tega; glejte
[lekcijo 18](../../18-multi-round-trip/README.md). Možnosti, ki so smiselne samo
pri sejah, kot sta `IdleTimeout`, `MaxIdleSessionCount`in
`EventStreamStore`, so v načinu `MCP9006`.

`McpServerOptions.ProtocolVersion` določa, kaj strežnik sprejema:

- `null`: vseh pet revizij. `initialize` odjemalci prejmejo različico, ki jo zahtevajo,
  ali `2025-11-25`. Odjemalci za odkrivanje zmogljivosti prejmejo `2026-07-28`.
- `"2026-07-28"`: strežnik zavrne `initialize`.
- Starejšo vrednost: strežnik zavrne metapodatke na zahtevo za 2026-07-28.

## Odjemalec: najprej odkrivanje, nato nadomestna možnost

`McpClientOptions.ProtocolVersion` upravlja pogajanje:

- **`null` (privzeta vrednost).** Odjemalec daje prednost 2026-07-28 in preveri podporo z
  `server/discover`. Če preverjanje sproži napako ali poteče časovna omejitev, uporabi
  `initialize` začetno izmenjavo in preklopi na različico, ki jo ponuja strežnik.
- **`"2026-07-28"`.** To je hkrati zahtevana in najnižja različica.
  Odjemalec nikoli ne uporabi starejše različice; namesto tega sproži izjemo `McpException` . Vsaka
  zahteva vsebuje `io.modelcontextprotocol/protocolVersion` v `_meta`.
- **Starejša različica, na primer `"2025-11-25"`.** Odjemalec preskoči preverjanje podpore
  in uporabi `initialize`.

Preverjanje podpore čaka `DiscoverProbeTimeout`, privzeto 5 sekund. Proces stdio, ki se zažene počasi, na primer
stdio podrejeni proces, kot je `dotnet` nalaganje DLL-ja v zasedenem gradbenem agentu, lahko prekorači
to omejitev. Pripeti odjemalec nato sproži izjemo »Strežnik ne podpira zahtevane
različice protokola '2026-07-28'«, nepripeti odjemalec pa tiho preklopi na
`initialize`. Za procese, ki se počasi zaganjajo, podaljšajte časovno omejitev:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

To se je zgodilo med preverjanjem različice 2.4.1. Ko se je hkrati izvajalo več zbirk preizkusov,
so preizkusi odjemalca SDK stdio v lekcijah 17 in 18 odpovedali s to napako. Ob samostojnem zagonu
sta obe zbirki preizkusov dvakrat uspešno prestali preizkuse.

## Zastareli API-ji opozorijo ob prevajanju

Roots, sampling in logging si delijo diagnostiko `MCP9005`. Vsako sporočilo se glasi
»Funkcija *je* zastarela od različice specifikacije 2026-07-28
in bo morda odstranjena v prihodnji različici. Za več informacij glejte SEP-2577.«
Prizadeti člani:

- Roots: `McpClientHandlers.RootsHandler` in `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, oba `McpServer.SampleAsync`
  preobremenjena podpisa, `McpServer.AsSamplingChatClient`in
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Vsako opozorilo obravnavajte kot nalogo za migracijo. Zahteve od strežnika do odjemalca nadomestite z
zahtevami z več krožnimi izmenjavami, namesto da opozorilo prezrete. Če morate
klic ohraniti za starejše vrstnike, opozorilo onemogočite z `MCP9005` samo okoli tega klica. Poiščite tudi druge
zastarele API-je, kot so: `MCP9004` (stari SSE), `MCP9006` (samo za seje
možnosti HTTP), in `MCP9007` (`AuthorizationRedirectDelegate`; uporabite
`AuthorizationCallbackHandler`). Glejte
[seznam diagnostike](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Vzorčni programi C# v tem repozitoriju se zgradijo brez opozoril, zato nobeden od njih
ne kliče teh API-jev.

## Tasks je ločen paket

Razširitev Tasks je na voljo kot
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Njen paket je odvisen natanko od `ModelContextProtocol [2.4.1]`, zato nadgradite oba
skupaj. Ni označena kot eksperimentalna.

- Strežnik: `WithTasks(store)` oglašuje `io.modelcontextprotocol/tasks` in
  streže `tasks/get`, `tasks/update`, ter `tasks/cancel`.
- Odjemalec: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, ter
  `CallToolWithPollingAsync`.

Dve pomanjkljivosti morate odpraviti sami:

- `InMemoryMcpTaskStore` ne poveže opravila z njegovim klicateljem.
- Obravnavalnik `tasks/cancel` zahtevo potrdi tudi, kadar shramba
  zavrne. Če želite preklic zavrniti, mora shramba sprožiti izjemo.

Vzorec [C# za Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
prikazuje izrecno omogočanje, preverjanje stanja, preklic in shrambo, ki vsako opravilo poveže z njegovim klicateljem.

## Zaženite ga

Uporabite .NET SDK 10.0.404 in Python 3.13.17. Preizkusi Pythona uporabljajo samo
standardno knjižnico. Vsak blok zaženite v korenski mapi repozitorija.

Brezstanjno jedro
([lekcija 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Več krožnih izmenjav
([lekcija 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Dimni preizkusi modula 03 in pogodbeni preizkusi SDK-ja: zgradite sedem projektov, navedenih
v [priročniku za preizkušanje .NET](../../tests/dotnet/README.md), nato zaženite:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Pričakovani rezultati za 2.4.1:

- **Zgradi:** `0 Warning(s)` in `0 Error(s)` za vsak projekt.
- **Preizkus protokola za lekcijo 17:** `Ran 5 tests` in `OK`.
- **preizkus prepisa za lekcijo 17:** `Ran 1 test` in `OK`. Preizkus predvaja vseh
  devet korakov skupnega prepisa komunikacije, od
  `first-request-without-discovery` do `missing-envelope`.
- **preizkus protokola za lekcijo 18:** `Ran 5 tests` in `OK`.
- **dimni preizkusi:** tri `PASS contract` vrstice (pripenjanje protokola, strukturirani izhod z vrednostjo null
  in označena vsebina), nato
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** pet `PASS` preverjanj, nato
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Ti preizkusi pokrivajo odkrivanje zmogljivosti, ovojnico posamezne zahteve in napake različic,
namige predpomnilnika, ročaje, vezane na klicatelja, zahteve z več krožnimi izmenjavami in
razširitev Tasks. Ne pokrivajo `subscriptions/listen` ali avtorizacije.

## Preizkusite komunikacijo s starejšim vrstnikom

Samopreizkus migracije za [C# za migracijo](../solution/csharp/README.md) uporabi zamrznjene
vrstnike Python v [`solution/python`](../solution/python/README.md) s SDK-jem
2.4.1. Zabeleži komunikacijo in dokaže, katera revizija se je izvedla. Potrebujete Python
3.10 ali novejšo različico v svojem `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Pričakujte sedem `PASS` preverjanj, nato
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Zagon potrdi zgoraj opisano vedenje odjemalca in pokaže podrobnosti, ki jih ta
kartica sicer ne obravnava:

- **Vsaka napaka JSON-RPC pri preverjanju podpore povzroči preklop na starejšo različico,,** vključno z `-32601`,
  `-32602`, `-32000`, in napako dovoljenja `-32010`. Prek stdio
  nepripeti odjemalec pošlje `initialize` po `-32010`. Ovojnica v laboratoriju
  `ConnectAsync` to zaustavi `initialize` preden doseže žično povezavo.
- **Napaki HTTP 401 in 403 ne povzročita preklopa na starejšo različico.** Prikažeta se kot
  `HttpRequestException`, pošlje pa se samo `server/discover` . Prazen
  HTTP 400 povzroči preklop na starejšo različico.
- **Ob časovni omejitvi preverjanja podpore se pošlje `notifications/cancelled`,** nato pa `initialize`.
- **Pripeti odjemalec še vedno preveri podporo,** in nato sproži izjemo `McpException` pred
  `initialize`. Po `-32010`, sporočilo še vedno pravi, da strežnik »očitno zahteva začetno izmenjavo«,
  zato za ugotovitev pravega vzroka preglejte sled.
- **Prazen `{}` rezultat odkrivanja sproži izjemo `JsonException`** namesto preklopa na starejšo različico
  .
- **Odjemalec ne preverja veljavnosti `structuredContent` glede na `outputSchema`.**
  Preverite ga sami.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->