# Rust-laskimen asiakasohjelma

Tämä oppitunti käyttää [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tässä esimerkissä käytetään virallista Rust SDK:ta `rmcp` 3.12.1.

Suorita asiakasohjelma, joka käynnistää paikallisen Rust-laskinpalvelimen.

## Mitä opit

Etsi palvelin ja kutsu sen yhteenlaskutyökalua stdin- ja stdout-virtojen kautta.

## Edellytykset

Käytä Rust 1.100.1:tä (edition 2024). Tämä asiakasohjelma käynnistää
[ensimmäisen Rust-palvelimen](../../../01-first-server/solution/rust/README.md) käyttäen
`cargo run --quiet --locked`; .NET-asennusta ei tarvita.
Käytä koko repositorion kloonia ja suorita komennot tästä hakemistosta.
Tutustu [ensimmäiseen asiakasohjelmaoppaaseen](../../README.md).

## -1- Asenna riippuvuudet ja rakenna projekti

```bash
cargo build --locked
```

## -2- Suorita esimerkki

```bash
cargo run --locked
```

Palvelinta ei tarvitse käynnistää itse. Asiakasohjelma luettelee `add` työkalun
ja ilmoittaa `Result: 5`; palvelinlokit näkyvät myös stderrissä. Muut löydön
yksityiskohdat riippuvat palvelimesta.

Asiakasohjelma valitsee nimenomaisesti etsintätilan SDK:n vanhan
alustustilan sijaan. Jokainen pyyntö sisältää versionsa ja asiakkaan ominaisuudet;
palvelin hylkää versiot, joita se ei tue.

## -3- Testaa esimerkki

```bash
cargo test --locked
```

Savutesti käynnistää tämän asiakasohjelman, joka löytää oikean Rust-palvelimen ja luettelee
sen työkalut sekä kutsuu `add`.

## Mitä opit

Käynnistä aliprosessipalvelin ja käytä etsintää, työkalujen luettelointia ja niiden kutsumista
stdin- ja stdout-virtojen kautta.

## Vianmääritys

Jos asiakasohjelma ei pysty käynnistämään palvelinta, tarkista, että Rust ja Cargo ovat käytettävissä
ja että linkitetty ensimmäisen palvelimen ratkaisu löytyy repositoriokloonistasi.

## Testaa ymmärryksesi

Käynnistätkö palvelimen erikseen? Et. Asiakasohjelma käynnistää sen aliprosessina.
prosessina.

## Yhteenveto

Asiakasohjelma käynnistää Rust-palvelimen ja kutsuu sen yhteenlaskutyökalua.

## Seuraavaksi

Jatka [LLM-asiakasohjelmaoppaaseen](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->