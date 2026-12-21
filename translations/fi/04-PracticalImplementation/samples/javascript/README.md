# Käytännön JavaScript-palvelin

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä Node.js:ää `26.14.0`, `@modelcontextprotocol/server` ja testiasiakasta `2.4.0`,
sekä Zodia `4.6.7`. Tämä on yksi vaihtoehto
[käytännön toteutusoppitunnissa](../../README.md), jonka arvioitu kesto on 60–120
minuuttia asennusta ja latauksia lukuun ottamatta. JavaScriptin perusteiden ja MCP-työkalujen tuntemus on tarpeen.
Käynnistät palvelimen, kokeilet työkalua ja resurssia sekä selvität, mitkä
vastaukset ovat simuloituja.
SDK on kirjasto, jolla palvelin rakennetaan. Resurssimalli määrittää
osoitteet, joissa on muuttuva osa; skeeman validointi tarkistaa, että työkalun argumentit
ovat odotetun muotoisia. Seurantatapahtuma on ohjelman lähettämä viesti, jolla
kirjataan, mitä tapahtui.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) esittelee täydennystyökalun, mallipohjaisen
`search://{query}` resurssin, skeeman validoinnin ja paikalliset seurantatapahtumat.
Mallin tunniste on `demo-model`: vastaukset, tokenien määrät ja viiveet ovat
simuloituja. Yhteyttä tekoäly- tai hakupalveluun ei oteta, eikä tämä ole suoratoistona tapahtuvan
generoinnin esimerkki. Tokenit ovat mallin käyttämiä tekstin osia; tämän esimerkin
tokenimäärät ovat simuloituja eivätkä mittaa mallin käyttöä.

## Asenna ja suorita

Tässä hakemistossa:

```powershell
npm ci
npm start
```

Palvelin odottaa asiakkaan yhteyttä vakiosyötteen/ja vakiotulosteen kautta ((stdio)). Älä kirjoita
siihen komentotulkkikomentoja. Lokit ohjataan vakiovirheeseen ((stderr)); vakiotuloste
((stdout)) on varattu MCP-viesteille.
Pysäytä palvelin painamalla Ctrl+C. Jos haluat kokeilla sitä ilman Inspectoria, pysäytä se
ja suorita alla oleva yhteinen testisarja; testisarja käynnistää oman palvelimensa.

Toteutuksessa käytetään SDK:n `registerTool` ja `registerResource`
menetelmiä. `serveStdio` aloittaa viestinnän nykyisellä protokollalla ja
hylkää vanhemmat yhteydenmuodostukset. Pelkkä tuettujen versioiden luettelo
ei valitse, miten viestit lähetetään.

## Suorita yhteiset protokollatestit

Testisarja käynnistää sekä tämän palvelimen että käännetyn TypeScript-version:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Palvelun ominaisuuksien selvittäminen auttaa asiakasta saamaan selville, mitä palvelin tukee. Neljä testiä
koettelevat varsinaista ominaisuuksien selvittämistä, täydennystyökalua, virheellistä mallin
syötettä, resurssimalleja ja lukuja, yhdenmukaista työkaluluetteloa, pyyntö- ja
välimuistin metatietoja, tukemattomia versioita sekä vanhojen kättelyjen puuttumista. Välimuistin
metatiedot kuvaavat, voiko tuloksen tallentaa ja käyttää uudelleen.
Niissä käytetään virallista SDK:ta ja raakamuotoisia stdio-viestejä, ei protokollan valemallia.
Odotettavissa on neljä läpäistyä testiä eikä yhtään epäonnistumista. Jos `npm ci` epäonnistuu, tarkista Noden
versio ja yhteys pakettirekisteriin. Jos testisarja ei löydä
TypeScript-koontiversiota, toista sen asennus- ja koontivaiheet ennen `npm test`.

## Palvelimen tarkastelu ja jatkaminen

Seuraa ensin [Inspectorin komentorivikäyttöliittymän asennusohjeita](../../README.md#inspector-cli-setup) .
Tässä hakemistossa:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Yksittäiset Inspector-komennot käyttävät muutoin oletuksena vanhan protokollan aikakautta.
Tässä esimerkissä ei ole etäkuuntelijaa eikä OAuth-toteutusta. OAuth on
kehys, jonka avulla palveluille myönnetään käyttöoikeuksia; tässä luottamusraja on
paikallinen prosessi, joka käynnistää palvelimen.

## Tarkista ja jatka

Etsi `completion` rekisteröinti tiedostosta [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Mitä se
palauttaa ottamatta yhteyttä malliin?

Palvelin validoi työkalujen syötteet ja tarjoaa resurssimallin; sekä sen
täydennys- että hakuvastaukset ovat simuloituja. Palaa
[oppitunnin harjoitukseen](../../README.md#exercise) tai kokeile
[sivutusta](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->