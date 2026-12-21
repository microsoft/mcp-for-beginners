# Yhdistä Microsoft Foundry -agentit nykyiseen MCP:hen

Tämä oppitunti perustuu määrittelyyn [MCP-määrittely 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Käytä Pythonia **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, ja `openai` **3.44.0**, kiinnitetty versioon, joka on määritetty tiedostossa
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Vaihe 5 · Edistynyt · Arvioitu kesto 60–120 minuuttia**, ilman määrityksiä, latauksia
ja pilviprovisiointia. Suorita [Moduuli 09](../../09-CaseStudy/README.md)
ja [Entra-vaiheen 3 oppitunti](../mcp-security-entra/README.md). Offline-
testit eivät edellytä Foundry-projektia, mutta reaaliaikainen silta edellyttää.
Roolipohjainen käyttöoikeuksien hallinta (RBAC) myöntää käyttöoikeuksia määritettyjen roolien kautta.

## Oppimistavoitteet

- Etsi oikea MCP-palvelin ja tuo sen työkalut Foundry-agentin käyttöön.
- Määritä projektin päätepiste ja olemassa oleva mallin käyttöönotto.
- Reititä agentin funktiokutsut virallisen, versioon kiinnitetyn MCP-asiakasohjelman kautta.
- Edellytä hyväksyntää, säilytä lähdetiedot ja tuo työkalujen virheet esiin.
- Siivoa sovelluksen luomat keskustelut ja agenttiversiot.

## Miksi tarvitaan isäntäpuolen silta

Tässä esimerkissä käytetään **Foundryn funktiotyökaluja ja virallista MCP-asiakasohjelmaa**
työkalujen orkestrointiin, hyväksynnän pyytämiseen ja vastausten käsittelyyn. Siinä ei
oleteta, että isännöity natiivi MCP-yhdistin tukee kohdeversiota.

Silta [silta](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) luo `PromptAgentDefinition` MCP-palvelimelta löydetyillä skeemoilla. Paikallinen isäntä suorittaa
`FunctionTool` hyväksytyt funktiokutsut käyttämällä
ja lähettää sitten `Client(..., mode="2026-07-28")`takaisin Foundry Responses API:n kautta. Sallittujen työkalujen
`function_call_output` luettelo sisältää vain vain luku -
työkalun. `route_query` Microsoft Foundry on tuotteen nimi; Python-paketti on edelleen

. Asennetussa SDK:ssa käytetään
`azure-ai-projects`- ja `agents.create_version` , ei vanhan Persistent Agents API:n säikeitä
`get_openai_client()`tai/-ajoja.
Jokainen Responses-pyyntö sisältää `AgentReference` joka on kiinnitetty luotuun
versioon. Silta ei käytä vain esiversiossa olevaa agentin päätepistettä eikä vaihda huomaamatta uusimpaan versioon, jonka jokin toinen prosessi on luonut.
Silta, Toolkit vai Toolbox

## Tämän oppitunnin silta on kurssilla käytettävä toimintamalli, ei Microsoftin tuote: isäntäsi

koodi tarjoaa MCP-työkalut Foundry-agentille funktiotyökaluina ja hyväksyy jokaisen
kutsun.
Foundry Toolbox [on erilainen: Foundry-projektissa oleva hallittu MCP-päätepiste. Toolbox-työkalu,](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
joka on merkitty
ei estä `require_approval=always` , joten agenttikoodin `tools/call`on silti pyydettävä käyttäjältä ensin lupa, kuten tämä silta tekee. Toolboxin yhteensopivuutta version
MCP 2026-07-28
ei ole testattu **Foundry Toolkit**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[on](../../00-Introduction/glossary.md#foundry-toolkit) VS Code -laajennus. Vertaa kaikkia kolmea kohdassa
Toolkitin, Toolboxin ja sillan vertailu
[Suorita silta](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Agentin luominen ja mallin kutsuminen voivat aiheuttaa kustannuksia; käytä valtuutettua

projektia, jolla on budjetti.
Suorita kohteesta

, asenna kiinnitettyjen versioiden mukaiset vaatimukset, kirjaudu sisään komennolla `05-AdvancedTopics`ja käytä osoitteessa näkyvää päätepistettä
`az login`Foundry-projektissasi: **Foundry-projekti:** Myönnä käyttäjätilillesi tarvittavat projekti- ja mallioikeudet. Mallien, työkalujen ja alueiden saatavuus vaihtelee; tarkista saatavuus omasta projektistasi sen sijaan, että luottaisit kiinteään alueiden luetteloon tai kovakoodattuun mallin nimeen.

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Silta käynnistää
.py
paikallisena stdio-aliprosessina. Tarkista jokaisen pyydetyn työkalun tarkat argumentit ja kirjoita

hyväksyäksesi. Kaikki muut syötteet hylkäävät toiminnon. Agentti [advanced_serverei voi laajentaa sallittujen työkalujen luetteloa. Silmukka pysähtyy viimeistään kuuden vastauksen jälkeen.](../../../../05-AdvancedTopics/samples/advanced_server.py) Työkalutuloksissa säilytetään
-kenttä alkuperän jäljittämistä varten. Lähdemerkintä ei ole
ulkoinen viite; jos käytät sen sijaan verkkohakua, säilytä URL-osoitteet ja päivämäärät ja tarkista väitteet itsenäisesti. Työkalun tuloste ei ole luotettu ohje. `yes` Muistikirjat
Käytä

Python-muistikirjaa `source` suorittaaksesi saman sillan.
Offline-muistikirjassa
harjoitellaan etsintää, työkaluja, resursseja, kehotteita ja MRTR:ää

## Offline-muistikirja opettaa yhteyden muodostamisen ja työkalujen orkestroinnin rajoja

ennen Foundryn käyttöönottoa. [Rajojen testaaminen](./mcp_support_python.ipynb) Testit luovat nykyisiä Foundry SDK:n mallityyppejä, jäljittelevät pilviasiakasta
ja muodostavat yhteyden oppitunnin palvelimeen oikealla nykyaikaisella MCP-asiakasohjelmalla. Niissä testataan [hyväksyntä ja hylkääminen, tuloksen lähettäminen, tuntemattoman työkalun hylkääminen ja siivous.](./mcp_support_local.ipynb) Ohjelma poistaa vain luomansa keskustelun ja agenttiversion.
Virheet, myös siivousvirheet, tuodaan näkyviin.

Offline-testit eivät kata Foundry-agentin luomista reaaliajassa, mallin kutsumista, laskutusta
eivätkä Entra-valtuutusta; ne edellyttävät määritettyjä resursseja ja tunnistetietoja. Testit eivät myöskään osoita natiivin isännöidyn MCP-sovittimen yhteensopivuutta. Älä korvaa siltaa

## isännöidyllä MCP-työkalulla ennen kuin olet varmistanut sen etsinnän, version neuvottelun, HTTP-reitityksen,

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

usean edestakaisen viestinvaihdon pyynnöt
MRTR
, ja valtuutuksen toiminnan. MRTR:n avulla palvelin voi pyytää syötettä
ennen kuin asiakas yrittää toimintoa uudelleen vastauksen kanssa.
Käyttöönoton tietoturva

stdioa käytettäessä hae palveluntarjoajan tunnistetiedot ympäristöstä tai hallitusta
identiteetistä. Älä koskaan lähetä Foundry-tunnusta MCP-tunnuksena. Etä-MCP-resurssi
tarvitsee oman yleisöön sidotun tunnistetiedon, suojatun resurssin metatiedot ja
valtuutustarkistukset; katso
Entra ID:tä.
Älä käytä rajoittamattomia mukautettuja Authorization-otsakkeita tai automaattisia hyväksyntöjä oikopolkuna. [Harjoitus](../mcp-protocol-features/README.md#mrtr)
(Korvaa sallittujen työkalujen luettelossa oleva esimerkkityökalu yhdellä testatuista)hakutyökaluista
. Säilytä sen skeema ja lähteen

## URL-osoitteet, vaadi hyväksyntä ja lisää testit hylätyille kutsuille ja nopeusrajoituksen ylityksille. Suorita pilviharjoitus vain valtuutetussa projektissa, jolla on budjetti.

Tarkistus ja yhteenveto
Suorittaako mallin työkalupyyntö työkalun automaattisesti? Ei. Silta tarkistaa
sallitut työkalut ja pyytää käyttäjää hyväksymään täsmälliset argumentit. Se lähettää
erillisen tuloksen takaisin Foundrylle ja siivoaa luomansa resurssit. [Viitteet](../mcp-security-entra/README.md).
Foundryn funktiokutsut
Foundryn kehotteisiin perustuvat agentit

## Python SDK v2.3.0

Seuraavaksi
[Edellinen](../web-search-mcp/README.md)reaaliaikainen verkkohaku
Seuraava
kontekstin suunnittelu

## MCP-asiakasohjelma

MCP-palvelimelta löydetyillä skeemoilla. Paikallinen isäntä suorittaa
hyväksytyt funktiokutsut käyttämällä
ja lähettää sitten

## takaisin Foundry Responses API:n kautta. Sallittujen työkalujen

- [luettelo sisältää vain vain luku -](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [työkalun.](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Microsoft Foundry on tuotteen nimi; Python-paketti on edelleen](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## . Asennetussa SDK:ssa käytetään

**- ja:** [, ei vanhan Persistent Agents API:n säikeitä](../mcp-realtimesearch/README.md) ·
**tai:** [-ajoja.](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->