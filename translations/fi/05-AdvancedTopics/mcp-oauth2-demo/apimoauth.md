# Suunnittele OAuth-suojattu MCP-käyttöönotto Azuren avulla

Tässä oppitunnissa käytetään versiota [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps isännöi säilöä; Azure API Management (APIM) toimii
yhdyskäytävänä MCP-päätepisteen edessä.

**Vaihe 5 · Edistynyt · Arvioitu kesto 60–120 minuuttia**, ilman valmisteluun, latauksiin
ja pilvipalvelujen käyttöönottoon kuluvaa aikaa. Suorita ensin [Moduulin 02 tietoturvaosio](../../02-Security/README.md),
sekä [paikallinen OAuth-oppitunti](README.md), ja [Moduuli 09](../../09-CaseStudy/README.md).
APIM on yhdyskäytävä, joka voi todentaa pyynnöt ja reitittää ne ennen niiden saapumista
taustajärjestelmääsi; se ei korvaa taustajärjestelmän valtuutustarkistuksia.
Eri alkuperien välinen resurssien jakaminen (CORS) määrittää, mitkä selaimen alkuperät voivat lukea
vastauksia; se ei korvaa valtuutusta.
OpenID Connect (OIDC) on OAuthin päälle rakennettu identiteettikerros.

> [!IMPORTANT]
> Tämä liite on käyttöönoton suunnittelun tarkistuslista, ei testattu Azuren
> käyttöönottoresepti. Muuttamaton paikallinen esimerkkisovellus ei ole
> valmis julkiseen käyttöön. Paikallisissa testeissä ei kokeiltu Container Appia, APIM-käytäntöä, ulkoista identiteetintarjoajaa
> eikä pilvipalvelun tunnistetietoja.

## Mitä opit

- Tunnistamaan julkisen MCP-resurssin ja valtuutuspalvelimen myöntäjän.
- Kuvailemaan yhdyskäytävässä ja taustajärjestelmässä vaadittavat tarkistukset.
- Suunnittelemaan hyväksymistestit ennen kuin käyttöönottoa kutsutaan tuotantovalmiiksi.

## Kohdeversiot ja testattu lähdekoodi

| Komponentti | Kohde |
|---|---|
| MCP-määritys | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Katso [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js Inspector-työkalua varten | 26.14.0 |

Aloita tutustumalla [paikallisen ympäristön määritysohjeisiin ja Inspector-ohjeisiin](README.md). Varsinainen
toteutus on viite, ei toinen määritysesimerkki:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) rekisteröi
  tervehdystyökalun ja silmukkaliittymän Host-otsakkeen/alkuperäluettelot.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  erottaa valtuutuspalvelimen ja resurssipalvelimen suodattimet, julkaisee
  suojatun resurssin metatiedot sekä tarkistaa myöntäjän, resurssin yleisön ja käyttöoikeuden laajuuden.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) määrittää
  paikallisen myöntäjän, resurssin ja portin.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  testaa paikallisen tunnisteen myöntämisen, metatiedot, todennetut MCP-kutsut ja
  siirtotason hylkäystapaukset.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  tarkistaa asiakkaan määritykset ja hylkää virheelliset JWT-myöntäjät ja yleisöt.

Nämä testit eivät osoita, että yhdyskäytävä säilyttää saman toiminnan.
Tässä harjoituksessa ei ole toimitettu käyttöönotettavaa APIM-käytäntöä.

## Valitse julkinen resurssi ja myöntäjä

Myöntäjä **myöntäjä** tunnistaa tunnisteet allekirjoittavan valtuutuspalvelimen.
Resurssin **yleisö** tunnistaa API:n, jota tunnisteella voi käyttää. Asiakastunnus
tunnistaa kutsuvan sovelluksen; se ei ole MCP-resurssin yleisö.

Esimerkiksi seuraavat ovat suunnittelun paikkamerkkejä, eivät käyttöönotettuja päätepisteitä:

| Asetus | Esimerkki | Sovittava arvo |
|---|---|---|
| Julkinen MCP-resurssi | `https://mcp.example.com/mcp` | Asiakkaan `resource` parametri, JWT-yleisö sekä APIM:n ja taustajärjestelmän yleisötarkistukset |
| Valtuutuspalvelimen myöntäjä | `https://login.example.com/tenant` | Palveluntarjoajan metatiedot, JWT-myöntäjä sekä APIM:n ja taustajärjestelmän luottamusasetukset |
| Vaadittu käyttöoikeus | `mcp.access` | Tunnisteen käyttöoikeudet sekä yhdyskäytävän ja/taustajärjestelmän valtuutussäännöt |
| Suojatun resurssin metatiedot | MCP-haasteessa ilmoitettu julkinen HTTPS-URL-osoite | Metatietojen `resource` on julkinen MCP-resurssi; `authorization_servers` ilmaisee luotetun myöntäjän |

Käytä yleisönä julkisen MCP-resurssin URI-osoitetta, vaikka APIM käyttäisi
eri yksityistä taustapalvelimen isäntänimeä. Pidä nämä arvot yhdenmukaisina sen sijaan, että
lieventäisit tarkistuksia hyväksymään asiakastunnuksen tai toisen API:n tunnisteen.

Esimerkissä käytetään paikallista asiakastunnistetietojen myöntämisvirtaa, muistissa olevaa asiakasrekisteriä
ja käynnistyksen yhteydessä luotuja allekirjoitusavaimia. Arvojen `DEMO_OAUTH_ISSUER` tai
`DEMO_OAUTH_RESOURCE` muuttaminen vaihtaa esimerkkiosoitteita; se ei yhdistä ulkoiseen
identiteetintarjoajaan, tallenna avaimia pysyvästi eikä määritä tuotantoympäristön luottamusta.

Toteuta ja validoi tuotantoa varten erillinen valtuutuspalvelinintegraatio
pysyvällä avainten kierrolla ja tunnistetietojen hallinnalla ennen
käyttöönottoa. Vuorovaikutteiset asiakkaat edellyttävät OAuth 2.1:n authorization code -virtaa
PKCE:llä, valtuutusvastauksen myöntäjän tarkistusta ja ajantasaisten asiakasrekisteröintivaatimusten
noudattamista; CIMD:tä tulee suosia vanhentuneen DCR:n sijaan. Paikallinen koneiden välinen
esimerkki ei toteuta näitä vuorovaikutteisia virtoja. Noudata
[voimassa olevia MCP-valtuutusvaatimuksia](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Valmistele Container Appin rajapinta

Käytä tälle mukautetulle Java-palvelimelle erillistä konttisovellusta. Kontin
isännöinti ei automaattisesti lisää MCP-valtuutusta eikä päivitä sitä.

1. Rakenna projekti ja tarkista se paikallisesti käyttämällä [README-tiedostoa](README.md), ja
   rakenna sitten [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) Dockerilla varustetussa ympäristössä. Kontin
   suoritusta ei käsitellä paikallisissa Maven-testeissä.
2. Suunnittele sisääntulon kohdeportiksi **8081**, tämän esimerkin mukainen portti. Oletusarvoinen
   `SERVER_ADDRESS=127.0.0.1` ei ole käytettävissä kontin porttiohjauksen kautta.
   Sido kuuntelu kontin sisällä osoitteeseen `SERVER_ADDRESS=0.0.0.0` se on tarpeen
   sisääntuloa varten, mutta se ei tee sovelluksesta valmista julkiseen käyttöön.
3. Säilytä SDK:n otsakkeiden validoija. Korvaa vain paikalliseen käyttöön tarkoitetut luettelot
   tarkistetuilla ja nimenomaisesti määritetyillä taustajärjestelmän/yhdyskäytävän Host-arvoilla ja hyväksytyillä selaimen Origin-arvoilla
   valitun topologian mukaisesti. Älä poista validointia äläkä käytä rajoittamattomia
   jokerimerkkejä reitityksen toimintaan saamiseksi. Luota välitettyihin otsakkeisiin vain hallitsemastasi
   yhdyskäytävästä.
4. Suosi yksityistä taustajärjestelmää, johon APIM pääsee, tai rajaa taustajärjestelmän sisääntulo
   tarkoitetun yhdyskäytävän verkkoon. Älä tee Container Appista julkisesti
   saavutettavaa vain yhdyskäytävän määrityksen yksinkertaistamiseksi.
5. Edellytä HTTPS-yhteyttä julkisella rajapinnalla ja validoi taustapalvelimen TLS-varmenteet.
   Tallenna tunnistetiedot hallittuihin salaisuuksiin tai Key Vaultiin, älä näköistiedoston kerroksiin,
   komentoihin tai lähdetiedostoihin.
6. Selvitä avainten pysyvä tallennus ja palveluntarjoajaintegraatio ennen replikoiden lisäämistä.
   Muuttumattoman esimerkin prosessikohtaiset allekirjoitusavaimet eivät muodosta jaettua identiteetti
   palvelua, ja ne vaihtuvat uudelleenkäynnistyksen yhteydessä.

Tuettuihin isännöinti- ja sisääntulovaihtoehtoihin tutustu kohdassa
[MCP Container Appsissa](https://learn.microsoft.com/azure/container-apps/mcp-overview)
ja [Container Appsin sisääntulo](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Määritä APIM-rajapinta

Suojaa ja reititä olemassa oleva MCP HTTP -päätepiste APIM:n avulla. Älä oleta,
että hallitun MCP-ominaisuuden käyttöönotto päivittää taustajärjestelmän protokollan.

**Validoi molemmissa rajapinnoissa.** Määritä sopiva tunnisteen validointi
tarkistamaan luotettu allekirjoitus, myöntäjä, vanhenemisaika, julkisen MCP:n yleisö
ja vaadittu käyttöoikeus ennen työkalupyyntöjen reitittämistä. Vastaa palveluntarjoajan
todellista laajuus- tai sovelluskäyttöoikeusvaatimuksen esitystapaa. Pidä taustajärjestelmän JWT- ja
käyttöoikeustarkistukset käytössä, vaikka APIM validoisi saman pyynnön.

APIM:n `validate-jwt` käytäntö voi hyödyntää palveluntarjoajan OpenID Connect -hakumääritysasiakirjaa
allekirjoitusavainten löytämiseen. Käytä kyseisen palveluntarjoajan tukemia metatietoja
ja avainten kierron määrityksiä. Tässä esimerkissä OIDC-hakua ei oteta käyttöön:
älä oleta, että `/.well-known/openid-configuration` on olemassa, äläkä sekoita
valtuutuspalvelimen hakumääritystä MCP:n suojatun resurssin metatietoihin.

**Pidä hakumäärityksen päätepiste saavutettavana.** Reititä suojatun resurssin metatiedot vaatimatta
käyttöoikeustunnistetta, jota asiakkaat ovat vasta hakemassa. Säilytä 401-haaste ja sen
`WWW-Authenticate` URL-osoite. Haasteen `resource_metadata` ja metatietojen
on sisällettävä saavutettavat julkiset HTTPS-URL-osoitteet, ei silmukkaosoitteita tai
yksityisiä konttiosoitteita. Jos APIM hylkää pyynnön ennen kuin se saavuttaa
taustajärjestelmän, APIM:n oman 401-vastauksen on sisällettävä asianmukainen metatietohaaste.
Pidä valtuutuspalvelimen hakumääritys ja tunnistepäätepiste MCP-työkalureitin
käyttöoikeustunnistevaatimuksen ulkopuolella; tunnistepäätepiste edellyttää silti
palveluntarjoajansa asiakastodennusta.

Yhdistetty paikallinen esimerkki muodostaa metatietohaasteen paikallisesta myöntäjästään,
koska molemmat roolit käyttävät samaa alkuperää. Valtuutuspalvelimen erottaminen
MCP-resurssista edellyttää tämän logiikan mukauttamista ja testaamista yhdyskäytävän kautta;
pelkkä osoiteominaisuuksien muuttaminen ei riitä.

**Säilytä protokolla.** Välitä POST `/mcp`-pyynnöt ja JSON-runko, mukaan lukien
pyyntökohtaiset `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`sekä
vaaditut sisällön neuvottelun otsakkeet. Säilytä JSON-RPC-virheet ja suoratoistettavat
POST-vastaukset korvaamatta niitä kirjautumissivun HTML:llä, puskuroimatta edistymistä valmistumiseen
asti tai asettamatta sopimatonta aikakatkaisua. Älä lisää käynnistyskättelyä,
istunto-otsaketta tai jatkettavaa GET-siirtotapaa. Älä jaa välimuistissa olevia todennettuja
MCP-tuloksia eri kutsujien kesken.

**Älä välitä asiaankuulumattomia tunnisteita.** Samaan MCP-resurssiin sidottu bearer-
tunniste voidaan välittää APIM:n kautta sen omaan MCP-taustajärjestelmään, jossa se validoidaan uudelleen.
Tämä on yhdyskäytävän kautta välittämistä yhdelle loogiselle resurssille, ei lupa hyväksyä
toiselle API:lle myönnettyä tunnistetta tai välittää sitä edelleen taustapalveluun. Hanki
taustakutsuja varten erikseen valtuutetut ja oikein kohdennetut tunnistetiedot.
Älä koskaan poista taustajärjestelmän validointia käytöstä tai korvaa yleisötarkistuksia, jotta tunniste
hyväksyttäisiin.

Katso [MCP-käytön suojaaminen APIM:ssä](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
ja [validate-jwt-käytännön viite](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Käyttöönoton hyväksymistarkistuslista

Suorita nämä tarkistukset julkiselle yhdyskäytävälle ja kirjaa todelliset komennot
ja tulosteet ennen kuin kuvaat käyttöönottoa toimivaksi:

- Puuttuva tunniste palauttaa 401-vastauksen, jossa on saavutettavissa oleva suojatun resurssin metatieto
  haaste; metatiedot ilmoittavat julkisen resurssin ja luotetun myöntäjän.
- Väärät myöntäjät, yleisöt tai käyttöoikeudet, vanhentuneet tunnisteet ja virheelliset allekirjoitukset
  hylätään sekä APIM:ssä että taustajärjestelmässä. Mikään vaihtoehtoinen reitti ei ohita tarkistuksia.
- Valtuutettu nykyisen protokollan mukainen asiakas löytää palvelimen, luettelee ja kutsuu
  `hello`, ja saa odotetun tervehdyksen APIM:n kautta.
- Raakavastauksissa säilyy `resultType`; ei-tuetut versiot hylätään;
  Origin-/ja Host-suojaukset sekä vain POST-pyyntöjä salliva toiminta pysyvät tehokkaina.
- Suoratoisto säilyttää edistymisen ja valmistumisen silloin, kun sitä käytetään. Yhdyskäytävän välimuistitus,
  CORS, virhekäytännöt ja aikakatkaisut eivät muuta MCP-sopimusta.
- Uudelleenkäynnistys-, allekirjoitusavainten kierto- ja replikoiden testit säilyttävät tarkoitetun
  valtuutustoiminnan paljastamatta tunnisteita lokeissa.

Paikalliset Java- ja Inspector-tulokset koskevat vain paikallista esimerkkiä; ne eivät
osoita Azuren käyttöönoton toimintaa. Tarkista Azure-resurssit, reititys, käytännöt,
palveluntarjoajaan luottaminen ja käyttöönoton kustannukset omassa määrityksessäsi.

## Tarkistus ja seuraava vaihe

Jos yhdyskäytävä validoi tunnisteen, voiko taustajärjestelmä jättää omat yleisö- ja
käyttöoikeustarkistuksensa tekemättä? Ei. Toteuta ja varmista valtuutus molemmissa rajapinnoissa.
Tämä liite on suunnitteluharjoitus, ei käyttöönottoresepti. Palaa
[edistyneiden aiheiden hakemistoon](../README.md) valitaksesi toisen vaiheen 5 aiheen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->