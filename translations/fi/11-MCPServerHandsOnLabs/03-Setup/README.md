# Ympäristön määritys

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä CPythonia **3.13.17**, **mcp 2.3.0**, ja valinnaista Inspectoria **2.18.0**.
Ratkaisun [määritys](../solution/README.md) on ensisijainen käyttöohje.
Varaa harjoitukseen 45–90 minuuttia latausten ja pilvipalvelujen käyttöönoton lisäksi.
Lue [tietoturvaohjeet](../02-Security/README.md) ensin ja varmista, että käytössäsi ovat Python, Git ja
editori. Tietokanta ja Azure ovat valinnaisia offline-harjoituksessa.

## Oppimistavoitteet

- Asenna kehitystyökalut ja määritä ne.
- Ota käyttöön valinnaisissa palveluntarjoajaharjoituksissa tarvittavat Azure-resurssit.
- Määritä PostgreSQL ja valinnaiset säilöt.
- Tarkista yhteydet ennen MCP:n käyttöä.
- Selvitä määrityksiin ja riippuvuuksiin liittyvät ongelmat.
- Tutustu tiedostorakenteeseen ja kehitystyönkulkuun.

## Aloita offline-tilassa

Asenna tuettu CPython-julkaisu osoitteesta
[Pythonin lataukset](https://www.python.org/downloads/release/python-31317/).
Käytä Gitiä ja editoria. Suorita PowerShellissä seuraava komento repositorion juurihakemistosta:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Varmista, että tulkki ilmoittaa version `3.13.17`. Offline-testisarja käyttää vain testejä varten tarkoitettuja
ulkoisia riippuvuuksia varsinaisen MCP SDK:n kanssa. Se ei tarvitse tietokanta/tai pilvipalvelu
tunnistetietoja. Ilmoitettu reaaliaikaisen RLS-testin ohitus on odotettu, jos
`TEST_DATABASE_URL`ei ole asetettu; se ei tarkoita, että RLS olisi läpäissyt testin.

macOS/Linuxissa käytä samoja komentoja ja `.venv/bin/python` sen sijaan, että käyttäisit
Windowsin suoritettavan tiedoston polun ja komentotulkkisi hakemisto/ympäristösyntaksia.
Älä poista varmenteiden tarkistusta käytöstä paketin latausongelman korjaamiseksi.

## Määritä oikea tietokanta

Käytä **erillistä, kertakäyttöistä** PostgreSQL-tietokantaa, johon pgvector on asennettu.
PostgreSQL:n ja pgvectorin versioiden saatavuus vaihtelee palveluntarjoajan ja
asennustavan mukaan. Luo
[tietokantaharjoituksen](../04-Database/README.md) avulla skeema, täytä se alkutiedoilla ja
luo rajoitetuin oikeuksin toimiva kirjautumistunnus. Transport Layer Security ((TLS)) suojaa verkon kautta kulkevaa
liikennettä sovelluksen ja tietokantapalvelun välillä.

Kopioi `.env.example` tiedostoksi `.env` omaa määritystäsi varten. Python
ei lataa tätä tiedostoa automaattisesti. Aseta arvot komentotulkin tai
palvelimesi ympäristön/salaisuuksien hallintamekanismin kautta. `.env` ohitetaan Gitissä ja jätetään säilön koontikontekstin ulkopuolelle. Ympäristömuuttuja on prosessille annettu nimetty arvo; tietolähteen nimi
on prosessille annettu nimetty arvo; tietolähteen nimi
— eli (DSN) — on yhteysmerkkijono, joka yksilöi
tietokannan ja kirjautumistunnuksen.

Aseta `DATABASE_URL` rajoitetuin oikeuksin toimivan ajonaikaisen tunnuksen DSN:ksi ja määritä
`ALLOWED_STORES=seattle` luotetussa prosessimäärityksessä. Älä tallenna salasanoja
komentohistoriaan tai versionhallinnassa olevaan tiedostoon. Käytä VS Codessa kehotteisiin perustuvaa määritystä
kohdassa [harjoitus 09](../09-VS-Code/README.md).

## Lisää Microsoft Foundry vain tarvittaessa

Myynnin/skeeman/kuntotyökalut eivät tarvitse upotusmallin käyttöönottoa. Haku ja
tietojen sisäänluku tarvitsevat sen. Käytä organisaatiosi hyväksymää käyttöönottoprosessia:

1. Valitse käyttöön aiottu Azure-tilaus, alue, resurssiryhmä ja budjetti.
1. Ota Microsoft Foundryssa käyttöön Azure OpenAI -resurssi ja ota käyttöön
   upotusmalli, joka tukee esimerkin pyytämää 1536 ulottuvuutta.
1. Myönnä ajonaikaiselle/tietojen sisäänlukuun käytettävälle tunnukselle vain tarvittavat vähimmät oikeudet, esimerkiksi
   `Cognitive Services OpenAI User`, rajattuna kyseiseen resurssiin.
1. Aseta `AZURE_OPENAI_ENDPOINT` resurssin päätepisteeksi ja
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` arvoksi **käyttöönoton nimi**.
1. Kirjaudu paikallisesti sisään hyväksytyllä Azure CLI -tunnuksellasi tai käytä hallittua
   identiteettiä hyväksytyssä Azure-ympäristössä.

Resurssin päätepiste ei ole Foundry-projektin URL-osoite. Älä arvaa mallin
käyttöönoton nimeä, saatavuutta, tunnusrajoja tai kustannuksia esimerkin perusteella.
Noudata [ajantasaista upotusten käyttöopasta](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Pilvipalvelujen käyttöönotto ja maksulliset kutsut ovat valinnaisia harjoituksia, eivät
osa oletusarvoista testikomentoa.

## Valinnainen säilötyönkulku

Käytä [annettua Dockerfile-tiedostoa](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) paikallisena stdio-paketointiharjoituksena. Lue
käyttöönoton rajoitukset [ennen sen suorittamista. Dockerin asentamista, virtualisoinnin käyttöönottoa tai](../10-Deployment/README.md)
pilvi-infrastruktuurin käyttöönottoa ei tarvita offline-työnkulussa.
pilvi-infrastruktuurin käyttöönottoa ei tarvita offline-työnkulussa.

## Selvitä ongelmat kerros kerrallaan

| Oire | Tarkista |
| --- | --- |
| SDK:n tuontivirhe | Varmista valittu tulkki ja `mcp==2.3.0` kyseisessä ympäristössä. |
| Ympäristömuuttuja puuttuu | Aseta luotetut arvot `DATABASE_URL` ja `ALLOWED_STORES`älä lisää liian sallivia oletusarvoja. |
| Tietokantaan ei saada yhteyttä | Tarkista salasana, TLS, verkkoreitti, roolijäsenyys, skeema ja pgvectorin asennus erikseen. |
| Tyhjä raportti | Tarkista synteettiset alkutiedot, päivämäärät ja käyttöoikeuksien mukainen myymälä. Älä poista RLS:ää käytöstä. |
| Palveluntarjoajan 401-virhe/403 | Tarkista palveluntarjoajan erillinen tunnuksen kohdeyleisö ja identiteetille resurssitasolla määritetty rooli. |
| Palveluntarjoajan 404-virhe | Tarkista resurssin päätepiste ja todellinen käyttöönoton nimi. |
| Vektorin ulottuvuusvirhe | Varmista, että skeema, tietojen sisäänluku, kyselyvektorit ja käyttöönoton määritykset vastaavat toisiaan. Lue tiedot uudelleen sisään mallin vaihtamisen jälkeen. |
| Isäntä käyttää vanhaa protokollaa | Päivitä isäntä tai käytä virallista asiakasohjelmaa; älä palauta tätä esimerkkiä kättelyyn. |

## Harjoitus

Suorita offline-työnkulku uudessa virtuaaliympäristössä. Kirjaa ylös tulkki,
SDK-versio, komennon tulos ja ohitukset erikseen. Päätä sitten, haluatko
ottaa ulkoisia palveluja käyttöön; pidä niiden tulokset erillään offline-tilassa kerätystä näytöstä.

Tarkista tuloksesi: pytestin pitäisi päättyä ilman virheitä. Jos
`TEST_DATABASE_URL`puuttuu, reaaliaikaisen tietokantatestin suoritus ohitetaan; ohitus ei todista,
että PostgreSQL:n eristys toimii.

## Mitä opit

Hyödyllinen ympäristön määritys alkaa toistettavalla paikallisella tarkistuksella, ei pilvipalvelun käyttöönotolla.
[Edellinen: tietoturva](../02-Security/README.md) |
[Seuraava: tietokannan suunnittelu](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->