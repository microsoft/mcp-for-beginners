# Integroi MCP yritysten tekoälypalveluihin

Tämä oppitunti perustuu [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Käytä Pythonia **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, ja
`azure-ai-ml` **1.35.2**, joiden versiot on lukittu tiedostossa [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Vaihe 5 · Edistynyt · Arvioitu kesto 60–120 minuuttia**, ilman ympäristön määritystä, latauksia
ja pilvipalvelujen käyttöönottoa. Suorita [Moduuli 09](../../09-CaseStudy/README.md)
ennen kuin palaat tähän oppituntiin. Paikallisen testiympäristön määrityksessä noudata
[moduulin määritysohjeita](../README.md#run-and-validate).
Roolipohjainen käyttöoikeuksien hallinta (RBAC) myöntää käyttöoikeuksia määritettyjen roolien kautta.
Microsoft Foundry tarjoaa palveluja tekoälysovellusten rakentamiseen. Azure
Machine Learning (Azure ML) tarjoaa palveluja ML-tehtävien ja mallien hallintaan.

## Oppimistavoitteet

- Kutsu määritettyä Azure OpenAI/Foundry-mallia MCP-työkalusta.
- Yhdistä Microsoft Foundry -agentti työkaluihin virallisen MCP-asiakasohjelman kautta.
- Lähetä operaattorin määrittämä Azure ML -putki ja tuo mallin metatiedot saataville.
- Pidä pilvipalvelun tunnistetiedot ja resurssin valinta mallin hallitseman syötteen ulkopuolella.

## Valitse esimerkki

Nämä lähdetiedostot käyttävät ajantasaisia SDK:ita. Niiden testit käyttävät vale-palveluntarjoajia ja
virallisia MCP-asiakasohjelmia:

| Integraatio | Lähde | Rajaus |
| --- | --- | --- |
| Suora mallin generointi | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | MCP-työkalu kutsuu määritettyä Responses API -käyttöönottoa |
| Foundry-agentin orkestrointi | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Isäntä muuntaa hyväksytyt funktiokutsut modernin MCP:n kutsuiksi |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Paikallinen palvelin tuo saataville tarkistetun tehtävän ja rekisteröidyn mallin tarkan version |

MCP välittää pyynnöt, skeemat ja tulokset. Mallipäättely ja agentin
keskustelutila sekä ML-laskenta säilyvät protokollan ulkopuolisina palveluina.
Niiden löytäminen tai työkalun annotaatio ei anna lupaa käyttää niitä.

## Suoran mallin ja agentin määritys

Noudata [suoran palveluntarjoajan generointiohjetta](../mcp-sampling/README.md) ja käytä
OpenAI-yhteensopivaa päätepistettä sekä [Foundry-integraatiota](../mcp-foundry-agent-integration/README.md)
projektin päätepistettä varten. Käytä resurssisi todellista käyttöönoton nimeä,
älä tutoriaalista kopioitua mallin nimeä. Päätepistetyypit eivät ole keskenään vaihdettavissa.

`DefaultAzureCredential` käyttää valtuutettua kehittäjäidentiteettiäsi tai
käyttöönoton hallittua identiteettiä. Myönnä vain kunkin palvelun tarvitsemat roolit.
Mallipalvelun bearer-tunniste ei ole MCP-käyttöoikeustunniste; älä välitä sitä
toiselle resurssille.

## Azure ML -määritys

ML-esimerkki ei hyväksy työkaluargumenteissaan mielivaltaista tilausta, mallia, tiedostojärjestelmäpolkua
tai suoritettavaa tehtävää. Operaattori määrittää:

| Muuttuja | Arvo |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Tilaus, joka sisältää työtilan |
| `AZURE_RESOURCE_GROUP` | Työtilan resurssiryhmä |
| `AZURE_ML_WORKSPACE` | Olemassa oleva työtila |
| `AZURE_ML_JOB_FILE` | Tarkistetun tehtävän absoluuttinen polku/putken YAML-tiedosto |
| `AZURE_ML_MODEL_NAME` | Olemassa olevan rekisteröidyn mallin nimi |
| `AZURE_ML_MODEL_VERSION` | Rekisteröidyn mallin tarkka versio |

Suorita komento hakemistossa `05-AdvancedTopics`, kun kiinnitetyt riippuvuudet on asennettu ja käytössä on valtuutettu identiteetti:
Määritä MCP-isäntäsi käynnistämään kyseinen stdio-komento.

```powershell
python samples\ml_server.py
```

Määritä MCP-isäntäsi käynnistämään kyseinen stdio-komento. `model_metadata` lukee
määritetyn mallin tunnisteen ja version. `submit_pipeline` kutsuu
`MLClient.jobs.create_or_update` tehtävän, jonka on ladannut `load_job`; työkalu
palauttaa lähetyksen nimen, tunnuksen ja tilan väittämättä tehtävän valmistuneen.
Tarkistetun YAML-tiedoston on viitattava valtuutettuihin laskentaresursseihin, ympäristöihin ja syötteisiin.

**Putken lähettäminen on sivuvaikutus, josta voi aiheutua kuluja.** Edellytä isännän
hyväksyntää ja Azure RBAC -käyttöoikeuksia ennen suorittamista. Tuhoavat/ei-idempotentit
annotaatiot ovat vihjeitä, eivät valvontamekanismi. Älä aseta tätä paikallista
prosessia suojaamattomaksi etäpalveluksi äläkä yritä epävarmaa lähetystä automaattisesti uudelleen. Uuden
verkossa toimivan mallin päätepisteen käyttöönotto on tarkoituksella
operaattorin tehtävä, ei mallin löytämiseen kätketty sivuvaikutus.

## Vahvistaminen ja harjoitus

```powershell
python -m pytest tests\test_providers.py -q
```

Testit käyttävät ajantasaisia SDK:n mallityyppejä ja maksullisten/pilvitoimintojen valeversioita.
Niissä ei testata Foundry-generointia, agentin luontia eikä Azure ML:n
lähetystä, mallin käyttöä tai käyttöönottoa oikeassa ympäristössä. Testaa niitä tunnistetiedoilla ja
käyttöönotetuilla resursseilla; valeversioiden toiminta ei todista oikeita käyttöoikeuksia tai mallin
saatavuutta.

Valitse yksi integraatio ja hahmottele sen identiteetin, suostumuksen, tietojen säilytyksen ja
kustannusten rajat. Testaa palveluntarjoajan virhe ja estetty toiminto ennen kuin suoritat
harjoituksen oikeassa ympäristössä. Säilytä palautetut tehtävätunnukset, jotta operaattori voi tarkastella tai
peruuttaa työn lähettämättä sitä uudelleen.

## Tarkista ja kertaa

Jos `submit_pipeline` palauttaa tehtävätunnuksen, onko koulutus valmis? Ei. Tunnus
vahvistaa lähetyksen, ei valmistumista; tarkista tehtävän tila erikseen. Isännän
on hyväksyttävä sivuvaikutus, ja pilvipalvelun tunnistetiedot pysyvät erillään
MCP-valtuutuksesta.

## Viitteet

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Foundryn funktiokutsut](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Azure OpenAI SDK:n tuki](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Seuraavaksi

**Edellinen:** [Moduulin 09 tapaustutkimus](../../09-CaseStudy/README.md) ·
**Seuraava:** [multimodaalinen sisältö](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->