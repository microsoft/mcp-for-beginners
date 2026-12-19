# Johdanto MCP-tietokantaintegraatioon

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä CPythonia **3.13.17**, virallista Python SDK:ta **mcp 2.3.0**, ja valinnaista
Inspectoria **2.18.0**. Aloita [jaetusta ratkaisusta](../solution/README.md).
Tämä edistynyt harjoitus kestää 45–90 minuuttia asetusten määrittämistä ja latauksia lukuun ottamatta. Ennen
aloittamista suorita [moduuli 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
tai hanki vastaava kokemus MCP-asiakas- ja/palvelinohjelmista. Pythonin ja SQL:n perustaidot ovat hyödyksi.

## Oppimistavoitteet

- Määrittele MCP ja sen hyödyt tietokantaintegraatiossa.
- Tunnista tietokantaan perustuvan MCP-palvelimen osat.
- Ymmärrä kuvitteellisen Zava Retail -yrityksen liiketoimintavaatimukset.
- Tunnista turvalliset ja skaalautuvat tiedonsaantimallit.
- Tunnista oppimispolulla käytetyt työkalut ja teknologiat.

## Miksi yhdistää avustaja tietokantaan?

Mallin koulutusdata ei sisällä tämän päivän myymälämyyntiä. MCP-isäntä voi
tarjota mallille käytössä olevien järjestelmien taustalla toimivia työkaluja, pyytää käyttäjää hyväksymään niiden käytön
ja näyttää tulokset. Isäntä **sisältää MCP-** asiakasohjelman, joka **löytää** työkalut ja
kutsuu **palvelinta.**. Luonnollisen kielen vastaus on isännän/mallin tuottamaa työtä;
tietokantapalvelin palauttaa jäsenneltyjä tietoja, ei rajoittamatonta agenttia.

Zava Retail on kuvitteellinen ketju, jolla on myymäläpäälliköitä, aluepäälliköitä ja
verkkokauppa. Myymäläpäällikkö tarvitsee oman myymälänsä myynti- ja varastotiedot. Aluepäällikkö
voi saada käyttöoikeuden useisiin myymälöihin. Kummankaan roolin ei pidä saada käyttöoikeutta vain
nimeämällä toista myymälää kehotteessa.

Käytä näitä kysymyksiä kaikissa harjoituksissa:

1. Mitkä tuotteet tuottivat liikevaihtoa Seattlen myymälässä rajatulla ajanjaksolla?
1. Mitkä käyttöoikeuksien piiriin kuuluvat tuotteet muistuttavat tuotteita, joita kuvataan ilmauksella ”vedenpitäviä vaatteita puutarhatöihin”?
1. Voiko vain Seattlen tietoihin oikeutettu toimija lukea Redmondin tietoja myös epäonnistuneen kyselyn jälkeen?

## Harjoitusten käsitteitä

Toimija **on** luotettu identiteetti tai määritys, jonka käyttöoikeudet
tarkistetaan. Tietokantarooli **on PostgreSQL-identiteetti tai -ryhmä, jolla on tietyt** oikeudet. Yhteyspooli
käyttää uudelleen rajallista määrää tietokanta- **yhteyksiä;** jokainen toiminto tarvitsee silti oman valtuutuksensa.
Jokainen toiminto tarvitsee silti oman valtuutuksensa.
**Vakiosyöte/ja -tuloste ((stdio))** yhdistää prosessit syöte- ja tuloste-
virtojen kautta. JSON-RPC on MCP-pyyntöjen ja -vastausten viestimuoto.

Upotus **on** luettelo sisältöä samankaltaisuus-
vertailua varten kuvaavista luvuista. **pgvector** lisää PostgreSQL:ään vektorien tallennuksen ja vertailun.
RAG eli hakua hyödyntävä generointi ((RAG)) käyttää haettuja tietoja mallin vastauksen
perustana. Microsoft Entra ID on identiteettipalvelu, josta saadaan erillinen
tunnistetieto valinnaista Azure OpenAI -palveluntarjoajaa varten.

## Seuraa yhtä pyyntöä

**Rivitason tietoturva ((RLS))** on PostgreSQL-ominaisuus, joka suodattaa rivejä
tietokantakäytäntöjen avulla. Vuokralainen **on** erikseen suojattu tietoryhmä; tässä
esimerkissä kukin myymälä on vuokralainen. Usean edestakaisen viestin pyyntö **(MRTR) (tarkoittaa pyyntöä, joka)** antaa
palvelimen pyytää puuttuvia tietoja ja asiakkaan yrittää toimintoa uudelleen niiden kanssa.
Näitä käsitteitä käsitellään myöhemmissä harjoituksissa.

Asiakas lähettää `server/discover`, minkä jälkeen `tools/call` mukana ovat ajantasaiset pyyntökohtaiset
metatiedot. `sales_summary` tarkistaa päivämäärät ja varmistaa, että pyydetty myymälä kuuluu
luotetulle toimijalle. Tietovarasto ottaa yhteyden poolista, avaa
vain luku -tapahtuman ja asettaa tapahtumakohtaisen RLS-kontekstin. PostgreSQL suorittaa
kiinteän parametrisoidun koontikyselyn ja soveltaa käytäntöjään. Palvelin palauttaa
tuloksen, `complete` joka sisältää jäsenneltyjä rivejä.

Seuraavassa pyynnössä on oltava omat argumentit ja valtuutus. Työkalujen löytäminen
ei ole kirjautuminen, eikä aiempi myymälävalinta anna automaattisesti käyttöoikeutta. Nykyisessä
protokollassa ei ole alustusvaiheen kättelyä eikä pysyvää MCP-istuntoa, jota voisi käyttää
identiteettivarastona.

Tuotehaussa palveluntarjoajan sovitin hankkii **erillisen** Microsoft Entra
-tunnuksen ja pyytää upotusta operaattorin Azure OpenAI -käyttöönotolta.
PostgreSQL vertaa tätä vektoria tallennettuihin tuotevektoreihin. Haetut tuote-
kuvaukset ovat epäluotettua sisältöä, eivät avustajalle annettuja ohjeita.

## Ymmärrä rajat

| Kerros | Vastuualue | Ei korvaa |
| --- | --- | --- |
| MCP SDK | Reititys, skeemat, pyyntömetatiedot, tulokset | Liiketoimintalogiikan valtuutusta |
| Sovellus | Myymälöiden sallittujen luettelo ja rajatut toiminnot | Tietokannan käyttöoikeuksia |
| PostgreSQL | Vain luku -rooli, yhdistelmäavaimet, RLS, aikakatkaisut | Ulkoisen käyttöoikeustunnuksen kelpoisuuden tarkistamista |
| Palveluntarjoajan sovitin | Määritettyä päätepistettä,/käyttöönottoa ja erillistä tunnistetietoa | Lupaa luovuttaa käyttäjän tietoja palveluntarjoajalle |
| Isäntä | Työkalun käytön hyväksyntä ja tulosten esittäminen | Vuokralaisten eristämistä palvelimen sisällä |

Suoritettava sovellus on **paikallinen stdio-prosessi,** jonka operaattori määrittää.
Sen `ALLOWED_STORES` ympäristömuuttuja on luotettua prosessin määritystä,
ei HTTP-todennusmenetelmä. Tietoturva- [harjoituksessa](../02-Security/README.md)
selitetään, mitä lisärajoja tarvitaan usean käyttäjän HTTP-käyttöönotossa.

## Teknologiavalinnat

Käytä asyncpg:tä PostgreSQL-yhteyksien poolaukseen ja pgvectoria kosinisamankaltaisuuden laskemiseen.
Käytä Microsoft Foundryn Azure OpenAI -palvelua oikeiden upotusten luomiseen ja anna käyttöönoton
nimi operaattorin määritettäväksi. Käyttöönoton nimestä ei voi päätellä mallin saatavuutta, hintaa, viivettä tai vektori-
ulottuvuutta.

Vähimmäisskeema sisältää myymälät, tuotteet,/varaston, asiakkaat, myynnit,
rivitiedot ja tuoteupotukset. Esimerkkitietueet ovat synteettisiä. Arkaluonteisia
asiakasprofiileja ja maksutietoja ei tarvita oppitunnin käsittelemiseen.

## Harjoitus

Lue [oppitunnin yleiskuvaus](../README.md#choose-your-next-lab).
Tunnista kunkin liiketoimintakysymyksen työkalu, valtuutustarkistus, SQL-kysely
ja näyttö, jolla oikeellisuus voitaisiin todeta. Selitä, miksi offline-mockit
eivät voi osoittaa, että PostgreSQL valvoo RLS:ää.

Tarkista vastauksesi: `sales_summary` tarkistaa myymälän sallittujen luettelon ennen
kiinteän myyntikyselyn suorittamista. Vain PostgreSQL:ää vasten tehty testi voi osoittaa, että sen
todelliset RLS-käytännöt eristävät tiedot.

## Mitä opit

MCP yhdenmukaistaa työkalujen käyttöä, ei oikeutta käyttää kaikkia rivejä. Täsmälliset
argumentit, sovellustason valtuutus ja tietokannan eristys toimivat yhdessä.
[Edellinen: moduuli 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Seuraava: arkkitehtuuri](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->