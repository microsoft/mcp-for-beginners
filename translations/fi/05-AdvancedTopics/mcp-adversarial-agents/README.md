# Vastakkainasettelevaa monen agentin päättelyä MCP:llä

Tämä oppitunti käyttää versiota [MCP:n määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Käytä Pythonia **3.13.17**, `mcp` **2.3.0**, ja `openai` **3.44.0**, lukittuja versioita tiedostossa
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Vaihe 5 · Edistynyt · Arvioitu kesto 60–120 minuuttia**, ilman asennusta, latauksia
ja pilvipalveluiden käyttöönottoa. Suorita ensin [moduuli 09](../../09-CaseStudy/README.md)
ja valmistele [paikallinen testiympäristö](../README.md#run-and-validate).
Tässä vastakkainasettelu tarkoittaa, että agentit harkitsevat tarkoituksella vastakkaisia perusteluja;
se ei anna niille lupaa kiertää työkalujen suojatoimia.
Vertailutaso on vertailumenetelmä, kuten samoihin kysymyksiin vastaaminen
yhdellä agentilla, johon nähden arvioit väittelyä.

## Oppimistavoitteet

- Anna erillisille agenteille vastakkaiset päättelyroolit yhteisen MCP-aineiston pohjalta.
- Säilytä alkuperätiedot ja pidä kunkin agentin keskustelu erillään.
- Lisää rajattu tuomarin vaihe, joka ilmoittaa epävarmuudesta.
- Erota väittelyn yksimielisyys oikeellisuudesta ja valvo työkalujen käyttöä keskitetysti.

## Tutki esimerkkiä

Funktio [debate](../../../../05-AdvancedTopics/samples/debate.py) käyttää nykyistä palveluntarjoajan SDK:ta ja
virallista MCP-palvelinta `Client`. Se hakee samat vain luku -muotoiset todisteet
`route_query`, ja lähettää ne sitten kahteen erilliseen Responses-kutsuun:

| Rooli | Ohje |
| --- | --- |
| Puolesta | Perustele väitettä ja viittaa lähteeseen sekä epävarmuuteen |
| Vastaan | Perustele väitettä vastaan käyttäen samoja todisteita |
| Tuomari | Vertaa molempia perusteluja todisteisiin; yksimielisyys ei ole todiste |

`asyncio.TaskGroup` rajaa kahden rinnakkaisen perustelutehtävän suoritusta ja peruuttaa
sisartehtävän, jos toinen epäonnistuu. Kolmas, erillinen palveluntarjoajakutsu arvioi tulokset.
Kummankin perustelun tulostusraja on 400 tokenia; tuomarin raja on 500 tokenia.
Agentteja ei luoda rekursiivisesti eikä väittelyä käydä rajoittamattomassa silmukassa.

Todisteet saadaan tiedostossa
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)olevasta nimenomaisesta synteettisestä testiaineistosta. Sitä ei esitetä
reaaliaikaisena säätietona eikä korvikkeena palveluntarjoajan virhetilanteessa. Jos haluat tehdä reaaliaikaisen tutkimusharjoituksen,
korvaa aineisto tarkoituksella
[testatulla hakupalvelimella](../web-search-mcp/README.md)ja säilytä URL-osoitteet sekä päivämäärät.

## Suorita ja testaa

Suorita komennot hakemistosta `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Testi kutsuu `debate` todellisen nykyaikaisen MCP-asiakasohjelman kanssa ja käyttää palveluntarjoajan valemockia. Se tarkistaa jaetut todisteet, vastakkaiset roolit ja erilliset kutsut,
tuomarin syötteen, tulostusrajat ja virhetilanteiden käsittelyn.
Testi
[Foundry-silta](../mcp-foundry-agent-integration/README.md) sisältää
käyttöönotto- ja tunnistetietomallin reaaliaikaiselle isäntäsovellukselle.

Kutsu väittelyä isäntäsovelluksesta antamalla sille määritetty palveluntarjoaja-asiakasohjelma,
`Client(..., mode="2026-07-28")`käyttöönoton nimi ja rajattu väite.
Pidä palveluntarjoajan tunnistetiedot poissa kehotteista ja työkalujen argumenteista.
Paikalliset testit eivät testaa reaaliaikaisia malliväittelyjä tai osoita laadun
parantuvan tai selvitä pilvipalvelulaskutuksen toimintaa. Näiden arviointi edellyttää tunnistetietoja
ja arviointiaineistoa.

## Rajoitukset ja turvallisuus

Kahdella agentilla voi olla sama väärä lähtöoletus. Tuomari voi suosia sujuvaa tekstiä
todisteiden sijaan. Arvioi toimintamallia yhden agentin vertailutasoon nähden käyttämällä
kysymyksiä, joihin on tunnetut vastaukset, viitteiden tarkistusta ja ihmisen arviointia. Mittaa myös lisäviive
ja kustannukset virheprosentin lisäksi.

Työkalujen käyttöoikeudet ratkaistaan edelleen isäntäpalvelimen/käytännöissä. Vastakkaiset roolit eivät anna
lupaa suorittaa koodia, selata yksityisiä resursseja tai ohittaa hyväksyntöjä.
Tässä esimerkissä ei tarkoituksella tarjota mielivaltaista koodinsuoritustyökalua.
Haettu teksti pysyy epäluotettavana datana, vaikka molemmat agentit lainaisivat sitä.

MCP:ssä ei ole protokollan istuntoa, joka jakaisi agenttien keskusteluhistorian implisiittisesti. Tämä
funktio lähettää erillisiin palveluntarjoajakutsuihin nimenomaisen todistepaketin.
Jos tallennat väittelyn tuotoksia, sido tunnisteet todennettuun käyttäjään,
rajoita säilytysaikaa ja valtuuta lukeminen uudelleen.

## Harjoitus

Luo pieni arviointiaineisto, jossa on monitulkintaisia ja vääriä väitteitä. Vertaa
yhden agentin, väittelyn ja ihmisen arvioinnin tuloksia. Lisää palveluntarjoajan virhetilanne
ja varmista, että sovellus ilmoittaa virheestä sen sijaan, että keksisi
perustelun tai julistaisi yksimielisyyden.

## Tarkista ja kertaa

Jos molemmat agentit ovat samaa mieltä, onko väite todistettu? Ei. Niillä voi olla sama väärä lähtöoletus
tai harhaanjohtavia todisteita. Tarkista lähteet itsenäisesti ja vertaa väittelyä
vertailutasoon; isäntä valvoo edelleen samoja työkalujen käyttöoikeuksia.

## Seuraavaksi

**Edellinen::** [protokollan ominaisuudet](../mcp-protocol-features/README.md) ·
**Seuraavaksi::** palaa [edistyneiden aiheiden hakemistoon](../README.md) ja valitse toinen aihe.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->