# Migrujte novembrového partnera pomocou C# SDK

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite rovnakých zmrazených starých a nových partnerov MCP ako v
[riešení v Pythone](../python/README.md) s oficiálnym C# SDK,
`ModelContextProtocol` 2.4.1, a z komunikácie po drôte dokážte, ktorá revízia sa použila. Najprv si prečítajte
prehľad [lekcie](../../README.md) a [kartu# C](../../cards/csharp.md)
.

Samotest odpovedá na tie isté otázky pre C# ako testy v Pythone
pre Python:

- Dosiahne klient verziu 2026-07-28 bez `initialize` podania rúk?
- Prejde späť na 2025-11-25 iba vtedy, keď to povolíte?
- Zlyhá tiché zníženie verzie s jasnou chybou?
- Rozlišujú sa stavy „nepodporované“ a „zlyhalo“?

## Predpoklady

- **..NET SDK 10.0.404.** Projekt cieli na `net10.0`.
- **Python 3.10 alebo novší** vo vašom `PATH` ako `python`. CI používa verziu 3.13.17. Partneri používajú iba štandardnú knižnicu Pythonu, takže netreba nič inštalovať
  pomocou pip. Ak chcete použiť iný interpret, nastavte premennú
  prostredia, `PYTHON` napríklad
  Najnovšia verzia `$env:PYTHON = "py"`.

Jediný balík NuGet je `ModelContextProtocol` 2.4.1. Po `dotnet restore`,
tomto samoteste nepotrebujete sieť: každý partner beží na vašom počítači a partner HTTP
počúva na porte `127.0.0.1`.

## Čo sa nachádza v tomto priečinku

| Súbor | Úloha |
| --- | --- |
| `MigrationLab.csproj` | Konzolová aplikácia. Upozornenia sa považujú za chyby. |
| `Program.cs` | Vstupný bod. Spúšťa samotest. `--trace-dir <folder>` zapisuje aj jeden záznam JSON Lines pre každý scenár. |
| `SelfTest.cs` | Sedem kontrol. Každá vypíše `PASS` alebo `FAIL` a pri zlyhaní ktorejkoľvek kontroly skončí s kódom 1. |
| `LabPolicy.cs` | Pravidlá laboratória nad rámec SDK: `ProveRevision`, ochrana záznamu `RequireModern` a `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`a malá `outputSchema` kontrola. |
| `Wire.cs` | Záznamníky a spúšťače partnerov. |

Partneri sa nekopírujú. Samotest spúšťa zmrazených partnerov v
[`../python`](../python/README.md) pomocou `python`, takže každý jazyk komunikuje
s rovnakými bajtmi:

| Partner | Použitie |
| --- | --- |
| `auth_error_peer.py` | Moderný partner: prísny server verzie 2026-07-28. S `WEATHER_TOKEN=let-me-in`, `get_forecast` funguje. Bez toho volanie zlyhá s chybou `-32010`. `--guard-discover` odmietne aj sondu. |
| `legacy_peer.py` | Zmrazený server verzie 2025-11-25. `--discover-error` určuje, ako odpovedá `server/discover`. |
| `broken_peer.py` | Mŕtvy partner, ktorý nikdy neodpovedá (`--mode silent`) ani nezapisuje JSON (`--mode garbage`). |
| `http_peer.py` | Zmrazený server Streamable HTTP verzie 2025-11-25, ktorý odpovedá `server/discover` stavom 400, 401 alebo 403. |

## Spustenie

Z koreňového priečinka repozitára:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Očakávaný výstup. Prvý riadok zobrazuje úplnú cestu vo vašom počítači a časy
sa líšia:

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
má časový limit: časový limit sondy tichých partnerov je 0,5 sekundy, mŕtvi partneri zlyhajú
do 6 sekúnd a každý scenár má limit 30 sekúnd.

Ak chcete zachovať záznamy komunikácie, zadajte priečinok:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Každý súbor obsahuje jeden objekt JSON na správu, pričom `seq`, `dir`
(`client->server` alebo `server->client`)označuje stav HTTP v scenároch HTTP,
a JSON-RPC `message`. Záznamy C# sa neodovzdávajú do repozitára, pretože každé spustenie
overuje tie isté skutočnosti. Po dokončení priečinok odstráňte.

## Ako sa zaznamenáva komunikácia

SDK za vás komunikáciu nezaznamenáva, preto ju laboratórium zaznamenáva pod klientom:

- **stdio.** `RecordingClientTransport` obalí `StdioClientTransport`. Zaznamenáva
  každú `JsonRpcMessage` správu, ktorú klient odošle, a každú správu, ktorú SDK
  prijme.
- **HTTP.** `RecordingHandler`obalí `DelegatingHandler` klienta `HttpClient` používajúceho
  `HttpClientTransport` a zaznamená telo každej požiadavky a stav
  a telo odpovede.

`ProveRevision` potom určí obdobie výhradne na základe týchto správ. Úspešná
`initialize` dokazuje použitie staršieho protokolu. Úspešná `server/discover`, po ktorej nasledujú iba
požiadavky obsahujúce `io.modelcontextprotocol/protocolVersion` v `_meta`,
dokazuje použitie moderného protokolu. Všetko ostatné je nepreukázané.

Skrátený moderný záznam. Žiadne `initialize` sa neodosiela a každá požiadavka
obsahuje verziu:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Záznam pri návrate k staršej verzii oproti `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Čo dokazuje každá kontrola

Pravidlá v **tučnom** písme citujú špecifikáciu. Riadky označené ako *prax* predstavujú technické rozhodnutia tohto
laboratória, nie požiadavky špecifikácie.

| Kontrola | Čo dokazuje | Pravidlo |
| --- | --- | --- |
| 1. Moderný partner bez `initialize` | Ak je nastavené `ProtocolVersion` a `null`, klient vyjedná verziu 2026-07-28 pomocou `auth_error_peer.py`. Komunikácia je presne `server/discover`, `tools/list`, `tools/call`. Každá požiadavka obsahuje verziu v `_meta`. `structuredContent` zodpovedá `outputSchema`a `RequireModern` prejde. | Klient podporujúci obe obdobia **BY MAL** odoslať sondu pomocou `server/discover` pred akoukoľvek inou požiadavkou ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Starý partner spôsobí návrat k staršej verzii | `-32601`, `-32602`, a `-32000` pri sonde vedú k tomu, že `initialize`. `NegotiatedProtocolVersion` stále funguje, `2025-11-25`, `get_forecast` označí protokol ako starší a `ProveRevision` vyvolá výnimku `RequireModern` . Prázdny výsledok `SilentDowngradeException`zistenia vyvolá výnimku `{}` a neodošle žiadne `JsonException` Návrat k staršej verzii `initialize`. | NESMIE **byť podmienený jedným konkrétnym kódom chyby** stdio ([3. Klient pripnutý na verziu odmietne prechod na staršiu verziu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| Ak je nastavené | , klient vyvolá výnimku `ProtocolVersion = "2026-07-28"`„nepodporuje požadovanú verziu protokolu ‚2026-07-28‘“ `McpException` (po sonde a pred) . Záznam obsahuje iba `initialize`, a dôkaz je nepreukázaný. `server/discover`Klient podporujúci iba modernú verziu | BY MAL **najprv odoslať sondu, aby zlyhal predvídateľne a „zobrazil používateľovi použiteľnú chybu“** verzií ([4. Časový limit platí pre tichých aj mŕtvych partnerov](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| Partner, ktorý ignoruje sondu, dostane | po uplynutí časového limitu `notifications/cancelled` 0,5 sekundy, potom `DiscoverProbeTimeout`, a klient skončí pri verzii 2025-11-25. Pri pripnutej verzii ten istý partner zlyhá s chybou `initialize`. Mŕtvy partner, ktorý mlčí alebo zapisuje nezmysly, zlyhá s chybou `McpException`do 6 sekúnd a jeho záznam zostane nepreukázaný. `TimeoutException` Staršie servery odpovedajú „chybami definovanými implementáciou | bežne (alebo `-32601` prípadne vôbec neodpovedajú“ `-32602`) stdio ([. Limit 6 sekúnd je](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))súčasťou praxe *5. Autentifikácia neurčuje obdobie*. |
| Cez HTTP vyvolajú odpovede 401 a 403 na sondu chybu | a odošle sa iba `HttpRequestException`. Prázdna odpoveď 400 spôsobí návrat na verziu 2025-11-25 a klient s pripnutou verziou ju odmietne. Cez stdio SDK na `server/discover` sondu odpovie odoslaním `-32010` ktorá `initialize`. `LabPolicy.ConnectAsync` sa zablokuje `initialize` skôr, než sa dostane na komunikačný kanál, a napriek tomu umožní partnerovi `-32601` návrat na staršiu verziu. | Klient podporujúci obe obdobia **MÔŽE** najprv skúsiť modernú požiadavku a pri `400 Bad Request` nej **MAL BY** skontrolovať telo ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). Odpovede 401 a 403 súvisia s [autorizáciou](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), nie s verziou. Odmietnutie návratu na staršiu verziu po `-32010` je *zámernou praxou*: tohto laboratória, ktorá sa odchyľuje od doslovného znenia špecifikácie. |
| 6. Nepodporované neznamená zlyhané | V prípade starého partnera je `resources` nepodporované, pretože `ServerCapabilities.Resources` je `null`a neodošle sa žiadne `resources/list` . `get_alerts` je nepodporované, pretože `tools/list` ho neobsahuje, a neodošle sa žiadne `tools/call` . Volanie `get_forecast` bez tokenu zlyhá s chybou `-32010`, pričom klient zostane pri verzii 2026-07-28 a neodošle žiadne `initialize`. | *Prax.* Nepodporované znamená zvoliť inú cestu. Zlyhanie znamená, že treba pátrať po príčine. |
| 7. Záporný prípad schémy výstupu | Ak je nastavené `--bad-output`, obaja partneri vrátia `"temperature_c": "warm"` a žiadne `conditions`. `CallToolAsync` v oboch obdobiach vráti tento výsledok bez chyby. `TryToolAsync` overí ho podľa `outputSchema` a oznámi `failed`. | Servery **MUSIA** vracať štruktúrované výsledky zodpovedajúce schéme výstupu a klienti **BY MALI** ich overovať ([nástrojov](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Každá kontrola zlyhá zo správneho dôvodu. Keď sa v
`RefusePermissionDowngrade` vypnú kontroly oprávnení a schémy, kontroly 5 a 7
zlyhali a spustenie skončilo s kódom 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Čo robí SDK 2.4.1

Uvedené správanie vyplýva z vyššie uvedených spustení a z
[`McpClientImpl.cs` vo verzii v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
Samotest overuje každé z nich, takže zmena SDK, ktorá toto správanie pozmení, spôsobí zlyhanie
spustenia.

- **Pri akejkoľvek chybe JSON-RPC na sonde dôjde k návratu na staršiu verziu,** okrem `-32020`, `-32021`,
  a `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Patrí sem aj `-32010`. SDK nepovažuje chybu oprávnení za osobitný prípad,
  preto laboratórium obaľuje `ConnectAsync`.
- **Odpovede HTTP 400 a 404 spôsobia návrat na staršiu verziu. Ostatné stavové kódy nie**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Odpoveď 401 alebo 403 sa zobrazí ako chyba `HttpRequestException`, takže cez HTTP SDK
  už teraz odmieta považovať chybu oprávnení za informáciu o verzii.
- **Časový limit sondy spôsobí návrat na staršiu verziu**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Klient tiež odošle `notifications/cancelled` pre sondu.
- **Klient s pripnutou verziou aj tak odošle sondu,** a potom vyvolá výnimku `McpException` pred
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Správa uvádza, že server „zrejme vyžaduje podanie rúk initialize“,
  aj keď bola sonda odmietnutá chybou `-32010`. V zázname nájdete
  skutočnú príčinu.
- **Prázdny výsledok zistenia nie je signálom na návrat k staršej verzii.** `{}` vyvolá výnimku
  `JsonException` pretože chýbajú povinné `DiscoverResult` členy. Tabuľka stdio v
  lekcii považuje „výsledok, ktorý nie je `DiscoverResult`“ za
  staršiu verziu, a laboratórium v Pythone vykoná návrat. Klient C# však zlyhá s jasnou chybou.
- **Klient nevaliduje `structuredContent`.** `CallToolAsync`
  vracia obsah, ktorý porušuje `outputSchema` bez chyby. Overte ho
  sami, ako `TryToolAsync` robí.
- **Čítač stdio zahadzuje riadky, ktoré nie sú JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Partner, ktorý zapisuje nezmysly, vyzerá rovnako ako nečinný a záznamník
  tieto riadky nevidí, pretože je umiestnený nad parserom.

`SchemaCheck` v `LabPolicy.cs` pokrýva iba kľúčové slová, ktoré používajú schémy laboratória:
`type`, `enum`, `required`, `properties`, `items`, a `false` schému.
V produkčnom prostredí použite plnohodnotný validátor JSON Schema 2020-12.

## NEOVERENÉ

Tieto prípady sa netestujú, takže tento súbor README o nich netvrdí nič nad rámec
toho, čo uvádza zdrojový kód SDK:

- **`-32022` pri vzájomne dohodnutej verzii alebo bez vzájomne dohodnutej verzie.** Vopred pripravení
  partneri podporujú iba jednu modernú verziu, takže nemôžu spustiť opakovací mechanizmus SDK
  opakovania
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` a `-32021` na sonde.** Žiadny vopred pripravený partner ich neposiela. Zdrojový kód
  znova vyhodí obe výnimky bez náhradného riešenia
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, presmerovania a časové limity HTTP požiadaviek.** `http_peer.py` iba
  odpovedá kódmi 400, 401 a 403.
- **Linux a macOS.** Samotest prešiel iba v systéme Windows. CI ho spúšťa v systéme
  `ubuntu-24.04`, čo sa v tomto projekte zatiaľ nepozorovalo.
- **Studené štarty.** Odpovedajúci partneri dostanú časový limit 10 sekúnd
  `DiscoverProbeTimeout`, ako to [C# karta](../../cards/csharp.md) naznačuje.
  Samotest sa zatiaľ nespúšťal na vyťaženom zostavovacom agentovi.
- **OAuth a `subscriptions/listen`.** Laboratórium nepokrýva ani jedno z nich.

Vráťte sa na [prehľad lekcie](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->