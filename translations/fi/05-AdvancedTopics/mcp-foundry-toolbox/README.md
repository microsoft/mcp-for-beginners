# Rakenna Foundry Toolboxia käyttävä isännöity agentti

**Valinnainen – vaatii pilvipalvelun.** Tämä oppitunti ei kuulu ilmaiseen aloittelijoiden oppimispolkuun.

**Vaihe 5 · Edistynyt · Valinnainen.** **Arvioitu kesto:** 60–90 minuuttia,
pilvipalveluresurssien käyttöönottoon kuluvaa aikaa lukuun ottamatta. **Edellytys:**
[Mikä Foundry Toolbox on?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(oppitunti 3.16) ja
[MCP:n integrointi Foundry-agentteihin](../mcp-foundry-agent-integration/README.md)
(oppitunti 5.13).

> [!WARNING]
> **Vaatii Azuren (maksullisia resursseja).** Tarvitset Azure-tilauksen,
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> -projektin, jossa on toolbox, sekä käyttöön otetun mallin. Nämä resurssit voivat aiheuttaa kustannuksia
> käytössä ollessaan. Ohita tämä oppitunti, jos seuraat ilmaista aloittelijoiden
> oppimispolkua; mikään kurssin myöhempi osa ei riipu tästä. Kun olet valmis, seuraa ohjeita:
> [Siivoa resurssit oppitunnin jälkeen](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Tässä oppitunnissa käytetään [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Huomio isännöidystä päätepisteestä:** Tämä kohde koskee kurssin paikallista koodia ja
työkaluja, ei Microsoftin isännöityä palvelua. Tässä oppitunnissa ei vahvisteta, mitä MCP:n
versiota isännöity Foundry Toolbox -päätepiste käyttää, eikä kurssilla ole
testattu kyseistä päätepistettä `2026-07-28`-version kanssa. Tässä käytettävät esimerkit kutsuvat toolboxia
Microsoftin agenttikirjastojen kautta, joten ne eivät tulosta protokollaversiota.
Ennen kuin luotat mihinkään `2026-07-28` toimintaan, tarkista
[Foundry Toolboxin dokumentaatio](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ja suorita
[oppitunnin 3.16 listauskomentosarja](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
joka tulostaa toolboxisi neuvotteleman version. Seuraa edistymistäsi osiossa
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Mitä opit

Tämän oppitunnin lopussa osaat:

- Suorittaa Python- tai .NET-isännöidyn agentin, joka hakee työkalunsa Foundry
  toolboxista.
- Osoittaa, ettei `require_approval=always` yksin estä työkalukutsua, ja
  lisätä kutsujan puolelle hyväksyntätarkistuksen, joka kysyy ensin käyttäjältä.
- Kiinnittää agentin yhteen toolbox-versioon ja selittää, miten version käyttöönotto toimii.
- Selittää, milloin työkaluhaku kannattaa ottaa käyttöön suuressa toolboxissa.
- Kuvata, miten toolbox tunnistautuu käyttäjän puolesta jatkokäsittelytyökaluun.

## Toolkit, Toolbox ja silta ovat eri asioita

**Foundry Toolkit** on VS Code -laajennus, joka voi luoda aloituskoodia
toolboxille. **Foundry Toolbox** on tässä oppitunnissa käytetty hallittu MCP-päätepiste.
**MCP-silta** osiossa [oppitunti 5.13](../mcp-foundry-agent-integration/README.md) on
kurssin toimintamalli, jossa oma koodisi välittää MCP-työkalut agentille. Katso
[vertailutaulukko](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
ja sanaston kohdat
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) ja
[MCP-silta](../../00-Introduction/glossary.md#mcp-bridge).

## Miten esimerkki toimii

Kummassakin esimerkissä on kaksi ohjelmaa:

- A **isännöity agentti** joka tarjoaa Responses-protokollan osoitteessa
  `http://localhost:8088`. Se muodostaa yhteyden toolboxiisi MCP:n kautta
  Microsoft Entra -tunnisteella ja antaa mallin valita työkalut.
- Pieni **kutsuja** joka lähettää agentille kysymyksen. Kun agentti haluaa suorittaa hyväksyntää vaativan
  työkalun, kutsuja näyttää työkalun nimen ja
  argumentit ja kysyy sinulta `y/N` ennen suoritusta.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*Tekstivastine:* kysyt kutsujalta kysymyksen, ja kutsuja lähettää sen
isännöidylle agentille. Agentti luettelee toolboxin työkalut. Kun malli valitsee
hyväksyntää vaativan työkalun, agentti palauttaa hyväksyntäpyynnön sen sijaan, että
kutsuu työkalua. Kutsuja näyttää työkalun nimen ja argumentit ja pyytää `y`.
vastaustasi. Se lähettää vastauksesi takaisin samaan keskusteluun. Agentti kutsuu työkalua
vain, jos hyväksyit pyynnön; muussa tapauksessa se vastaa ilman työkalua.

| Kieli | Isännöity agentti | Kutsuja | Hyväksyntätarkistus |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Asennus- ja suoritusohjeet ovat tiedostoissa [Python README](python/README.md) ja
[.NET README](dotnet/README.md).

## Hyväksyntä on koodisi vastuulla

Toolboxissa voit merkitä työkalun `require_approval=always`
([Määritä require_approval työkalulle](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Tämä asetus on **metatietoa**. Toolboxin MCP-päätepiste **ei estä**
`tools/call` kyseisen työkalun käyttöä, joten agentti voi silti kutsua sitä ilman, että keneltäkään
kysytään. Järjestelmäkehotteen lause, kuten ”kysy aina ensin”, ei myöskään
takaa tätä. Agenttia suorittavan koodin on pysäytettävä suoritus, kysyttävä
käyttäjältä ja jatkettava vasta myöntävän vastauksen jälkeen. Katso
[Työkalujen hyväksynnän valvonta](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Agenttikehykset auttavat, mutta ne eivät suorita tarkistusta:

- Pythonissa `FoundryToolbox` lukee työkalun `require_approval` metatiedot
  kun et määritä `approval_mode`, ja muuttaa kyseisen työkalun kutsun
  `mcp_approval_request`.
- .NETissä `AddFoundryToolboxes` käärii `always` työkalut niin, että ne palauttavat
  hyväksyntäpyynnön sen sijaan, että ne suorittaisivat työkalun.

Molemmat vain **luovat** pyynnön. Jonkun on silti näytettävä se henkilölle
ja lähetettävä vastaus takaisin. Näissä esimerkeissä sen tekee kutsuja, ja päätös
tehdään yhdellä pienellä testattavalla funktiolla:

- Se hyväksyy vain, kun kirjoitat `y` tai `yes`.
- Se **hylkää** kaiken muun, myös tyhjän rivin.
- Se **hylkää** pyynnön, jos keneltäkään ei voi kysyä (esimerkiksi silloin, kun syöte ohjataan ohjelmaan putkella tai
  ohjelma suoritetaan CI-ympäristössä).
- Se **hylkää** pyynnön, jota se ei saanut, tai pyynnön, josta puuttuu työkalun nimi tai jonka
  argumentit eivät ole JSON-objekti.
- Se lähettää vastauksen muodossa `mcp_approval_response` vastaavan
  `approval_request_id`tunnisteen kanssa samaan keskusteluun (`previous_response_id`).

Python (`approval.py`, lyhennetty; täysversio tulostaa myös hylkäyksen syyn):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) noudattaa samoja sääntöjä tiedostossa `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Älä poista vastausten tallennusta käytöstä.** Isännöity agentti säilyttää jokaisen odottavan
> hyväksyntäpyynnön, jotta se voi yhdistää vastauksesi siihen. Jos kutsuja lähettää
> `"store": false`, Python-isäntä ei tallenna tätä tilaa eikä
> `mcp_approval_response` -vastausta voida yhdistää pyyntöön. Esimerkeissä ei koskaan aseteta `store`.

Learn suosittelee käyttämään `require_approval: never` -asetusta, ellei ympäristösi pysty pysäyttämään suoritusta,
keräämään vastausta ja jatkamaan. Nämä esimerkit pystyvät siihen, joten ne säilyttävät
`always`. Vertaa tätä kurssin muuhun hyväksyntää käsittelevään aineistoon:

- Hyväksyntäohjeet osiossa [LLM:n lisääminen asiakassovellukseen](../../03-GettingStarted/03-llm-client/README.md).
- Tyypitetty`yes` hyväksyntä osiossa [oppitunti 5.13](../mcp-foundry-agent-integration/README.md).
- [Hyväksyntä on agenttisi vastuulla](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  oppitunnissa 3.16.
- Tietoturva [-moduuli](../../02-Security/README.md).

## Kiinnitä toolbox-versio

Jokainen toolboxiin tehty muutos luo uuden muuttumattoman **version**
([Toolbox-versioiden hallinta](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Ensimmäisestä versiosta tulee toolboxin `default_version`. Myöhemmät versiot eivät
tule agenttien käyttöön ennen kuin
[asetat jonkin niistä oletusversioksi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Toolboxissa on kaksi päätepistettä
([Hae toolboxin MCP-päätepiste](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Rooli | Päätepiste | Toiminta |
| --- | --- | --- |
| Käyttäjä | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Tarjoaa aina nykyisen `default_version` |
| Kehittäjä | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Tarjoaa täsmälleen kyseisen version |

Valitse tarpeisiisi sopiva
([Valitse toolboxin päätepiste](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Käytä oletusta** (käyttäjäpäätepiste). Uuden version käyttöönotto muuttaa
  agenttisi työkalut ilman uutta käyttöönottoa. Molemmat esimerkit toimivat oletusarvoisesti näin.
- **Kiinnitä versio** (kehittäjäpäätepisteeseen). Agenttisi työkalut pysyvät samoina
  kunnes muutat sen määrityksiä. Käytä tätä version testaamiseen ennen sen
  käyttöönottoa tai muutosten julkaisemiseen agenteille yksi kerrallaan.

Python-esimerkissä voit kiinnittää version määrittämällä `TOOLBOX_ENDPOINT` arvoksi
kehittäjäpäätepisteen; se ohittaa asetuksen `TOOLBOX_NAME`. .NET-esimerkissä
käytetään `AddFoundryToolboxes` -määritystä, jossa annetaan toolboxin nimi. Se muodostaa yhteyden käyttäjä-
päätepisteeseen ja seuraa oletusversiota.

## Työkalujen etsiminen suuressa toolboxissa

Kun toolboxissa on paljon työkaluja, niiden kaikkien kuvausten lähettäminen mallille
tuhlaa kontekstitilaa ja lisää virheellisten valintojen todennäköisyyttä.
[Työkaluhaku](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
ratkaisee tämän. Lisää `{"type": "toolbox_search"}` toolboxiin tai valitse **Työkalu
-haku** Foundry Toolkitissa. Tällöin `tools/list` piilottaa toolboxin työkalut ja
palauttaa sen sijaan kaksi apuvälinettä
([Miten työkaluhaku toimii](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` ottaa luonnollisella kielellä kirjoitetun `query` haun ja valinnaisen `limit`
  (oletusarvo on 5, enimmäismäärä 10) ja palauttaa parhaiten sopivat työkalumääritykset,
  jotka on järjestetty BM25:n mukaan.
- `call_tool` suorittaa löydetyn työkalun nimen perusteella.

Learn suosittelee työkaluhakua, kun toolboxissa on yli 10–15 työkalua. Jotta
tärkeät työkalut löytyvät helposti, aseta työkalulle `pin` tai `additional_search_text` -arvo
([Työkalujen löytymisen hienosäätö](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Hyväksyntä koskee edelleen myös näitä: kutsujan tarkistus näyttää **todellisen** työkalun nimen ja
hyväksyntäpyynnön argumentit, joten lue ne huolellisesti ennen kuin hyväksyt
`call_tool` pyynnön. Esimerkit eivät vaadi koodimuutoksia työkal haun käyttöön ottamiseksi.

## Tunnistaudu käyttäjän puolesta

Agenttisi tunnistautuu aina toolboxiin omalla Entra-tunnuksellaan (paikallisessa
kehittäjäympäristössä käytettävällä tunnistetiedollasi). Joidenkin jatkokäsittelytyökalujen on myös
tiedettävä, **kuka käyttäjä** pyynnön esittää, esimerkiksi jotta ne voivat lukea vain kyseisen käyttäjän sähköposteja tai
tiedostoja. Määrität tämän työkalun **projektiyhteydessä,**, et agentin
koodissa ([Microsoft Entra -käyttäjädelegoinnin määrittäminen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Valitse yhteydelle todennustyyppi
([Valitse todennustyyppi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Todennustyyppi | Käyttäjänä toimii | Huomautukset |
| --- | --- | --- |
| `UserEntraToken` | Foundry tai agentin identiteetti käyttäjän puolesta | Käyttää saapuvan agenttipyynnön käyttäjäkontekstia |
| `AgentOnBehalfOfUser` (**Esiversio**) | Agentin identiteetti käyttäjän puolesta | Vaatii `AgentBlueprint` päätepisteen skeeman |
| `OAuth2` | Käyttäjä kirjautuu työkaluun keskustelun aikana | Käyttäjä antaa erillisen OAuth-suostumuksen |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*Tekstivastine:* käyttäjä kirjautuu asiakassovellukseen, joka lähettää
pyynnön isännöidylle agentille. Agentti kutsuu toolboxia omalla tunnisteellaan ja
pyynnön kutsutunnisteella. Toolbox hakee työkalun yhteyden, hankkii
käyttäjälle delegoidun tunnisteen ja kutsuu jatkokäsittelytyökalua. Työkalu palauttaa
vain tiedot, joita kyseinen käyttäjä saa nähdä.

Pidä nämä säännöt mielessä:

- Isännöidyn agentin integraatiot välittävät pyynnön kutsutunnisteen toolboxille
  puolestasi (pyynnön `x-agent-foundry-call-id` otsakkeessa). Älä koskaan kovakoodaa sitä tai käytä uudelleen
  toisesta pyynnöstä peräisin olevaa tunnistetta.
- [OpenAPI-työkalut eivät tue OAuth-identiteetin välitystä](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  edes toolboxissa. Käytä niissä nimetöntä, avainpohjaista tai hallitun identiteetin
  todennusta.
- Testaa kahdella eri käyttäjällä ja varmista, että kumpikin näkee vain omat tietonsa.
  Älä kirjaa tunnisteita tai suostumuslinkkejä lokiin.

Katso käsitteistä
[Käyttäjädelegoinnin vaihtoehdot](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
ja
[Agentin yhdistäminen toolboxiin](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Esiversio-ominaisuudet

Nämä toolboxin ominaisuudet ovat **esiversiossa.**. Ne voivat muuttua, eivätkä ne välttämättä
ole saatavilla kaikilla alueilla:

- **Taidot** (**Esikatselu**):
  [Taidot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Hallitut yhdistimet** (**Esikatselu**): hallitut MCP-palvelimet, joita käyttävät
  [yhdistimen nimiavaruudet](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Pitkäkestoiset tehtävät** (**Esikatselu**):
  [Pitkäkestoiset toiminnot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn yhdistää tämän ominaisuuden MCP-määritykseen `2025-11-25`. Tällä kurssilla
  ei ole testattu toimintaa määrityksen kanssa `2026-07-28`; katso
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** todennus (**Esikatselu**): katso
  [Kirjaudu sisään käyttäjän puolesta](#sign-in-on-the-users-behalf).

Esimerkit eivät ole riippuvaisia mistään esikatselutoiminnosta.

## Esimerkkien suorittaminen

1. Luo työkalupakki tai käytä olemassa olevaa, jossa on vähintään yksi työkalu. Jotta hyväksyntätarkistus
   toimisi, merkitse yksi työkalu `require_approval=always`. Seuraa ohjeita
   [Hae työkalupakin päätepiste](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   oppitunnissa 3.16.
2. Noudata [Pythonin README-tiedostoa](python/README.md) tai
   [.NETin README-tiedostoa](dotnet/README.md) määrittääksesi `.env`, käynnistä agentti ja suorita
   kutsuja.
3. Esitä kysymys, joka edellyttää hyväksyntätyökalua. Vastaa `n` ensin ja varmista, ettei
   työkalu käynnisty. Kysy sitten uudelleen ja vastaa `y`.
4. Suorita offline-testit. Niissä tarkistetaan hyväksyntäsäännöt ilman Azurea.

## Muut kielet

Microsoft ylläpitää työkalupakki-integraatioita vain kielille **Python ja .NET** , joten tässä
oppitunnissa ei ole TypeScript-, Java- eikä Rust-esimerkkejä. Toisella kielellä
tarvittaisiin tavallinen MCP Streamable HTTP -asiakas, oma Entra-kirjautuminen
`https://ai.azure.com/.default`-toimintoa varten ja oma toteutus isännöidyn agentin
ajonaikaiselle sopimukselle
([Käytä työkalupakkia, jossa on isännöity agentti](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Muille kielille tarkoitetut esimerkit ovat suunnitteilla. Niiden testaus odottaa
MCP-määrityksen kanssa `2026-07-28`; seuraa edistymistä kohdassa
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Siivoa resurssit, kun olet valmis

Poista luomasi resurssit, jotta niistä ei enää veloiteta. Käytä komentoa
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 tai uudempaa versiota ja `microsoft.foundry` laajennusta):

1. Pysäytä paikallinen agentti (Ctrl+C) ja poista `.env`
   tiedosto. Jos suoritit Python-isännän, voit myös poistaa sen paikallisen tilakansion
   (`~/.agentserver/state_stores`tai kansion kohdassa `AGENTSERVER_STATE_ROOT`).
2. Poista työkalupakki. Sen päätepiste lakkaa sen jälkeen toimimasta:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Jos työkalupakki on määritetty tiedostossa `azure.yaml`, `azd deploy --all`
   luo sen uudelleen; poista se myös tiedostosta `azure.yaml` .
3. Poista kaikki yhteydet, jotka loit vain tätä oppituntia varten:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Jos `azd` loit Foundry-projektin tätä oppituntia varten, suorita komento `azd down` kohteesta
   kansiosta. Se poistaa pysyvästi projektin resurssiryhmän ja
   kaiken sen sisällön, joten älä suorita sitä jaetulle projektille. Jos valitsit
   olemassa olevan **projektin** , `azd down` säilyttää projektin, sen resurssiryhmän
   ja kaikki käyttöön ottamasi isännöidyt agentit; poista erikseen ne, joita et enää tarvitse
   erikseen (esimerkiksi Foundry-portaalissa).
5. Jos loit resurssiryhmän vain tätä oppituntia varten, voit poistaa sen myös
   Azure-portaalissa.

Katso [Resurssien siivoaminen](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Vianmääritys

| Oire | Tarkistettava asia |
| --- | --- |
| Agentti sulkeutuu puuttuvan asetuksen virheen vuoksi | Kopioi `.env.example` kohteeseen `.env` ja täytä kaikki arvot. |
| Työkalupakista saadaan HTTP 401- tai 403-virhe | Kirjaudu uudelleen sisään komennolla `az login`, ja tarkista roolisi projektissa. Katso [Agentin todentaminen työkalupakkiin](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Agentti käynnistyy, mutta sillä ei ole työkaluja | Tarkista `TOOLBOX_NAME` ja varmista, että oletusversiossa on työkaluja. Katso [Yhteyden vianmääritys](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Hyväksyntäkehotetta ei näy | Työkalua ei ole merkitty `require_approval=always` agentin käyttämässä versiossa. Tarkista versio tai kiinnitä agentti siihen. |
| Hyväksyntävastaus hylätään | Kutsuja lähetti vastauksen uudessa keskustelussa tai tallennus ei ollut käytössä. Lähetä vastaus komennolla `previous_response_id` äläkä aseta arvoa `store` arvoksi `false`. |
| Kutsuja kieltäytyy ilman kysymistä | Syöte ei ole vuorovaikutteinen (putkitettu tai CI-ympäristö). Suorita kutsuja päätteessä. |
| Muu ongelma | Katso [oppitunnin 3.16 vianmääritysohjeet](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) ja [Vianmääritys](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Älä koskaan sisällytä tukipyyntöihin tunnuksia. |

## Testaa ymmärryksesi

1. Työkalu on merkitty `require_approval=always`. Mikä estää hyväksymättömän kutsun?
   *Oma koodisi: kutsuja kysyy käyttäjältä, ja vain nimenomainen kyllä hyväksyy kutsun.
   Työkalupakin päätepiste ei estä kutsua.*
2. Kutsujasi suoritetaan CI-ympäristössä ilman päätettä. Miten hyväksyntätarkistuksen pitäisi toimia?
   *Estä kutsu.*
3. Loit työkalupakista version 3, mutta agentit käyttävät yhä versiota 2. Miksi?
   *Versiota 3 ei ole asetettu oletukseksi. Aseta se oletukseksi tai kiinnitä agentit
   version 3 kehittäjän päätepisteeseen.*
4. Milloin työkaluhaku kannattaa ottaa käyttöön? *Kun työkalupakissa on paljon työkaluja (Oppimateriaali
   suosittelee yli 10–15 työkalua).*

## Yhteenveto ja seuraavat vaiheet

Suoritit isännöityä agenttia, joka saa työkalunsa Foundry-työkalupakista, ja
lisäsit omaan koodiisi hyväksyntätarkistuksen, koska työkalupakki ei pakota sitä
`require_approval`. Näit myös, miten versioita kiinnitetään ja suurista työkalupakeista haetaan,
sekä miten käyttäjän puolesta kirjaudutaan sisään. Muista [siivota resurssit](#clean-up-when-you-finish),
ja palaa sitten [Lisäaiheiden yleiskatsaukseen](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->