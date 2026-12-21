# Laskinpalvelin .NET-asiakkaalle

Tässä oppitunnissa käytetään [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) käyttäen virallista C# SDK 2.4.1.

Rakenna .NET-asiakkaan käyttämä laskinpalvelin.

## Mitä opit

Käynnistä stdio-palvelin ja yhdistä se kumppaniasiakkaaseen.

## Edellytykset

Käytä [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (suoritusaikaa 10.0.15) ja koko tietovaraston kloonia.
Tutustu [ensimmäiseen asiakasoppituntiin](../../README.md).

## Rakenna ja suorita

Tästä hakemistosta:

```shell
dotnet build
dotnet run --no-build
```

Palvelin odottaa stdio-pyyntöjä ja kirjaa lokit stderr-virtaan. SDK huolehtii löytämisestä, pyyntökohtaisista protokollan metatiedoista ja tuloskuorista. Sen `add` työkalu ottaa vastaan kokonaislukuarvoja `a` ja `b`; `a=2, b=4` palauttaa `Sum 6`.

Perusasiakas [perusasiakas](../dotnet/README.md) käynnistää käännetyn palvelimen automaattisesti. Älä jätä erillistä palvelinprosessia käyntiin sitä varten.

## Testaa

Seuraa tietovaraston juurihakemistosta käsin [.NET-testiohjeita](../../../tests/dotnet/README.md). Testisarja käyttää tiukkaa `2026-07-28` palvelimen löytämiseen, sen työkalujen luettelemiseen ja kutsumiseen `add`ja vahvistaa tuettujen versioiden ulkopuolisten versioiden virheet ilman alustusvaiheen kättelyä.

## Vianmääritys

Jos asiakas ei pysty käynnistämään palvelinta, suorita `dotnet build` tässä hakemistossa
ja tarkista, että valittuna on .NET 10 SDK.

## Tarkista, mitä opit

Tarvitsetko erillisen palvelinprosessin .NET-asiakasta varten? Et. Asiakas
käynnistää käännetyn palvelimen automaattisesti.

## Yhteenveto

Kumppaniasiakas käynnistää tämän käännetyn palvelimen aliprosessina.

## Seuraavaksi

Suorita [perus-.NET-asiakas](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->