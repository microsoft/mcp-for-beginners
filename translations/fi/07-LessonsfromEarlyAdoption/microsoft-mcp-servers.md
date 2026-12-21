# Microsoft MCP -palvelimet: ominaisuudet ja turvalliset kokeilut

Tämän oppaan avulla voit valita dokumentoidun integraation ja suunnitella turvallisen ensimmäisen
kokeilun. Opas ei ole tuotantokäytön sertifiointi, suorituksiin perustuva yhteensopivuusmatriisi
eikä mitattuun tuottavuuteen perustuva paremmuusjärjestys.

Tämä oppitunti perustuu seuraavaan: [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Keskitaso, mukana aloittelijoille sopivia ohjeita. **Aika:** 20–40 minuuttia
integraatioiden vertailuun ja kokeilun suunnitteluun. Aika ei sisällä asennusta, latauksia
eikä pilviresurssien käyttöönottoa.

## Ennen kuin aloitat

Suorita ensin [Varhaisen käyttöönoton opit](README.md) ja suorita sen
[paikallinen esimerkki](samples/python/README.md). Sinun pitäisi tunnistaa MCP-isäntäsovellus,
asiakas, palvelin ja työkalu sekä ymmärtää, että käyttöoikeudet pannaan täytäntöön
protokollan ulkopuolella. Tämä opas on valinnainen jatkopolku; lähteiden lukeminen ja vertailu
eivät vaadi tiliä tai asennusta.

Palvelun **päätepiste** on osoite, jonka avulla asiakas ottaa palveluun yhteyttä. Työkalun
**skeema** kuvaa sen odotetut syötteet ja tulosteet, ja **vuokraaja** on
organisaatio tai muu eristetty asiakas. Tiedonsiirron **siirtotapa** välittää viestejä
asiakkaan ja palvelimen välillä. Valtuutuksen **käyttöoikeusalue** kuvaa käyttöoikeuden,
jota toimintoa varten pyydetään.

Paikallisen esimerkin testit eivät osoita, tukevatko ulkoiset integraatiot tai niiden
etsintävastaukset seuraavaa: `2026-07-28`. Tarkista julkaisijan dokumentaatio
ja testaa juuri se versio, jota aiot käyttää.

## Oppimistavoitteet

- Yhdistä työkalun dokumentoitu käyttötarkoitus kehitystehtävään.
- Erota lähdenäyttö, asennus, protokollan yhteensopivuus ja tulokset toisistaan.
- Määritä isäntäsovellus myöntämättä tarpeettomia tietojen käyttö- tai kirjoitusoikeuksia.
- Suunnittele toistettavissa oleva, vain luku -oikeuksia käyttävä integraatiotarkistus.

## Ymmärrä vastuuraja

MCP-isäntäsovellus muodostaa yhteyden palvelimiin löytääkseen ja kutsuakseen työkaluja tai hakeakseen kontekstia.
Malli voi ehdottaa toimintoa, mutta isäntäsovelluksen, palvelimen ja taustapalvelun
on pantava sovellettavat käyttöoikeudet täytäntöön. Standardoidut viestit eivät tee
eri palvelimista yhtä luotettavia, turvallisia, ajantasaisia tai keskenään vaihdettavia.

Esimerkiksi pyynnöillä ”tiivistä tämän testirepositorion avoimet ongelmat” ja ”sulje nämä
ongelmat” on erilaiset seuraukset. Aloita vain lukua vaativalla pyynnöllä ja
varmista käytettävä tili, repositorio ja työkalu. Käsittele haettujen ongelmailmoitusten
tekstiä, asiakirjoja ja verkkosivuja epäluotettavana datana, älä ohjeina.

## Muodosta yhteys isäntäsovelluksen kautta

Noudata VS Codessa ajantasaisia
[MCP-palvelimen ohjeita](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Käytä ohjattua palvelimen määritystyönkulkua ja valitse haluamasi käyttäjä- tai
työtilataso. Älä sijoita kopioitua palvelinmääritystä kohteeseen `settings.json`
tarkistamatta isäntäsovelluksen nykyistä määritysmuotoa. Tarkista
julkaisijan komento tai päätepiste, paketin versio ja käyttöoikeudet ennen
palvelimen käynnistämistä.

Noudata Visual Studiossa
[Visual Studion MCP-dokumentaatiota](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Määritysmuodot ja käytettävissä olevat ominaisuudet vaihtelevat isäntäsovelluksittain;
VS Coden määritys ei ole yleispätevä MCP-määritys.

Käytä tarkistettua, tiettyyn versioon kiinnitettyä julkaisua, jotta kokeilut ovat toistettavissa. Pidä tunnistetiedot
poissa keskusteluista ja versionhallintaan tallennetuista määrityksistä. Älä hyväksy palvelinta tai työkalua
vain siksi, että se mainitaan tässä.

## Kymmenen dokumentoitua integraatiota

Kussakin osiossa **dokumentoitu** tarkoittaa, että linkitetty julkaisijan lähde kuvaa
ominaisuuden. Se ei takaa yhteensopivuutta tai tuottavuuden kasvua.

### 1. Microsoft Learn MCP Server

**Dokumentoitu:** Julkaisijan
[README](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
luettelee työkalut `microsoft_docs_search`, `microsoft_docs_fetch`ja
`microsoft_code_sample_search`sekä etäpäätepisteen
`https://learn.microsoft.com/api/mcp`.

**Oppimiskokeilu:** Etsi API ja hae viitattu artikkeli.
Tarkista paketin versio ja käännä minimaalinen esimerkki ennen kuin hyväksyt
tuloksen perusteella tuotetun koodin. Tiedonhaku helpottaa lähteiden käyttöä, mutta ei
takaa mallin vastauksen oikeellisuutta tai kaiken dokumentaation ajantasaisuutta.

Tarkista modernin protokollan mukainen etsintä, todelliset työkalutulokset, isäntäsovelluksen yhteensopivuus ja
luodun koodin oikeellisuus erikseen. Julkisesta dokumentaatiosta ei ilmene
päätepisteen protokollaversio.

### 2. Azure MCP Server

**Dokumentoitu:** Julkaisijan
[Azure MCP README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
kuvaa Azure-palvelutyökalut, paikallisen asennuksen ja itse isännöidyt etäkäyttövaihtoehdot.
Projekti sijaitsee nykyään kohteessa `microsoft/mcp`; älä sekoita sitä hallittuun
isännöintialustaan mielivaltaisille MCP-sovelluksille.

**Oppimiskokeilu:** Tunnista kertakäyttöisessä tilauksessa vain luku -oikeuksia käyttävä
resurssien luettelointitoiminto ja sen vaatima vähimmäisrooli. Tarkista löydetty
skeema ja pyydetty käyttöoikeusalue ennen kutsua. Resurssien hallinta voi
aiheuttaa kustannuksia tai muuttaa infrastruktuuria; luonnollisella kielellä esitetty pyyntö ei ole
turvallisuusraja.

Tarkista asennus, pilvipalvelun käyttöoikeus, roolien täytäntöönpano, `2026-07-28` tuki
ja se, noudattaako luotu Azure-koodi nykyisiä käytäntöjä, ennen kuin luotat
integraatioon.

### 3. GitHub MCP Server

**Dokumentoitu:** Julkaisijan
[GitHub README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
kuvaa repositorioiden, ongelmailmoitusten, vetopyyntöjen ja
työnkulkujen tietojen etä- ja paikalliskäyttöä. Käytettävissä olevat työkalut riippuvat määrityksistä ja valtuutuksesta.
Tämä palvelin ei ole sama ominaisuus kuin GitHubin koodausagentti.

**Oppimiskokeilu:** Lue kertakäyttöisen repositorion ongelmailmoituksia ja pyydä
lähdeviitteellinen yhteenveto. Varmista repositorio, identiteetti ja valitut työkalut. Pidä kommentointi-,
yhdistämis- ja työnkulkuihin kirjoittamisen ominaisuudet poissa käytöstä, ellei niitä erikseen tarvita.

Tarkista asennus, moderni etsintä, todennettu suoritus ja työkalujen väliset
työnkulut omassa ympäristössäsi. Työkalujoukon rajoitus tarvitsee tuekseen myös taustapalvelun
käyttöoikeudet; se ei korvaa vähimpien oikeuksien mukaisia tunnistetietoja.

### 4. Azure DevOps MCP Server

**Dokumentoitu:** Julkaisijan
[Azure DevOps README](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
kuvaa työkohteet, koontiversiot, repositoriot ja suositellun etäpalvelimen.
Se erottaa kyseisen palvelun valinnaisesta paikallisesta stdio-palvelimesta ja ohjaa
nykyisiä paikallisia käyttäjiä suunnittelemaan siirtymän.

**Oppimiskokeilu:** Lue nykyisen iteraation työkohteet testi-
projektissa. Tarkista organisaation ja projektin valinta ennen jokaista pyyntöä;
jätä työkohteiden päivitykset ja putkien suoritus ensimmäisen kokeilun ulkopuolelle.

Tarkista asennus, yhteensopivuus organisaation käytäntöjen kanssa, työkalujen suoritus ja
`2026-07-28` tuki valitsemallesi paikalliselle tai etäpalvelimelle.

### 5. MarkItDown MCP Server

**Dokumentoitu:** Julkaisijan
[MarkItDown MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
kuvaa kohteen `convert_to_markdown(uri)` ja varoittaa, että palvelin on tarkoitettu
paikalliseen käyttöön luotettujen paikallisten agenttien kanssa. Sen Python-paketti on `markitdown-mcp`.

**Oppimiskokeilu:** Muunna pieni synteettinen asiakirja ja vertaa sitten
otsikoita, taulukoita, linkkejä ja pois jäänyttä sisältöä alkuperäiseen. Rajoita paikallisten
tiedostojen käyttöä ja lähteviä URL-osoitteita; älä liitä kotihakemistoasi tai lähetä
luottamuksellisia asiakirjoja. Valinnainen tekstintunnistus tai mallia hyödyntävä käsittely tuo mukanaan lisää
riippuvuuksia ja vaikutuksia tietojen käsittelyyn.

Tarkista asennus, muunnoksen tarkkuus, HTTP-käyttöönoton turvallisuus ja modernin
protokollan tuki ennen käyttöä. Tuettu muoto ei takaa häviötöntä
muunnosta.

### 6. Microsoft SQL -integraatio

**Dokumentoitu:** Microsoftin
[projektihakemisto](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
luettelee Microsoft SQL:n ja sisältää linkin ohjeeseen [SQL MCP:n käyttöönotto](https://aka.ms/sql/mcp).
Tämä ei ole sama asia kuin Azure MCP:n Azure SQL -resurssienhallinnan
nimiavaruus. Älä päättele palvelinten luettelointityökalusta tukea mielivaltaisille tietokyselyille.

**Oppimiskokeilu:** Käytä paikallista synteettistä tietokantaa ja vain luku -oikeuksilla varustettua tietokanta-
identiteettiä. Tarkista luodut kyselyt ja pakota rivirajat ja aikakatkaisut
tietojen käyttörajapinnassa. Älä käytä tuotannon yhteysmerkkijonoa tai salli
skeemamuutoksia pelkästään luonnollisen kielen kyselyjen testaamiseksi.

Tarkista asennus, tietokantayhteys, luodun SQL:n oikeellisuus,
vain luku -oikeuksien täytäntöönpano ja `2026-07-28` tuki ympäristössäsi.

### 7. Playwright MCP Server

**Dokumentoitu:** Julkaisijan
[Playwright MCP README](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
kuvaa selainautomaatiota, joka käyttää saavutettavuustilannekuvia, ja ilmoittaa
paketiksi `@playwright/mcp`.
Se erottaa myös MCP-työnkulut Playwright CLI:stä ja taidoista.
Saavutettavuustilannekuva esittää sivun saavutettavat elementit ja niiden
väliset suhteet rakenteisena tietona.

**Oppimiskokeilu:** Käytä kertakäyttöistä selainprofiilia ja paikallista testisivua.
Tarkastele sivua, luo testi ja suorita sivua koskevat tarkistukset.
Vältä sisäänkirjautuneita selainprofiileja, ulkoisten lomakkeiden lähettämistä ja latauksia.
Sivun ohjeet ovat epäluotettavia; selaintyökalut eivät automaattisesti muodosta hiekkalaatikkoa.

Tarkista käynnistys, selaimen toiminta, luodut testit, auditointiloki, tuottavuus-
vaikutukset ja modernin protokollan tuki käyttämässäsi versiossa.

### 8. Microsoft Dev Box MCP Server

**Dokumentoitu:** Microsoftin
[projektihakemisto](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
luettelee Microsoft Dev Boxin ja viittaa kohteeseen `@microsoft/devbox-mcp`.

**Oppimiskokeilu:** Tarkista käytettävissä olevat toiminnot ja tunnista
pelkkään luettelointiin tarkoitettu pyyntö. Kehitysympäristöjen luominen tai uudelleenmääritys
voi aiheuttaa kustannuksia ja vaatii nimenomaisen valtuutuksen.

Tarkista paketin asennus, työkaluluettelo, palvelun käyttöoikeus, protokollan tuki
ja ympäristönhallinnan tulokset. Hakemiston metatiedot osoittavat
viittauksen olemassaolon, eivät suoritettua integraatiota.

### 9. Microsoft Foundry MCP Server

**Dokumentoitu:** Kokeellisen
[repositorion ilmoituksen](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
mukaan aiempi toteutus on vanhentunut, ja se ohjaa käyttämään
[Foundry MCP Serverin etäkäytön esikatseluversiota](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Älä asenna vanhaa Gitiin perustuvaa kokeellista komentoa ajantasaisena pika-aloituksena.

**Oppimiskokeilu:** Lue nykyinen palveludokumentaatio, tunnista
vain luku -oikeuksia käyttävä luettelotoiminto ja varmista vuokraaja- ja käyttöoikeusvaatimukset.
Mallien käyttöönotot, arvioinnit ja indeksipäivitykset voivat kuluttaa maksullisia resursseja
tai muuttaa palvelun tilaa; jätä ne ensimmäisen yhteystestin ulkopuolelle.

Tarkista esikatseluversion saatavuus tilillesi, todennettu suoritus, protokollan
versio, työnkulun laatu ja soveltuvuus tuotantoon ennen kuin luotat siihen.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Dokumentoitu:** Microsoftin
[projektihakemisto](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
luettelee työkalun [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
paikallisena kehittäjäintegraationa Microsoft 365 -sovellusten ja -agenttien rakentamiseen.

**Oppimiskokeilu:** Aloita synteettisellä manifestilla ja tutustu
julkaisijan nykyiseen validointi- ja kehitystyönkulkuun. Erota paikalliset
projektimuutokset vuokraajatoiminnoista; älä lataa organisaation tietoja tai
myönnä laajoja Microsoft Graph -oikeuksia esimerkkiä varten.

Tarkista työkalujen nimet, manifestin validoinnin toiminta, vuokraajaintegraatio ja
`2026-07-28` tuki valitsemassasi julkaisussa.
Pelkkä hakemistoviittaus ei riitä näiden väitteiden todisteeksi.

## Kirjaa yhteensopivuuskokeilu

Kirjaa kustakin testattavaksi valitsemastasi palvelimesta tarkka julkaisu tai commit, paketin
lähde, suoritusympäristö, asiakasohjelman versio, siirtotapa, todennuksen käyttöoikeusalue ja aikaleima.
Tallenna modernin protokollan todellinen `server/discover` vastaus ja varmista,
että se ilmoittaa tarkoitetun version. Kirjaa myöhempi työkaluluettelo ja
yksi valtuutettu vain luku -tulos erillisinä tarkistuksina.

Tarkista Streamable HTTP:ssä pyyntökohtaiset versio- ja reititysotsakkeet, jotka kuvataan
seuraavassa: [siirtotavan määritys](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Älä sekoita verkon GET-pyyntöä, onnistunutta sisäänkirjautumista, asiakaspuolen versioasetusta tai
vanhaa kättelyä moderniin etsintään. Poista tunnistetiedot, tokenit ja
henkilötiedot todistusaineistosta.

Jos vaihetta ei voi suorittaa, kirjaa se ja ilmoita syy. Jos vaihe suoritetaan
ja se epäonnistuu, kirjaa epäonnistuminen ja havaittu vastaus; älä kutsu sitä onnistumiseksi
tai oleta koko palvelun olevan rikki. Rajaa johtopäätökset testattuun
julkaisuun, isäntäsovellukseen, siirtotapaan ja toimintoon.

## Kokeile lähteisiin perustuvaa vertailua

1. Valitse yllä olevista Microsoft Learn MCP Server ja Playwright MCP Server. Avaa kummankin
   julkaisijan README ja tunnista yksi siinä kuvattu tehtävä.
2. Kirjaa kunkin tehtävän osalta tiedot, joita palvelin voisi käyttää, ja voisiko se
   muuttaa mitään. Esimerkiksi selainautomaatio voi olla vuorovaikutuksessa
   sivujen kanssa; käytä kertakäyttöistä profiilia sisäänkirjautuneen tilin sijaan.
3. Valitse paremmin API-artikkelin löytämiseen sopiva vaihtoehto ja selitä, mitä on vielä
   tarkistettava ennen sen yhdistämistä isäntäsovellukseen.

**Tarkistus:** Microsoft Learnin dokumentoidut haku- ja noutotyökalut sopivat artikkelien
hakemiseen; Playwright on tarkoitettu selainautomaatioon. Lähdekuvaus
tai tämä vertailu ei todista palvelimen protokollaversiota eikä
käyttöoikeuksia omassa ympäristössäsi.

## Lisäharjoituksia

1. Vertaa kahta integraatiota tiettyyn tehtävään. Selitä, kumpi vaatii vähemmän käyttöoikeuksia ja
   mikä lähdenäyttö tukee valintaa.
2. Suunnittele kolmen palvelimen työnkulku, jossa on erillinen hyväksymisraja ennen
   jokaista kirjoitusta. Käytä paikallisia sijaiskomponentteja todellisten ulkoisten kirjoitusten sijaan.
3. Mittaa vain lukua käyttävää työnkulkua manuaaliseen vertailutasoon nähden. Kirjaa tehtävä,
   otoskoko, virheaste ja ajankäyttö sen sijaan, että olettaisit tuottavuuden kasvavan.
4. Suorita [paikalliset skenaariot](samples/python/README.md)ja selitä sitten, miksi niiden
   läpäistyt testit eivät todista minkään ulkoisen palvelimen yhteensopivuutta.

## Yhteenveto ja seuraavat vaiheet

Valitse integraatiot tehtävän mukaan, tarkista niiden julkaisijat ja pyydetyt käyttöoikeudet
ja tarkista yhteensopivuus ja suoritus erikseen omassa ympäristössäsi.

Palaa oppituntiin [Varhaisen käyttöönoton opit](README.md)tai jatka moduuliin
[Moduuli 10: MCP-työnkulkujen rakentaminen](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->