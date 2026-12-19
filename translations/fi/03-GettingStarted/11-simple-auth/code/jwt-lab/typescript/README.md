# Opi allekirjoitetuista JWT-väitteistä TypeScriptissä

Tämä oppitunti perustuu määritykseen [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tässä paikallisessa harjoituksessa allekirjoitetaan ja vahvistetaan JSON Web Token (JWT) käyttäen kiinteää
opetussalaisuutta. Se ei käynnistä MCP-palvelinta eikä toteuta OAuthia. Älä käytä
salaisuutta tai luotuja tunnuksia todelliseen todennukseen.

## Mitä opit

Allekirjoita JWT ja tarkastele vahvistuksessa palautettuja väitteitä.

## Edellytykset

Käytä Node.js-versiota 26.14.0 LTS ja tutustu ensin
[todennusoppituntiin](../../../README.md) . Asenna tästä hakemistosta
lukitut riippuvuudet:

```sh
npm ci
```

## Suorita koodi

```sh
npm run build
```

```sh
npm start
```

Tuloste sisältää luodun tunnuksen ja puretut väitteet. Myöntämis- ja vanhenemisajat
vaihtelevat. Jos vahvistus epäonnistuu, tarkista ohjelman tulostama virhe. Älä
jaa oikeita tunnistetietoja tai tunnuksia pyytäessäsi apua.

## Käsitteitä

JWT sisältää väitteitä, kuten aiheen ja vanhenemisajan. Sen allekirjoitus auttaa havaitsemaan
näihin väitteisiin tehdyt muutokset; tunnuksen allekirjoittaminen ei toteuta OAuth-kirjautumista.

## Testaa ymmärrystäsi

Pitäisikö tämän harjoituksen kiinteää salaisuutta käyttää todelliseen todennukseen? Ei. Se on
vain opetuskäyttöön tarkoitettu arvo.

## Yhteenveto

Esimerkissä allekirjoitetaan ja vahvistetaan opetuskäyttöön tarkoitettu tunnus jaetulla salaisuudella.

## Mitä seuraavaksi

Tutustu [paikalliseen JWT-valtuutusratkaisuun](../../../solution/typescript/README.md),
, jossa käytetään luotua salaisuutta ja tarkistetaan valtuutuksen laajuus.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->