# Suorita tämä esimerkki

Tässä oppitunnissa käytetään [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ja virallista C# SDK 2.4.1.

Suorita .NET-asiakasohjelma, joka yhdistää mallin paikalliseen laskinpalvelimeen.

## Mitä opit

Muunna MCP-työkalut mallin työkalumäärityksiksi ja suorita valittu työkalu.

## Edellytykset

> [!NOTE]
> Ota käyttöön aktiivinen malli, kuten `gpt-5.1` Microsoft Foundryssa ja määritä
> sen päätepiste, API-avain ja käyttöönoton nimi.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Käytä [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (ajonaikaista versiota 10.0.15).
Käytä täydellistä repositoriokloonia ja suorita komennot tästä hakemistosta. Palveluntarjoajan
pyynnöistä voi aiheutua kuluja. Kiinteä laskutehtäväkehote ja työkalumääritykset
lähetetään mallipalveluntarjoajalle. Käytä ei-arkaluonteisia esimerkkejä, jos muutat niitä.
Työkalukutsun argumentit tulostetaan, joten tarkista tuloste ennen sen jakamista.

MCP-asiakasohjelma lukitsee protokollaversion `2026-07-28` jotta työkalujen haku ja pyyntökohtaiset metatiedot eivät siirry huomaamatta vanhaan kättelyyn. OpenAI-asiakasohjelma kutsuu mallia suoraan; tässä esimerkissä ei käytetä palvelimen käynnistämää MCP-näytteenottoa.

## Rakenna palvelin

Asiakasohjelma käynnistää käännetyn .NET-palvelimen hakemistosta `02-client/solution/server`joten rakenna se ensin:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Asenna kirjastot

```sh
dotnet restore
```

Tämä asentaa OpenAI .NET -asiakasohjelman ja Model Context Protocol -SDK:n.

## Suorita

```sh
dotnet run
```

Kun käytössä on malli, joka valitsee `add` -työkalun, tarkista sen nimi ja argumentit ja
kirjoita `y` hyväksyäksesi sen. Hylkäys tai muu kuin vuorovaikutteinen syöte johtaa turvalliseen epäonnistumiseen. Tuloste
voi näyttää seuraavalta; mallin valinta ja vastaus voivat vaihdella.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

Asiakasohjelma luettelee palvelimen työkalut, välittää niiden määritykset mallille
ja tulostaa tuloksen, kun malli valitsee työkalun. Tässä esimerkissä työkalun tulosta ei lähetetä
takaisin mallille uutta vastausta varten.

## Testaa ilman pilvipalvelun tunnistetietoja

Seuraa täydellisestä repositoriokloonista käsin [.NET-testiohjeita](../../../tests/dotnet/README.md). Testikokonaisuus käynnistää paikallisen mallipalvelimen valepäätepisteen, tarkistaa luodun työkalumäärityksen ja varmistaa, että työkalukutsu hylätään, jos syöte ei ole vuorovaikutteinen. Se ei tee pilvikutsuja eikä vaadi tunnistetietoja.

Microsoft Foundryn käyttö oikealla suorituksella vaatii tunnistetiedot ja aktiivisen käyttöönoton.
Valepäätepiste ei tarkista pilvipalvelun käyttöoikeuksia eikä mallin saatavuutta.

## Vianmääritys

Jos asiakasohjelma ei pysty käynnistämään palvelintaan, tarkista, että `dotnet build` on suoritettu
palvelimen hakemistossa. Tarkista palveluntarjoajan virheiden yhteydessä päätepiste, käyttöönoton nimi
ja API-avain samassa päätteessä; älä jaa avainta.

## Testaa ymmärryksesi

Vahvistaako offline-valepäätepiste, että sinulla on pääsy pilvipalvelun käyttöönottoon? Ei. Se testaa
asiakasohjelmaa ja MCP-palvelinta tekemättä pilvipyyntöä.

## Yhteenveto

Asiakasohjelma välittää MCP-työkalumääritykset mallille ja kutsuu palvelinta.

## Seuraavaksi

Jatka tutustumalla [palvelimen käyttöön VS Codessa.](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->