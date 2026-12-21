# Oppeja varhaisista käyttöönotoista

[![Video, jossa esitellään MCP:n varhaisten käyttäjien oppeja](../../../translated_images/fi/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Käytä alla olevaa versioitua lähdekoodia, jos videossa näkyy vanhempaa SDK-syntaksia.

MCP standardoi pääsyn työkaluihin, resursseihin ja kehotteisiin. Se ei valitse
mallia, valvo alan vaatimustenmukaisuutta eikä tee työkalun toimista itsessään turvallisia.
Tässä moduulissa erotetaan **havainnollistavat oppimisskenaariot** ja **dokumentoidut
ulkoiset projektit**, ja muutetaan skenaariot sen jälkeen suoritettavaksi paikalliseksi sovellukseksi.

Tässä oppitunnissa käytetään [MCP-määrittelyä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Keskitaso, aloittelijoille sopivin ohjein. **Kesto:** 20–40 minuuttia
oppitunnin ydinosaan ja paikalliseen harjoitukseen, asennusta ja latauksia lukuun ottamatta. Valinnaisiin
projekteihin kuluu enemmän aikaa.

## Ennen aloittamista

Jatka osiosta [Moduuli 06: Yhteisö ja osallistuminen](../06-CommunityContributions/README.md).
Kertaa sen käsitteet ja varmista, että tiedät, miten isäntä, asiakas, palvelin, työkalu, resurssi ja
kehote liittyvät toisiinsa.
Jos nämä ovat sinulle vieraita, kertaa [Keskeiset käsitteet](../01-CoreConcepts/README.md).
Paikallinen harjoitus edellyttää Pythonia ja päätettä; sen
[asennusohjeissa](samples/python/README.md) luetellaan versiot. Pilvitiliä
tai oikeita asiakastietoja ei tarvita.

Tässä oppitunnissa **testiaineisto** tarkoittaa kiinteää testidataa, **mallin reititys** tarkoittaa
sitä, minkä mallintarjoajan kautta pyyntö käsitellään, ja **valtuutus** tarkoittaa
sen tarkistamista, saako käyttäjä suorittaa toiminnon.
SDK **SDK** on ohjelmistokehityspaketti, ja **skeema** kuvaa
tietojen rakennetta, ja **siirtotapa** välittää viestejä asiakkaan ja palvelimen välillä.
**JSON-RPC** on viestimuoto, jota MCP käyttää pyynnöissä, vastauksissa ja
ilmoituksissa; **metatiedot** ovat viestiin liitettyjä lisätietoja.
Välimuisti **välimuisti** tallentaa tuloksia tilapäisesti uudelleenkäyttöä varten; **vuokralainen** vuokralainen
on organisaatio tai muu erillinen asiakas.

Etene näin: suorita paikallinen asiakas, lue kolme skenaariota, testaa ymmärrystäsi ja valitse sitten, haluatko tutustua
Microsoftin palvelinoppaaseen
[Microsoftin palvelinopas](microsoft-mcp-servers.md). Opas on valinnainen
haara ennen jatkamista osioon [Moduuli 10: MCP-työnkulkujen rakentaminen](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Oppimistavoitteet

Tämän moduulin päätteeksi osaat:

- Analysoida asiakastuen, terveydenhuollon ja rahoitusalan integraatiovaatimuksia.
- Rakentaa ja käyttää MCP-sovellusta, jossa on työkaluja, resursseja ja kehotteita.
- Erottaa protokollan ominaisuudet isännän, tarjoajan ja valtuutuskäytännön vastuista.
- Arvioida ulkoisen toteutuksen lähteiden ja suoritettavan näytön perusteella.
- Suunnitella kokeita reititykselle, kehotteiden hallinnalle ja tarkistetulle sisällöntuotannolle.

## Suorita oppimissovellus

Aloita [Python-esimerkillä](samples/python/README.md). Se käyttää vain virallista
`mcp==2.3.0` SDK:ta ja synteettistä dataa. Tiliä, API-avainta, mallin latausta,
potilastietoa, tietokantaa tai maksullista resurssia ei tarvita.

Palvelin [palvelin](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) tarjoaa kolme vain luku -työkalua, resurssin
ja kehotteen. Asiakas [asiakas](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) käynnistää palvelimen seuraavan yhteyden kautta:
vakiosyöte ja -tuloste (stdio), selvittää sen ominaisuudet ja kutsuu jokaista
toimintoa. Suorita esimerkki kerran README-tiedoston ohjeiden mukaan ja pidä sitten JSON-tuloste auki, kun luet alla olevia skenaarioita. Jos ominaisuuksien selvitys aikakatkaistaan, tutustu
esimerkin vianmääritysosioon ja käytä siinä lueteltuja odotettuja arvoja seurataksesi
käsitteitä samalla, kun selvität virheen
.

Yksi suoritettava kieli pitää toimialaa käsittelevät oppitunnit vertailukelpoisina. Muita kieliä varten
tutustu versioituihin toimiviin toteutuksiin:
[C# esimerkki](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
ja [Java-esimerkki](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Nämä ovat erillisiä Moduuli 04:n tuotoksia, eivät C- tai#/Java-toteutuksia
näistä Moduuli 07:n skenaarioista.

### Mitä protokollassa muuttui

Muutokset, jotka ovat olennaisia näiden esimerkkien kannalta, kuvataan [muutoslokissa 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
. SDK käsittelee protokollaviestit, jotta sovelluskoodi voi keskittyä työkaluihin ja dataan.
sovellus voi keskittyä työkaluihinsa ja dataansa.

- Nykyaikaiset pyynnöt ovat itsenäisiä; ne eivät edellytä
  `initialize`/`notifications/initialized` kättelyä tai protokollatason istuntoa.
- `server/discover` ilmoittaa tuetut versiot ja ominaisuudet.
- Jokainen pyyntö sisältää protokollaversion ja asiakkaan ominaisuudet kohdassa `_meta`.
  Tulokset sisältävät kentän `resultType` ilmaisemaan niiden tyypin. Välimuistiin tallennettavissa tuloksissa
  `ttlMs` ilmoittaa voimassaoloajan millisekunteina, ja `cacheScope` kertoo
  onko vastaus tarkoitettu julkiseksi vai yksityiseksi.
- Puuttuvissa resursseissa käytetään JSON-RPC-virhettä `-32602`; tukemattomissa versioissa käytetään `-32022`.
- Streamable HTTP -pyynnöissä vaaditaan `Mcp-Method` ja tarvittaessa `Mcp-Name`.
  Tässä esimerkissä käytetään stdio-yhteyttä, eikä **siinä testata HTTP-otsakkeita tai etävaltuutusta**.
- Uusissa sovelluksissa ei pidä ottaa käyttöön vanhentuneita Roots-, Sampling- tai Logging-ominaisuuksia.
  Pidä mallintarjoajien kutsut sovelluksessa ja stdio-vianmääritystiedot stderr-virrassa.

SDK käsittelee viestikehykset. Pelkkä Pythonin `Client(mode="2026-07-28")` käyttö ei ole
näyttöä ominaisuuksien selvittämisestä: kyseinen tila alustaa paikallisen selvitystuloksen. Esimerkki
lähettää selvityspyynnön nimenomaisesti aliprosessille ja ottaa käyttöön vahvistetun vastauksen.
SDK saattaa tukea myös vanhempia asiakkaita; tämä ei ole esimerkki vanhojen versioiden hylkäämisestä.

## Kolme havainnollistavaa skenaariota

Nämä ovat **keksittyjä koulutusskenaarioita**, eivätkä raportteja nimetyistä tai nimettömistä
asiakkaista. Niiden tueksi ei ole mitattua kustannusten alenemista, kliinistä parannusta,
käyttöönoton nopeutumista eikä vaatimustenmukaisuustodistusta.

### Skenaario 1: Yritysasiakastuki

**Ongelma:** Eri tukitiimit haluavat yhdenmukaisia vastauksia samalla, kun ne kokeilevat
eri mallintarjoajia. Yhteisen tietopohjan ei pitäisi riippua mallin
koulutusdatasta eikä antaa mallille oikeutta päivittää asiakastilejä.

**Sovelluksen suunnittelu:** Aseta hyväksytyt tukiohjeet vain luku -työkalun taakse,
tuo niiden versiot näkyviin ja tarjoa uudelleenkäytettävä tarkistuskehote. Isäntä
valitsee mallin ja esittää ehdotetun vastauksen tarkistajalle. Erillinen
tikettien kirjoitustyökalu, jos sellainen lisätään myöhemmin, tarvitsee oman valtuutus- ja vahvistuskäytäntönsä;
hyväksyntää pyytävä kehote ei ole valvontamekanismi.

**Kokeile:** Etsi asiakkaan tulosteesta `support`. Asiakas kutsuu toimintoa
`lookup_support_article` parametrilla `topic="billing"`.
Tuloksessa on artikkeli `KB-DEMO-001`, sen versio, kiinteä ohjeistus ja
`requires_human_review=true`. `account_access` aiheessa varoitetaan pyytämästä
salasanoja tai käyttöoikeustunnuksia. Tuntemattomista aiheista palautetaan selkeät työkalun virheet.

Kehote `review_support_response` sisältää valitun artikkelin ja version.
Kehotteen hakeminen ei suorita mallia eikä lähetä asiakasvastausta. Resurssi
`training://scenarios` kuvaa kiinteää aineistoa ja datan rajoja.

**Oppi:** MCP standardoi pääsyn hyväksyttyyn kontekstiin. Mallin reititys,
tunnistetietojen tallennus, välimuistin eristäminen, tarkistusten valvonta ja tikettijärjestelmän
käyttöoikeudet ovat edelleen sovelluksen vastuulla. Työkalun huomautukset ovat vihjeitä,
eivät käyttöoikeuksien hallintaa.

**Suunnitteluharjoitus:** Ehdota välimuistiavainta, joka sisältää vuokralaisen, artikkelin version,
valtuutuskontekstin ja mallin kokoonpanon. Selitä, miten käyttöoikeuden peruuttaminen
mitätöi välimuistiin tallennetut vastaukset. Älä tallenna asiakastekstiä välimuistiin vain siksi, että kaksi
pyyntöä vaikuttaa samankaltaisilta.

**Mittaa ennen kuin väität parannusta:** Käytä samoja synteettisiä kysymyksiä ja
arviointiperusteita kunkin tarjoajan kanssa. Kirjaa erikseen vastausten oikeellisuus, lähdeviitteet,
viive, tokenit ja toteutuneet hintatiedot. Esimerkki ei kutsu malleja,
joten se ei tarjoa näyttöä mallin kustannuksista tai vastausten laadusta.

### Skenaario 2: Terveydenhuollon viitetiedot ja ihmisen tekemä tarkistus

**Ongelma:** Kliininen tiimi haluaa harjoitella tekoälyn luomien yhteenvetojen tarkistamista
paljastamatta potilastietoja tai sekoittamatta lähdetietojen hakua diagnoosin tekemiseen.

**Sovelluksen suunnittelu:** Aloita kiinteästä kuvitteellisesta tapauksesta ja selkeästä alkuperätiedosta.
Todellisessa käyttöönotossa tarvittaisiin käyttäjän henkilöllisyyden varmistaminen, tietuekohtainen valtuutus,
vain tarpeellisten tietojen käyttö, säilytyssäännöt ja asianmukaisesti suojatut auditointitapahtumat.
Terveydenhuollon organisaation on arvioitava itsenäisesti sovellettavat oikeudelliset,
kliiniset ja sopimusvaatimukset; SDK:n asetus ei voi todistaa HIPAA-vaatimustenmukaisuutta.
vaatimustenmukaisuutta.

**Kokeile:** Etsi `healthcare` asiakkaan tulosteesta. Asiakas kutsuu toimintoa
`get_training_case` parametrilla `case_id="DEMO-001"` ja palauttaa
kuvitteellisen työnkulun ja kolme tarkistusvaihetta: varmista testiaineisto, vertaa hyväksyttyyn lähteeseen
ja pyydä pätevän kliinikon arviota tulkinnasta.
Se ei hyväksy oireita, sairaushistoriaa, potilastunnistetta eikä vapaamuotoista kyselyä.
Muut tapaustunnisteet ja puuttuvat pakolliset argumentit aiheuttavat virheen.

**Oppi:** Määrittele datan rajat ennen sähköisen potilastietojärjestelmän
(EPJ) liittimen lisäämistä. Tämä esimerkki hakee koulutustietoa; se ei
tee diagnoosia, suosittele hoitoa, integroi EPJ-järjestelmään eikä osoita kliinistä
tehokkuutta.

**Suunnitteluharjoitus:** Piirrä valtuutusraja isännän, MCP-palvelimen
ja EPJ-tietovaraston välille. Päätä, missä pyynnön esittäneen ammattilaisen
käyttöoikeus tarkistetaan **jokaisen pyynnön yhteydessä**. Kuvaile hyödylliset auditointitapahtumat tallentamatta
potilastekstiä diagnostiikkalokeihin.

**Mittaa ennen kuin väität parannusta:** Käytä kliinikon hyväksymiä synteettisiä
testiaineistoja ja arvioi lähdeuskollisuutta sekä puuttuvia tietoja. Esimerkki ei
osoita kliinistä turvallisuutta, tosielämän vaikuttavuutta tai oikeudellista vaatimustenmukaisuutta: kliinistä tutkimusta, todellista käyttöönottoa tai
vaatimustenmukaisuuden arviointia ei ole tehty.

### Skenaario 3: Rahoitusriskin laskenta

**Ongelma:** Useat osastot tarvitsevat toistettavan laskelman, jossa syötteet ovat selkeät
ja kaava jäljitettävissä, eivätkä tarkistamattomia mallin tuottamia lukuja.

**Sovelluksen suunnittelu:** Pidä deterministiset laskelmat sovelluskoodissa.
Tarjoa rajatut syötteet ja rakenteiset tulosteet MCP:n kautta. Versioi kaava
protokollasta riippumatta ja säilytä riittävät alkuperätiedot tarkistusta varten.

**Kokeile:** Etsi `finance` asiakkaan tulosteesta. Asiakas kutsuu toimintoa
`estimate_demo_expected_loss` näillä merkkijonoargumenteilla:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Esimerkkikaavassa vastuuriski kerrotaan maksukyvyttömyyden todennäköisyydellä
ja vielä yhdellä vähennettynä takaisinmaksuosuudella. Odotettu tappio on `"12.00"` Yhdysvaltain dollaria.
Tuloste sisältää syötemerkkijonot, `formula_version="demo-el-v1"`,
`synthetic=true`lasketun arvon
ja huomautuksen siitä, ettei kyseessä ole kalibroitu riskimalli eikä taloudellinen neuvonta.

Määrät ovat desimaalimerkkijonoja nollasta arvoon `999999999.99`, ja niissä saa olla enintään kaksi
desimaalia. Todennäköisyydet ja takaisinmaksuosuudet ovat nollan ja yhden välillä, ja niissä saa olla
enintään neljä desimaalia. Tieteellinen merkintätapa, äärettömät arvot ja
sallitun alueen ylittävät syötteet hylätään. `Decimal` desimaalilaskenta välttää binäärisen
liukulukujen pyöristysvirheet; lopullinen summa pyöristetään sentteihin puolikkaat ylöspäin -periaatteella.

**Oppi:** Toistettava kaava ei todista mallin kalibrointia,
oikeudenmukaisuutta, viranomaishyväksyntää eikä soveltuvuutta luotonantoon tai sijoittamiseen.
Nämä edellyttävät riippumatonta näyttöä ja hallintaa.

**Suunnitteluharjoitus:** Lisää toinen kaavaversio synteettisillä testiaineistoilla.
Vaadi version nimenomainen valinta ja regressiotestit pyöristysrajoilla.
Selitä, miten tarkastaja erottaisi kaavan muutoksen syötteiden muutoksesta.

**Mittaa ennen kuin väität parannusta:** Tarkista tunnetut tulokset, raja-arvot
ja hylkäyskäyttäytyminen. Testit varmistavat laskennan ja tiedonsiirron toiminnan,
eivät ennustetun riskin tarkkuutta, petosten tunnistamista tai sääntelyn noudattamista.

## Opi dokumentoiduista ulkoisista projekteista

Lue [Microsoftin MCP-palvelinopas](microsoft-mcp-servers.md) ja tarkista lähteet,
asennuksen rajaukset ja kunkin palvelimen yhteensopivuustila. Julkinen koodivarasto
tai käytettävissä oleva verkkosivu ei todista `2026-07-28` yhteensopivuutta protokollatasolla.

### Selaimen automatisointi Playwright MCP:llä

Playwright MCP:n [lähdekoodissa](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
kuvataan selaintyökaluja, jotka käyttävät rakenteisia saavutettavuusnäkymiä.
Saavutettavuusnäkymä esittää sivun saavutettavat elementit
ja niiden suhteet rakenteisena datana.
Käytä julkaisijan toteutusta sen sijaan, että rakentaisit sen uudelleen keksityllä
rajapinnalla `createServer` rajapinnalla.

Käytä oppimiskokeessa eristettyä selainprofiilia ja kertakäyttöistä
paikallista sivua. Pyydä ensin sivulla siirtymistä ja sen tutkimista, vertaa sitten luotua
testiä selkeisiin väittämiin. Käsittele sivun sisältöä epäluotettavana syötteenä.
Selaimen käyttö voi paljastaa tunnistetietoja ja tehdä muutoksia; MCP ei itsessään
eristä selainta eikä tee kaikista toimista auditoitavia.

Ennen kuin luotat Playwright MCP:hen, tarkista käyttämäsi version tukemat protokollaversiot ja
selaimen toiminta; mittaa tuottavuusvaikutukset
erikseen.

### Azure MCP ja isännöinti ovat eri asioita

Azure MCP:n [README-tiedostossa](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
kuvataan Azure-palveluiden työkaluja ja erillisiä etäisännöintivaihtoehtoja.
Azure MCP Server ei tarkoita samaa kuin mielivaltaisten MCP-sovellusten hallittu
isännöinti. Jos päätät ottaa sovelluksen käyttöön, käytä dokumentoituja käyttöönottomalleja;
tässä oppitunnissa ei ole suoritettavaa `mcp.microsoft.com/v1` mukautettua resurssia.

Tunnista kokeilua varten yksi vain luku -toiminto ja sen edellyttämä vähimmän oikeuden
rooli ennen tilin yhdistämistä. Älä ota kirjoitustoimintoja käyttöön
vain luettelon tutkimista varten.

Tarkista Azure-palveluiden käyttöoikeus, käyttöönotto, identiteetin määritys, pilvipalvelun
käyttöoikeusrajat ja protokollaversiot omassa ympäristössäsi.

### NLWeb ja Foundry

NLWebin [README-tiedostossa](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
kuvataan keskustelupohjaisia verkkosivuliittymiä, joissa käytetään rakenteista verkkosisältöä ja
MCP:hen liittyvää `ask` toimintoa. Siinä esitellään konseptin toimivuuden osoittavia toteutuksia,
ei yleistä takuuta kaikille käyttöönotoille.

Vanha [kokeellinen Foundry-koodivarasto](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
ohjaa nyt käyttäjät etäkäyttöisen Foundry MCP Serverin esikatseluversioon. Älä noudata
vanhoja kokeellisen version käynnistysohjeita ikään kuin ne koskisivat nykyistä palvelua.

Tarkista tietyn käyttöönoton protokollatuki ja tuotantovalmius;
älä oleta, että kummankaan projektin asiakasvaikutuksia olisi mitattu.

## Käytännön projektit

Nämä ovat laajennustehtäviä, eivät uusia valmiita tai testattuja esimerkkejä.
Aloita paikallisesti synteettisillä testiaineistoilla ja jäljitellyillä tarjoajilla.

### Projekti 1: Rakenna usean tarjoajan reititys

**Tavoite:** Pidä käytössä yksi MCP-rajapinta ja vertaile samalla kolmea mallisovitinta.

Toteuta isäntäpuolen reitityskäytäntö, jossa palveluntarjoaja ja malli määritetään eksplisiittisesti.
Aloita kolmella deterministisellä paikallisella tynkätoteutuksella ja testaa sitten käytöstä poissa olevat palveluntarjoajat,
aikakatkaisut ja erilaiset vastausmuodot. Säilytä palveluntarjoajien tunnistetiedot erillään
kehotteista ja lähdekoodin versionhallinnasta. Lisää vuokralaistietoinen välimuisti vasta, kun olet määrittänyt sen
mitätöintisäännöt. Raportoi reitityspäätökset, viiveet ja virheet tallentamatta
arkaluonteisten pyyntöjen sisältöä.

**Hyväksymisnäyttö:** Aja sama testiaineisto jokaisen sovittimen kautta ja osoita,
mikä palveluntarjoaja käsitteli kunkin pyynnön, testaa aikakatkaisujen välittyminen ja näytä,
ettei välimuistimerkintä voi ylittää vuokralaisen tai valtuutuksen rajoja. Koontinäytöstä
on hyötyä vain, jos se kuvastaa näitä mittauksia eikä keksittyjä säästöjä.

### Projekti 2: Hyväksyttyjen kehoteversioiden hallinta

**Tavoite:** Versioi, tarkista ja nouda kehotteita yhdenmukaisen API:n kautta.

Laajenna tukiskenaariota versioidulla kehotevarastolla. Erota luonnos- ja
hyväksytyt versiot, valvo hyväksyntää sovelluskoodissa ja valtuuta lukeminen
ja muutosten tekeminen erikseen. Sisällytä kehotteen versio arviointitietueisiin.
Älä nykyisessä MCP:ssä sido työkaluluetteloa yhteyden aiempiin
pyyntöihin; suojaa pääsy tietoihin suoritushetkellä.

**Hyväksymisnäyttö:** Osoita, että valtuuttamaton muutos epäonnistuu, että hyväksymätöntä
versiota ei voida tarjota hyväksyttynä ja että arviointi voidaan toistaa
määritettyä versiota käyttäen. Käytä vain paikallista testivarastoa.

### Projekti 3: Sisällön tuottaminen tarkistuksen kanssa

**Tavoite:** Rakenna sisällöntuotannon työnkulku, johon kuuluvat tarkistus, palaute ja alkuperätiedot.

Valmistele konteksti paikalliselle mallin tynkätoteutukselle tukityökalun ja kehotteen avulla.
Pidä noudettu sisältö erillään luotetuista ohjeista. Tallenna lähteen
versio, mallin määritykset ja tarkastajan päätös jokaisen luonnoksen yhteyteen.
Tee julkaisemisesta erillinen, nimenomaisesti valtuutettu toiminto; älä lisää tähän harjoitukseen oikeita
sähköposti-, tiketti- tai sosiaalisen median kirjoituksia.

**Hyväksymisnäyttö:** Osoita luonnosten tuottaminen sekä hylätyt ja hyväksytyt
tarkistuspolut ja syöte, joka sisältää harhaanjohtavia upotettuja ohjeita.
Mittaa tosiasiavastaavuutta ennalta määritettyihin artikkeleihin, älä vain tulosteen sujuvuutta.

## Tulevaisuuden suuntia ja tutkimuskysymyksiä

Käsittele näitä tutkittavina kysymyksinä, älä toteutettuina protokollatakuina:

- Miten valtuutuksen ja välimuistin ajantasaisuuden tulisi toimia yhdessä organisaatioiden välillä?
- Missä multimodaalisissa työnkuluissa MCP-resurssit ovat hyödyllisempiä kuin työkalun syöte?
- Miten isäntä voi vertailla skeeman, käyttöoikeuksien ja version muutoksia ennen päivitetyn palvelimen
  käyttöönottoa?
- Millaista näyttöä rekisterin tulisi vaatia julkaisijan kuvauksen lisäksi?
- Miten reunapalvelun käyttöönotossa tulisi tasapainottaa resurssirajoitukset ja vasteviive?

Vertaa ehdotuksia
[nykyiseen spesifikaatioon](https://modelcontextprotocol.io/specification/2026-07-28/)
ja [laajennuksiin](https://modelcontextprotocol.io/extensions/overview).
Älä kuvaile ehdotettua vaatimustenmukaisuuslaajennusta tai sertifiointiprosessia
ominaisuutena, joka on jo olemassa.

## Testaa ymmärryksesi

1. Mikä tulosteen kenttä osoittaa, että terveydenhuoltotapaus on
   synteettinen? Miksi tämä tulos ei osoita kliinistä vaikuttavuutta?
2. Varmista, että `finance.expected_loss_usd` on `"12.00"`. Laske
   1,000 × 0.02 × (1 − 0.40) ja vertaa sitä tulokseen.
3. Jos kehote pyytää ihmisen hyväksyntää, mitä muuta sovelluksen on tehtävä
   ennen vastauksen julkaisemista?

**Tarkista:** terveydenhuolto-olion `synthetic` kentän arvo on `true`; kuvitteellinen
testitapaus ei ole kliininen tutkimus. Laskelman tulos on 12 USD. Sovelluksen
on itse valvottava tarkistusta ja valtuutusta: pelkkä kehote ei
estä kirjoitusta.

## Lisäharjoituksia

1. Vaihda yhden skenaarion sovelluskäytäntö mutta pidä sen MCP-rajapinta ennallaan.
   Selvitä, mitkä testit pitäisi muuttaa ja mitkä säilyttää ennallaan.
2. Laadi yhdestä käytännön projektista tekninen määrittely, joka sisältää tietojen
   rajat, virhetilanteiden toiminnan ja suoritettavat hyväksymiskriteerit.
3. Valitse kumppanioppaasta ulkoinen palvelin. Kirjaa sen täsmällinen julkaisuversio,
   isäntäversio, siirtotapa, etsintävastaus ja yhden vain luku -työkalun tulos.
   Kirjaa kaikki vaiheet, joita et voi suorittaa, ja selitä miksi.
4. Ehdota kokeilua toisella toimialalla. Erota havainnollistavat tavoitteet
   mitatuista tuloksista ja kerro, mikä kumoaisi hypoteesisi.

## Lisäresurssit

- [Virallinen Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [2026-07-28 elinkaari](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [2026-07-28 valtuutus](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Microsoftin MCP-projektihakemisto](https://github.com/microsoft/mcp)

## Yhteenveto ja seuraavat vaiheet

Esimerkissä MCP:tä käytetään synteettisten viitteiden ja deterministisen
aritmetiikan tarjoamiseen. Sovellus vastaa silti käyttöoikeuksista, tarkistuksesta ja kaikista mallikutsuista.
Ulkoisten palvelinten lähdekuvaukset eivät osoita yhteensopivuutta
tai turvallisuutta.

Tutustu halutessasi [Microsoftin palvelinoppaaseen](microsoft-mcp-servers.md), tai
jatka ohjattua opintopolkua kohtaan [Moduuli 10: MCP-työnkulkujen rakentaminen](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->