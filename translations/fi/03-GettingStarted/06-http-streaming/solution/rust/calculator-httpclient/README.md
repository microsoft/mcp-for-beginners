# Rustin Streamable HTTP -asiakas

Tämä oppitunti perustuu määrityksen versioon [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Suorita Rust-asiakas erillistä paikallista laskinpalvelinta vasten.

## Mitä opit

Etsimään MCP-työkalun ja kutsumaan sitä Streamable HTTP:n kautta.

## Edellytykset

Käytä virallista Rust SDK:ta `rmcp` 3.12.1:tä ja koko repositoriokloonia, joka sisältää
rinnakkaisen palvelimen.
Käytä Rust 1.100.1:tä (edition 2024).
Tutustu [Streamable HTTP -oppituntiin](../../../README.md).

## -1- Käynnistä Streamable HTTP -palvelin

Avaa pääte tässä asiakashakemistossa ja suorita:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Pidä palvelinpääte auki. Avaa toisessa päätteessä tämä asiakashakemisto
seuraavia vaiheita varten.

## -2- Asenna riippuvuudet ja käännä projekti

```bash
cargo build --locked
```

## -3- Suorita esimerkki

```bash
cargo run --locked
```

Asiakas luettelee `add` työkalun ja ilmoittaa `Result: 5`. Muut löytämisen
tiedot riippuvat palvelimesta.

Oletuspäätepiste on `http://127.0.0.1:8000/mcp`. Valitse toinen paikallinen
palvelin antamalla sen URL-osoite: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Asiakas valitsee löytämistilan nimenomaisesti. SDK lähettää protokollaversion
ja asiakkaan ominaisuudet jokaisen pyynnön `_meta`, sekä tavanomaiset
`Mcp-Method` ja `Mcp-Name` otsakkeet. Alustusvaihtokättelyä tai istuntotunnusta
ei käytetä.

## -4- Testaa esimerkki

```bash
cargo test --locked
```

Testissä tämä asiakas suoritetaan loopback-fixtureä vasten, ja siinä tarkistetaan todelliset
pyynnön metatiedot ja otsakkeet, löytö, luettelointi ja yhteenlasku.

## Mitä opit

Etsimään työkaluja ja kutsumaan niitä tilattoman Streamable HTTP:n kautta.

## Vianmääritys

Jos asiakas ei saa yhteyttä, tarkista, että rinnakkainen palvelin on käynnissä asiakkaalle
annetussa URL-osoitteessa ja ettei toinen prosessi käytä porttia.

## Testaa ymmärrystäsi

Käynnistääkö HTTP-asiakas palvelimen? Ei. Käynnistä palvelin erillisessä
päätteessä ennen asiakkaan suorittamista.

## Yhteenveto

Asiakas löytää laskinpalvelimen ja kutsuu sitä HTTP:n kautta.

## Seuraavaksi

Jatka [MCP Inspectoriin](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->