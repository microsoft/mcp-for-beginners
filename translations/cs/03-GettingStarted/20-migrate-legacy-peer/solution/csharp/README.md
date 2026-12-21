# Migrace listopadového peeru pomocí C# SDK

> Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spusťte stejné zmrazené staré i nové peery jako v
[řešení v Pythonu](../python/README.md) s oficiálním C# SDK,
`ModelContextProtocol` 2.4.1 a prokažte z přenosu, která revize byla použita. Nejprve si přečtěte
přehled [lekce](../../README.md) a [kartu# C](../../cards/csharp.md)
.

Samočinný test odpovídá na stejné otázky pro C# jako testy v Pythonu
:

- Dostane se klient k verzi 2026-07-28 bez `initialize` navázání spojení?
- Vrátí se k verzi 2025-11-25 pouze tehdy, když to povolíte?
- Způsobí tiché snížení verze jasnou chybu?
- Zůstávají stavy „unsupported“ a „failed“ odlišeny?

## Předpoklady

- **.NET SDK 10.0.404.** Projekt cílí na `net10.0`.
- **Python 3.10 nebo novější** ve vašem prostředí `PATH` například `python`. CI používá verzi 3.13.17. Peery používají pouze standardní knihovnu Pythonu, takže není třeba nic instalovat
  pomocí pip. Chcete-li použít jiný interpret, nastavte
  proměnnou prostředí `PYTHON` ,
  například takto `$env:PYTHON = "py"`.

Jediným balíčkem NuGet je `ModelContextProtocol` 2.4.1. Po `dotnet restore`,
tomto samočinném testu není potřeba síť: všechny peery běží na vašem počítači a HTTP
peer naslouchá na `127.0.0.1`.

## Co je v této složce

| Soubor | Úloha |
| --- | --- |
| `MigrationLab.csproj` | Konzolová aplikace. Upozornění považuje za chyby. |
| `Program.cs` | Vstupní bod. Spouští samočinný test. `--trace-dir <folder>` zapisuje také jeden trasovací soubor JSON Lines pro každý scénář. |
| `SelfTest.cs` | Sedm kontrol. Každá vypíše `PASS` nebo `FAIL` a při selhání kterékoli kontroly skončí s kódem 1. |
| `LabPolicy.cs` | Pravidla laboratoře navíc k SDK: `ProveRevision`, `RequireModern` ochrana trasování `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`a malý `outputSchema` ověřovač. |
| `Wire.cs` | Záznamníky a spouštěče peerů. |

Peery se nekopírují. Samočinný test spouští zmrazené peery v
[`../python`](../python/README.md) pomocí `python`, takže každý jazyk komunikuje se
stejnými bajty:

| Peer | Použití |
| --- | --- |
| `auth_error_peer.py` | Moderní peer: striktní server 2026-07-28. S `WEATHER_TOKEN=let-me-in`, `get_forecast` to funguje. Bez něj volání selže s chybou `-32010`. `--guard-discover` odmítne také sondu. |
| `legacy_peer.py` | Zmrazený server 2025-11-25. `--discover-error` volí způsob odpovědi `server/discover`. |
| `broken_peer.py` | Mrtvý peer, který nikdy neodpovídá (`--mode silent`) ani nezapisuje platný JSON (`--mode garbage`). |
| `http_peer.py` | Zmrazený server Streamable HTTP 2025-11-25, který odpovídá `server/discover` stavovým kódem 400, 401 nebo 403. |

## Spuštění

Z kořenové složky repozitáře:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Očekávaný výstup. První řádek zobrazuje úplnou cestu ve vašem počítači a časy
se mohou lišit:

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

Běh trvá přibližně 10 sekund, především kvůli spouštění procesů Pythonu. Každé čekání
má stanovený limit: časový limit sondy pro neodpovídající peery je 0,5 sekundy, mrtvé peery selžou
do 6 sekund a každý scénář má limit 30 sekund.

Chcete-li uchovat trasování přenosu, zadejte složku:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Každý soubor obsahuje jeden objekt JSON na zprávu, s `seq`, `dir`
(`client->server` nebo `server->client`), stavovým kódem HTTP u scénářů HTTP,
a JSON-RPC `message`. Trasování C# se nezahrnuje do commitu, protože každý běh
ověřuje stejné skutečnosti. Až skončíte, složku smažte.

## Jak se zaznamenává přenos

SDK za vás přenos nezaznamenává, proto jej laboratoř zaznamenává pod klientem:

- **stdio.** `RecordingClientTransport` obaluje `StdioClientTransport`. Zaznamenává
  každou zprávu, kterou `JsonRpcMessage` klient odešle, a každou zprávu, kterou SDK
  přečte.
- **HTTP.** `RecordingHandler`, `DelegatingHandler` na `HttpClient` , který
  `HttpClientTransport` používá, zaznamenává každé tělo požadavku a tělo i stavový kód
  odpovědi.

`ProveRevision` Potom určí období pouze na základě těchto zpráv. Úspěšné
`initialize` prokazuje použití starší verze. Úspěšné `server/discover`, po kterém následují pouze
požadavky obsahující `io.modelcontextprotocol/protocolVersion` v `_meta`,
, prokazuje použití moderní verze. Vše ostatní je neprokázané.

Zkrácené moderní trasování. Neodesílá se žádné `initialize` a každý požadavek
obsahuje verzi:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Trasování návratu ke starší verzi vůči `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Co která kontrola prokazuje

Pravidla ve **zvýrazněném písmu** citují specifikaci. Řádky označené jako *praxe* představují technická rozhodnutí této
laboratoře, nikoli požadavky specifikace.

| Kontrola | Co prokazuje | Pravidlo |
| --- | --- | --- |
| 1. Moderní peer, bez `initialize` | S `ProtocolVersion` ponechaným `null`, klient vyjedná 2026-07-28 pomocí `auth_error_peer.py`. Přenos je přesně `server/discover`, `tools/list`, `tools/call`. Každý požadavek nese verzi v `_meta`. `structuredContent` odpovídá `outputSchema`a `RequireModern` projde. | Klient podporující obě období **MĚL BY** odeslat sondu pomocí `server/discover` před jakýmkoli jiným požadavkem ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Starý peer způsobí návrat ke starší verzi | `-32601`, `-32602`, a `-32000` při sondě vedou k tomu, že `initialize`. `NegotiatedProtocolVersion` stále `2025-11-25`, `get_forecast` funguje, `ProveRevision` označí verzi jako starší a `RequireModern` vyvolá chybu `SilentDowngradeException`. Prázdný výsledek `{}` vyvolá chybu `JsonException` a neodešle žádné `initialize`. | Návrat ke starší verzi **NESMÍ** záviset na jednom konkrétním chybovém kódu ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Připnutý klient odmítne přechod na starší verzi | S `ProtocolVersion = "2026-07-28"`, klient vyvolá chybu `McpException` („nepodporuje požadovanou verzi protokolu ‚2026-07-28‘“) po sondě a před `initialize`. V přenosu je pouze `server/discover`a důkaz je neprokázaný. | Klient podporující pouze moderní verzi **BY MĚL** nejprve odeslat sondu, aby selhal předvídatelně a „zobrazil uživateli užitečnou chybu“ ([verzování](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. Neodpovídající a mrtvé peery mají časové limity | Peer, který sondu ignoruje, obdrží `notifications/cancelled` po sondě s časovým limitem 0,5 sekundy `DiscoverProbeTimeout`, poté `initialize`a skončí na verzi 2025-11-25. Při připnutí tentýž peer selže s chybou `McpException`. Mrtvý peer – ať už mlčí, nebo zapisuje nesmysly – selže s chybou `TimeoutException` do 6 sekund a jeho trasování zůstane neprokázané. | Starší servery odpovídají „chybami definovanými implementací, (obvykle `-32601` nebo `-32602`) vůbec“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Limit 6 sekund je *technická praxe*. |
| 5. Ověření nepřihlašovacích údajů neurčuje období | Při použití HTTP vyvolají stavové kódy 401 a 403 při sondě chybu `HttpRequestException`, odešle se pouze `server/discover` . Prázdná odpověď 400 způsobí návrat k verzi 2025-11-25 a připnutý klient ji odmítne. Při použití stdio SDK odpoví na sondu tak, že odešle `-32010` a zabrání `initialize`. `LabPolicy.ConnectAsync` tomu, aby se požadavek dostal `initialize` do přenosu, přičemž stále umožní, aby se `-32601` peer vrátil ke starší verzi. | Klient podporující obě období **MŮŽE** nejprve zkusit moderní požadavek a při `400 Bad Request` něm **BY MĚL** zkontrolovat tělo odpovědi ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). Stavové kódy 401 a 403 pocházejí z [autorizace](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nikoli z verzování. Odmítnutí návratu ke starší verzi po `-32010` je *technická praxe*: a představuje záměrné odchýlení laboratoře od doslovného znění specifikace. |
| 6. Nepodporováno neznamená neúspěch | Při komunikaci se starým peerem je `resources` nepodporováno, protože `ServerCapabilities.Resources` je `null`a neodešle se žádné `resources/list` . `get_alerts` je nepodporováno, protože `tools/list` to neobsahuje a neodešle se žádné `tools/call` . Volání `get_forecast` bez tokenu selže s chybou `-32010`, klient zůstane u verze 2026-07-28 a neodešle žádné `initialize`. | *Praxe.* Nepodporováno znamená zvolit jinou cestu. Neúspěch znamená situaci prošetřit. |
| 7. Negativní případ výstupního schématu | S `--bad-output`, oba peery vrátí `"temperature_c": "warm"` a žádné `conditions`. `CallToolAsync` vrátí tento výsledek bez chyby v obou obdobích. `TryToolAsync` ověří jej podle `outputSchema` a oznámí `failed`. | Servery **MUSÍ** vracet strukturované výsledky odpovídající výstupnímu schématu a klienti **BY MĚLI** je ověřovat ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Každá kontrola selže ze správného důvodu. Když byly vypnuty kontrola oprávnění v
`RefusePermissionDowngrade` a kontrola schématu, kontroly 5 a 7
selhaly a běh skončil s kódem 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Co dělá SDK 2.4.1

Toto chování vyplývá z výše uvedených běhů a z
[`McpClientImpl.cs` ve verzi v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
Samočinný test ověřuje každý bod, takže změna SDK, která toto chování pozmění, způsobí selhání
běhu.

- **Při jakékoli chybě JSON-RPC při sondě se provede návrat ke starší verzi,** kromě `-32020`, `-32021`,
  a `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  To zahrnuje `-32010`. SDK nepovažuje chybu oprávnění za zvláštní případ,
  proto laboratoř obaluje `ConnectAsync`.
- **Kódy HTTP 400 a 404 způsobí návrat ke starší verzi. Ostatní stavové kódy ne**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Chyba 401 nebo 403 se projeví jako `HttpRequestException`, takže při použití HTTP SDK
  už samo odmítá považovat chybu oprávnění za období protokolu.
- **Časový limit sondy způsobí návrat ke starší verzi**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Klient také odesílá `notifications/cancelled` pro sondu.
- **Připnutý klient přesto odešle sondu,** a poté vyvolá chybu `McpException` před
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Zpráva uvádí, že server „zřejmě vyžaduje navázání spojení pomocí initialize“,
  i když byla sonda odmítnuta chybou `-32010`. Pro nalezení
  skutečné příčiny si prohlédněte trasování.
- **Prázdný výsledek discover není signálem pro návrat ke starší verzi.** `{}` vyvolá chybu
  `JsonException` protože chybí povinné `DiscoverResult` členy. Tabulka stdio v
  této lekci považuje „výsledek, který není `DiscoverResult`“ za
  starší verzi a laboratoř v Pythonu provede návrat. Klient C# místo toho skončí s jasnou chybou.
- **Klient neověřuje `structuredContent`.** `CallToolAsync`
  vrací obsah, který porušuje `outputSchema` bez chyby. Ověřte jej
  sami, jak to `TryToolAsync` dělá.
- **Čtečka stdio zahazuje řádky, které nejsou JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Protějšek, který zapisuje nesmysly, vypadá stejně jako protějšek, který mlčí, a záznamový nástroj
  tyto řádky nevidí, protože je umístěn nad analyzátorem.

`SchemaCheck` v `LabPolicy.cs` pokrývá pouze klíčová slova používaná ve schématech laboratoře:
`type`, `enum`, `required`, `properties`, `items`, a `false` schéma. V
produkčním prostředí použijte plnohodnotný validátor JSON Schema 2020-12.

## NEOVĚŘENO

Tyto případy se netestují, takže tento soubor README o nich netvrdí nic nad rámec
toho, co uvádí zdrojový kód SDK:

- **`-32022` při vzájemně dohodnuté verzi nebo bez společné verze.** Předem připravení
  protějšci podporují pouze jednu moderní verzi, takže nemohou spustit cestu opakování SDK
  pokusů
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` a `-32021` při sondě.** Žádný předem připravený protějšek je neposílá. Zdrojový kód
  obě chyby znovu vyvolá bez náhradního řešení
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, přesměrování a časové limity HTTP.** `http_peer.py` pouze
  odpovídá kódy 400, 401 a 403.
- **Linux a macOS.** Vlastní test prošel pouze ve Windows. CI jej spouští na
  `ubuntu-24.04`, což u tohoto projektu zatím nebylo pozorováno.
- **Studené starty.** Odpovídající protějšky mají 10sekundový
  `DiscoverProbeTimeout`jak [C# karta](../../cards/csharp.md) napovídá.
  Vlastní test nebyl měřen na vytíženém sestavovacím agentovi.
- **OAuth a `subscriptions/listen`.** Laboratoř nepokrývá ani jedno z toho.

Zpět na [přehled lekce](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->