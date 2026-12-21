# C# migrační karta

> Tato lekce se zaměřuje na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tuto kartu použijte k migraci partnera MCP v jazyce C# z revize 2025-11-25 na verzi
2026-07-28 s oficiálním C# SDK 2.4.1. Pokrývá opravnou aktualizaci z verze 2.4.0 na 2.4.1,
bezstavové HTTP, klienty s prvotním zjišťováním, zastaralá API a umístění rozšíření
Tasks.

## Vyberte knihovnu

- **Oficiální SDK.** Použijte C# SDK 2.4.1 v .NET SDK 10.0.404 (a runtime 10.0.15),
  s cílovou platformou `net10.0`. C# je na
  [seznamu SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hostování, vkládání závislostí a stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: servery Streamable HTTP
    (`WithHttpTransport` a `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 je součástí obou balíčků.
- **Jeden balíček, obě revize.** Na rozdíl od Javy neexistuje samostatný „moderní“
  balíček. Revizi vyberete pomocí `ProtocolVersion` na serveru a
  možností klienta.

## Z verze 2.4.0 na 2.4.1

[Verze 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
byla vydána 4. 12. 2026. Jde o opravu serializace, nikoli o změnu protokolu. Zobrazení
[porovnání](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
nezasahuje do kódu zjišťování ani vyjednávání klienta. Tři změny:

- **Obsah s anotacemi
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  Ve verzi 2.4.0 se obsah s `annotations` a odkazy na zdroje s `icons`
  nepodařilo serializovat. Klient obdržel zprávu `-32603` „Došlo k chybě.“ Verze 2.4.1
  to opravuje.
- **Vlastnosti null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Výchozí možnosti serializátoru nyní zapisují `null` uživatelsky definované vlastnosti,
  v `structuredContent` a také v argumentech nástrojů, které klienti odesílají. Typy
  protokolu nadále vynechávají členy s hodnotou null. Server Tasks nyní vždy zapíše `ttlMs`
  (`null` znamená neomezenou hodnotu), a klient Tasks verze 2.4.0 nedokáže přečíst
  `"ttlMs": null`. Nejprve aktualizujte klienty Tasks, nebo úložišti nastavte konečnou hodnotu
  `DefaultTimeToLive`.
- **Média při vzorkování
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Data obrázků a zvuku při vzorkování se již nekódují do base64 dvakrát.

Žádná z těchto změn neovlivňuje volání použitá v ukázkách lekce. Každá ukázka v C# ukázka
sestavená pomocí `0 Warning(s)` a `0 Error(s)` prošla svou sadou testů v obou
verzích. Kontroly kontraktu v
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) dokazují obě
opravy. Ve verzi 2.4.0 selhávají ze správného důvodu:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Server: bezstavové HTTP je výchozí

`HttpServerTransportOptions.SessionMode` má ve výchozím nastavení hodnotu
`HttpServerSessionMode.Stateless` od 28. 7. 2026 (SEP-2567). `Stateless` je
vlastnost pro pohodlnější použití nad `SessionMode`: `Stateless = true` vybírá
`HttpServerSessionMode.Stateless`. Ukázky v lekci tuto hodnotu nastavují výslovně, aby byl
záměr zřejmý:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | požadavky z 28. 7. 2026 | `initialize` klienti |
| --- | --- | --- |
| `Stateless` (výchozí) | Zpracovává se podle požadavku. Bez `Mcp-Session-Id`; GET, DELETE a `/sse` jsou vypnuté. | Bez relace; každý požadavek je samostatný. |
| `Stateful` | Odmítnuto s `-32022`, takže klient s oběma cestami přejde na záložní možnost. | Získá relaci. |
| `StatefulForInitializeClients` | Zpracovává se podle požadavku na stejném koncovém bodě. | Získá relaci. Tímto způsobem můžete klienty migrovat postupně. |

Bezstavový režim nemůže odesílat požadavky ze serveru klientovi. Místo toho použijte
požadavky (`input_required`) s více koly; viz
[lekce 18](../../18-multi-round-trip/README.md). Možnosti, které dávají
smysl pouze u relací, například `IdleTimeout`, `MaxIdleSessionCount`a
`EventStreamStore`, jsou v režimu `MCP9006`.

`McpServerOptions.ProtocolVersion` určuje, co server přijímá:

- `null`: všech pět revizí. `initialize` klienti dostanou verzi, o kterou požádají
  , nebo `2025-11-25`. Klienti využívající zjišťování dostanou `2026-07-28`.
- `"2026-07-28"`: server odmítne `initialize`.
- Starší hodnota: server odmítá metadata požadavků verze 2026-07-28.

## Klient: nejprve zjišťování, potom záložní postup

`McpClientOptions.ProtocolVersion` řídí vyjednávání:

- **`null` (výchozí).** Klient upřednostňuje verzi 2026-07-28 a provede sondu pomocí
  `server/discover`. Pokud sonda skončí chybou nebo vyprší její časový limit, přejde na
  `initialize` handshake a přejde na nižší verzi, kterou server nabízí.
- **`"2026-07-28"`.** Jde o požadovanou i minimální verzi.
  Klient nikdy nepřejde na záložní verzi; místo toho vyvolá `McpException` . Každý
  požadavek obsahuje `io.modelcontextprotocol/protocolVersion` v `_meta`.
- **například starší verzi `"2025-11-25"`.** Klient sondu vynechá
  a použije `initialize`.

Sonda čeká `DiscoverProbeTimeout`, výchozí hodnota je 5 sekund. Potomek stdio se studeným startem,
například `dotnet` načítání DLL na vytíženém sestavovacím agentovi, může tento limit překročit
. Připnutý klient pak vyvolá chybu „Server nepodporuje požadovanou
verzi protokolu '2026-07-28'“ a nepřipnutý klient tiše přejde na verzi
`initialize`. U partnerů se studeným startem prodlužte časový limit:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

K tomu došlo při ověřování verze 2.4.1. Když běželo několik sad najednou,
testy klienta SDK stdio v lekcích 17 a 18 skončily touto chybou. Při samostatném
spuštění obě sady prošly dvakrát.

## Zastaralá API vydávají upozornění při kompilaci

Roots, sampling a logging sdílejí diagnostický `MCP9005`. Každá zpráva zní
„Funkce *je* zastaralá od verze specifikace 2026-07-28
a v budoucí verzi může být odebrána. Další informace najdete v SEP-2577.“
Dotčené členy:

- Roots: `McpClientHandlers.RootsHandler` a `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, obě `McpServer.SampleAsync`
  přetížené varianty, `McpServer.AsSamplingChatClient`a
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Považujte každé upozornění za úkol k migraci. Namísto potlačení upozornění přejděte u
požadavků ze serveru klientovi na požadavky s více koly. Pokud musíte
kvůli starším partnerům volání zachovat, potlačte `MCP9005` pouze u tohoto volání. Další
zastaralá API, která je třeba hledat: `MCP9004` (starší SSE), `MCP9006` (pouze pro relace
možnosti HTTP), a `MCP9007` (`AuthorizationRedirectDelegate`; použijte
`AuthorizationCallbackHandler`). Viz
[seznam diagnostických zpráv](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Ukázky v C# v tomto úložišti se sestavují bez upozornění, takže žádná z nich
tato API nevolá.

## Tasks je samostatný balíček

Rozšíření Tasks se dodává jako
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Jeho balíček závisí přesně na `ModelContextProtocol [2.4.1]`, proto aktualizujte oba
současně. Není označeno jako experimentální.

- Server: `WithTasks(store)` inzeruje `io.modelcontextprotocol/tasks` a
  obsluhuje `tasks/get`, `tasks/update`, a `tasks/cancel`.
- Klient: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, a
  `CallToolWithPollingAsync`.

Dvě mezery, které musíte vyřešit sami:

- `InMemoryMcpTaskStore` nepřiřazuje úlohu volajícímu.
- Obslužná rutina `tasks/cancel` potvrdí požadavek i v případě, že úložiště
  jej odmítne. Chcete-li zrušení odmítnout, úložiště musí vyvolat výjimku.

Ukázka [v C# Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
ukazuje výslovné zapnutí, dotazování, zrušení a úložiště, které přiřazuje každou úlohu jejímu volajícímu.

## Spuštění

Použijte .NET SDK 10.0.404 a Python 3.13.17. Testy Pythonu používají pouze
standardní knihovnu. Každý blok spouštějte z kořene úložiště.

Základní bezstavový režim
([lekce 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Více kol
([lekce 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Testy kouřovou zkouškou modulu 03 a kontroly kontraktu SDK: sestavte sedm projektů uvedených
v [průvodci testováním .NET](../../tests/dotnet/README.md), potom spusťte:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Ve verzi 2.4.1 očekávejte tyto výsledky:

- **Sestaví se:** `0 Warning(s)` a `0 Error(s)` pro každý projekt.
- **Test protokolu lekce 17:** `Ran 5 tests` a `OK`.
- **test přepisu lekce 17:** `Ran 1 test` a `OK`. Test znovu přehraje všech
  devět kroků sdíleného přepisu komunikace, od
  `first-request-without-discovery` po `missing-envelope`.
- **Test protokolu lekce 18:** `Ran 5 tests` a `OK`.
- **Testy kouřovou zkouškou:** tři `PASS contract` řádky (připnutí protokolu, strukturovaný výstup s možností null
  a obsah s anotacemi), potom
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** pět `PASS` kontrol a pak
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Tyto kontroly pokrývají zjišťování, obálku požadavků a chyby verzí,
nápovědy mezipaměti, úchyty vázané na volajícího, požadavky s více koly a
rozšíření Tasks. Nepokrývají `subscriptions/listen` ani autorizaci.

## Spuštění testu se starším partnerem

Migrační autotest [v C# pohání](../solution/csharp/README.md) zmrazené
partnery v Pythonu v [`solution/python`](../solution/python/README.md) pomocí SDK
2.4.1. Zaznamenává komunikaci a dokazuje, která revize byla použita. Potřebujete Python
3.10 nebo novější ve svém `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Očekávejte sedm `PASS` kontrol a potom
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Spuštění potvrzuje výše popsané chování klienta a ukazuje podrobnosti, které tato
karta jinak nepokrývá:

- **Při chybě JSON-RPC během sondy se vždy přejde na záložní postup,** včetně chyb `-32601`,
  `-32602`, `-32000`, a také chyby oprávnění `-32010`. Přes stdio odešle
  nepřipnutý klient `initialize` po `-32010`. Obal testovacího prostředí
  `ConnectAsync` tento požadavek zastaví `initialize` dříve, než se dostane na komunikační rozhraní.
- **Při chybách HTTP 401 a 403 se na záložní postup nepřechází.** Zobrazí se jako
  `HttpRequestException`, a odešle se pouze `server/discover` . Prázdná odpověď
  HTTP 400 vede k přechodu na záložní postup.
- **Při vypršení časového limitu sondy se odešle `notifications/cancelled`,** a poté `initialize`.
- **Připnutý klient přesto provede sondu,** a pak vyvolá chybu `McpException` před
  `initialize`. Po `-32010`zpráva stále uvádí, že server „zřejmě
  vyžaduje handshake initialize“, skutečnou příčinu proto zjistěte ze záznamu komunikace.
- **Prázdný výsledek `{}` zjišťování vyvolá chybu `JsonException`** místo přechodu
  na záložní verzi.
- **Klient neověřuje `structuredContent` proti `outputSchema`.**
  Ověřte ji sami.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->