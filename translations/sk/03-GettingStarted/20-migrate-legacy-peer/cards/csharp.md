# C# migračná karta

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pomocou tejto karty môžete migrovať partnera C# MCP z revízie 2025-11-25 na
2026-07-28 pomocou oficiálneho C# SDK 2.4.1. Zahŕňa opravu medzi verziami 2.4.0 a 2.4.1
záplatu, bezstavové HTTP, klientov, ktorí najprv zisťujú podporu, zastarané API a umiestnenie rozšírenia
Tasks.

## Vyberte knižnicu

- **Oficiálne SDK.** Použite C# SDK 2.4.1 v .NET SDK 10.0.404 (runtime 10.0.15),
  s cieľom `net10.0`. C# je úrovne 1 v
  [zozname SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hostovanie, vkladanie závislostí a stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: servery Streamable HTTP
    (`WithHttpTransport` a `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 je súčasťou oboch balíkov.
- **Jeden balík, obe revízie.** Na rozdiel od Javy neexistuje samostatný „moderný“
  balík. Revíziu vyberiete pomocou `ProtocolVersion` na serveri a
  možností klienta.

## Od verzie 2.4.0 po 2.4.1

[Verzia 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
bola vydaná 2026-12-04. Ide o opravu serializácie, nie o zmenu protokolu. Zobrazenie
[porovnania](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
nezasahuje do zisťovania podpory ani vyjednávania klienta. Tri zmeny:

- **Obsah s anotáciami
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  Vo verzii 2.4.0 sa obsah s `annotations` a odkazy na zdroje s `icons`
  nedali serializovať. Klient dostal správu `-32603` „Vyskytla sa chyba.“ Verzia 2.4.1
  to opravuje.
- **Vlastnosti s hodnotou null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Predvolené možnosti serializátora teraz zapisujú `null` používateľom definované vlastnosti,
  v `structuredContent` aj v argumentoch nástrojov odosielaných klientmi. Typy protokolu
  naďalej vynechávajú členy s hodnotou null. Server Tasks teraz vždy zapisuje `ttlMs`
  (`null` znamená neobmedzenú hodnotu), a klient Tasks 2.4.0 nedokáže prečítať
  `"ttlMs": null`. Najprv aktualizujte klientov Tasks alebo nastavte úložisku konečnú hodnotu
  `DefaultTimeToLive`.
- **Médiá pri vzorkovaní
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Obrazové a zvukové údaje pri vzorkovaní sa už nekódujú dvakrát vo formáte base64.

Žiadna z týchto zmien neovplyvňuje volania použité v ukážkach tejto lekcie. Každá ukážka C# ukážka
zostavená pomocou `0 Warning(s)` a `0 Error(s)` a úspešne prešla svojou testovacou sadou v oboch
verziách. Kontroly kontraktu v
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) dokazujú tieto dve
opravy. Vo verzii 2.4.0 zlyhajú zo správneho dôvodu:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Server: bezstavové HTTP je predvolené

`HttpServerTransportOptions.SessionMode` predvolene používa
`HttpServerSessionMode.Stateless` od 2026-07-28 (SEP-2567). `Stateless` je
pomocná vlastnosť nad `SessionMode`: `Stateless = true` vyberá
`HttpServerSessionMode.Stateless`. Ukážky lekcie ju nastavujú explicitne, aby bol
zámer zrejmý:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | požiadavky 2026-07-28 | `initialize` klienti |
| --- | --- | --- |
| `Stateless` (predvolené) | Obsluhuje sa pre každú požiadavku. Bez `Mcp-Session-Id`; GET, DELETE a `/sse` sú vypnuté. | Bez relácie; každá požiadavka je samostatná. |
| `Stateful` | Odmietnuté s `-32022`, takže klient s oboma možnosťami prejde na nižšiu verziu. | Získať reláciu. |
| `StatefulForInitializeClients` | Obsluhuje sa pre každú požiadavku na rovnakom koncovom bode. | Získať reláciu. Použite to na postupnú migráciu klientov. |

Bezstavový režim nedokáže odosielať požiadavky zo servera klientovi. Namiesto toho použite viacnásobné
požiadavky (`input_required`) ; pozrite si
[lekciu 18](../../18-multi-round-trip/README.md). Možnosti, ktoré majú zmysel iba
pri reláciách, napríklad `IdleTimeout`, `MaxIdleSessionCount`a
`EventStreamStore`, sú v režime `MCP9006`.

`McpServerOptions.ProtocolVersion` určuje, čo server prijíma:

- `null`: všetkých päť revízií. `initialize` klienti dostanú požadovanú verziu
  alebo `2025-11-25`. Klienti zisťujúci podporu dostanú `2026-07-28`.
- `"2026-07-28"`: server odmietne `initialize`.
- Skoršiu hodnotu: server odmietne metadáta požiadavky 2026-07-28.

## Klient: najprv zisťovanie podpory, potom náhradná možnosť

`McpClientOptions.ProtocolVersion` riadi vyjednávanie:

- **`null` (predvolená).** Klient uprednostňuje 2026-07-28 a zisťuje podporu pomocou
  `server/discover`. Ak zisťovanie zlyhá alebo vyprší jeho časový limit, prejde späť na
  `initialize` handshake a prejde na verziu, ktorú server ponúka.
- **`"2026-07-28"`.** Toto je zároveň požadovaná aj minimálna verzia.
  Klient nikdy neprechádza na nižšiu verziu; namiesto toho vyvolá `McpException` . Každá
  požiadavka obsahuje `io.modelcontextprotocol/protocolVersion` v `_meta`.
- **Skoršia verzia, napríklad `"2025-11-25"`.** Klient preskočí zisťovanie podpory
  a použije `initialize`.

Zisťovanie podpory čaká `DiscoverProbeTimeout`, predvolene 5 sekúnd. Proces
stdio spustený pri studenom štarte, napríklad `dotnet` načítavajúci DLL na vyťaženom zostavovacom agentovi, môže tento čas prekročiť
ho. Pripnutý klient potom vyvolá chybu „Server nepodporuje požadovanú
verziu protokolu '2026-07-28'“ a nepripnutý klient potichu prejde späť na
`initialize`. Predĺžte časový limit pre partnerov spúšťaných pri studenom štarte:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Stalo sa to pri overovaní verzie 2.4.1. Keď naraz bežalo niekoľko testovacích sád,
testy klienta SDK stdio v lekciách 17 a 18 zlyhali s touto chybou. Spustené
samostatne prešli obe testovacie sady dvakrát.

## Zastarané API vydáva upozornenia pri kompilácii

Roots, sampling a logging zdieľajú diagnostický `MCP9005`. Každá správa znie
„Funkcia *funkcia* je zastaraná od verzie špecifikácie 2026-07-28
a v budúcej verzii môže byť odstránená. Ďalšie informácie nájdete v SEP-2577.“
Ovplyvnené členy:

- Roots: `McpClientHandlers.RootsHandler` a `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, obe `McpServer.SampleAsync`
  preťaženia, `McpServer.AsSamplingChatClient`a
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Každé upozornenie považujte za úlohu migrácie. Požiadavky zo servera klientovi nahraďte
viacnásobnými požiadavkami namiesto potlačenia upozornenia. Ak musíte
ponechať volanie pre starších partnerov, potlačte upozornenie `MCP9005` iba v okolí daného volania. Ďalšie
zastarané API, ktoré treba vyhľadať: `MCP9004` (staršie SSE), `MCP9006` (iba pre relácie
možnosti HTTP), a `MCP9007` (`AuthorizationRedirectDelegate`; použite
`AuthorizationCallbackHandler`). Pozrite si
[zoznam diagnostických správ](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Ukážky C# v tomto úložisku sa zostavujú bez upozornení, takže žiadna z nich
tieto API nevolá.

## Tasks je samostatný balík

Rozšírenie Tasks sa dodáva ako
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Jeho balík závisí presne od `ModelContextProtocol [2.4.1]`, preto aktualizujte oba
súčasne. Nie je označené ako experimentálne.

- Server: `WithTasks(store)` inzeruje `io.modelcontextprotocol/tasks` a
  obsluhuje `tasks/get`, `tasks/update`, a `tasks/cancel`.
- Klient: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, a
  `CallToolWithPollingAsync`.

Dve medzery, ktoré musíte vyriešiť sami:

- `InMemoryMcpTaskStore` nepriraďuje úlohu jej volajúcemu.
- Obslužná rutina `tasks/cancel` potvrdí požiadavku, aj keď úložisko
  ju odmietne. Ak chcete zrušenie zamietnuť, úložisko musí vyvolať výnimku.

Ukážka [C# Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
ukazuje explicitné zapnutie, dopytovanie, zrušenie a úložisko, ktoré priraďuje každú úlohu jej volajúcemu.

## Spustenie

Použite .NET SDK 10.0.404 a Python 3.13.17. Testy Pythonu používajú iba
štandardnú knižnicu. Každý blok sa spúšťa z koreňového adresára úložiska.

Bezstavové jadro
([lekcia 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Viacnásobné požiadavky
([lekcia 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Dymové testy modulu 03 a kontroly kontraktu SDK: zostavte sedem projektov uvedených
v [príručke k testovaniu .NET](../../tests/dotnet/README.md), potom spustite:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Vo verzii 2.4.1 očakávajte tieto výsledky:

- **Zostaví:** `0 Warning(s)` a `0 Error(s)` pre každý projekt.
- **Test protokolu lekcie 17:** `Ran 5 tests` a `OK`.
- **test prepisu lekcie 17:** `Ran 1 test` a `OK`. Test prehráva všetkých
  deväť krokov zdieľaného prepisu komunikácie, od
  `first-request-without-discovery` po `missing-envelope`.
- **Test protokolu lekcie 18:** `Ran 5 tests` a `OK`.
- **Dymové testy:** tri `PASS contract` riadky (pripnutie protokolu, štruktúrovaný výstup s možnosťou null
  a obsah s anotáciami), potom
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** päť `PASS` kontrol, potom
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Tieto kontroly pokrývajú zisťovanie podpory, obálku požiadavky a chyby verzie,
rady pre vyrovnávaciu pamäť, identifikátory viazané na volajúceho, viacnásobné požiadavky a
rozšírenie Tasks. Nepokrývajú `subscriptions/listen` ani autorizáciu.

## Spustite test so starým partnerom

Samotest migrácie [C# riadi](../solution/csharp/README.md) zmrazené
partnery Pythonu v [`solution/python`](../solution/python/README.md) so SDK
2.4.1. Zaznamenáva komunikáciu a dokazuje, ktorá revízia sa spustila. Potrebujete Python
3.10 alebo novší vo svojom `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Očakávajte sedem `PASS` kontrol, potom
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Spustenie potvrdzuje správanie klienta opísané vyššie a ukazuje podrobnosti, ktoré táto
karta inak nepokrýva:

- **Pri každej chybe JSON-RPC počas zisťovania podpory sa prejde na nižšiu verziu,** vrátane `-32601`,
  `-32602`, `-32000`a chyby oprávnení `-32010`. Pri komunikácii cez stdio
  nepripnutý klient odošle `initialize` po `-32010`. Obal laboratória
  `ConnectAsync` túto požiadavku zastaví `initialize` skôr, ako sa odošle po komunikačnom kanáli.
- **Chyby HTTP 401 a 403 nespôsobia prechod na nižšiu verziu.** Zobrazia sa ako
  `HttpRequestException`, pričom sa odošle iba `server/discover` . Prázdna
  odpoveď HTTP 400 spôsobí prechod na nižšiu verziu.
- **Po vypršaní časového limitu zisťovania podpory sa odošle `notifications/cancelled`,** a potom `initialize`.
- **Pripnutý klient aj tak zisťuje podporu,** a potom vyvolá chybu `McpException` pred
  `initialize`. Po `-32010`, správa stále uvádza, že server „zrejme
  vyžaduje handshake inicializácie“, preto si skutočnú príčinu overte v trasovaní.
- **Prázdny `{}` výsledok zisťovania podpory vyvolá chybu `JsonException`** namiesto prechodu na nižšiu verziu
  .
- **Klient neoveruje `structuredContent` voči `outputSchema`.**
  Overte si to sami.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->