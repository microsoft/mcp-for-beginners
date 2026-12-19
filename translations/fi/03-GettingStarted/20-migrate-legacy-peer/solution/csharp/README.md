# Siirrä marraskuun vertaispalvelin C:n# SDK

> Tämä oppitunti käsittelee [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä samoja jäädytettyjä vanhoja ja uusia MCP-vertaisohjelmia kuin
[Python-ratkaisussa](../python/README.md) virallisella C:n# SDK:lla,
`ModelContextProtocol` versiolla 2.4.1, ja selvitä viestiliikenteestä, mitä versiota käytettiin. Lue ensin
oppitunnin [yleiskatsaus](../../README.md) ja [C:n# kortti](../../cards/csharp.md)
.

Itsetesti vastaa samoihin kysymyksiin C:stä# kuin Python-testit vastaavat
Pythonista:

- Pääseekö asiakas versioon 2026-07-28 ilman `initialize` kättelyä?
- Palaako se versioon 2025-11-25 vain, jos sallit sen?
- Epäonnistuuko hiljainen alennus äänekkäästi?
- Pidetäänkö ”ei tuettu” ja ”epäonnistui” erillään?

## Edellytykset

- **..NET SDK 10.0.404.** Projekti kohdistuu versioon `net10.0`.
- **Python 3.10 tai uudempi** käyttämälläsi `PATH` kuten `python`. CI käyttää versiota 3.13.17. Vertaisohjelmat käyttävät vain Pythonin vakiokirjastoa, joten mitään ei tarvitse asentaa
  pipillä. Jos haluat käyttää toista tulkkia, aseta
  ympäristömuuttuja, `PYTHON` esimerkiksi
  Ainoa NuGet-paketti on `$env:PYTHON = "py"`.

SDK-versio `ModelContextProtocol` . Tämän jälkeen `dotnet restore`,
itsetesti ei tarvitse verkkoyhteyttä: kaikki vertaisohjelmat suoritetaan omalla koneellasi, ja HTTP
vertaisohjelma kuuntelee osoitteessa `127.0.0.1`.

## Tämän kansion sisältö

| Tiedosto | Käyttötarkoitus |
| --- | --- |
| `MigrationLab.csproj` | Konsolisovellus. Käsittelee varoituksia virheinä. |
| `Program.cs` | Aloituskohta. Suorittaa itsetestin. `--trace-dir <folder>` kirjoittaa myös jokaisesta skenaariosta yhden JSON Lines -jäljityksen. |
| `SelfTest.cs` | Seitsemän tarkistusta. Tulostaa kullekin `PASS` tai `FAIL` ja palauttaa koodin 1, jos jokin tarkistus epäonnistuu. |
| `LabPolicy.cs` | Laboratorion säännöt SDK:n päällä: `ProveRevision`, jäljityksen suojatarkistus, `RequireModern` sekä pieni `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`tarkistin. `outputSchema` Tallentimet ja vertaisohjelmien käynnistimet. |
| `Wire.cs` | Vertaisohjelmia ei kopioida. Itsetesti käynnistää jäädytetyt vertaisohjelmat hakemistossa |

kansioon
[`../python`](../python/README.md) kanssa, joten kaikki kielet käyttävät `python`täsmälleen samoja tavuja:
Vertaisohjelma

| Käyttötapa | Uusi vertaisohjelma: tiukka 2026-07-28-palvelin. Kun |
| --- | --- |
| `auth_error_peer.py` | on käytössä, se toimii. Ilman sitä kutsu epäonnistuu virheeseen `WEATHER_TOKEN=let-me-in`, `get_forecast` kieltäytyy myös kokeilusta. `-32010`. `--guard-discover` Jäädytetty 2025-11-25-palvelin. |
| `legacy_peer.py` | määrittää, miten se vastaa `--discover-error` Kuollut vertaisohjelma, joka ei koskaan vastaa `server/discover`. |
| `broken_peer.py` | tai kirjoita muuta kuin JSONia (`--mode silent`) Jäädytetty 2025-11-25 Streamable HTTP -palvelin, joka vastaa (`--mode garbage`). |
| `http_peer.py` | tilakoodilla 400, 401 tai 403. `server/discover` Suorittaminen |

## Suorita

tietovaraston juuresta:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Odotettu tuloste. Ensimmäisellä rivillä näkyy koko polku omalla koneellasi, ja ajat vaihtelevat:
Suoritus kestää noin 10 sekuntia, pääasiassa Python-prosessien käynnistymisen vuoksi. Kaikki odotusajat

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

on rajattu: hiljaisten vertaisohjelmien kokeilun aikakatkaisu on 0,5 sekuntia, kuolleet vertaisohjelmat epäonnistuvat
6 sekunnin kuluessa, ja kunkin skenaarion aikaraja on 30 sekuntia.
Jätä viestiliikenteen jäljitykset talteen antamalla kansio:

Jokaisessa tiedostossa on yksi JSON-objekti viestiä kohden, ja siinä on

```powershell
dotnet run --no-build -- --trace-dir traces
```

tai `seq`, `dir`
(`client->server` , HTTP-skenaarioiden HTTP-tilakoodi, `server->client`)ja JSON-RPC
. C:n `message`jäljityksiä ei tallenneta versionhallintaan, sillä jokainen suoritus# tarkistaa samat asiat. Poista kansio, kun olet valmis.
Viestiliikenteen tallentaminen

## SDK ei kirjaa viestiliikennettä puolestasi, joten laboratorio tallentaa sen asiakkaan alapuolella:

stdio

- **kietoo.** `RecordingClientTransport` . Se `StdioClientTransport`tallentaa jokaisen
  asiakkaan lähettämän ja jokaisen SDK:n `JsonRpcMessage` takaisin lukeman viestin.
  HTTP
- **, a.** `RecordingHandler`käyttää `DelegatingHandler` -palvelimella ja tallentaa jokaisen pyynnön rungon sekä vastauksen `HttpClient` tilakoodin ja rungon.
  `HttpClientTransport` määrittää sitten aikakauden pelkästään näiden viestien perusteella. Onnistunut
  todistaa vanhan protokollan. Onnistunut

`ProveRevision` , jota seuraavat vain
`initialize` pyynnöt, joissa on `server/discover`-otsake
todistaa uuden protokollan. Kaikki muu jää todistamatta. `io.modelcontextprotocol/protocolVersion` Uuden protokollan jäljitys lyhennettynä. Yhtään `_meta`,
ei lähetetä, ja jokaisessa pyynnössä on versio:

Varajärjestelyjäljitys vertaisohjelmaa vastaan `initialize` Mitä kukin tarkistus todistaa
Säännöt, jotka on kirjoitettu

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

lihavoituina `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## ovat määrityksestä lainattuja. Merkinnällä

käytäntö **varustetut rivit ovat tämän** laboratorion teknisiä valintoja, eivät määrityksen vaatimuksia. *Tarkistus* Mitä se todistaa
Sääntö

| 1. Uusi vertaisohjelma, ei | Kun | on käytössä, asiakas neuvottelee version 2026-07-28 käyttämällä |
| --- | --- | --- |
| . Viestiliikenne on täsmälleen `initialize` | . Jokaisessa pyynnössä on versionumero kohdassa `ProtocolVersion` vastaa `null`-arvoa, ja `auth_error_peer.py`onnistuu. `server/discover`, `tools/list`, `tools/call`Sekä vanhaa että uutta aikakautta tukeva asiakas `_meta`. `structuredContent` PITÄISI `outputSchema`kokeilla ensin käyttämällä `RequireModern` ennen muita pyyntöjä | stdio **2. Vanha vertaisohjelma johtaa varaversioon** , ja `server/discover` kokeilun yhteydessä johtavat kumpikin tulokseen ([toimii edelleen,](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| ilmaisee vanhan protokollan käytön ja | `-32601`, `-32602`heittää poikkeuksen `-32000` . Tyhjä `initialize`. `NegotiatedProtocolVersion` discover-tulos heittää poikkeuksen `2025-11-25`, `get_forecast` eikä lähetä yhtään `ProveRevision` Varaversioon siirtyminen `RequireModern` EI SAA `SilentDowngradeException`perustua yhteen tiettyyn virhekoodiin `{}` stdio `JsonException` 3. Kiinnitetty asiakas kieltäytyy alemman version käytöstä `initialize`. | Kun **on käytössä, asiakas heittää poikkeuksen** ”ei tue pyydettyä protokollaversiota '2026-07-28'” ([kokeilun jälkeen ja ennen](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| . Viestiliikenne sisältää vain | , eikä asiaa ole todistettu. `ProtocolVersion = "2026-07-28"`Vain uutta protokollaa tukeva asiakas `McpException` (PITÄISI) kokeilla ensin, jotta se epäonnistuu ennustettavasti ja ”antaa käyttäjälle toimintakelpoisen virheilmoituksen” `initialize`versiointi `server/discover`4. Hiljaisilla ja kuolleilla vertaisohjelmilla on aikarajat | Vertaisohjelma, joka sivuuttaa kokeilun, saa virheen **0,5 sekunnin** aikakatkaisun jälkeen, sitten ([, ja käyttää lopulta versiota 2025-11-25. Kiinnitettynä sama vertaisohjelma epäonnistuu virheeseen](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| . Kuollut vertaisohjelma, joka on hiljaa tai kirjoittaa roskaa, epäonnistuu | 6 sekunnin kuluessa, ja sen jäljitys jää todistamattomaksi. `notifications/cancelled` Vanhat palvelimet vastaavat ”toteutuskohtaisilla virheillä, `DiscoverProbeTimeout`yleensä `initialize`tai `McpException`tai eivät lainkaan” `TimeoutException` stdio | . Kuuden sekunnin aikaraja on (käytäntö `-32601` 5. Todennus ei valitse aikakautta `-32602`) HTTP:n kautta kokeilun aikainen 401- tai 403-virhe aiheuttaa poikkeuksen ([, ja vain](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))lähetetään. Tyhjä 400-vastaus johtaa varaversioon 2025-11-25, ja kiinnitetty asiakas kieltäytyy siitä. stdio-yhteydessä SDK vastaa *kokeiluun lähettämällä*. |
| estää pyynnön | ennen kuin se päätyy viestiliikenteeseen ja sallii silti `HttpRequestException`vertaisohjelman varaversioon siirtymisen. `server/discover` Kaksiaikakautinen asiakas `-32010` VOI `initialize`. `LabPolicy.ConnectAsync` kokeilla ensin uudella pyynnöllä, ja kun se saa `initialize` vastauksen, sen `-32601` PITÄISI | tarkastaa runko **Streamable HTTP -yhteydessä. 401- ja 403-virheet johtuvat** käyttöoikeuksista `400 Bad Request` , eivät versioinnista. Varaversioon siirtymisestä kieltäytyminen virheen **jälkeen on** käytäntö ([laboratorion tarkoituksellinen poikkeama määrityksen kirjaimellisesta tulkinnasta.](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))6. Ei tuettu ei tarkoita epäonnistunutta [Vanhaa vertaisohjelmaa vastaan](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)ei ole tuettu, koska `-32010` on *, eikä yhtään*: lähetetä. |
| ei ole tuettu, koska | ei sisällä sitä, eikä yhtään `resources` lähetetä. Kutsu ilman tunnistetta epäonnistuu virheeseen `ServerCapabilities.Resources` , ja asiakas pysyy versiossa 2026-07-28 ilman `null`Käytäntö `resources/list` Ei tuettu tarkoittaa, että valitaan toinen tapa. Epäonnistunut tarkoittaa, että asia selvitetään. `get_alerts` 7. Tulosskeeman negatiivinen tapaus `tools/list` Kun `tools/call` on käytössä, molemmat vertaisohjelmat palauttavat `get_forecast` eikä `-32010`palaudu kyseiseen tulokseen virheettä kummallakin aikakaudella. `initialize`. | *tarkistaa sen.* -arvoa vasten ja ilmoittaa |
| Palvelinten | ON `--bad-output`palautettava tulosskeeman mukaisia jäsenneltyjä tuloksia, ja asiakkaiden `"temperature_c": "warm"` PITÄISI `conditions`. `CallToolAsync` validoida ne `TryToolAsync` tools `outputSchema` Jokainen tarkistus epäonnistuu oikeasta syystä. Kun käyttöoikeustarkistus kohdassa `failed`. | ja skeematarkistus poistettiin käytöstä, tarkistukset 5 ja 7 **epäonnistuivat ja suoritus päättyi koodiin 1:** SDK 2.4.1:n toiminta **Nämä toimintatavat perustuvat yllä oleviin suorituksiin ja** versioon v2.4.1 ([Itsetesti varmistaa jokaisen niistä, joten SDK:n muutos, joka muuttaa näitä toimintatapoja, saa](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

suorituksen epäonnistumaan.
`RefusePermissionDowngrade` Mikä tahansa JSON-RPC-virhe kokeilussa johtaa varaversioon
paitsi

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## ja

L380-L392
[`McpClientImpl.cs` Tähän sisältyy](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
. SDK ei käsittele käyttöoikeusvirhettä erityistapauksena, minkä
vuoksi laboratorio kietoo

- **HTTP 400- ja 404-virheet johtavat varaversioon. Muut tilakoodit eivät,** L393-L408 `-32020`, `-32021`,
  401- tai 403-virhe näkyy muodossa `-32022`
  ([, joten HTTP-yhteydessä SDK](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  kieltäytyy jo tulkitsemasta käyttöoikeusvirhettä aikakaudeksi. `-32010`Kokeilun aikakatkaisu johtaa varaversioon
  L409-L414 `ConnectAsync`.
- **Asiakas lähettää kokeilua varten myös**
  ([.](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Kiinnitetty asiakas kokeilee silti ensin `HttpRequestException`ja heittää sitten poikkeuksen
  ennen
- **L437-L449**
  ([Ilmoituksessa sanotaan, että palvelin ”näyttää edellyttävän initialize-kättelyä”,](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  vaikka kokeilu hylättiin virheellä `notifications/cancelled` . Katso jäljityksestä
- **todellinen syy.,** Tyhjä discover-tulos ei ole merkki varaversioon siirtymisestä `McpException` heittää poikkeuksen
  `initialize`
  ([koska pakollisia](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  jäseniä puuttuu. Oppitunnin
  stdio-taulukossa tulosta, joka ei ole `-32010`käsitellään
  vanhana protokollana, ja Python-laboratorio siirtyy varaversioon. C:n
- **asiakas epäonnistuu sen sijaan äänekkäästi..** `{}` Mikä kunkin tarkistuksen toiminta osoittaa
  `JsonException` Ei tuettu tarkoittaa, että valitaan toinen tapa. Epäonnistunut tarkoittaa, että asia selvitetään. `DiscoverResult` Odotettu tuloste.
  Mitä kukin tarkistus todistaa `DiscoverResult`Säännöt
  Tämän kansion sisältö# Suorittaminen
- **Asiakas ei validoi `structuredContent`.** `CallToolAsync`
  palauttaa sisältöä, joka rikkoo `outputSchema` ilman virhettä. Validoi se
  itse, kuten `TryToolAsync` tekee.
- **stdio-lukija hylkää rivit, jotka eivät ole JSON-muotoisia**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Roskaa kirjoittava vertaisprosessi näyttää samalta kuin hiljainen, eikä tallennin
  näe näitä rivejä, koska se toimii jäsennintä ylempänä.

`SchemaCheck` kohdassa `LabPolicy.cs` kattaa vain ne avainsanat, joita laboratorion skeemat käyttävät:
`type`, `enum`, `required`, `properties`, `items`, sekä `false` skeema.
Tuotannossa käytä täysimittaista JSON Schema 2020-12 -validaattoria.

## VAHVISTAMATON

Näitä tapauksia ei ole testattu, joten tässä README-tiedostossa ei väitetä niistä muuta kuin
mitä SDK:n lähdekoodi kertoo:

- **`-32022` yhteisen version kanssa tai ilman yhteistä versiota.** Kiinteästi määritellyt
  vertaisprosessit tukevat vain yhtä uudenaikaista versiota, joten ne eivät voi käynnistää SDK:n
  uudelleenyrityspolkua
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` ja `-32021` koettimessa.** Yksikään kiinteästi määritelty vertaisprosessi ei lähetä niitä. Lähdekoodi
  heittää molemmat uudelleen ilman varavaihtoehtoa
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404-, 405- ja 5xx-virheet, uudelleenohjaukset sekä HTTP-aikakatkaisut.** `http_peer.py` vain
  vastaavat 400-, 401- ja 403-virheisiin.
- **Linux ja macOS.** Itsetesti läpäistiin vain Windowsissa. CI suorittaa sen
  `ubuntu-24.04`, mitä ei ole vielä havaittu tässä projektissa.
- **Kylmäkäynnistykset.** Vastaavat vertaisprosessit saavat 10 sekunnin
  `DiscoverProbeTimeout`aikakatkaisun, kuten [C# kortti](../../cards/csharp.md) ehdottaa.
  Itsetestiä ei ole vielä mitattu kuormitetulla koontiagentilla.
- **OAuth ja `subscriptions/listen`.** Laboratorio ei kata kumpaakaan.

Palaa takaisin [oppitunnin yleiskatsaukseen](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->