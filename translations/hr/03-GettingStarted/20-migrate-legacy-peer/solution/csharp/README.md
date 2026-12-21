# Migrirajte peer iz studenoga pomoću C# SDK-a

> Ova lekcija namijenjena je [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pokrenite iste zamrznute stare i nove MCP peerove kao i u
[rješenju za Python](../python/README.md) uz službeni C# SDK
`ModelContextProtocol` 2.4.1 i na temelju prometa dokažite koja je revizija pokrenuta. Najprije pročitajte
pregled [lekcije](../../README.md) i [C# karticu](../../cards/csharp.md)
za lekciju.

Samoprovjera odgovara na ista pitanja za C# na koja odgovaraju testovi za Python
:

- Može li klijent doći do verzije 2026-07-28 bez `initialize` rukovanja vezom?
- Može li se vratiti na verziju 2025-11-25 samo ako to dopustite?
- Pada li tiho vraćanje na stariju verziju uz jasnu pogrešku?
- Razlikuju li se slučajevi „unsupported” i „failed”?

## Preduvjeti

- **..NET SDK 10.0.404.** Projekt je namijenjen za `net10.0`.
- **Python 3.10 ili noviji** u vašem `PATH` kao `python`. CI koristi verziju 3.13.17. Peerovi
  koriste samo standardnu biblioteku Pythona, pa ne treba ništa instalirati
  varijablu okruženja `PYTHON` na primjer
  postavite `$env:PYTHON = "py"`.

Jedini NuGet paket je `ModelContextProtocol` 2.4.1. Nakon toga `dotnet restore`,
samoprovjera ne treba mrežu: svaki peer radi na vašem računalu, a HTTP
peer sluša na `127.0.0.1`.

## Sadržaj ove mape

| Datoteka | Uloga |
| --- | --- |
| `MigrationLab.csproj` | Konzolna aplikacija. Upozorenja tretira kao pogreške. |
| `Program.cs` | Ulazna točka. Pokreće samoprovjeru. `--trace-dir <folder>` zapisuje i jednu JSON Lines datoteku praćenja za svaki scenarij. |
| `SelfTest.cs` | Sedam provjera. Ispisuje `PASS` ili `FAIL` za svaku od njih i izlazi s kodom 1 ako neka provjera ne uspije. |
| `LabPolicy.cs` | Pravila laboratorija povrh SDK-a: `ProveRevision`, čuvar `RequireModern` praćenja `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`, i mali `outputSchema` provjerivač. |
| `Wire.cs` | Snimači i pokretači peerova. |

Peerovi se ne kopiraju. Samoprovjera pokreće zamrznute peerove u
[`../python`](../python/README.md) s `python`, pa svaki jezik komunicira s
istim bajtovima:

| Peer | Namjena |
| --- | --- |
| `auth_error_peer.py` | Suvremeni peer: strogi poslužitelj za 2026-07-28. S `WEATHER_TOKEN=let-me-in`, `get_forecast` radi. Bez toga poziv ne uspijeva uz `-32010`. `--guard-discover` odbija i probu. |
| `legacy_peer.py` | Zamrznuti poslužitelj za 2025-11-25. `--discover-error` određuje način odgovora `server/discover`. |
| `broken_peer.py` | Neaktivni peer koji nikad ne odgovara (`--mode silent`) niti zapisuje ne-JSON (`--mode garbage`). |
| `http_peer.py` | Zamrznuti poslužitelj Streamable HTTP za 2025-11-25 koji odgovara `server/discover` kodom 400, 401 ili 403. |

## Pokretanje

Iz korijenske mape repozitorija:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Očekivani izlaz. Prvi redak prikazuje punu putanju na vašem računalu, a
vremena se razlikuju:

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

Pokretanje traje oko 10 sekundi, uglavnom zbog pokretanja Python procesa. Svako čekanje
ima vremensko ograničenje: probe neaktivnih peerova istječu nakon 0,5 sekundi, neaktivni peerovi ne uspijevaju
unutar 6 sekundi, a svaki scenarij ima rok od 30 sekundi.

Da biste sačuvali zapise prometa, navedite mapu:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Svaka datoteka sadrži po jedan JSON objekt za svaku poruku, s `seq`, `dir`
(`client->server` ili `server->client`), HTTP statusom za HTTP scenarije,
i JSON-RPC `message`. Zapisi prometa za C# ne pohranjuju se u repozitoriju jer svaki putak
provjerava iste činjenice. Izbrišite mapu kad završite.

## Kako se bilježi promet

SDK ne zapisuje promet umjesto vas, pa ga laboratorij bilježi ispod klijenta:

- **stdio.** `RecordingClientTransport` obavija `StdioClientTransport`. Bilježi
  svaku `JsonRpcMessage` poruku koju klijent šalje i svaku poruku koju SDK
  prima.
- **HTTP.** `RecordingHandler`, koji `DelegatingHandler` na `HttpClient` koji
  `HttpClientTransport` se koristi, bilježi svako tijelo zahtjeva i tijelo odgovora
  te status.

`ProveRevision` zatim određuje razdoblje samo na temelju tih poruka. Uspješan
`initialize` dokazuje naslijeđenu verziju. Uspješan `server/discover`, nakon kojeg slijede samo
zahtjevi koji sadrže `io.modelcontextprotocol/protocolVersion` u `_meta`,
dokazuje suvremenu verziju. U svim ostalim slučajevima to nije dokazano.

Suvremeni zapis prometa, skraćena verzija. Ne šalje se `initialize` i svaki zahtjev
sadrži verziju:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Zapis prometa s povratkom na stariju verziju protiv `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Što dokazuje svaka provjera

Pravila u **podebljanom tekstu** citiraju specifikaciju. Redci označeni kao *praksa* predstavljaju
inženjerske odluke ovog laboratorija, a ne zahtjeve specifikacije.

| Provjera | Što dokazuje | Pravilo |
| --- | --- | --- |
| 1. Suvremeni peer, bez `initialize` | Kad je `ProtocolVersion` preostao `null`, klijent dogovara 2026-07-28 s `auth_error_peer.py`. Žičani promet sastoji se točno od `server/discover`, `tools/list`, `tools/call`. Svaki zahtjev nosi verziju u `_meta`. `structuredContent` odgovara `outputSchema`, a `RequireModern` prolazi. | Klijent koji podržava oba razdoblja **SHOULD** najprije poslati probni zahtjev s `server/discover` prije bilo kojeg drugog zahtjeva ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Stari peer vraća se na stariju verziju | `-32601`, `-32602`, a `-32000` u probnom zahtjevu dovodi do `initialize`. `NegotiatedProtocolVersion` radi `2025-11-25`, `get_forecast` i dalje funkcionira, `ProveRevision` označava se kao naslijeđeno i `RequireModern` izaziva iznimku `SilentDowngradeException`. Prazan `{}` rezultat otkrivanja izaziva iznimku `JsonException` i ne šalje `initialize`. | Vraćanje na stariju verziju **MUST NOT** ovisiti o jednoj određenoj šifri pogreške ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Klijent s fiksnom verzijom odbija povratak na stariju verziju | Uz `ProtocolVersion = "2026-07-28"`, klijent izaziva iznimku `McpException` ("does not support the requested protocol version '2026-07-28'") nakon probnog zahtjeva, a prije `initialize`. Na žici je samo `server/discover`, a dokaz nije potvrđen. | Klijent koji podržava samo suvremenu verziju **SHOULD** najprije poslati probni zahtjev kako bi neuspjeh bio deterministički i korisniku prikazao jasnu uputu za daljnje postupanje ([verzioniranje](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. Tihe i nedostupne peerove vremenski se ograničava | Peer koji ignorira probni zahtjev čeka `notifications/cancelled` nakon isteka 0,5 sekundi `DiscoverProbeTimeout`, zatim `initialize`, a završava na 2025-11-25. Klijent s fiksnom verzijom ne uspijeva s istim peerom i dobiva `McpException`. Nedostupan peer, tih ili onaj koji šalje neispravne podatke, ne uspijeva s `TimeoutException` unutar 6 sekundi, a njegov trag ostaje nepotvrđen. | Naslijeđeni poslužitelji obično odgovaraju „pogreškama definiranim implementacijom (često `-32601` ili `-32602`) ili uopće ne odgovaraju“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Ograničenje od 6 sekundi u *praksi*. |
| 5. Autentifikacija nikad ne odabire generaciju | Preko HTTP-a, probni zahtjev s kodom 401 ili 403 izaziva iznimku `HttpRequestException`, a šalje se samo `server/discover` . Prazan odgovor 400 vraća klijenta na 2025-11-25, a klijent s fiksnom verzijom to odbija. Preko stdio-a SDK odgovara na `-32010` probni zahtjev slanjem `initialize`. `LabPolicy.ConnectAsync` blokira ga `initialize` prije nego što stigne do žice, a i dalje dopušta da se `-32601` peer vrati na stariju verziju. | Klijent koji podržava obje generacije **MAY** najprije pokušati poslati suvremeni zahtjev, a ako se dogodi `400 Bad Request` to **SHOULD** provjeriti tijelo odgovora ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). Kodovi 401 i 403 dolaze od [autorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), a ne od verzioniranja. Odbijanje povratka na stariju verziju nakon `-32010` je *u*: ovom laboratoriju namjerno odstupanje od doslovnog teksta specifikacije. |
| 6. Nepodržano nije isto što i neuspjelo | U slučaju starog peera, `resources` nije podržano jer `ServerCapabilities.Resources` je `null`, a ne šalje se `resources/list` . `get_alerts` nije podržano jer `tools/list` ga ne uključuje, a ne šalje se ni `tools/call` . Poziv `get_forecast` bez tokena ne uspijeva s `-32010`, a klijent ostaje na 2026-07-28 bez `initialize`. | *Praksa.* Nepodržano znači odabrati drugi put. Neuspjeh znači istražiti problem. |
| 7. Negativni slučaj za izlaznu shemu | Uz `--bad-output`, oba peera vraćaju `"temperature_c": "warm"` i bez `conditions`. `CallToolAsync` vraća taj rezultat bez pogreške u obje generacije. `TryToolAsync` provjerava ga prema `outputSchema` i prijavljuje `failed`. | Poslužitelji **MUST** vraćati strukturirane rezultate koji su u skladu s izlaznom shemom, a klijenti **SHOULD** provjeravati ih ([alata](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Svaka provjera ne uspijeva iz odgovarajućeg razloga. Kad su provjera dopuštenja u
`RefusePermissionDowngrade` i provjera sheme bile onemogućene, provjere 5 i 7
nisu uspjele, a izvođenje je završilo kodom 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Ponašanje SDK-a 2.4.1

Ova ponašanja proizlaze iz gore navedenih izvođenja i iz
[`McpClientImpl.cs` u verziji v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
Samoprovjera potvrđuje svako od njih, pa će promjena SDK-a koja ih izmijeni uzrokovati neuspjeh
izvođenja.

- **Svaka pogreška JSON-RPC-a u probnom zahtjevu dovodi do povratka na stariju verziju,** osim `-32020`, `-32021`,
  i `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  To obuhvaća i `-32010`. SDK pogrešku dopuštenja ne tretira posebno,
  zbog čega laboratorij omata `ConnectAsync`.
- **Odgovori HTTP 400 i 404 dovode do povratka na stariju verziju. Ostali statusi ne**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Odgovor 401 ili 403 prikazuje se kao `HttpRequestException`, pa SDK preko HTTP-a
  već odbija tumačiti pogrešku dopuštenja kao pokazatelj generacije.
- **Istek vremena probnog zahtjeva dovodi do povratka na stariju verziju**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Klijent također šalje `notifications/cancelled` za probni zahtjev.
- **Klijent s fiksnom verzijom ipak šalje probni zahtjev,** i zatim izaziva iznimku `McpException` prije
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Poruka navodi da poslužitelj „izgleda kao da zahtijeva rukovanje initialize“
  čak i kad je probni zahtjev odbijen s `-32010`. Pregledajte trag da biste pronašli
  stvarni uzrok.
- **Prazan rezultat otkrivanja nije signal za rezervni postupak.** `{}` izaziva iznimku
  `JsonException` jer obavezni `DiscoverResult` članovi nedostaju. Tablica stdio u lekciji
  smatra „rezultat koji nije `DiscoverResult`”
  zastarjelim, a Pythonov laboratorij koristi rezervni postupak. C# klijent umjesto toga odmah javlja pogrešku.
- **Klijent ne provjerava `structuredContent`.** `CallToolAsync`
  vraća sadržaj koji krši `outputSchema` bez pogreške. Provjerite ga
  sami, kao što `TryToolAsync` čini.
- **Čitač stdio odbacuje retke koji nisu JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Čvor koji šalje besmislice izgleda isto kao onaj koji šuti, a snimač
  ne može vidjeti te retke jer se nalazi iznad parsera.

`SchemaCheck` u `LabPolicy.cs` pokriva samo ključne riječi koje upotrebljavaju sheme laboratorija:
`type`, `enum`, `required`, `properties`, `items`, i `false` shema. U
produkciji upotrijebite potpuni validator JSON Schema 2020-12.

## NEPROVJERENO

Ovi slučajevi nisu obuhvaćeni testiranjem, pa ovaj README ne iznosi tvrdnje o njima osim
onoga što navodi izvorni kod SDK-a:

- **`-32022` s zajedničkom verzijom ili bez zajedničke verzije.** Zamrznuti
  čvorovi podržavaju samo jednu modernu verziju, pa ne mogu pokrenuti SDK-ov
  put ponovnog pokušaja
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` i `-32021` na sondi.** Nijedan zamrznuti čvor ih ne šalje. Izvorni
  kod ponovno baca obje iznimke bez zamjenskog postupka
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, preusmjeravanja i HTTP vremenska ograničenja.** `http_peer.py` samo
  odgovara na 400, 401 i 403.
- **Linux i macOS.** Samotestiranje je prošlo samo na Windowsu. CI ga pokreće na
  `ubuntu-24.04`, što još nije zabilježeno za ovaj projekt.
- **Hladna pokretanja.** Čvorovi koji odgovaraju dobivaju vremensko ograničenje od 10 sekundi
  `DiscoverProbeTimeout`, kao što [C# kartica](../../cards/csharp.md) sugerira.
  Samotestiranje nije mjereno na opterećenom agentu za izgradnju.
- **OAuth i `subscriptions/listen`.** Laboratorij ne obuhvaća ni jedno ni drugo.

Vratite se na [pregled lekcije](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->