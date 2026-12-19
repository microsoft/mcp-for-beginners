# JavaScriptin ja TypeScriptin protokollatarkistukset

Tässä oppitunnissa käsitellään versiota [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Mitä opit

Käytä tätä valinnaista, keskitason viiteopasta yhdessä oppitunnin
[Testaus ja virheenkorjaus](../../08-testing/README.md).
Se sisältyy kyseisen oppitunnin 45–90 minuutin arvioon käyttöönottoa lukuun ottamatta.
Suoritat esimerkkien testit ja tarkistat sitten, vastaavatko palvelimet oikein
todelliselle MCP-asiakasohjelmalle.

## Edellytykset

Suorita ensin [Ensimmäinen TypeScript-palvelin](../../01-first-server/solution/typescript/README.md).
Kertaa työkalut, resurssit ja kehotteet kohdasta
[Keskeiset käsitteet](../../../01-CoreConcepts/README.md).
Käytä Node.js:n versiota 26.14.0 LTS ja npm:ää. Alla olevissa komennoissa käytetään Bashia (Git Bashia
Windowsissa) hakemiston juuresta. Lue [Moduuli 02](../../../02-Security/README.md)
ennen kuin käsittelet todennusesimerkkejä. Testit eivät tarvitse oikeita tunnistetietoja.

## Näin tarkistukset toimivat

Jokaisella esimerkillä on omat riippuvuutensa. Yhteinen testisuoritin tuo SDK:n version 2.4.0
first-server-esimerkistä sen sijaan, että asentaisi siitä toisen kopion. Node
-sovittimen versio on 2.1.2; MCP Apps -laajennusta käyttävissä esimerkeissä käytetään lukittua versiota 2.0.4.

## Vaihe 1: Asenna ja koosta

Asenna kunkin lukitustiedoston täsmälliset paketit ennen koostamista. Ylätason
[MCP Apps](../../15-mcp-apps/README.md) -käynnistin kootaan `my-app` myös, joten molemmat
tarvitsevat ensin omat pakettinsa. Suorita tämä lohko Bashissa:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## Vaihe 2: Testaa yksittäiset esimerkit

Suorita esimerkkien omat testit hakemiston juuresta:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## Vaihe 3: Testaa palvelimet yhdessä

Suorita yhteinen protokollatestauspaketti kerran hakemiston juuresta:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Tarkista, että Noden testiyhteenvedossa ei ole yhtään epäonnistumista. Jos suoritin ilmoittaa
puuttuvasta SDK-paketista tai `build/index.js`, tarkista, minkä esimerkin
se nimeää. Suorita molemmat silmukat vaiheessa 1 loppuun ennen vaiheen 3 uudelleen suorittamista.

Suoritin käynnistää yhdeksän palvelinta, jotka käyttävät vakiosyötettä ja -tulostetta (stdio),
sekä kolme HTTP-kohdetta ja MCP Apps -testiympäristön. Sen asiakkaat käyttävät
`2026-07-28` versiota siirtymättä vanhempaan versioon. Ne etsivät
ominaisuuksia, luettelevat ja kutsuvat työkaluja sekä lukevat resursseja, malleja ja kehotteita
silloin, kun ne ovat käytettävissä. Muissa tarkistuksissa tutkitaan viestejä suoraan: esimerkiksi
tukematon versio palauttaa `-32022` ja puuttuva resurssi palauttaa `-32602`.

Sama testauspaketti muuntaa ja suorittaa myös varsinaisen itsenäisen
`02-client/client_example_typescript.ts`, ja lisäksi se suorittaa kootun perus-
asiakasohjelman.

HTTP-tarkistukset kattavat reitityksen otsakkeet, paikalliset Host- ja Origin-tarkistukset,
todennusvirheet sekä tunnisteiden tarkistukset, jotka kuvataan kohdassa
[Yksinkertainen todennus](../../11-simple-auth/README.md):
(scope, user, issuer, audience ja expiry). Niissä tarkistetaan myös
protokollan istunto-otsakkeiden puuttuminen ja varmistetaan, ettei itsenäistä
GET-virtaa ole.
JWT-harjoituksessa käytetään nimenomaisesti annettuja tiedostonimiä, ei yhteyden tilaa.
Itsenäinen JWT-harjoitus käsittelee tunnisteen allekirjoittamista, eikä se ole MCP-palvelin.

Malli-asiakasohjelman testit simuloivat palveluntarjoajaa ja suorittavat samalla oikeaa MCP-
palvelinta. Pilvitunnistetietoja, käyttöönottoa tai maksullisia palveluja ei tarvita.
Selaimessa renderöinti, reaaliaikaiset kutsut palveluntarjoajalle, ulkoiset editori-integraatiot ja
kontti-/ja pilvikäyttöönotto vaativat erillisen varmennuksen.

## Inspector

Käytä Inspectorin versiota 2.18.0 komennolla `--protocol-era modern`. Jos rekisteri palauttaa tälle versiolle 404-virheen
rakenna
[virallinen julkaisu](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
sen sijaan. SDK-testit eivät ole Inspector-ajoja.

Inspector yksinkertaistaa näyttämäänsä tulostetta. Yhteisissä testeissä tarkistetaan myös
alkuperäisten protokollaviestien kentät.

## Testaa ymmärrystäsi

Tarkoittaako malli-asiakasohjelman testin läpäisy sitä, että reaaliaikainen palveluntarjoajasi on määritetty?
Ei. Mallin vastaus on simuloitu; asiakasohjelma kutsuu silti oikeaa paikallista
MCP-palvelinta.

## Yhteenveto ja seuraava vaihe

Kohdennetuissa testeissä tarkistetaan yksittäiset esimerkit. Yhteisessä testauspaketissa tarkistetaan
viestit, joita asiakkaat ja palvelimet vaihtavat. Palaa kohtaan
[Testaus ja virheenkorjaus](../../08-testing/README.md) suunnitellaksesi oman testisi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->