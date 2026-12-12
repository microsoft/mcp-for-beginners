# Migrujte novembrový peer pomocou C# SDK

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite rovnaké zmrazené staré a nové peery MCP ako v
[riešení v Pythone](../python/README.md) s oficiálnym C# SDK,
`ModelContextProtocol` 2.4.1, a dokážte zo sieťovej komunikácie, ktorá revízia sa použila. Najprv si prečítajte
prehľad [lekcie](../../README.md) a [kartu# C](../../cards/csharp.md)
.

Samotest odpovedá na rovnaké otázky pre C# ako testy v Pythone
pre Python:

- Dosiahne klient verziu 2026-07-28 bez `initialize` handshake?
- Vráti sa späť na 2025-11-25 iba vtedy, keď to povolíte?
- Zlyhá tichý downgrade s jasnou chybou?
- Rozlišuje sa medzi stavmi „unsupported“ a „failed“?

## Požiadavky

- **.NET SDK 10.0.404.** Projekt je zacielený na `net10.0`.
- **Python 3.10 alebo novší** vo vašom `PATH` ako `python`. CI používa verziu 3.13.17. Peery
  používajú iba štandardnú knižnicu Pythonu, takže netreba nič inštalovať
  pomocou pip. Ak chcete použiť iný interpret, nastavte premennú `PYTHON` prostredia,
  napríklad `$env:PYTHON = "py"`.

Jediným balíkom NuGet je `ModelContextProtocol` 2.4.1. Potom `dotnet restore`,
samotest nepotrebuje sieť: každý peer beží na vašom počítači a HTTP
peer počúva na `127.0.0.1`.

## Obsah tohto priečinka

| Súbor | Úloha |
| --- | --- |
| `MigrationLab.csproj` | Konzolová aplikácia. Považuje upozornenia za chyby. |
| `Program.cs` | Vstupný bod. Spúšťa samotest. `--trace-dir <folder>` zapisuje aj jeden JSON Lines záznam pre každý scenár. |
| `SelfTest.cs` | Sedem kontrol. Každá vypíše `PASS` alebo `FAIL` a pri zlyhaní ktorejkoľvek kontroly skončí s kódom 1. |
| `LabPolicy.cs` | Pravidlá laboratória nad rámec SDK: `ProveRevision`, kontrola `RequireModern` záznamu, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`a malý `outputSchema` validátor. |
| `Wire.cs` | Záznamové nástroje a spúšťače peerov. |

Peery sa nekopírujú. Samotest spúšťa zmrazené peery v
[`../python`](../python/README.md) pomocou `python`, takže každý jazyk komunikuje
s rovnakými bajtmi:

| Peer | Použitie |
| --- | --- |
| `auth_error_peer.py` | Moderný peer: prísny server verzie 2026-07-28. S `WEATHER_TOKEN=let-me-in`, `get_forecast` to funguje. Bez toho volanie zlyhá s chybou `-32010`. `--guard-discover` odmietne aj sondu. |
| `legacy_peer.py` | Zmrazený server verzie 2025-11-25. `--discover-error` určuje, ako odpovie `server/discover`. |
| `broken_peer.py` | Mŕtvy peer, ktorý nikdy neodpovedá (`--mode silent`) ani nezapisuje neplatné JSON (`--mode garbage`). |
| `http_peer.py` | Zmrazený server Streamable HTTP verzie 2025-11-25, ktorý odpovedá `server/discover` kódom 400, 401 alebo 403. |

## Spustenie

Z koreňového priečinka úložiska:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Očakávaný výstup. Prvý riadok zobrazuje úplnú cestu vo vašom počítači a
časy sa líšia:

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

Spustenie trvá približne 10 sekúnd, väčšinou kvôli spúšťaniu procesov Pythonu. Každé čakanie
má časový limit: pri tichých peeroch vyprší čas sondy po 0,5 sekundy, mŕtve peery zlyhajú
do 6 sekúnd a každý scenár má limit 30 sekúnd.

Ak chcete zachovať záznamy sieťovej komunikácie, zadajte priečinok:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Každý súbor obsahuje jeden objekt JSON na správu, pričom `seq`, `dir`
(`client->server` alebo `server->client`), stav HTTP pre scenáre HTTP,
a JSON-RPC `message`. Záznamy C# sa neukladajú do úložiska, pretože každé spustenie
kontroluje tie isté skutočnosti. Po dokončení priečinok odstráňte.

## Ako sa zaznamenáva sieťová komunikácia

SDK za vás sieťovú komunikáciu nezaznamenáva, preto ju laboratórium zaznamenáva pod klientom:

- **stdio.** `RecordingClientTransport` obalí `StdioClientTransport`. Zaznamenáva
  každú správu, `JsonRpcMessage` ktorú klient odošle, a každú správu, ktorú SDK
  prijme.
- **HTTP.** `RecordingHandler`, `DelegatingHandler` na `HttpClient` , ktorý
  `HttpClientTransport` používa, zaznamená každé telo požiadavky a telo odpovede
  aj stav.

`ProveRevision` Potom určí obdobie iba na základe týchto správ. Úspešné
`initialize` dokazuje použitie staršej verzie. Úspešné `server/discover`, po ktorom nasledujú iba
požiadavky obsahujúce `io.modelcontextprotocol/protocolVersion` v `_meta`,
dokazuje použitie modernej verzie. Všetko ostatné je nepreukázané.

Skrátený moderný záznam. Neodosiela sa žiadny `initialize` a každá požiadavka
obsahuje verziu:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Záznam návratu späť pri komunikácii so serverom `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Čo dokazuje každá kontrola

Pravidlá v **tučnom písme** sú citátmi zo špecifikácie. Riadky označené ako *postup* opisujú rozhodnutia tohto
laboratória, nie požiadavky špecifikácie.

| Kontrola | Čo dokazuje | Pravidlo |
| --- | --- | --- |
| 1. Moderný peer bez `initialize` | Pri ponechanom `ProtocolVersion` klient dohodne verziu 2026-07-28 pomocou `null`. Sieťová komunikácia je presne `auth_error_peer.py`. Každá požiadavka obsahuje verziu v `server/discover`, `tools/list`, `tools/call`. Odpoveď `_meta`. `structuredContent` zodpovedá `outputSchema`a `RequireModern` prejde. | Klient, ktorý podporuje obe obdobia, **MAL BY** odoslať sondu pomocou `server/discover` pred akoukoľvek inou požiadavkou ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Starý peer spustí návrat na staršiu verziu | `-32601`, `-32602`, aj `-32000` pri sonde vedú k tomu, že `initialize`. `NegotiatedProtocolVersion` stále funguje, `2025-11-25`, `get_forecast` označuje staršiu verziu a `ProveRevision` vyvolá výnimku `RequireModern` . Prázdny `SilentDowngradeException`výsledok zisťovania vyvolá výnimku `{}` a neodošle žiadne `JsonException` Návrat späť `initialize`. | NESMIE **závisieť od konkrétneho kódu chyby** stdio ([3. Klient s pripnutou verziou odmietne downgrade](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| Pri nastavení | klient vyvolá výnimku `ProtocolVersion = "2026-07-28"`„requested protocol version '2026-07-28' is not supported“ `McpException` (po sonde a pred) . V zázname je iba `initialize`a dôkaz je nepreukázaný. `server/discover`Klient podporujúci iba modernú verziu | MAL BY **najprv odoslať sondu, aby zlyhal deterministicky a „zobrazil používateľovi použiteľnú chybu“** správa verzií ([4. Čas čakania pri tichých a mŕtvych peeroch je obmedzený](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| Peer, ktorý ignoruje sondu, dostane | po 0,5-sekundovom `notifications/cancelled` , potom `DiscoverProbeTimeout`a skončí na verzii 2025-11-25. Pri pripnutej verzii ten istý peer zlyhá s chybou `initialize`. Mŕtvy peer, ktorý mlčí alebo zapisuje neplatné údaje, zlyhá `McpException`do 6 sekúnd a jeho záznam zostáva nepreukázaný. `TimeoutException` Staršie servery vracajú „chyby definované implementáciou, | zvyčajne (alebo `-32601` prípadne neodpovedajú vôbec“ `-32602`) stdio ([. Limit 6 sekúnd je](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))rozhodnutím *laboratória.*. |
| 5. Autentifikácia nevyberá verziu | Pri komunikácii cez HTTP vyvolajú kódy 401 a 403 pri sonde chybu `HttpRequestException`, pričom sa odošle iba `server/discover` . Prázdna odpoveď 400 spustí návrat na 2025-11-25 a klient s pripnutou verziou ju odmietne. Pri komunikácii cez stdio SDK odpovedá na `-32010` sondu odoslaním `initialize`. `LabPolicy.ConnectAsync` zabraňuje tomu, aby sa `initialize` dostala na sieť, a napriek tomu umožňuje `-32601` peeru návrat na staršiu verziu. | Klient podporujúci obe verzie **MÔŽE** najprv skúsiť modernú požiadavku a pri `400 Bad Request` nej **MAL BY** skontrolovať telo odpovede ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). Odpovede 401 a 403 znamenajú [problém s autorizáciou](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nie so správou verzií. Odmietnutie návratu po `-32010` je *zámerný*: odklon laboratória od doslovného znenia špecifikácie. |
| 6. Nepodporované nie je to isté ako zlyhané | Pri komunikácii so starým peerom je `resources` nepodporované, pretože `ServerCapabilities.Resources` je `null`, a neodošle sa žiadne `resources/list` . `get_alerts` je nepodporované, pretože `tools/list` ho neobsahuje, a neodošle sa žiadne `tools/call` . Volanie `get_forecast` bez tokenu zlyhá s chybou `-32010`, pričom klient zostane na verzii 2026-07-28 a neodošle žiadne `initialize`. | *Postup.* Nepodporované znamená zvoliť inú cestu. Zlyhané znamená začať vyšetrovanie. |
| 7. Negatívny prípad schémy výstupu | Pri nastavení `--bad-output`oba peery vrátia `"temperature_c": "warm"` a bez `conditions`. `CallToolAsync` vrátia tento výsledok bez chyby v oboch obdobiach. `TryToolAsync` kontroluje ho podľa `outputSchema` a nahlási `failed`. | Servery **MUSIA** vracať štruktúrované výsledky zodpovedajúce schéme výstupu a klienti **BY MALI** ich overovať ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Každá kontrola zlyhá zo správneho dôvodu. Po vypnutí kontroly oprávnení v
`RefusePermissionDowngrade` a kontroly schémy zlyhali kontroly 5 a 7
a spustenie skončilo s kódom 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Správanie SDK 2.4.1

Toto správanie vyplýva z vyššie uvedených spustení a zo zdrojového kódu
[`McpClientImpl.cs` vo verzii v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
Samotest overuje každú z týchto skutočností, takže zmena SDK, ktorá ich zmení, spôsobí zlyhanie
spustenia.

- **Pri akejkoľvek chybe JSON-RPC na sonde sa spustí návrat na staršiu verziu,** okrem prípadov `-32020`, `-32021`,
  a `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Patrí sem aj `-32010`. SDK nepovažuje chybu oprávnení za osobitný prípad,
  preto laboratórium obaľuje `ConnectAsync`.
- **Odpovede HTTP 400 a 404 spustia návrat na staršiu verziu. Iné stavové kódy nie**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Odpoveď 401 alebo 403 sa prejaví ako chyba `HttpRequestException`, takže pri komunikácii cez HTTP SDK
  už teraz odmieta považovať chybu oprávnení za verziu.
- **Vypršanie časového limitu sondy spustí návrat na staršiu verziu**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Klient pri sonde odosiela aj `notifications/cancelled` .
- **Klient s pripnutou verziou aj tak odošle sondu,** a potom vyvolá výnimku `McpException` pred
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Správa uvádza, že server „zrejme vyžaduje handshake initialize“,
  aj keď bola sonda odmietnutá chybou `-32010`. V zázname nájdete
  skutočnú príčinu.
- **Prázdny výsledok zisťovania nie je signálom na návrat späť.** `{}` vyvolá výnimku
  `JsonException` pretože chýbajú povinné `DiscoverResult` členy. Tabuľka stdio v
  lekcii považuje „výsledok, ktorý nie je `DiscoverResult`“ za
  staršiu verziu a laboratórium Pythonu vykoná návrat späť. Klient C# namiesto toho zlyhá s jasnou chybou.
- **Klient neoveruje `structuredContent`.** `CallToolAsync`
  vracia obsah, ktorý porušuje `outputSchema` bez chyby. Overte ho
  sami, ako `TryToolAsync` robí.
- **Čítačka stdio zahadzuje riadky, ktoré nie sú JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Partner, ktorý zapisuje nezmysly, vyzerá rovnako ako nečinný a záznamník
  tieto riadky nevidí, pretože sa nachádza nad syntaktickým analyzátorom.

`SchemaCheck` v `LabPolicy.cs` pokrýva iba kľúčové slová, ktoré používajú schémy laboratória:
`type`, `enum`, `required`, `properties`, `items`, a `false` schému. V
produkčnom prostredí použite úplný validátor JSON Schema 2020-12.

## NEOVERENÉ

Tieto prípady sa netestujú, preto tento súbor README o nich netvrdí nič nad rámec
toho, čo uvádza zdrojový kód SDK:

- **`-32022` pri spoločnej verzii alebo bez spoločnej verzie.** Zmrazené
  uzly podporujú iba jednu modernú verziu, takže nemôžu spustiť cestu opakovania SDK
  pri opakovanom pokuse
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` a `-32021` pri sonde.** Žiadny zmrazený uzol ich neposiela. Zdrojový
  kód obe výnimky vyhodí znova bez náhradného riešenia
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, presmerovania a časové limity HTTP.** `http_peer.py` iba
  odpovedá stavovými kódmi 400, 401 a 403.
- **Linux a macOS.** Samotest prešiel iba v systéme Windows. CI ho spúšťa v systéme
  `ubuntu-24.04`, čo zatiaľ nebolo pri tomto projekte zaznamenané.
- **Studené štarty.** Odpovedajúce uzly majú 10-sekundový
  `DiscoverProbeTimeout`, ako naznačuje [C# karta](../../cards/csharp.md) naznačuje.
  Samotest nebol meraný na preťaženom zostavovacom agentovi.
- **OAuth a `subscriptions/listen`.** Laboratórium nepokrýva ani jedno z toho.

Vráťte sa na [prehľad lekcie](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->