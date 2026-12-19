# Sisällön turvallisuuslaskuri

Tässä oppitunnissa käytetään versiota [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Käytä Java 25 LTS:ää (Temurin 25.0.5.1+2), Maven 3.9.16:ta, Spring Boot 4.1.2:ta ja
LangChain4j 1.24.1:tä. MCP-asiakas valitsee nimenomaisesti `2026-07-28`, ilman
vanhaa vararatkaisua.

Tämä on edistynyt, valinnainen osa
[käytännön toteutusoppitunnista](../../../README.md), johon kannattaa varata 60–120
minuuttia asennuksen, latausten ja pilviresurssien käyttöönoton lisäksi. Sinun tulisi
osata Javaa, HTTP MCP -palvelimen käynnistäminen ja ympäristömuuttujien käyttö.
Offline-testit eivät tarvitse Azure-resursseja; verkkoharjoitus tarvitsee Microsoft
Foundry -mallin käyttöönoton, Azure Content Safety -resurssin ja käynnissä olevan
laskinpalvelimen. Pilvipalveluista voi aiheutua maksuja.

Seuraat kehotteen kulkua tarkistuksen, mallin ja laskintyökalun kautta ja
selvität, mitkä tarkistukset eivät korvaa tunnistautumista tai käyttöoikeuksien tarkistamista.
LangChain4j on Java-kirjasto, joka yhdistää mallin MCP-asiakkaaseen. Päätepiste
on osoite, jonka avulla sovellus ottaa yhteyden palveluun. Mallin
käyttöönotto tarkoittaa mallia, joka on saatavilla palvelun päätepisteessä.

## Järjestelmäarkkitehtuuri

Tässä projektissa esitellään verkkosovellus, joka tarkistaa sisällön turvallisuuden ennen käyttäjän kehotteiden välittämistä laskinpalvelulle Model Context Protocolin kautta (MCP).

![Sekvenssikaavio, joka näyttää kehotteen tarkistuksen, laskinkutsut ja vastauksen tarkistuksen.](../../../../../../translated_images/fi/plant.b079fed84e945b7c.webp)

Kaavion ”Näytä varoitus” -vaihe on puutteellinen, jos vastaus ei ole turvallinen:
näytettävä turvallisuusanalyysi sisältää myös merkityn vastaustekstin.

### Näin se toimii

1. **Käyttäjän syöte**: Käyttäjä syöttää laskentakehotteen verkkokäyttöliittymään
2. **Sisällön turvallisuuden tarkistus (Syöte)**: Kehote analysoidaan Azure Content Safety -rajapinnan avulla
3. **Turvallisuuspäätös (Syöte)**:
   - Jos sisältö on turvallista (vakavuusasteen < ollessa alle 2 kaikissa luokissa), se siirtyy laskimelle
   - Jos sisältö merkitään mahdollisesti haitalliseksi, käsittely pysähtyy ja käyttäjälle näytetään varoitus
4. **Laskinintegraatio**: LangChain4j käsittelee turvallisen sisällön ja viestii MCP-laskinpalvelimen kanssa
5. **Sisällön turvallisuuden tarkistus (Tuloste)**: Botin vastaus analysoidaan Azure Content Safety -rajapinnan avulla
6. **Turvallisuuspäätös (Tuloste)**:
   - Jos botin vastaus on turvallinen, se näytetään käyttäjälle
   - Jos botin vastaus merkitään mahdollisesti haitalliseksi, vastauskentässä
     näytetään varoitus, mutta näytettävä turvallisuusanalyysi sisältää edelleen
     merkityn vastaustekstin
7. **Vastaus**: Tulokset (jos turvallisia) näytetään käyttäjälle molempien turvallisuusanalyysien kanssa

## Model Context Protocolin käyttö laskinpalvelujen kanssa

Tässä projektissa esitellään Model Context Protocolin käyttöä (MCP) laskinpalvelujen kutsumiseen LangChain4j:stä. Toteutuksessa käytetään paikallista MCP-palvelinta, joka toimii portissa 8080 ja tarjoaa laskintoimintoja.

### Azure Content Safetyn määrittäminen

Ennen sisällön turvallisuustoimintojen käyttöä sinun on luotava Azure Content Safety -palveluresurssi:

1. Kirjaudu sisään [Azure-portaaliin](https://portal.azure.com)
2. Valitse ”Luo resurssi” ja hae ”Content Safety”
3. Valitse ”Content Safety” ja napsauta ”Luo”
4. Anna resurssille yksilöllinen nimi
5. Valitse tilauksesi ja resurssiryhmäsi (tai luo uusi)
6. Valitse tuettu alue (tarkista [alueiden saatavuus](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) lisätietoja varten)
7. Valitse sopiva hinnoittelutaso
8. Ota resurssi käyttöön napsauttamalla ”Luo”
9. Kun käyttöönotto on valmis, napsauta ”Siirry resurssiin”
10. Valitse vasemmasta ruudusta ”Resurssien hallinta” -osion alta ”Avaimet ja päätepiste”
11. Kopioi jompikumpi avaimista sekä päätepisteen URL-osoite seuraavaa vaihetta varten

### Ympäristömuuttujien määrittäminen

Aseta Microsoft Foundry -mallin päätepiste, API-avain ja olemassa olevan
käyttöönoton nimi sovelluksen käynnistävässä päätteessä. Seuraava
esimerkki on PowerShellille; korvaa paikkamerkit paikallisesti äläkä koskaan tallenna avaimia versionhallintaan:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

POSIX-komentotulkissa käytä `export` sen sijaan:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Määritä sisällön turvallisuustoimintoja varten:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Sovellus tarvitsee kelvolliset tunnistetiedot. Puuttuvien Content Safety -asetusten
tilalle käytetään paikkamerkkien arvoja, joilla ei voi todentautua; puuttuva
mallin päätepiste estää myös käynnistyksen. Älä liitä salaisuuksia kehotteisiin tai
jaa niitä sisältävää päätteen tulostetta.

### Käynnistä MCP-laskinpalvelin

Avaa toinen pääte ja seuraa ohjeita
[Java-laskinpalvelimen](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
koontiin ja käynnistämiseen osoitteessa localhost:8080. Pidä palvelin käynnissä sovelluksen käytön ajan.
Asiakas muodostaa yhteyden osoitteeseen `http://127.0.0.1:8080/mcp` Streamable
HTTP:n kautta.

## Projektin kuvaus

Tässä projektissa esitellään Model Context Protocolin (MCP:n) integrointia LangChain4j:hin laskinpalvelujen kutsumista varten. Keskeisiä ominaisuuksia ovat:

- MCP:n käyttö yhteyden muodostamiseen laskinpalveluun peruslaskutoimituksia varten
- Kaksitasoinen sisällön turvallisuuden tarkistus sekä käyttäjän kehotteille että botin vastauksille
- Käyttöönotetun Microsoft Foundry -mallin integrointi LangChain4j:n kautta
- Streamable HTTP -siirtotavan käyttö MCP:lle (LangChain4j `StreamableHttpMcpTransport`)
- Toteutettu Java 25 LTS:llä, Spring Boot 4.1.2:lla ja LangChain4j 1.24.1:llä

## Koonti ja testaus

```powershell
mvn clean verify
```

Suorita tämä hakemistosta `04-PracticalImplementation/samples/java/containerapp` ja
odota Mavenin tulosteeksi `BUILD SUCCESS`. Jos Mavenia tai Javaa ei löydy, tarkista
asennetut versiot ja pääte `PATH`; jos riippuvuuksien lataaminen epäonnistuu, tarkista
yhteys pakettivarastoon ja yritä uudelleen virheen syyn selvittämisen jälkeen.

Offline-testit käynnistävät paikallisen testipalvelimen ja tarkistavat, että MCP-asiakas voi
etsiä, luetella ja kutsua työkaluja vaaditun version ja HTTP-otsakkeiden avulla.
Muissa testeissä malli ja Content Safety -palvelut korvataan testivastineilla,
jotta syötteen ja tulosteen tarkistukset voidaan testata ilman Azurea. Laskimen
työkaluluettelo on kiinteä; asiakas ei tilaa työkaluluettelon muutoksia.

Microsoft Entra ID on Microsoftin identiteetin- ja käyttöoikeuksien hallintapalvelu.
Content Safetyn, Microsoft Foundry -mallin, Entra ID:n ja Azuren käyttöönoton
reaaliaikainen käyttö vaatii erilliset tunnistetiedot, ja ne on tarkistettava erikseen.
Verkkosovellus kuuntelee oletusarvoisesti osoitteessa `127.0.0.1` ; tarkista todennus ja
HTTP-suojaukset ennen kuin asetat sen saataville oman koneesi ulkopuolelle.

## Content Safety -integraatio

Projekti tarkistaa sekä käyttäjän syötteet että järjestelmän vastaukset:

1. **Syötteen tarkistus**: Kaikki käyttäjän kehotteet analysoidaan haitallisten sisältöluokkien, kuten vihapuheen, väkivallan, itsensä vahingoittamisen ja seksuaalisen sisällön, varalta ennen käsittelyä.

2. **Tulosteen tarkistus**: Järjestelmä tarkistaa luodut vastaukset käyttämällä
   samoja sisällön turvallisuussuodattimia. Analyysissä näytetään tarkistettu teksti,
   myös merkityt vastaukset.

Tarkistus vähentää riskiä, mutta ei takaa, että kaikki haitallinen sisältö
havaitaan. Tarkista palvelun luokat ja kynnysarvot käyttötarkoitustasi varten.

## Verkkoasiakas

Sovelluksessa on helppokäyttöinen verkkokäyttöliittymä, jonka avulla käyttäjät voivat käyttää sisällön turvallisuuslaskuria:

### Verkkokäyttöliittymän ominaisuudet

- Yksinkertainen ja selkeä lomake laskentakehotteiden syöttämiseen
- Kaksitasoinen sisällön turvallisuuden tarkistus (syötteelle ja tulosteelle)
- Kehotteen ja vastauksen turvallisuudesta annettava reaaliaikainen palaute
- Värikoodatut turvallisuusilmaisimet tulkinnan helpottamiseksi
- Selkeä ja mukautuva ulkoasu, joka toimii eri laitteilla
- Esimerkkejä turvallisista kehotteista käyttäjien ohjaamiseksi

### Verkkoasiakkaan käyttö

1. Käynnistä sovellus:
   ```sh
   mvn spring-boot:run
   ```

2. Avaa selain ja siirry osoitteeseen `http://localhost:8087`

3. Kirjoita laskentakehote sille varattuun tekstikenttään (esim. ”Laske lukujen 24,5 ja 17,3 summa”)

4. Käsittele pyyntösi napsauttamalla ”Lähetä”

5. Tarkastele tuloksia, joihin sisältyvät:
   - Kehotteen sisällön turvallisuusanalyysi
   - Laskutoimituksen tulos (jos kehote oli turvallinen)
   - Botin vastauksen sisällön turvallisuusanalyysi
   - Turvallisuusvaroitukset, jos syöte tai tuloste merkittiin

Edellä olevan esimerkin onnistuneessa vastauksessa tuloksen pitäisi olla `41.8`
sekä molemmat turvallisuusanalyysit. Mallin sanamuoto voi vaihdella. Jos käynnistys epäonnistuu,
tarkista ympäristömuuttujat ja varmista, että laskin kuuntelee
portissa 8080. Jos tarkistus tai mallikutsut epäonnistuvat, tarkista asianomainen päätepiste,
käyttöönotto, tunnistetiedot ja palvelun käyttöoikeudet; älä julkaise tunnistetietoja
virheiden jakamisen yhteydessä. Pysäytä molemmat paikalliset prosessit painamalla Ctrl+C kummassakin päätteessä.
Poista harjoitusta varten luodut pilviresurssit, kun olet valmis.

## Tarkista ja jatka

**Tarkista:** Tarkoittaako syötteen tarkistuksen läpäiseminen sitä, että luotu vastaus on turvallinen
tai että käyttäjä saa kutsua työkalua? Ei. Sovellus tarkistaa
vastauksen erikseen, eikä tarkistus anna käyttöoikeuksia tai takaa
turvallisuutta.

Sovellus tarkistaa kehotteen, kutsuu hyväksytyn syötteen kohdalla mallia ja laskinta
ja tarkistaa vastauksen. Esimerkki on paikallinen demonstraatio, ei
tuotantokäyttöön tarkoitettu tietoturvaraja.
Palaa takaisin [oppitunnin harjoitukseen](../../../README.md#exercise) tai jatka kohtaan
[parhaat käytännöt](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->