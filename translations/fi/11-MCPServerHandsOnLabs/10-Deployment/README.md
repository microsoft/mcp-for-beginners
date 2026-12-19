# Käyttöönoton strategiat

Tämä oppitunti käsittelee [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä CPythonia **3.13.17**, **mcp 2.3.0**, ja valinnaista Inspectoria **2.18.0**.
Tässä vaiheessa paketoidaan [jaettu paikallinen sovellus](../solution/README.md), minkä jälkeen
määritellään erillinen etäkäyttöönoton hyväksymisharjoitus.
Varaa 45–90 minuuttia, asennusaikaa ja resurssien käyttöönottoaikaa lukuun ottamatta. Lue ensin
[testausohjeet](../08-Testing/README.md) . Valinnaisen levykuvan rakentaminen edellyttää
Dockeria; tietokannan todellinen käyttö edellyttää laboratoriotyötä 04. Etäkäyttöönotto on suunnitteluun liittyvä
harjoitus, joka vaatii lisätoteutusta ja hyväksyttyjä Azure-resursseja.

## Oppimistavoitteet

- Paketoi palvelin monivaiheisella konttirakennelmalla.
- Suunnittele Azure Container Apps -käyttöönotto suojatulla verkkoyhteydellä.
- Määritä PostgreSQL:n saatavuus ja palautus.
- Suunnittele käyttöönottoputket ja etenemisportit.
- Skaalaa mitattujen resurssirajojen perusteella.
- Valvo käyttöönottoja ja harjoittele palautusta aiempaan versioon.

## Paketoi stdio-sovellus

Lue tiedostot [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) ja
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Koonti käyttää CPython 3.13.17:ää,
asentaa suorat riippuvuudet lukituilla versioilla koontivaiheen virtuaaliympäristöön
ja kopioi vain ajonaikaiset lähdetiedostot ei-root-käyttäjän lopulliseen levykuvaan. Se jättää pois `.env`,
testitiedostot, välimuistit ja paikallisen virtuaaliympäristön.

Suorita komennot `solution`, koneella, johon olet päättänyt asentaa Dockerin:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Toinen komento käynnistää stdio-prosessin, joka odottaa MCP-asiakasta. Se ei
avaa porttia eikä luo HTTP-palvelua. Pyydä yhteensopivaa isäntää käynnistämään se
`docker run --rm --interactive` ympäristömuuttujien välityksellä tai syötä sille pyyntöjä
testiasiakkaan kautta. Älä käytä pseudo-TTY:tä, sillä se voi rikkoa stdio-kehystyksen.

Tietokantareitin on oltava saavutettavissa **kontista**; Kontti
`localhost` ei ole isännän PostgreSQL-kuuntelija. Käytä hyväksyttyä yksityistä
yhteyttä ja asianmukaisia TLS-asetuksia. Älä avaa jaettua tietokantaa
kaikissa verkkoliitännöissä vain saadaksesi esimerkin muodostamaan yhteyden.

Sales-/skeeman/terveystarkistustyökalut eivät tarvitse palveluntarjoajan tunnistetietoja. Kontin
haku edellyttää lisäksi hyväksyttyä ei-vuorovaikutteista Entra-tunnistautumistietoa tai
hallittua identiteettiä soveltuvassa isännässä. Kehittäjän isäntäkoneen Azure CLI -kirjautuminen
ei siirry automaattisesti levykuvaan. Älä koskaan sisällytä tunnistetietoja levykuvakerroksiin.

Rakenna kontti, suorita se ja tarkista se omassa ympäristössäsi. Syntaktisesti kelvollinen
Dockerfile ei todista, että peruslevykuva, binääriset wheel-paketit tai kontin verkkoyhteys
toimivat kaikilla alustoilla.

## Suunnittele etäkäyttöönotto Container Appsissa

Azure Container Apps edellyttää ingress-yhteyttä/kuuntelevaa työkuormaa; stdio-prosessi
ei ole verkkopalvelin. Älä ota tätä levykuvaa käyttöön julkisen ingressin takana ja
väitä sitä toimivaksi MCP-päätepisteeksi. **Ingress** on reitti, jota pitkin verkkopyynnöt
saapuvat palveluun; **kuuntelija** vastaanottaa nämä pyynnöt portissa.

Toteuta ja testaa etälaajennusharjoitusta varten ensin
[HTTP-valtuutuksen rajaus](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Käytä virallisen SDK:n nykyistä tilatonta Streamable HTTP -sovellusta ja pyyntökohtaista
identiteettiä. Jätä valtuutuksen metatiedot julkisiksi vaatimusten mukaisesti ja suojaa työkalureitit.
Tarkista Host- ja/Origin-otsakkeet asianmukaisessa kerroksessa. Älä käytä yhteyden
kiinnittyvyyttä, istuntoevästettä tai instanssinlaajuista vuokraajatunnistetta valtuuden välittämiseen.

Hyväksyttyjen Azure-työkalujen ja tarkistetun infrastruktuurimallin avulla:

1. Valitse haluttu tilaus,/resurssiryhmä, alue, yksityinen verkko,
   rekisteri ja budjetti. Tarkista ehdotetut muutokset ennen resurssien luomista.
1. Rakenna/ja tarkista todennetun HTTP-laajennuksen levykuva; kirjaa sen muuttumaton
   tiiviste, riippuvuuksien ratkaisu, lähdekoodiversio ja protokollaa koskevat todisteet.
1. Ota PostgreSQL Flexible Server käyttöön yksityisellä yhteydellä ja TLS:llä,
   ota käyttöön hyväksytty pgvector-laajennuksen versio ja erota resurssien määrityksen,
   tietojen sisäänluvun ja vain luku -ajonaikaiset identiteetit.
1. Määritä hallittu identiteetti Azure OpenAI -käyttöä varten ja salaisuuksien viittaukset
   muita tarvittavia tunnistetietoja varten. Älä tallenna yhteysmerkkijonoja lähdekoodivarastoon.
1. Määritä Container Apps -kuuntelijan/kohdeportti ja eksplisiittinen ingress-käytäntö,
   pyyntöjen aikakatkaisut, resurssirajat ja valtuutuspalvelimen metatiedot.
1. Ota palvelu käyttöön rajoitetussa testiympäristössä ja suorita protokolla-, token-,
   Origin- ja/Host-, vuokraajaeristys-, peruutus- ja riippuvuushäiriötestit.
1. Siirry seuraavaan ympäristöön vasta, kun nämä tarkistukset on läpäisty; säilytä edellisen levykuvan/asetukset
   palautusta varten. Poista harjoituksen tarpeettomat resurssit hyväksytyn menettelyn mukaisesti.

Nämä ovat ylläpitäjän ohjaamia tehtäviä, eivät suoritettavia resurssien käyttöönottokomentoja tai
tuotantovalmiita infrastruktuurimalleja. Oletusarvoiset laboratoriotestit eivät luo
Azure-resursseja tai maksullista käyttöönottoa.

## Rajaa skaalaus ja varmista saatavuus

Laske mahdollisten yhteyksien kokonaismäärä kertomalla **replikoiden määrä yhteyspoolin enimmäiskoolla**,
ja jättämällä tilaa ylläpidolle, migraatioille ja tietojen sisäänluvulle. Skaalaa mitatun
samanaikaisen työmäärän, poolin odotusajan, viiveen ja palveluntarjoajan kiintiön perusteella, älä pelkän suorittimen
käytön mukaan. Vältä uudelleenyritysmyrskyjä palveluntarjoajan rajoituksen tai tietokannan vikasietoisuuden vaihdon jälkeen.

Ota käyttöön organisaation edellyttämä PostgreSQL:n korkea käytettävyys ((HA),),
palautus tiettyyn ajankohtaan,
ylläpitoikkuna ja varmuuskopioiden säilytys. Testaa palautus ja vikasietoisuuden vaihto
todellisella palvelutasolla; korkea käytettävyys ei takaa sovelluksen
toiminnan oikeellisuutta. Vain luku -sovellustransaktiotkin tarvitsevat turvalliset uudelleenyritys- ja
peruutuskäytännöt.

## Määritä käyttöönottoputki

Asenna sovellus jatkuvan integraation (CI) avulla,/testaa se, jäsennä SQL-/asetukset, rakenna ja tarkista
levykuva ja julkaise muuttumaton artefakti. Pidä käyttöönotto suojatussa vaiheessa, jossa on
nimenomainen ympäristön hyväksyntä, rajattu identiteetti ja palautuskriteerit.
Älä välitä suojattuja salaisuuksia epäluotettua koodia suorittaville töille.

Seuraa käyttöönoton jälkeen työkalujen virheosuutta, p95-viivettä, tietokantapoolin odotusaikaa,
palveluntarjoajan rajoituksia ja kaupan eristyksen estoja. Tarkista protokollaversio
uudelleen varsinaisessa ingressissä; paikallinen SDK-testi ei osoita yhdyskäytävän toimintaa.

## Harjoittele

Kirjoita hyväksymispöytäkirja testiympäristön käyttöönotosta: lähdekoodiversio, levykuvan
tiiviste, palveluasetukset, todennuksen myöntäjä,/yleisö,/käyttöoikeusalueet, tietokantarooli, replikoiden
ja yhteyksien rajat, suoritetut negatiiviset testit, palautusta koskevat todisteet sekä palautuksesta
vastaava henkilö. Älä kuvaile käyttöönottoa tuotantovalmiiksi, ennen kuin vaaditut
tarkistukset on suoritettu.

Testaa ymmärrystäsi: toimitettu levykuva käyttää stdio-protokollaa eikä siinä ole HTTP-
kuuntelijaa. Pelkkä julkinen ingress ei voi muuttaa sitä todennetuksi MCP-palvelimeksi.

## Valinnainen: suorita sama kutsu kahdessa oikeassa replikassa

[Suorita sama kutsu kahdessa oikeassa replikassa](two-replicas/README.md) (45–60 min)
käynnistää kaksi erillistä palvelinprosessia vuorotteluvälityspalvelimen takana jaetulla
kaupalla. Kierrätät yhden replikan kesken sekvenssin, yrität turvallisesti uudelleen
toimintoavaimella, seuraat yhtä W3C-jäljitystä molempien replikoiden läpi ja muunnat mitatut
määrät kustannuslaskennan lähtötiedoiksi. Azure Container Apps -malli on valinnainen ja
budjettirajoitettu; arvioitavat tarkistukset suoritetaan paikallisesti.

## Mitä opit

Paketointi, verkkopalvelun tarjoaminen, todennus ja pilvipalvelujen ylläpito ovat eri
tehtäviä. [Edellinen: VS Code -integraatio](../09-VS-Code/README.md) |
[Seuraava: valvonta](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->