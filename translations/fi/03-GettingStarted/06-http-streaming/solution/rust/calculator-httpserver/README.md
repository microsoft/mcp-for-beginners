# Rust Streamable HTTP -palvelin

Tässä oppitunnissa noudatetaan [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Suorita paikallinen Rust-laskinpalvelin Streamable HTTP:n kautta.

## Mitä opit

Tarjoa ja testaa yhteenlaskutyökalu HTTP:n kautta.

## Edellytykset

Käytä virallista Rust SDK:ta `rmcp` versiota 3.12.1 ja Node.js:ää Inspectoria varten.
Käytä Rust 1.100.1:tä (edition 2024).
Suorita alla olevat komennot tästä hakemistosta.
Tutustu [Streamable HTTP -oppituntiin](../../../README.md).

## -1- Asenna riippuvuudet ja käännä projekti

```bash
cargo build --locked
```

## -2- Suorita esimerkki

```bash
cargo run --locked
```

Palvelin kuuntelee portissa `http://127.0.0.1:8000` ja tarjoaa MCP:tä Streamable HTTP:n kautta
osoitteessa `/mcp`. Valmistele lähdekoodista rakennettu Inspector 2.18.0 CLI ensimmäisten
[palvelinohjeiden](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
mukaisesti ja testaa sitä sitten modernissa protokollatilassa:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Työkalukutsu palauttaa tekstiä `6` arvolla `isError: false`. Käytä PowerShellissä
`$env:INSPECTOR_CLI` arvon sijasta `"$INSPECTOR_CLI"` ja korvaa jokainen lopun
`\` takamerkillä.

Tämä on paikallinen, tunnistautumaton oppimisesimerkki, ei tuotantokäyttöön tarkoitettu käyttöönotto.
Se sitoutuu vain loopback-osoitteeseen ja tarkistaa `Host` otsakkeen. Selaimen pyynnöt, joissa on
`Origin` otsake, hylätään; komentoriviasiakkaat, joilta puuttuu `Origin` otsake, sallitaan.

Jokainen pyyntö välittää oman protokollakontekstinsa otsakkeessa `_meta` sekä tavallisen
`Mcp-Method` otsakkeen (`Mcp-Name` työkalukutsuja varten). Palvelin käyttää tilattomia
vastauksia, ei alustusvaiheen kättelyä, istuntotunnuksia eikä GET-tapahtumavirtaa.

## -3- Testaa esimerkki

```bash
cargo test --locked
```

Testit käyttävät vapaata loopback-porttia ja testaavat etsintää, listausta ja yhteenlaskua
virallisella Rust-asiakasohjelmalla ja raakamuotoisilla HTTP-pyynnöillä. Ne tarkistavat tulosten tyypit,
listauksen välimuistivihjeet, tukemattomat versiot, hylätyt selainten alkuperät ja isäntänimet
sekä istuntotunnuksen ja GET-päätepisteen puuttumisen.

## Mitä opit

Tarjoa laskintyökalu tilattoman Streamable HTTP:n kautta pyyntökohtaisella kontekstilla.

## Vianmääritys

Jos Inspector ei saa yhteyttä, tarkista, että palvelin on käynnissä portissa 8000 ja
ettei mikään muu prosessi käytä porttia.

## Testaa ymmärryksesi

Onko loopback-palvelin tuotantokäyttöön tarkoitettu käyttöönotto? Ei. Se ei tunnista
kutsujia, ja se on tarkoitettu paikalliseen oppimiseen.

## Yhteenveto

Palvelin tarjoaa paikallisen, tunnistautumattoman yhteenlaskutyökalun HTTP:n kautta.

## Seuraavaksi

Jatka [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->