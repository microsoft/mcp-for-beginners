# Kutsu mallia suoraan

Tämä oppitunti perustuu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Käytä Pythonia **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, ja
`azure-identity` **1.27.1**, lukittuna tiedostossa [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Vaihe 5 · Edistynyt · Arvioitu kesto 60–120 minuuttia**, lukuun ottamatta asennusta, latauksia
ja pilvipalveluiden käyttöönottoa. Suorita ensin [Module 09](../../09-CaseStudy/README.md)
ja valmistele [paikallinen testiympäristö](../README.md#run-and-validate).
Mallipalveluntarjoaja tarjoaa palvelun, joka tuottaa mallin vastaukset.
Responses API on tässä käytettävä palveluntarjoajan rajapinta, jolla pyydetään generointia.

## Oppimistavoitteet

- Valitse generointiparametrit poimintaan, selittämiseen ja ideointiin.
- Rajaa syötteen ja tulosteen koko sekä viive ja kustannukset.
- Integroi suoraan palveluntarjoajaan vanhentuneen MCP Samplingin sijaan.
- Erota toisistaan toistettavuustavoitteet ja takuut, joita mallipalvelu ei tarjoa.
- Pidä ihmisen hyväksyntä ja palveluntarjoajan tunnistetiedot poissa epäluotettavasta mallisyötteestä.

## Arkkitehtuuri

Palvelin [generointipalvelin](../../../../05-AdvancedTopics/samples/generation_server.py) tarjoaa `generate`
työkalun virallisessa MCP SDK:ssa. Se kutsuu määritettyä Microsoft Foundry
-mallin käyttöönottoa OpenAI-yhteensopivan Responses API:n kautta. MCP siirtää
työkalupyynnön ja tuloksen; se ei valitse tai suorita mallia.

| Tehtävä | Päättelyn voimakkuus | Tulosteen enimmäistokenmäärä |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Nämä ovat sovelluksen esimäärityksiä, eivät MCP-kenttiä tai yleisesti tuettuja mallin
parametreja. Tässä esimerkissä käytetään GPT-5:n päättelyn voimakkuutta Responses API:n kautta;
valitse käyttöönotto, joka tukee kumpaakin. Suurempi voimakkuus voi lisätä viivettä ja
päättelytokenien käyttöä. Tokenraja `max_output_tokens` sisältää päättelytokenit ja
näkyvän tulosteen, joten vastaus voi jäädä keskeneräiseksi, jos budjetti on liian pieni.
Tukemattomien parametrien virheen on tultava näkyviin; älä yritä hiljaisesti uudelleen toisella
mallilla tai poista rajoituksia.

Päättelyn voimakkuus säätelee sitä, kuinka paljon malli päättelee; se ei ole satunnaisuuden
säätö, eikä se **takaa determinististä tulostetta**. Palveluntarjoajan versio
muutokset, infrastruktuuri ja epädeterministiset toiminnot voivat muuttaa vastauksia.
Kiinnitä käyttöönoton versio, jos se on mahdollista, kirjaa arviointisyötteet ja palveluntarjoajan
tunnisteet ja vertaa laatumittareita sen sijaan, että lupaisit tavuntarkan
toistettavuuden.

## Suorita omassa käyttöönotossasi

Määritetyn mallin kutsuminen voi aiheuttaa kustannuksia; käytä valtuutettua käyttöönottoa
ja budjettia.

Suorita `05-AdvancedTopics`, asenna lukitut vaatimukset, kirjaudu sisään komennolla
`az login`ja määritä päätepiste sekä **käyttöönoton todellinen nimi**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Päätepisteen on käytettävä HTTPS-protokollaa ja päätyttävä osoitteeseen `/openai/v1/`. `DefaultAzureCredential`
hakee tunnuksen Foundry-palvelua varten; API-avainta tai käyttäjän käyttöoikeustunnusta ei
sisällytetä työkalun argumenttiin. Myönnä vain tarvittava mallin kutsumiseen oikeuttava rooli.
Suorita tämä stdio-prosessi MCP-isännästä tai määritä isäntä käynnistämään se.
Älä lähetä vapaamuotoisia kehotteita, jotka sisältävät tunnistetietoja tai henkilötietoja.

Palvelin validoi syötteen pituuden ja tehtäväluettelon, välittää eksplisiittisen
käyttöönoton ja rajatun esimäärityksen sekä hylkää keskeneräiset tai tyhjät palveluntarjoajan
vastaukset. Palveluntarjoajan virheistä tulee MCP-työkalun virheitä keksityn
vastauksen sijaan. Tarkista virheiden käsittely- ja uudelleenyrityskäytäntö ennen kuin lisäät automaattisia uudelleenyrityksiä
maksulliseen toimintoon.

## Testaa ilman pilvipalveluyhteyttä

```powershell
python -m pytest tests\test_providers.py -q
```

Testeissä käytetään valepalveluntarjoajaa, ja niissä tarkistetaan todelliset SDK-pyynnön parametrit,
keskeneräisten vastausten käsittely ja virheiden välittyminen. Niissä ei testata suoraa
Foundry-generointia, joka edellyttää määritettyä käyttöönottoa ja tunnistetietoja.
Valepalveluntarjoajaa käyttävät testit eivät osoita alueellista saatavuutta, mallin tukea tai suoraa
valtuutusta.

## Ihmisen hallinta

Generointiasetukset eivät ole suostumus, eikä mallikutsu ole maksuton. Pidä kolme
asiaa erillään:

| Huolenaihe | Missä käsitellään |
| --- | --- |
| **Kustannukset**: rajata tokenit, viive, rinnakkaisuus ja palveluntarjoajan kulut | [Skaalaus: palveluntarjoajan kustannusrajat](../mcp-scaling/README.md) ja yllä olevat esimääritykset |
| **Suostumus**: hyväksy ennen kuin työkalu lähettää viestejä, käyttää rahaa tai muokkaa tietoja | [Tietoturvakäytäntö: arvioi työkalupyyntö](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Puuttuva syöte**: palvelin tarvitsee käyttäjältä ei-arkaluonteisen arvon | [3.18 usean edestakaisen vaihdon pyynnöt](../../03-GettingStarted/18-multi-round-trip/README.md) |

Käytä 3.18:aa vain puuttuvien syötteiden keräämiseen. Palvelin palauttaa
`resultType: "input_required"` elicitation-pyynnön sisältävän tuloksen, ja asiakas
yrittää alkuperäistä kutsua uudelleen käyttäjän vastauksella. Vastaus on syöte, ei
hyväksyntä rahan käyttämiseen, eikä kyse ole MCP Samplingista: tässä oppitunnissa kutsutaan
suoraan mallipalveluntarjoajaa.
Käytä operatiivisiin lokeihin stderr-tulostetta tai OpenTelemetryä; jos ylläpidät protokollan
lokitusta, noudata kutsujan pyyntökohtaista
`io.modelcontextprotocol/logLevel` asetusta äläkä lähetä protokollalokia ilman sitä.

## Harjoitus

Lisää testattu esimääritys tiivistelmien tekemiseen pienemmällä tulostebudjetilla. Arvioi
sitä samoilla syötteillä kuin `explain`, mittaa viive ja vastausten laatu ja
kirjaa käyttöönoton versio. Selitä, miksi päättelyn voimakkuuden muuttaminen ei takaa
oikeellisuutta tai deterministisyyttä.

## Huomautus vanhasta toiminnosta

MCP Sampling on vanhentunut versiossa `2026-07-28`; uusien toteutusten tulee kutsua
palveluntarjoajien rajapintoja suoraan. Yhteensopivuutta ylläpidettäessä Sampling-pyynnöt
käyttävät MRTR:ää pyytämättömien `sampling/createMessage` kutsujen sijaan. Älä lisää esimerkkiin
Sampling-ominaisuutta.

## Tarkista ja kertaa

Takaako päättelyn voimakkuuden asettaminen arvoon `none` saman vastauksen joka kerta?
Ei. Käyttöönotto ja palveluntarjoaja voivat silti tuottaa vaihtelua. MCP välittää
työkalupyynnön; määritetty palveluntarjoaja suorittaa generoinnin ja sen on valvottava
omia käyttöoikeus- ja kustannusrajoituksiaan.

## Lähteet

- [Vanhentuneet ominaisuudet](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Foundryn OpenAI-yhteensopiva päätepiste](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Seuraavaksi

**Edellinen:** [reititys](../mcp-routing/README.md) ·
**Seuraava:** [skaalaus](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->