# Testaa .NET-esimerkit paikallisesti

Tämä oppitunti perustuu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Siinä käytetään virallista C# SDK 2.4.1.

## Mitä opit

Käytä tätä valinnaista, jatkotason viitettä yhdessä oppitunnin
[Testaus ja virheenkorjaus](../../08-testing/README.md).
kanssa. Se kuuluu oppitunnin 45–90 minuutin arvioon, johon valmisteluaikaa ei lasketa.
Käännät esimerkit, suoritat paikallisen tarkistuksen viidelle palvelimelle ja erotat
työkalun tuloksen live-mallin testistä.

## Edellytykset

Suorita ensin oppitunti [Ensimmäinen .NET-palvelin](../../01-first-server/solution/dotnet/README.md).
Jos haluat kerrata asiakkaita, työkaluja ja siirtoja, katso
[Keskeiset käsitteet](../../../01-CoreConcepts/README.md).
Käytä koko repositoriokloonia, PowerShell 7:ää ja
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15). Pelkkä runtime ei riitä esimerkkien kääntämiseen.

Jos SDK ei ole polussa `PATH`, aseta `DOTNET_HOST_PATH` sen arvoksi `dotnet`
sen suoritettava tiedosto ja `DOTNET_ROOT` sen asennushakemisto.

## Miten tarkistus toimii

Yksi *savutesti* tarkistaa muutaman olennaisen toiminnon päästä päähän. Tässä käynnistetään
käännetyt Debug-kokoonpanot ((DLL-tiedostot)), etsitään kunkin palvelimen ominaisuudet ja
kutsutaan sen työkaluja. Paikallinen korvike vastaa mallipyyntöön; pilvipalvelun
tunnistetietoja ei tarvita.

## Rakenna ja suorita

### Vaihe 1: Rakenna esimerkit

Suorita tämä PowerShell-lohko repositorion juuresta:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### Vaihe 2: Suorita savutesti

Suorita samassa päätelaitteessa:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Onnistuneen suorituksen kaksi viimeistä riviä ovat:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Jos PowerShell ei löydä SDK:ta, suorita `& $dotnet --list-sdks` ja etsi
`10.0.404`. Jos DLL puuttuu, suorita vaihe 1 uudelleen repositorion juuresta:
suoritusohjelma etsii tiedostoa `bin/Debug/net10.0`, ei Release-käännöstä.

## Mitä testit kattavat

Asiakas pyytää `2026-07-28` turvautumatta vanhempaan versioon.
Se käyttää `server/discover` selvittääkseen, mitä kukin palvelin tukee, `tools/list`
luetellakseen sen työkalut ja `tools/call` kutsuakseen niitä. Testeillä tarkistetaan myös
tulostyypit, välimuistitiedot, toistettava järjestys ja tuettoman
version virhe (`-32022`). HTTP-pyynnöt sisältävät omat reititystietonsa;
ne eivät tarvitse vanhaa alustusvaihtoa tai istunto-otsaketta.

Aritmetiikan yksikkötestit tarkistavat laskimen suoraan, myös alkuluvut
ja nollalla jaon. Perusasiakkaan on tulostettava `Result: Sum 4`.
Malliasiakkaan kohdalla korvike pyytää kutsumaan `add`; ilman vuorovaikutteista hyväksyntää
asiakas hylkää kutsun ennen sen lähettämistä MCP-palvelimelle.

Suoritusohjelma myös kääntää varsinaisen `02-client/client_example_csharp.cs`
väliaikaisessa projektissa ja suorittaa sen oikeaa stdio-palvelinta vasten.

Kolme sopimustarkistusta lukitsee SDK:n toiminnan, jota version päivitys voisi muuttaa.
Kukin suorittaa saman prosessin sisäisen palvelimen ja asiakkaan sekä lukee verkossa kulkevan JSONin:

- **Protokollaversion lukitus.** Asiakas, jonka `McpClientOptions.ProtocolVersion` arvoksi on asetettu
  `2026-07-28` lähettää kyseisen version jokaisen pyynnön `_meta`kentässä. Palvelinta vastaan,
  joka tukee vain versiota `2025-11-25`, se epäonnistuu sen sijaan, että siirtyisi versioon
  `initialize`.
- **Null-arvoinen rakenteinen tuloste.** Yksi `null` jäsen, jota työkalun tulosteen
  skeema edellyttää, kirjoitetaan muodossa `null`, ja skalaarinen `null` tulos
  hyväksytään. Skeema, joka ei salli arvoa `null` , hylkää sen.
- **Annotaatioita sisältävä sisältö.** Sisällön `annotations` (audience ja priority) ja
  resource-link `icons` kiertävät edestakaisin. Tuntematon audience-rooli hylätään.

Null-arvoa ja annotaatioita koskevat tarkistukset epäonnistuvat versiolla C# SDK 2.4.0, jossa jätettiin pois
pakolliset `null` jäsenet ja palautettiin `-32603` annotaatioita sisältävälle sisällölle. Versio
2.4.1 korjasi molemmat.

Nämä palvelimet ilmoittavat työkaluista, eivät resursseista tai kehotteista. Testisarja ei
tarkista live-pilvikutsuja, Dockeria, käyttöönottoa, vuorovaikutteisia editoreita tai natiivia
ahead-of-time-julkaisua (itsenäisen suoritettavan tiedoston rakentamista).
Tunnistetietoja tai maksullisia palveluja ei tarvita.

## Inspector CLI -tarkistukset

Jos haluat tutkia yksittäisen tuloksen itse, käytä Node.js 26.14.0 LTS:ää ja
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Tämä valinnainen vaihe on erillinen SDK-testeistä.

Välitä `--protocol-era modern` testataksesi tämän oppitunnin protokollaa. Käynnistä
käännetty DLL tiedoston sijaan `dotnet run` jotta käännöksen tuloste ei näy
yhteydessä. Jos rekisterissäsi ei ole kiinnitettyä Inspector-versiota,
käytä vastaavaa lähdejulkaisua vanhemman version sijaan.

Seuraa [Inspectorin lähdekoodista kääntämisen opasta](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
version tarkistukseen asti. Tässä PowerShell-istunnossa `$inspector` sisältää
käännetyn CLI-tiedoston absoluuttisen polun. Palaa tämän repositorion juureen,
listaa sitten ensimmäisen palvelimen työkalut ja kutsu `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

Listauksessa on `add`; kutsu palauttaa tekstiä `Sum 6`. HTTP:tä varten käynnistä
HTTP-esimerkki ensin ja korvaa suoritettavan tiedoston ja DLL:n argumentit arvolla
`http://127.0.0.1:3001/mcp --transport http`. Käytä työkalun nimeä `add_numbers`;
sen tuloksen teksti on `6`. CLI:n JSON-tuloste käärii työkalun tiedot kohteeseen `result`.
Nämä komennot eivät tarkista vuorovaikutteista Inspector-käyttöliittymää.

## Natiiviriippuvuuksien tarkistus

Tarkista projektit ja niiden riippuvuuksina olevat paketit samassa
PowerShell-istunnossa kuin vaiheessa 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Lue tarkistimen tuloste poistumiskoodin lisäksi. Onnistunut komento voi
silti ilmoittaa haavoittuvista paketeista; jos neuvoa-antavaa lähdettä ei ole saatavilla, tulos ei ole
puhdas tarkistus.

## Tarkista ymmärryksesi

Miksi mallinnettu mallikutsu ei suorita työkalua? Testi suoritetaan ilman
vuorovaikutteista hyväksyntää, joten asiakas hylkää ehdotetun kutsun.

## Yhteenveto ja seuraava vaihe

Paikalliset tarkistukset yhdistävät oikean asiakkaan esimerkkeihin kutsumatta live-
mallia. Palaa kohtaan [Testaus ja virheenkorjaus](../../08-testing/README.md) valitaksesi
oman palvelimesi tarkistuksen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->