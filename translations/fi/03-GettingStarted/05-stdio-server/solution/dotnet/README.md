# MCP stdio-palvelin – .NET-ratkaisu

Tämä oppitunti käsittelee [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) virallisen C# SDK 2.4.1:n kanssa.

## Yleiskatsaus

Tämä ratkaisu viestii vakiosyötteen ja -tulosteen kautta avaamatta HTTP-kuuntelijaa. SDK toteuttaa työkalujen löytämisen, pyyntökohtaiset versio- ja ominaisuustiedot sekä `resultType` kentät.

## Mitä opit

Käynnistät stdio-palvelimen ja tutkit sen neljää työkalua.

## Edellytykset

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) Inspector 2.18.0:aa varten
- Perustason .NET-riippuvuussijoituksen tuntemus
- Tutustu [stdio-oppituntiin](../../README.md).

## Asennusohjeet

Suorita nämä komennot tästä hakemistosta.

### Vaihe 1: Palauta riippuvuudet

```bash
dotnet restore
```

### Vaihe 2: Käännä projekti

```bash
dotnet build
```

## Palvelimen suorittaminen

Stdio-palvelin toimii eri tavalla kuin vanha HTTP-pohjainen palvelin. Verkkopalvelimen käynnistämisen sijaan se viestii stdin/stdoutin kautta:

```bash
dotnet run
```

**Tärkeää**: Palvelin näyttää jumittuneen – tämä on normaalia! Se odottaa JSON-RPC-viestejä stdinistä.
Palvelin kirjaa annetut nimet ja numerot stderr-tulosteeseen. Käytä ei-arkaluonteisia
esimerkkejä ja tarkista lokit ennen niiden jakamista.

## Palvelimen testaaminen

Automaattisia tarkistuksia varten noudata [.NET-testiohjeita](../../../tests/dotnet/README.md) täydestä repositoriokloonista. Ne lukitsevat protokollaversion `2026-07-28` ja testaavat työkalujen löytämisen sekä kaikki neljä työkalua.

### Tapa 1: MCP Inspectorin käyttäminen (Suositeltu)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Tämä tekee seuraavaa:
1. Käynnistää palvelimen aliprosessina
2. Avaa testaamiseen tarkoitetun verkkokäyttöliittymän
3. Mahdollistaa palvelimen kaikkien työkalujen vuorovaikutteisen testaamisen

### Tapa 2: Testaus suoraan komentoriviltä

Listaa työkalut avaamatta vuorovaikutteista käyttöliittymää:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Jos npm-rekisterissäsi ei ole lukittua Inspector-julkaisua,
[.NET-testiohjeissa](../../../tests/dotnet/README.md) kerrotaan, miten sen voi
kääntää lähdekoodista. Säilytä `--protocol-era modern` välttääksesi CLI:n vanhan
oletusarvon.

### Käytettävissä olevat työkalut

Palvelin tarjoaa nämä työkalut:

- **add_numbers(a, b)**: Laskee yhteen kaksi lukua
- **multiply_numbers(a, b)**: Kertoo kaksi lukua keskenään
- **get_greeting(name)**: Luo henkilökohtaisen tervehdyksen
- **get_server_info()**: Hakee palvelimen tiedot

C# metodien nimet ovat `AddNumbers`, `MultiplyNumbers`, ja niin edelleen; MCP C# SDK julkaisee ne muodossa snake_case, joten käytä näitä nimiä kutsuessasi työkaluja.

### Testaaminen Claude Desktopilla

Jos haluat käyttää tätä palvelinta Claude Desktopin kanssa, lisää tämä määritys tiedostoon `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

Käännä ensin projekti ja käytä käännetyn DLL-tiedoston absoluuttista polkua, sillä Claude
Desktop ei käynnistä palvelinta tästä kansiosta. Näin myös estetään koontitulosteen
päätyminen stdio-protokollavirtaan.

## Projektin rakenne

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Siirtotavan valinta

Tämä konsolisovellus käyttää `Host.CreateApplicationBuilder()` ja `WithStdioServerTransport()`. Verkkopalvelua varten käytä erillistä [Streamable HTTP -esimerkkiä](../../../06-http-streaming/solution/dotnet/README.md), joka käyttää ASP.NET Corea ja `app.MapMcp()`.

**Huomautus vanhasta ratkaisusta:** HTTP+SSE on vanhentunut. Streamable HTTP on edelleen tuettu; se ei ole sama siirtotapa kuin vanhentunut HTTP+SSE-lähestymistapa.

## Kehitysominaisuudet

- **Riippuvuussijoitus**: Palveluiden ja lokituksen täysi DI-tuki
- **Rakenteinen lokitus**: Oikea lokitus stderr-tulosteeseen käyttäen `ILogger<T>`
- **Työkalumääritteet**: Selkeä työkalun määritys käyttäen `[McpServerTool]` määritteitä
- **Asynkroninen tuki**: Kaikki työkalut tukevat asynkronisia toimintoja
- **Virheenkäsittely**: Virheiden asianmukainen käsittely ja lokitus

## Kehitysvinkkejä

- Käytä `ILogger` lokitukseen (älä koskaan kirjoita suoraan stdout-tulosteeseen)
- Käännä komennolla `dotnet build` ennen testaamista
- Testaa Inspectorilla visuaalista virheenjäljitystä varten
- Kaikki lokit kirjoitetaan stderr-tulosteeseen: `Program.cs` asettaa `LogToStandardErrorThreshold = LogLevel.Trace` konsolilokittimen asetuksen, jonka oletuskohde on stdout
- Palvelin käsittelee sammutussignaalit hallitusti

Tämä ratkaisu havainnollistaa stdio-siirtotavan käyttöä .NETillä ja nykyisellä MCP-
määrityksellä.

## Vianmääritys

Jos Inspector ei pysty käynnistämään palvelinta, tarkista, että `dotnet build` suoritus on valmis ja
käännetty DLL-tiedosto löytyy yllä ilmoitetusta polusta.

## Testaa ymmärrystäsi

Miksi palvelimen lokit pitäisi kirjoittaa stderr-tulosteeseen? Stdout välittää MCP-viestit asiakkaalle.

## Yhteenveto

Palvelin käsittelee työkalukutsut stdio-yhteyden kautta avaamatta HTTP-porttia.

## Seuraavaksi

Jatka aiheeseen [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->