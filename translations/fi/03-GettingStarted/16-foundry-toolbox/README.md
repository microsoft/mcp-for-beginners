# Mikä Foundry Toolbox on?

**Valinnainen – vaatii pilvipalvelun.** Tämä oppitunti ei kuulu maksuttomaan aloittelijapolkuun.

**Taso:** Keskitaso; valinnainen. **Arvioitu kesto:** 15 minuuttia
käytännön vaiheisiin, jos sinulla on jo työkalupakki, ja 30–45 minuuttia, kun mukaan lasketaan
lukeminen. **Edellytys:** [Luo asiakas](../02-client/README.md),
[Tarkastele ja selvitä palvelimen ongelmia](../13-mcp-inspector/README.md), ja
[Toolkit, Toolbox ja silta](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Valinnainen polku:** Palaa oppimispolulle, kun olet suorittanut oppitunnin [Tarkastele ja selvitä palvelimen ongelmia](../13-mcp-inspector/README.md);
ja palaa sitten [oppimispolulle](../README.md#your-learning-path).

> [!WARNING]
> **Vaatii Azuren (maksullisia resursseja).** Tarvitset Azure-tilauksen,
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> projektin, jossa on työkalupakki, sekä käyttöönotetun mallin. Näistä resursseista voi aiheutua kuluja
> niiden olemassaolon ajan. Ohita tämä oppitunti, jos seuraat maksutonta aloittelija-
> polkua; mikään kurssin myöhempi osa ei edellytä sitä.

<!-- Separate callouts. -->

> Tässä oppitunnissa käytetään [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Huomio isännöidystä päätepisteestä:** Tämä kohdeversio koskee tämän kurssin paikallista koodia ja
työkaluja, ei Microsoftin isännöityä palvelua. Tässä oppitunnissa ei vahvisteta, mitä MCP-
versiota isännöity Foundry Toolbox -päätepiste käyttää, eikä kurssilla ole
testattu kyseistä päätepistettä `2026-07-28`-version kanssa. Ennen kuin luotat mihinkään `2026-07-28`
toimintaan, tarkista
[Foundry Toolboxin dokumentaatio](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
sekä protokollaversio, jonka asiakasohjelmasi todella neuvottelee;
[Vaiheen 3 komentosarja](#step-3-list-tools-with-python) tulostaa sen. Seuraa edistymistä kohdassa
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Siivoa resurssit, kun olet valmis

Tässä oppitunnissa vain luetaan työkalupakista, joten se ei luo resursseja. Jos
loit työkalupakin tai projektin vain tätä oppituntia varten, poista se sen jälkeen, jotta
et enää joudu maksamaan siitä:

1. Tyhjennä käyttöoikeustunnus komentotulkistasi (katso [Vaihe 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShellissä tai `unset TOKEN` bashissa.
2. Poista työkalupakki käyttämällä
   [Azure Developer CLI:tä](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` versiolla 1.25 tai uudemmalla ja `microsoft.foundry` laajennuksella), tai poista se
   Foundry Toolkitin Toolboxes-välilehdeltä:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Kun poistat työkalupakin, sen päätepiste lakkaa toimimasta.
3. Jos loit resurssiryhmän vain tätä oppituntia varten, poista resurssi-
   ryhmä Azure-portaalissa tai suorita `azd down` projektikansiosta, josta
   se luotiin. `azd down` poistaa pysyvästi kaiken kyseisestä resurssi-
   ryhmästä, joten älä suorita sitä jaetussa tai olemassa olevassa projektissa. Katso
   [Resurssien siivoaminen](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Mitä opit

Tämän oppitunnin lopussa osaat:

- Selittää, mikä Foundry-työkalupakki on ja millaisia työkalutyyppejä siihen voi ryhmitellä.
- Kuvailla, miten agentit muodostavat yhteyden työkalupakkiin.
- Kirjautua sisään Microsoft Entra ID:llä ja luetella työkalupakin työkalut MCP Inspectorilla
  ja Python MCP -asiakasohjelmalla.
- Selittää, miksi `require_approval=always` ei yksinään pysäytä työkalukutsua.

## Toolkit, Toolbox ja bridge ovat eri asioita

**Foundry Toolkit** on VS Code -laajennus. **Foundry Toolbox** on hallittu
MCP-päätepiste Foundry-projektissa; tätä käsitellään tässä oppitunnissa. Kurssin
**MCP-silta** oppitunnissa [5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
on kurssilla käytettävä malli, jossa oma koodisi välittää MCP-työkalut agentille. Katso
vertailu- [taulukko](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) ja
sanasto [Mikä on työkalupakki?](../../00-Introduction/glossary.md#foundry-toolbox).

## Mikä on työkalupakki?

Työkalupakki [on koottu työkalujen joukko, jonka Foundry tuo saataville](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
yhden MCP-yhteensopivan **päätepisteen
kautta. Rakennat sen kerran Foundry-projektiin, ja kaikki agentit tai MCP-asiakasohjelmat,**. joilla on käyttöoikeus, voivat löytää sen työkalut ja käyttää niitä. Kunkin työkalun tunnistetiedot
tallennetaan projektin yhteyksiin, ei agenttisi koodiin.
Jokainen työkalupakin muutos luo muuttumattoman

version **Ensimmäisestä versiosta**. tulee
; myöhemmät versiot on otettava käyttöön ennen kuin agentit `default_version`näkevät ne.
Työkalupakkiin ryhmiteltävät työkalutyypit

### Työkalupakkiin ryhmiteltävät työkalutyypit

tuettujen työkalujen luettelon [mukaan](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
yhteen työkalupakkiin voi yhdistää seuraavia:

- [MCP-palvelimet](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  mukaan lukien [liitinnimiavaruuksien avulla toimivat hallitut MCP-palvelimet](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Esiversio**)
- [OpenAPI-työkalut](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Agenttien väliset (A2A) työkalut](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Verkkohaku](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), koodin tulkinta, tiedostohaku, selain-
  automaatio, Fabric IQ, Work IQ ja muistutustyökalu
- [Työkaluhaku](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  joka lisää `tool_search` - ja `call_tool` aputoimintoja suuriin työkalupakkeihin
- [Taidot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Esiversio**)

Joitakin agenttityökaluja ei voi lisätä työkalupakkiin, kuten
[funktiokutsuja](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Kaikki työkalutyypit eivät ole käytettävissä kaikilla alueilla tai kaikkien mallien kanssa.

## Miten työkalupakki yhdistetään agentteihin

Työkalupakki on MCP-palvelin, johon muodostetaan yhteys Streamable HTTP:n kautta. Kutsujat lähettävät
Microsoft Entra -haltijatunnuksen tätä käyttöaluetta varten `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Tekstivastine:* agentti tai MCP-asiakasohjelma lähettää MCP-pyyntöjä Entra-
tunnuksella yhteen työkalupakin päätepisteeseen. Työkalupakki välittää kunkin kutsun vastaavalle
MCP-palvelimelle, OpenAPI-työkalulle, A2A-agentille tai sisäiselle työkalulle käyttäen
projektin yhteyksiin tallennettuja tunnistetietoja.

Yleisiä tapoja muodostaa yhteys:

- **Isännöidyt agentit** Microsoftin ylläpitämillä
  [Python- ja .NET-integraatioilla](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (katso [isännöidyt agentit](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** käyttäen [Foundry Toolboxin käyttäminen LangChainin kanssa](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Mikä tahansa MCP-asiakasohjelma**, kuten MCP Inspector tai tämän oppitunnin Python-asiakasohjelma,
  jolla voi tarkistaa, mitä työkaluja työkalupakki tuo saataville.

Työkalupakissa on kaksi [päätepistemallia](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Rooli | Päätepiste | Käyttötarkoitus |
| --- | --- | --- |
| Kuluttaja | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Yhdistä agentit; tarjoaa aina `default_version` |
| Kehittäjä | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Testaa tietty versio ennen sen käyttöönottoa |

`{project_endpoint}` näyttää tältä
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Hyväksynnän pyytäminen on agenttisi tehtävä

Työkalupakki voi merkitä työkalun `require_approval=always`. Päätepiste **ei
estä** `tools/call` kyseisen työkalun käyttöä: agentti voi silti kutsua sitä kysymättä keneltäkään.
Agenttisi oman koodin on näytettävä käyttäjälle työkalun nimi ja
argumentit, odotettava hyväksyntää ja tehtävä kutsu vasta sen jälkeen. Pelkkä järjestelmäkehote
ei pakota tätä käytäntöä. Katso
[Työkalujen hyväksynnän pakottaminen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
hyväksyntäohjeet kohdassa [LLM:n lisääminen asiakasohjelmaan](../03-llm-client/README.md),
ja tyypitetty`yes` hyväksyntä
[oppitunnissa 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Työkalujen luettelointi ei suorita niitä. Tämän oppitunnin esimerkeissä luetellaan vain työkaluja.

## Ennen aloittamista

Tarvitset:

- Olemassa olevan Foundry-projektin, jossa on jo työkalupakki. Luo työkalupakki seuraamalla ohjeita kohdassa
  [Työkalupakin luominen ja hallinta](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  tai [työkalupakin pika-aloitusopasta](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Projektin **Foundry User** -roolin
  ([edellytykset](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Azure CLI:n [sekä kirjautumisen](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  avulla `az login` projektin omistavaan vuokraajaan.
- Node.js 26.14.0 LTS MCP Inspectoria varten ja Python 3.13 Python-asiakasohjelmaa varten.

### Hae työkalupakin päätepiste

Käytä **kuluttajan** päätepistettä. Tee jompikumpi seuraavista:

- Valitse VS Codessa **Foundry Toolkit** aktiviteettipalkista. Laajenna projektisi kohdassa
  **Omat resurssit**, ja sitten **Työkalut**. Välilehdellä **Työkalupakit**
  kopioi sarakkeen arvo **Päätepisteen URL-osoite** .
- Suorita sen sijaan `azd ai toolbox show <toolbox-name>` ja muodosta URL-osoite yllä olevan
  kuluttajan mallin mukaan.

Tallenna se ympäristömuuttujaan. PowerShellissä:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

bashissa:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Vaihe 1: Kirjaudu sisään ja hae tunnus

Inspector tarvitsee haltijatunnuksen. Hae lyhytikäinen Entra-tunnus Foundrya varten ja
säilytä se ympäristömuuttujassa. Älä koskaan lisää tunnusta URL-osoitteeseen.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Käsittele tunnusta kuin salasanaa. Älä tulosta sitä, jaa sitä tai lisää sitä versionhallintaan.
> Komentoriville kirjoitetut tunnukset voivat päätyä komentotulkin historiaan tai
> prosessiluetteloihin, joten tyhjennä muuttuja, kun olet valmis (katso
> [Siivoaminen](#clean-up-when-you-finish)).

## Vaihe 2: Luettele työkalut MCP Inspectorilla

Suorita lukittu Inspector CLI -versio työkalupakkia vasten. Se lähettää `tools/list` pyynnön ja
tulostaa tuloksen.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

Tuloksen jokaisella työkalulla on `name`, `description`, `inputSchema`sekä
ja työkalupakin työkalujen kohdalla `_meta.tool_configuration.require_approval` -arvo. Inspector
peittää tulosta tulostaessaan arkaluonteiset otsakkeet. Lisätietoja Inspectorin
valinnoista on kohdassa [Palvelimen tarkastelu ja virheiden selvittäminen](../13-mcp-inspector/README.md).

## Vaihe 3: Luettele työkalut Pythonilla

Tämä [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) komentosarja kirjautuu sisään käyttäen
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
-toimintoa, joka käyttää uudelleen `az login` istuntoasi. Se muodostaa yhteyden työkalupakkiin, luettelee kaikki
työkalut ja tulostaa kunkin työkalun nimen, hyväksyntäasetuksen ja kuvauksen. Se ei koskaan
kutsu työkalua eikä tulosta tunnusta.

Suorita komentosarja `16-foundry-toolbox/python` kansiosta:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Komentosarja lukee arvon `TOOLBOX_ENDPOINT` ympäristömuuttujasta. Voit vaihtoehtoisesti kopioida arvon
`.env.example` tiedostoon `.env` ja liittää päätepisteen sinne; `.env` ohitetaan
Gitissä. Jos muuttuja puuttuu, komentosarja pysähtyy ennen sisäänkirjautumista.

Komentosarjan ydin lähettää tunnuksen otsakkeena ja pyytää työkalut:

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` antaa asiakasohjelman käyttää vanhempaa yhteydenmuodostuksen kättelyä, jos
palvelin sitä tarvitsee. Komentosarja tulostaa protokollaversion, jonka asiakasohjelma todella
neuvotteli, jotta näet, mitä versiota työkalupakkisi käytti.

Esimerkkituloste (vain havainnollistava; työkalujesi nimet, versio ja kuvaukset
ovat erilaisia):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Jos `send_email` olisi agentin käytettävissä, agentin koodin pitäisi pyytää
käyttäjältä lupa ennen sen kutsumista.

## Muut ohjelmointikielet

Microsoft ylläpitää työkalupakki-integraatioita vain kielille **Python ja .NET** , joten tämä
oppitunti ei sisällä TypeScript-, Java- tai Rust-esimerkkejä. Jos haluat kutsua työkalupakkia
muusta kielestä, käyttäisit tavallista MCP Streamable HTTP -asiakasohjelmaa, hakisit oman
Entra-tunnuksen `https://ai.azure.com/.default`ja toteuttaisit isännöidyn agentin
suorituksenaikaisen sopimuksen itse
([Työkalupakin käyttäminen isännöidyn agentin kanssa](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Muiden kielten esimerkit on suunniteltu myöhemmin, kun tämä voidaan näyttää ilman
mukautettua kirjautumiskoodia.

## Vianmääritys

| Oire | Tarkistettavaa |
| --- | --- |
| HTTP 401 | Tunnus on vanhentunut tai sen käyttöalue oli väärä. Hae uusi tunnus kohteelle `https://ai.azure.com/.default`. |
| HTTP 403 | Käyttöoikeus tarkistetaan kahdessa kohdassa: työkalupakkia kutsuvalla käyttäjällä ja työkalupakilla, joka kutsuu kutakin jatkopalvelun työkalua. Tarkista ensin projekti, versio ja roolisi; katso [Työkalupakin todennus](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Työkaluja ei ole tai niitä on odotettua vähemmän | Tarkista työkalupakin nimi ja varmista, että oletusversiossa on tarvittavat työkalut. Tarkista MCP-, A2A- tai OpenAPI-työkalujen yhteydet ja käyttöoikeudet. Sisäisiä työkaluja saatetaan vielä ottaa käyttöön; odota muutama sekunti ja yritä uudelleen. |
| Uuden version työkalut eivät tule näkyviin | Kuluttajan päätepiste tarjoaa vain oletusversion. [Ota versio käyttöön](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), tai testaa sitä kehittäjän päätepisteellä. |
| Muuta? | Seuraa [Vianmääritys](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) ja [Diagnosoi löytymisongelmat](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Älä koskaan sisällytä tokeneita tukipyyntöihin. |

## Testaa ymmärrystäsi

1. Kumpi on hallittu MCP-päätepiste: Foundry Toolkit vai Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit on VS Code -laajennus.*
2. Työkalun kohdalla lukee `require_approval=always`. Kieltäytyykö toolbox suorittamasta
   `tools/call` jota kukaan ei ole hyväksynyt? *Ei. Agenttisi koodin on pyydettävä käyttäjää
   ensin.*
3. Miksi agenteissa käytetään kuluttajan päätepistettä? *Se tarjoaa aina oletus
   version, joten voit ottaa uuden version käyttöön muuttamatta agentin koodia.*

## Yhteenveto ja seuraava vaihe

Foundry Toolbox kokoaa monenlaiset työkalut yhden MCP-päätepisteen taakse, ja siihen kirjaudutaan sisään
Microsoft Entra ID:llä. Luettelit sen työkalut Inspectorilla ja Pythonilla
suorittamatta niistä yhtäkään. Muista [siivota jälkesi](#clean-up-when-you-finish),
ja palata sitten [oppimispolkuun](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->