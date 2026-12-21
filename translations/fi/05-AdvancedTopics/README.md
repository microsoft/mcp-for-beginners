# MCP:n edistyneet aiheet

Tämä oppitunti perustuu versioon [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python-esimerkeissä käytetään versiota **3.13.17** ja virallista `mcp` SDK:ta **2.3.0**.
OAuth-esimerkissä käytetään Java-versiota **25.0.5.1+2**, Spring AI:n versiota **2.1.0**, ja MCP Java
SDK:ta **2.2.0**. Katso [suoritettavat esimerkit](./samples/README.md) kaikkien palveluntarjoajaversioiden osalta
sekä [OAuth-määritykset](./mcp-oauth2-demo/README.md) Maven- ja Spring Boot -versioille.

[![Edistynyt MCP: turvalliset, skaalautuvat ja multimodaaliset tekoälyagentit](../../../translated_images/fi/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Katso oppitunnin video valitsemalla kuva.

Tutustu multimodaaliseen integrointiin, skaalautuvuuteen, tietoturvaan ja yritystason
integrointiin Model Context Protocol ((MCP)) -sovelluksissa.

## Moduulin sijoittuminen kokonaisuuteen

Moduulien numerot eivät osoita, missä järjestyksessä kaikki oppitunnit tulisi lukea. Palaa tähän
hakemistoon ohjatun oppimispolun kahdessa kohdassa:

1. **Vaihe 3: valtuutus.** Suorita ensin [Moduulin 02 tietoturva](../02-Security/README.md)
   ja [yksinkertainen todennus](../03-GettingStarted/11-simple-auth/README.md).
   Käy sitten läpi [OAuth](./mcp-oauth2-demo/README.md) ja
   [Microsoft Entra ID](./mcp-security-entra/README.md)tässä järjestyksessä. Palaa sitten
   testaukseen [ja](../03-GettingStarted/08-testing/README.md) käyttöönottoon.
2. **Vaihe 5: edistyneet aiheet.** Kun olet suorittanut [Moduulin 09,](../09-CaseStudy/README.md),
   palaa tänne ja valitse muut tavoitteisiisi sopivat oppitunnit. Aloita aiheesta
   [integrointi](./mcp-integration/README.md)tai valitse aihe taulukosta.

OAuth- ja Entra-oppitunnit ovat keskitason oppimateriaalia; muut oppitunnit ovat edistyneitä.
Varaa arviolta **60–120 minuuttia oppituntia kohden**, asennusten, latausten
ja pilviresurssien käyttöönoton lisäksi. Hakemisto on navigointia varten, ei aikataulutettu oppitunti.

## Yleiskatsaus

Tutustu protokollan toimintaan paikallisten esimerkkien avulla ja arvioi sitten erikseen identiteetinhallinta,
palvelun saatavuus ja kapasiteetti ennen käyttöönottoa.

Suoritettavissa oppitunneissa käytetään nykyaikaista etsintää ja pyyntökohtaista metatietoa ilman
alustuskättelyä tai protokollaistuntoa. Vanhentuneet Roots- ja Sampling-esimerkit
on korvattu eksplisiittisellä kontekstilla ja suorilla palveluntarjoajakutsuilla.
Tasks on valinnainen laajennus, ei kokeellinen ydintoiminto.
Usean edestakaisen viestin pyyntö ((MRTR)) antaa palvelimen pyytää lisätietoja ja
asiakkaan yrittää toimintoa uudelleen vastauksen kanssa.

## Oppimistavoitteet

Tämän oppitunnin päätteeksi osaat:

- Toteuttaa multimodaalisia ominaisuuksia MCP-kehyksissä
- Suunnitella skaalautuvia MCP-arkkitehtuureja suuren kysynnän tilanteisiin
- Soveltaa MCP:n tietoturvaperiaatteiden mukaisia parhaita käytäntöjä
- Integroida MCP:n yritystason tekoälyjärjestelmiin ja -kehyksiin
- Optimoida suorituskykyä ja luotettavuutta tuotantoympäristöissä

## Oppitunnit ja esimerkkiprojektit

| Linkki | Otsikko | Kuvaus |
| ------ | ------- | ------------- |
| [5.1 Integrointi Azureen](./mcp-integration/README.md) | Integrointi Azureen | Opi integroimaan MCP-palvelimesi Azureen |
| [5.2 Multimodaalinen esimerkki](./mcp-multi-modality/README.md) | MCP:n multimodaaliset esimerkit | Esimerkkejä äänestä, kuvista ja multimodaalisista vastauksista |
| [5.3 MCP OAuth2 -esimerkki](./mcp-oauth2-demo/README.md) | OAuth2-demo | Paikallinen resurssisidonnainen valtuutus ja todelliset MCP-työkalut; Azure-käyttöönotto edellyttää erillistä määritystä ja validointia. |
| [5.4 Eksplisiittinen konteksti](./mcp-root-contexts/README.md) | Eksplisiittinen konteksti | Välitä konteksti argumenteissa, resurssien URI-tunnisteissa ja valtuutetuissa, palvelimen luomissa tunnisteissa |
| [5.5 Reititys](./mcp-routing/README.md) | Reititys | Tutustu erilaisiin reititystyyppeihin |
| [5.6 Mallin suora kutsuminen](./mcp-sampling/README.md) | Mallin suora kutsuminen | Korvaa vanhentunut Sampling rajatuilla, eksplisiittisesti määritetyillä palveluntarjoajakutsuilla |
| [5.7 Skaalaus](./mcp-scaling/README.md) | Skaalaus | Tutustu skaalaukseen |
| [5.8 Tietoturva](./mcp-security/README.md) | Tietoturva | Suojaa MCP-palvelimesi |
| [5.9 Verkkohaun esimerkki](./web-search-mcp/README.md) | MCP-verkkohaun | Pythonilla toteutettu MCP-palvelin ja -asiakas, joka integroituu SerpAPI:in reaaliaikaista verkko-, uutis- ja tuotehakua sekä kysymyksiin vastaamista varten. Esittelee usean työkalun orkestrointia, ulkoisten rajapintojen integrointia ja vankkaa virheenkäsittelyä. |
| [5.10 Reaaliaikainen suoratoisto](./mcp-realtimestreaming/README.md) | Suoratoisto | Reaaliaikaisesta tiedonsiirrosta on tullut olennainen osa nykymaailmaa, jossa tietoon perustuvat yritykset ja sovellukset tarvitsevat välitöntä pääsyä tietoihin voidakseen tehdä päätöksiä ajoissa. |
| [5.11 Reaaliaikainen verkkohaku](./mcp-realtimesearch/README.md) | Verkkohaku | Reaaliaikainen verkkohaku: miten MCP muuttaa reaaliaikaista verkkohakua tarjoamalla standardoidun tavan hallita kontekstia tekoälymallien, hakukoneiden ja sovellusten välillä. |
| [5.12 Entra ID -todennus Model Context Protocol -palvelimille](./mcp-security-entra/README.md) | Entra ID -todennus | Microsoft Entra ID tarjoaa vankan pilvipohjaisen identiteetin- ja käyttöoikeuksien hallintaratkaisun, joka auttaa varmistamaan, että vain valtuutetut käyttäjät ja sovellukset voivat käyttää MCP-palvelintasi. |
| [5.13 Microsoft Foundry -agentti-integraatio](./mcp-foundry-agent-integration/README.md) | Microsoft Foundry -integraatio | Opi integroimaan Model Context Protocol -palvelimia Microsoft Foundry -agentteihin, jotta voit hyödyntää tehokasta työkalujen orkestrointia ja yritystason tekoälyominaisuuksia standardoitujen ulkoisten tietolähteiden yhteyksien avulla. |
| [5.14 Kontekstin suunnittelu](./mcp-contextengineering/README.md) | Kontekstin suunnittelu | Tutustu MCP-palvelimien kontekstin suunnittelutekniikoiden tarjoamiin tulevaisuuden mahdollisuuksiin, kuten kontekstin optimointiin, dynaamiseen kontekstinhallintaan ja tehokkaan kehotetekniikan strategioihin MCP-kehyksissä. |
| [5.15 MCP:n mukautettu siirtotapa](./mcp-transport/README.md) | Mukautettu siirtotapa | Opi toteuttamaan mukautettuja siirtomekanismeja erikoistuneisiin MCP-viestintätilanteisiin. |
| [5.16 Protokollan ominaisuudet perusteellisesti](./mcp-protocol-features/README.md) | Protokollan ominaisuudet | Opi edistyneiden protokollaominaisuuksien käyttö: edistymisilmoitukset, pyyntöjen peruutus, resurssimallit ja virheenkäsittelymallit. |
| [5.17 Vastakkaisasetelmaan perustuva monen agentin päättely](./mcp-adversarial-agents/README.md) | Vastakkaisasetelmaan perustuvat agentit | Käytä kahta vastakkaisia näkemyksiä edustavaa agenttia, joilla on yhteinen MCP-työkalujoukko. Näin voit havaita hallusinaatioita, tuoda esiin poikkeustilanteita ja tuottaa paremmin kalibroituja tuloksia jäsennellyn väittelyn avulla. |
| [5.18 Isännöity agentti Foundry Toolboxin kanssa](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Valinnainen – vaatii pilvipalvelun.** Rakenna isännöity Python- tai .NET-agentti, joka saa työkalunsa Microsoft Foundry Toolboxista. Pyydä käyttäjältä hyväksyntä ennen hyväksyntää vaativien työkalujen käyttöä, lukitse Toolbox-versiot ja käytä työkaluhakua. Edellyttää Azurea (maksulliset resurssit). |
| [5.19 Beta-laajennukset](./mcp-beta-extensions/README.md) | Laajennukset | **Valinnainen.** Vertaa Skills-, Server Cards- ja Events-ominaisuuksia elinkaarivaiheen ja päivämäärän mukaan ja suorita sitten paikallinen Events-testitoteutus kyselytilassa. Mikään näistä ei ole pakollinen ydintoiminto. |
| [5.20 Tasks-laajennus: palauta tehtävä, älä lupausta](./mcp-tasks/README.md) | Laajennukset | Neuvottele Beta Tasks -laajennuksen käytöstä ja palauta pitkäkestoista työkalukutsua varten pysyvä tehtävätunniste. Tämän jälkeen voit kysellä tilaa ja antaa syötteitä `tasks/update`, peruuttaa tehtävän ja jatkaa sitä uudelleenkäynnistyksen jälkeen. Tasks ei ole käytössä ilman erillistä käyttöönottoa. |
| [5.21 Yhdyskäytävän käytäntö: valtuuta pyyntö, jonka yhdyskäytävä todella välittää eteenpäin](./mcp-gateway-policy/README.md) | Yhdyskäytävät | Tarkista reititys ja `Mcp-Param-*` otsakkeet suhteessa runkoon, valtuuta tunnuksen perusteella, korota vaadittavia käyttöoikeuksia, välitä W3C-jäljityskonteksti ja yritä kadonneita kirjoituksia turvallisesti uudelleen. Python ja TypeScript sekä valinnainen APIM-käytäntö. |
| [5.22 Yritystason todennus: kuka myönsi tämän tunnuksen ja kenelle?](./mcp-enterprise-auth/README.md) | Yritystason valtuutus (valinnainen) | Vertaa käyttäjän delegointia, asiakastunnistetietoja ja Enterprise-Managed Authorization ID-JAG -vaihtoa myöntäjän ja kohdeyleisön mukaan käyttämällä vain paikallisia myöntäjiä. Python, TypeScript. |
## Suorittaminen ja validointi

Avaa paikallisia Python-esimerkkejä varten PowerShell hakemistossa `05-AdvancedTopics` ja
luo ja aktivoi virtuaaliympäristö:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Asiakas tulostaa valitun protokollan, työkalut, resurssin ja rajatun
havaintotuloksen. Testikomento ilmoittaa hyväksyttyjen ja hylättyjen testien/yhteenvedon. Jos
PowerShellin käytäntö estää aktivoinnin, käytä komentoa `.\.venv\Scripts\python.exe`
komennon sijasta `python` jokaisessa komennossa. Jos riippuvuutta ei voi asentaa,
tarkista Python-versiosi ja paketin virheilmoitus ennen uudelleenyritystä.

Windowsissa Python 3.13.14:llä stdio-asiakas ja offline-muistikirja
aikakatkaistiin etsinnän aikana ilman `PYTHONUNBUFFERED=1`-asetusta; sen asettaminen näytetyllä tavalla mahdollisti
molempien suorittamisen. Perimmäinen syy ei ole tiedossa, ja tämä kiertotapa voi toimia
eri tavoin Python 3.13.17:llä. Jos etsintä aikakatkaistaan edelleen, käytä
prosessinsisäistä jonoharjoitusta ja ilmoita virheestä sen sijaan, että pitäisit sitä
onnistuneena suorituksena.

Esimerkkien [hakemistossa](./samples/README.md) on kunkin oppitunnin suoritettava lähdekoodi.
Testeissä käytetään oikeita virallisia MCP-asiakkaita ja pilvipalveluiden/palveluntarjoajarajat on jäljitelty.
Offline-muistikirja [ei](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
vaadi pilvipalvelun tunnistetietoja. Agentti-integrointia varten käytä Python-siltaa
ja offline-protokollaharjoitusta.

**VAHVISTAMATON:** Azure Liven,/Foundryn, ulkoisten identiteetintarjoajien, SerpAPI:n
ja välittäjän käyttöönottoa ei ole testattu tässä, koska tarvittavia resursseja
ja tunnistetietoja ei ollut saatavilla. Kuormitusominaisuuksia ei ole mitattu;
mittaa ne omassa käyttöympäristössäsi.
Synteettinen paikallinen data on merkitty selvästi, eikä sitä
koskaan käytetä tuotantoympäristön vararatkaisuna. Paikalliset HTTP-esimerkit, joissa käytetään aritmetiikkaa, eivät ole suojattuja käyttöönottoja;
käytä OAuth-esimerkkiä suojattuun siirtotapaan ja tarkista nykyiset
[valtuutusta koskevat](./mcp-security/README.md) vaatimukset.

## Lisäviitteet

Katso ajantasaisimmat tiedot MCP:n edistyneistä aiheista seuraavista lähteistä:

- [MCP-dokumentaatio](https://modelcontextprotocol.io/)
- [MCP-määritys (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHub-arkisto](https://github.com/modelcontextprotocol)
- [Open Worldwide Application Security Projectin ((OWASP)) riskit][owasp] -
  Tietoturvariskit ja niiden lieventäminen
- [Sherpan tietoturvatyöpaja](https://azure-samples.github.io/sherpa/) -
  Käytännön tietoturvakoulutus

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Keskeiset opit

- MCP:n multimodaaliset toteutukset laajentavat tekoälyn kykyjä tekstinkäsittelyn ulkopuolelle
- Skaalaa yrityskäyttöönottoja mitatun vaaka- ja pystyskaalauksen avulla
- Kattavat tietoturvatoimet suojaavat tietoja ja varmistavat asianmukaisen käyttöoikeuksien hallinnan
- Integroi Azure OpenAI ja Microsoft Foundry eksplisiittisten rajapintojen kautta
- Optimoi arkkitehtuuria ja hallitse resursseja harkitusti

## Harjoitus

Suunnittele yritystason MCP-toteutus tiettyä käyttötapausta varten:

1. Tunnista käyttötapauksesi multimodaaliset vaatimukset
2. Kuvaile arkaluonteisten tietojen suojaamiseen tarvittavat tietoturvakontrollit
3. Suunnittele skaalautuva arkkitehtuuri, joka pystyy käsittelemään vaihtelevaa kuormitusta
4. Suunnittele integrointikohdat yritystason tekoälyjärjestelmiin
5. Dokumentoi mahdolliset suorituskyvyn pullonkaulat ja niiden lieventämisstrategiat

## Lisäresurssit

- [Azure OpenAI -dokumentaatio](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Microsoft Foundryn dokumentaatio](https://learn.microsoft.com/azure/foundry/)

---

## Mitä seuraavaksi

Aloita vaiheessa 3 aiheesta [OAuth](./mcp-oauth2-demo/README.md). Vaiheessa 5
aloita aiheesta [integrointi](./mcp-integration/README.md) tai valitse edistynyt aihe oppituntitaulukosta
Kun olet suorittanut valitsemasi aiheet, jatka kohtaan
[yhteisön kontribuutiot](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->