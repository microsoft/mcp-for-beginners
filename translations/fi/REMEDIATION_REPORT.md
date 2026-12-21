<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# MCP-opetussuunnitelman korjausraportti

## Johtopäätös ja rajaus

**Tilanne päivitetty 3. joulukuuta 2026, perustuen versioon `main` versiossa
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Alla kuvatut migraatio-PR:t
(#1277– #1302) ja aloittelijapolun PR:t (#1318– #1332) on
yhdistetty `main`; muita PR:iä ei ollut avoinna tätä tilannetta tarkistettaessa. Ensimmäisen osapuolen
esimerkit kohdistuvat MCP:hen `2026-07-28`, ja alla olevien
rajausten osalta on näyttöä natiivista offline-suorituksesta. Tämä **ei ole tietoturvahyväksyntä eikä sertifiointi kaikille
SDK:ille, käyttöönottoympäristöille, ulkoisille integraatioille tai dokumentaatioesimerkeille**.

Alkuperäinen auditointi alkoi versiosta `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`.
Yhdistetty lähdevalidoinnin revisio on
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Moduulikohtainen näyttö alla
kirjattiin näitä ennen yhdistämistä olleita revisioita vasten, ja se on **historiallista;**; ajantasainen
isännöity näyttö löytyy osiosta [CI, päivityskattavuus ja
toistaminen](#ci-update-coverage-and-reproduction). Tämä raportti korvaa
päivätyssä [historiallisessa auditoinnissa esitetyt](AUDIT_REPORT.md)migraation tilaa koskevat väitteet; se
ei muuta auditoinnin alkuperäisiä tuloksia.

Moduulit **00–12** kuuluvat tarkasteluun. Generoidut `translations/` ja
`translated_images/` jätettiin muokkaamatta, eikä niitä laskettu ensimmäisen osapuolen ohjelmiksi.
Rajoitettuihin istuntoaineistoihin, ei tähän julkiseen tietovarastoon, jäävät raakatodennettujen tietoturvapoikkeamien viennit, täydellinen hälytysrekisteri, lähdekoodin tietoturva
näyttö ja yksityiskohtaiset komentolokit.
Tähän julkiseen tietovarastoon niitä ei ole tallennettu.

## Virallinen lähtötaso

Virallisen julkaisu/spesifikaation lähteet tarkistettiin 2.–3. joulukuuta 2026. Spesifikaation
täydellisessä julkaisuhistoriassa ei ollut uudempaa vakaata versiota eikä
uudempaa RC-versiota. Vanhempi `2026-07-28-RC` ei ole lopullinen versio.

| Komponentti                            | Havaittu kohde                                          | Virallinen näyttö                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, lopullinen                                      | [Spesifikaatio][spec], [julkaisu][spec-release], [muutosloki][spec-changelog]                |
| Python-SDK                           | `mcp==2.3.0`                                             | [Julkaisu][python-release]                                                                  |
| TypeScript-SDK                       | Modulaarinen asiakas/palvelin/ydin `2.4.0`; Node-sovitin `2.1.2` | [Julkaisu][typescript-release]                                                              |
| Vanha monoliittinen TypeScript-paketti | `@modelcontextprotocol/sdk` julkaisu `1.32.2`             | [Julkaisu][legacy-typescript-release]; ei monoliittinen SDK `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [Julkaisu][csharp-release]                                                                  |
| Java-SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust-SDK                             | `rmcp` `3.12.1`                                          | [Julkaisu][rust-release]                                                                    |
| Go                                   | Ei sovellu                                           | Ei seurattua Go-lähdekoodia tai `go.mod` tarkastelussa                                                  |
| MCP Inspector                        | Virallinen lähdejulkaisu `2.17.0`                         | [Julkaisu][inspector-release]; lähdekoodin suoritus, ei onnistunut npm-paketin asennus |
| Tietoturva / valtuutus             | Revisio `2026-07-28`                                    | [Tietoturvaohjeistus][security-spec], [valtuutus][authorization-spec]                    |

Testatut työkaluketjut olivat Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`ja Rust `1.100.1`.
Nämä ovat **testattuja versioita**, eivätkä todiste siitä, että kaikki ilmoitetut vähimmäisversiot
toimivat. Työkalut ja ympäristöt eristettiin; globaaleja suoritusaikaympäristöjä, tunnistetietoja,
tietoturva-asetuksia tai varmenteiden validointia ei muutettu.

## Historiallinen tietoturvahälytysten tilannekuva ja paikallinen soveltuvuus

> **Historiallinen tilannekuva, ei nykyinen hälytystilanne.** Kaikki tämän osion tiedot
> kerättiin 3. joulukuuta 2026 noin klo 02.00–02.32 UTC ennen
> migraatio-PR:ien yhdistämistä. Hälytysten nykytilaa ei ole tarkistettu uudelleen tätä
> raporttia varten, eikä siitä esitetä väitteitä tässä. Yhdistetyt muutokset eivät osoita, että jokin
> GitHub-hälytys olisi suljettu. Valtuutetun ylläpitäjän tulee tarkastaa Security
> -välilehti ja suorittaa sivutettujen kyselyjen haku uudelleen (katso [jäljellä olevat ylläpitäjän
> toimet](#documentation-and-remaining-operator-work)).

Lopullinen sivutettu API-haku päivänä **3. joulukuuta 2026 noin klo 02.00
UTC**, palautti aluksi samat **185 tietuetunnusta** kuin alkuperäinen
haku. Kaikki sivut haettiin. Tärkeää on, että kyselyn päätepiste, jossa käytettiin
`state=open` oli mukana **yksi tietue, joka oli jo merkitty korjatuksi 23. lokakuuta**. Erillinen
toistettu kysely vahvisti tämän ristiriidan. Tietueiden todellisten tilojen laskenta antoi tulokseksi
184 avointa hälytystä **eikä 185:tä. Historiallinen vienti säilytetään**, poistamatta korjattua tietuetta huomaamatta. Lopullinen kysely klo
02.32 UTC **palautti**
182 avointa tietuetta sekä yhden jo korjatuksi merkityn tietueen **Suorat yksittäisten tietueiden**. API-haut vahvistivat, että kahden muun lähtötilanteessa vanhentuneen kriittisen tietueen tila muuttui korjatuksi
klo 02.28 UTC. Migraatio-PR:ien ansioksi ei lueta yhtäkään sulkemista, sillä ne olivat vielä
tuolloin yhdistämättä.
Aikavyöhyke

| Vakavuus  | Aiemmin avoinna | Lopuksi avoinna | Alkuperäisen alueen ulkopuolelle siirretty paikallisesti | Auditoinnin aikana korjatuksi merkitty lähtötilanteessa vanhentunut | Edelleen alkuperäisellä alueella paikallisesti |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Kriittinen  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Korkea      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Keskitaso    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Matala       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Yhteensä** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Nämä ovat **hälytystapausten lukumääriä**, eivät yksilöllisten suositusten tai todistettujen hyväksikäyttö
polkujen lukumääriä. Täsmäytyksessä verrattiin kunkin suosituksen ilmoitettua aluetta alkuperäisiin
ja yhdistettyihin integraation lukitustiedostoihin:

- **75** tapauksessa on säilytettyjä paketteja niiden alkuperäisten alueiden ulkopuolella.
- **98** tapauksessa paketteja ei ole uudelleen luoduissa riippuvuuspuissa.
- **9** tapausta koskee poistettuja vanhentuneita niputettuja riippuvuusluetteloita.
- **2 alun perin avointa tietuetta** olivat jo lähtötilanteessa kunnossa, ja ne
  merkittiin GitHubissa korjatuiksi tilannekuvan keruun aikana.
- **Myös yksi ylimääräinen korjatuksi merkitty tietue** oli jo lähtötilanteessa kunnossa.

Puuttuminen ei ole testitulos: korvaavan ohjelman näyttö kirjataan
erikseen. Paikallinen aluevertailu ei ole kaikkien suositusten uusi kattava tarkistus, hälytyksen
kuittaaminen eikä sen sulkeminen GitHubissa. Push-ilmoitusten määrät vastasivat
todellisia avoimia tiloja, eivät suodattamattomien palautettujen rivien määriä.

| Lähde tai asetus                  | Havaittu tulos ((tilannekuva))                   | Jatkotoimi                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Dependabot avoinna / hylätty        | `182` / `0`; palautui yksi ylimääräinen korjattu tietue | Suorita sivutettu kysely uudelleen ja tarkasta tilat nyt, kun PR:t on yhdistetty                  |
| Koodin skannauksen avoimet hälytykset          | `0`                                          | Tyhjästä luettelosta ei pidä päätellä, että skannerin määritykset olisivat kattavat                            |
| Tietovaraston suositukset              | `0`                                          | Ei todista, ettei julkistamattomia puutteita olisi                                               |
| Salaisuuksien skannauksen hälytykset             | **EI VARMENNETTU**, HTTP `404`                   | Ylläpitäjän on selvitettävä, johtuuko käytön puuttuminen käyttöoikeuksista vai siitä, että skannaus on pois käytöstä                  |
| Avoimet Dependabotin luomat PR:t       | `0`                                          | Korjaus-PR:t valmisteltiin manuaalisesti, eivätkä ne olleet botin PR:iä                                   |
| CodeQL:n oletusasetusten määritys | **EI VARMENNETTU**, HTTP `403`                   | Ylläpitäjän on tarkastettava käytössä olevat asetukset                                             |
| Tietoturvapäivitysten / hälytysasetukset | **EI VARMENNETTU**, HTTP `404`                   | Asetuksia ei muutettu                                                                  |
| Yksityinen ilmoituskanava                  | API palautti `enabled: false`                | Noudata tiedoston [SECURITY.md](SECURITY.md) ohjeita ja ota yhteyttä MSRC:hen; älä ota vaihtoehtoista kanavaa käyttöön ilman hyväksyntää |

Yksityinen **185 rivin hälytysrekisteri** säilyttää kaikki 182 tietuetta, jotka olivat avoinna
tilannekuvan aikaan, sekä kolme lähtötilanteessa vanhentunutta, korjattua tietuetta. Se sisältää lähteen/tunnuksen,
GHSA:n,/CVE:n, CVSS:n, paketin/ekosysteemin, luettelon ja lähtötilanteen rivit, esimerkin, haavoittuvan
alueen, ensimmäisen korjaavan version, riippuvuussuhteen, botin PR:n tilan, iän UTC-ajassa,
lähtötilanteen ja/nykyiset versiot, GitHub-tilan, korjausryhmän ja ratkaisun. Puuttuvat API-
tiedot on merkitty nimenomaisesti **EI VARMENNETTU**. Kolmea lähtötilanteessa vanhentunutta tietuetta ei lueta näiden
muutosten ansioksi eikä niitä ole kuitattu. Tämän työn ansioksi ei lueta reaaliaikaista hälytysten sulkemista.
Tämä työ ei sulkenut hälytyksiä.

### Riippuvuuksien korjausryhmät

Kaikki kahdeksan alla olevaa PR:ää yhdistettiin versioon `main` 3. joulukuuta 2026.

| Rajaus                     | Alkuperäisiä tapauksia korjattu | Tietoturva-PR     | Nykyinen migraatio |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Moduuli 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Moduuli 03, mukaan lukien Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Moduuli 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Moduuli 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

Moduulin 04 täydellinen migraatio (#1301) korvaa vanhan, suppean riippuvuuspäivityksen
päivityksen (#1282); molemmat on yhdistetty. Tapausmäärät ovat alkuperäisen alueen
täsmäytys, joka kirjattiin yllä olevaan tilannekuvaan, eivätkä ne ole nykyisiä hälytysmääriä.

## Migraation ja natiivin suorituksen seuranta

Kaikki tämän taulukon PR:t on yhdistetty versioon `main` (3. joulukuuta 2026). Paikallinen
näyttö kirjattiin kunkin PR:n lähteestä ennen yhdistämistä, ei `main`tilanteessa; myöhempi
isännöity suoritus päivänä `main` kuvataan osiossa [CI, päivityskattavuus ja
toistaminen](#ci-update-coverage-and-reproduction). **HYVÄKSYTTY** tarkoittaa, että nimetty
paikallinen tarkistus läpäistiin sitä varten kirjatussa lähdeversiossa. Palveluntarjoajan valevastineet testaavat SDK-integraatiota, mutta eivät todista reaaliaikaista pääsyä palveluntarjoajaan. Jaetut testikokonaisuudet ja päällekkäiset
natiivit
Inspector-tarkistukset eivät saa kasvattaa riippumattomien sovellusten/lukumäärää yhteenlaskettuina.
sovellusten lukumäärää.

| Moduuli | Toimenpide ja näyttö                                                                                                                                                                                                                   | Yhdistetty PR       | Nimenomainen rajaus                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Korjattu isäntä/asiakas/malliroolit, etsintä, MRTR, federaatio ja tietojen hallintaa koskevat väitteet; neljä paikallista viitettä ja rajattu Markdown-lint tarkistus läpäisty                                                                                           | [#1293][pr1293] | Kolmen kaavion lähdekoodi tarkistettu, kaavioita ei renderöity                                                                                  |
| 01     | Keksityt,/vanhentuneet neljän kielen API:t korvattu; C:n#/Java-käännös, Pythonin/JS-lataus/syntaksitarkistus läpäisty; 36 rajattua todellista wire-vaihtoa; lopulliset JSON-skeeman tarkistukset                                                                                | [#1302][pr1302] | Sisäiset esimerkit testattiin erikseen; täyttä upstream-yhteensopivuutta ei ole sertifioitu                                                    |
| 02     | Nykyiset OAuth-/tietoturvaopit ja suojattu virallisen SDK:n esimerkki; puhdas npm-asennus/koonti, 21 testiä ja erillinen suojattu Inspectorin listaus/kutsua                                                                                      | [#1284][pr1284] | Selain/palveluntarjoaja/CIMD/pilvi-integraatio ja lopullinen suositusten päivitys ovat edelleen varmentamatta                                          |
| 03     | Kaikki 14 npm-juurta palautuvat; 13 koontia sekä JS-syntaksitarkistus, kuusi kohdennettua testikokonaisuutta ja 14 keskitettyä protokollatarkistusta; seitsemän .NET-koontia/jaettu savutesti; kuusi Java-juurta/19 testiä; kuusi Rustin natiiviryhmää; 46 Python-tarkistusta                              | [#1289][pr1289] | Yksi Python-aliprosessin käynnistyksen aikakatkaisu tapahtui; muuttamattoman kokonaisuuden uusinta-ajo läpäistiin; reaaliaikaiset mallit/identiteetti/editori/käyttöönotto varmentamatta |
| 04     | JS/TS: neljä todellista protokollatestiä; Python:/sivutuksen viisi testiä ja molemmat dokumentoidut asiakkaat; .NETin itsenäinen ja Aspire-hallittu HTTP-savutesti; kolme Java-testiä ja puhdas verify; kahdeksan Inspector-toimintoa                                | [#1301][pr1301] | Valmistumistiedot ovat nimenomaisesti simuloituja; pilvikäyttöönottoa ja npm-auditin lopullista päivitystä ei ole varmennettu                              |
| 05     | Vanhat sivukanavat korvattiin nimenomaisilla nykyisillä työnkuluilla, palveluntarjoajan omistamilla kutsuilla ja suoritettavilla esimerkeillä; 31 Python-tarkistusta, neljä Java-testiä, muistikirjan offline-tarkistukset ja viisi Inspector-toimintoa                                      | [#1285][pr1285] | Reaaliaikainen Azure/Foundry/haku/välittäjät/laadunvarmistusta ja NVD-skannausta ei ole varmennettu                                                             |
| 06     | Keksityt standardikirjaston/kontribuutio-API:t korvattiin rajatulla todellisella CSV-palvelimella; kuusi testiä, dokumentoitu asiakas ja Inspectorin listaus/suodatuskutsu läpäisty                                                                                   | [#1296][pr1296] | Ei URL- eikä/tiedostokäyttöä; julkaisemista ja muita alustoja ei ole varmennettu                                                                 |
| 07     | Korvattiin tuetut rajapinnat/tilastot/vaatimustenmukaisuusväitteet kolmella synteettisellä, lähteisiin perustuvalla skenaariolla; yhdeksän testiä sekä asiakkaan ja Inspectorin luettelot/desimaalien häviämisen käsittelykutsu läpäisee testit                                                                  | [#1298][pr1298] | Ei kliinistä validiteettia eikä reaaliaikaista EHR-järjestelmää/talousalan/palveluntarjoajan vaatimusta; ulkoisen palvelimen versiontuen toimivuutta ei ole vahvistettu                          |
| 08     | Korvattiin puutteellinen pseudokoodi nykyisellä dokumenttien haulla ja asiakkaan työnkululla; seitsemän uutta testiä, kuusi säilytettyä SQLite-sivutestitietokannan testiä ja Inspectorin luettelo/hakukutsu läpäisee testit                                                               | [#1297][pr1297] | Sivutietokanta on tavallinen Python-apuohjelma, ei MCP-päätepiste                                                                     |
| 09     | Poistettiin Chainlit/Semantic Kernel `mcp<2` estävä tekijä; nykyinen paikallinen stdio/HTTP-oletus ja rajattu opintosuunnitelman CLI; 11 unittest-tarkistusta, käännös ja dokumentoidut komennot läpäisevät testit                                                           | [#1286][pr1286] | Julkinen Learn-päätepiste ei hyväksynyt nykyaikaista etsintää; valinnainen, erikseen määritetty yhteentoimivuus vanhan version kanssa on erillinen asia                        |
| 10     | Yhdistettiin nykyisen SDK:n laboratoriotyöt ja poistettiin vanhentuneet mukana toimitetut Inspector-puut; 17 testiä hash-lukituissa pip- ja jäädytetyissä uv-ympäristöissä; oikeat kuuntelijat, Chromium, väliaikainen Git ja kaapattu editorin käynnistys; CLI:n ja todellisen Inspector-GUI:n toimivuus osoitettu | [#1290][pr1290] | Reaaliaikainen päättely, todennettu Toolkit/Copilot-käyttöliittymää, ulkoista kloonausta ja todellista editorin graafista käyttöliittymää ei ole vahvistettu                             |
| 11     | Lisättiin yksi kanoninen tietokanta/RAG-sovellus 13 oppitunnille; 39 testiä läpäisee, yksi ohitus reaaliaikaisen tietokannan vuoksi; regressio ja Inspectorin työkalutarkistukset perustuvat todelliseen etsintään                                                                                 | [#1283][pr1283] | Reaaliaikaisen PostgreSQL:n/RLS:ää, identiteettiä, upotuksia, käyttöönottoa ja kuormitusta ei ole vahvistettu                                                     |
| 12     | Korjattiin työkalujen määritys ja yhteensopivuus/turvarajat; paikalliset ja ulkoiset kohteet läpäisevät testit; olemassa oleva laskin ja raakatason modernit tarkistukset läpäisevät testit                                                                                   | [#1288][pr1288] | Nykyisen sovelluksen käyttöliittymä/OAuth- ja/pilvivaiheita ei suoritettu                                                                                 |

Rajattu nykyinen luettelo täydentää alkuperäistä 77 mahdollisen juurihakemiston luetteloa
uusilla yhteisillä testikokonaisuuksilla ja korvaavilla esimerkeillä. Siinä kirjataan
ilmoitetut riippuvuudet erikseen testatuista suoritusympäristöistä ja havaitusta verkkoprotokollan
toiminnasta. Dokumentaatiopohjaisia oppitunteja, koontijuurihakemistoja, muistikirjoja, apuohjelmia, asiakkaita ja
poistettuja käynnistyspaketteja ei ilmoiteta itsenäisesti toimiviksi palvelimiksi.
Nykyiset SDK-määritykset ja lukitustiedostot säilytetään toistettavuuden vuoksi suhteessa
kirjattuun alkuperäiseen näyttöön, ei pysyvinä yhteensopivuustakuina. Vanha
moduulin 09 oletuksen `mcp<2` rajoite poistettiin. Mikään säilytetty määritys
ei estä korjausta alkuperäisiin hälytysalueisiin; tämä päätelmä ei korvaa
estettyjä uusia neuvonantotietojen tarkistuksia. Yksityinen kiinnityspäätösten luettelo
erottaa SDK:n todelliset määritykset laajojen hakutulosten osumista projektien nimissä tai
ominaisuuksissa.

## Protokollan ja tietoturvaohjeiden muutokset

| Vaatimus             | Toteutettu tai testattu                                                                                                             | Rajoitus                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Tilaton ydin          | Todellinen etsintä; pyyntö `_meta`, palvelimen identiteetti, täydelliset tulokset; ei vanhan version kättelyä/istunto-otsake testatuissa moderneissa poluissa        | Ei kattava SDK:n ylävirran vaatimustenmukaisuustestisarja                                                            |
| Siirtotapa               | Natiivin stdio:n ja Streamable HTTP:n asiakkaat/palvelimet; moderni HTTP-reititys/tulosten tarkistukset                                                  | Tuotantovälityspalvelimen, selaimen, käyttöönoton ja alkuperän käytännöt on validoitava ympäristökohtaisesti              |
| MRTR                    | Asiakkaan omistama syötteiden todellinen ratkaisu/palveluntarjoajaintegraatio, tyypitetyt vastaukset ja suojattu tila soveltuvissa esimerkeissä                 | Eheys ei tarkoita kertakäyttöistä käsittelyä tai vaikutusten idempotenssia; täsmälleen saman valtuutetun pyynnön uusinta voi toistaa vaikutuksen |
| Etsinnän todisteet      | Python-asiakkaat lähettävät etsintäpyynnön nimenomaisesti, validoivat `DiscoverResult`, ja ottavat sen sitten käyttöön                                                   | Pakotettu tila `discover()` yksin voi palauttaa synteettistä välimuistidataa, eikä se ole näyttöä verkkoliikenteestä                       |
| Tulosten/välimuistin toiminta   | Raakatason tarkistukset kattavat `resultType`, välimuistin kentät, palvelimen identiteetin, deterministisen luetteloinnin ja virheelliset/puuttuvat syötteet nimetyissä testikokonaisuuksissa       | Inspectorin normalisointi ei ole näyttöä kaikkien raakatason kenttien toiminnasta                                                 |
| Sivutus              | Muuttumaton 12 resurssin luettelo, neljän kohteen sivut, kohdistimen validointi, luettavat merkinnät ja vanhentuneen/virheellisen kohdistimen virheet                  | Ei väitetä tuotantotason usean kirjoittajan tilannekuvasemantiikkaa                                                      |
| Vanhentuneet ominaisuudet     | Otantaa/Juurihakemistoja/Kirjaamisen erottelut, nykyiset korvaavat ratkaisut, valinnaiset tilaukset/edistymisen ja Tasks-laajennuksen merkinnät                | Ei väitetä, että kaikki valinnaiset laajennukset olisi otettu käyttöön tai testattu                                            |
| OAuth ja valtuutus | Resurssipalvelimen ja asiakkaan/palveluntarjoajan vastuut, kohdeyleisö/myöntäjä/laajuustarkistukset, ei tunnuksen välittämistä eteenpäin, CIMD/PKCE/SSRF-ohjeet | Vuorovaikutteista myöntäjäintegraatiota ja tuotantotason usean vuokralaisen hallintaa ei ole vahvistettu                              |
| Luottamus ja sivuvaikutukset  | Kutsujaan sidottu valtuutus, rajatut syötteet, vähimmät oikeudet, työkalujen epäluotettu sisältö ja täsmäytysohjeet                      | Ei yleistä väitettä siitä, että kahvat, huomautukset tai sisältösuodattimet valvoisivat valtuutusta                         |

Seurattuun lähdekoodiin kohdistettu vanhentuneiden mallien haku tuotti **19** osumia, jotka luokiteltiin eikä
poistettu summittaisesti: neljä kelvollista C# stdio-builder-kutsua, kuusi vahvistusta siitä, että
istunto-otsakkeet puuttuvat, yksi upotettu MRTR-otantamenetelmän vahvistus, yksi RSA
avaingeneraattorin alustus ja seitsemän SDK:n luokan/testien käyttökertaa `ClientSession`
Nämä eivät osoita vanhan version verkkoprotokollan toimintaa. Historialliset vertailut,
nimenomaiset ulkoiset yhteensopivuustilat, CLI-aliakset ja vanhentuneiden ominaisuuksien
selitykset on tarkoituksella merkitty sellaisiksi.

Muutettujen tuotantokäytön luottamusrajojen kohdennetussa riippumattomassa staattisessa katselmoinnissa
ei raportoitu **uusia, vahvasti perusteltuja lähdekoodin haavoittuvuuksia tarkastellussa
laajuudessa**. Se ei ollut koko lähtötason, ajonaikainen, riippuvuus-, käyttöönotto- eikä muodollinen
tietoturva-arviointi. Rajattuun näyttöön sisältyy SDK:n reunatapausten rajoituksia; mitään
arkaluonteista havaintoa ei julkaistu julkisena neuvonantotietona.

## Skannerien näyttö ja puutteet

| Tarkistus                           | Nykyinen näyttö                                                                                                              | Tarkennus                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Alkuperäiset GitHub-hälytysalueet    | Kaikki 185 alkuperäistä tunnistetta täsmäytetty 3. joulukuuta otoksen tilanteeseen: 182 avointa ja kolme lähtötasossa vanhentunutta, korjattua; 182 uutta paikallisesti selvitetty       | Historiallinen tilanne, ei nykyinen hälytystila; ei kata uusia neuvonantotietoja eikä tämän työn ansioksi lueta hälytysten sulkemista reaaliajassa         |
| npm-auditoinnit                      | Useat rajatut auditoinnit läpäistiin; useat viimeiset päivitysyritykset palauttivat HTTP `429`-virheen; suorat päätepisteiden TLS-virheet säilytettiin            | **EI VAHVISTETTU** virheen kohdalla; aiemmat vain tietoturvaa koskevat riippuvuuskaaviot eivät ole modernisointimigraation auditointituloksia             |
| NuGet                           | Kahdessatoista projektin tarkistuksessa ei havaittu tunnettuja haavoittuvuuksia käännetyn omistajan tarkistuksissa                                           | Ei todiste kaikkien sovellusten tietoturvasta                                                                        |
| Cargo                           | Kuusi natiivia auditointia läpäistiin korjausten jälkeen; tiedoksi annetut ylläpitovaroitukset säilytettiin                                       | Neuvonantotietojen osumamäärät ja GitHub-hälytysten esiintymämäärät ovat eri mittareita                                     |
| Java Dependency-Check           | NVD-tietokannan/API-käyttö oli puutteellista                                                                                            | **EI VAHVISTETTU**, ei puhdas tarkistus                                                                             |
| Python                          | Aiempi näyttö natiiveista auditoinneista säilytetään; uudet kiinnitetyt ympäristöt palautetaan ja ne läpäisevät testit `pip check`                                  | Riippuvuuksien yhdenmukaisuus ei ole haavoittuvuuksien skannausta; aiemmat tulokset eivät sertifioi kaikkia lopullisia ympäristöjä |
| Inspectorin valinnainen lähdekoodikoonti | Moduulin 10 eksplisiittiset ohitukset: root-, web- ja launcher-auditoinnit palauttivat nollan; erillisen CLI-aliprojektin päivitys epäonnistui `429`/TLS | Lähdejulkaisu, npm-julkaisu, CLI, GUI ja koko puun auditointi ovat erillisiä väitteitä                           |
| CodeQL                          | Moduulin 03 PR-tarkistukset läpäisivät viisi kielianalyysiä; [`main` suorituskerta osoitteessa `5fea3b7`][main-codeql] läpäisi kaikki kuusi (lisää Actionsin)   | Havaitut suoritukset eivät todista koko repositorion määrityksiä; oletusasetusten määritys on **VAHVISTAMATON**       |
| Salaisuudet                         | Lopullinen, salaisuudet peittävä työhakemistohaku löysi yhden muuttumattoman, vanhentuneen lab JWT:n; vahvistettuja aktiivisia tunnistetietoja ei löytynyt; API ei ollut käytettävissä         | Tämä ei ole aktiivisten tunnistetietojen kelvollisuuden tarkistus eikä koko historian kattava haku; tunnistetietoja ei vaihdettu eikä historiaa kirjoitettu uudelleen                      |

Inspector CLI:n tarkistuksissa käytettiin virallista lähdekoodin commitia
`2069a1a4d8c777360621f4c90c04017012bd5fae`. Versiosta `2.17.0` suoritus oli
todennettu kyseisen lähdekoodin perusteella. npm-julkaisun vastaavuus jäi selvittämättä.
Moduulissa 10 kuvataan rajatut, toistettavissa olevat valinnaisten työkalujen ohitukset ja erillinen
GUI-näyttö; nämä tulokset eivät sertifioi muualla käytettyä muuttamatonta CLI-puuta.

## CI, päivitysten kattavuus ja toistaminen

[PR #1281][pr1281] lisäsi polkusuodatetun natiivin validoinnin, manifestien etsinnän,
jaettujen testikokonaisuuksien riippuvuussuhteet ja Dependabot-kattavuuden. Se on yhdistetty haaraan
`main`.

### Nykyinen isännöity näyttö commitissa `main`

Commitissa `main` commit `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, joka sisältää kaikki
migraatio- ja aloittelijan käyttökulkua koskevat PR:t:

- Näyteajon [validointiajo][main-ci] (push-tapahtuma; [workflow'n
  määritelmä](.github/workflows/samples-ci.yml)) **onnistui: 29/29 työtä
  onnistui**. Näihin kuuluvat valintatyö ja **28 natiivia suoritusyksikköä**
  (6 Cargoa, 8 Mavenia, 3 npm:ää, 2 NuGetia ja 9 pipiä). Yhtäkään ei ohitettu.
- CodeQL-ajo [CodeQL-ajo][main-codeql] läpäisi kaikki **kuusi** analyysityötä: Rust,
  Actions, Python, JavaScript,/TypeScript, Java,/Kotlin ja C#. GitHub ilmoitti
  tapahtumakseen `dynamic`; käytössä olevan oletusasetusten määrityksen tila on edelleen
  **VAHVISTAMATON** (katso [asetustaulukkoa](#historical-security-alert-snapshot-and-local-applicability)).
- Paikallinen uusi ajo samassa commitissa läpäisi **50** infrastruktuuriregressiot
  (alla kuvattu aiempi tilannekuva kirjasi 49). Koko valintaraportti löysi jälleen
  ekosysteemien **71** hakemistomerkintää, jotka kattavat/seuratut **99** manifesti- ja lukitustiedostot,
  suoritettavaa yksikköä ja **28** jaetun testikokonaisuuden kattamaa **43** jäsentä
  .

Myöhemmät aloittelijan käyttökulkua koskevat PR:t ovat enimmäkseen dokumentaatiota, mutta neljä niistä
(#1323, #1325, #1329 ja #1332) muuttivat myös muistikirjoja, koodia tai testejä, ja
PR #1332 muutti esimerkkirekisteriä. Nämä muutokset tulivat moduulin
seurannan yhdistämistä edeltävän näytön jälkeen; onnistunut isännöity ajo commitissa `main` kattaa ne.
Tämä ajo ei osoita palveluntarjoajien käytettävyyttä, graafisten työkalujen tai
avustavan teknologian toimintaa, Windowsin token-tiedostojen yksityisyyttä eikä kaikkia dokumentaation
sisäisiä esimerkkejä.
Moduuleilla 00, 01 ja 12 ei ole isännöityä suoritusyksikköä; niiden näyttönä ovat
aiemmat paikalliset ja sisäiset tarkistukset, jotka on kirjattu yllä, eivät isännöity matriisi.

### Historiallinen yhdistämistä edeltävä näyttö

Aiemmassa integroidun lähdekoodin tilannekuvassa (`a76d99d1…`):

- **77** alkuperäisillä auditointiehdokkailla on yhä eksplisiittiset luokitukset.
- **71** Löydetyt ekosysteemien/hakemistomerkinnät kattavat **99** seuratut manifesti-
  ja lukitustiedostot.
- **28** Natiivit suoritusyksiköt kattavat itsensä ja **43** jaetun testikokonaisuuden
  jäsenet; yhtäkään näistä 71 merkinnästä ei jätetä huomaamatta.
- **49** infrastruktuuriregressiota läpäistiin, mukaan lukien todellinen Dependabot-YAML-
  kattavuus, erillisen asiakkaan/sivututus,/apufunktion reititys ja seuratut ratkaisu-
  polut.
- Uudelleen luotu staattinen luettelo löysi **72** riippuvuusmääritystä ja
  jäsennettyä **96** Python-tiedostoa. Syntaksin jäsentäminen ei ole ohjelman suorittamista.

Lukumäärissä käytetään eri, eksplisiittisiä nimittäjiä. Jaettua testikokonaisuutta ei toisteta
jokaiselle tuotantoprojektille. Workflow ei suorita kaikkia Markdownin sisäisiä esimerkkejä; moduulin 01 erillistä neljän kielen näyttöä ei pidä
esittää isännöidyn matriisin kattavuutena.
Moduulin 01 erillistä neljän kielen näyttöä ei pidä esittää isännöidyn matriisin kattavuutena.

Yksikkökohtaiset täsmälliset asennus-/koonti-/ja testausargumenttitaulukot ylläpidetään tiedostossa
[esimerkkirekisteri](../../.github/samples.json) ja ne selitetään
[suorittimen dokumentaatiossa](.github/scripts/README.md). Puuttuvat komennot, nollasta poikkeavat poistumiskoodit
ja tyhjä testien etsintätulos johtavat epäonnistumiseen ohituksen sijasta.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

Yllä oleva komento luo paikallisen valintaraportin; älä tallenna luotuja lokeja
tai todennettuja vientitiedostoja versionhallintaan. Python-syntaksin käännös ei ole paketin koonti,
eikä onnistunut valitsin tarkoita, että sovellusmatriisi olisi onnistunut.

Ensimmäinen [integrointiajo][initial-ci] epäonnistui virheellisen moduulin 04 ratkaisupolun
ja moduulin 08 aiempien/10 manifestin puuttumisen vuoksi. Jälkimmäiset toimitettiin
niiden migraatioissa. Toinen ajo vahvisti ratkaisupolkuvirheen. Se
korjattiin PR:ssä #1281 regressiotestillä, joka epäonnistuu ennen korjausta. Toinen
ajo läpäisi muut 28 työtään, mukaan lukien moduulin 08/10 korvaavaa manifestia.
Korjattu [yhdistetyn lähdekoodin ajo][final-ci] validoi yhdistämistä edeltäneen version
`a76d99d1…`: **ONNISTUI, 29/29 työtä läpäisi**. Näihin kuuluivat etsintä-
ja infrastruktuurityö sekä kaikki **28 natiivia suoritusyksikköä**. Mikään työ ei ollut
odottamassa, peruutettu, epäonnistunut tai ohitettu lopputuloksen lukemishetkellä. Dokumentoidut
testitapausten ohitukset, kuten reaaliaikaista tietokantaa koskeva tapaus, ovat silti voimassa; onnistuneet työt eivät
osoita reaaliaikaisen integraation kattavuutta eivätkä kaikkia dokumentaation sisäisiä esimerkkejä.

### Integrointihistoria

Moduulien PR:t valmisteltiin natiiveina pinoina ja itsenäisinä PR:inä, minkä jälkeen ne yhdistettiin
haaraan `main` 3. joulukuuta 2026. Aiempi katselmointijärjestys on säilytetty
viitteeksi:

- Natiivi pino **1287**: [#1278][pr1278] ja sitten [#1284][pr1284].
- Natiivi pino **1299**: [#1279][pr1279], [#1289][pr1289], sitten [#1301][pr1301];
  Moduulin 04 .NET-testikokonaisuus käyttää moduulin 03 apufunktiota.
- Natiivi pino **1300**: [#1277][pr1277] ja sitten [#1290][pr1290].
- Loput moduuli-PR:t olivat itsenäisiä. Juuren historiallisten dokumenttien päivitykset
  ovat PR:ssä [#1280][pr1280]; tämä raportti ja CI-infrastruktuuri ovat PR:ssä
  [#1281][pr1281].

Pinon pohja/järjestys/kärki/jonovartijat tarkistettiin ennen rekisteröintiä ja tarkka
jälkiehdot tarkistettiin jälkikäteen. Pinon rekisteröinti ei **itse** yhdistänyt
PR:iä, ottanut automaattista yhdistämistä käyttöön, kuitannut hälytyksiä, rebasoinut muiden omistajien haaroja tai muuttanut
asetukset. Seuraavat yhdistämiset on kirjattu PR-historiaan.

## Dokumentaatio ja jäljellä oleva ylläpitotyö

Alun perin vahvistetut puuttuvat paikalliset viittaukset ja käytöstä poistetut kohteet
korjattiin tai poistettiin niitä ylläpitävien moduulien PR:issä. Korvaavat linkit
tarkistettiin, niitä ei arvattu. Käyttöoikeuksien rajoittamat/ehdolliset kohteet ovat edelleen
nimenomaisesti vahvistamatta. Rajatun lint-tarkistuksen tulos ei ole väite koko tietovaraston puhtaudesta
: säilyneet muotoiluhavainnot, etenkin pitkät rivit moduuleissa 01/02/04 sekä
joissakin edistyneissä aineistoissa, on tuotu esiin yksittäisissä PR:issä. Ennen yhdistämistä tehty kattava
Markdown-linkkitarkistus ratkaisi **818 paikallista viittausta** asiakirjoissa **174
Asiakirjoista**. ulkoisesta kohteesta **449**, **441** palautti onnistumistuloksen; kahdeksan on edelleen
vahvistamatta estettyjen/ehdollisten vastausten, verkkoyhteyden aikakatkaisujen tai kahden
GitHubin sosiaalisen navigoinnin sivun vuoksi, jotka palauttavat anonyymille käyttäjälle HTTP 404 -virheen. Ankkureita, raakaa HTML:ää, ajonaikaisia URL-osoitteita tai sisäänkirjautuneen käyttöliittymän toimintaa ei varmennettu. Erillisessä, vain paikallisia viittauksia koskevassa
tarkistuksessa, joka tehtiin tämän päivityksen yhteydessä englanninkielisille asiakirjoille
ulkopuolelta (ja `translations/` löytyi
`translated_images/`) 1 520 paikallista tiedostoviittausta **175 asiakirjasta** eikä yhtään aidosti puuttuvaa kohdetta; ainoa merkitty kohta on koodilohkon **väärä positiivinen osuma tiedostossa**
. Tarkistuksessa käytettiin
eri `03-GettingStarted/10-advanced/README.md`laskentamenetelmää kuin yllä esitetyissä historiallisissa luvuissa, joten nämä kaksi joukkoa eivät ole
vertailukelpoisia, eikä siinä tarkistettu uudelleen ulkoisia linkkejä, jotka ovat edelleen
VAHVISTAMATTA **yhdistetyn tilan osalta.**
Jokainen muutettu englanninkielinen Markdown-lähdetiedosto on käännettävä uudelleen tarkistuksen jälkeen. Kunkin

moduulin ja aloittelijan oppimispolun PR:ssä luetellaan sen tarkat lähdepolut; rajoitettu
lopullinen
sisältää siirto-PR:ien polkujen yhdistelmän. Tässä `retranslation-paths.json` päivityksessä muuttuvat myös
Älä muokkaa käsin luotuja käännöksiä. Commitissa `README.md`, `changelog.md` , yhtään commitia ei ole muutettu tiedostossa `REMEDIATION_REPORT.md`.
joulukuun 2. päivän 2026 jälkeen, joten käännetyt versiot ovat jäljessä `main` yhdistetyistä englanninkielisistä muutoksista. Vain `5fea3b7`on versionhallinnassa polussa
; käännöstyönkulku, joka `translations/` viittaa kohteeseen
ei ole tässä checkoutissa. Ylläpitäjien on varmistettava käytössä oleva `samples-ci.yml` Co-op Translator -prosessi sen sijaan, että oletettaisiin käännösten luomisen tapahtuneen.
`.github/workflows/`Jäljellä olevat toimet edellyttävät valtuutettua ylläpitäjää tai hyväksyttyä ympäristöä: `AGENTS.md` Nyt kun PR:t on yhdistetty, suorita kaikki sivutetut hälytysviennit uudelleen ja tee uudet
natiivien neuvontalähteiden tarkistukset sekä vertaa niitä yllä olevaan historialliseen tilannekuvaan.
Älä käsittele yhdistettyjä korjauksia suljettuina hälytyksinä. Täsmäytä kolme

lähtötilanteesta vanhentunutta tietuetta ennen hälytysten hylkäämistä.

1. Varmista salaisuuksien tarkistus, push-suojaus, tietoturvapäivitysten asetukset ja
   CodeQL:n todellinen kattavuus. Noudata arkaluonteisissa ilmoituksissa MSRC:n ohjeita.
   Suorita reaaliaikaisen myöntäjän
   PKCE:n
2. CIMD:n, tietokannan
   RLS:n, mallin, pilvi-
3. välityspalvelimen, käyttöliittymän ja/käyttöönoton tarkistukset hyväksytyillä resursseilla ja tunnistetiedoilla. Älä käsittele valeobjekteja/tai loopback-testitoteutuksia näinä integraatioina./Tarkastele SDK:iden ylävirran rajoituksia ja estettyjen skannerien näyttöä sekä varmista/koko vaatimustenmukaisuustestistö ennen kuin väität vaatimustenmukaisuuden olevan täydellinen.
   Luo käännökset uudelleen käytössä olevan prosessin kautta ja varmista, että se
   suoritettiin, sillä yhdistetyt englanninkieliset muutokset eivät vielä näy käännöksissä.
4. Yhteenveto
   siirtomuutokset ja aloittelijan oppimispolun muutokset on yhdistetty kohteeseen
5. . Kohteessa
   isännöity Sample-validointi onnistui

**29/29 työssä:** ja CodeQL:n
`main`kuudessa kuudesta analyysiajosta; ensimmäisen osapuolen opetus-esimerkeillä on ajantasaiset `5fea3b7`toimivat offline-korvaavat toteutukset, ja jäljellä olevat puutteet on kirjattu. Nykyistä (Security-välilehden tilaa ei ole haettu uudelleen tätä raporttia varten: historiallisen tilannekuvan 182 avointa hälytystä) ovat peräisin yhdistämisiä edeltävältä ajalta eivätkä ole tämänhetkinen lukumäärä.
(Käyttöönoton, skannerien ja protokollien täydellistä sertifiointia) ei ole vahvistettu.
Asiakirjojen
asiakirjoissa
paikallista tiedostoviittausta
asiakirjasta **ei ole osoitettu.**.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->