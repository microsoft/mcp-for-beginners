# Paikallinen bearer-tunnistautuminen

Tämä oppitunti noudattaa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käynnistä paikallinen palvelin, joka on suojattu bearer-tunnisteella.

## Mitä opit

Lähetä pyynnön mukana opetustunniste ja tarkkaile virheellisen tunnisteen hylkäämistä.

## Edellytykset

Käytä Node.js 26.14.0 LTS:ää. Tämä on paikallinen opetuskäyttöön tarkoitettu tunniste, ei OAuth-
valtuutuspalvelin eikä tuotantokäyttöön tarkoitettu todennusratkaisu. Etäkäyttöönotot
edellyttävät HTTPS-yhteyttä ja määrityksen mukaista valtuutusprosessia.
Tutustu [todennusta käsittelevään oppituntiin](../../../README.md) ensin.

## Määritä ja käynnistä

Asenna riippuvuudet ja käännä esimerkki tästä hakemistosta:

```sh
npm ci
npm run build
```

Luo PowerShellissä satunnainen opetustunniste ja käynnistä palvelin:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Kopioi näytetty tunniste yksityisesti; älä lisää sitä versionhallintaan tai jaa päätteen tulostetta.
Toisessa PowerShell-päätteessä tässä hakemistossa aseta
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` ja suorita
`npm run client`.
Kiinnitetty asiakas löytää palvelimen ja kutsuu `get-current-time`.
Tulosteessa luetellaan kyseinen työkalu, ja se sisältää nykyisen UTC-ajan; aika vaihtelee.
Palvelin kuuntelee vain osoitteessa `127.0.0.1:8000`, tarkistaa Host- ja Origin-otsakkeet sekä validoi
bearer-tunnisteen jokaisessa pyynnössä. Se ei luo MCP-istuntoa.

Muuta asiakkaan ympäristömuuttujan arvoa ja varmista `401 Unauthorized`. Puuttuvat
tunnistetiedot ja tunnistetiedot, joista puuttuu `Bearer` -etuliite, hylätään myös.

## Käsitteet

Bearer-tunniste antaa pääsyn sille, joka esittää sen. Pidä se salassa.
Tämä esimerkki vertaa paikallista tunnistetta; se ei myönnä eikä validoi OAuth-tunnisteita.

## Vianmääritys

Jos asiakas ei saa yhteyttä, tarkista, että palvelin on yhä käynnissä, molemmissa
päätteissä käytetään samaa tunnistetta ja portti 8000 ei ole toisen prosessin käytössä.

## Testaa ymmärrystäsi

Onko opetustunniste tuotantokäyttöön tarkoitettu OAuth-toteutus? Ei. Tässä esimerkissä
käytetään paikallista bearer-tunnistetta eikä toteuteta valtuutuspalvelinta.

## Yhteenveto

Asiakas lähettää palvelimelle jokaisen pyynnön yhteydessä paikallisen opetustunnisteen.

## Seuraavaksi

Jatka [todennusratkaisun parissa.](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->