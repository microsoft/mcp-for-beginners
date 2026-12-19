# Tapaustutkimus: julkaiseminen sosiaalisissa verkostoissa etä-MCP-palvelinta käyttävällä agentilla

> **Vastuuvapauslauseke:** Sosiaalisissa verkostoissa julkaisemiseen on useita palveluita ja avoimen lähdekoodin projekteja, ja tiimi voi myös integroida kunkin verkoston API:n suoraan. Alla oleva skenaario on esimerkki siitä, miten **kirjoitusoikeudellinen etä-MCP-palvelin** voidaan suunnitella ja ottaa käyttöön. Publora on kaupallinen palvelu, jolla on ilmainen käyttöoikeustaso; tässä kuvatut toimintamallit soveltuvat mihin tahansa MCP-palvelimeen, joka suorittaa peruuttamattomia toimia käyttäjän puolesta.

## Yleiskatsaus

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Keskitaso. **Kesto:** 20–40 minuuttia, tilin käyttöönottoa lukuun ottamatta.
Suorita [dokumentaation tapaustutkimus](./docs-mcp/README.md) ja tutustu
[tietoturvaan](../02-Security/README.md). Tämä on paperilla tehtävä harjoitus; se
ei edellytä Publora-tiliä tai pääsyä sosiaaliseen verkostoon.

Kirjoitusoikeudellinen *työkalu* muuttaa tietoja tai suorittaa ulkoisen toiminnon. Luonnos
ei ole sama asia kuin palvelimen valvoma hyväksyntäraja. *Idempotenssi* tarkoittaa, että saman pyynnön toistamisella
on dokumentoidun sopimuksen mukaisesti aiottu vaikutus vain kerran.
OAuth on tapa, jolla käyttäjä voi myöntää sovellukselle rajatun käyttöoikeuden
salasanaa jakamatta. PKCE ((Proof Key for Code Exchange)) auttaa suojaamaan OAuthin
valtuutuskoodia sieppaukselta.

## Oppimistavoitteet

- Erota luonnos palvelimen valvomasta hyväksyntärajasta.
- Tunnista turvallinen toimintatapa, kun julkaisupyynnön tulos on epävarma.

Alla mainitut tuoteominaisuudet perustuvat toimittajan
[README-tiedostoon versiossa baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Lähdekoodin tilannekuva ja isännöity palvelu poikkeavat toisistaan. Isännöidyn palvelun protokollaa, julkaisemista,
uudelleenyritys- ja testaustoimintaa ei ole tässä varmennettu; myöskään
kummankaan version ei ole vahvistettu toteuttavan MCP-määritystä 2026-07-28.

Agentti voi laatia julkaisun useisiin verkostoihin, joista kullakin on oma API ja
omat mediasääntönsä. Julkaisutyökalu voi suorittaa seuraavan vaiheen, mutta virheellinen kutsu
voi tehdä sisällöstä julkista. Tässä tapaustutkimuksessa keskitytään kyseisen kirjoitustoiminnon suojatoimiin.

## Skenaario

Pieni kehittäjäsuhteista vastaava tiimi laatii julkaisuja agentissa (Claude, VS Code, Cursor – asiakasohjelmalla ei ole merkitystä). He haluavat agentin pystyvän

- näkemään, mitkä sosiaalisen median tilit tiimi on yhdistänyt,
- laatimaan julkaisun ja säilyttämään sen luonnoksena ihmisen hyväksyttäväksi,
- liittämään siihen kuvan,
- ajastamaan sen useisiin verkostoihin valittuna ajankohtana
- ja raportoimaan myöhemmin sen suoriutumisesta.

Ratkaisevaa on, että he haluavat agentin olevan *kykenemätön* julkaisemaan vahingossa kokeilujen aikana.

## Käytetyt työkalut

- [Publora MCP Server](https://github.com/publora/mcp-server) – toimittajan
  dokumentaatiossa kuvataan isännöity Streamable HTTP -palvelu, jossa on julkaisu-, ajastus-,
  media- ja tilityökalut. Sen nykyisessä README-tiedostossa todetaan, että LinkedIn-analytiikka
  on käytettävissä REST API:n kautta, **ei** isännöidyn MCP:n kautta. Rekisterimerkinnät ja
  työkalujen nimet eivät todista protokollan vaatimustenmukaisuutta tai valtuutuksen turvallisuutta.

## Käsitteellinen työnkulku

Alla oleva vaihejärjestys kuvaa aiottua työnkulkua, ei varmennettua isännöidyn palvelun
käyttöä. Tarkista nykyiset työkalumääritykset ja käyttöoikeudet ennen
kuin turvaudut mihinkään toimintoon. Älä yhdistä tiliä tai julkaise julkaisua tätä oppituntia varten.

1. **Yhdistä palvelimeen.** Toimittajan mukaan tuetut
   OAuth-asiakasohjelmat voivat kirjautua selaimella ja muissa ympäristöissä käytetään API-avaimia. Päätön suoritus ei
   itsessään tarkoita, ettei OAuthia tueta. Varmista asiakkaan ja
   palvelimen todelliset ominaisuudet; älä sisällytä tunnistetietoja versionhallittaviin asetuksiin.
2. **Luettele yhteydet.** Agentti kutsuu `list_connections` ja saa yhdistetyt tilit tunnisteineen.
3. **Laadi luonnos.** Agentti kutsuu `create_post` *ilman* ajastettua aikaa. Julkaisu tallennetaan luonnokseksi – mitään ei julkaista.
4. **Liitä media.** Julkisten kuvien URL-osoitteet välitetään samassa kutsussa; palvelin lataa ja tarkistaa kuvat.
5. **Ajasta.** Ihmisen hyväksynnän jälkeen `update_post` tila asetetaan ajastetuksi ISO 8601 -aikaleimalla.
6. **Mittaa.** Selvitä, mitä tilastotyökaluja verkostollesi on saatavilla.
   Toimittajan dokumentaatiossa mainitaan `post_stats` tuetuille Mastodon- ja Bluesky-tileille;
   käytä LinkedIn-analytiikkaan sen REST API -dokumentaatiota sen sijaan, että olettaisit
   vanhemman `linkedin_post_stats` MCP-työkalun olevan yhä käytettävissä isännöidyssä palvelussa.

## Esimerkkikehote

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Mermaid-vuonohjauskaavio

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Tekninen toteutus

Alla olevat opit ovat suunnitteluvaatimuksia, joita tulee arvioida kirjoitusoikeudellisen
integraation yhteydessä, eivät väitteitä siitä, että toteuttamaton toimittajan toiminta olisi varmennettu.

### Avoin työkalujen löytäminen, todennettu suoritus

Toteutus voi tarjota työkalumääritykset julkisesti ja edellyttää valtuutusta
suoritukseen, tai suojata molemmat. Älä oleta, että Publora sallii
anonyymin `tools/list`: julkaistussa lähdekoodin tilannekuvassa tarkistetaan API-avain ennen
MCP-pyyntöjen käsittelyä
([lähde](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Käytä nykyisen protokollan mukaisessa toteutuksessa pyyntökohtaista metadataa ja
`server/discover`, älä `initialize` kättelyä. OAuth-suojattujen toimintojen kohdalla
noudata nykyisen määrityksen `401` haaste-, suojatun resurssin metadata-
ja valtuutuspalvelimen löytämisvaatimuksia. Avoin työkalujen löytäminen on käyttöönottoon
liittyvä valinta, ei lupa kutsua työkalua.

### Rekisteröinti: dynaaminen asiakasrekisteröinti ja sen korvaava vaihtoehto

Toimittajan dokumentaatiossa kuvataan selaimessa tehtävä OAuth-kirjautuminen, mutta isännöityä metadataa, PKCE:tä,
päivitystunnisteiden toimintaa ja rekisteröintimekanismeja ei ole tässä varmennettu.
Tutki todellisen suojatun resurssin metadataa ja siihen liittyvää
valtuutuspalvelinta ennen rekisteröintitavan valintaa.

Dynaaminen asiakasrekisteröinti (DCR) mahdollistaa asiakkaan rekisteröitymisen valtuutuspalvelimelle. MCP 2026-07-28:ssa sitä tulee käsitellä vanhentuneena yhteensopivuustoimintona.
Suositeltu vaihtoehto on Client ID Metadata Document
CIMD (: asiakas)ylläpitää metadataansa HTTPS-osoitteessa, jota käytetään sen
tunnisteena. Myös ennakkorekisteröinti `client_id`on tuettu. Asiakasohjelmat tarkistavat valtuutusvastauksen myöntäjän, käyttävät PKCE:tä
ja pyytävät tunnisteita aiotulle resurssille. Tarkista todellinen palvelin ennen
kuin oletat sen tukevan CIMD:tä.
Työkalujen annotaatiot eivät ole koristeita

### Anna toteutuksesi työkaluille kuvaavat otsikot ja soveltuvat vihjeet:

Asiakasohjelmat voivat hyödyntää näitä vihjeitä vahvistusvalintoja esitellessään. Ne ovat
`readOnlyHint`, `destructiveHint`, `idempotentHint`epäluotettavia vihjeitä, eivät valtuutuksen tai hyväksynnän valvontaa; palvelimen on valvottava `openWorldHint`.

omia sääntöjään. Tarkista kunkin yhdistimen hakemiston ajantasaiset tarkistusvaatimukset
sen sijaan, että olettaisit käytössä olevan yleispätevän käytännön.
Tee tunnisteista mahdottomia arvata
Kopioi alustatunnisteet

### sen sijaan, että arvaisit ne.

Palvelimessasi tarkista tunnisteet ja niiden omistajuus ennen julkaisun muuttamista `list_connections` tai julkaisemista. Toimittajan puolella tapahtuvaa hylkäyskäyttäytymistä ei ole tässä varmennettu.
Hylkää tuntemattomat tai luvattomat tunnisteet sen sijaan, että toimisit arvauksen perusteella.
Keskeytä ennen julkaisua ja anna toimintaohjeen sisältävä viesti

Jotkin verkostot edellyttävät mediaa. Tarkista alustakohtaiset vaatimukset ennen

### ajastamista ja palauta virhe, joka kertoo puuttuvasta vaatimuksesta.

Esimerkiksi ”Instagram edellyttää mediaa – liitä kuva tai video” on
hyödyllisempi kuin yleisluontoinen

virhe.
Tee uudelleenyrityksistä turvallisia `400` Älä oleta, että

### tai

hyväksyy tai valvoo `create_post` idempotenssiavainta: niiden isännöityä toimintaa ei ole varmennettu. Selvitä nykyiset `update_post` määritykset ja lue palveluntarjoajan uudelleenyrityssopimus. Jos aikakatkaisun jälkeen julkaisun
tulos on epävarma, tarkista olemassa oleva julkaisu ennen uudelleenyritystä sen sijaan, että luot
uuden. Hallitsemasi palvelimen tulee hyväksyä idempotenssiavain, sitoa se kutsujaan ja
pyyntöön, hylätä ristiriitainen uudelleenkäyttö ja palauttaa tallennettu tulos identtisissä
uudelleenyrityksissä. Testaa kaksois- ja rinnakkaispyynnöt injektoidulla julkaisupalveluntarjoajalla

ennen kuin luotat tähän takaukseen.
Tarjoa tapa testata ilman julkaisemista
Käytä kirjoituspolkujen testaamiseen palveluntarjoajan dokumentoimaa hiekkalaatikkoa tai injektoitua julkaisijaa.
Keksitty kohdemerkkijono ei ole turvaraja; älä oleta, että se

### estää julkaisemisen.

Eristä hallitsemassasi palvelimessa testitunnistetiedot ja kohteet
tuotannosta, testaa hyväksyntä ja kaksoispyyntöjen käsittely ja varmista, että
julkaisija ei vastaanottanut pyyntöä oikealle tilille. Älä tee muutoksia aiheuttavia kokeiluja

vain selvittääksesi, onko dokumentoimaton no-op-toiminto olemassa.
Harjoittele ja tarkista
Kirjoita yllä olevan skenaarion pohjalta kolmivaiheinen ehdotus: näytä luonnos ja
kohde ihmiselle, kirjaa hyväksyntä ja ajasta sitten hyväksytty sisältö.

## Oletetaan nyt, että ajastuskutsu aikakatkaistaan. Älä lähetä toista kirjoituspyyntöä sokkona:

tarkista ensin olemassa oleva julkaisu ja palveluntarjoajan uudelleenyrityssopimus. Pelkkä kehote
ei valvo hyväksyntää; käytäntökerroksen tai erillisten tunnistetietojen on
valvottava sitä.
Jos vain luku -tyyppinen löytämispyyntö epäonnistuu, tarkista palveluntarjoajan todennus- ja
protokolladokumentaatio. Älä testaa käyttöoikeuksia julkaisemalla oikealle
tilille. Jos dokumentoitua hiekkalaatikkoa ei ole, tee tämä harjoitus paperilla.

Yhteenveto
Julkaisuvaihe siirtyi selaimesta samaan keskusteluun, jossa sisältö kirjoitetaan, ja luonnoksen laatiminen ensin pitää ihmisen mukana prosessissa. On tärkeää kuvata tätä täsmällisesti: luonnos on käytäntö, ei raja. Samoilla tunnistetiedoilla voi ajastaa tai julkaista, joten todellista hyväksyntäporttia tarvitsevan on valvottava sitä työkalurajapinnan ulkopuolella – erillisillä tunnistetiedoilla tai palvelimen edessä olevalla käytäntökerroksella.
Verkostokohtaiset erot, kuten mediavaatimukset, ketjutus ja vastausten hallinta, käsitellään kerran palvelimessa sen sijaan, että jokainen sitä käyttävä agentti hoitaisi ne erikseen.

## Toimittajan dokumentaatiossa mainitaan integraatiot useisiin asiakasohjelmiin. Se, tukeeko jokin tietty

- integraatio nykyisen protokollan mukaista löytämistä tai CIMD:tä, on tarkistettava
- erikseen; kumpaakaan ei ole tässä varmennettu.
- Viitteet
  Publora MCP Server
  lähdekoodi

## Publoran API- ja MCP-dokumentaatio

- [MCP Registry -merkintä: (MCP-määritys – valtuutus)](https://github.com/publora/mcp-server)
- [MCP-määritys – työkalut ja annotaatiot](https://docs.publora.com)
- [Mitä seuraavaksi `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [Edellinen valinnainen tapaus:](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [API-hallinta](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Takaisin:

- Tapaustutkimusten yleiskatsaus [Tapausten jälkeen:](./apimsample.md)
- Edistyneet aiheet [Ohjeet](./README.md)
- Testi [testi](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->