# Käytännön TypeScript-palvelin

Tämä oppitunti edellyttää [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä Node.js:ää `26.14.0`, `@modelcontextprotocol/server` `2.4.0`ja Zodia
`4.6.7`. Tämä on yksi vaihtoehto
[käytännön toteutusoppitunnissa](../../README.md), jonka kestoarvio on 60–120
minuuttia ilman asennusta ja latauksia. Perustason TypeScript- ja MCP-työkalutuntemus riittää.
Rakennat ja käynnistät palvelimen, kokeilet sen tyypitettyä työkalua ja resurssia sekä
selvität, mitkä vastaukset ovat simuloituja.
SDK on palvelimen rakentamiseen käytettävä kirjasto. Resurssimalli määrittää
osoitteita, joissa on muuttuva osa, ja validointi tarkistaa työkalun argumenttien tyypit.
Valvontatapahtumat ovat viestejä, joita ohjelma lähettää tapahtumien kirjaamiseksi.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) esittelee tyypitetyn työkalun rekisteröinnin, validoinnin,
valvontatapahtumat ja `test://{query}` resurssimallin. Sen `demo-model`
täydennys- ja hakutulokset ovat simuloituja; palveluntarjoajan tunnistetietoja ei
tarvita. Täydennysvaihtoehdot eivät ole varsinainen suoratoisto- tai mallin
luontitoteutus.

## Asenna, käännä ja käynnistä

Suorita tästä hakemistosta:

```powershell
npm ci
npm run build
npm start
```

Palvelin odottaa asiakasta vakiosyötteen/tulosteen (stdio)kautta. Se käyttää
`serveStdio` nykyisen protokollan käynnistämiseen ja vanhempien yhteydenottojen hylkäämiseen
aloituksia. Lokit kirjoitetaan vakiovirhevirtaan (stderr), eivät vakiotulosteeseen (stdout),
, jossa kulkevat protokollaviestit.
Pysäytä palvelin painamalla Ctrl+C. Jos haluat kokeilla sitä ilman Inspectoria, pysäytä se ja suorita
alla olevat yhteiset testit; ne käynnistävät oman palvelimensa.

## Testaa molemmat Node-toteutukset

Yhteinen testikokonaisuus sijaitsee tiedostossa
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Asenna myös sen asiakasriippuvuus:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Palvelun etsinnän avulla asiakas voi selvittää, mitä palvelin tukee. Neljä tarkistusta käynnistävät
molemmat palvelimet ja kattavat etsinnän, työkalu- ja resurssitoiminnot, virheelliset mallit
sekä tukemattomat versiot. Niissä tarkastellaan myös
tulos- ja välimuistin metatietoja: välimuistin metatiedot kertovat, voiko tuloksen
tallentaa ja käyttää uudelleen.
Testien pitäisi mennä läpi neljä kertaa ilman virheitä. Jos jokin riippuvuus puuttuu, tarkista,
että `npm ci` onnistui molemmissa hakemistoissa. Jos koonti puuttuu, suorita uudelleen
`npm run build` tässä hakemistossa.

## Tutki käännettyä palvelinta

Seuraa ensin [Inspector CLI:n asennusohjeita](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Esimerkissä ei ole HTTP-kuuntelijaa eikä OAuth-toteutusta. OAuth on
kehys, jonka avulla myönnetään käyttöoikeuksia palveluihin. Älä altista tätä aliprosessin
siirtotapaa tunnistautumattomana etäpalveluna.

## Tarkista ja jatka

Etsi tyypitetyn työkalun `completion` rekisteröinti tiedostosta [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Mitä se palauttaa ottamatta yhteyttä malliin?

Palvelin käyttää tyypitettyä työkalun rekisteröintiä ja validoi syötteet. Sen täydennys-
ja resurssitulokset ovat simuloituja; palveluntarjoajaan ei oteta yhteyttä. Palaa takaisin
[oppitunnin harjoitukseen](../../README.md#exercise) tai kokeile
[sivutusta](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->