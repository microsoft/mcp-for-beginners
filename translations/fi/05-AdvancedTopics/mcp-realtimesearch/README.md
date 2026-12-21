# Suunnittele kontekstitietoinen reaaliaikainen haku

Tämä oppitunti on suunnattu versiolle [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Käytä Pythonia **3.13.17** ja `mcp` **2.3.0**. Etsi `httpx` versio tiedostosta
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Vaihe 5 · Edistynyt · Arvioitu kesto 60–120 minuuttia**, ilman ympäristön määritystä ja latauksia
sekä pilvipalveluiden käyttöönottoa. Suorita ensin [Moduuli 09](../../09-CaseStudy/README.md)
ja [verkkohakua käsittelevä oppitunti](../web-search-mcp/README.md). Live-haku edellyttää
SerpAPI-tiliä; sen valetesteissä tätä ei tarvita.
Semanttinen järjestäminen vertaa merkityksiä; hybridijärjestäminen yhdistää semanttiset ja
avainsanapohjaiset signaalit.
Palvelinpuolen pyyntöjen väärentäminen (SSRF) saa palvelimen hakemaan tahattoman
verkkokohteen.

## Oppimistavoitteet

- Yhdistä hakupalvelu nykyisten MCP-työkalujen avulla.
- Erota toisistaan kyselyn ajankohta, julkaisuaika, indeksoinnin viive ja lähteen luotettavuus.
- Rakenna vaiheittaisia, kontekstitietoisia hakuja selkeästi määritetyillä syötteillä.
- Arvioi viivettä, kattavuutta, alkuperätietoja, kustannuksia ja vastustuskykyä injektioille.

## Suorita esimerkki

Käytä [verkkohakupalvelinta](../../../../05-AdvancedTopics/web-search-mcp/server.py) ja
[asiakasta](../../../../05-AdvancedTopics/web-search-mcp/client.py) sen sijaan. Ne säilyttävät yleisen haun, uutishaun, tuotetiedonhaun ja vastausten tueksi tarvittavan tiedonhaun
SerpAPI-palvelun kautta hyödyntäen samalla nykyaikaisia
etsintämenetelmiä ja virallista MCP SDK:ta.

Noudata [haun määritysohjeita](../web-search-mcp/README.md) lisätäksesi palveluntarjoajan avaimen
tallentamatta sitä versionhallintaan. Suorita `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

Isäntä käynnistää oman stdio-palvelimensa. Se ei kutsu `initialize()` eikä
teeskentele, että MCP-protokollaistunto tallentaisi käyttäjän tutkimuskontekstin.

## Hakuprosessi

Aloita käyttäjän kysymyksestä ja selkeistä rajauksista, kuten aiheesta, päivämäärävälistä
ja hyväksyttävistä lähdetyypeistä. Kutsu sopivaa sallittujen hakutyökalujen joukkoon kuuluvaa
työkalua, tarkastele palautettua näyttöä ja tarkenna kyselyä vain, jos
ensimmäisistä tuloksista puuttuu jokin täsmällinen tieto.

Kirjaa kysely, haun ajankohta, lähteen URL-osoite, saatavilla oleva julkaisupäivä
sekä lähteen tukema väite. Hakutulosten järjestys ei todista
tuoreutta tai oikeellisuutta. Puuttuvien päivämäärien on jäätävä tuntemattomiksi; niitä ei pidä
korvata hakuajankohdalla. Palveluntarjoajan vastausruutu on näyttöä,
ei itsenäisesti varmennettu lopullinen vastaus.

Käytä useiden kutsujen yli jatkuvaan tutkimustilaan eksplisiittisiä argumentteja tai
[valtuutettua tunnistetta](../mcp-root-contexts/README.md). Tallenna asetuksia vain
asianmukaisella suostumuksella ja säilytyskäytännöillä; MCP ei itsessään opi
käyttäjältä eikä ylläpidä profiilia.

## Suorituskyky ja federointi

Rajoita kyselyn pituutta, tulosten määrää, pyyntöjen aikakatkaisua ja
tarkennuskierrosten kokonaismäärää. Käytä palveluntarjoajan yhteyttä uudelleen ja tuo kiintiövirheet näkyviin
sen sijaan, että korvaisit tiedot huomaamatta vanhentuneilla tiedoilla. Jos lisäät välimuistin, sisällytä
sen avaimeen kyselyn parametrit, tuoreuskäytäntö ja kutsujan valtuutus.

Federoinnissa hakutulokset on normalisoitava ja kaksoiskappaleet poistettava lähteen kanonisen osoitteen perusteella,
ei vain yhdistämällä palveluntarjoajien järjestyksiä. Säilytä palveluntarjoajan tunniste ja
aikaleimat. Hitaasta tai virheellisestä palveluntarjoajasta on ilmoitettava puuttuvana kattavuutena;
älä korvaa sitä keksityllä näytöllä.

Arvioi semanttista tai hybridijärjestämistä merkittyjen kysymysten avulla, myös
vaikeilla negatiivisilla esimerkeillä. Vertaa saantia, viittausten oikeellisuutta, tuoreutta, viivettä
ja kustannuksia. Testaa monivaiheista prosessia samalla kiinteällä aineistolla, jotta ylimääräinen hakukierros
ansaitsee monimutkaisuutensa.

## Luottamusraja

Käsittele katkelmia ja linkitettyjä sivuja epäluotettavana sisältönä, myös silloin, kun niissä on ohjeita
jotka pyytävät agenttia sivuuttamaan käytännöt. Hakupalvelin tekee hakuja vain kiinteästä
palveluntarjoajan päätepisteestä; se ei hae mielivaltaisia hakutulosten URL-osoitteita. Jos lisäät sivujen
hakijan, valvo kokoa, MIME-tyyppiä, uudelleenohjauksia, DNS:ää ja verkkokohteita koskevia käytäntöjä
SSRF:n estämiseksi.

Älä koskaan kirjaa palveluntarjoajan avainta, täydellistä tunnistetietoja sisältävää pyyntö-URL-osoitetta tai raakaa
palveluntarjoajan poikkeusta. Älä lähetä yksityisiä käyttäjäasiakirjoja hakupalvelulle
ilman nimenomaista valtuutusta.

## Harjoitus ja näyttö

```powershell
python -m pytest tests\test_search.py -q
```

Valepalveluntarjoajaa käyttävät testit käyvät kaikki hakutyökalut läpi todellisen MCP-
asiakkaan avulla. Ne kattavat rajat, virheelliset vastaukset, aikakatkaisut, nopeusrajoitukset ja
tietojen peittämisen. Testit eivät osoita, millaisia SerpAPI:n live-tulokset ovat, eivätkä niiden tosielämän
järjestystä tai tuoreutta. Arvioi näitä tunnistetiedoilla ja arviointiaineistolla.

Lisää testattu päivämääräsuodatin, tee kaksivaiheinen selvitys ja viittaa kahteen
riippumattomaan lähteeseen. Selitä, mitkä väitteet jäävät epävarmoiksi onnistuneenkin
työkalukutsun jälkeen.

## Tarkista ja kertaa

Voiko hakuajankohta korvata puuttuvan julkaisupäivän? Ei. Merkitse
julkaisupäivä tuntemattomaksi ja säilytä lähteen URL-osoite. Valetestit
testaavat MCP-haun rajapintaa, eivät live-tulosten tuoreutta.

## Seuraavaksi

**Edellinen:** [reaaliaikainen suoratoisto](../mcp-realtimestreaming/README.md) ·
**Seuraava:** [Foundry-agentin integrointi](../mcp-foundry-agent-integration/README.md).
Kertaa valtuutukseen liittyviä asioita [Vaiheessa 3: Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->