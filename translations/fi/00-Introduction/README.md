# Johdatus Model Context Protocol -protokollaan (MCP)

[![Valinnainen video: johdatus Model Context Protocol -protokollaan](../../../translated_images/fi/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Video on valinnainen; tämä kirjallinen oppitunti sisältää tarvitsemasi tiedot.
Videossa on automaattinen englanninkielinen tekstitys, mutta sen tarkkuutta ei ole
varmistettu. Video saattaa kuvata protokollan aiempaa versiota.

Tämä oppitunti käsittelee seuraavaa versiota: [MCP-spesifikaatio 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tekoälyavustajan on ehkä haettava asiakirja tai laskettava tulos ennen
vastaamista. Miten sen sovellus yhdistyy näihin toimintoihin ilman, että
jokaiselle rakennetaan oma integraatio? MCP tarjoaa sovellukselle yhteisen tavan
viestiä niitä tarjoavien ohjelmistojen kanssa.

**Arvioitu kesto:** 20–40 minuuttia käsitteisiin, käyttöönottoa lukuun ottamatta. Oppitunnin
lukemiseen tai ajatusharjoituksen tekemiseen ei tarvita asennuksia, tiliä, API-avainta
eikä ohjelmointikokemusta. Tekoälyavustajan tuntemisesta
on hyötyä, mutta se ei ole välttämätöntä. Lopun valinnainen paikallinen käytännön harjoitus kestää
lisäksi 45–90 minuuttia pakettien latausaikaa lukuun ottamatta.

## Oppimistavoitteet

Tämän oppitunnin jälkeen osaat:

- Selittää, mitä MCP yhdistää ja miksi yhteisestä protokollasta on hyötyä.
- Tunnistaa isäntäsovelluksen, asiakasohjelman, palvelimen ja mallin yksinkertaisessa vuorovaikutuksessa.
- Erottaa työkalut, resurssit ja kehotteet toisistaan.
- Kuvata, miten käyttöoikeudet ja käyttäjän hyväksyntä liittyvät työkalupyyntöön.

## Mikä Model Context Protocol on?

Protokolla nimeltä **Model Context Protocol (MCP)** on **avoin protokolla** jonka avulla tekoäly-
sovellukset yhdistyvät dataan ja toimintoihin. **Protokolla** on joukko sääntöjä
viestien vaihtamiseen. **Suuri kielimalli (LLM)** on malli, joka on koulutettu
ymmärtämään ja tuottamaan kieltä. **Työkalu** on toiminto, jota sovellus
voi pyytää, esimerkiksi haku tai laskutoimitus. MCP- **palvelin** on ohjelma,
joka tarjoaa työkaluja tai dataa. MCP- **asiakasohjelma** on sovelluksen osa, joka
lähettää pyyntöjä palvelimelle. Ohjelmointirajapinta (API) on
tapa, jolla ohjelmisto voi pyytää toisen komponentin toimintoja. LLM voi
ehdottaa toimintoa, mutta sovellus päättää, toteutetaanko se ja mitä
tuloksia mallille välitetään.

---

## Miksi yhteinen protokolla on tärkeä

Tekoälysovellusten yleistyessä yhteinen protokolla voi helpottaa integraatioiden
rakentamista, muuttamista ja uudelleenkäyttöä. MCP auttaa seuraavasti:

- Se tarjoaa yhteisen rajapinnan sovellusten asiakasohjelmien ja palvelimien välille
- Se vähentää hauraita, kertaluonteisia räätälöityjä ratkaisuja
- Se mahdollistaa yhteensopivien palvelimien uudelleenkäytön eri isäntäsovelluksissa

Seuraa protokollan muutoksia ja hallintaa
[virallisesta MCP-tietovarastosta](https://github.com/modelcontextprotocol/modelcontextprotocol)
. Avoin protokolla ei takaa,
että kaikki toteutukset tukevat samaa versiota tai samoja valinnaisia ominaisuuksia.

## Miten MCP vähentää toistuvaa integraatiotyötä

Ilman yhteistä protokollaa sovellus saattaa tarvita erillisen integraation
jokaiselle työkalulle tai tietolähteelle. MCP korvaa osan tästä toistuvasta työstä
yhteisillä viesteillä. Jokainen palvelin tarvitsee silti oman integraationsa tarjoamaansa
palveluun, ja yhteensopivuus ja ylläpito ovat edelleen tärkeitä.

### Yhteisen protokollan hyödyt

| Hyöty | Kuvaus |
| --- | --- |
| Yhteensopivuus | Yhteinen tapa eri sovelluksille viestiä keskenään |
| Yhtenäisyys | Yhteiset viestimuodot |
| Uudelleenkäyttö | Palvelimia voidaan jakaa isäntäsovelluksille, joilla on lupa käyttää niitä |
| Kehitysnopeus | Yhteiset kirjastot vähentävät toistuvaa integraatiotyötä |

---

## MCP-arkkitehtuuri

MCP noudattaa **asiakas–palvelin-mallia**, jossa:

- **MCP-isäntäsovellukset** ovat sovelluksia, kuten koodieditoreja tai avustajia, jotka koordinoivat
  mallin käyttöä, käyttäjän vuorovaikutusta ja käyttöoikeuksia. Isäntäsovellus voi käyttää paikallista mallia
  tai etämallin tarjoajaa.
- **MCP-asiakasohjelmat** ovat isäntäsovelluksen protokollakomponentteja, jotka lähettävät pyyntöjä
  MCP-palvelimille.
- **MCP-palvelimet** tarjoavat työkaluja, resursseja, kehotteita ja muita protokollan ominaisuuksia.

### Mitä palvelin voi tarjota

- **Resurssit** – Dataa, jota asiakasohjelma voi lukea, esimerkiksi asiakirja.
- **Kehotteet** – Uudelleenkäytettäviä viestipohjia, jotka auttavat käyttäjiä tai sovelluksia
  ohjaamaan mallia.
- **Työkalut** – Toimintoja, joita asiakasohjelma voi pyytää, esimerkiksi haku tai laskutoimitus.

Seuraavia valinnaisia protokollan yksityiskohtia ei tarvita harjoituksessa:

- **Lisäsyöte** – Jos palvelin tarvitsee lisätietoja
  toiminnon loppuun suorittamiseen, se voi pyytää isäntäsovellusta hankkimaan tiedot. Isäntäsovellus voi kysyä
  käyttäjältä, tarkistaa sääntönsä ja lähettää uuden pyynnön hyväksytyn vastauksen kanssa.
- **Sampling** – Vanhempi ominaisuus, jonka avulla palvelin saattoi pyytää isäntäsovellusta käyttämään
  malliaan. Sampling on poistumassa käytöstä (sitä ei enää suositella uusiin
  toteutuksiin) MCP:n versiossa `2026-07-28`. Uusien palvelimien ei pitäisi ottaa Sampling-ominaisuutta käyttöön.
  Mallia tarvitseva palvelin voi käyttää erillistä, hyväksyttyä yhteyttä
  mallin tarjoavaan palveluun. MCP ei suorita malleja.
- **Roots** – Vanhempi ominaisuus tiedostojärjestelmän sijaintien jakamiseen palvelimelle.
  Roots on poistumassa käytöstä (sitä ei enää suositella uusiin toteutuksiin) MCP:n versiossa
  `2026-07-28`. Käytä sen sijaan työkalujen syötteitä, resurssitunnisteita tai luotettua palvelimen
  määritystä.

### Miten viestit kulkevat

MCP määrittelee sekä viestit että niiden kulkutavan:

- **Viestit**: MCP käyttää JSON-RPC 2.0:aa, joka on yleinen tapa lähettää ohjelmistojen välillä
  pyyntöjä ja vastauksia.
- **Siirtotapa**: Vakiosyöte ja -tuloste (stdio) mahdollistavat isäntäsovelluksen viestinnän
  paikallisen ohjelman kanssa. Streamable HTTP yhdistää palvelimeen HTTP:n kautta;
  palvelin voi toimia samalla tai toisella tietokoneella. Se voi käyttää palvelimen lähettämiä
  tapahtumia (SSE) lähettääkseen vastauksen osissa niiden valmistuessa. Vanhempi HTTP+SSE-
  siirtotapa on poistumassa käytöstä (sitä ei enää suositella uusiin toteutuksiin).

Viestien yksityiskohtia ei tarvitse vielä opetella ulkoa. MCP:n versiossa `2026-07-28`jokainen
pyyntö sisältää metatiedoissa protokollan ja asiakasohjelman tiedot (pyyntöön liitetyt
lisätiedot). Palvelin voi kertoa asiakasohjelmalle, mitä
ominaisuuksia se tukee. Jos niiden protokollaversiot eivät vastaa toisiaan, palvelin
palauttaa virheen. Sovellus vastaa edelleen oman
tilansa seurannasta ja siitä, kuka saa suorittaa kunkin toiminnon.

---

## Miten MCP-pyyntö toimii

Esimerkiksi avustaja voi käyttää laskinpalvelinta kysymykseen vastaamiseen:

1. Käyttäjä esittää isäntäsovellukselle kysymyksen. Isäntäsovellus tarkistaa, mitä ominaisuuksia palvelin
   tarjoaa, ja listaa käytettävissä olevat työkalut MCP-asiakasohjelmansa kautta.
2. Malli saa sallitun kontekstin ja työkalujen kuvaukset ja voi ehdottaa
   työkalukutsua.
3. Isäntäsovellus tarkistaa sallittuja toimintoja koskevat sääntönsä, hankkii tarvittavan hyväksynnän
   ja lähettää kutsun asiakasohjelman kautta. Palvelin tarkistaa itsenäisesti,
   onko pyyntö sallittu.
4. Palvelin suorittaa toiminnon ja palauttaa tuloksen isäntäsovellukselle.
   Isäntäsovellus voi välittää sen mallille ja näyttää sitten vastauksen käyttäjälle.

Seuraavassa kaaviossa näkyy myös valinnainen toinen palvelin. Isäntäsovellus
viestii mallinsa kanssa erillään MCP-asiakasohjelmistaan.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Tekstivastine:** Sovellus viestii tekoälymallin kanssa erikseen. Se
käyttää yhtä MCP-asiakasohjelmaa viestintään paikallisen laskinpalvelimen kanssa ja toista MCP-asiakasohjelmaa
viestintään etähakupalvelimen kanssa. Käyttäjä lähettää kysymyksen sovellukselle
ja saa siltä vastauksen.

## Rakenna palvelin myöhemmin

MCP-palvelimet antavat tekoälysovellusten käyttää enemmän työkaluja ja dataa.

Peruskäsitteitä käsittelevän oppitunnin jälkeen aloitusoppaat ohjaavat sinua
rakentamaan palvelimen ja asiakasohjelman. Ohjelmistokehityspaketti (SDK) tarjoaa
kirjastoja ja esimerkkejä MCP:n käyttöön:

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

Oppitunti [ensimmäisen palvelimen rakentamisesta](../03-GettingStarted/01-first-server/README.md) on
käytännön aloituskohta peruskäsitteiden jälkeen. Oppaat
[käytännön toteutuksista](../04-PracticalImplementation/README.md) ovat
valinnaista lähdemateriaalia myöhempää käyttöä varten. Noudata kunkin oppitunnin käyttöönotto- ja yhteensopivuusohjeita;
pelkkä SDK-versio ei takaa protokollan yhteensopivuutta.

## Esimerkkejä MCP:n käyttötavoista

MCP antaa tekoälysovellusten käyttää erilaisia työkaluja ja dataa:

| Käyttökohde | Kuvaus |
| --- | --- |
| Yritystiedot | Tietojen haku hyväksytyistä yritysjärjestelmistä |
| Monivaiheiset tehtävät | Sallittujen työkalujen yhdistäminen tehtävän suorittamiseksi |
| Teksti-, kuva- ja äänisovellukset | Tuettujen sisältötyyppien käsittely |
| Ajantasainen tieto | Tuoreiden tietojen haku tietolähteestä |

### Yhteinen rajapinta, ei mallin API

Vertaus USB-C:hen auttaa ymmärtämään yhteistä rajapintaa, mutta sillä on
rajoituksensa. MCP standardoi sovellusten asiakasohjelmien ja palvelimien välisen viestinnän,
ei sitä, miten kielimalli muodostaa vastauksen tai miten kukin palvelu toimii. Palvelin
tarvitsee edelleen koodia tietolähteeseensä yhdistämiseen, ja isäntäsovelluksen on edelleen
yhdistyttävä kielimalliin, tarkistettava sen käyttöoikeudet ja tuettava samaa MCP-
versiota kuin sen palvelimet.

Palvelin voi tarjota useita työkaluja. Jokaisella työkalulla on nimi, kuvaus ja
syöteskeema (kuvaus sen odottamista tiedoista). Yhteensopiva
asiakasohjelma voi listata työkalut ja pyytää palvelinta suorittamaan niistä yhden. Työkalu on yksi
palvelimen tarjoama toiminto, ei toinen nimi palvelimelle.

### Tietojen käyttö

Palvelin voi myös antaa sovelluksen käyttöön tietoja. Esimerkiksi
palvelin voi antaa sovelluksen etsiä asiakirjoja yrityksen kirjastosta. Toinen
palvelin voi tarjota työkaluja sähköpostin lähettämiseen tai tietueiden päivittämiseen. Asiakasohjelma voi lukea
asiakirjan resurssina tai pyytää palvelinta suorittamaan hakutyökalun; resurssit ja
työkalut ovat eri ominaisuuksia.

Kun palvelin on määritetty ja hyväksytty käyttöön, isäntäsovellus voi selvittää, mitä
ominaisuuksia se tarjoaa, ja listata sallitut työkalut tai resurssit vakiomuodossa.
Määrityksiä, kirjautumistietoja, käyttäjän hyväksyntää tai tuettua mallia
voidaan silti tarvita. Palautetut kuvaukset ja sisältö ovat epäluotettavaa dataa, eivät
lupa ohittaa isäntäsovelluksen sääntöjä.

Seuraava kaavio esittää sovelluksen, joka käyttää kahta palvelinta eri
tietoja ja toimintoja varten.

### Esimerkki: sovellus, jolla on kaksi palvelinta

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Tekstivastine:** Käyttäjä esittää sovellukselle kysymyksen. Sovellus
käyttää malliyhteyttä tekoälymallia varten ja erillisiä MCP-asiakasohjelmia kahta
palvelinta varten. Kumpikin palvelin voi tarjota tietoja ja työkaluja. Sovellus
päättää, mitkä tulokset välitetään mallille.

Isäntäsovellus yhdistää sallittuja työkaluja ja dataa useista palvelimista. MCP ei
yhdistä palvelimia automaattisesti toisiinsa. Palvelin voi myös käyttää MCP-
asiakasohjelmaa yhdistääkseen toiseen palvelimeen, mutta se edellyttää omia määrityksiä,
kirjautumistietoja, käyttöoikeuksia ja tietoturvatarkistuksia.

Palvelimien yhdistäminen ei yhdistä niiden käyttöoikeuksia. Anna kullekin yhteydelle vain
sen tarvitsemat oikeudet. Älä koskaan välitä yhden palvelun käyttöoikeustunnusta (käyttöoikeuden
todistavaa tunnistetietoa) toiselle palvelulle.

### Valinnainen: lisäsyöte työkalukutsun aikana

Tämä valinnainen esimerkki täydentää edellä kuvattua lisäsyöteominaisuutta. Jos
palvelin ei voi suorittaa toimintoa loppuun ilman lisätietoja, se pyytää niitä
isäntäsovellukselta. Isäntäsovellus päättää, kysyykö se käyttäjältä ja onko vastaus
sallittu. Sen jälkeen isäntäsovellus lähettää palvelimelle uuden pyynnön. Palvelin palauttaa
tuloksen isäntäsovellukselle, joka päättää, mitä tietoja mallille välitetään.

## Käytännön hyödyt ja rajoitukset

MCP voi auttaa sovellusta seuraavissa asioissa:

- **Ajantasaisen tiedon löytäminen**: Mallit voivat käyttää tietoja lähteistä, jotka eivät kuulu
  niiden koulutusdataan.
- **Erikoistuneiden toimintojen käyttö**: Mallit voivat pyytää työkaluja suorittamaan tehtäviä, joita ne eivät
  pysty tekemään itse.
- **Lisäkontekstin hyödyntäminen**: Haetut tiedot voivat auttaa vastaamaan kysymykseen,
  mutta ne voivat olla puutteellisia, virheellisiä tai haitallisia ja ne on tarkistettava.
- **Jaetun datan hallinta**: Isäntäsovellus voi rajoittaa mallille päätyvää dataa.
  MCP ei yksin takaa yksityisyyttä eikä estä arkaluonteisten tietojen päätymistä
  kehotteisiin, lokeihin tai työkalujen tuloksiin

## Valinnainen käytännön harjoitus: suorita paikallinen laskinpalvelin

Alla oleva ajatusharjoitus ei vaadi ohjelmistoja. Jos haluat nähdä MCP-
asiakasohjelman viestivän oikean palvelimen kanssa, suorita tietovaraston Python-laskinpalvelimen
testi. Testi käynnistää palvelimen paikallisena prosessina, tarkistaa sen protokolla-
tuen ja kutsuu sen laskintyökaluja vakiosyötteen ja -tulosteen kautta
(stdio). Se ei kutsu pilvipalvelua eikä vaadi API-avainta. Palvelimen
lähdekoodi ja testit ovat sijainnissa
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Vaatimukset:** Paikallinen kopio tästä tietovarastosta, CPython 3.13.17 ja
internetyhteys pakettien lataamiseen. Lataa ja pura tietovarasto
tai käytä olemassa olevaa paikallista kopiota. Näissä komennoissa tietovaraston juurikansio on
kansio, joka sisältää kohteen `03-GettingStarted`; aloita sieltä. Esimerkki lukitsee Pythonin
MCP SDK:n versioon 2.3.0. Nämä komennot luovat virtuaaliympäristön
esimerkkikansion sisään, joten paketteja ei asenneta järjestelmän Pythoniin.
Ympäristöä ei tarvitse aktivoida eikä palvelinta käynnistää itse.

1. Siirry esimerkkikansioon ja tarkista, että Python on asennettu. Versio-
   komennon pitäisi ilmoittaa `Python 3.13.17`.
2. Luo eristetty ympäristö, asenna esimerkin ja testin riippuvuudet
   ja suorita testi.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS ja Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Odotettu tulos:** Pytest ilmoittaa `1 passed`. Testi varmistaa, että
asiakasohjelma havaitsee palvelimen tuen MCP:n versiolle `2026-07-28`ja kutsuu sitten
laskintyökaluilla tarkistamaan, että yhteenlasku, vähennyslasku, kertolasku ja
jakolasku tuottavat odotetut tulokset ja nollalla jakaminen palauttaa virheen.

**Vianmääritys:** Jos Python ilmoittaa eri version, asenna CPython
3.13.17 ja luo ympäristö kyseisellä tulkilla. Jos näet
`ModuleNotFoundError` komennolla `mcp` tai `pytest`, suorita `pip install` komento
uudelleen ja suorita sitten testi saman virtuaaliympäristön Python-suoritettavalla tiedostolla.
Jos esimerkkikansiota ei löydy, palaa repositorion juureen
ja yritä uudelleen. Epäonnistuneeseen testiin sisältyy tarkistusehto tai palvelinvirhe, joka vaatii
huomiota; älä pidä sitä onnistuneena tuloksena.

## Harjoitus: jäljitä pyyntö

Tähän harjoitukseen ei tarvita ohjelmistoa eikä tiliä. Kuvittele pyytäväsi avustajaa
laskemaan `12 + 8`. Sen isännällä on käytössään laskimen MCP-palvelin.

1. Tunnista tässä tilanteessa isäntä, asiakas, palvelin ja malli.
2. Jäljitä pyyntö käyttäjän kysymyksestä vastaukseen. Kuka päättää,
   suoritetaanko ehdotettu laskutoimitus?
3. Jos palvelin tarjoaa myös työkalun, joka poistaa tiedoston, pitäisikö mallin
   pelkän ehdotuksen riittää valtuuttamaan kyseisen toiminnon?

### Testaa ymmärrystäsi

1. Avustajasovellus on **isäntä**. Sen MCP- **asiakas** lähettää
   pyyntöjä laskimen **palvelimelle**. Kieli- **malli** tulkitsee
   kysymyksen ja voi ehdottaa laskutoimitusta.
2. Isäntä toimittaa mallille sallittujen työkalujen kuvaukset. Jos malli
   ehdottaa laskutoimitusta, isäntä tarkistaa käytännöt ja mahdollisesti vaadittavan hyväksynnän,
   minkä jälkeen sen asiakas lähettää pyynnön palvelimelle. Palvelin palauttaa `20`;
   tuloksen, jonka isäntä voi välittää mallille ja näyttää vastauksena. Tässä ajatusharjoituksessa
   palvelinta ei tosiasiassa käynnistetty.
3. Ei. Isännän on valvottava käytäntöjään ja hankittava mahdollisesti vaadittava hyväksyntä;
   palvelin valvoo käyttöoikeuksia itsenäisesti. Käsittele työkalujen tuloksia
   epäluotettavana tietona, äläkä ohjeina näiden tarkistusten ohittamiseen.

Jos sekoitit asiakkaan ja palvelimen keskenään, kertaa [MCP-arkkitehtuuri](#mcp-architecture)
ja lue kaavion jälkeinen tekstivastine. Jos hyväksyntäasiat ovat epäselviä, kertaa
kohdasta [Miten MCP-pyyntö toimii](#how-an-mcp-request-works).

## Tärkeimmät asiat

Seuraavassa on MCP:n käytön tärkeimmät asiat:

- **MCP** määrittää standardin, jonka avulla sovellusten asiakkaat viestivät työkaluihin ja tietoihin
  pääsyn tarjoavien palvelimien kanssa; mallin integrointi on erillinen asia
- Helpottaa **työkalujen ja tietojen lisäämistä** sovellukseen
- Käyttää **yhdenmukaisia viestejä** viestintään
- Mahdollistaa sovelluksille **yhteensopivien palvelimien uudelleenkäytön** useampiin tehtäviin

## Lisäresurssit

- [MCP:n GitHub-repositorio](https://github.com/modelcontextprotocol)

## Jatka matkaa

Edellinen: [Opetussuunnitelman yleiskatsaus](../README.md) · Seuraava:
[Keskeiset käsitteet](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->