# Microsoft Entra ID ja MCP-valtuutus

Tämä oppitunti perustuu [MCP-määrityksen versioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Paikallisissa Python-harjoituksissa käytetään Python-versiota **3.13.17**, `mcp` **2.3.0**, ja
`azure-identity` **1.27.0**. Suojatussa
[Java-esimerkissä](../mcp-oauth2-demo/README.md) käytetään Java-versiota **25.0.5.1+2**,
Spring AI:n versiota **2.1.0**, ja MCP Java SDK:n versiota **2.2.0**.

**Vaihe 3 · Keskitaso · Arvioitu kesto 60–120 minuuttia**, ilman asennusta,
latauksia ja pilvipalvelujen käyttöönottoa. Suorita ensin [Moduulin 02 tietoturvaosio](../../02-Security/README.md),
[yksinkertaisen todennuksen osio](../../03-GettingStarted/11-simple-auth/README.md),
ja [paikallinen OAuth-oppitunti](../mcp-oauth2-demo/README.md).

Microsoft Entra ID on identiteetintarjoaja. Se myöntää tunnuksia, jotka erikseen
määritetty MCP-palvelin voi vahvistaa; pelkkä sovelluksen rekisteröinti ei
suojaa päätepistettä.

Alla olevassa työnkulussa käytetään näitä termejä:

| Termi | Merkitys |
| --- | --- |
| Myöntäjä | Valtuutuspalvelin, joka myönsi tunnuksen |
| Kohdeyleisö | Resurssi, jolle tunnus on tarkoitettu |
| Käyttöoikeusalue tai rooli | Toimintoa varten pyydetty tai myönnetty käyttöoikeus |
| JWT | JSON Web Token eli JSON-verkkotunnus, joka sisältää allekirjoitettuja vaatimuksia, kuten myöntäjän ja kohdeyleisön |
| OIDC | OpenID Connect, OAuthiin perustuva identiteettikerros |
| SSRF | Palvelinpuolinen pyyntöjen väärentäminen, jossa palvelin saadaan hakemaan sisältöä tahattomasta kohteesta |
| PKCE | Proof Key for Code Exchange, joka sitoo valtuutuskoodin sen pyytäneeseen asiakkaaseen |
| CIMD | Client ID Metadata Documents eli asiakkaan rekisteröintitietojen julkaisutapa |
| DCR | Dynamic Client Registration eli dynaaminen asiakkaan rekisteröinti, vanhentunut rekisteröintimekanismi nykyisessä MCP-määrityksessä |

## Oppimistavoitteet

- Erota julkiset ja luottamukselliset OAuth-asiakkaat MCP-palvelimista.
- Suunnittele Entra-rekisteröinnit etäkäytettävää MCP-resurssia varten.
- Vahvista kohdeyleisö, myöntäjä, käyttöoikeusalueet ja sovellusroolit jokaisessa toiminnossa.
- Pidä MCP-valtuutus erillään Foundry-tunnistetiedoista.
- Testaa paikalliset valtuutusrajat ennen tunnistetiedoista riippuvaa käyttöönottoa.

## Roolit ja työnkulku

MCP-palvelin on suojattu resurssi. MCP-asiakas hankkii käyttöoikeustunnuksen
kyseistä resurssia varten. Entra ID on ulkoinen identiteetti- ja valtuutus-
palveluntarjoaja; malli ei ole mikään näistä osista.

Työpöytä- tai selainpohjainen sovellus on yleensä **julkinen asiakas**, riippumatta siitä, onko sen
MCP-palvelin paikallinen vai etäkäytettävä. Se ei voi turvallisesti säilyttää asiakassalaisuutta.
Suojattuja tunnistetietoja käyttävä taustapalvelu on **luottamuksellinen asiakas**. Palvelimen
sijainti ei yksin määritä asiakkaan tyyppiä.

Interaktiivisen HTTP-asiakkaan tapauksessa:

1. Lue palvelimen 401-haaste ja RFC 9728:n suojatun resurssin metatiedot.
2. Selvitä valittu valtuutuspalvelin vahvistettujen OAuth- ja/OIDC-metatietojen avulla.
3. Käytä ennalta rekisteröityä asiakasta tai CIMD:tä, jos palveluntarjoaja tukee sitä.
4. Pyydä valtuutuskoodia ja PKCE S256:ta, suojaa state-arvo ja käytä
   RFC 8707:n `resource` ilmaisinta tätä MCP-resurssia varten.
5. Vertaa ennen koodin lunastamista mahdollisen valtuutusvastauksen
   `iss` myöntäjää täsmälleen tallennettuun myöntäjään. Jos metatiedot ilmoittavat myöntäjän
   tuen, hylkää myös puuttuva `iss` myöntäjä.
6. Sisällytä sama resurssin ilmaisin tunnuspyyntöön.
7. Lähetä kohdeyleisöön sidottu käyttöoikeustunnus jokaisessa MCP-HTTP-pyynnössä.

Älä normalisoi valtuutusvastauksen myöntäjää ennen vertailua.
Tallenna tunnistetiedot niiden myöntäneen valtuutuspalvelimen mukaan, älä vain
palvelimen näyttönimen mukaan. DCR on vanhentunut; jos ylläpidät sitä yhteensopivuuden vuoksi,
käytä oikeaa `application_type` ja myöntäjään sidottua rekisteröintiä.

Entra-sovellusten rekisteröinnit ja tuetut tunnusparametrit riippuvat
vuokraajasta ja valitusta työnkulusta. Vahvista integraatio ajantasaisten
Entra- ja MCP-ohjeiden mukaisesti; älä väitä protokollanmukaisuutta vain siksi, että
yleiskäyttöinen OAuth bearer -tunnus toimii.

## Määritä etäresurssi harkiten

Rekisteröi resurssisovellus ja ota käyttöön tarkasti rajatut delegoidut
käyttöoikeudet sekä/tai sovellusroolit. Rekisteröi asiakas erikseen käyttäen
sopivaa julkista/tai luottamuksellista tyyppiä ja täsmällisiä uudelleenohjaus-URI-osoitteita. Käytä
vuokraajakohtaista luotettua myöntäjää, ellet ole nimenomaisesti toteuttanut ja
testannut usean vuokraajan luottamuskäytäntöä.

Resurssipalvelimen on vahvistettava JWT:n allekirjoitus myöntäjän
luotetuilla avaimilla sekä myöntäjä, odotettu kohdeyleisö, aikaleimavaatimukset ja työkalun edellyttämät käyttöoikeusalueet tai roolit.
Minkä tahansa tutun vuokraajan tunnuksen hyväksyminen ei
riitä. Käsittele avaimia välimuistissa turvallisesti ja tue kierrätystä. Älä poista allekirjoituksen
tai voimassaoloajan tarkistusta käytöstä, jos metatietojen haku epäonnistuu.

Julkaise oikeat suojatun resurssin metatiedot ja hyödyllinen haaste
MCP-sovelluksessasi tai yhdyskäytävässäsi. Pelkkä Entra-sovelluksen rekisteröinti
ei julkaise MCP-päätepisteesi RFC 9728 -metatietoja.

## Siirtotapa ja sovellustason suojaukset

Tarjoa etäkäytettävät päätepisteet HTTPS:n kautta. Paikallisessa HTTP-käytössä sido osoite `127.0.0.1` -osoitteeseen
ja vahvista Host- ja Origin-otsakkeet nimenomaisia sallittujen arvojen luetteloita vasten DNS:n
uudelleensidonnan torjumiseksi. Käsittele OAuth-/CIMD-metatietojen haku SSRF-riskinä, mukaan lukien
uudelleenohjausten ja DNS:n uudelleenratkaisun tarkistukset.

Älä välitä saapuvaa Foundry- tai Graph-tunnusta MCP:lle äläkä välitä MCP-tunnusta
muuttamattomana jatkopalveluun. Hanki erillinen valtuutettu jatkokäyttöön tarkoitettu
tunnistetieto. Jos toimit OAuth-välityspalvelimena, varmista kunkin asiakkaan käyttäjän suostumus
ennen jatkopalveluun suuntautuvaa työnkulkua; olemassa oleva jatkopalvelun suostumuseväste ei riitä.

MCP on tilaton: asiakkaan metatiedot eivät ole identiteetti. Kun sovellus tallentaa
tilaa pyyntöjen välillä, sido käyttöoikeus vahvistettuun kutsujaan ja tarkista
valtuutus uudelleen jokaisella käyttökerralla. Vaiheen 5 [tietoturvan tarkistuslista](../mcp-security/README.md)
käsittelee tunnisteita ja useita pyyntö- ja vastauskierroksia tarkemmin.

## Harjoittele valtuutusrajan käsittelyä

Käytä [OAuth-suojattua MCP-tervehdystä](../mcp-oauth2-demo/README.md) oppiaksesi metatiedoista,
resurssiin sidotuista tunnuksista, myöntäjän/ja kohdeyleisön valvonnasta sekä nykyaikaisista työkalukutsuista.
Sen prosessin sisäinen valtuutuspalvelin on paikallinen koneiden välisen viestinnän testirakenne,
**ei Entra ID**, eikä se toteuta selaimen PKCE:tä tai CIMD:tä.

Tässä [Foundry-sillassa](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
käytetään `DefaultAzureCredential` erillistä pilviyhteyttä varten ja paikallista aliohjelmaa varten
virallista nykyaikaista MCP-asiakasta. Sen testeissä Foundry-kutsut korvataan valevastauksilla
ja hyväksyntä- sekä siivousrajat testataan ilman tunnistetietoja.

Paikallinen harjoitus ei kata reaaliaikaista Entra-kirjautumista, vuokraajan suostumusta, ulkoista
valtuutuspalvelimen löytämistä eikä Azure-käyttöönottoa. Näitä varten tarvitaan
määritetty vuokraaja ja resurssit. Suorita nämä testit ennen kuin kuvailet
käyttöönottoa Entra ID:n suojaamaksi.

## Harjoitus

Kirjaa ylös suunniteltu myöntäjä, MCP-resurssin URI-osoite,/kohdeyleisö, delegoidut käyttöoikeusalueet tai
sovellusroolit, uudelleenohjaus-URI ja asiakkaan tyyppi. Testaa väärä myöntäjä, väärä
kohdeyleisö, vanhentunut tunnus, puuttuva käyttöoikeusalue, muuttuneet metatiedot ja evätty suostumus.
Älä koskaan liitä oikeita tunnuksia lähdekoodiin, muistikirjoihin, testiaineistoihin tai ilmoitustekstiin.

Tarkista tilanne paikallisesti katsomalla uudelleen OAuth-esimerkin `mvn clean verify` komentoa.
Sen testien pitäisi päättyä komentoon `BUILD SUCCESS` ja osoittaa resurssiin sidottu
valtuutus ilman Entra-vuokraajaa. Jos paikallinen tarkistus epäonnistuu, tutustu Mavenin
virheeseen ja OAuth-oppitunnin vianmääritysohjeisiin ennen jatkamista.

## Testaa ymmärryksesi

Valtuuttaako vuokraajasi kelvollinen tunnus automaattisesti kaikki MCP-työkalut?
Ei. Palvelimen on myös vahvistettava oikea kohdeyleisö ja tarkistettava kunkin toiminnon edellyttämät käyttöoikeusalueet
tai roolit. Paikallinen harjoitus ei vahvista
toimivaa Entra-käyttöönottoa.

## Lähteet

- [MCP-valtuutus](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP:n tietoturvan parhaat käytännöt](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Microsoftin identiteettialusta](https://learn.microsoft.com/entra/identity-platform/)
- [Foundryn Entra-todennus](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Mitä seuraavaksi

**Edellinen:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Seuraava:** [MCP-toteutusten testaaminen](../../03-GettingStarted/08-testing/README.md),
ja sen jälkeen käyttöönotto.
Palaa aiheeseen [Foundry-agentin integrointi](../mcp-foundry-agent-integration/README.md)
vaiheessa 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->