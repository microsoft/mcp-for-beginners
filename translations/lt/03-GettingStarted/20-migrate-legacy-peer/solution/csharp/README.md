# Perkelkite lapkričio MCP serverį su C# SDK

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paleiskite tuos pačius užfiksuotus senuosius ir naujuosius MCP serverius kaip
[Python sprendime](../python/README.md) naudodami oficialų C# SDK,
`ModelContextProtocol` 2.4.1, ir pagal tinklo duomenis įrodykite, kuri versija veikė. Pirmiausia perskaitykite
pamokos [apžvalgą](../../README.md) ir [C# aprašą](../../cards/csharp.md)
.

C savitikra atsako į tuos pačius klausimus# į kuriuos atsako Python testai
apie Python:

- Ar klientas pasiekia 2026-07-28 versiją be `initialize` rankos paspaudimo?
- Ar jis grįžta prie 2025-11-25 tik tada, kai tai leidžiate?
- Ar tylus versijos pažeminimas aiškiai parodomas kaip klaida?
- Ar „nepalaikoma“ atskiriama nuo „nepavyko“?

## Būtinosios sąlygos

- **..NET SDK 10.0.404.** Projektas skirtas `net10.0`.
- **Python 3.10 arba naujesnei versijai** jūsų `PATH` kaip `python`. CI naudoja 3.13.17. Serveriai
  naudoja tik standartinę Python biblioteką, todėl nieko nereikia diegti
  su pip. Norėdami naudoti kitą interpretatorių, nustatykite `PYTHON` aplinkos kintamąjį,
  pavyzdžiui `$env:PYTHON = "py"`.

Vienintelis NuGet paketas yra `ModelContextProtocol` 2.4.1. Paleidus `dotnet restore`,
savitikrą, tinklo nebereikia: kiekvienas serveris veikia jūsų kompiuteryje, o HTTP
serveris klausosi prievado `127.0.0.1`.

## Kas yra šiame aplanke

| Failas | Paskirtis |
| --- | --- |
| `MigrationLab.csproj` | Konsolės programa. Įspėjimai laikomi klaidomis. |
| `Program.cs` | Įvesties taškas. Paleidžia savitikrą. `--trace-dir <folder>` taip pat įrašo po JSON Lines seką kiekvienam scenarijui. |
| `SelfTest.cs` | Septyni patikrinimai. Kiekvienam išveda `PASS` arba `FAIL` ir išeina su kodu 1, jei kuris nors patikrinimas nepavyksta. |
| `LabPolicy.cs` | Laboratorijos taisyklės, taikomos SDK: `ProveRevision`, sekos apsauga, `RequireModern` ir nedidelis `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`tikrintuvas. `outputSchema` Įrašymo priemonės ir serverių paleidimo priemonės. |
| `Wire.cs` | Įrašymo priemonės ir serverių paleidimo priemonės. |

Serveriai nekopijuojami. Savitikra paleidžia užfiksuotus serverius
[`../python`](../python/README.md) su `python`, todėl visos kalbos kalbasi
naudodamos tuos pačius baitus:

| Serveris | Naudojamas kaip |
| --- | --- |
| `auth_error_peer.py` | Šiuolaikinis serveris: griežtas 2026-07-28 serveris. Su `WEATHER_TOKEN=let-me-in`, `get_forecast` veikia. Be jo, iškvietimas baigiasi klaida `-32010`. `--guard-discover` taip pat atmeta zondavimą. |
| `legacy_peer.py` | Užfiksuotas 2025-11-25 serveris. `--discover-error` parenka, kaip atsakyti `server/discover`. |
| `broken_peer.py` | Neveikiantis serveris, kuris niekada neatsako (`--mode silent`) arba įrašo ne JSON (`--mode garbage`). |
| `http_peer.py` | Užfiksuotas 2025-11-25 Streamable HTTP serveris, atsakantis `server/discover` su 400, 401 arba 403. |

## Paleidimas

Iš saugyklos šakninio aplanko:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Numatoma išvestis. Pirmoje eilutėje rodomas visas kelias jūsų kompiuteryje, o
laikai skiriasi:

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

Vykdymas trunka apie 10 sekundžių, daugiausia dėl Python procesų paleidimo. Visų laukimų
trukmė ribota: tylių serverių zondavimo skirtasis laikas – 0,5 sekundės, neveikiantys serveriai baigia darbą
per 6 sekundes, o kiekvienam scenarijui skirta 30 sekundžių.

Norėdami išsaugoti tinklo sekas, nurodykite aplanką:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Kiekviename faile yra po vieną JSON objektą kiekvienam pranešimui, su `seq`, `dir`
(`client->server` arba `server->client`), HTTP scenarijų HTTP būsena,
ir JSON-RPC `message`. C# sekos neįtraukiamos į saugyklą, nes kiekvienas vykdymas
patikrina tuos pačius faktus. Baigę aplanką ištrinkite.

## Kaip įrašomi tinklo duomenys

SDK pats tinklo duomenų neregistruoja, todėl laboratorija juos fiksuoja po kliento sluoksniu:

- **stdio.** `RecordingClientTransport` apgaubia `StdioClientTransport`. Ji
  įrašo kiekvieną `JsonRpcMessage` kliento siunčiamą ir kiekvieną SDK
  perskaitomą pranešimą.
- **HTTP.** `RecordingHandler`, a `DelegatingHandler` apie `HttpClient` kuriuos
  `HttpClientTransport` naudoja, įrašo kiekvienos užklausos turinį ir atsakymo
  būseną bei turinį.

`ProveRevision` tada nustato laikotarpį vien iš šių pranešimų. Sėkmingas
`initialize` įrodo, kad naudojama senoji versija. Sėkmingas `server/discover`, po kurio siunčiamos tik
užklausos, kuriose yra `io.modelcontextprotocol/protocolVersion` lauke `_meta`,
įrodo, kad naudojama naujoji versija. Bet kuris kitas atvejis lieka neįrodytas.

Sutrumpinta šiuolaikinė seka. Nesiunčiama `initialize` , o kiekvienoje užklausoje
nurodoma versija:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Atsarginio perėjimo seka, kai naudojamas `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Ką įrodo kiekvienas patikrinimas

Taisyklės, pateiktos **paryškintu šriftu,** cituoja specifikaciją. Eilutės, pažymėtos *praktika,* yra šios
laboratorijos inžineriniai sprendimai, o ne specifikacijos reikalavimai.

| Patikrinimas | Ką įrodo | Taisyklė |
| --- | --- | --- |
| 1. Šiuolaikinis serveris, be `initialize` | Kai `ProtocolVersion` paliktas `null`, klientas suderina 2026-07-28 versiją su `auth_error_peer.py`. Tinklo duomenys yra tiksliai `server/discover`, `tools/list`, `tools/call`. Kiekvienoje užklausoje versija nurodoma `_meta`. `structuredContent` atitinka `outputSchema`, o `RequireModern` pavyksta. | Klientas, palaikantis abi versijas, **TURĖTŲ** pirmiausia zondavimui naudoti `server/discover` prieš siųsdamas bet kurią kitą užklausą ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Senas serveris, perėjimas prie atsarginės versijos | `-32601`, `-32602`, o `-32000` zondavimo metu sukelia `initialize`. `NegotiatedProtocolVersion` vis tiek veikia, `2025-11-25`, `get_forecast` nurodo, kad naudojama senoji versija, ir `ProveRevision` išmeta `RequireModern` . Tuščias `SilentDowngradeException`aptikimo rezultatas sukelia `{}` ir nesiunčia jokio `JsonException` atsakymo. `initialize`. | Perėjimas prie atsarginės versijos **NETURI** priklausyti nuo vieno konkretaus klaidos kodo ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Versija apribotas klientas atsisako grįžti prie senesnės versijos | Kai `ProtocolVersion = "2026-07-28"`nurodytas, klientas išmeta klaidą `McpException` („does not support the requested protocol version '2026-07-28'“) po zondavimo ir prieš `initialize`. Tinklo duomenyse yra tik `server/discover`, o įrodymas lieka nepatvirtintas. | Tik naująją versiją palaikantis klientas **TURĖTŲ** pirmiausia atlikti zondavimą, kad nesėkmė būtų deterministinė, ir „pateikti naudotojui konkrečius veiksmus nurodančią klaidą“ ([versijų valdymas](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. Tylūs ir neveikiantys serveriai neblokuoja neribotai | Serveriui, kuris ignoruoja zondavimą, sueina `notifications/cancelled` 0,5 sekundės `DiscoverProbeTimeout`, tada `initialize`, o naudojama 2025-11-25 versija. Apribojus versiją, tas pats serveris sukelia klaidą `McpException`. Neveikiantis serveris – tylintis arba siunčiantis netinkamus duomenis – sukelia klaidą `TimeoutException` per 6 sekundes, o jo seka lieka nepatvirtinta. | Seni serveriai atsako „specifikacijos neapibrėžtomis klaidomis (dažniausiai `-32601` arba `-32602`) visai neatsako“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). 6 sekundžių riba yra *praktika*. |
| 5. Autentifikavimas neparenka versijos | HTTP atveju 401 ir 403 atsakymai į zondavimą sukelia `HttpRequestException`, ir išsiunčiamas tik `server/discover` . Tuščias 400 atsakymas lemia perėjimą prie 2025-11-25 versijos, o apribotos versijos klientas jo atsisako. Naudojant stdio, SDK atsako į `-32010` zondavimą siųsdamas `initialize`. `LabPolicy.ConnectAsync` blokus, kurie `initialize` dar nepasiekę tinklo, o klientui vis tiek leidžia `-32601` pereiti prie senosios versijos. | Klientas, palaikantis abi versijas, **GALI** pirmiausia pabandyti šiuolaikinę užklausą, o gavęs `400 Bad Request` jį **TURĖTŲ** patikrinti turinį ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401 ir 403 gaunami iš [autorizavimo](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), o ne versijų valdymo. Atsisakymas pereiti prie senesnės versijos po `-32010` yra *praktika,*: sąmoningai nukrypstanti nuo pažodinio specifikacijos reikalavimo. |
| 6. Nepalaikoma nėra tas pats, kas nepavyko | Naudojant senąjį serverį, `resources` nepalaikoma, nes `ServerCapabilities.Resources` yra `null`, ir joks `resources/list` neišsiunčiamas. `get_alerts` nepalaikoma, nes `tools/list` jo nėra, ir joks `tools/call` neišsiunčiamas. O `get_forecast` iškvietimas be žetono baigiasi klaida `-32010`, ir klientas lieka prie 2026-07-28 versijos be jokio `initialize`. | *Praktika.* „Nepalaikoma“ reiškia, kad reikia rinktis kitą kelią. „Nepavyko“ reiškia, kad reikia ieškoti priežasties. |
| 7. Neigiamas išvesties schemos atvejis | Kai `--bad-output`, abu serveriai grąžina `"temperature_c": "warm"` ir jokio `conditions`. `CallToolAsync` abiejose versijose grąžina šį rezultatą be klaidos. `TryToolAsync` patikrina jį pagal `outputSchema` ir praneša `failed`. | Serveriai **PRIVALO** grąžinti struktūrizuotus rezultatus, atitinkančius išvesties schemą, o klientai **TURĖTŲ** juos tikrinti ([įrankiai](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Kiekvienas patikrinimas nepavyksta dėl tinkamos priežasties. Išjungus leidimų patikrinimą
`RefusePermissionDowngrade` ir schemos patikrinimą, nepavyko 5 ir 7 patikrinimai,
o vykdymas baigėsi kodu 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Kaip veikia SDK 2.4.1

Šie veiksmai nustatyti pagal pirmiau pateiktus vykdymo rezultatus ir
[`McpClientImpl.cs` v2.4.1 versijoje](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
Savitikra patikrina kiekvieną iš jų, todėl SDK pakeitimas, pakeičiantis šį elgesį, lemia, kad
vykdymas nepavyksta.

- **Bet kuri JSON-RPC klaida zondavimo metu lemia perėjimą prie atsarginės versijos,** išskyrus `-32020`, `-32021`,
  ir `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Tai apima `-32010`. SDK neišskiria leidimų klaidos,
  todėl laboratorija apgaubia `ConnectAsync`.
- **HTTP 400 ir 404 atsakymai lemia perėjimą prie atsarginės versijos. Kiti būsenos kodai – ne**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 arba 403 atsakymas pateikiamas kaip `HttpRequestException`, todėl HTTP atveju SDK
  jau atsisako laikyti leidimų klaidą versijos indikatoriumi.
- **Zondavimo skirtasis laikas lemia perėjimą prie atsarginės versijos**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Klientas taip pat siunčia `notifications/cancelled` zondavimo metu.
- **Apribotos versijos klientas vis tiek zondavimą atlieka,,** tada išmeta klaidą `McpException` prieš
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Pranešime sakoma, kad serveriui „gali reikėti atlikti initialize rankos paspaudimą“,
  net ir tada, kai zondavimas atmestas su `-32010`. Peržiūrėkite seką, kad rastumėte
  tikrąją priežastį.
- **Tuščias aptikimo rezultatas nėra signalas pereiti prie atsarginės versijos.** `{}` išmeta klaidą
  `JsonException` nes trūksta privalomų `DiscoverResult` narių. Pamokos
  stdio lentelėje rezultatas, kuris nėra `DiscoverResult`laikomas
  senuoju, o Python laboratorija pereina prie atsarginės versijos. C# klientas užtat aiškiai pateikia klaidą.
- **Klientas nepatikrina `structuredContent`.** `CallToolAsync`
  grąžina turinį, kuris pažeidžia `outputSchema` nesukeldamas klaidos. Patikrinkite jį
  patys, kaip `TryToolAsync` daro.
- **stdio skaitytuvas praleidžia eilutes, kurios nėra JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Partneris, siunčiantis netinkamus duomenis, atrodo taip pat kaip tylintis partneris, o įrašymo įrankis
  negali matyti tų eilučių, nes veikia aukščiau analizatoriaus.

`SchemaCheck` esantis `LabPolicy.cs` apima tik laboratorijos schemose naudojamus raktinius žodžius:
`type`, `enum`, `required`, `properties`, `items`, ir `false` schemą.
Gamybinėje aplinkoje naudokite visavertį JSON Schema 2020-12 tikrintuvą.

## NEPATIKRINTA

Šie atvejai netikrinami, todėl šiame README apie juos nieko neteigiu, išskyrus
tai, kas nurodyta SDK šaltinio kode:

- **`-32022` kai versija sutampa arba kai nėra bendros versijos.** Fiksuoti
  mazgai palaiko tik vieną šiuolaikinę versiją, todėl negali suaktyvinti SDK
  pakartojimo kelio
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` ir `-32021` zonde.** Nė vienas fiksuotas mazgas jų nesiunčia. Šaltinio
  kodas abu atvejus išmeta toliau, nenaudodamas atsarginio varianto
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx klaidos, peradresavimai ir HTTP užklausų laukimo laiko viršijimai.** `http_peer.py` tik
  atsako į 400, 401 ir 403 kodus.
- **Linux ir macOS.** Savęs testas buvo sėkmingas tik sistemoje Windows. CI jį vykdo sistemoje
  `ubuntu-24.04`, kuri šiame projekte dar nebuvo išbandyta.
- **Šaltieji paleidimai.** Atsakantys mazgai gauna 10 sekundžių
  `DiscoverProbeTimeout`, kaip [C# kortelė](../../cards/csharp.md) nurodo.
  Savęs testas dar nebuvo išmatuotas apkrautoje kūrimo aplinkoje.
- **OAuth ir `subscriptions/listen`.** Laboratorijoje netikrinamas nė vienas iš šių dalykų.

Grįžti į [pamokos apžvalgą](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->