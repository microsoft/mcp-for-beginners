# Yhteisö ja osallistuminen

Tämä oppitunti käsittelee versiota [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Keskitaso. **Arvioitu kesto:** 20–40 minuuttia ilman käyttöönottoa.
Valinnainen [CSV-käytännön harjoitus](samples/python/README.md) kestää arviolta
45–90 minuuttia ilman käyttöönottoa.

**Ennen aloittamista:** Suorita [Moduulin 05 edistyneet aiheet](../05-AdvancedTopics/README.md),
tai kertaa sen oppitunteja tarpeen mukaan. Sinun tulisi tietää, miten MCP-asiakas kutsuu
palvelimen työkalua, sekä osata lukea Python-funktioita ja JSONia. Valinnaista
harjoitusta varten tarvitset myös päätteen ja Pythonin; esimerkin README
sisältää käyttöönotto-ohjeet.

[![Miten osallistua MCP:hen: työkalut, dokumentaatio, koodi ja muuta](../../../translated_images/fi/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Katso oppitunti valitsemalla kuva. Käytä alla olevaa versioitua lähdekoodia, kun
videossa näkyy vanhempaa SDK-syntaksia tai osallistumismenettelyjä.

## Yleiskatsaus

Osallistu Model Context Protocolin kehittämiseen (MCP:n) dokumentaation, vikailmoitusten,
ohjelmistokehityspakettien ((SDK)) korjausten ja itsenäisesti ylläpidettyjen
palvelimien kautta. Tässä oppitunnissa yhteisön ohjeisiin yhdistyy suoritettava työkalu
pilkuilla erotelluille arvoille ((CSV),)joka on taulukkomuotoisen tiedon tekstimuoto.

SDK on kirjasto, jonka avulla voit toteuttaa protokollan. Esimerkissä käytetään
Python SDK:ta `mcp==2.3.0` ja CPythonia `3.13.17`. Sen pakettiversio ja
protokollaversio ovat eri tunnisteita.

## Oppimistavoitteet

Tämän oppitunnin päätteeksi osaat:

- Etsiä sopivan MCP-yhteisön ja osallistumiskanavan.
- Erottaa määrityksen muutokset SDK- ja palvelinosallistumisesta.
- Suorittaa ja tutkia mukautettua MCP-työkalua.
- Valmistella rajatun osallistumisehdotuksen, johon liittyy toistettavaa näyttöä.
- Selittää, miten palvelimen voi jakaa keksimättä protokollatasoista pakettirajapintaa.

## MCP-yhteisön ekosysteemi

Protokollan ylläpitäjät, SDK-ylläpitäjät, palvelinten tekijät, integraatioiden tarjoajat
ja käyttäjät osallistuvat eri tietovarastoissa. Aloita projektin
osallistumisohjeista sen sijaan, että olettaisit yhden prosessin sopivan kaikkialle.
Virheilmoitus **kuvaa** ongelmaa tai ehdotusta; **vetopyyntö ((PR))** ehdottaa
yksittäistä muutosta muiden tarkasteltavaksi. Palvelin tarjoaa operaatioita, joita kutsutaan
**työkaluiksi,**, ja asiakas pyytää niitä isäntänsä puolesta.

### Viralliset kanavat ja resurssit

- [MCP:n GitHub-organisaatio](https://github.com/modelcontextprotocol)
- [MCP-dokumentaatio](https://modelcontextprotocol.io/)
- [MCP-määritys](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP:n viestintäkanavat](https://modelcontextprotocol.io/community/communication)
- [Työ- ja intressiryhmät](https://modelcontextprotocol.io/community/working-interest-groups)
- [Viitepalvelimet](https://github.com/modelcontextprotocol/servers)
- [Virallisten SDK:iden yleiskatsaus](https://modelcontextprotocol.io/docs/sdk)
- [MCP Registry](https://modelcontextprotocol.io/registry/about)

### Yhteisön resurssit

Yhteisön ylläpitämät hakemistot, kuten
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) ja
[PulseMCP,](https://www.pulsemcp.com/) auttavat projektien löytämisessä. Ne eivät kuitenkaan
osoita, että palvelin on turvallinen, ylläpidetty tai yhteensopiva isäntäsi kanssa.
Tarkista sen lähdekoodi, julkaisutiedot, pyydetyt käyttöoikeudet ja testinäyttö.
Etsi ajantasaiset keskustelukanavat viralliselta viestintäsivulta
sen sijaan, että luottaisit vahvistamattomaan kutsulinkkiin tai tunnisteeseen.

## Osallistuminen MCP:n kehittämiseen

### Valitse oikea osallistumistapa

Tietomallin **skeema** kuvaa tietojen rakenteen. **Regressiotesti** havaitsee aiemmin
ilmenneen ongelman, jos se toistuu.

| Osallistumistyyppi | Sisällytettävä näyttö |
| --- | --- |
| Määritys tai skeema | Ongelma, revisio, ryhmäkeskustelu, prototyyppi |
| SDK:n virheenkorjaus | Tarkka julkaisu, toisto-ohjeet, epäonnistuva regressiotesti |
| Dokumentaatio | Lähteisiin perustuva korjaus, linkit, suoritettavat esimerkit |
| Uusi työkalu tai palvelin | Versiot, skeemat, rajat, testit, asennus |
| Yhteisön tuki | Toisto-ohjeet ilman yksityisiä tietoja |

Käytä protokollamuutoksissa määrityksen osallistumisohjetta ja SDK-virheissä kyseisen
SDK:n ongelmanseurantaa. Dokumentaatiokorjauksissa noudata sen tietovaraston ohjetta.
Uudet palvelimet voivat sijaita omissa tietovarastoissaan.

Dokumentaatio, ongelmien käsittely, testaus, mentorointi ja saavutettavuuden parantaminen
ovat myös arvokkaita osallistumistapoja. Noudata kunkin tietovaraston käytännesääntöjä,
lisenssiä, osallistumisvaatimuksia ja tekoälyn käytöstä ilmoittamista koskevia käytäntöjä.

### Määritykseen osallistumisen prosessi

Virallinen [osallistumisohje](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
edellyttää konkreettista toteutusnäyttöä ja ohjaa ehdotukset
[määrityksen parannusehdotus- ((SEP)) prosessiin.](https://modelcontextprotocol.io/community/sep-guidelines).
Keskustele ehdotuksesta asianomaisen työryhmän kanssa ennen sen luonnostelua ja
hanki tukija ennen kuin merkitset SEP-vetopyynnön valmiiksi tarkasteltavaksi.

Tarkistuspäivänä vain `modelcontextprotocol` GitHub
organisaation jäsenet voivat avata vetopyyntöjä määritystietovarastoon.
Muiden tulee käyttää sen ongelmamalleja tai työryhmiä, jotta muutosta voidaan
harkita. Tämä rajoitus ei ole yleissääntö SDK:ille tai itsenäisille
palvelintietovarastoille; lue niiden omat ohjeet.

### Kohdetietovaraston käyttöönotto

Noudata määritystyössä ajantasaisia
[käyttöönotto-ohjeita](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Käytä ohjeissa määritettyä `.nvmrc` (Node-versiota) ja lukitustiedoston (riippuvuusversioita,)äläkä
asiaankuulumattoman SDK:n suoritusympäristövaatimuksia. Alla olevien skriptien nimet tarkistettiin osoitteessa
[`package.json` osoitteesta `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Tehtävä | Ylävirran skripti |
| --- | --- |
| TypeScript-skeeman lähdekoodin validointi | `npm run check:schema:ts` |
| Skeeman tuotosten uudelleenluonti | `npm run generate:schema` |
| Dokumentaation tarkistus | `npm run check:docs` |
| Lähdekoodin ja dokumentaation muotoilu | `npm run format` |
| Dokumentaation esikatselu | `npm run serve:docs` |

Paikallinen CSV-harjoitus ei suorita näitä ylävirran komentoja. Osa niistä vaatii
POSIX-yhteensopivan komentotulkin, kuten Bashin; tarkista ympäristöäsi koskevat ohjeet
ylävirran oppaasta. Älä muokkaa luotuja skeematiedostoja käsin.

## Osallistumisharjoitus: paikallinen CSV-palvelin

MCP-työkalu on palvelimen tarjoama operaatio, ei
protokollassa määritellyn ”standardikirjaston” aliluokka. Tässä oppimateriaalissa laaditussa esimerkissä käytetään
virallisen Python SDK:n `MCPServer` ja `@mcp.tool()` rajapintoja.

Avaa [suoritettava esimerkki ja käyttöönotto-ohjeet](samples/python/README.md).
Harjoitus on valinnainen: voit tutustua osallistumisohjeisiin ja siirtyä
moduuliin 07 asentamatta mitään. Esimerkki viestii vakiotulon ja -tulosteen kautta
(stdio), (joka on paikallinen prosessien välinen kanava.)Täydelliset lähdekoodit ovat seuraavat:
Lähdekoodit:

- [Palvelin](../../../06-CommunityContributions/samples/python/csv_server.py): tekee CSV-yhteenvedon, suodattaa rivejä
  kirjaimellisen osamerkkijonon perusteella tai muuntaa rivit JSON-yhteensopiviksi tietueiksi.
- [Asiakas](../../../06-CommunityContributions/samples/python/client.py): käynnistää palvelimen stdio-yhteydellä, lähettää
  löytämispyynnön, luettelee sen työkalun ja kokeilee kutakin toimintoa.
- [Testit](../../../06-CommunityContributions/samples/python/test_csv_server.py): varmistavat CSV:n käsittelyn, rajatut
  syötteet, näkyvät virheet ja todelliset protokollapyynnöt.

Harjoitus hyväksyy vain CSV-tekstiä. Se ei hae URL-osoitteita, lue paikallisia tiedostoja,
lataa malleja eikä vaadi pandasia. Syötteen enimmäiskoko on 16 384 tavua UTF-8-muodossa,
(eli merkistökoodauksessa,)100 tietoriviä ja 32 saraketta. Harjoitus hylkää
tyhjät tai päällekkäiset otsikot ja epäyhtenäiset rivipituudet. CSV-arvot pysyvät
merkkijonoina: muunnos ei päättele
numeerisia tyyppejä, suorita kaavoja tai muokkaa tiedostoja.

### Osallistu virheen korjaamiseen

Oletetaan, että CSV-suodatin käsittelee virheellisesti käyttäjän hakuarvoa säännöllisenä
lausekkeena. Kirjaimellinen piste `.` osuisikin silloin lähes jokaiseen riviin
pisteen sijaan. Esimerkin
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) avulla tarkoitettu toiminta varmistetaan
todellisella työkalukutsulla. Tämä on oppimateriaaliin kuuluva harjoitus, ei väite siitä,
että virallinen SDK sisältäisi kyseisen virheen.

Kun osallistut olemassa olevaan projektiin:

1. Toista ilmoitettu toiminta tietyllä julkaisulla.
2. Lisää rajattu regressiotesti, joka epäonnistuu ennen korjausta.
3. Tee mahdollisimman pieni korjaus ja suorita projektin edellyttämät tarkistukset.
4. Kuvaile PR:ssä virheen syy, odotettu toiminta ja havaitut tulokset.

### Laajenna työkalua

Valitse yksi parannus, kuten sarakkeiden osajoukon valinta. Määritä
syötteen/ja tulosteen sopimus, säilytä nykyiset rajat, hylkää tuntemattomat sarakkeet
ja lisää todellinen asiakastesti ennen toteutuksen muuttamista. Älä palauta
onnistumisviestiä toiminnosta, jota ei ole toteutettu.

Palvelin toteuttaa jo yhteenvedon, suodatuksen ja muunnoksen. Muunnosoperaatiota
ei tarkoituksella mainosteta; sen lisääminen on laajennustehtävä,
ei onnistuneen vastauksen taakse piilotettu keskeneräinen toiminto.

### Ymmärrä protokollan nykyinen toiminta

MCP `2026-07-28` välittää version, identiteetin ja ominaisuudet kunkin pyynnön yhteydessä;
se ei käytä alustusvaiheen kättelyä eikä MCP-istuntotunnusta. Katso
[versiointi ja yhteensopivuus](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Esimerkkiasiakas pyytää `server/discover` palvelimelta tietoja sen tukemista protokolla-
versioista ja ominaisuuksista. Se validoi vastauksen ja valitsee
kohderevision. Kiinnitetty Python-asiakas voi muuten käyttää paikallisesti luotua
löytämistulosta, joten erillinen pyyntö tarkistaa todellisen palvelimen. Sen jälkeen asiakas
luettelee työkalun ja tekee todellisia stdio-kutsuja.

SDK muodostaa ja validoi työkalun syöteskeeman (eli hyväksyttyjen argumenttien
kuvauksen) funktion tyypitetystä allekirjoituksesta. Sovelluksen
validointi valvoo silti UTF-8-tavu- ja rivirajoja.
Virheellinen CSV palauttaa työkalun virhetuloksen, ei keksittyä dataa tai onnistunutta
tyhjää vastausta. Testit tarkistavat myös tuemattoman protokollarevision hylkäämisen.

## MCP-palvelinten luominen ja jakaminen

### Käytä virallista SDK:ta

SDK:iden [yleiskatsaus](https://modelcontextprotocol.io/docs/sdk) sisältää linkit eri kielten
toteutuksiin ja niiden tukitasoihin. Jos käytät muuta kieltä, aloita
sen ajantasaisista esimerkeistä ja pakettimanifesteista sen sijaan, että kääntäisit Pythonin
luokkanimiä arvailluiksi rajapinnoiksi.

Tämän moduulin suoritettava esimerkki on Pythonilla. Jos käytät muuta kieltä, noudata sen
SDK:n osallistumisohjeita ja tarkista valitsemasi julkaisu ennen julkaisemista.

### Jaa koodi ja asennusohjeet

Jaa palvelimen tietovarasto, jossa on lisenssi, kiinnitetyt riippuvuudet, suoritettava
lähdekoodi, testit ja README. Dokumentoi sen siirtotapa, tuetut protokolla-
revisiot, syöte-/ja tulosteskeemat, virhetapaukset, käyttöoikeudet ja resurssirajat.
Erota paikallinen stdio-prosessi etäpalvelusta.

Jos jakelet Python-pakettia, noudata
[Python Packaging User Guide -opasta](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Käytä sen ajantasaista `pyproject.toml` työnkulkua ja testaa rakennetun
paketin asentamista puhtaassa ympäristössä. Älä oleta, että kuvitteellisen
`mcp_tools` tai `mcp_server` paketin tuonti toteuttaa MCP SDK:n. Tässä käytetty virallinen SDK:n
riippuvuus on `mcp`.

Tässä harjoituksessa ei julkaista pakettia, lähetetä rekisterimerkintää eikä oteta
etäpalvelua käyttöön. Julkaisemiseen tarvitaan oma pakettitunniste, tunnistetiedot
ja julkaisun tarkistus. Älä koskaan sisällytä tunnistetietoja lähdekoodiin tai lokeihin.

### Käytä olemassa olevaa MCP Registryä

Virallinen [MCP Registry](https://modelcontextprotocol.io/registry/about)
tarjoaa jo palvelinten metatietojen löytämisen. Se osoittaa paketteihin tai etäpalvelimiin;
se ei ole pakettipalvelu eikä yksittäisten työkalukutsujen rekisteri.
Se on tällä hetkellä dokumentoitu esikatseluversiona, joten tarkista ajantasainen skeema ja
[julkaisuohje](https://modelcontextprotocol.io/registry/quickstart)
ennen metatietojen lähettämistä.

Yhteisöprojektissa voit harkita dokumentaation parantamista tai
vain luku -hakemiston rakentamista dokumentoidun rajapinnan varaan. Älä sekoita muistissa toimivaa
CRUD-esittelyä tuotantokäyttöön tarkoitettuun rekisteriin. Julkaiseminen ja poistaminen vaativat identiteetin
varmentamista, valtuutusta, pysyvää tallennusta, väärinkäytösten hallintaa ja
vastuullisen ylläpitäjän. Rekisterimerkintä ei korvaa palvelimen tarkistamista.

### Harjoitus: löytäminen ei tarkoita luottamusta

[Löytäminen ei tarkoita luottamusta](discover-vs-trust/README.md) (45–60 min,
sekä valinnainen 15 minuutin lisäharjoitus) vertaa Registry-merkintää, Server
Cardia, `server/discover`ja `tools/list`. Validoit paikallisen `server.json`
kiinnitettyä skeemaa ja paketin metatietoja vasten, lukitset työkalumääritykset niin, että
muuttunut kuvaus vaatii uuden hyväksynnän, ja pidät löytämisen erillään
käyttöoikeuksista. Laajennusten [vertailussa](discover-vs-trust/extensions-comparison.md)
Skills, Server Cards ja Events luokitellaan julkaistun elinkaarivaiheensa mukaan.
Mitään ei julkaista oikeaan rekisteriin.

## Yhteistyö ja parhaat jakamiskäytännöt

Pidä vetopyynnöt rajattuina ja vastaa palautteeseen rakentavasti. Hyödyllisessä
tarkastelussa arvioidaan:

- **Selkeys:** pystyykö toinen osallistuja asentamaan esimerkin ja ymmärtämään sen?
- **Oikeellisuus:** kattavatko testit todellisen protokollan toiminnan ja virhetilanteet?
- **Yhteensopivuus:** onko SDK, suoritusympäristö ja protokollaversio ilmoitettu selvästi?
- **Käyttöoikeudet:** ovatko tietojen käyttö, ulkoiset kutsut ja sivuvaikutukset selviä?
- **Kattavuus:** onko riippuvuudet, rajoitukset ja komennot dokumentoitu?

Ilmoita tietoturvaongelmista yksityisesti kohdeprojektin tietoturva-
käytännön mukaisesti. Älä julkaise ilmoittamattomia tietoja, tunnisteita, yksityisiä
CSV-tietoja tai arkaluonteisia toistolokeja julkisessa ongelmailmoituksessa tai PR:ssä.

## Keskeiset asiat

- Valitse oikea tietovarasto ja noudata sen ajantasaista osallistumisprosessia.
- Käytä virallisia SDK-rajapintoja ja kerro rehellisesti, mitkä esimerkit ovat oppimateriaalia.
- Testaa onnistuneet toiminnot ja virheet todellisen siirtotavan kautta.
- Jaa toistettavaa näyttöä, älä väitä suorittamattomien esimerkkien toimivan.
- Pidä pakettien jakelu, palvelinten löytäminen ja työkalujen kutsuminen erillään.

## Tarkista ymmärryksesi

1. Palvelin palauttaa literaalisuodattimella väärät rivit. Missä ilmoittaisit
   ongelmasta, ja millaiset todisteet auttaisivat ylläpitäjää toistamaan sen?
2. Miksi rekisteriluettelo ei todista, että palvelimen käyttö on turvallista?
3. Miksi esimerkki pyytää nimenomaisesti `server/discover`?

<details>
<summary>Ehdotetut vastaukset</summary>

1. Ilmoita asiasta kyseisen palvelimen ongelmanseurannassa ja sisällytä sen versio, pieni tietoturvallinen
   syöte, odotettu tulos, toteutunut tulos ja toistamisohjeet.
2. Luettelo kuvaa palvelinta; siinä ei erikseen tarkisteta sen koodia,
   käyttöoikeuksia, ylläpitoa tai yhteensopivuutta.
3. Pyyntö tarkistaa varsinaisen palvelimen ilmoittamat versiot ja ominaisuudet
   sen sijaan, että luotettaisiin asiakkaan paikallisesti luomaan löytämistulokseen.

</details>

Harjoittele suorittamalla [valinnainen CSV-harjoitus](samples/python/README.md), ja
kokeile sitten parannusta työkalussa [Laajenna työkalua](#extend-the-tool). Jos jaat
muutoksen, noudata kohdeprojektin osallistumiskäytäntöjä.

## Lisäresursseja

- [Python SDK `v2.3.0` lähdekoodi](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Python SDK:n osallistumisopas](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP-yhteisöprojektit](https://github.com/topics/model-context-protocol)

## Mitä seuraavaksi

Edellinen: [Edistyneet aiheet](../05-AdvancedTopics/README.md) |
Valinnainen harjoitus: [Paikallinen CSV-esimerkki](samples/python/README.md) |
Seuraava: [Varhaisen käyttöönoton opit](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->