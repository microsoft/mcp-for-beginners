# C# migračná karta

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Túto kartu použite na prechod partnera C# MCP z revízie 2025-11-25 na
2026-07-28 s oficiálnym C# SDK 2.4.1. Pokrýva vydanie opravy 2.4.0 na 2.4.1,
bezstavový HTTP, klientov, ktorí najprv zisťujú podporované možnosti, zastarané API a miesto, kde sa nachádza rozšírenie
Tasks.

## Vyberte knižnicu

- **Oficiálne SDK.** Použite C# SDK 2.4.1 v .NET SDK 10.0.404 (runtime 10.0.15),
  s cieľom `net10.0`. C# je v úrovni 1 na
  [zozname SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hostovanie, vkladanie závislostí a stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: servery Streamable HTTP
    (`WithHttpTransport` a `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 je súčasťou oboch balíkov.
- **Jeden balík, obe revízie.** Na rozdiel od Javy tu nie je samostatný balík „modern“
  balík. Revíziu vyberiete pomocou `ProtocolVersion` na serveri a
  možností klienta.

## Od 2.4.0 do 2.4.1

[Verzia 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
bola vydaná 2026-12-04. Ide o opravu serializácie, nie o zmenu protokolu. Zobrazenie
[porovnania](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
nezasahuje do zisťovania možností ani do kódu vyjednávania klienta. Tri zmeny:

- **Anotovaný obsah
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  V 2.4.0 sa obsah s `annotations` a odkazy na zdroje s `icons`
  nepodarilo serializovať. Klient dostal `-32603` „Vyskytla sa chyba.“ Verzia 2.4.1
  to opravuje.
- **Vlastnosti s hodnotou null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Predvolené možnosti serializátora teraz zapisujú `null` vlastnosti definované používateľom,
  v `structuredContent` a v argumentoch nástrojov, ktoré odosielajú klienti. Typy protokolu
  naďalej vynechávajú členy s hodnotou null. Server Tasks teraz vždy zapisuje `ttlMs`
  (`null` znamená neobmedzenú hodnotu), a klient Tasks 2.4.0 nedokáže čítať
  `"ttlMs": null`. Najprv aktualizujte klientov Tasks alebo nastavte úložisku konečnú hodnotu
  `DefaultTimeToLive`.
- **Médiá pri vzorkovaní
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Obrazové a zvukové dáta pri vzorkovaní sa už nebudú dvakrát kódovať vo formáte base64.

Žiadna z týchto zmien neovplyvňuje volania použité v ukážkach tejto lekcie. Každá ukážka C# ukážka
zostavená pomocou `0 Warning(s)` a `0 Error(s)` prešla testovacou sadou v oboch
verziách. Kontroly zmluvy v
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) potvrdzujú tieto dve
opravy. Vo verzii 2.4.0 zlyhajú zo správneho dôvodu:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Server: bezstavový HTTP je predvolený

`HttpServerTransportOptions.SessionMode` má predvolené nastavenie
`HttpServerSessionMode.Stateless` od 2026-07-28 (SEP-2567). `Stateless` je
vlastnosť zjednodušujúca používanie `SessionMode`: `Stateless = true` vyberá
`HttpServerSessionMode.Stateless`. Ukážky lekcie ju nastavujú explicitne, aby bol
zámer zrejmý:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | požiadavky 2026-07-28 | `initialize` klientov |
| --- | --- | --- |
| `Stateless` (predvolené) | Obslúži sa každá požiadavka. Bez `Mcp-Session-Id`; GET, DELETE a `/sse` sú vypnuté. | Bez relácie; každá požiadavka je samostatná. |
| `Stateful` | Odmietne sa s `-32022`, takže klient s oboma cestami prejde na náhradnú možnosť. | Získať reláciu. |
| `StatefulForInitializeClients` | Obslúži sa každá požiadavka na tom istom koncovom bode. | Získať reláciu. Použite to na postupnú migráciu klientov. |

Bezstavový režim nedokáže odosielať požiadavky zo servera klientovi. Namiesto toho použite požiadavky s viacerými výmenami
požiadavky (`input_required`) ; pozrite si
[lekciu 18](../../18-multi-round-trip/README.md). Možnosti, ktoré dávajú zmysel iba
pri reláciách, napríklad `IdleTimeout`, `MaxIdleSessionCount`a
`EventStreamStore`, sú v režime `MCP9006`.

`McpServerOptions.ProtocolVersion` určuje, čo server akceptuje:

- `null`: všetkých päť revízií. `initialize` klienti dostanú verziu, ktorú požadujú,
  alebo `2025-11-25`. Klienti, ktorí zisťujú podporované možnosti, dostanú `2026-07-28`.
- `"2026-07-28"`: server odmietne `initialize`.
- Staršia hodnota: server odmietne metadáta na úrovni jednotlivých požiadaviek z 2026-07-28.

## Klient: najprv zisťovanie možností, potom náhradná možnosť

`McpClientOptions.ProtocolVersion` riadi vyjednávanie:

- **`null` (predvolená).** Klient uprednostňuje 2026-07-28 a zisťuje podporu pomocou
  `server/discover`. Ak zisťovanie skončí chybou alebo vyprší jeho časový limit, použije sa náhradná možnosť
  `initialize` dohodnutia a prejde sa na verziu, ktorú server ponúka.
- **`"2026-07-28"`.** Toto je požadovaná aj minimálna verzia.
  Klient nikdy nepoužije náhradnú možnosť; namiesto toho vyhodí chybu `McpException` . Každá
  požiadavka obsahuje `io.modelcontextprotocol/protocolVersion` v `_meta`.
- **Staršia verzia, napríklad `"2025-11-25"`.** Klient preskočí zisťovanie podpory
  a použije `initialize`.

Zisťovanie čaká `DiscoverProbeTimeout`, predvolene 5 sekúnd. Proces
stdio potomka, napríklad `dotnet` načítanie DLL na vyťaženom zostavovacom agente, môže trvať dlhšie
ako tento limit. Pripnutý klient potom vyhodí chybu „Server nepodporuje požadovanú
verziu protokolu '2026-07-28'“ a nepripnutý klient potichu prejde na
`initialize`. Predĺžte časový limit pre partnerov s pomalým spúšťaním:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Stalo sa to pri overovaní verzie 2.4.1. Pri súčasnom spustení viacerých testovacích sád
testy klienta SDK stdio v lekciách 17 a 18 zlyhali s touto chybou. Spustené
samostatne prešli obe testovacie sady dvakrát.

## Zastarané API upozorňujú pri kompilácii

Roots, sampling a logging zdieľajú diagnostické `MCP9005`. Každá správa znie
„Funkcia *funkcia* je zastaraná od verzie špecifikácie 2026-07-28
a v budúcej verzii môže byť odstránená. Ďalšie informácie nájdete v SEP-2577.“
Ovplyvnené členy:

- Roots: `McpClientHandlers.RootsHandler` a `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, obe `McpServer.SampleAsync`
  preťaženia, `McpServer.AsSamplingChatClient`a
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Každé upozornenie považujte za úlohu migrácie. Namiesto potlačenia upozornenia presuňte
požiadavky zo servera klientovi na požiadavky s viacerými výmenami. Ak musíte
zachovať volanie pre starších partnerov, potlačte upozornenie `MCP9005` iba pri danom volaní. Hľadajte aj ďalšie
zastarané API: `MCP9004` (starší SSE), `MCP9006` (iba pre relácie
možnosti HTTP), a `MCP9007` (`AuthorizationRedirectDelegate`; použite
`AuthorizationCallbackHandler`). Pozrite si
[zoznam diagnostických hlásení](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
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
  ju odmietne. Ak má byť zrušenie zamietnuté, úložisko musí vyhodiť výnimku.

Ukážka [C# Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
ukazuje zapnutie, priebežné zisťovanie stavu, zrušenie a úložisko, ktoré každú úlohu priradí jej volajúcemu.

## Spustite ju

Použite .NET SDK 10.0.404 a Python 3.13.17. Testy Pythonu používajú iba
štandardnú knižnicu. Každý blok sa spúšťa z koreňového adresára úložiska.

Základ bezstavového režimu
([lekcia 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Viacnásobná výmena
([lekcia 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Dymové testy modulu 03 a kontroly zmluvy SDK: zostavte sedem projektov uvedených
v [sprievodcovi testovaním .NET](../../tests/dotnet/README.md), potom spustite:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Vo verzii 2.4.1 očakávajte tieto výsledky:

- **Zostaví sa:** `0 Warning(s)` a `0 Error(s)` pre každý projekt.
- **Test protokolu lekcie 17:** `Ran 5 tests` a `OK`.
- **test prepisu lekcie 17:** `Ran 1 test` a `OK`. Test prehrá všetkých
  deväť krokov spoločného prenosového prepisu, od
  `first-request-without-discovery` po `missing-envelope`.
- **Test protokolu lekcie 18:** `Ran 5 tests` a `OK`.
- **Dymové testy:** tri `PASS contract` riadky (pripnutie protokolu, štruktúrovaný výstup s hodnotou null
  a anotovaný obsah), potom
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** päť `PASS` kontrol, potom
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Tieto kontroly pokrývajú zisťovanie možností, obálku jednotlivých požiadaviek a chyby verzií,
indície vyrovnávacej pamäte, obslužné prvky viazané na volajúceho, požiadavky s viacerými výmenami a
rozšírenie. Nepokrývajú `subscriptions/listen` ani autorizáciu.

## Spustite test so starým partnerom

Test [C# vlastnej kontroly migrácie](../solution/csharp/README.md) spúšťa zmrazených partnerov
Pythonu v [`solution/python`](../solution/python/README.md) s SDK
2.4.1. Zaznamenáva prenos a dokazuje, ktorá revízia sa použila. Potrebujete Python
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

- **Po každej chybe JSON-RPC pri zisťovaní podpory sa použije náhradná možnosť,** vrátane `-32601`,
  `-32602`, `-32000`, ako aj chyby oprávnení `-32010`. Cez stdio nepripnutý
  klient odošle `initialize` po `-32010`. Obal laboratória
  `ConnectAsync` túto požiadavku zastaví `initialize` skôr, než sa dostane na prenosovú vrstvu.
- **Pri HTTP 401 a 403 sa náhradná možnosť nepoužije.** Zobrazia sa ako
  `HttpRequestException`, a odošle sa iba `server/discover` . Prázdna odpoveď
  HTTP 400 spôsobí použitie náhradnej možnosti.
- **Po vypršaní časového limitu zisťovania podpory sa odošle `notifications/cancelled`,** a potom `initialize`.
- **Pripnutý klient aj tak zisťuje podporu,** a potom vyhodí chybu `McpException` pred
  `initialize`. Po `-32010`, správa stále hovorí, že server „zrejme vyžaduje
  handshake initialize“, preto si skutočnú príčinu pozrite v trasovaní.
- **Prázdny výsledok `{}` zisťovania podpory vyvolá chybu `JsonException`** namiesto použitia náhradnej možnosti
  .
- **Klient neoveruje `structuredContent` voči `outputSchema`.**
  Overte to sami.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->