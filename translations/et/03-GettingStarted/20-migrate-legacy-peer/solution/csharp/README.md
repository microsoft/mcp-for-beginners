# Novembri serveri migreerimine C# SDK-ga

> See õppetund keskendub [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käivita samad fikseeritud vana ja uut MCP-serverit nagu
[Pythoni lahenduses](../python/README.md) ametliku C# SDK-ga,
`ModelContextProtocol` versiooniga 2.4.1 ning tõesta võrguliikluse põhjal, milline versioon käivitati. Loe
esmalt [õppetunni ülevaadet](../../README.md) ja [C# tutvustust](../../cards/csharp.md)
Loe need kõigepealt läbi.

Enesetest vastab C puhul samadele küsimustele# millele vastavad Pythoni testid
Pythoni kohta:

- Kas klient jõuab versioonini 2026-07-28 ilma `initialize` käepigistuseta?
- Kas see läheb tagasi versioonile 2025-11-25 ainult siis, kui sa seda lubad?
- Kas vaikne versioonilangetus põhjustab selge vea?
- Kas „toetamata” ja „ebaõnnestunud” hoitakse lahus?

## Eeldused

- **.NET SDK 10.0.404.** Projekt on suunatud versioonile `net10.0`.
- **Python 3.10 või uuem** sinu `PATH` näiteks `python`. CI kasutab versiooni 3.13.17. Serverid kasutavad ainult Pythoni standardteeki, seega pole midagi vaja
  pip-i abil installida. Teise interpretaatori kasutamiseks määra
  keskkonnamuutuja, `PYTHON` näiteks
  järgmiselt `$env:PYTHON = "py"`.

Ainus NuGeti pakett on `ModelContextProtocol` versioon 2.4.1. Pärast `dotnet restore`,
enesetest ei vaja võrguühendust: kõik serverid töötavad sinu arvutis ja HTTP
server kuulab pordil `127.0.0.1`.

## Mis selles kaustas sisaldub

| Fail | Roll |
| --- | --- |
| `MigrationLab.csproj` | Konsoolirakendus. Käsitleb hoiatusi vigadena. |
| `Program.cs` | Sisenemispunkt. Käivitab enesetesti. `--trace-dir <folder>` kirjutab lisaks iga stsenaariumi kohta ühe JSON Linesi jälje. |
| `SelfTest.cs` | Seitse kontrolli. Kuvab igaühe puhul `PASS` või `FAIL` ja väljub koodiga 1, kui mõni kontroll ebaõnnestub. |
| `LabPolicy.cs` | Labori reeglid SDK peale: `ProveRevision`, jälje kontrollija, `RequireModern` jäljekaitse `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`ja väike `outputSchema` kontrollija. |
| `Wire.cs` | Salvestajad ja serverite käivitajad. |

Servereid ei kopeerita. Enesetest käivitab fikseeritud serverid asukohas
[`../python`](../python/README.md) kaustas `python`nii et iga keel suhtleb
samade baitidega:

| Server | Kasutusotstarve |
| --- | --- |
| `auth_error_peer.py` | Uus server: range 2026-07-28 server. Kui `WEATHER_TOKEN=let-me-in`, `get_forecast` töötab. Ilma selleta lõpeb kutse veaga `-32010`. `--guard-discover` keeldub samuti kontrollpäringust. |
| `legacy_peer.py` | Fikseeritud 2025-11-25 server. `--discover-error` määrab, kuidas see vastab `server/discover`. |
| `broken_peer.py` | Surnud server, mis ei vasta kunagi (`--mode silent`) ega väljasta mitte-JSON-vormingus andmeid (`--mode garbage`). |
| `http_peer.py` | Fikseeritud 2025-11-25 Streamable HTTP server, mis vastab `server/discover` koodiga 400, 401 või 403. |

## Käivitamine

Käivita hoidla juurkaustast:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Oodatav väljund. Esimene rida näitab sinu arvutis olevat täielikku teed ning
ajad võivad varieeruda:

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

Käivitamine võtab umbes 10 sekundit, peamiselt Pythoni protsesside käivitamise tõttu. Iga ooteaeg
on piiratud: vaikivad serverid saavad 0,5-sekundilise kontrollpäringu ajalõpu, surnud serverid annavad vea
6 sekundi jooksul ning iga stsenaariumi tähtaeg on 30 sekundit.

Võrguliikluse jälgede alleshoidmiseks anna ette kaust:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Iga fail sisaldab ühe sõnumi kohta üht JSON-objekti koos `seq`, `dir`
(`client->server` või `server->client`)HTTP-stsenaariumide HTTP-olekukoodiga,
ja JSON-RPC `message`ga. C# jälgi ei salvestata hoidlasse, sest iga käivituskord
kontrollib samu asjaolusid. Kui oled lõpetanud, kustuta kaust.

## Kuidas võrguliiklust salvestatakse

SDK ei logi võrguliiklust sinu eest, seega salvestab labor selle kliendi allpool:

- **stdio.** `RecordingClientTransport` ümbris `StdioClientTransport`. See
  salvestab iga `JsonRpcMessage` sõnumi, mille klient saadab, ning iga sõnumi, mille SDK
  vastu võtab.
- **HTTP puhul.** `RecordingHandler`salvestaja `DelegatingHandler` kliendi `HttpClient` kasutatud
  `HttpClientTransport` salvestab iga päringu sisu ja vastuse
  olekukoodi ning sisu.

`ProveRevision` seejärel otsustab ainult nende sõnumite põhjal, millist ajastut kasutati. Edukas
`initialize` tõendab vana protokolli kasutamist. Edukas `server/discover`, millele järgnevad ainult
päringud, mis sisaldavad `io.modelcontextprotocol/protocolVersion` päises `_meta`,
tõendavad uue protokolli kasutamist. Kõik muu jääb tõendamata.

Uue protokolli jälg lühendatult. Ühtki `initialize` ei saadeta ning iga päring
sisaldab versiooni:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Varujälg serveri `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Mida iga kontroll tõendab

Reeglid **rasvases kirjas** tsiteerivad spetsifikatsiooni. Reaga tähistatud *tava* on selle
labori insenertehniline valik, mitte spetsifikatsiooni nõue.

| Kontroll | Mida see tõendab | Reegel |
| --- | --- | --- |
| 1. Uus server, ilma `initialize` | eta `ProtocolVersion` Kui `null`on määramata, lepib klient kokku versiooni 2026-07-28, kasutades `auth_error_peer.py`. Võrguliiklus on täpselt `server/discover`, `tools/list`, `tools/call`. Iga päring sisaldab versiooni `_meta`. `structuredContent` vastab `outputSchema`le ja `RequireModern` läbib kontrolli. | Klient, mis toetab mõlemat ajastut **PEAKS** saatma kontrollpäringu käsuga `server/discover` enne mis tahes muud päringut ([stdio puhul](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Vana serveri korral kasutatakse varuvarianti | `-32601`, `-32602`ja `-32000` kontrollpäringule vastamisel viivad mõlemad valikuni `initialize`. `NegotiatedProtocolVersion` toimib `2025-11-25`, `get_forecast` endiselt, `ProveRevision` annab märku vanast protokollist ja `RequireModern` väljastab vea `SilentDowngradeException`tühja `{}` avastamistulemus põhjustab vea `JsonException` ega saada `initialize`. | Varuvarianti **EI TOHI** siduda ühe kindla veakoodiga ([stdio puhul](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Kinnitatud versiooniga klient keeldub versioonilangetusest | määramise korral `ProtocolVersion = "2026-07-28"`väljastab klient vea `McpException` („ei toeta taotletud protokolliversiooni '2026-07-28'”) pärast kontrollpäringut ja enne `initialize`. Võrguliiklus sisaldab ainult `server/discover`ning tõend jääb tõendamata. | Ainult uut protokolli toetav klient **PEAKS** esmalt kontrollpäringu tegema, et tõrge oleks deterministlik, ning „näitama kasutajale arusaadava vea” ([versioonimise kohta](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. Vaikivate ja surnud serverite ooteaeg on piiratud | Kontrollpäringut eirava serveri korral saab klient `notifications/cancelled` pärast 0,5-sekundilist `DiscoverProbeTimeout`ajalõppu, seejärel `initialize`ja kasutab lõpuks versiooni 2025-11-25. Kinnitatud versiooni korral annab sama server vea `McpException`. Surnud server, mis vaikib või väljastab vigaseid andmeid, põhjustab vea `TimeoutException` 6 sekundi jooksul ning selle jälg jääb tõendamata. | Vanad serverid vastavad „rakendusest sõltuvate vigadega, (tavaliselt `-32601` või `-32602`) või ei vasta üldse” ([stdio puhul](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). 6-sekundiline piirang on *tava*. |
| 5. Autentimine ei vali ajastut | HTTP kaudu põhjustavad kontrollpäringu vastused 401 ja 403 vea `HttpRequestException`ning saadetakse ainult `server/discover` . Tühi 400 vastus viib tagasi versioonile 2025-11-25 ning kinnitatud versiooni kasutav klient keeldub sellest. Stdio kaudu vastab SDK `-32010` kontrollpäringule, saates `initialize`. `LabPolicy.ConnectAsync` mis blokeerib päringu `initialize` enne võrguliiklusesse jõudmist, võimaldades siiski `-32601` serveril varuvariandina vana protokolli kasutada. | Kahe ajastu klient **VÕIB** proovida esmalt uut päringut ning juhul, kui `400 Bad Request` see **PEAKS** sisu kontrollima ([Streamable HTTP spetsifikatsioonis](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). Vastused 401 ja 403 tulenevad [autoriseerimisest](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), mitte versioonimisest. Varuvariandist keeldumine pärast `-32010` on *tava*: ja labori teadlik kõrvalekalle spetsifikatsiooni sõnastusest. |
| 6. Toetamata ei tähenda ebaõnnestumist | vana serveri puhul on `resources` toetamata, sest `ServerCapabilities.Resources` on `null`ning ühtki `resources/list` ei saadeta. `get_alerts` on toetamata, sest `tools/list` ei sisalda seda ning ühtki `tools/call` ei saadeta. Ilma tunnuseta tehtud `get_forecast` kutse ebaõnnestub veaga `-32010`ning klient jääb versioonile 2026-07-28 ega `initialize`. | *Tava.* Toetamata tähendab, et tuleb valida teine tee. Ebaõnnestunud tähendab, et tuleb asja uurida. |
| 7. Väljundskeemi negatiivne test | määramise korral `--bad-output`tagastavad mõlemad serverid `"temperature_c": "warm"` ega `conditions`. `CallToolAsync` tagastab selle tulemuse mõlemas ajastus veata. `TryToolAsync` kontrollib seda `outputSchema` vastu ja teatab `failed`. | Serverid **PEAVAD** tagastama struktureeritud tulemusi, mis vastavad väljundskeemile, ning kliendid **PEAKSID** neid valideerima ([tööriistade puhul](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Iga kontroll ebaõnnestub õigel põhjusel. Kui loakontroll asukohas
`RefusePermissionDowngrade` ja skeemikontroll olid välja lülitatud,
ebaõnnestusid kontrollid 5 ja 7 ning käivitus lõppes koodiga 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 käitumine

Ülaltoodud käivitustest selgub järgmine käitumine; lisaks on see näha
[`McpClientImpl.cs` versioonis v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
Enesetest kontrollib iga omadust, nii et neid muutva SDK muudatuse korral enesetest
ebaõnnestub.

- **Iga JSON-RPC viga kontrollpäringul viib varuvariandini,** välja arvatud `-32020`, `-32021`,
  ja `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  See hõlmab ka `-32010`. SDK ei käsitle loaviga erijuhtumina,
  mistõttu labor kasutab ümbrist `ConnectAsync`.
- **HTTP 400 ja 404 viivad varuvariandini. Muude olekukoodide puhul seda ei tehta**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Vastus 401 või 403 kuvatakse veana `HttpRequestException`, seega keeldub SDK HTTP puhul
  juba ise loaviga protokolliversioonina tõlgendamast.
- **Kontrollpäringu ajalõpp viib varuvariandini**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Klient saadab kontrollpäringule ka `notifications/cancelled` päise.
- **Kinnitatud versiooniga klient teeb endiselt kontrollpäringu,** ning väljastab seejärel vea `McpException` enne
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Teates öeldakse, et server „näib nõudvat initialize-käepigistust”,
  isegi kui kontrollpäring lükati tagasi veaga `-32010`. Tegeliku põhjuse leidmiseks vaata
  jälge.
- **Tühi avastamistulemus ei ole signaal varuvariandile üleminekuks.** `{}` väljastab vea
  `JsonException` sest nõutavad `DiscoverResult` väljad puuduvad. Õppetunni
  stdio-tabel käsitleb „tulemust, mis ei ole `DiscoverResult`”
  vana protokolli tulemusena ning Pythoni labor kasutab varuvarianti. C# klient annab selle asemel selge vea.
- **Klient ei valideeri `structuredContent`.** `CallToolAsync`
  tagastab sisu, mis rikub `outputSchema` ilma veata. Valideerige see
  ise, nagu `TryToolAsync` teeb.
- **stdio-lugeja jätab read, mis pole JSON-vormingus, vahele**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Prahti kirjutav partner näib samasugune nagu vaikiv partner, ja salvesti
  ei näe neid ridu, sest asub parserist kõrgemal.

`SchemaCheck` jaotises `LabPolicy.cs` hõlmab ainult märksõnu, mida labori skeemid kasutavad:
`type`, `enum`, `required`, `properties`, `items`, ning `false` skeemi. Tootmiskeskkonnas kasutage
täielikku JSON Schema 2020-12 validaatorit.

## KONTROLLIMATA

Neid juhtumeid ei testita, seega ei väida see README nende kohta enamat kui
mida ütleb SDK lähtekood:

- **`-32022` vastastikuse versiooniga või vastastikuse versiooni puudumisel.** Külmutatud
  partnerid toetavad ainult üht tänapäevast versiooni, seega ei saa nad käivitada SDK
  uuesti proovimise haru
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` ja `-32021` proovil.** Ükski külmutatud partner neid ei saada. Lähtekood
  viskab mõlemad erandid ilma varuvariandita uuesti
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx vead, ümbersuunamised ja HTTP ajalõpud.** `http_peer.py` ainult
  vastab koodidele 400, 401 ja 403.
- **Linux ja macOS.** Enesetest läbis ainult Windowsis. CI käitab seda operatsioonisüsteemis
  `ubuntu-24.04`, mida pole selle projekti puhul veel täheldatud.
- **Külmkäivitused.** Vastavad partnerid saavad 10-sekundilise
  `DiscoverProbeTimeout`, nagu [C# kaart](../../cards/csharp.md) soovitab.
  Enesetesti pole koormatud ehitusagendis mõõdetud.
- **OAuth ja `subscriptions/listen`.** Labor ei käsitle kumbagi neist.

Naaske [õppetunni ülevaate juurde](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->