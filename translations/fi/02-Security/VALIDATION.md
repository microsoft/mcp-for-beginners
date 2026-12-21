# Moduulin 02 migraationäyttö

Havaittu **3. joulukuuta 2026 (UTC)**. Tämä raportti kattaa englanninkieliset
Moduulin 02 oppitunnit ja `samples/cimd-dcr-auth`, ei koko opetussuunnitelmaa.
Migraatio rakentuu erillisen riippuvuuspäivityksen varaan
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Se ei yhdistä, muokkaa eikä korvaa kyseistä pull requestia.

## Kohde ja lähteet

- Protokolla: [MCP `2026-07-28`][spec], viimeisin virallinen vakaa versio
  havaittuna vahvistuspäivänä.
- Ajoympäristö: Node.js **26.14.0**, npm **11.21.3**.
- Virallinen TypeScript SDK: palvelin/asiakas/ydin **2.4.0**, Node-sovitin
  **2.1.2**, Express-sovitin **2.0.2**.
- Inspector: **2.17.0**, koostettu virallisesta julkaisut lähteestä commitissa
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  Kootun CLI:n `--version` palauttaa `2.17.0`.

Esimerkki noudattaa vahvistettuja SDK-määrityksiä ja näitä alkupään lähteitä:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([nykyaikainen palvelutehdas][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([primitiivien rekisteröinti ja toimialuerajauksen haasteet][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth-orkestrointi ja myöntäjän sidonta][oauth]).

Nämä ovat lähdeviitteitä, eivät väitteitä siitä, että kurssin esimerkki olisi kopioitu
alkupään esimerkistä. Kurssin testit ovat alkuperäistä integraatiokoodia.

## Alkuperäiset komentojen tulokset

Suorita hakemistosta `02-Security/samples/cimd-dcr-auth` yllä kuvatulla ajoympäristöllä:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Tarkistus | Havaittu tulos |
| --- | --- |
| Asennus puhtaasta lukitustiedostosta | Läpäisty |
| TypeScriptin strict-käännös | Läpäisty |
| Alkuperäiset testit | 21 läpäisty, mukaan lukien alkuperäiset 12 testiä |
| Todellinen Inspector CLI -integraatio | 1 läpäisty: työkalujen listaus ja molempien työkalujen kutsuminen |
| Aiempi alkuperäinen npm audit | Poistumiskoodi 0; ei löydöksiä |
| Lopullinen auditoinnin päivitys | EI VAHVISTETTU: HTTP 429; suora TLS-yhteys rekisteriin epäonnistui |

`test:inspector` edellyttää `INSPECTOR_CLI` asennetun tai
lähdekoodista kootun 2.17.0 CLI:n käynnistystiedoston nimeämistä. Se suorittaa kyseisen tiedoston samalla Node-
suoritettavalla tiedostolla kuin testiajon. Se ei asenna Inspectoria globaalisti eikä
käytä kenenkään tallennettuja OAuth-tunnistetietoja.

Inspectorin npm-pakettia ei vahvistettu: määritetty rekisteri
ei tarjonnut 2.17.0-pakettia auditoinnin valmistelun aikana. Onnistunut
suoritus tässä on näyttöä virallisesta **lähdekoodikäännöksestä**, eikä todiste
siitä, että `npx` ratkaisee kyseisen julkaisun jokaisessa rekisterissä.

Lopullinen varoitustietojen päivityspyyntö määritettyyn rekisteriin palautti HTTP
`429 Too Many Requests`. Erillinen pyyntö osoitteeseen `registry.npmjs.org` epäonnistui
TLS-kättelyssään; TLS-varmennusta ei poistettu käytöstä. Aiempi onnistunut
auditointi ei löytänyt mitään, mutta kumpikaan epäonnistunut päivitys ei ole puhdas auditointi.

## Mitä testit kattavat

Resurssipalvelin käyttää samaa sovellustehdasta ja JWT-varmenninta sekä
testeissä että normaalissa käynnistyksessä. Tuotannossa ei ohiteta todennusta.
Eristetty myöntäjä on olemassa vain kohdassa `test/` ja luo jokaiselle testikiinnikkeelle uudet allekirjoitus-
avaimet.

- Todelliset HTTP `server/discover`, `tools/list`, ja molemmat `tools/call`
  toiminnot; nykyaikaiset pyyntömetatiedot ja peilatut otsakkeet.
- `resultType: "complete"`, yksityinen etsintä/luettelon välimuistivihjeet, ei-tuettujen
  versioiden `-32022`hylkääminen vanhan alustuksen sijaan sekä `405` toiminnoille
  istuntotyyppiset GET-/DELETE-toiminnot.
- JWT-varmennus, puuttuva ja virheellinen valtuutus, vanheneminen, myöntäjä,
  kohdeyleisö, asiakastunniste, toimialueet sekä Host- ja Origin-käyttäytyminen.
- `403 insufficient_scope` havaittavalla toimialuehaasteella ennen kuin
  `greet` suoritetaan; `registration-info` on yhä varmennettujen kutsujien käytettävissä.
- Virallisen SDK:n S256-valtuutuskoodinvaihto resurssitunnisteiden kanssa.
  Testimyöntäjä sitoo koodin haasteeseen, asiakkaaseen, uudelleenohjaus-URI:in
  ja resurssiin, minkä jälkeen se myöntää todellisen JWT:n, jonka resurssipalvelin hyväksyy.
- RFC 9207:n mukaiset myöntäjän tarkistukset ennen vaihtoa, myöntäjien tarkka vertailu ja
  myöntäjäavaimeen perustuva rekisteröinti toista valtuutuspalvelinta valittaessa.
- DCR-pyynnön/vastauksen yhteensopivuus, CIMD-tunnisteen/asiakirjarakenne sekä
  palveluvirheiden säilyttäminen virheinä todennuksen
  onnistumisen tai virheellisen käyttäjätunnuksen varavaihtoehdon sijasta.

Tämä esimerkki ei ilmoita resursseja, kehotteita, tilauksia, sovelluksen tilatunnisteita eikä MRTR-
toimintoja. Niiden tietoturvavaatimukset
selitetään oppitunneilla, eikä niitä esitetä toteutettuna testikattavuutena.

## Dokumentaatio ja kattavuuden rajat

Kaikissa kuudessa englanninkielisessä tietoturvaoppitunnissa ja esimerkin README-tiedostossa ilmoitetaan kohde-
versio ja nykyiset valtuutuksen/tietoturvalähteet. Mukana ovat annetut viitteiden
linkkikorjaukset. Käännöksiä ja käännettyjä kuvia ei ole muutettu;
käännöstyönkulun on luotava ne uudelleen näistä englanninkielisistä lähteistä.

Käännöslähteet suhteessa hakemistoon `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Tavallinen rajattu Markdown-lint tarkistus jää edelleen **epäonnistuneeksi** olemassa olevien muotoiluongelmien vuoksi:
659 löydöstä verrattuna muuttumattoman tietoturvan lähtötason 666 löydökseen alkuperäisissä
seitsemässä dokumentissa. Erillisessä vertailussa, jossa rivipituus jätetään pois,
löydöksiä on 272 verrattuna 278:aan. Migraatio ei väitä lint-tuloksen olevan puhdas
eikä vaienna koko repositorion lint-sääntöjä.

Rajattu Markdown-linkkien tarkistus ratkaisi kaikki 37 paikallista tiedostolinkkiä ja tarkisti
uudet pyyntömallien ankkurit. Erillisistä 77 ulkoisesta URL-osoitteesta 75 vastasi
onnistuneesti. ISO 27001 -sivu palautti HTTP 403:n, ja linkitetty Microsoftin
Tech Communityn API Management -artikkeli palautti HTTP 400:n; kumpaakaan ei
**ole vahvistettu**, eikä niitä ole todettu rikkinäisiksi tai laskettu hiljaisesti onnistuneiksi.
Raaka-HTML-linkit, koodilohkojen sisällä olevat URL-osoitteet ja asiaankuulumattomat ankkurit eivät
kuuluneet tähän tarkistukseen.

OAuth-testit simuloivat suostumuksen ja uudelleenohjaukset silmukkaliitäntäosoitteessa toimivan myöntäjän avulla.
Ne eivät ole todellisen identiteetintarjoajan/selaintesti. Julkinen HTTPS-pohjainen CIMD-
isännöinti ja nouto, todellinen käyttäjän suostumus, palveluntarjoajan hallintapaneelin asetukset,
päivitystunnistekäytännöt, pilvikäyttöönotto ja tuotannon SSRF-/ulosmenoliikenteen
rajoitusten toimeenpano ovat edelleen **vahvistamatta**. Käytä ylläpidettyä valtuutuspalveluntarjoajaa
ja noudata [nykyisiä valtuutus-][auth] ja [tietoturvaohjeita][security]
ennen käyttöönottoa.

Riippuvuusauditointi on pakettienhallinnan hetkellinen tulos, ei
tietoturvahyväksyntä, GitHub-hälytysten ratkaisu eikä jokaisen
työkalun toiminnan auditointi. Raakoja hälytystietueita ja yksityisiä auditointitietoja ei sisällytetä
tähän julkiseen raporttiin.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->