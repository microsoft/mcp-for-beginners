# MCP käytännössä: tosielämän tapaustutkimuksia

[![MCP käytännössä: tosielämän tapaustutkimuksia](../../../translated_images/fi/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Katso tämän oppitunnin video napsauttamalla yllä olevaa kuvaa)_

Mallin kontekstiprotokolla (MCP) muuttaa tapaa, jolla tekoälysovellukset ovat vuorovaikutuksessa tietojen, työkalujen ja palveluiden kanssa. Tässä osiossa esitellään tosielämän tapaustutkimuksia, jotka havainnollistavat MCP:n käytännön sovelluksia erilaisissa yritysympäristöissä.

## Yleiskatsaus

Tässä osiossa esitellään konkreettisia esimerkkejä MCP-toteutuksista ja tuodaan esiin, miten organisaatiot hyödyntävät tätä protokollaa monimutkaisten liiketoimintaongelmien ratkaisemiseen. Näitä tapaustutkimuksia tarkastelemalla saat käsityksen MCP:n monipuolisuudesta, skaalautuvuudesta ja käytännön hyödyistä tosielämän tilanteissa.

Tämä oppitunti perustuu määrityksen versioon [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Ulkoiset palvelimet saattavat tukea eri versiota. Tarkista niiden yhteensopivuus
ennen yhteyden muodostamista. Paikallinen dokumentaatioesimerkki tukee kohdeversiota.

## Näin etenet tapaustutkimuksissa

Suoritettuasi [moduulin 8](../08-BestPractices/README.md), aloita
[dokumentaatiota käsittelevästä tapaustutkimuksesta](./docs-mcp/README.md): sen offline-harjoitus vaatii Pythonin
mutta ei pilvitiliä. Valitse sitten itseäsi kiinnostava tapaustutkimus. Muut tapaustutkimukset
ovat pääasiassa suunnittelututkimuksia; niiden valinnaiset käytännön työnkulut vaativat
ulkoisia palveluita ja saattavat aiheuttaa kustannuksia.

| Tapaus | Harjoiteltavat asiat | Taso ja kesto |
|---|---|---|
| [Dokumentaation haku](./docs-mcp/README.md) | Suorita paikallinen asiakas ja vertaa offline-tuloksia reaaliaikaiseen dokumentaatioon. | Keskitaso, 45–90 minuuttia |
| [Matkatoimistot](./travelagentsample.md) | Jäljitä pyyntöä sovelluksessa ja MCP-työkaluissa. | Keskitaso, 20–40 minuuttia |
| [Azure DevOps ja YouTube](./UpdateADOItemsFromYT.md) | Suunnittele hyväksytty päivitys, jonka versio on tarkistettu. | Keskitaso, 20–40 minuuttia |
| [API Management](./apimsample.md) | Julkaise REST-toiminto työkaluna ja pohdi käyttöoikeuksien hallintaa. | Keskitaso, 20–40 minuuttia |
| [Julkaiseminen sosiaaliseen mediaan](./publora-social-publishing.md) | Suunnittele suojatoimet työkalulle, joka muuttaa ulkoisia tietoja. | Keskitaso, 20–40 minuuttia |
| [GitHubin MCP-hakemisto](#7-github-mcp-registry--accelerating-agentic-integration) | Arvioi integraatio ennen kuin luotat siihen. | Keskitaso, 20–40 minuuttia |

Arvioihin eivät sisälly asennus, lataukset, tilin määritys eivätkä pilviympäristön
käyttöönotto. Hakemisto on navigointia varten, eikä se ole ylimääräinen ajastettu oppitunti.
Suorita ennen aloittamista moduulin 3 palvelin- ja asiakasharjoitukset
[moduuli 3](../03-GettingStarted/README.md) ja kertaa
[tietoturva](../02-Security/README.md). MCP:n *isäntäsovellus* on sovellus, joka
käyttää MCP-asiakasta viestiäkseen palvelimen kanssa; *työkalu* on toiminto, jonka
palvelin tarjoaa. Katso kertausta varten [keskeiset käsitteet](../01-CoreConcepts/README.md) .

## Keskeiset oppimistavoitteet

Tutustumalla näihin tapaustutkimuksiin:

- ymmärrät, miten MCP:tä voidaan soveltaa tiettyjen liiketoimintaongelmien ratkaisemiseen
- opit erilaisista integrointimalleista ja arkkitehtonisista lähestymistavoista
- tunnistat parhaat käytännöt MCP:n toteuttamiseen yritysympäristöissä
- saat käsityksen tosielämän toteutuksissa kohdatuista haasteista ja niiden ratkaisuista
- tunnistat mahdollisuuksia soveltaa vastaavia malleja omissa projekteissasi

## Esitellyt tapaustutkimukset

### 1. [Azure AI -matka-agentit – viitetoteutus](./travelagentsample.md)

Jäljitä matkailupyynnön kulkua sovelluksen orkestroijan ja itsenäisesti
ylläpidettyjen MCP-työkalujen kautta. Orkestroija koordinoi agentteja; MCP tarjoaa
asiakas-palvelin-rajapinnan työkaluille.

### 2. [Azure DevOps -kohteiden päivittäminen YouTube-tietojen perusteella](./UpdateADOItemsFromYT.md)

Suunnittele Azure DevOps -työkohteen hyväksytty päivitys YouTube-katselukertojen
määrän perusteella. Tarkista lähde, määrä, aikaleima ja kohteen versio ennen kirjoitusta.

### 3. [Reaaliaikainen dokumentaation haku MCP:llä](./docs-mcp/README.md)

Suorita Python-asiakas paikallista, valikoitua dokumentaatiopalvelinta vasten. Halutessasi
vertaa tulosta reaaliaikaiseen Microsoft Learn -hakuun käyttämällä nimenomaista vanhan
version yhteensopivuutta.

### 4. [Interaktiivinen opintosuunnitelman luonti MCP:llä](./docs-mcp/README.md)

Kirjoita saman dokumentaatiota käsittelevän tapaustutkimuksen yhteydessä aihe ja kesto, niin saat hakutulosten pohjalta viikoittaiset
osiot. Tuloste ei ole LLM:n luoma vastaus eikä
vahvistettu sertifiointiohjelma.

### 5. [Dokumentaatio suoraan VS Coden editorissa MCP-palvelimella](./docs-mcp/README.md)

Samaan dokumentaatiotapaustutkimukseen sisältyy valinnainen VS Code -opastus. Määritä
etäpalvelin, pyydä vain luku -haku ja tarkista lähteet.

### 6. [APIM MCP -palvelimen luonti](./apimsample.md)

Valitse työkaluna julkaistava API-toiminto ja pohdi käyttöoikeuksien hallintaa.
Valinnaisessa opastuksessa käytetään Azure API Managementia (APIM), josta voi aiheutua kustannuksia.

### 7. [GitHub MCP Registry – agenttipohjaisen integroinnin nopeuttaminen](https://github.com/mcp)

GitHubin MCP-hakemisto auttaa löytämään palvelinintegraatioita.

#### Yleiskatsaus
Palvelimet yhdistävät sovelluksia ulkoisiin työkaluihin ja tietoihin. Hakemisto voi auttaa
löytämään vaihtoehtoja, mutta se ei takaa niiden turvallisuutta tai yhteensopivuutta.

#### Ongelman kuvaus
Palvelimet vaihtelevat julkaisijan, käyttöoikeuksien, laadun ja tuetun protokollaversion suhteen.
Tuntematon integraatio on tarkistettava ennen yhteyden muodostamista.

#### Ratkaisuarkkitehtuuri
Tutki hakemistomerkintää sekä julkaisijan lähdekoodia ja määritysohjeita. Tarkista
pyydetyt käyttöoikeudet ja yhteensopivuus asiakkaasi kanssa ennen yhteyden muodostamista.

#### Mahdolliset hyödyt
Hakemistomerkinnät voivat helpottaa määritystietojen löytämistä. Ne ovat arvioinnin
lähtökohtia, eivät suosituksia.

#### Strateginen arvo
Kirjaa tarkistamasi versio ja käyttöoikeudet, jotta toinen henkilö voi
toistaa arvioinnin.

#### Kokeile: arvioi hakemistomerkintä

Avaa [GitHubin MCP-hakemisto](https://github.com/mcp), valitse yksi hakemistomerkintä
ja kirjaa sen julkaisija, lähdekoodivarasto, pyydetyt käyttöoikeudet ja
dokumentoidun protokollan versio. Älä asenna sitä tässä harjoituksessa. Jos jokin
näistä tiedoista puuttuu, merkitse se tuntemattomaksi ja tutustu julkaisijan
dokumentaatioon ennen yhteyden muodostamista. Hakemistomerkintä auttaa löytämisessä, mutta se ei
todista, että palvelin on turvallinen tai tukee tiettyä protokollaversiota.

### 8. [Julkaiseminen sosiaalisissa verkostoissa agentin avulla](./publora-social-publishing.md)

Tässä tapaustutkimuksessa tarkastellaan **kirjoittamiseen kykenevää etä-MCP-palvelinta** – palvelinta, jonka työkalut
voivat suorittaa ulkoisia toimintoja – sosiaaliseen mediaan julkaisemisen kautta. Siinä
käsitellään luonnosta, ihmisen hyväksyntää ja ajastamista ilman oikeaa julkaisua.

Pohdi valtuutusta, ihmisen hyväksyntää, turvallisia uudelleenyrityksiä ja eristettyä testausta.
Työkalujen annotaatiot ovat vihjeitä, eivät käyttöoikeuksien valvontaa.

## Yhteenveto

Nämä tapaukset havainnollistavat MCP:n eri käyttötapoja: dokumentaation lukemista,
olemassa olevien API-rajapintojen yhdistämistä ja sellaisten töiden koordinointia, jotka voivat muuttaa ulkoisia tietoja. Käytä
malleja lähtökohtina, älä tuotantovalmiuden takeina.
Varmista valittu protokollaversio, SDK, palveluntarjoajan toiminta ja valtuutus
ympäristössä, jossa aiot suorittaa kunkin integraation.

## Lisäresurssit

- [Azure AI Travel Agents -GitHub-arkisto](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Azure DevOps MCP -työkalu](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP -työkalu](https://github.com/microsoft/playwright-mcp)
- [Microsoft Docs MCP -palvelin](https://github.com/MicrosoftDocs/mcp)
- [GitHub MCP Registry – agenttipohjaisen integroinnin nopeuttaminen](https://github.com/mcp)
- [MCP-yhteisön esimerkkejä](https://github.com/microsoft/mcp)

## Testaa ymmärryksesi

Valitse yksi tapaustutkimus ja selitä, mikä sovellus koordinoi työn, mikä
toiminto on MCP-työkalu ja mitä käyttöoikeuksia työkalu tarvitsee. Esimerkiksi
dokumentaatiotapauksessa Python-asiakas kutsuu vain luku -hakutyökalua;
palvelin ei koordinoi opintosuunnitelmaa.

## Seuraavaksi

- Edellinen: [Moduuli 8: Parhaat käytännöt](../08-BestPractices/README.md)
- Aloita: [Dokumentaation haku](./docs-mcp/README.md)
- Tapaustutkimusten jälkeen: [Moduuli 5: Edistyneet aiheet](../05-AdvancedTopics/README.md)
- Valinnainen myöhempi harjoitus: [Moduuli 10: Tekoälyn työnkulut](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->