# Kontekstin suunnittelu MCP-ekosysteemissä

Tämä oppitunti perustuu määritykseen [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Suoritettavissa kontekstiesimerkeissä käytetään Pythonia **3.13.17** ja virallista
`mcp` SDK:ta **2.3.0**, joka on lukittu tiedostossa [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Vaihe 5 · Edistynyt · Arvioitu kesto 60–120 minuuttia**, pois lukien asennukset, lataukset
ja pilvipalvelujen käyttöönotto. Suorita ensin [Moduuli 09](../../09-CaseStudy/README.md)
ja [nimenomaista kontekstia käsittelevä oppitunti](../mcp-root-contexts/README.md).
Tokenisointi jakaa tekstin yksiköihin, joita malli käsittelee; tokenit eivät aina
vastaa yksi yhteen sanoja.

MCP ei tallenna keskustelua implisiittisesti eikä alusta protokollaistuntoa.
Välitä valittu konteksti työkalujen argumenteissa tai resurssien URI-tunnisteissa ja käytä valtuutettuja,
palvelimen luomia tunnisteita sovelluksen tilan säilyttämiseen työkalukutsujen välillä. Katso
[nimenomaista kontekstia käsittelevästä oppitunnista](../mcp-root-contexts/README.md) vaihtoehtoisia tapoja
vanhentuneelle Roots-toiminnolle. Operatiiviset lokit kirjoitetaan stderr-virtaan tai välitetään
OpenTelemetryyn sen sijaan, että käytettäisiin vanhentunutta protokollan lokitustoimintoa.

## Yleiskatsaus

Kontekstin suunnittelu on tekoälyn alalla kehittyvä käsite, jossa tarkastellaan, miten tietoa jäsennetään, välitetään ja ylläpidetään asiakkaiden ja tekoälypalvelujen välisessä vuorovaikutuksessa. Kun Model Context Protocol (MCP) -ekosysteemi kehittyy, kontekstin tehokkaan hallinnan ymmärtämisestä tulee yhä tärkeämpää. Tässä moduulissa esitellään kontekstin suunnittelun käsite ja tarkastellaan sen mahdollisia sovelluksia MCP-toteutuksissa.

## Oppimistavoitteet

Tämän moduulin lopussa osaat:

- ymmärtää kehittyvän kontekstin suunnittelun käsitteen ja sen mahdollisen roolin MCP-sovelluksissa
- tunnistaa kontekstinhallinnan keskeiset haasteet, joihin MCP-protokollan suunnittelussa vastataan
- tutkia tekniikoita mallin suorituskyvyn parantamiseksi kontekstia paremmin käsittelemällä
- pohtia tapoja mitata ja arvioida kontekstin tehokkuutta
- soveltaa näitä kehittyviä käsitteitä tekoälykokemusten parantamiseen MCP-kehyksen avulla

## Johdatus kontekstin suunnitteluun

Kontekstin suunnittelu on kehittyvä käsite, jossa keskitytään käyttäjien, sovellusten ja tekoälymallien välisen tiedonkulun tietoiseen suunnitteluun ja hallintaan. Toisin kuin vakiintuneet alat, kuten kehotteiden suunnittelu, kontekstin suunnittelu on yhä muotoutumassa alan ammattilaisten ratkaistessa erityisiä haasteita, jotka liittyvät oikean tiedon tarjoamiseen tekoälymalleille oikeaan aikaan.

Suurten kielimallien (LLM-mallien) kehittyessä kontekstin merkitys on käynyt yhä ilmeisemmäksi. Tarjoamamme kontekstin laatu, relevanssi ja rakenne vaikuttavat suoraan mallin tuloksiin. Kontekstin suunnittelussa tarkastellaan tätä suhdetta ja pyritään kehittämään tehokkaan kontekstinhallinnan periaatteita.

> ”Vuonna 2025 käytössä olevat mallit ovat erittäin älykkäitä. Mutta älykkäinkään ihminen ei pysty tekemään työtään tehokkaasti ilman kontekstia siitä, mitä häneltä pyydetään... ’Kontekstin suunnittelu’ on kehotteiden suunnittelun seuraava taso. Siinä tämä tehdään automaattisesti dynaamisessa järjestelmässä.” — Walden Yan, Cognition AI

Kontekstin suunnittelu voi sisältää esimerkiksi seuraavat osa-alueet:

1. **Kontekstin valinta**: Sen määrittäminen, mitkä tiedot ovat olennaisia tietyssä tehtävässä
2. **Kontekstin jäsentäminen**: Tietojen järjestäminen mallin ymmärtämisen maksimoimiseksi
3. **Kontekstin välittäminen**: Tietojen mallille lähettämisen optimointi ajoituksen ja tavan osalta
4. **Kontekstin ylläpito**: Tilan ja kontekstin kehittymisen hallinta ajan mittaan
5. **Kontekstin arviointi**: Kontekstin tehokkuuden mittaaminen ja parantaminen

Nämä osa-alueet ovat erityisen merkityksellisiä MCP-ekosysteemissä, joka tarjoaa standardoidun tavan sovelluksille välittää kontekstia LLM-malleille.


## Kontekstin kulku

Yksi tapa havainnollistaa kontekstin suunnittelua on seurata tiedon kulkua MCP-järjestelmän läpi:

```mermaid
graph LR
    A[User Input] --> B[Context Assembly]
    B --> C[Model Processing]
    C --> D[Response Generation]
    D --> E[State Management]
    E -->|Next Interaction| A
    
    style A fill:#A8D5BA,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#7FB3D5,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#C39BD3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

### Kontekstin kulun keskeiset vaiheet:

1. **Käyttäjän syöte**: Käyttäjän antamat raakamuotoiset tiedot (teksti, kuvat, asiakirjat)
2. **Kontekstin kokoaminen**: Käyttäjän syötteen yhdistäminen järjestelmän kontekstiin, keskusteluhistoriaan ja muihin haettuihin tietoihin
3. **Mallin käsittely**: Tekoälymalli käsittelee kootun kontekstin
4. **Vastauksen luominen**: Malli tuottaa tuloksia sille annetun kontekstin perusteella
5. **Tilan hallinta**: Järjestelmä päivittää sisäisen tilansa vuorovaikutuksen perusteella

Tämä näkökulma korostaa tekoälyjärjestelmien kontekstin dynaamista luonnetta ja herättää tärkeitä kysymyksiä siitä, miten tietoja kannattaa hallita kussakin vaiheessa.

## Kontekstin suunnittelun kehittyviä periaatteita

Kontekstin suunnittelun alan muotoutuessa alan ammattilaisten keskuudessa alkaa hahmottua joitakin varhaisia periaatteita. Ne voivat auttaa MCP-toteutuksia koskevissa valinnoissa:

### Periaate 1: Jaa olennaista ja valtuutettua kontekstia

Pidä päätöksen tekemiseen tarvittava näyttö yhdenmukaisena niiden komponenttien kesken,
joilla on valtuudet tehdä kyseinen päätös. Älä jaa kokonaisia historioita, tunnistetietoja
tai yksityisiä asiakirjoja vain pirstoutumisen välttämiseksi. Valitse olennainen näyttö,
säilytä sen alkuperätiedot ja varmista, että kunkin vastaanottajan käyttöoikeuksia noudatetaan.

```mermaid
graph TD
    subgraph "Fragmented Context Approach"
    A1[Agent 1] --- C1[Context 1]
    A2[Agent 2] --- C2[Context 2]
    A3[Agent 3] --- C3[Context 3]
    end
    
    subgraph "Unified Context Approach"
    B1[Agent] --- D1[Authorized shared evidence]
    end
    
    style A1 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A2 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A3 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B1 fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C1 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C2 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C3 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D1 fill:#D7BDE2,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Välitä MCP-sovelluksissa nimenomaiset näyttöaineistot valtuutettujen
rajojen yli. Yhdenmukaisuus ei syrjäytä vähimpien oikeuksien periaatetta.

### Periaate 2: Tunnista, että toimiin sisältyy implisiittisiä päätöksiä

Jokaiseen mallin suorittamaan toimeen sisältyy implisiittisiä päätöksiä kontekstin tulkinnasta. Kun useat komponentit toimivat eri kontekstien pohjalta, nämä implisiittiset päätökset voivat olla ristiriidassa keskenään ja johtaa epäyhtenäisiin tuloksiin.

Tällä periaatteella on tärkeitä vaikutuksia MCP-sovelluksiin:
- Suosi monimutkaisten tehtävien lineaarista käsittelyä rinnakkaisen, kontekstia pirstovan suorituksen sijaan
- Anna kussakin päätöksentekovaiheessa olennaiset tiedot, joiden lukemiseen vaiheella on valtuudet
- Säilytä aiemmat päätökset ja lähdetunnisteet välittämättä salaisuuksia eteenpäin

### Periaate 3: Tasapainota kontekstin laajuus ja ikkunan rajoitukset

Keskustelujen ja prosessien pitkittyessä konteksti-ikkunat täyttyvät lopulta. Tehokkaassa kontekstin suunnittelussa etsitään tapoja hallita tätä kattavan kontekstin ja teknisten rajoitusten välistä jännitettä.

Tarkasteltavia lähestymistapoja ovat esimerkiksi:
- Kontekstin tiivistäminen niin, että olennainen tieto säilyy ja tokenien käyttö vähenee
- Kontekstin lataaminen vaiheittain sen mukaan, mikä on nykytilanteessa olennaista
- Aiemman vuorovaikutuksen tiivistäminen keskeiset päätökset ja tosiasiat säilyttäen

## Kontekstihaasteet ja MCP-protokollan suunnittelu

Model Context Protocol (MCP) suunniteltiin kontekstinhallinnan erityishaasteet huomioiden. Näiden haasteiden ymmärtäminen auttaa selittämään MCP-protokollan suunnittelun keskeisiä piirteitä:


### Haaste 1: Konteksti-ikkunan rajoitukset
Useimmilla tekoälymalleilla on kiinteä konteksti-ikkunan koko, mikä rajoittaa kerralla käsiteltävän tiedon määrää.

**MCP:n suunnitteluratkaisu:** 
- Protokolla tukee jäsenneltyä, resursseihin perustuvaa kontekstia, johon voidaan viitata tehokkaasti
- Resursseja voidaan sivuttaa ja ladata vaiheittain

### Haaste 2: Olennaisuuden määrittäminen
On vaikeaa määrittää, mitkä tiedot ovat tärkeimpiä sisällyttää kontekstiin.

**MCP:n suunnitteluratkaisu:**
- Joustavien työkalujen avulla tietoja voidaan hakea dynaamisesti tarpeen mukaan
- Jäsennellyt kehotteet mahdollistavat kontekstin yhdenmukaisen järjestämisen

### Haaste 3: Kontekstin pysyvyys
Tilan hallinta vuorovaikutusten välillä edellyttää kontekstin huolellista seurantaa.

**MCP:n suunnitteluratkaisu:**
- Protokollaistuntoa tai keskusteluhistoriaa ei ole implisiittisesti
- Sovelluksen tila välitetään nimenomaisesti argumentteina tai valtuutettuina tunnisteina
- Tallennettua tunnistetta ratkaistaessa tarkistetaan valtuutus ja huomioidaan vanheneminen sekä peruutus

### Haaste 4: Monimuotoinen konteksti
Erityyppiset tiedot (teksti, kuvat, jäsennellyt tiedot) edellyttävät erilaista käsittelyä.

**MCP:n suunnitteluratkaisu:**
- Protokollan suunnittelu tukee erilaisia sisältötyyppejä
- Monimuotoisten tietojen standardoitu esitystapa

### Haaste 5: Tietoturva ja tietosuoja
Konteksti sisältää usein arkaluonteisia tietoja, jotka on suojattava.

**MCP:n suunnitteluratkaisu:**
- Asiakkaan ja palvelimen vastuut on rajattu selkeästi
- Paikalliset käsittelyvaihtoehdot tietojen paljastumisen minimoimiseksi

Näiden haasteiden ja MCP:n niihin tarjoamien ratkaisujen ymmärtäminen luo perustan edistyneempien kontekstin suunnittelutekniikoiden tarkastelulle.

## Kontekstin suunnittelun kehittyviä lähestymistapoja

Kontekstin suunnittelun alan kehittyessä esiin nousee useita lupaavia lähestymistapoja. Ne kuvastavat tämänhetkistä ajattelua eivätkä vakiintuneita parhaita käytäntöjä, ja ne todennäköisesti kehittyvät sitä mukaa, kun MCP-toteutuksista saadaan lisää kokemusta.

### 1. Yksisäikeinen lineaarinen käsittely

Jotkut alan ammattilaiset ovat havainneet, että yksisäikeinen lineaarinen käsittely tuottaa yhdenmukaisempia tuloksia kuin monen agentin arkkitehtuurit, joissa konteksti jaetaan osiin. Tämä vastaa yhtenäisen kontekstin säilyttämisen periaatetta.
Seuraavassa kaaviossa tehtävä kulkee kolmen peräkkäisen käsittelyvaiheen läpi
ennen tuloksen tuottamista.

```mermaid
graph TD
    A[Task Start] --> B[Process Step 1]
    B --> C[Process Step 2]
    C --> D[Process Step 3]
    D --> E[Result]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Lineaarisessa käsittelyssä kukin vaihe saa edellisen vaiheen tulokset. Se,
onko tämä rinnakkaiskäsittelyä luotettavampaa tai tehokkaampaa, riippuu tehtävästä;
vertaa molempia lähestymistapoja samalla arviointiaineistolla.

### 2. Kontekstin pilkkominen osiin ja priorisointi

Suurten kontekstien jakaminen hallittaviin osiin ja tärkeimpien tietojen priorisointi.

Aloita suoritettavasta [kontekstipalvelimesta](../../../../05-AdvancedTopics/samples/advanced_server.py) ja
[asiakasohjelmasta](../../../../05-AdvancedTopics/samples/advanced_client.py). Palvelin tuo saataville sallittujen luettelossa olevan
luettelon ja asiakirjaresurssimallin; asiakasohjelma valitsee asiakirjan ja
välittää nimenomaisen tunnisteen työkalukutsujen välillä. Testiaineisto ei toteuta osiin jakamista, järjestämistä eikä sisällön luomista.

Laajempaa aineistokokoelmaa varten valtuuta asiakirjat ennen järjestämistä, jaa ne
rajattuihin osiin, järjestä ne kyselyn perusteella ja säilytä lähdetunnisteet
valittua kontekstia koottaessa. Mittaa kattavuutta ja tokenien käyttöä
kiinteään arviointiaineistoon verrattuna. Tämä on sovelluksen hakulogiikkaa, ei MCP:n
ominaisuus. Jaa vain olennaista, valtuutettua kontekstia, älä jokaista saatavilla olevaa
asiakirjaa.

Suorita `05-AdvancedTopics`, esimerkki:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Testiaineisto käyttää julkisia paikallisia asiakirjoja; se ei tee kyselyitä reaaliaikaiseen haku
indeksiin eikä arvioi mallin tulosta. Arvioi nämä erikseen määrittämällä
palveluntarjoajat ja vertaamalla tuloksia arviointiaineistoon.

Tarkista tulosteesta luettelon merkinnät `security` ja `weather`, ja sen jälkeen
valittu säätä käsittelevä asiakirja ja aloittelijoille tarkoitettu tiivistelmä. Kontekstitunniste
viittaa palvelimen ylläpitämään tilaan; se ei ole tunnistetieto eikä protokollaistunto.
Jos asiakasohjelma ei pysty tuomaan moduulia `mcp`, aktivoi ympäristö uudelleen
[moduulin asennusohjeiden](../README.md#run-and-validate) mukaisesti ja suorita se uudelleen.

Kokeile tätä tarkistusta: jos kysymys koskee säätä, minkä testiaineiston sinun pitäisi
valita, ja pitäisikö koko luettelo lähettää yksityisenä kontekstina? Valitse
`weather` ja lähetä vain olennaista, valtuutettua tietoa. Luettelo on
synteettinen; sen valitseminen ei todista reaaliaikaisen hakujärjestelmän laatua.

### 3. Kontekstin vaiheittainen lataaminen

Kontekstin lataaminen tarpeen mukaan vaiheittain kerralla lataamisen sijaan.
Seuraavassa kaaviossa sovellus lähettää ensimmäisen pyynnön, palvelin
kysyy mallilta käyttäen vähäistä kontekstia ja lisää tarvittaessa kontekstia ennen
kuin palauttaa käyttäjälle lopullisen vastauksen.

```mermaid
sequenceDiagram
    participant User
    participant App
    participant MCP Server
    participant AI Model

    User->>App: Ask Question
    App->>MCP Server: Initial Request
    MCP Server->>AI Model: Minimal Context
    AI Model->>MCP Server: Initial Response
    
    alt Needs More Context
        MCP Server->>MCP Server: Identify Missing Context
        MCP Server->>MCP Server: Load Additional Context
        MCP Server->>AI Model: Enhanced Context
        AI Model->>MCP Server: Final Response
    end
    
    MCP Server->>App: Response
    App->>User: Answer
```

Kontekstin vaiheittainen lataaminen alkaa vähäisestä kontekstista ja laajentaa sitä vain tarvittaessa. Tämä voi vähentää huomattavasti tokenien käyttöä yksinkertaisissa kyselyissä ja säilyttää samalla valmiuden käsitellä monimutkaisia kysymyksiä.

### 4. Kontekstin tiivistäminen ja yhteenvedot

Kontekstin koon pienentäminen olennainen tieto säilyttäen.

```mermaid
graph TD
    A[Full Context] --> B[Compression Model]
    B --> C[Compressed Context]
    C --> D[Main Processing Model]
    D --> E[Response]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Kontekstin tiivistämisessä keskitytään seuraaviin asioihin:
- Toisteisten tietojen poistaminen
- Pitkien sisältöjen tiivistäminen
- Keskeisten tosiasioiden ja yksityiskohtien poimiminen
- Kriittisten kontekstielementtien säilyttäminen
- Tokenien käytön optimointi

Tämä lähestymistapa voi olla erityisen hyödyllinen pitkien keskustelujen pitämisessä konteksti-ikkunoiden rajoissa tai suurten asiakirjojen tehokkaassa käsittelyssä. Jotkut alan ammattilaiset käyttävät erikoistuneita malleja nimenomaan kontekstin tiivistämiseen ja keskusteluhistorian yhteenvetojen laatimiseen.


## Kontekstin suunnittelun tarkasteltavia näkökohtia

Kun tutkimme kontekstin suunnittelun kehittyvää alaa, MCP-toteutusten parissa työskennellessä kannattaa pitää mielessä useita näkökohtia. Nämä eivät ole määrääviä parhaita käytäntöjä, vaan tarkastelun kohteita, jotka voivat tuoda parannuksia juuri sinun käyttötapaukseesi.

### Määritä kontekstitavoitteesi

Ennen monimutkaisten kontekstinhallintaratkaisujen käyttöönottoa määrittele selkeästi, mitä yrität saavuttaa:
- Mitä tietoja malli tarvitsee onnistuakseen?
- Mitkä tiedot ovat välttämättömiä ja mitkä täydentäviä?
- Mitkä ovat suorituskykyrajoitteesi (viive, tokenirajat, kustannukset)?

### Tutki kerroksittaisia kontekstiratkaisuja

Jotkut alan ammattilaiset ovat onnistuneet järjestämään kontekstin käsitteellisiin kerroksiin:
- **Ydinkerros**: Olennaiset tiedot, joita malli tarvitsee aina
- **Tilannekerros**: Nykyiseen vuorovaikutukseen liittyvä konteksti
- **Tukikerros**: Lisätiedot, joista voi olla apua
- **Varakerros**: Tiedot, joita käytetään vain tarvittaessa

### Tutki hakustrategioita

Kontekstin tehokkuus riippuu usein siitä, miten tiedot haetaan:
Upotus on numeerinen esitys, jota käytetään semanttisen samankaltaisuuden vertailuun.

- Semanttinen haku ja upotukset käsitteellisesti olennaisten tietojen löytämiseen
- Avainsanahaku täsmällisten faktatietojen löytämiseen
- Yhdistelmälähestymistavat, joissa käytetään useita hakumenetelmiä
- Metatietosuodatus haun rajaamiseen luokkien, päivämäärien tai lähteiden perusteella

### Kokeile kontekstin johdonmukaisuutta

Kontekstin rakenne ja kulku voivat vaikuttaa mallin ymmärtämiseen:
- Aiheeseen liittyvien tietojen ryhmittely
- Yhdenmukaisen muotoilun ja järjestyksen käyttäminen
- Loogisen tai aikajärjestyksen ylläpitäminen tarpeen mukaan
- Ristiriitaisten tietojen välttäminen

### Punnitse monen agentin arkkitehtuurien kompromisseja

Vaikka monen agentin arkkitehtuurit ovat suosittuja monissa tekoälykehyksissä, ne aiheuttavat merkittäviä haasteita kontekstinhallinnalle:
- Kontekstin pirstoutuminen voi johtaa agenttien välisiin epäyhtenäisiin päätöksiin
- Rinnakkaiskäsittely voi aiheuttaa ristiriitoja, joita on vaikea sovittaa yhteen
- Agenttien välisen viestinnän yleiskustannukset voivat kumota suorituskyvyn parannukset
- Johdonmukaisuuden säilyttäminen edellyttää monimutkaista tilanhallintaa

Monissa tapauksissa yhden agentin lähestymistapa ja kattava kontekstinhallinta voivat tuottaa luotettavampia tuloksia kuin useat erikoistuneet agentit, joiden konteksti on pirstoutunut.

### Kehitä arviointimenetelmiä

Kun haluat parantaa kontekstin suunnittelua ajan mittaan, pohdi, miten mittaat onnistumista:
- A/B-testaus/erilaisten kontekstirakenteiden vertailemiseksi
- Tokenien käytön ja vastausaikojen seuranta
- Käyttäjätyytyväisyyden ja tehtävien valmistumisasteen seuranta
- Sen analysointi, milloin ja miksi kontekstistrategiat epäonnistuvat

Nämä näkökohdat ovat aktiivisen tutkimuksen kohteita kontekstin suunnittelun alalla. Alan kypsyessä esiin nousee todennäköisesti vakiintuneempia malleja ja käytäntöjä.

## Kontekstin tehokkuuden mittaaminen: kehittyvä viitekehys

Kontekstin suunnittelun käsitteen kehittyessä alan ammattilaiset alkavat tutkia, miten sen tehokkuutta voitaisiin mitata. Vakiintunutta viitekehystä ei vielä ole, mutta harkinnassa on erilaisia mittareita, jotka voivat ohjata tulevaa työtä.

### Mahdolliset mittausulottuvuudet


#### 1. Syötteen tehokkuuteen liittyviä näkökohtia

- **Kontekstin ja vastauksen suhde**: Kuinka paljon kontekstia tarvitaan suhteessa vastauksen kokoon?
- **Tunnusten käyttöaste**: Kuinka suuri osa annetuista kontekstitunnuksista vaikuttaa vastaukseen?
- **Kontekstin pienentäminen**: Kuinka tehokkaasti raakamuotoista tietoa voidaan tiivistää?

#### 2. Suorituskykyyn liittyvät näkökohdat

- **Vaikutus viiveeseen**: Miten kontekstinhallinta vaikuttaa vasteaikaan?
- **Tunnustalous**: Käytämmekö tunnuksia tehokkaasti?
- **Haun tarkkuus**: Kuinka olennaista haettu tieto on?
- **Resurssien käyttö**: Mitä laskentaresursseja tarvitaan?

#### 3. Laatuun liittyvät näkökohdat

- **Vastauksen olennaisuus**: Kuinka hyvin vastaus vastaa kysymykseen?
- **Faktatarkkuus**: Parantaako kontekstinhallinta faktatarkkuutta?
- **Johdonmukaisuus**: Ovatko vastaukset johdonmukaisia samankaltaisiin kysymyksiin?
- **Hallusinaatioiden määrä**: Vähentääkö parempi konteksti mallin hallusinaatioita?

#### 4. Käyttäjäkokemukseen liittyvät näkökohdat

- **Tarkentavien kysymysten määrä**: Kuinka usein käyttäjät tarvitsevat tarkennuksia?
- **Tehtävän suorittaminen**: Saavatko käyttäjät tavoitteensa onnistuneesti saavutettua?
- **Tyytyväisyyttä kuvaavat mittarit**: Miten käyttäjät arvioivat kokemustaan?

### Kokeellisia mittausmenetelmiä

Kun kokeilet kontekstisuunnittelua MCP-toteutuksissa, harkitse näitä kokeellisia lähestymistapoja:

1. **Vertailu lähtötasoon**: Määritä lähtötaso yksinkertaisilla kontekstimenetelmillä ennen kehittyneempien menetelmien testaamista

2. **Vaiheittaiset muutokset**: Muuta yhtä kontekstinhallinnan osa-aluetta kerrallaan, jotta voit erottaa sen vaikutukset

3. **Käyttäjälähtöinen arviointi**: Yhdistä määrälliset mittarit käyttäjien laadulliseen palautteeseen

4. **Virheanalyysi**: Tarkastele tapauksia, joissa kontekstistrategiat epäonnistuvat, jotta ymmärrät, mitä voisi parantaa

5. **Moniulotteinen arviointi**: Pohdi tehokkuuden, laadun ja käyttäjäkokemuksen välisiä kompromisseja

Tämä kokeellinen ja monipuolinen mittaustapa vastaa kontekstisuunnittelun nousevaa luonnetta.

## Loppupohdintoja

Kontekstisuunnittelu on nouseva tutkimusalue, joka voi osoittautua keskeiseksi tehokkaissa MCP-sovelluksissa. Kun harkitset huolellisesti, miten tieto kulkee järjestelmässäsi, voit mahdollisesti luoda tekoälykokemuksia, jotka ovat tehokkaampia, tarkempia ja käyttäjille arvokkaampia.

Tässä moduulissa esitellyt tekniikat ja lähestymistavat ovat alan varhaisia ajatuksia, eivät vakiintuneita käytäntöjä. Kontekstisuunnittelusta voi kehittyä selkeämmin määritelty tieteenala tekoälyn kyvykkyyksien kehittyessä ja ymmärryksemme syventyessä. Toistaiseksi kokeilujen yhdistäminen huolelliseen mittaamiseen vaikuttaa tuottavimmalta lähestymistavalta.

## Mahdollisia tulevia kehityssuuntia

Kontekstisuunnittelun ala on vielä alkuvaiheessa, mutta esiin on nousemassa useita lupaavia kehityssuuntia:

- Kontekstisuunnittelun periaatteet voivat vaikuttaa merkittävästi mallien suorituskykyyn, tehokkuuteen, käyttäjäkokemukseen ja luotettavuuteen
- Yksisäikeiset lähestymistavat, joissa kontekstia hallitaan kattavasti, voivat monissa käyttötapauksissa suoriutua moniagenttiarkkitehtuureja paremmin
- Erikoistuneista kontekstinpakkausmalleista voi tulla tekoälyn käsittelyputkien vakiokomponentteja
- Kontekstin kattavuuden ja tunnusrajoitusten välinen jännite ohjaa todennäköisesti kontekstinkäsittelyn innovaatioita
- Kun mallien kyky viestiä tehokkaasti ja ihmisen tavoin paranee, todellinen moniagenttiyhteistyö voi muuttua toteuttamiskelpoisemmaksi
- MCP-toteutukset voivat kehittyä yhdenmukaistamaan kontekstinhallinnan malleja, jotka syntyvät nykyisistä kokeiluista

Seuraava kaavio havainnollistaa kiertokulkua: tutkiminen johtaa uusiin
toimintamalleihin, validointi vakiintuneisiin käytäntöihin, soveltaminen uusiin haasteisiin
ja innovointi takaisin tutkimiseen.

```mermaid
graph TD
    A[Early Explorations] -->|Experimentation| B[Emerging Patterns]
    B -->|Validation| C[Established Practices]
    C -->|Application| D[New Challenges]
    D -->|Innovation| A
    
    style A fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F4D03F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

## Resurssit

### MCP:n viralliset resurssit
- [Model Context Protocol -verkkosivusto](https://modelcontextprotocol.io/)
- [Model Context Protocol -määritys](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [MCP-dokumentaatio](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - MCP-palvelinten visuaalinen testaustyökalu

### Kontekstisuunnittelua käsitteleviä artikkeleita
- [Älä rakenna moniagenttijärjestelmiä: kontekstisuunnittelun periaatteet](https://cognition.ai/blog/dont-build-multi-agents) - Walden Yanin näkemyksiä kontekstisuunnittelun periaatteista
- [Käytännön opas agenttien rakentamiseen](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - OpenAI:n opas tehokkaaseen agenttien suunnitteluun
- [Tehokkaiden agenttien rakentaminen](https://www.anthropic.com/engineering/building-effective-agents) - Anthropicin lähestymistapa agenttien kehittämiseen

### Aiheeseen liittyvää tutkimusta
- [Dynaaminen haun tehostaminen suurille kielimalleille](https://arxiv.org/abs/2310.01487) - Tutkimusta dynaamisista hakumenetelmistä
- [Hukassa keskellä: miten kielimallit hyödyntävät pitkiä konteksteja](https://arxiv.org/abs/2307.03172) - Tärkeää tutkimusta kontekstinkäsittelyn malleista
- [Hierarkkinen tekstiehdollistettu kuvantuotanto CLIP-latenteilla](https://arxiv.org/abs/2204.06125) - DALL-E 2 -artikkeli, jossa käsitellään kontekstin jäsentämistä
- [Kontekstin roolin tarkastelu suurten kielimallien arkkitehtuureissa](https://aclanthology.org/2023.findings-emnlp.124/) - Tuoretta tutkimusta kontekstinkäsittelystä
- [Moniagenttiyhteistyö: katsaus](https://arxiv.org/abs/2304.03442) - Tutkimusta moniagenttijärjestelmistä ja niiden haasteista

### Lisäresursseja
- [Keskusteluhistorian ja konteksti-ikkunoiden hallinta](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: dynaaminen yhteisöjen valinta](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Semantic Kernel -dokumentaatio](https://github.com/microsoft/semantic-kernel)
- [Microsoft Foundry Toolkit for Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Seuraavaksi 

**Edellinen:** [Foundry-agentin integrointi](../mcp-foundry-agent-integration/README.md) ·
**Seuraava:** [MCP:n mukautettu siirtotapa](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->