# MCP-stdio-palvelinratkaisut

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kun olet suorittanut [stdio-oppitunnin](../README.md), valitse ratkaisu. Jokaisessa oppaassa kerrotaan
sen ajoaikavaatimuksista ja suorittamisesta. Stdio (vakiosyöte ja vakiotuloste)
yhdistää asiakkaan paikalliseen prosessiin. Käytä Streamable HTTP:tä erillisessä
isännöidyssä palvelimessa; vanhentunutta HTTP+SSE:tä ei enää suositella.

Valitse suoritusympäristö:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Ratkaisut esittelevät työkaluja stdion kautta. Stdio välttää paikallisen HTTP-kuuntelijan
mutta se ei korvaa työkalujen turvallista toteutusta tai valtuutusta. Noudata kunkin
oppaan ohjeita asiakkaalle, joka tukee kyseistä protokollaa.

## Mitä seuraavaksi

Jatka [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->