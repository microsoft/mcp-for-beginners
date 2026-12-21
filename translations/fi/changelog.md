# Muutosloki: MCP aloittelijoille -opetussuunnitelma

Tämä asiakirja kirjaa kaikki merkittävät muutokset Model Context Protocol (MCP) -opetussuunnitelmaan. Muutokset on dokumentoitu käänteisessä aikajärjestyksessä (uusimmat ensin).

## 10. joulukuuta 2026

### Työkalujen, malliesimerkkien ja riippuvuuksien päivitys

- Lisättiin valinnainen [paikallinen koodihakuharjoitus](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  jossa käytetään kertakäyttöistä tietovarastoa sekä Pythonin stdio-asiakasta ja -palvelinta. Se
  selittää prosessien käyttöoikeudet, paikalliset välimuistit ja mallidatan paljastumisen.
- Päivitettiin ajantasaiset Inspector-ohjeet ja suoritettavat komennot korjattuun
  [Inspector 2.18.0 -versioon](./03-GettingStarted/13-mcp-inspector/README.md).
  Aiempi versio 2.17.0 on altis
  [ylävirran tietoturvatiedotteessa kuvatulle haavoittuvuudelle](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Historiallisissa validointitietueissa säilytetään niissä testatut versiot.
- Korvattiin Foundry Toolbox -määrityksen vanhentunutta mallia koskevat esimerkit
  sekä [suoran generoinnin oppitunti](./05-AdvancedTopics/mcp-sampling/README.md)
  käyttämään `gpt-5.6-sol`. Generointiesimerkissä käytetään Responses API:n reasoning
  effort -asetusta temperature-asetuksen sijaan, ja siinä selitetään tulostokenien rajoitukset.
- Päivitettiin OpenAI-, httpx2- ja Azure Identity -riippuvuudet niissä esimerkeissä, joita muutos koski.
  Moduulissa 10 tarkistetaan nyt lukitustiedoston yhdenmukaisuus ja validoidaan lukitut `uv` sekä
  tarkistussummalla varmennetut `pip` asennukset CI:ssä.
- Kiinnitettiin moduulin 11 `httpx2` versio `2.17.1`versioon, joka on yhteensopiva dokumentoidun
  Python 3.13 -suoritusympäristön kanssa, ja lisättiin `aiohttp`, jota asynkroninen Azure Identity edellyttää.
- Korjattiin [C-# asiakasoppitunnin](./03-GettingStarted/02-client/README.md)
  linkit virallisiin prompti- ja resurssiesimerkkeihin.

## 5. joulukuuta 2026

### Julkiseen käyttöön valmiuden puutteiden korjaus

- Päivitettiin muuttumaton `cross-spawn` ohitus ylävirran versioon 7.1.1
  commitiin ja päivitettiin niiden npm-lukitustiedostot, joihin vaikutus ulottui, ilmoituksen
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Tämä korvaa aiemman version 7.1.0 lievennyksen juuri julkaistun tietoturvatiedotteen osalta;
  päivätty siirtymätietue säilyy ennallaan.
- Poistettiin hyväksymättömät baggage-ominaisuudet ennen palveluntarjoajapyyntöjen välittämistä
  ja hylättiin useat asiakkaan todennustavat molemmissa paikallisissa tokenien
  päätepisteissä. Pythonin ja TypeScriptin regressiotestit kattavat korjaukset.
- Päivitettiin Microsoftin tietoturvaraportoinnin mallipohja ja ohitettiin paikalliset
  ympäristövariantit, sisäkkäiset koontitulosteet ja pytest-välimuistit, mutta säilytettiin
  ympäristöpohjat.
- Poistettiin kolme luotua MCP Apps -tiedostoa lähdekoodinhallinnasta. Esimerkin
  ohjeissa kootaan nyt sen käyttöliittymäpaketti ennen käynnistystä; puhdas koonti ja
  SDK:ta käyttävä resurssitesti luovat tarvittavan tulosteen uudelleen.
- Korjattiin nykyiset vaatimustenmukaisuuden yhteenvedot, päivitettiin README-tiedoston esimerkki-CI:tä koskeva
  näyttö uusimpaan 37/37:n päähaaran ajoon ja korvattiin kaksi rikkinäistä Watch-
  ja Star-merkin kohdetta. Aiemmat päivätyt auditointitulokset säilyvät ennallaan.

### Asiakas-/palvelin-vaatimustenmukaisuuden tarkistusportin täydentäminen

- Lisättiin vain loopback-osoitteessa toimiva Python SDK -ajuri kaikille 32 vaaditulle ylävirran asiakasskenaariolle
  ilman virheiden vertailutasoa, ja säilytettiin kunkin skenaarion verkkotietueet.
- Lisättiin negatiivinen asiakas, jonka on epäonnistuttava täsmälleen puuttuvan metatiedon tarkistuksessa.
  Ajotestit hylkäävät puuttuvan näytön, odottamattomat onnistumiset ja asiaankuulumattomat virheet.
- Korjattiin kanonisen Python-yhdyskäytävän tilaustenvastausten puskurointi ja lisättiin
  replikatunnisteen metatiedot. Neljä tarkistusta läpäistään nyt, joten vertailutaso laskee
  34:stä 30:een; jäljellä olevat puutteet on ilmoitettu selkeästi, eikä vaatimustenmukaisuutta väitetä täydelliseksi.
- Seuraava loopback-Origin-korjaus laskee vertailutason 29 tarkistukseen,
  joista kukin on merkitty `not implemented in lesson scope`. Erillinen viite-
  valaisin läpäisee 37/37 vaadittua palvelinskenaariota ilman vertailutasoa; sen
  tulos ei vahvista koriesimerkin vaatimustenmukaisuutta.
- Päivitettiin [tarkistusportin dokumentaatio](./.github/conformance/README.md), testi-
  oppitunti, ominaisuusmatriisi ja toteutusraportti. Tämä korvaa aiemman
  vain palvelinta koskeneen tarkistusporttiväitteen; historiatiedot säilyvät Git-historiassa.

### Päivättyjen etäyhteentoimivuustodisteiden säilyttäminen

- Lisättiin [Microsoft Learnin verkkoliikenteestä tehdyt havainnot](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  hylätty heinäkuinen etsintäkoetin ja erillinen, nimenomaisesti vanha yhteys,
  jossa neuvoteltiin versiosta 2025-06-18 ja lueteltiin työkalut. Ei työkalukutsuja eikä tunnistetietoja.
- Lisättiin valinnainen havainnoija ja viisi offline-testiä, jotka hylkäävät huomaamattoman alennuksen,
  erottelevat valtuutusvirheet ja estävät vanhan luettelon
  esittämisen heinäkuun näyttönä. Esimerkki-CI suorittaa ne uudelleen myös, kun tallenne muuttuu.
- Päivitettiin ominaisuusmatriisi ja toteutusraportti, mutta säilytettiin
  Foundryn isännöityjen päätepisteiden varaukset ja 3. joulukuuta tehty havainto.

## 4. joulukuuta 2026

### Tuotantokäyttöön siirtymisen päätösmuistion puutteiden korjaaminen

- Lisättiin käytännön harjoituksia, joista jokaisessa on paikalliset testiaineistot ja negatiiviset testit:
  - [Pysyvät tehtävät](./05-AdvancedTopics/mcp-tasks/README.md): valinnaisuus,
    pysyvät käsittelijät, `tasks/update` syöte, peruutusaikomus ja
    eri kutsujan pääsyn estäminen.
  - [Yhdyskäytävän käytäntö](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    reititys ja `Mcp-Param-*` pyyntötekstiin verratut tarkistetut otsakkeet, käyttöoikeusalueen korotus,
    ja W3C:n jäljityskonteksti.
  - [Yritystason todennuksen valinnainen osio](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    käyttäjän delegointi, asiakkaan tunnistetiedot ja EMA ID-JAG -vaihto, joissa on
    kolme erillistä kohdeyleisöä.
  - [Löytäminen ei tarkoita luottamusta](./06-CommunityContributions/discover-vs-trust/README.md):
    paikallinen `server.json` validointi, vaiheittain merkityt Beta-laajennukset sekä
    Skills-valinnainen osio, jossa verrataan luotettua taitoa muokattuun taitoon.
  - [Siirtyminen marraskuussa käytössä olleesta vertaisversiosta](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    vanhat ja uudet jäljet, huomaamattoman alennuksen aiheuttama virhe sekä siirtymäkortti
    kullekin kielelle. Python-, TypeScript-, C-#, Rust- ja Java-ratkaisut käyttävät samoja jäädytettyjä vertaisia omalla SDK:llaan, ja jokainen osoittaa, että
    käyttöoikeusvirhe ei koskaan valitse vanhempaa revisiota.
    (tyhjä)
  - [Kaksi todellista replikaa](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    ja [työkalusuunnittelu](./08-BestPractices/tool-design/README.md).
- Laajennettiin olemassa olevia oppitunteja:
  - 3.18:aan lisättiin URL-tilan suostumusvirta.
  - 3.19:ään lisättiin sovellustason kaksoiskappaleiden tunnistus ja verkkoliikenteen tallennin.
  - 5.4:ssä käsitellään nyt ensin eksplisiittisiä argumentteja, resurssien URI-tunnisteita ja valtuutusta.
  - 5.6:n nimeksi vaihdettiin ”Kutsu mallia suoraan”.
  - Oppituntien 3.2 ja 3.13 elinkaarilauseissa ei enää väitetä, että ensimmäinen
    pyyntö olisi aina tietynlainen.
- Siirrettiin tilaton ydinoppitunti Javaan ja Rustiin sekä usean edestakaisen viestin
  oppitunti Javaan. Kaikki viisi kieltä toistavat nyt yhden jaetun verkkoliikenteen jäljityksen
  esimerkki-CI:ssä.
- Havaittiin, että TypeScript SDK 2.4.0:n `serveStdio` toiminta lakkaa tarkistamasta protokollan
  versiota ensimmäisen uuden pyynnön jälkeen. TypeScriptin tilattomaan ydin-esimerkkiin
  lisättiin jokaiselle pyynnölle oma merkitty tarkistus, joka palauttaa `-32022`, ja
  [TypeScriptin siirtymäkortissa](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  selitetään miksi.
- Päivitettiin C-# esimerkit ja testit versiosta `ModelContextProtocol` 2.4.0 versioon 2.4.1.
- Lisättiin ylävirran vaatimustenmukaisuuden työnkulku, joka on kiinnitetty versioon
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. Se suorittaa oppitunnin 3.17
  palvelimen tunnettujen virheiden tallennettua vertailutasoa vasten, edellyttää, että testipalvelin
  läpäisee jokaisen vaaditun skenaarion, ja että tarkoituksella rikotun
  palvelimen versiotarkistukset epäonnistuvat.
- Päivitettiin `AGENTS.md`: laajuus 00–12, päivätty SDK-matriisi sekä
  Inspectorin, pakettien palautuksen ja vaatimustenmukaisuustulosten erot.
- Lisättiin TypeScript-versiot
  [välimuistiharjoituksesta](./04-PracticalImplementation/caching/typescript/README.md),
  sekä [yhdyskäytävän käytäntöharjoituksesta](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  ja yritystason todennuksen valinnaisen osion
  [ydinsopimuksesta](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Jokainen suoritetaan esimerkki-CI:ssä.
- Lisättiin tallennettuja jälkiä [reaaliaikaiseen suoratoistoon](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  ja [luotettavuuden sivuesimerkkeihin](./08-BestPractices/reliability-sidecars/README.md):
  ”kysy myöhemmin uudelleen”, ”ilmoita, kun luettelo muuttuu” ja ”kerro, miten tämän
  pyynnön käsittely etenee” rinnakkain, ja kustakin on yksi virhejälki.
- Lisättiin [ominaisuusmatriisi,](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  jossa ilmoitetaan kunkin kielisolun näyttö tai syy, miksi se on VAHVISTAMATON.

### Tilaus- ja välimuistiharjoitusten lisääminen

- Lisättiin [oppitunti 3.19](./03-GettingStarted/19-subscriptions/README.md) kielellä
  Python: `subscriptions/listen` virta, jossa on resurssisuodatin,
  vahvistettu suodatin ja tilauksen tunniste, välimuistin tyhjennys `ResourceUpdated`,
  palvelimen hallitussa sulkemisessa sekä kuuntelun jatkaminen uudella haulla, koska väliin jääneitä
  tapahtumia ei toisteta. CI:ssä suoritetaan kahdeksan SDK-testiä, joihin kuuluvat äkillinen siirtoyhteyden EOF,
  uusi yhteys, vanhentuneen välimuistin täsmäytys ja palautumisen jälkeiset päivitykset.
- Lisättiin [välimuistiharjoitus](./04-PracticalImplementation/caching/README.md) moduuliin
  4: `ttlMs` sekä `cacheScope` vihjeet, `use`/`refresh`/`bypass` välimuistin
  tilat, vanhentuneen kohdistimen poistaminen ja osioidut jaetut tallennustilat. Yksityisiin välimuistiosioihin
  sisältyvät validoidut tunnistetiedot ja tosiasiallinen valtuutuskonteksti,
  ei pelkkä käyttäjätunnus. Regressiotestit kattavat supistetut käyttöoikeusalueet, tokenien kierrätyksen,
  käytäntömuutokset ja saman aiheen vuokralaismuutokset.
- Korjattiin Inspectorin viestiloki: (esimerkki alkaa etsinnällä, eikä kyseessä ole
  pakollinen kättely), asiakasoppitunnin `ping` ja etsintää koskevat huomiot, tietoturvaoppitunnin
  vaatimukset `_meta` ja OAuthin vahvistuskohdat sekä
  oppaan 2026-07-28 tilauksen palautumista ja laajennusvaiheita koskeva sanamuoto.
  Parhaat käytännöt luettelevat nyt `task` Tasks-laajennuksen tulostetyypin.

### Ositeltujen pyyntöjen välittäminen uuden yhdyskäytävän kautta

- Korjattiin oppitunnin 3.17 TypeScript-yhdyskäytävä, joka palautti kelvollisista ositelluista
  pyynnöistä HTTP 500 -virheen, poistamalla saapuvan transfer-encoding-otsakkeen ennen pyynnön rungon
  välittämistä puskuroidussa muodossa. Replikoiden väliset testit lähettävät nyt ositellut pyynnöt suoraan
  kunkin kielen yhdyskäytävän kautta ilman testitallenninta.

### Uusien esimerkkien prosessien käynnistämisen riippuvuuden korjaaminen

- Kiinnitettiin kummankin uuden TypeScript-esimerkin transitiivinen `cross-spawn` riippuvuus
  varmennettuun ylävirran versioon 7.1.0, kuten olemassa olevissa esimerkeissä.
  Tämä korjaa [Windowsin komentojonotiedostojen komentoinjektion](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  ja [Windowsin argumentti-injektion](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  muuttamatta MCP SDK -versiokiinnityksiä.

### Usean edestakaisen viestin selvennyspyyntöesimerkkien lisääminen

- Lisättiin [oppitunti 3.18](./03-GettingStarted/18-multi-round-trip/README.md) kielellä
  Python, TypeScript ja C#: ei-arkaluonteinen tyylin valinta ja käyttäjän nimenomaiset
  päätökset, suojattu tila, uudet yritystunnisteet ja tilan täsmällinen palautus.
- Lisättiin ominaisuuden, hyväksynnän ja/hylkäämisen,/peruutuksen, virheellisen syötteen, peukaloinnin ja vanhenemisen tarkistukset sekä
  kutsujan/argumenttien sidonta- ja toistotarkistukset oikeita SDK-palvelimia ja
  asiakkaita vasten. Esikatselu on vain luku -tilassa; tilan suojaus ei estä käyttöä uudelleen.
- Linkitettiin uudet selvennyspyyntö- ja nimenomaista kontekstia käsittelevät oppitunnit
  [Sampling-korvausta koskevasta huomautuksesta](./03-GettingStarted/14-sampling/README.md).
  Suoran palveluntarjoajan esimerkit ovat edelleen suositeltu tapa korvata generointi.

### Nykyaikaisten tilattomien esimerkkien lisääminen

- Lisättiin [oppitunti 3.17](./03-GettingStarted/17-stateless-core/README.md) kielellä Python,
  TypeScript ja C#: todellinen etsintä, pyyntökohtaiset metatiedot, eksplisiittiset
  kutsujaan sidotut korikäsittelijät, sallittujen listan mukaiset dokumentit ja kaksi SDK-kuuntelijaa
  vuorotteluun perustuvan yhdyskäytävän takana.
- Lisättiin verkkoliikenne- ja SDK-asiakastestejä replikoiden välisen jatkamisen, omistajuuden,
  otsakkeiden yhdenmukaisuuden, versio- ja yksityisten välimuistivihjeiden tarkistamiseen. Esimerkissä käytetään
  loopback-yhteyden opetusidentiteettejä ja prosessin sisäistä jaettua tallennustilaa, ei tuotantotason
  todennusta tai hajautettua pysyvää tallennusta.

### Haavoittuvien dotenv-riippuvuuksien korjaaminen

- Päivitettiin Pythonin malliasiakkaan ja rajatun todennuksen ratkaisut versiosta
  `python-dotenv==1.2.1` versioon `1.2.2`, joka on ensimmäinen korjattu julkaisu haavoittuvuudelle
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  Tietoturvatiedote koskee symbolisten linkkien seuraamista `.env` uudelleenkirjoituksen aikana; nämä
  esimerkit lataavat ympäristötiedostoja eivätkä kutsu haavoittuvia kirjoitusrajapintoja.
- Kaksi muuta dotenv-hälytystä viittasivat oppitunnin 3.14 manifestteihin, jotka poistettiin
  poistokerroksessa. GitHub ilmoittaa nyt hälytysten 1602/ja 1603 korjaantuneen poistojen jälkeen, kun ne
  saavuttivat oletushaaran; niitä ei hylätty manuaalisesti.

### Virheellisten itsenäisten MCP-esimerkkien poistaminen

- Poistettiin orvoksi jäänyt Rust-asiakasluettelo: sen vanhentunut elinkaari ja olematon
  sisarsijainti korvattiin suoritettavalla
  [nykyaikaisella Rust-asiakkaalla](./03-GettingStarted/02-client/solution/rust/README.md).
- Poistettiin oppitunnin 3.14 itsenäinen Sampling-koodi, tuoteharjoitus ja
  päällekkäinen suoran palveluntarjoajan vertailu. Sampling on edelleen vanhentunut
  myös MRTR:n [sisällä; korvaava ratkaisu](./03-GettingStarted/14-sampling/README.md)
  linkittää suoran palveluntarjoajan asiakkaisiin, suoraan generointiin ja nykyiseen selvennyspyyntötoimintoon.
- Päivitetty navigointi ja esimerkkikokonaisuuden jäsenyys. Jatkuvuuden eheys,
  vanheneminen, pyyntöjen/kutsujan sidonta ja toiston tarkistukset pysyvät
  vain elicitationia käyttävässä testifixturessa; vanhentunutta Sampling-payloadia ei tarvita.
- Säilytetty [What's Changed -oppitunti](./01-CoreConcepts/mcp-2026-07-28.md),
  Moduulin 05 eksplisiittisen kontekstin ja suoran generoinnin oppitunnit sekä alla olevat
  historialliset merkinnät. SDK-versioita ei muutettu eikä uusia opetusesimerkkejä lisätty.
- Käännöstiedostoja ei muokattu. Tarkat poistot, korvaavat linkit,
  validoinnin rajoitukset ja uudelleenluonnin lähteet on kirjattu
  [migraatiolokiin](./working/mcp-2026-07-28-migration.md#removal-ledger).

### MCP:n 2026-07-28-esimerkkien migraation auditointi

Kaikkien esimerkkien auditoinnissa suhteessa [MCP-spesifikaatioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
havaittiin, että repositorio käyttää jo tavoite-SDK:ita, joten migraatio on pieni. Koko
luettelo ja tulokset ovat tiedostossa
[työstettävä/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Tietokantalaboratorion palvelin (`11-MCPServerHandsOnLabs/solution`)** ei enää kutsu
  SDK:n vanhentunutta protokollalokin apufunktiota. Raportointityökalu kirjaa puhdistetun
  rivimäärän stderr-tulosteeseen Pythonin `logging` moduulin kautta, sillä Logging-
  ominaisuus on vanhentunut spesifikaatiossa 2026-07-28. Verkkoviestitestit ja englanninkielinen laboratorio-
  teksti päivitettiin vastaamaan tätä, ja testikokonaisuus läpäistään nyt, kun vanhentumisesta annettavat
  varoitukset käsitellään virheinä.
- **TypeScriptin stdio-palvelin (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  paketin kuvauksessa mainitaan nyt spesifikaatio 2026-07-28 aiemman 2025-11-25:n sijaan.
  Koodi käytti jo nykyaikaista `serveStdio` sisääntulopistettä.
- SDK-versioita ei muutettu; nykyiset lukitut versiot vastaavat jo nykyisiä tavoiteversioita.

## 3. joulukuuta 2026

Tämän päivän merkinnät on lueteltu uusimmasta vanhimpaan.

### Microsoft Foundry Toolboxin kattavuus (vaiheet 1–3)

Yhdistetty 3. joulukuuta 2026 kolmena päällekkäisenä PR:nä:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (vaihe 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (vaihe 2) ja
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (vaihe 3),
joista kukin rakentuu edellisen päälle.

- **Selitettiin Foundry Toolkitin, Toolboxin ja MCP-sillan erot** oppitunnissa 3.7 ja
  oppitunnissa 5.13. Lisättiin toisiinsa linkitetyt sanastomerkinnät Foundry Toolkitille, Foundry
  Toolboxille ja MCP-sillalle, jolloin
  [sanastossa](./00-Introduction/glossary.md) on nyt 45 termiä (#1335).
- **Lisättiin valinnainen oppitunti 3.16,
  [Mikä on Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  merkinnällä *Valinnainen – edellyttää pilvipalvelua*. Siinä luetellaan toolboxin työkalut MCP
  Inspectorin ja Python-asiakasohjelman avulla, selitetään, ettei `require_approval=always`
  estä kutsua päätepisteessä, ja annetaan siivousohjeet. Offline-
  testit ovat hakemistossa `03-GettingStarted/tests/python/test_toolbox.py`; tosiaikaisia ajoja
  oikeaa toolboxia vasten ei tehty (#1336).
- **Lisättiin valinnainen oppitunti 5.18,
  [Isännöity agentti Foundry Toolboxilla](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  merkinnällä *Valinnainen – edellyttää pilvipalvelua*, ja sisältää vain Python- ja .NET-esimerkit. Kutsuja
  pyytää käyttäjältä hyväksynnän ennen mitä tahansa hyväksyntää vaativaa työkalua ja hylkää kutsun, jos
  kukaan ei voi vastata. Oppitunnissa käsitellään myös versioiden lukitsemista, työkalujen hakua ja
  käyttäjän puolesta kirjautumista, merkitään Preview-ominaisuudet ja annetaan
  siivousohjeet. Offline-hyväksyntätestit ajetaan CI:ssä (Pythonin pytestillä ja
  .NETin smoke runnerilla); tosiaikaisia ajoja oikeaa toolboxia vasten ei tehty
  (#1337).
- **Molemmat oppitunnit merkittiin *Valinnainen – edellyttää pilvipalvelua*** juuritason README-tiedostossa,
  opinto-oppaassa sekä moduulien 03 ja 05 oppituntiluetteloissa. Jokaisessa luettelossa
  kerrotaan oppitunnin edellyttävän Azuren (maksullisia resursseja). Esimerkkien validointirekisteriin
  (`.github/samples.json`) sisältyvät nyt oppitunnin 3.16 Python-esimerkki ja
  oppitunnin 5.18 .NET-projektit, ja Dependabot tarkistaa NuGet-paketit polusta
  `05-AdvancedTopics`.
- **Päähaaran validointi:** Commitissa `main` commit `8c13e61`,
  [esimerkkien validointiajo](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  läpäisi kaikki 31 työtä (yhden valintatyön ja 30 esimerkkiprojektityötä). Näihin
  kuuluvat moduulin 03 Python-testit, jotka kattavat oppitunnin 3.16, sekä oppitunnin 5.18
  Python- ja .NET-työt. Myös
  [CodeQL-ajo](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  läpäisi kaikki kuusi kielianalyysiä. Kahden aiemman
  yhdistämiscommitin esimerkkien validointiajot peruutettiin, koska työnkulku peruuttaa käynnissä olevan ajon
  uudemman pushin saapuessa. Esimerkkitestit suoritetaan offline-tilassa; niissä ei käytetty elävää
  toolboxia, Azure-resursseja eikä käyttöönotettua mallia.
- Toolboxin yhteensopivuutta MCP:n kanssa `2026-07-28` ei ole testattu tällä
  kurssilla. Seurantatehtävä
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334), suljettiin
  merkinnällä, että Toolbox-tiimin kanssa tehdään jatkotoimia validoinnin suhteen. Yhteensopivuustestin tulosta ei ole kirjattu tähän.
  Tähän ei ole kirjattu yhteensopivuustestin tulosta.
- Englanninkielisten lähteiden muutokset edellyttävät automaattista uudelleenkääntämistä, mukaan lukien uusi
  oppitunti ja esimerkkien README-tiedostot. Luotuja käännöksiä ja käännettyjä kuvia
  ei muokattu.

### Aloittelijan oppimispolku ja nykytila

Yhdistetty PR:issä [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
– [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332), yksi
PR aluetta kohti. Kyse oli pääasiassa dokumentaatiomuutoksista, mutta neljässä PR:ssä muutettiin myös
koodia, muistikirjoja tai testejä (alla luetelluilla tavoilla).

- **Juuritason README kohdennettiin uudelleen** pika-aloitukseen, oppimistavoitteisiin, viisivaiheiseen
  oppimispolkuun, taso- ja aika-arvioihin sekä keskeisiin esitietoihin.
  Ylläpitäjän tilaan liittyvät tiedot siirrettiin oppimateriaalista tähän
  muutoslokiin ja [korjausraporttiin](./REMEDIATION_REPORT.md).
- **Lisättiin sanasto,** jossa on 42 keskeistä termiä
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) ja päivitettiin
  opinto- [opas](./study_guide.md) oppimispoluilla, mukaan lukien
  nopeutettu polku (00, 01, 03.01, 03.02, 03.13 ja sitten 02) aika-arvioineen.
- **Kaikki 13 moduulia uudistettiin (00-12)** aloittelijoille selkeämmillä tavoitteilla,
  esitiedoilla ja jatkoaskelilla. Kunkin moduulin PR:ssä luetellaan muutetut englanninkieliset
  lähteet.
- **Oppituntien yhteydessä muutettiin koodia ja testejä:**
  - Mallin ehdottamat työkalukutsut edellyttävät nyt hyväksyntää kaikkien viiden kielen LLM-asiakasratkaisuissa,
    ja MCP Apps -oppitunnissa sen ohjauskomponentit merkitään
    (#1332).
  - TypeScriptin simple-auth-ratkaisu käsittelee token-tiedostoja erillisessä
    moduulissa, ja siinä on token-testit (#1332).
  - Lisättiin Python-laskimen testi
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) sekä
    tietokantalaboratorion dokumenttitesti
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Uudistettiin kaksi moduulin 05 muistikirjaa (#1323) ja päivitettiin esimerkkien validointi-
    rekisteri (`.github/samples.json`) sekä sen testit (#1332).
- **Päähaaran validointi:** Commitissa `main` commit `5fea3b7`,
  [esimerkkien validointiajo](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  läpäisi kaikki 29 työtä (yhden valintatyön ja 28 esimerkkiprojektityötä), ja
  [CodeQL-ajo](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  läpäisi kaikki kuusi kielianalyysiä. Nämä lukumäärät koskevat vain kyseisiä työnkulkuja.
  Ne eivät todista, että jokainen oppitunnin koodikatkelma toimii, eivätkä kata eläviä
  palveluntarjoajia, graafisia työkaluja tai avustavaa teknologiaa, Windowsin token-tiedostojen
  yksityisyyttä eivätkä minkään tietoturvahälytyksen sulkemista.
- Englanninkielisten lähteiden muutokset edellyttävät automaattista uudelleenkääntämistä. Käännöksiin ei ole tullut muutoksia
  2. joulukuuta jälkeen, joten käännetyt kopiot saattavat olla näistä
  päivityksistä jäljessä. Luotuja käännöksiä ja käännettyjä kuvia ei muokattu.

### MCP:n 2026-07-28-migraatio, CI-kattavuus ja riippuvuuspäivitykset

Yhdistetty 3. joulukuuta 2026 PR:issä
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) –
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **Moduulien 00–12 ensimmäisen osapuolen oppitunnit ja esimerkit siirrettiin** MCP:hen
  `2026-07-28`: tilattomiin pyyntöihin, `server/discover`pyyntömetatietoihin,
  `resultType`sekä tarkistettuihin valtuutus- ja tietoturvaohjeisiin. Moduulien
  PR:t: [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11), ja
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **Vanhentuneet tai tukemattomat esimerkit korvattiin** (keksityt rajapinnat, vanhat
  sivukanavat sekä perusteettomat tilasto- ja vaatimustenmukaisuusväitteet) korvattiin
  suoritettavilla, ajantasaisilla esimerkeillä.
- **Moduulikohtaiset riippuvuuspäivitykset yhdistettiin** moduuleille 02, 03, 04 ja
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282), sekä
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277)). Moduulin 04
  täydellinen migraatio numerossa #1301 korvaa suppean päivityksen #1282.
- **Lisättiin esimerkkien validointi ja päivitysten kattavuus** numerossa
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281): siihen lisättiin
  esimerkkirekisteri, polkusuodatettu natiivivalidointi, manifestien etsintä ja
  Dependabot-kattavuus. Lisäksi lisättiin [korjausraportti](./REMEDIATION_REPORT.md).
  Puuttuvat komennot, nollasta poikkeavat poistumiskoodit ja tyhjä testien etsintätulos aiheuttavat virheen eivätkä
  ohitusta.
- **Historiallisten dokumenttien päivitykset yhdistettiin** numerossa
  [PR #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **Tavanomaiset riippuvuuspäivitykset yhdistettiin:** `@modelcontextprotocol/node` 2.1.0 versioon
  CIMD:n/DCR-todennusesimerkissä (#1304), Spring Boot -aloitusprojektin versioon 4.2.0 (#1313),
  sekä pydantic-, httpx- ja python-dotenv-paketteihin (#1314– #1317).
- Yhdistetyt korjaukset eivät osoita, että GitHubin tietoturvahälytykset olisi suljettu.
  Ylläpitäjien tulee tarkistaa hälytysten tila, salaisuuksien skannaus ja tehokkaat
  CodeQL-asetukset valtuutetulla Security-välilehden käyttöoikeudella. Tiedot jätetään tämän
  julkisen tiedoston ulkopuolelle.

### Historiallinen lähtötilanne ja korjausten seuranta

- Auditointiraportti merkittiin [auditointiraportiksi](./AUDIT_REPORT.md) joka kuvaa 2. joulukuuta vallinnutta historiallista lähtötilannetta
  alkuperäisiä lukumääriä tai esimerkkien tuloksia muuttamatta.
- Linkitettiin [korjausraporttiin](./REMEDIATION_REPORT.md) myöhempiä
  muutoksia, nykyistä varmennuskattavuutta ja jäljellä olevia esteitä varten. Tämä
  oheisdokumentti yhdistettiin
  [PR:ssä #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Isäntä-, asiakas-, palvelin- ja malliroolit selvennettiin juuritason
  README-tiedostossa ja opinto-oppaassa. Pelkät SDK-versiot eivät osoita vaatimustenmukaisuutta.
- Joulukuun 3. päivän alun sivutettu Dependabot-hälytysnäkymä tallennettiin (185
  palautetut tietueet, joista yksi oli jo korjattu,) historiallisena tilannekuvana, ei nykyisenä
  hälytystilana. Avoimet korjauspäivitykset eivät tarkoita, että hälytykset olisi suljettu; salaisuuksien skannaus ja tietoturva-asetukset, joihin ei ole pääsyä,
  jäävät varmentamatta.

## 2. joulukuuta 2026

### Validoinnin auditointi ja protokollan täsmennykset

- Lisättiin päivätty [auditointiraportti](./AUDIT_REPORT.md) virallisiin lähteisiin perustuvalla
  lähtötilanteella, esimerkkiluettelolla, havaituilla komentotuloksilla, kattavuuspuutteilla ja
  priorisoiduilla jatkotoimilla. Tämä on osittainen auditointi, ei tietoturvahyväksyntä
  eikä väite siitä, että jokainen esimerkki toimii.
- Korjattiin `2026-07-28` MRTR-esimerkki, pakolliset result- ja cache-kentät,
  siirtomekanismien poistot, etsintävaatimukset ja valtuutusvastauksen myöntäjän
  tarkistukset. Kaikuvastauksena palautetun tilan eheyden suojaus ja kutsujan sidonta täsmennettiin.
- Tahallaan säilytetyt vanhojen SDK-versioiden esimerkit erotettiin nykyisten SDK-versioiden
  saatavuudesta, ja opinto-oppaan Tasks- ja SSE-merkinnät korjattiin.
- Valmisteltiin erilliset moduulikohtaiset riippuvuus- ja laskinpäivitykset; niiden
  tarkistus- ja yhdistämistila kirjataan auditointiraporttiin ja myöhemmän siirron osalta
  korjausraporttiin [korjausraportti](./REMEDIATION_REPORT.md).
- Yhdistettiin myös 2. joulukuuta: Python-asiakas noudattaa nyt työkaluluettelon
  sivutusta ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  rikkinäiset edistyneen tietoturvan resurssilinkit korjattiin
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), Python-
  esimerkit yhdenmukaistettiin tuettujen MCP SDK -versioiden kanssa
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), ja
  tavanomaiset riippuvuuspäivitykset yhdistettiin (#1257– #1269 sekä #1273–
  #1276).
- Englanninkieliset lähdemuutokset on käännettävä automaattisesti uudelleen. Luotuja käännöksiä
  ja käännettyjä kuvia ei muokattu.

## 9. syyskuuta 2026

### MCP 2026-07-28 -lopullisen määrityksen mukautus

Päivitettiin englanninkielinen opetussuunnitelma julkaisuehdokkaan ja `2025-11-25`
perusohjeistuksen pohjalta lopullisen MCP- `2026-07-28` määrityksen mukaiseksi.

- **Päivitettiin**: viittaukset nykyiseen versioon, määrityksen linkit, tilattomia
  pyyntöjä koskevat ohjeet, `server/discover`Streamable HTTP -otsakkeet ja Tasks-laajennuksen
  elinkaari 38 englanninkielisessä dokumentaatiotiedostossa.
- **Korjattiin**: Elicitation käyttää nyt `elicitation/create`ja Sampling käyttää
  `sampling/createMessage`kun taas `InputRequiredResult.resultType` käyttää
  `"input_required"`.
- **Korvattiin**: epätarkka Root Context -keskustelutilaa käsittelevä oppitunti
  määrityksen mukaisella Roots-oppitunnilla, joka käsittelee tiedostojärjestelmää koskevia informatiivisia vihjeitä,
  nykyistä usean edestakaisen viestin työnkulkua, tietoturvarajoja ja siirtymisvaihtoehtoja.
- **Täsmennettiin**: että Roots, Sampling, Logging ja Dynamic Client Registration ovat
  vanhentuneita versiossa `2026-07-28`, ja dokumentoitiin suositellut korvaajat sekä aikaisin
  poistopäivä.
- **Merkittiin**: näytteet, jotka ovat yhä riippuvaisia MCP:stä, `2025-11-25`HTTP+SSE:stä,
  alustusvaiheen kättelyistä tai protokollaistunnoista, vanhoiksi
  yhteensopivuusesimerkeiksi sen sijaan, että niitä esitettäisiin nykyisinä toteutuksina.
- **Tietoturvaohjeistus**: Päivitettiin erilliset tietoturvaoppaat käyttämään
  pyyntökohtaista valtuutusta ja eksplisiittisiä sovellustilan tunnisteita
  poistettujen protokollaistuntotunnisteiden sijaan. Client ID Metadata Documents on nyt
  ensisijainen rekisteröintitapa, ja DCR on dokumentoitu vain yhteensopivuuden vuoksi.
- **Tukimateriaali**: Päivitettiin opinto-opas, osallistujan tarkistuslista,
  Publora-tapaustutkimus ja APIM-tapaustutkimus. APIM-ohje suosittelee nyt
  sen nykyistä Streamable HTTP `/mcp` päätepistettä vanhentuneen sijaan `/sse`.
- **Vakiintuneet linkit**: Korvattiin käytöstä poistetut ja luonnosvaiheen määritys-URL-osoitteet englanninkielisestä
  lähde-Markdownista versioiduilla `2026-07-28` linkeillä ja säilytettiin nimenomaiset
  linkit vanhoihin versioihin, kun näyte on edelleen sidottu vanhempiin työkaluihin.
- **Vakaat tiedostonimet**: Nimettiin lopullisen määrityksen opas ja kaksi tietoturvaopasta uudelleen poistamalla niistä julkaisuehdokas- ja vuosiloppuliitteet, ja päivitettiin sitten kaikki englanninkieliset
  hyperlinkit niiden vakaisiin polkuihin.
  hyperlinkit niiden vakaisiin polkuihin.
- **Uusi valtuutusnäyte**: Lisättiin testattu
  [TypeScriptin MCP- `2026-07-28` resurssipalvelin](./02-Security/samples/cimd-dcr-auth/README.md)
  joka vertaa ensisijaisia Client ID Metadata Documents -asiakirjoja vanhentuneeseen Dynamic
  Client Registration -varamenettelyyn. Näyte sisältää RFC 9728 -löytämisen, JWKS-
  validoinnin, työkalukohtaiset käyttöoikeusalueet, kaksitoista testiä ja Auth0-asennusohjeen.
- **Käännösten laajuus**: Muokattiin vain englanninkielisiä lähdetiedostoja; luodut
  käännökset ja käännetyt kuvat jätettiin ennalleen, sillä ne käännetään automaattisesti.

## 29. heinäkuuta 2026

### Uusi moduulin 08 oheisoppitunti: luotettavuuden sidecar-komponentit ja turvalliset uudelleenyritykset

Lisättiin toimittajariippumaton oheisoppitunti MCP-työkaluille, jotka aiheuttavat todellisia
vaikutuksia; oppitunti on yhdenmukainen lopullisen `2026-07-28` määrityksen kanssa.

- **Uusi**: Luotettavuuden sidecar-komponentteja käsittelevä [oheisoppitunti][reliability-sidecar]
  käyttää yhtä tukipyyntöön liittyvää tarinaa, kahta Mermaid-kaaviota ja uudelleenyrityksen päätöspolkua
  selittääkseen vakaat toimintotunnisteet, atomisen kaksoiskappaleiden hyväksynnän,
  täsmäytyksen, todisteet ja Tasks-laajennuksen rajat.
- **Uusi**: Pythonin standardikirjastoa ja SQLitea käyttävä vikasietoisuuden injektointiharjoitus
  käyttää erillisiä toiminto- ja tukipyyntötietovarastoja osoittaakseen, että vastaus voi kadota
  ulkoisen vaikutuksen vahvistamisen jälkeen. Kuusi determinististä testiä kattavat naiivit
  kaksoiskappaleet, suojatun palautumisen uudelleenkäynnistyksen jälkeen, hyötykuormaristiriidat, välimuistiin tallennetut tulokset,
  aktiiviset varaukset ja rinnakkaisen kaksoiskappaleiden hyväksynnän.
- **Päivitettiin**: Moduuli 08 linkittää nyt oheisoppituntiin ja määrittelee
  lopullisen `2026-07-28` tilattoman pyyntömallin, erottaa OpenTelemetry-
  havainnoitavuuden vanhentuneesta MCP:n lokitustoiminnosta ja rajaa
  yleisen uudelleenyritysesimerkin vain luku -toimintoihin.
- **Valinnainen**: Oppitunti yhdistää sen siirrettävät käsitteet yhteen tunnisteelliseen yhteisön
  toteutukseen tekemättä isännöidystä palvelusta tai verkkokutsusta
  harjoituksen osaa.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2. heinäkuuta 2026

### Uusi oppitunti: MCP-määrityksen 2026-07-28 julkaisuehdokas

Lisättiin käsittely tulevasta `2026-07-28` MCP-määrityksen julkaisuehdokkaasta (josta ilmoitettiin 21. toukokuuta 2026; lopullinen julkaisu on määrä tehdä 28. heinäkuuta 2026), yhteenveto perustuu [viralliseen ilmoitusblogikirjoitukseen](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Opetussuunnitelman perustana säilyy **MCP Specification 2025-11-25** uuden version julkaisuun saakka, joten tämä esitetään tulevaisuuteen suuntautuvana ohjeistuksena eikä olemassa olevien oppituntien uudelleenkirjoituksena.

- **Uusi**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — kattava oppitunti, joka käsittelee tilatonta protokollan ydintä, (poistettavaa `initialize` kättelyä ja `Mcp-Session-Id`)uutta `Mcp-Method`/`Mcp-Name` reititysotsakkeita, `ttlMs`/`cacheScope` välimuistin metatietoja, W3C Trace Context -kontekstia `_meta`sekä virallista Extensions-kehystä, (MCP Appsia ja uutta Tasks-laajennusta), kuutta valtuutuksen vahvistamiseen liittyvää SEP-ehdotusta, Roots-toiminnon vanhentumista,/Samplingin/ja Loggingin vanhentumista sekä työkalumääritysten siirtymistä täyteen JSON Schema 2020-12 -tukeen.
- **Päivitettiin** tulevaisuuteen suuntautuvilla huomautuksilla, jotka linkittävät uuteen oppituntiin:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): protokollaversion huomautus sekä Sampling-/Roots-/Logging-/ja Tasks-osat sekä ”Mitä seuraavaksi”
  - [02-Security/README.md](./02-Security/README.md): valtuutuksen vahvistamista käsittelevä huomautus
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): huomautus tilattomasta siirtotavasta
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): huomautus Samplingin vanhentumisesta
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): huomautus Loggingin vanhentumisesta ja Tasks-laajennuksesta
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): tilattoman/istuntojen reitityksen huomautus
  - [README.md](./README.md): ”Tulevaisuuteen” -huomautus määritysosiossa ja uusi `1.1` merkintä opetussuunnitelman moduulitaulukossa
  - [study_guide.md](./study_guide.md): tulevaisuuteen suuntautuva luettelokohta Core Concepts -yleiskatsauksen alla ja päivätty lisähuomautus
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): huomautus `mcp-session-id` siirtotapakartasta ennen tilatonta pyyntömallia
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): moduulin yleiskatsaushuomautus Root Contexts -toiminnosta,/Samplingin vanhentumisesta ja Tasks-laajennuksesta
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): huomautus valtuutuksen vahvistamisesta

## 24. kesäkuuta 2026

### Uusi oppitunti: MCP:n käyttö Copilot-sovelluksessa

- [Työkalut-osio](./12-tooling/README.md) Lisättiin työkalut-osio.
- [MCP Copilot-sovelluksessa](./12-tooling/01-copilot-app/README.md)

## 16. kesäkuuta 2026

### MCP-määrityksen yhdenmukaistaminen ja näytteiden validointi

Opetussuunnitelma tarkistettiin nykyisen **MCP Specification 2025-11-25 -määrityksen** ja uusimpien virallisten SDK:iden perusteella. Sen jälkeen korjattiin jäljellä olevat vanhentuneet määritysviittaukset ja varmistettiin, että keskeiset näytteet edelleen kääntyvät ja toimivat.

#### Määritysversion viittausten korjaukset (2025-06-18 / 2025-03-26 → 2025-11-25)

Englanninkielistä sisältöä päivitettiin kohdista, joissa vanhempaa määritysversiota väitettiin edelleen *nykyiseksi/uusimmaksi* standardiksi, ja linkit ohjattiin kanonisiin `modelcontextprotocol.io` määrityspolkuihin:
- **05-AdvancedTopics/mcp-security/README.md**: Päivitettiin ”Nykyinen standardi” -banneri, johdanto, keskeisten tietoturvaperiaatteiden otsikko, pakollisten vaatimusten otsikko, Microsoft Entra ID -osio, Viitteet ja lisäresurssit -linkit sekä lopun tietoturvahuomautus (8 viittausta) versioon 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Päivitettiin lisäresurssien määrityslinkki ja ”Nykyinen standardi” -banneri versioon 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Vanhentunut `2025-03-26` security-and-trust-linkki korvattiin nykyisellä 2025-11-25-version tietoturvan parhaiden käytäntöjen sivulla
- **03-GettingStarted/14-sampling/README.md**: Päivitettiin virallisten Sampling-dokumenttien linkki versioon 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Päivitettiin preesensissä ollut viittaus ”nykyiseen MCP-määritykseen” sekä lisäresurssien määrityslinkki versioon 2025-11-25 (Historialliset SSE:n vanhentumista koskevat huomautukset jätettiin ennalleen tarkkuuden vuoksi)

#### Näytteiden validointi nykyisiä SDK:ita vasten

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` ratkesi `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` onnistui ilman tyyppivirheitä — nykyiset `McpServer`/`StdioServerTransport` rajapinnat ovat edelleen kelvollisia
- **Python (03-GettingStarted/01-first-server/solution/python)**: Validoitiin eristetyssä `.venv` ympäristössä, ja `mcp[cli]` (1.27.2); `py_compile` onnistui sekä `FastMCP.list_tools()` palautti oikein `add` ja `subtract` työkalut
- Vahvistettiin, että kaikkien näytteiden `@modelcontextprotocol/sdk` versioalueet (`>=1.26.0` / `^1.26.0` / `^1.27.0`) ratkeavat ongelmitta nykyiseen `1.29.0` versioon ilman rikkovia rajapintamuutoksia

#### Riippuvuusversioiden kiinnitysten yhdenmukaistaminen (versioerojen korjaaminen)

Vanhentuneet SDK-kiinnitykset päivitettiin niin, että jokainen näyte käyttää nykyistä MCP-julkaisua ja noudattaa koko repositoriossa käytettyä käytäntöä:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Päivitettiin `@modelcontextprotocol/sdk` versiosta `^1.8.0` → `>=1.26.0` ja päivitettiin vanhentunut `"updated for MCP 2025-06-18"` paketin kuvaus muotoon `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** ja **lab4/code/github_mcp_server/pyproject.toml**: Päivitettiin tarkka versio `mcp==1.23.0` → `mcp>=1.26.0`; luotiin uudelleen molemmat `uv.lock` tiedostot (`uv lock`) niin, että lukitustiedostot ratkeavat nykyiseen `mcp 1.27.2` versioon ja pysyvät manifestien kanssa synkronoituina

#### Opetussuunnitelman aukkoanalyysi — uusimman määrityksen ominaisuuksien kattavuus

Varmistettiin, että opetussuunnitelma kattaa jo kaikki MCP 2025-11-25:ssä esitellyt/laajennetut perusominaisuudet, joten sisältöaukkoja ei ole jäljellä:
- **Sampling**: Oppitunti 03-GettingStarted/14-sampling sekä 05-AdvancedTopics/mcp-sampling
- **Elicitation (URL-tila mukaan lukien)**: Dokumentoitu tiedostoissa 01-CoreConcepts ja 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Dokumentoitu tiedostoissa 00-Introduction, 01-CoreConcepts ja 05-AdvancedTopics/mcp-root-contexts
- **Tasks (kokeelliset, pitkäkestoiset toiminnot)**: Dokumentoitu tiedostoissa 01-CoreConcepts ja 05-AdvancedTopics/mcp-protocol-features
- **Työkalujen annotaatiot** (`readOnlyHint` / `destructiveHint`): dokumentoitu tiedostoissa 01-CoreConcepts ja 05-AdvancedTopics/mcp-protocol-features

### Tietoturvan vahvistaminen ja riippuvuuksien haavoittuvuuksien korjaaminen

Kaikki riippuvuusmanifestit ja näytteiden lähdekoodi tarkistettiin kattavasti tietoturvan osalta, minkä jälkeen kaikki ilmoitetut npm-neuvot ja yksi kooditason havainto korjattiin. Korjausten jälkeen `npm audit` raportit osoittavat **0 haavoittuvuutta** jokaisessa auditoidussa hakemistossa.

#### npm-riippuvuuksien haavoittuvuudet (transitiiviset) — Korjattu

Auditoitiin kaikki 15 versionhallintaan tallennettua `package-lock.json` tiedostoa. Haavoittuvuudet rajoittuivat MCP Inspector -kehitystyökalun, OpenAI-asiakasohjelman ja MCP SDK:n tuomiin transitiivisiin riippuvuuksiin; ne on nyt kaikki korjattu rikkomatta näytteitä:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** ja **lab3/code/weather_mcp/inspector**: Päivitettiin `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), mikä poisti niputettujen `ajv`, `brace-expansion`, `diff`, `path-to-regexp` ja `ws` varoitusten vuoksi. Lisättiin npm-merkintä `overrides` joka pakottaa korjatun `shell-quote@1.8.4` poistamaan jäljellä olevan kriittisen varoituksen, jonka aiheutti `concurrently`; molemmat lukitustiedostot luotiin uudelleen (nyt 0 haavoittuvuutta)
- **03-GettingStarted/samples/typescript**: `npm audit fix` päivitettiin transitiivinen riippuvuus `qs` (kohtalaista) haavoittuvuutta sisältävään korjattuun versioon
- **03-GettingStarted/samples/javascript**: `npm audit fix` päivitettiin transitiivinen riippuvuus `hono` (kohtalaista) haavoittuvuutta sisältävään korjattuun versioon
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` päivitettiin transitiivinen riippuvuus `form-data` (vakavaa) haavoittuvuutta sisältävään korjattuun versioon
- **03-GettingStarted/11-simple-auth/solution/typescript**: Luotiin puuttuva `package-lock.json` jotta projekti olisi toistettavissa ja auditoitavissa (0 haavoittuvuutta)

#### Kooditason tietoturvakorjaus (OWASP A03: Injektio)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Poistettiin `shell=True` työkalusta. Aiempi toteutus `open_in_vscode` salli `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` kansion polussa olevien komentotulkin erikoismerkkien tulkitsemisen `cmd.exe` (komentoinjektion hyökkäysvektorin). Nyt se käynnistää ratkaistun `Code.exe` suoraan kansion sisältävänä argumenttina – ilman komentotulkkia – joten toiminta on vastaava mutta turvallinen

#### Python-riippuvuuksien auditointi

- Auditoitiin kaikki Pythonin requirements-kokonaisuudet työkalulla `pip-audit`. `05-AdvancedTopics` ja `03-GettingStarted/samples/python` havaittiin **ettei tunnettuja haavoittuvuuksia ole** (niiden `mcp` / `httpx` / `pydantic` / `python-dotenv` versiorajat ratkaisevat nykyisiin korjattuihin versioihin)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` havaitsi transitiivisessa riippuvuudessa **`werkzeug` 3.1.1** kolme `safe_join` Windows-laitenimiin liittyvää DoS-tietoturvatiedotetta — `CVE-2025-66221`, `CVE-2026-21860`, ja `CVE-2026-27199` (kaikki korjattu versiossa 3.1.6). Lisättiin eksplisiittinen tietoturvaversiorajaus `werkzeug>=3.1.6` jotta käytössä on korjattu versio; varmistettiin, että rajoitus ratkeaa ongelmitta `chainlit` / `mcp` / `semantic-kernel` pinolla

### Tuotenimen uudelleenbrändäys

Kaikki opetussuunnitelman sisältö päivitettiin vastaamaan Microsoftin tuotebrändien uudistusta:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Discord-yhteisön linkki päivitetty
- **AGENTS.md**: Discord-palvelimen viittaus päivitetty
- **README.md**: Teknologiaekosysteemin viittaukset päivitetty
- **study_guide.md**: Tapaustutkimusviittaukset päivitetty
- **05-AdvancedTopics/README.md**: Moduulin 5.13 otsikko ja kuvaus päivitetty
- **05-AdvancedTopics/mcp-integration/README.md**: Osion otsikko ja kuvaus päivitetty
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Koko moduulin otsikko ja sisältö päivitetty
- **05-AdvancedTopics/mcp-security-entra/README.md**: Ristiinviittauslinkki päivitetty
- **07-LessonsfromEarlyAdoption/README.md**: Tapaustutkimusviittaukset päivitetty
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Osion 9 otsikko, tunnukset ja ominaisuudet päivitetty
- **08-BestPractices/README.md**: Discord-yhteisön linkki päivitetty
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Discord-kanavan viittaus päivitetty
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Mallin käyttöönottoa koskeva viittaus päivitetty
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: AI-palveluiden taulukko päivitetty
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Resurssiviittaukset päivitetty

#### AI Toolkit / AITK → Microsoft Foundry Toolkit Extension for VS Code
- **README.md**: Opetussuunnitelman pääviittaukset päivitetty
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Moduulin otsikko, yleiskatsaus ja kaikki moduuliotsikot päivitetty
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Otsikko, oppimistavoitteet, asennusohjeet ja resurssit päivitetty
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Otsikko, oppimistavoitteet, MCP-isäntien taulukko ja ristiinviittaukset päivitetty
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Otsikko, tunnukset, edellytykset ja resurssit päivitetty
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Agent Builder -viittaukset ja palautelinkki päivitetty
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Edellytykset ja laajennusviittaukset päivitetty

---

## 11. huhtikuuta 2026

### Uusi oppitunti, dokumentaatiokorjauksia ja riippuvuuspäivityksiä

#### Uutta opetussuunnitelman sisältöä

**Moduuli 05 – Edistyneet aiheet**
- **Oppitunti 5.17: Adversaarinen moniagenttipäättely MCP:n avulla** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Kattava uusi opas moniagenttijärjestelmien adversaarisesta väittelymallista
  - Mermaid-arkkitehtuurikaavio: kaksi agenttia → jaettu MCP-palvelin → väittelylitterointi → tuomari → tuomio
  - Jaettu MCP-työkalupalvelin (`web_search` + `run_python`) toteutettu Pythonilla ja TypeScriptillä
  - Vastakkaiset järjestelmäkehotteet (PUOLESTA / VASTAAN / Tuomari) ja eksplisiittiset työkalujen käyttövaatimukset
  - Väittelyn ohjaus Pythonilla, TypeScriptillä ja C:llä# kierrosten hallintaan ja argumenttien reititykseen
  - MCP:n `ClientSession` kytkentä ohjaimesta todellisiin työkalukutsuihin
  - Käyttötapaustaulukko (hallusinaatioiden tunnistus, uhkamallinnus, API-suunnittelun arviointi, tosiasioiden tarkistus, teknologian valinta)
  - Tietoturvanäkökohdat: eristetty suoritus, työkalukutsujen validointi, nopeusrajoitukset, auditointilokit
  - Rakenteistettu harjoitus, jossa on kolme käytännön skenaariota (koodikatselmointi, arkkitehtuuripäätös, sisällön moderointi)

#### Dokumentaatiokorjaukset

**Moduuli 03 – Aloittaminen**
- **05-stdio-server/README.md**: Korjattiin puutteellinen TypeScript-stdio-palvelinesimerkki – lisättiin puuttuva siirtokerrostan ilmentymä (`new StdioServerTransport()`) ja `server.connect(transport)` kutsu, jotta esimerkki vastaa saman osion Python- ja .NET-esimerkkejä
- **14-sampling/README.md**: Korjattiin kirjoitusvirhe – korjattu `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Opetussuunnitelman päivitykset

**README.md-tiedosto**
- Lisättiin kohta 5.17 (Adversaarinen moniagenttipäättely MCP:n avulla) opetussuunnitelmataulukkoon suoralla linkillä uuteen oppituntiin

**05-AdvancedTopics/README.md**
- Lisättiin oppitunti 5.17 oppituntitaulukkoon

**study_guide.md**
- Lisättiin adversaarisen moniagenttipäättelyn aihe ajatuskarttaan ja Edistyneet aiheet -osion tekstikuvaukseen

#### Koodi- ja tietoturvakorjaukset

**Moduuli 05 – Adversaariset agentit (`mcp-adversarial-agents`)**
- **Tietoturvakorjaus – komentoinjektio**: Korvattiin `execSync` komentotulkin merkkijonointerpolointi käytöllä `execFile` + `promisify` TypeScriptin `run_python` työkalussa, jolloin komentoinjektion hyökkäyspinta poistui (LLM:n hallitsema koodi välitetään nyt argv-elementtinä sellaisenaan ilman komentotulkkia)
- **MCP-työkalusilmukan kytkentä**: Pythonilla toteutettu väittelyn ohjain päivitettiin käyttämään `AsyncAnthropic` asiakasoliota (korvaamaan estävä synkroninen käyttö `Anthropic`), välittämään aktiivisen `ClientSession` suoraan kullekin agentin vuorolle, hakemaan työkalujen määritykset kullakin vuorolla työkalun `session.list_tools()` ja suorittamaan `tool_use` lohkoja työkalun `session.call_tool()` silmukassa, kunnes malli palauttaa lopullisen tekstivastauksen

#### Riippuvuuspäivitykset

- Päivitettiin `hono` versioon 4.12.12 useissa paketeissa (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Päivitettiin `@hono/node-server` versiosta 1.19.11 versioon 1.19.13 TypeScript-paketeissa
- Päivitettiin `cryptography` versiosta 46.0.5 versioon 46.0.7 Python-paketeissa (10-StreamliningAIWorkflows-laboratoriot 3 ja 4)
- Päivitettiin `lodash` versiosta 4.17.23 versioon 4.18.1 10-StreamliningAIWorkflowsin inspectorissa

#### Käännökset

- Synkronoitiin yli 48 kielen käännökset uusimpien lähdemuutosten kanssa (i18n-päivitys)

---

## 5. helmikuuta 2026

### Koko tietovaraston validointi ja navigoinnin parannukset

#### Uutta opetussuunnitelman sisältöä

**Moduuli 03 – Aloittaminen**
- **12-mcp-hosts/README.md**: Kattava uusi opas MCP-isäntien määrittämiseen
  - Claude Desktopin, VS Coden, Cursorin, Clinen ja Windsurfin määritysesimerkit
  - JSON-määritysmallit kaikille tärkeimmille isännille
  - Siirtotyyppien vertailutaulukko (stdio, SSE/HTTP, WebSocket)
  - Yleisten yhteysongelmien vianmääritys
  - Isäntien määrityksen tietoturvan parhaat käytännöt

- **13-mcp-inspector/README.md**: Uusi MCP Inspectorin virheenkorjausopas
  - Asennustavat (npx, globaali npm-asennus, lähdekoodista)
  - Yhdistäminen palvelimiin stdio- ja HTTP-yhteyksien kautta/SSE
  - Työkalujen, resurssien ja kehotteiden työnkulkujen testaaminen
  - VS Code -integraatio MCP Inspectorin kanssa
  - Yleiset virheenkorjaustilanteet ja niiden ratkaisut

**Moduuli 04 – Käytännön toteutus**
- **pagination/README.md**: Uusi sivutuksen toteutusopas
  - Kohdistinpohjaiset sivutusmallit Pythonissa, TypeScriptissä ja Javassa
  - Sivutuksen käsittely asiakaspuolella
  - Kohdistimen suunnittelustrategiat (läpinäkymätön vai rakenteinen)
  - Suosituksia suorituskyvyn optimointiin

**Moduuli 05 – Edistyneet aiheet**
- **mcp-protocol-features/README.md**: Uusi perusteellinen katsaus protokollan ominaisuuksiin
  - Edistymisilmoitusten toteutus
  - Pyyntöjen peruutusmallit
  - Resurssimallit URI-malleineen
  - Palvelimen elinkaaren hallinta
  - Lokituksen tason hallinta
  - Virheenkäsittelymallit JSON-RPC-koodeilla

#### Navigointikorjaukset (Yli 24 tiedostoa päivitetty)

**Moduulien README-tiedostot**
 Linkit vievät nyt sekä ensimmäiseen oppituntiin ETTÄ seuraavaan moduuliin

**02-Security-alitiedostot**
- Kaikissa viidessä täydentävässä tietoturva-asiakirjassa on nyt ”Mitä seuraavaksi” -navigointi:

**09-CaseStudy-tiedostot**
- Kaikissa tapaustutkimustiedostoissa on nyt peräkkäinen navigointi:

**10-StreamliningAI-laboratoriot**
Lisättiin Mitä seuraavaksi -osio moduulin 10 yleiskatsaukseen ja moduuliin 11

#### Koodi- ja sisältökorjaukset

**SDK- ja riippuvuuspäivitykset**
Korjattiin tyhjä openai-versio asettamalla sen arvoksi `^4.95.0`
SDK päivitettiin versiosta `^1.8.0` versioon `>=1.26.0`
mcp-versiorajaukset päivitettiin versioon `>=1.26.0`

**Koodikorjaukset**
Virheellinen malli korjattiin muotoon `gpt-4o-mini` muotoon `gpt-4.1-mini`

**Sisältökorjaukset**
Virheellinen linkki korjattiin `READMEmd` → `README.md`, opetussuunnitelman otsikko korjattiin `Module 1-3` → `Module 0-3`, kirjainkokoherkkä polku korjattiin
Poistettiin vioittunut, kahdentunut tapaustutkimuksen 5 sisältö

**Aloittelijoille suunnatun ohjeistuksen parannukset**
Lisättiin aloittelijoille asianmukainen johdanto, oppimistavoitteet ja edellytykset

#### Opetussuunnitelman päivitykset

**README.md-tiedosto**
- Lisättiin kohdat 3.12 (MCP-isännät), 3.13 (MCP Inspector), 4.1 (Sivutus), 5.16 (Protokollan ominaisuudet) opetussuunnitelmataulukkoon

**Moduulien README-tiedostot**
Oppituntiluetteloon lisättiin oppitunnit 12 ja 13
Lisättiin Käytännön oppaat -osio ja linkki sivutukseen
Lisättiin oppitunti 5.15 (Mukautettu siirtotapa) ja oppitunti 5.16 (Protokollan ominaisuudet)

**study_guide.md**
- Ajatuskarttaan päivitettiin kaikki uudet aiheet: MCP-isäntien määritys, MCP Inspector, sivutusstrategiat ja perusteellinen katsaus protokollan ominaisuuksiin

## 28. tammikuuta 2026

### MCP-määrityksen 2025-11-25 vaatimustenmukaisuuden tarkistus

#### Keskeisten käsitteiden laajennus (01-CoreConcepts/)
- **Uusi asiakasprimitiivi – Roots**: Lisättiin kattava dokumentaatio Roots-asiakasprimitiivistä, jonka avulla palvelimet ymmärtävät tiedostojärjestelmän rajat ja käyttöoikeudet
- **Työkalujen annotaatiot**: Lisättiin dokumentaatio työkalujen toimintaa kuvaavista annotaatioista (`readOnlyHint`, `destructiveHint`) parempien työkalujen suorituspäätösten tueksi
- **Työkalujen kutsuminen Samplingissa**: Sampling-dokumentaatio päivitettiin sisältämään `tools` ja `toolChoice` parametrit malliohjattua työkalujen kutsumista varten Sampling-pyyntöjen aikana
- **URL-tilan tietojen kysyminen**: Lisättiin dokumentaatio URL-pohjaisesta tietojen kysymisestä palvelimen käynnistämiä ulkoisia verkkovuorovaikutuksia varten
- **Tehtävät (Kokeellinen)**: Lisättiin uusi osio, jossa dokumentoidaan kokeellinen Tehtävät-ominaisuus kestävän suorituksen kääreille ja lykättyjen tulosten noutamiselle
- **Kuvakkeiden tuki**: Todettiin, että työkalut, resurssit, resurssipohjat ja kehotteet voivat nyt sisältää kuvakkeita lisämetatietona

#### Dokumentaatiopäivitykset
- **README.md**: Lisättiin viittaus MCP Specification 2025-11-25 -versioon sekä selitys päivämääräpohjaisesta versioinnista
- **study_guide.md**: Päivitettiin opetussuunnitelman kartta sisällyttämään Tehtävät ja työkalujen huomautukset keskeisiin käsitteisiin; päivitettiin asiakirjan aikaleima

#### Määritysten vaatimustenmukaisuuden tarkistus
- **Protokollaversio**: Vahvistettiin, että kaikki dokumentaation viittaukset koskevat nykyistä MCP Specification 2025-11-25 -versiota
- **Arkkitehtuurin yhdenmukaisuus**: Vahvistettiin kaksikerroksinen arkkitehtuuri (Datakerros + siirtokerros) dokumentaation paikkansapitävyys
- **Primitiivien dokumentaatio**: Vahvistettiin palvelimen primitiivien tiedot (Resurssit, kehotteet, työkalut) ja asiakkaan primitiivit (Otantatoiminnot, tietojen pyytäminen, lokikirjaus, juuret)
- **Siirtomekanismit**: Vahvistettiin STDIO- ja Streamable HTTP -siirtojen dokumentaation paikkansapitävyys
- **Tietoturvaohjeistus**: Vahvistettiin yhdenmukaisuus nykyisen MCP Security Best Practices -dokumentaation kanssa

#### Dokumentoidut MCP 2025-11-25 -version keskeiset ominaisuudet
- **OpenID Connect -löytöpalvelu**: Tunnistuspalvelimen löytäminen OIDC:n kautta
- **OAuth-asiakastunnuksen metatietodokumentit**: Suositeltu asiakkaiden rekisteröintimekanismi
- **JSON Schema 2020-12**: MCP-skeemamääritysten oletusdialekti
- **SDK-tasojärjestelmä**: SDK-ominaisuuksien tuen ja ylläpidon vaatimukset virallistettiin
- **Hallintorakenne**: MCP:n hallintoon kuuluvat työryhmät ja intressiryhmät virallistettiin

### Tietoturvadokumentaation merkittävä päivitys (02-Tietoturva/)

#### MCP Security Summit -työpaja (Sherpa) integrointi
- **Uusi käytännön koulutusmateriaali**: Lisättiin kattava integraatio seuraavan kanssa: [MCP Security Summit -työpaja (Sherpa)](https://azure-samples.github.io/sherpa/) kaikkialla tietoturvadokumentaatiossa
- **Retkireitin kattavuus**: Dokumentoitiin täydellinen leiriltä leirille etenevä reitti perusleiriltä huipulle
- **OWASP-yhdenmukaisuus**: Kaikki tietoturvaohjeistus vastaa nyt OWASP MCP Azure Security Guide -oppaan riskejä

#### OWASP MCP Top 10 -integraatio
- **Uusi osio**: Tietoturvan README-päätiedostoon lisättiin OWASP MCP Top 10 -tietoturvariskitaulukko Azure-torjuntakeinoineen
- **Riskiperustainen dokumentaatio**: mcp-security-controls-2025.md päivitettiin OWASP MCP -riskiviittauksilla kunkin tietoturva-alueen osalta
- **Viitearkkitehtuuri**: Linkitettiin OWASP MCP Azure Security Guide -oppaan viitearkkitehtuuriin ja toteutusmalleihin

#### Päivitetyt tietoturvatiedostot
- **README.md**: Lisättiin Sherpa-työpajan yleiskatsaus, retkireittitaulukko, OWASP MCP Top 10 -riskien yhteenveto ja käytännön koulutusosio
- **mcp-security-controls-2025.md**: Päivitettiin otsakkeen päivämääräksi helmikuu 2026, lisättiin OWASP-riskiviittauksia (MCP01–MCP08), korjattiin määrityksen version ristiriita
- **mcp-security-best-practices-2025.md**: Lisättiin Sherpa- ja OWASP-resurssiosio, päivitettiin aikaleima
- **mcp-best-practices.md**: Lisättiin käytännön koulutusosio, jossa on Sherpa- ja OWASP-linkit
- **azure-content-safety-implementation.md**: Lisättiin OWASP MCP06 -viittaus, Sherpa-leirin 3 yhdenmukaisuus sekä lisäresurssiosio

#### Lisätyt resurssilinkit
- [MCP Security Summit -työpaja (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- OWASP MCP -riskien yksittäiset sivut (MCP01–MCP10)

### MCP Specification 2025-11-25 -yhdenmukaisuus koko opetussuunnitelmassa

#### Moduuli 03 – Aloittaminen
- **SDK-dokumentaatio**: Go SDK lisättiin viralliseen SDK-luetteloon; kaikki SDK-viittaukset päivitettiin vastaamaan MCP Specification 2025-11-25 -määritystä
- **Siirtotavan täsmennys**: STDIO- ja HTTP Streaming -siirtotapojen kuvaukset päivitettiin sisältämään nimenomaiset määritysviittaukset

#### Moduuli 04 – Käytännön toteutus
- **SDK-päivitykset**: Go SDK lisättiin; SDK-luettelo päivitettiin sisältämään määrityksen version viittaus
- **Valtuutusmääritys**: MCP:n valtuutusmäärityksen linkki päivitettiin nykyiseen 2025-11-25-versioon

#### Moduuli 05 – Edistyneet aiheet
- **Uudet ominaisuudet**: Lisättiin huomautus MCP Specification 2025-11-25 -määrityksen uusista ominaisuuksista (Tehtävät, työkalujen huomautukset, URL-tilan tietojen pyytäminen, juuret)
- **Tietoturvaresurssit**: Lisäviitteisiin lisättiin linkit OWASP MCP Top 10 -luetteloon ja Sherpa-työpajaan

#### Moduuli 06 – Yhteisön panokset
- **SDK-luettelo**: Lisättiin Swift- ja Rust-SDK:t; määrityksen linkki päivitettiin versioon 2025-11-25
- **Määritysviittaus**: MCP Specification -linkki päivitettiin suoraan määrityksen URL-osoitteeseen

#### Moduuli 07 – Varhaisen käyttöönoton opit
- **Resurssipäivitykset**: Lisäresursseihin lisättiin MCP Specification 2025-11-25 -linkki ja OWASP MCP Top 10

#### Moduuli 08 – Parhaat käytännöt
- **Määrityksen versio**: MCP Specification -viittaus päivitettiin versioon 2025-11-25
- **Tietoturvaresurssit**: Lisäviitteisiin lisättiin OWASP MCP Top 10 ja Sherpa-työpaja

#### Moduuli 10 – Tekoälyn työnkulkujen tehostaminen
- **Tunnisteen päivitys**: MCP-versiotunniste vaihdettiin SDK-versiosta (1.9.3) määrityksen versioon (2025-11-25)
- **Resurssilinkit**: MCP Specification -linkki päivitettiin; lisättiin OWASP MCP Top 10

#### Moduuli 11 – MCP-palvelimen käytännön harjoitukset
- **Määritysviittaus**: MCP Specification -linkki päivitettiin versioon 2025-11-25
- **Tietoturvaresurssit**: Virallisiin resursseihin lisättiin OWASP MCP Top 10

## 18. joulukuuta 2025

### Tietoturvadokumentaation päivitys – MCP Specification 2025-11-25

#### MCP:n tietoturvan parhaat käytännöt (02-Tietoturva/mcp-best-practices.md) – Määrityksen version päivitys
- **Protokollaversion päivitys**: Päivitettiin viittaamaan uusimpaan MCP Specification 2025-11-25 -määritykseen (julkaistu 25. marraskuuta 2025)
  - Kaikki määrityksen versioviittaukset päivitettiin versiosta 2025-06-18 versioon 2025-11-25
  - Asiakirjojen päivämääräviittaukset päivitettiin 18. elokuuta 2025 päivään 18. joulukuuta 2025
  - Vahvistettiin, että kaikki määritysten URL-osoitteet johtavat nykyiseen dokumentaatioon
- **Sisällön tarkistus**: Tietoturvan parhaat käytännöt tarkistettiin kattavasti uusimpien standardien mukaan
  - **Microsoftin tietoturvaratkaisut**: Prompt Shields -ominaisuuden ajantasainen terminologia ja linkit tarkistettiin (aiemmin ”Jailbreak risk detection”), Azure Content Safety, Microsoft Entra ID ja Azure Key Vault
  - **OAuth 2.1 -tietoturva**: Vahvistettiin yhdenmukaisuus uusimpien OAuth-tietoturvan parhaiden käytäntöjen kanssa
  - **OWASP-standardit**: Vahvistettiin, että OWASP Top 10 for LLMs -viittaukset ovat ajan tasalla
  - **Azure-palvelut**: Kaikki Microsoft Azure -dokumentaatiolinkit ja parhaat käytännöt tarkistettiin
- **Standardien yhdenmukaisuus**: Vahvistettiin, että kaikki viitatut tietoturvastandardit ovat ajan tasalla
  - NISTin tekoälyn riskienhallintakehys
  - ISO 27001:2022
  - OAuth 2.1 -tietoturvan parhaat käytännöt
  - Azuren tietoturva- ja vaatimustenmukaisuuskehykset
- **Toteutusresurssit**: Kaikki toteutusoppaiden linkit ja resurssit tarkistettiin
  - Azure API Managementin todennusmallit
  - Microsoft Entra ID -integrointioppaat
  - Azure Key Vault -salaisuuksien hallinta
  - DevSecOps-putket ja valvontaratkaisut

### Dokumentaation laadunvarmistus
- **Määritysten vaatimustenmukaisuus**: Varmistettiin, että kaikki MCP:n pakolliset tietoturvavaatimukset (ON PAKKO/EI SAA) ovat uusimman määrityksen mukaisia
- **Resurssien ajantasaisuus**: Kaikki ulkoiset linkit Microsoftin dokumentaatioon, tietoturvastandardeihin ja toteutusoppaisiin tarkistettiin
- **Parhaiden käytäntöjen kattavuus**: Vahvistettiin todennuksen, valtuutuksen, tekoälykohtaisten uhkien, toimitusketjun tietoturvan ja yritysympäristöjen mallien kattava käsittely

## 6. lokakuuta 2025

### Aloitusosion laajennus – palvelimen edistynyt käyttö ja yksinkertainen todennus

#### Palvelimen edistynyt käyttö (03-Aloittaminen/10-edistynyt)
- **Uusi luku lisätty**: Lisättiin kattava opas MCP-palvelimen edistyneeseen käyttöön, joka käsittelee sekä tavallisia että matalan tason palvelinarkkitehtuureja.
  - **Tavallinen palvelin ja matalan tason palvelin**: Yksityiskohtainen vertailu ja koodiesimerkit Pythonilla ja TypeScriptillä kummastakin lähestymistavasta.
  - **Käsittelijäpohjainen rakenne**: Selitys käsittelijäpohjaisesta työkalujen/resurssien/ja kehotteiden hallinnasta skaalautuvien ja joustavien palvelintoteutusten luomiseksi.
  - **Käytännön mallit**: Todellisen maailman tilanteita, joissa matalan tason palvelinmallit ovat hyödyllisiä edistyneiden ominaisuuksien ja arkkitehtuurin toteuttamisessa.

#### Yksinkertainen todennus (03-Aloittaminen/11-yksinkertainen-todennus)
- **Uusi luku lisätty**: Vaiheittainen opas yksinkertaisen todennuksen toteuttamiseen MCP-palvelimissa.
  - **Todennuksen käsitteet**: Selkeä selitys todennuksen ja valtuutuksen eroista sekä tunnistetietojen käsittelystä.
  - **Perustodennuksen toteutus**: Väliohjelmistopohjaiset todennusmallit Pythonissa (Starlette) ja TypeScriptissä (Express), koodiesimerkkien kera.
  - **Siirtyminen edistyneeseen tietoturvaan**: Ohjeita yksinkertaisella todennuksella aloittamiseen ja siirtymiseen OAuth 2.1:een ja RBAC:hen; mukana viittauksia edistyneen tietoturvan moduuleihin.

Nämä lisäykset tarjoavat käytännönläheistä opastusta vankempien, turvallisempien ja joustavampien MCP-palvelintoteutusten rakentamiseen ja yhdistävät peruskäsitteet edistyneisiin tuotantokäytäntöihin.

## 29. syyskuuta 2025

### MCP-palvelimen tietokantaintegraation harjoitukset – kattava käytännön oppimispolku

#### 11-MCPServerHandsOnLabs – uusi kattava tietokantaintegraation opetuskokonaisuus
- **Kattava 13 harjoituksen oppimispolku**: Lisättiin kattava käytännön opetuskokonaisuus tuotantovalmiiden MCP-palvelimien rakentamiseen PostgreSQL-tietokantaintegraatiolla
  - **Todellisen maailman toteutus**: Zava Retail -analytiikan käyttötapaus, joka esittelee yritystason malleja
  - **Jäsennelty oppimisen eteneminen**:
    - **Harjoitukset 00–03: perusteet** - Johdanto, keskeinen arkkitehtuuri, tietoturva ja usean vuokraajan tuki, ympäristön määritys
    - **Harjoitukset 04–06: MCP-palvelimen rakentaminen** - Tietokannan suunnittelu ja skeema, MCP-palvelimen toteutus, työkalujen kehittäminen  
    - **Harjoitukset 07–09: edistyneet ominaisuudet** - Semanttisen haun integrointi, testaus ja virheenkorjaus, VS Code -integrointi
    - **Harjoitukset 10–12: tuotantokäyttö ja parhaat käytännöt** - Käyttöönoton strategiat, valvonta ja havainnoitavuus, parhaat käytännöt ja optimointi
  - **Yritystason teknologiat**: FastMCP-kehys, PostgreSQL ja pgvector, Azure OpenAI -upotukset, Azure Container Apps, Application Insights
  - **Edistyneet ominaisuudet**: Rivitason suojaus (RLS), semanttinen haku, usean vuokraajan tietojen käyttö, vektoriupotukset, reaaliaikainen valvonta

#### Terminologian yhdenmukaistaminen – moduulien muuttaminen harjoituksiksi
- **Kattava dokumentaatiopäivitys**: Kaikki 11-MCPServerHandsOnLabs-kansion README-tiedostot päivitettiin järjestelmällisesti käyttämään termiä ”harjoitus” termin ”moduuli” sijaan
  - **Osioiden otsikot**: Kaikkien 13 harjoituksen otsikko ”Mitä tämä moduuli käsittelee” muutettiin muotoon ”Mitä tämä harjoitus käsittelee”
  - **Sisällön kuvaukset**: Dokumentaation ilmaus ”Tämä moduuli tarjoaa...” muutettiin kauttaaltaan muotoon ”Tämä harjoitus tarjoaa...”
  - **Oppimistavoitteet**: Ilmaus ”Tämän moduulin päätteeksi...” muutettiin muotoon ”Tämän harjoituksen päätteeksi...” 
  - **Siirtymislinkit**: Kaikki viittausten ja navigoinnin ”Moduuli XX:” -merkinnät muutettiin muotoon ”Harjoitus XX:”
  - **Suoritusten seuranta**: Ilmaus ”Tämän moduulin suorittamisen jälkeen...” muutettiin muotoon ”Tämän harjoituksen suorittamisen jälkeen...”
  - **Teknisten viittausten säilyttäminen**: Python-moduuliviittaukset säilytettiin määritystiedostoissa (esim. `"module": "mcp_server.main"`)

#### Opinto-oppaan parannus (study_guide.md)
- **Visuaalinen opetussuunnitelman kartta**: Lisättiin uusi osio ”11. Tietokantaintegraation harjoitukset”, jossa havainnollistetaan kattavasti harjoitusten rakennetta
- **Tietovaraston rakenne**: Päivitettiin kymmenestä yhteentoista pääosioon ja lisättiin yksityiskohtainen kuvaus osiosta 11-MCPServerHandsOnLabs
- **Oppimispolun ohjeistus**: Parannettiin siirtymisohjeita kattamaan osiot 00–11
- **Teknologioiden kattavuus**: Lisättiin FastMCP:n, PostgreSQL:n ja Azure-palveluiden integraation tiedot
- **Oppimistulokset**: Painotettiin tuotantovalmiiden palvelimien kehittämistä, tietokantaintegraation malleja ja yritystason tietoturvaa

#### Päätason README-rakenteen parannus
- **Harjoituspohjainen terminologia**: Päivitettiin 11-MCPServerHandsOnLabs-kansion päätason README.md käyttämään johdonmukaisesti harjoitusrakennetta
- **Oppimispolun jäsentely**: Selkeä eteneminen perusteista edistyneeseen toteutukseen ja edelleen tuotantokäyttöönottoon
- **Käytännönläheisyys**: Painotus käytännönläheiseen oppimiseen, yritystason malleihin ja teknologioihin

### Dokumentaation laadun ja yhdenmukaisuuden parannukset
- **Käytännön oppimisen painotus**: Käytännönläheistä, harjoituksiin perustuvaa lähestymistapaa vahvistettiin koko dokumentaatiossa
- **Yritystason mallien painotus**: Tuotantovalmiita toteutuksia ja yritystason tietoturvanäkökohtia korostettiin
- **Teknologioiden integrointi**: Modernit Azure-palvelut ja tekoälyn integrointimallit käsiteltiin kattavasti
- **Oppimisen eteneminen**: Selkeä ja jäsennelty polku peruskäsitteistä tuotantokäyttöönottoon

## 26. syyskuuta 2025

### Tapaustutkimusten laajennus – GitHub MCP Registry -integraatio

#### Tapaustutkimukset (09-Tapaustutkimus/) – Ekosysteemin kehittämisen painotus
- **README.md**: Laajennettiin merkittävästi kattavalla GitHub MCP Registry -tapaustutkimuksella
  - **GitHub MCP Registry -tapaustutkimus**: Uusi kattava tapaustutkimus, jossa tarkastellaan GitHubin MCP Registry -rekisterin julkaisua syyskuussa 2025
    - **Ongelma-analyysi**: Yksityiskohtainen tarkastelu MCP-palvelimien hajanaiseen löytämiseen ja käyttöönottoon liittyvistä haasteista
    - **Ratkaisuarkkitehtuuri**: GitHubin keskitetty rekisteriratkaisu, jossa asennus VS Codeen onnistuu yhdellä napsautuksella
    - **Liiketoimintavaikutus**: Kehittäjien perehdyttämisen ja tuottavuuden mitattavat parannukset
    - **Strateginen arvo**: Modulaarisen agenttien käyttöönoton ja työkalujen välisen yhteentoimivuuden painotus
    - **Ekosysteemin kehittäminen**: Asemoitiin agenttipohjaisen integraation perustavanlaatuiseksi alustaksi
  - **Parannettu tapaustutkimusten rakenne**: Kaikki seitsemän tapaustutkimusta päivitettiin käyttämään yhdenmukaista muotoilua ja kattavia kuvauksia
    - Azure AI Travel Agents: usean agentin orkestroinnin painotus
    - Azure DevOps -integrointi: työnkulkujen automatisoinnin painotus
    - Dokumentaation haku reaaliajassa: Python-konsoliasiakkaan toteutus
    - Vuorovaikutteinen opintosuunnitelman luonti: Chainlit-keskusteleva verkkosovellus
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Kattava päätelmä**: Uudistettu päätelmäosio, jossa esitellään seitsemän tapaustutkimusta, jotka kattavat MCP-toteutuksen eri osa-alueita
    - Yritysintegratio, moniagenttiorches­trointi, kehittäjien tuottavuus
    - Ekosysteemin kehittäminen, koulutussovellusten luokittelu
    - Syvennettyjä näkemyksiä arkkitehtuurimalleista, toteutusstrategioista ja parhaista käytännöistä
    - Painotus MCP:hen kypsänä, tuotantovalmiina protokollana

#### Opinto-oppaan päivitykset (study_guide.md)
- **Visuaalinen opetussuunnitelmakartta**: Päivitetty miellekartta, johon on lisätty GitHub MCP Registry tapaustutkimusten osioon
- **Tapaustutkimusten kuvaus**: Yleiset kuvaukset on laajennettu seitsemän kattavan tapaustutkimuksen yksityiskohtaisiksi erittelyiksi
- **Tietovaraston rakenne**: Osio 10 on päivitetty vastaamaan tapaustutkimusten kattavaa kokonaisuutta ja sisältämään yksityiskohtaisia toteutustietoja
- **Muutoslokin integrointi**: Lisätty 26. syyskuuta 2025 päivätty merkintä GitHub MCP Registryn lisäämisestä ja tapaustutkimusten parannuksista
- **Päivämäärien päivitykset**: Alatunnisteen aikaleima päivitetty vastaamaan viimeisintä versiota (26. syyskuuta 2025)

### Dokumentaation laadun parannukset
- **Johdonmukaisuuden parantaminen**: Tapaustutkimusten muotoilu ja rakenne yhdenmukaistettu kaikissa seitsemässä esimerkissä
- **Kattava sisältö**: Tapaustutkimukset kattavat nyt yritysratkaisut, kehittäjien tuottavuuden ja ekosysteemin kehittämisen
- **Strateginen asemointi**: Painotusta MCP:hen agenttisten järjestelmien käyttöönoton perustana on lisätty
- **Resurssien integrointi**: Lisäresursseihin on lisätty linkki GitHub MCP Registryyn

## 15. syyskuuta 2025

### Edistyneiden aiheiden laajennus – mukautetut siirtotavat ja kontekstisuunnittelu

#### MCP:n mukautetut siirtotavat (05-AdvancedTopics/mcp-transport/) - uusi edistyneen toteutuksen opas
- **README.md**: Kattava toteutusopas mukautettuihin MCP-siirtomekanismeihin
  - **Azure Event Grid -siirtotapa**: Kattava palvelimeton, tapahtumaohjattu siirtotavan toteutus
    - C#, TypeScript- ja Python-esimerkit Azure Functions -integraatiolla
    - Tapahtumaohjatun arkkitehtuurin mallit skaalautuviin MCP-ratkaisuihin
    - Webhook-vastaanottimet ja push-pohjainen viestien käsittely
  - **Azure Event Hubs -siirtotapa**: Suuren läpäisykyvyn suoratoistosiirtotavan toteutus
    - Reaaliaikaisen suoratoiston ominaisuudet pienen viiveen tilanteisiin
    - Osiointistrategiat ja tarkistuspisteiden hallinta
    - Viestien eräkäsittely ja suorituskyvyn optimointi
  - **Yritystason integrointimallit**: Tuotantovalmiit arkkitehtuuriesimerkit
    - Hajautettu MCP-käsittely useissa Azure Functions -funktioissa
    - Useita siirtotapatyyppejä yhdistelevät hybridiarkkitehtuurit
    - Viestien pysyvyys, luotettavuus ja virheenkäsittelystrategiat
  - **Tietoturva ja valvonta**: Azure Key Vault -integrointi ja havainnointimallit
    - Hallittuun identiteettiin perustuva todennus ja vähimpien oikeuksien käyttö
    - Application Insights -telemetria ja suorituskyvyn valvonta
    - Katkaisijat ja vikasietoisuusmallit
  - **Testauskehykset**: Kattavat mukautettujen siirtotapojen testausstrategiat
    - Yksikkötestaus testituplilla ja simulointikehyksillä
    - Integraatiotestaus Azure Test Containers -säilöillä
    - Suorituskyky- ja kuormitustestauksen huomioitavat asiat

#### Kontekstisuunnittelu (05-AdvancedTopics/mcp-contextengineering/) - kehittyvä tekoälyn ala
- **README.md**: Kattava katsaus kontekstisuunnitteluun kehittyvänä alana
  - **Keskeiset periaatteet**: Kontekstin täydellinen jakaminen, toiminnan päätöksenteon tuntemus ja konteksti-ikkunan hallinta
  - **MCP-protokollan yhdenmukaisuus**: Miten MCP:n suunnittelu vastaa kontekstisuunnittelun haasteisiin
    - Konteksti-ikkunan rajoitukset ja asteittaisen lataamisen strategiat
    - Relevanssin määrittäminen ja dynaaminen kontekstin noutaminen
    - Monimuotoisen kontekstin käsittely ja tietoturvaan liittyvät näkökohdat
  - **Toteutustavat**: Yksisäikeiset ja moniagenttiarkkitehtuurit
    - Kontekstin lohkomis- ja priorisointitekniikat
    - Kontekstin asteittainen lataaminen ja pakkausstrategiat
    - Kerrostetut kontekstimenetelmät ja noudon optimointi
  - **Mittauskehys**: Kehittymässä olevat mittarit kontekstin tehokkuuden arviointiin
    - Syötteen tehokkuus, suorituskyky, laatu ja käyttökokemus
    - Kokeelliset menetelmät kontekstin optimointiin
    - Virheanalyysi- ja parannusmenetelmät

#### Opetussuunnitelman navigoinnin päivitykset (README.md)
- **Parannettu moduulirakenne**: Opetussuunnitelman taulukko päivitetty sisältämään uudet edistyneet aiheet
  - Lisätty kontekstisuunnittelu (5.14) ja mukautettu siirtotapa (5.15) -merkinnät
  - Yhtenäinen muotoilu ja navigointilinkit kaikissa moduuleissa
  - Kuvaukset päivitetty vastaamaan nykyistä sisältöä

### Hakemistorakenteen parannukset
- **Nimien yhdenmukaistaminen**: Nimi "mcp transport" muutettu muotoon "mcp-transport" muiden edistyneiden aiheiden kansioiden mukaiseksi
- **Sisällön järjestäminen**: Kaikissa 05-AdvancedTopics-kansioissa noudatetaan nyt yhtenäistä nimeämiskäytäntöä (mcp-[topic])

### Dokumentaation laadun parannukset
- **MCP-määrityksen mukaisuus**: Kaikessa uudessa sisällössä viitataan nykyiseen MCP Specification 2025-06-18 -määritykseen
- **Monikieliset esimerkit**: Kattavat koodiesimerkit kielillä C#, TypeScript ja Python
- **Yrityskäyttöön keskittyminen**: Tuotantovalmiit mallit ja Azure-pilvi-integraatio kauttaaltaan
- **Visuaalinen dokumentaatio**: Mermaid-kaaviot arkkitehtuurin ja työnkulkujen havainnollistamiseen

## 18. elokuuta 2025

### Dokumentaation kattava päivitys – MCP 2025-06-18 -standardit

#### MCP:n tietoturvan parhaat käytännöt (02-Security/) - täydellinen uudistus
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Täydellinen uudelleenkirjoitus MCP Specification 2025-06-18 -määrityksen mukaiseksi
  - **Pakolliset vaatimukset**: Lisätty virallisen määrityksen nimenomaiset MUST- ja/MUST NOT -vaatimukset selkein visuaalisin merkinnöin
  - **12 keskeistä tietoturvakäytäntöä**: Järjestetty uudelleen 15 kohdan luettelosta kattaviksi tietoturva-alueiksi
    - Tunnusten tietoturva ja todennus ulkoisen identiteetintarjoajan integroinnilla
    - Istunnonhallinta ja siirtotavan tietoturva salausvaatimuksineen
    - Tekoälykohtaisten uhkien torjunta Microsoft Prompt Shields -integraatiolla
    - Käyttöoikeuksien hallinta ja oikeudet vähimpien oikeuksien periaatteen mukaisesti
    - Sisällön turvallisuus ja valvonta Azure Content Safety -integraatiolla
    - Toimitusketjun tietoturva kattavalla komponenttien varmennuksella
    - OAuth-tietoturva ja hämmentyneen edustajan ongelman ehkäisy PKCE-toteutuksella
    - Poikkeamien hallinta ja palautuminen automatisoiduin valmiuksin
    - Vaatimustenmukaisuus ja hallinto sääntelyyn mukautettuna
    - Edistyneet tietoturvakontrollit nollaluottamusarkkitehtuurilla
    - Microsoftin tietoturvaekosysteemin integrointi kattavilla ratkaisuilla
    - Tietoturvan jatkuva kehittäminen mukautuvilla käytännöillä
  - **Microsoftin tietoturvaratkaisut**: Parannetut integrointiohjeet Prompt Shieldsille, Azure Content Safetylle, Entra ID:lle ja GitHub Advanced Securitylle
  - **Toteutusresurssit**: Kattavat resurssilinkit luokiteltu viralliseen MCP-dokumentaatioon, Microsoftin tietoturvaratkaisuihin, tietoturvastandardeihin ja toteutusoppaisiin

#### Edistyneet tietoturvakontrollit (02-Security/) - yritystason toteutus
- **MCP-SECURITY-CONTROLS-2025.md**: Kokonaisuudistus yritystason tietoturvakehyksellä
  - **9 kattavaa tietoturva-aluetta**: Laajennettu perustason kontrolleista yksityiskohtaiseksi yritystason kehykseksi
    - Edistynyt todennus ja valtuutus Microsoft Entra ID -integraatiolla
    - Tunnusten tietoturva ja läpiviennin estävät kontrollit kattavalla validoinnilla
    - Istunnon tietoturvakontrollit kaappauksen ehkäisemiseksi
    - Tekoälykohtaiset tietoturvakontrollit kehoteruiskutuksen ja työkalujen myrkyttämisen estämiseksi
    - Hämmentyneen edustajan hyökkäysten ehkäisy OAuth-välityspalvelimen tietoturvalla
    - Työkalujen suorituksen tietoturva eristysympäristöillä ja eristyksellä
    - Toimitusketjun tietoturvakontrollit riippuvuuksien varmentamisella
    - Valvonta- ja tunnistuskontrollit SIEM-integraatiolla
    - Poikkeamien hallinta ja palautuminen automatisoiduin valmiuksin
  - **Toteutusesimerkit**: Lisätty yksityiskohtaisia YAML-määrityslohkoja ja koodiesimerkkejä
  - **Microsoft-ratkaisujen integrointi**: Kattava Azure-tietoturvapalveluiden, GitHub Advanced Securityn ja yritystason identiteetinhallinnan käsittely

#### Edistyneiden aiheiden tietoturva (05-AdvancedTopics/mcp-security/) - tuotantovalmis toteutus
- **README.md**: Täydellinen uudelleenkirjoitus yritystason tietoturvan toteutusta varten
  - **Nykyisen määrityksen mukaisuus**: Päivitetty MCP Specification 2025-06-18 -määritykseen ja sen pakollisiin tietoturvavaatimuksiin
  - **Parannettu todennus**: Microsoft Entra ID -integraatio kattavine .NET- ja Java Spring Security -esimerkkeineen
  - **Tekoälyn tietoturvan integrointi**: Microsoft Prompt Shieldsin ja Azure Content Safetyn toteutus yksityiskohtaisine Python-esimerkkeineen
  - **Edistynyt uhkien torjunta**: Kattavat toteutusesimerkit aiheista
    - Hämmentyneen edustajan hyökkäysten ehkäisy PKCE:llä ja käyttäjän suostumuksen validoinnilla
    - Tunnusten läpiviennin estäminen yleisön validoinnilla ja turvallisella tunnusten hallinnalla
    - Istunnon kaappauksen ehkäisy salauksellisella sidonnalla ja käyttäytymisanalyysillä
  - **Yritystason tietoturvan integrointi**: Azure Application Insights -valvonta, uhkien tunnistusputket ja toimitusketjun tietoturva
  - **Toteutuksen tarkistuslista**: Pakollisten ja suositeltujen tietoturvakontrollien selkeä erottelu sekä Microsoftin tietoturvaekosysteemin hyödyt

### Dokumentaation laatu ja standardien mukaisuus
- **Määritysviitteet**: Kaikki viitteet päivitetty nykyiseen MCP Specification 2025-06-18 -määritykseen
- **Microsoftin tietoturvaekosysteemi**: Tietoturvadokumentaation integrointiohjeita parannettu kauttaaltaan
- **Käytännön toteutus**: Lisätty yksityiskohtaisia .NET-, Java- ja Python-koodiesimerkkejä yritystason malleineen
- **Resurssien järjestäminen**: Virallisen dokumentaation, tietoturvastandardien ja toteutusoppaiden kattava luokittelu
- **Visuaaliset merkinnät**: Pakollisten vaatimusten ja suositeltujen käytäntöjen selkeä merkitseminen


#### Keskeiset käsitteet (01-CoreConcepts/) - täydellinen uudistus
- **Protokollaversion päivitys**: Päivitetty viittaamaan nykyiseen MCP Specification 2025-06-18 -määritykseen, jossa versio ilmaistaan päivämääränä (YYYY-MM-DD-muoto)
- **Arkkitehtuurin tarkennus**: Isäntien, asiakkaiden ja palvelinten kuvauksia parannettu vastaamaan nykyisiä MCP-arkkitehtuurimalleja
  - Isännät määritelty nyt selkeästi tekoälysovelluksiksi, jotka koordinoivat useita MCP-asiakasyhteyksiä
  - Asiakkaat kuvattu protokollaliittimiksi, jotka ylläpitävät yksi-yhteen-suhteita palvelimiin
  - Palvelinten kuvauksia laajennettu paikallisen ja etäkäyttöönoton skenaarioihin
- **Perusominaisuuksien uudelleenjärjestely**: Palvelinten ja asiakkaiden perusominaisuuksien täydellinen uudistus
  - Palvelimen perusominaisuudet: resurssit (tietolähteet), kehotteet (mallit), työkalut (suoritettavat funktiot) yksityiskohtaisine selityksineen ja esimerkkeineen
  - Asiakkaan perusominaisuudet: näytteistys (LLM-täydennykset), tiedon pyytäminen käyttäjältä (käyttäjän syöte), lokitus (virheenkorjaus/valvonta)
  - Päivitetty nykyisten etsintä-, (`*/list`)noudon (`*/get`)ja suorituksen (`*/call`) mallien mukaiseksi
- **Protokolla-arkkitehtuuri**: Esitelty kaksikerroksinen arkkitehtuurimalli
  - Datakerros: JSON-RPC 2.0 -perusta elinkaarenhallinnalla ja perusominaisuuksilla
  - Siirtokerros: STDIO (paikallinen) ja Streamable HTTP SSE:llä (etäkäyttöön) siirtomekanismit
- **Tietoturvakehys**: Kattavat tietoturvaperiaatteet, mukaan lukien käyttäjän nimenomainen suostumus, tietosuojan varmistaminen, työkalujen suorituksen turvallisuus ja siirtokerroksen tietoturva
- **Viestintämallit**: Protokollaviestit päivitetty kuvaamaan alustuksen, etsinnän, suorituksen ja ilmoitusten työnkulkuja
- **Koodiesimerkit**: Päivitetyt monikieliset esimerkit (.NET, Java, Python ja JavaScript) vastaamaan nykyisiä MCP SDK -malleja

#### Tietoturva (02-Security/) - kattava tietoturvan uudistus  
- **Standardien mukaisuus**: Täysi yhdenmukaisuus MCP Specification 2025-06-18 -määrityksen tietoturvavaatimusten kanssa
- **Todennuksen kehitys**: Dokumentoitu kehitys mukautetuista OAuth-palvelimista ulkoisen identiteetintarjoajan delegointiin (Microsoft Entra ID)
- **Tekoälykohtaisten uhkien analyysi**: Nykyaikaisten tekoälyhyökkäysvektorien käsittelyä laajennettu
  - Yksityiskohtaisia kehoteruiskutushyökkäysten tilanteita ja tosielämän esimerkkejä
  - Työkalujen myrkyttämismekanismit ja "rug pull" -hyökkäysmallit
  - Konteksti-ikkunan myrkyttämis- ja mallin sekoittamishyökkäykset
- **Microsoftin tekoälyn tietoturvaratkaisut**: Microsoftin tietoturvaekosysteemin kattava käsittely
  - AI Prompt Shields edistyneillä tunnistus-, korostus- ja erotintekniikoilla
  - Azure Content Safety -integrointimallit
  - GitHub Advanced Security toimitusketjun suojaamiseen
- **Edistynyt uhkien torjunta**: Yksityiskohtaiset tietoturvakontrollit seuraaville:
  - Istunnon kaappaus MCP-kohtaisine hyökkäystilanteineen ja salauksellisine istuntotunnusvaatimuksineen
  - Hämmentyneen edustajan ongelmat MCP-välityspalvelinskenaarioissa ja nimenomaiset suostumusvaatimukset
  - Tunnusten läpivientiin liittyvät haavoittuvuudet ja pakolliset validointikontrollit
- **Toimitusketjun tietoturva**: Tekoälyn toimitusketjun käsittelyä laajennettu kattamaan perusmallit, upotuspalvelut, kontekstintarjoajat ja kolmansien osapuolten API:t
- **Tietoturvan perusteet**: Integrointia yritystason tietoturvamalleihin, kuten nollaluottamusarkkitehtuuriin ja Microsoftin tietoturvaekosysteemiin, parannettu
- **Resurssien järjestäminen**: Kattavat resurssilinkit luokiteltu tyypin mukaan (Viralliset dokumentit, standardit, tutkimus, Microsoft-ratkaisut ja toteutusoppaat)

### Dokumentaation laadun parannukset
- **Jäsennellyt oppimistavoitteet**: Oppimistavoitteita parannettu täsmällisillä ja toteuttamiskelpoisilla tuloksilla 
- **Ristiviittaukset**: Lisätty linkkejä toisiinsa liittyvien tietoturva- ja keskeisten käsitteiden aiheiden välille
- **Ajantasaiset tiedot**: Kaikki päivämääräviittaukset ja määritysten linkit päivitetty vastaamaan nykyisiä standardeja
- **Toteutusohjeet**: Molempiin osioihin lisätty täsmällisiä ja toteuttamiskelpoisia toteutusohjeita

## 16. heinäkuuta 2025

### README-tiedoston ja navigoinnin parannukset
- README.md-tiedoston opetussuunnitelman navigointi suunniteltiin kokonaan uudelleen
- Korvattiin `<details>` tunnisteet saavutettavammalla taulukkopohjaisella muodolla
- Luotiin vaihtoehtoisia asetteluvaihtoehtoja uuteen "alternative_layouts"-kansioon
- Lisätty korttipohjaisia, välilehtityylisiä ja haitarityylisiä navigointiesimerkkejä
- Tietovaraston rakenneosio päivitetty sisältämään kaikki uusimmat tiedostot
- "Tämän opetussuunnitelman käyttäminen" -osiota parannettu selkeillä suosituksilla
- MCP-määrityksen linkit päivitetty osoittamaan oikeisiin URL-osoitteisiin
- Lisätty kontekstisuunnittelun osio (5.14) opetussuunnitelman rakenteeseen

### Opinto-oppaan päivitykset
- Opinto-opas uudistettu vastaamaan tietovaraston nykyistä rakennetta
- Lisätty uudet osiot MCP-asiakkaista ja -työkaluista sekä suosituista MCP-palvelimista
- Visuaalinen opetussuunnitelmakartta päivitetty vastaamaan kaikkia aiheita
- Edistyneiden aiheiden kuvauksia laajennettu kattamaan kaikki erikoisalueet
- Tapaustutkimukset-osio päivitetty vastaamaan todellisia esimerkkejä
- Lisätty tämä kattava muutosloki

### Yhteisön osallistuminen (06-CommunityContributions/)
- Lisätty yksityiskohtaisia tietoja kuvien luontiin tarkoitetuista MCP-palvelimista
- Lisätty kattava osio Clauden käytöstä VSCode-ympäristössä
- Lisätty Cline-päätetyöaseman määritys- ja käyttöohjeet
- MCP-asiakkaiden osiota päivitetty sisältämään kaikki suositut asiakasvaihtoehdot
- Osallistumisesimerkkejä parannettu täsmällisemmillä koodiesimerkeillä

### Edistyneet aiheet (05-AdvancedTopics/)
- Kaikki erikoisaiheiden kansiot järjestetty yhtenäisellä nimeämiskäytännöllä
- Lisätty kontekstisuunnitteluun liittyvää aineistoa ja esimerkkejä
- Lisätty Foundry-agenttien integrointia käsittelevä dokumentaatio
- Parannettu Entra ID -tietoturvaintegraatiota käsittelevää dokumentaatiota

## 11. kesäkuuta 2025

### Alkuperäinen luonti
- Julkaistiin MCP for Beginners -opetussuunnitelman ensimmäinen versio
- Luotiin perusrakenne kaikille 10 pääosiolle
- Toteutettiin visuaalinen opetussuunnitelmakartta navigointia varten
- Lisättiin alustavia esimerkkiprojekteja useilla ohjelmointikielillä

### Aloittaminen (03-GettingStarted/)
- Luotiin ensimmäiset esimerkit palvelimen toteutuksesta
- Lisättiin ohjeita asiakasohjelmien kehittämiseen
- Sisällytettiin ohjeet LLM-asiakasohjelmien integrointiin
- Lisättiin VS Code -integraation dokumentaatio
- Toteutettiin palvelimen lähettämien tapahtumien (SSE) palvelinesimerkkejä

### Keskeiset käsitteet (01-CoreConcepts/)
- Lisättiin yksityiskohtainen selitys asiakas-palvelinarkkitehtuurista
- Luotiin dokumentaatio protokollan keskeisistä osista
- Dokumentoitiin MCP:n viestintämallit

## 23. toukokuuta 2025

### Tietovaraston rakenne
- Tietovarasto alustettiin peruskansiorakenteella
- Luotiin README-tiedostot jokaiselle pääosiolle
- Määritettiin käännösinfrastruktuuri
- Lisättiin kuvatiedostoja ja kaavioita

### Dokumentaatio
- Luotiin alustava README.md, joka sisältää opetussuunnitelman yleiskatsauksen
- Lisättiin CODE_OF_CONDUCT.md ja SECURITY.md
- Luotiin SUPPORT.md, jossa annetaan ohjeita avun pyytämiseen
- Luotiin alustava opinto-oppaan rakenne

## 15. huhtikuuta 2025

### Suunnittelu ja viitekehys
- MCP for Beginners -opetussuunnitelman alustava suunnittelu
- Määriteltiin oppimistavoitteet ja kohdeyleisö
- Jäsenneltiin opetussuunnitelman 10-osion rakenne
- Kehitettiin esimerkkien ja tapaustutkimusten käsitteellinen viitekehys
- Luotiin keskeisistä käsitteistä alustavat prototyyppiesimerkit

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->