# .NET-laskinohjelman asiakas

Tässä oppitunnissa käytetään [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ja virallista C# SDK:ta 2.4.1.

Käynnistä asiakas, joka käynnistää paikallisen .NET-laskinpalvelimen.

## Mitä opit

Etsi palvelin ja kutsu sen yhteenlaskutyökalua stdio-yhteyden kautta.

## Edellytykset

Käytä [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (suoritusaika 10.0.15).
Käytä koko repositorion kloonia ja suorita komennot tästä hakemistosta.
Tutustu [ensimmäiseen asiakasohjelman oppituntiin](../../README.md).

Asiakas lukitsee `McpClientOptions.ProtocolVersion` arvoon `2026-07-28`, mikä estää varalla käytettävän vanhan kättelyn. SDK löytää palvelimen ja lähettää versio- ja ominaisuustiedot jokaisen pyynnön yhteydessä.

## -1- Palvelimen kääntäminen

Asiakas käynnistää käännetyn palvelimen viereisestä
[palvelin](../server/README.md) projektista, joten käännä se ensin:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Riippuvuuksien asentaminen

```bash
dotnet restore
```

## -3- Esimerkin suorittaminen

```bash
dotnet run
```

Asiakas luettelee `add` työkalun ja ilmoittaa `Result: Sum 4`. Palvelimen loki
viestejä voi näkyä myös stderrissä.

## Automaattinen testi

Kloonaa koko repositorio ja noudata [.NET-testiohjeita](../../../tests/dotnet/README.md). Testikokonaisuus suorittaa tämän asiakkaan ja tarkistaa `Result: Sum 4` palvelimen protokollavastausten lisäksi.

## Vianmääritys

Jos asiakas ei pysty käynnistämään palvelinta, käännä viereinen `server` projekti
yllä olevien ohjeiden mukaan ja tarkista SDK-versio. Suorita sitten asiakas tästä hakemistosta.

## Testaa ymmärryksesi

Miksi palvelin pitää kääntää ensin? Tämä asiakas käynnistää käännetyn palvelinkokoonpanon.

## Yhteenveto

Asiakas käynnistää palvelimen, löytää sen työkalun ja kutsuu sitä.

## Seuraavaksi

Jatka [LLM-asiakkaan oppituntiin](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->