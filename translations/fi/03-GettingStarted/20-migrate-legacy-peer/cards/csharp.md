# C# siirtymäkortti

> Tämä oppitunti käsittelee [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä tätä korttia siirtääksesi C-# MCP-vertaisohjelman versiosta 2025-11-25 versioon
2026-07-28 virallisella C-# SDK:n versiolla 2.4.1. Se kattaa päivityksen versiosta 2.4.0 versioon 2.4.1
, tilattoman HTTP:n, ensin löytämiseen perustuvat asiakkaat, vanhentuneet rajapinnat ja sen, missä
Tasks-laajennus sijaitsee.

## Valitse kirjasto

- **Virallinen SDK.** Käytä C-# SDK:ta 2.4.1 .NET SDK 10.0.404:llä (runtime 10.0.15),
  kohteena `net10.0`. C-# kuuluu tasoon 1
  [SDK-luettelossa](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hosting, riippuvuuksien injektointi ja stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP -palvelimet
    (`WithHttpTransport` ja `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 tulee molempien pakettien mukana.
- **Yksi paketti, molemmat versiot.** Toisin kuin Javassa, erillistä ”modernia”
  pakettia ei ole. Valitset version käyttämällä palvelimella `ProtocolVersion` ja
  asiakasasetuksissa.

## Versiosta 2.4.0 versioon 2.4.1

[Versio 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
julkaistiin 2026-12-04. Kyseessä on serialisointikorjaus, ei protokollamuutos. The
[vertailunäkymä](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
ei koske asiakkaan löytämis- tai neuvottelukoodia. Muutoksia on kolme:

- **Annoteeritud sisältö
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  Versiossa 2.4.0 sisältö, jossa on `annotations` ja resurssilinkit, joissa on `icons`
  eivät serialisoituneet. Asiakas sai virheen `-32603` ”Tapahtui virhe.” Versio 2.4.1
  korjaa tämän.
- **Null-ominaisuudet
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Sarjallistimen oletusasetukset kirjoittavat nyt `null` käyttäjän määrittämiä ominaisuuksia,
  kohteessa `structuredContent` ja asiakkaiden lähettämissä työkalun argumenteissa. Protokollatyypit
  jättävät edelleen null-jäsenet pois. Tasks-palvelin kirjoittaa nyt aina `ttlMs`
  (`null` tarkoittaa rajoittamatonta), eikä version 2.4.0 Tasks-asiakas pysty lukemaan arvoa
  `"ttlMs": null`. Päivitä Tasks-asiakkaat ensin tai aseta säilölle äärellinen arvo
  `DefaultTimeToLive`.
- **Sampling-media
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Sampling-kuva- ja äänitietoja ei enää koodata base64-muotoon kahdesti.

Mikään näistä muutoksista ei vaikuta tämän oppitunnin esimerkkikutsuihin. Jokainen C-# esimerkki
on rakennettu käyttäen `0 Warning(s)` ja `0 Error(s)` ja sen testit läpäistiin molemmissa
versioissa. Sopimustarkistukset kohteessa
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) osoittavat nämä kaksi
korjausta. Versiossa 2.4.0 ne epäonnistuvat odotetusta syystä:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Palvelin: tilaton HTTP on oletusarvo

`HttpServerTransportOptions.SessionMode` oletusarvona on
`HttpServerSessionMode.Stateless` alkaen versiosta 2026-07-28 (SEP-2567). `Stateless` on
kätevä ominaisuus, joka käyttää asetusta `SessionMode`: `Stateless = true` valitsee
`HttpServerSessionMode.Stateless`. Oppitunnin esimerkeissä se määritetään eksplisiittisesti, jotta
tarkoitus näkyy:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | version 2026-07-28 pyynnöt | `initialize` asiakkaille |
| --- | --- | --- |
| `Stateless` (oletusarvoisesti) | Käsitellään pyyntö kerrallaan. Ei `Mcp-Session-Id`-arvoa; GET, DELETE ja `/sse` eivät ole käytössä. | Ei istuntoa; jokainen pyyntö käsitellään itsenäisesti. |
| `Stateful` | Hylätään virheellä `-32022`, joten kaksipolkuinen asiakas siirtyy alempaan versioon. | Muodosta istunto. |
| `StatefulForInitializeClients` | Käsitellään pyyntö kerrallaan samassa päätepisteessä. | Muodosta istunto. Käytä tätä asiakkaiden asteittaiseen siirtämiseen. |

Tilaton tila ei voi lähettää palvelimelta asiakkaalle suuntautuvia pyyntöjä. Käytä sen sijaan usean kierroksen
pyyntöjä (`input_required`) ; katso
[oppitunti 18](../../18-multi-round-trip/README.md). Istuntojen kanssa järkevät asetukset, kuten
, ja `IdleTimeout`, `MaxIdleSessionCount`, ovat vanhentuneita, kun
`EventStreamStore`, määrittää, mitä palvelin hyväksyy: `MCP9006`.

`McpServerOptions.ProtocolVersion` määrittää, mitä palvelin hyväksyy:

- `null`: kaikki viisi versiota. `initialize` asiakkaat saavat pyytämänsä version
  tai `2025-11-25`. Löytämistä käyttävät asiakkaat saavat `2026-07-28`.
- `"2026-07-28"`: palvelin hylkää `initialize`.
- Aiemman arvon: palvelin hylkää version 2026-07-28 pyyntökohtaiset metatiedot.

## Asiakas: ensin löytämisyritys, sitten varavaihtoehto

`McpClientOptions.ProtocolVersion` ohjaa neuvottelua:

- **`null` (oletusarvo).** Asiakas suosii versiota 2026-07-28 ja tekee koetunnustelun käyttäen
  `server/discover`. Jos koetunnustelu aiheuttaa virheen tai aikakatkaistaan, asiakas siirtyy käyttämään
  `initialize` kättelyä ja valitsee alemman version palvelimen tarjoamista versioista.
- **`"2026-07-28"`.** Tämä on sekä pyydetty että vähimmäisversio.
  Asiakas ei koskaan siirry alempaan versioon, vaan heittää `McpException` sen sijaan. Jokainen
  pyyntö sisältää `io.modelcontextprotocol/protocolVersion` kohteessa `_meta`.
- **Aiempi versio, kuten `"2025-11-25"`.** Asiakas ohittaa koetunnustelun
  ja käyttää `initialize`.

Koetunnustelun odotusaika on `DiscoverProbeTimeout`, oletusarvoisesti 5 sekuntia. Hitaasti käynnistyvä
stdio-aliprosessi, kuten `dotnet` DLL:n lataaminen kuormitetulla koontiagentilla, voi ylittää tämän ajan
. Tällöin versioon kiinnitetty asiakas heittää virheen ”Palvelin ei tue pyydettyä
protokollaversiota '2026-07-28'”, ja versioon kiinnittämätön asiakas siirtyy hiljaisesti versioon
`initialize`. Pidennä aikakatkaisua hitaasti käynnistyville vertaisohjelmille:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Näin kävi versiota 2.4.1 validoitaessa. Kun useita testikokonaisuuksia ajettiin samanaikaisesti,
oppituntien 17 ja 18 stdio SDK -asiakastestit epäonnistuivat tällä virheellä. Ajettaessa
erikseen molemmat testikokonaisuudet läpäistiin kahdesti.

## Vanhentuneet rajapinnat antavat käännösaikaisia varoituksia

Roots, sampling ja logging käyttävät yhteistä diagnostiikka- `MCP9005`viestiä. Kunkin viestin teksti on
” *ominaisuus* ominaisuus on vanhentunut spesifikaatioversiosta 2026-07-28 alkaen
ja se voidaan poistaa tulevassa versiossa. Lisätietoja on SEP-2577:ssä.”
Vanhentuneet jäsenet:

- Roots: `McpClientHandlers.RootsHandler` ja `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, molemmat `McpServer.SampleAsync`
  ylikuormitusta, `McpServer.AsSamplingChatClient`ja
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Käsittele jokaista varoitusta siirtotehtävänä. Siirrä palvelimelta asiakkaalle suuntautuvat pyynnöt
usean kierroksen pyynnöiksi sen sijaan, että vaimentaisit varoituksen. Jos sinun on
säilytettävä vanhoille vertaisohjelmille tarkoitettu kutsu, vaimenna `MCP9005` vain kyseisen kutsun ympäriltä. Muita
etsittäviä vanhentuneita rajapintoja: `MCP9004` (vanhanmallinen SSE), `MCP9006` (vain istuntoihin liittyvät
HTTP-asetukset), ja `MCP9007` (`AuthorizationRedirectDelegate`; käytä
`AuthorizationCallbackHandler`). Katso
[diagnostiikkaluettelo](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Tämän tietovaraston C-# esimerkit kääntyvät ilman varoituksia, joten yksikään niistä ei
kutsu näitä rajapintoja.

## Tasks on erillinen paketti

Tasks-laajennus toimitetaan pakettina
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Sen paketti riippuu täsmälleen versiosta `ModelContextProtocol [2.4.1]`, joten päivitä molemmat
yhdessä. Sitä ei ole merkitty kokeelliseksi.

- Palvelin: `WithTasks(store)` ilmoittaa tukevansa versiota `io.modelcontextprotocol/tasks` ja
  palvelee sitä `tasks/get`, `tasks/update`, ja `tasks/cancel`.
- Asiakas: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, ja
  `CallToolWithPollingAsync`.

Kaksi itse korjattavaa puutetta:

- `InMemoryMcpTaskStore` ei sido tehtävää sen kutsujaan.
- Pyyntöä `tasks/cancel` käsittelevä käsittelijä hyväksyy pyynnön, vaikka säilö
  hylkää sen. Peruutuksen hylkäämiseksi säilön on heitettävä poikkeus.

C- [Tasks-esimerkki# näyttää käyttöönoton, kyselyn, peruutuksen ja säilön, joka sitoo kunkin tehtävän sen kutsujaan.](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
osoittaa käyttöönoton, kyselyn, peruutuksen ja säilön, joka sitoo kunkin tehtävän sen kutsujaan.

## Suorita se

Käytä .NET SDK 10.0.404:ää ja Python 3.13.17:ää. Python-testit käyttävät vain
vakiokirjastoa. Aloita kunkin koodilohkon suoritus tietovaraston juuresta.

Tilaton ydin
([oppitunti 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Usean kierroksen pyynnöt
([oppitunti 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Moduulin 03 savutestit ja SDK-sopimustarkistukset: käännä seitsemän projektia, jotka on lueteltu
kohdassa [.NET-testiohje](../../tests/dotnet/README.md), ja suorita sitten:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Versiolla 2.4.1 tulosten pitäisi olla seuraavat:

- **Kääntyy:** `0 Warning(s)` ja `0 Error(s)` kullekin projektille.
- **Oppitunnin 17 protokollatesti:** `Ran 5 tests` ja `OK`.
- **Oppitunnin 17 jäljitystesti:** `Ran 1 test` ja `OK`. Testi toistaa jaetun verkkoviestinnän jäljityksen kaikki
  yhdeksän vaihetta alkaen arvosta
  `first-request-without-discovery` arvoon `missing-envelope`.
- **Oppitunnin 18 protokollatesti:** `Ran 5 tests` ja `OK`.
- **Savutestit:** kolme `PASS contract` riviä (protokollan kiinnitys, nullable
  strukturoitu tuloste ja annotoitu sisältö), sitten
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** viisi `PASS` tarkistusta ja sitten
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Nämä tarkistukset kattavat löytämisen, pyyntökohtaisen kääreen ja versiovirheet,
välimuistivihjeet, kutsujaan sidotut tunnisteet, usean kierroksen pyynnöt ja Tasks-
laajennuksen. Ne eivät kata `subscriptions/listen` tai valtuutusta.

## Suorita vanhan vertaisohjelman testi

Tämän [C-# siirtymän itsetesti](../solution/csharp/README.md) ohjaa jäädytettyjä
Python-vertaisohjelmia kohteessa [`solution/python`](../solution/python/README.md) SDK:n versiolla
2.4.1. Se tallentaa verkkoviestinnän ja todistaa, mitä versiota käytettiin. Tarvitset Pythonin
version 3.10 tai uudemman omassa `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Tuloksena pitäisi olla seitsemän `PASS` tarkistusta, sitten
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Ajo vahvistaa yllä kuvatun asiakkaan toiminnan ja näyttää lisätietoja, joita tämä
kortti ei muuten käsittele:

- **Kaikki JSON-RPC-virheet koetunnustelussa johtavat siirtymiseen alempaan versioon,** mukaan lukien `-32601`,
  `-32602`, `-32000`, ja käyttöoikeusvirhe `-32010`. Stdion kautta
  versioon kiinnittämätön asiakas lähettää `initialize` seuraavan `-32010`jälkeen. Laboratorion
  `ConnectAsync` kääre pysäyttää tämän `initialize` ennen kuin se päätyy verkkoon.
- **HTTP 401- ja 403-virheet eivät johda siirtymiseen alempaan versioon.** Ne välittyvät sellaisinaan virheinä
  `HttpRequestException`, ja vain `server/discover` lähetetään. Tyhjä
  HTTP 400 johtaa siirtymiseen alempaan versioon.
- **Koetunnustelun aikakatkaisun jälkeen lähetetään `notifications/cancelled`,** ja sitten `initialize`.
- **Versioon kiinnitetty asiakas tekee silti koetunnustelun,** ja heittää sitten virheen `McpException` ennen
  `initialize`. Kun `-32010`on tapahtunut, viestissä lukee edelleen, että palvelin ”näyttää
  vaativan initialize-kättelyn”, joten tarkista jäljityksestä todellinen syy.
- **Tyhjä `{}` löytämistulos aiheuttaa virheen `JsonException`** sen sijaan, että siirryttäisiin alempaan versioon
  .
- **Asiakas ei validoi arvoa `structuredContent` sitä vastaan `outputSchema`.**
  Validoi se itse.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->