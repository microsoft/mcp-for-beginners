# Mis on Foundry Toolbox?

**Valikuline – nõuab pilve.** See õppetund ei kuulu tasuta algajate õpperajale.

**Tase:** Kesktase; valikuline. **Eeldatav kestus:** 15 minutit
praktiliste sammude jaoks, kui teil on juba tööriistakast; koos
lugemisega 30–45 minutit. **Eeldus:** [Kliendi loomine](../02-client/README.md),
[Serveri kontrollimine ja silumine](../13-mcp-inspector/README.md)ja
[Toolkit vs Toolbox vs sild](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Valikuline õpperada:** Pärast õppetundi [Serveri kontrollimine ja silumine](../13-mcp-inspector/README.md);
seejärel naaske [õpperajale](../README.md#your-learning-path).

> [!WARNING]
> **Nõuab Azure’i (tasulisi ressursse).** Teil on vaja Azure’i tellimust,
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> projekti koos tööriistakasti ja juurutatud mudeliga. Need ressursid võivad seni, kuni need on olemas, raha maksta.
> Jätke see õppetund vahele, kui järgite tasuta algajate
> õpperada; kursuse hilisemad osad sellest ei sõltu.

<!-- Separate callouts. -->

> Selles õppetunnis käsitletakse [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Hostitud lõpp-punkti märkus:** See siht kehtib kursuse kohaliku koodi ja
tööriistade, mitte Microsofti hostitud teenuse kohta. See õppetund ei kinnita, millist MCP
versiooni hostitud Foundry Toolboxi lõpp-punkt kasutab, ning kursusel pole seda
lõpp-punkti testitud `2026-07-28`. Enne mis tahes `2026-07-28`
käitumisele tuginemist kontrollige
[Foundry Toolboxi dokumentatsiooni](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ja protokolliversiooni, mille teie klient tegelikult läbi räägib;
[3. toimingu skript](#step-3-list-tools-with-python) väljastab selle. Jälgige edenemist jaotises
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Kui olete lõpetanud, puhastage ressursid

See õppetund loeb tööriistakastist ainult andmeid, seega ei loo see ressursse. Kui
lõite selle õppetunni jaoks tööriistakasti või projekti, kustutage see pärast ära, et
te ei peaks selle eest enam maksma:

1. Eemaldage juurdepääsutõend shellist (vt [1. toimingut](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShellis või `unset TOKEN` bashis.
2. Kustutage tööriistakast Azure
   [Developer CLI abil](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` versiooniga 1.25 või uuem ja `microsoft.foundry` laiendiga)või kustutage see
   Foundry Toolkiti vahekaardil Toolboxes:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Pärast tööriistakasti kustutamist lakkab selle lõpp-punkt töötamast.
3. Kui lõite selle õppetunni jaoks ainult ressursirühma, kustutage ressurss
   Azure’i portaalis või käivitage projekti kaustast käsk `azd down` mis loodi selle projektiga.
   See kustutab jäädavalt kõik selle ressursirühma `azd down` ressursid, seega ärge käivitage seda jagatud ega olemasoleva projekti puhul. Vt
   Ressursside puhastamine
   [Ressursside puhastamine](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Mida õpite

Selle õppetunni lõpuks oskate:

- selgitada, mis on Foundry tööriistakast ja milliseid tööriistatüüpe see koondada saab.
- kirjeldada, kuidas agendid tööriistakastiga ühenduvad.
- logida sisse Microsoft Entra ID-ga ja loetleda tööriistakasti tööriistu MCP Inspectoriga
  ning Pythoni MCP-kliendiga.
- selgitada, miks `require_approval=always` ei peata iseenesest tööriistakutset.

## Toolkit, Toolbox ja sild on erinevad asjad

**Foundry Toolkit** on VS Code’i laiendus. **Foundry Toolbox** on hallatav
MCP-lõpp-punkt Foundry projektis; seda käsitleb see õppetund. The
**MCP-sild** jaotises [õppetund 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
on kursuse muster, mille korral teie enda kood edastab MCP-tööriistad agendile. Vt
artiklit [võrdlustabel](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) ja
sõnastikku [sõnastikku](../../00-Introduction/glossary.md#foundry-toolbox).

## Mis on tööriistakast?

A [tööriistakast](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
on valitud tööriistade kogum, mida Foundry pakub ühe **MCP-ga ühilduva
lõpp-punkti kaudu**. Loote selle Foundry projektis ühe korra ning iga agent või MCP-klient, kellel on sellele juurdepääs, saab tööriistu otsida ja kasutada. Iga tööriista mandaadid asuvad
projekti ühendustes, mitte agendi koodis.
projekti ühendustes, mitte agendi koodis.

Iga tööriistakasti muudatus loob muutmatu **versiooni**. Esimene versioon
muutub `default_version`versiooniks; agendid näevad hilisemaid versioone alles pärast nende kasutusele võtmist
neid.

### Tööriistakastis koondatavad tööriistatüübid

Toetatud tööriistade loendi [kohaselt](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
saab ühes tööriistakastis ühendada järgmist:

- [MCP-serverid](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  sealhulgas [ühenduste nimeruumidel põhinevad hallatavad MCP-serverid](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Eelversioon**)
- [OpenAPI tööriistad](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [agendilt agendile (A2A) tööriistad](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Veebiotsing](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), kooditõlgendaja, failide otsing, brauser
  automaatika, Fabric IQ, Work IQ ja meeldetuletustööriist
- [Tööriistaotsing](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  mis lisab `tool_search` ja `call_tool` abifunktsioonid suurte tööriistakastide jaoks
- [Oskused](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Eelversioon**)

Mõnda agenditööriista ei saa tööriistakasti lisada, sealhulgas
[funktsioonikutseid](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Kõik tööriistatüübid pole saadaval igas regioonis ega kõigi mudelitega.

## Kuidas tööriistakast agentidega ühendub

Tööriistakast on MCP-server, millele pääseb ligi Streamable HTTP kaudu. Helistajad saadavad
Microsoft Entra kandjatõendi ulatusele `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Tekstiline kirjeldus:* agent või MCP-klient saadab Entra
tõendiga MCP-päringuid ühte tööriistakasti lõpp-punkti. Tööriistakast edastab iga kutse vastavale
MCP-serverile, OpenAPI tööriistale, A2A agendile või sisseehitatud tööriistale, kasutades
projekti ühendustes talletatud mandaate.

Levinud ühendusviisid:

- **Hostitud agendid** Microsofti hallatavate
  [Pythoni ja .NET-i integratsioonidega](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (vt [hostitud agendid](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** koos [Foundry Toolboxi kasutamine LangChainiga](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Mis tahes MCP-klient**, näiteks MCP Inspector või selle
  õppetunni Pythoni klient, et kontrollida, milliseid tööriistu tööriistakast pakub.

Tööriistakastil on kaks [lõpp-punkti mustrit](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Roll | Lõpp-punkt | Kasutus |
| --- | --- | --- |
| Tarbija | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Ühendage agendid; pakub alati `default_version` |
| Arendaja | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Konkreetse versiooni testimine enne selle kasutusele võtmist |

`{project_endpoint}` näeb välja nii
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Kinnitamise eest vastutab teie agent

Tööriistakastis saab tööriista märkida `require_approval=always`. Lõpp-punkt **ei
blokeeri** `tools/call` selle tööriista kasutamist: agent saab seda endiselt kutsuda, ilma et kelleltki
küsitaks. Agendi enda kood peab kasutajale näitama tööriista nime ja
argumente, ootama kinnitust ning tegema kutse alles seejärel. Ainult süsteemiviip
seda ei taga. Vt
[Tööriista kinnitamise jõustamine](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
kinnitamise juhiseid jaotises [LLM-i lisamine kliendile](../03-llm-client/README.md),
ja tüübitud`yes` kinnitust
[õppetunnis 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Tööriistade loetlemine ei käivita neid. Selle õppetunni näited loetlevad ainult tööriistu.

## Enne alustamist

Teil on vaja:

- Olemasolevat Foundry projekti, milles on juba tööriistakast. Selle loomiseks järgige juhiseid
  [Tööriistakasti loomine ja haldamine](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  või [tööriistakasti kiirjuhendit](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Projekti **Foundry kasutaja** rolli
  ([eeltingimusi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Azure’i [CLI-d](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  sisselogimisega `az login` projekti omaniku rentnikusse.
- MCP Inspectori jaoks Node.js 26.14.0 LTS ja Pythoni kliendi jaoks Python 3.13.

### Tööriistakasti lõpp-punkti hankimine

Kasutage **tarbija** lõpp-punkti. Valige üks järgmistest viisidest:

- Valige VS Code’is **Foundry Toolkit** tegevusribal. Jaotises
  **Minu ressursid**, laiendage projekti ja seejärel **Tööriistad**. Vahekaardil **Toolboxes**
  kopeerige veeru **Endpoint URL** väärtus.
- Või käivitage `azd ai toolbox show <toolbox-name>` ja moodustage URL ülaltoodud
  tarbija mustri järgi.

Salvestage see keskkonnamuutujasse. PowerShellis:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

Bashis:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## 1. toiming: logige sisse ja hankige tõend

Inspector vajab kandjatõendit. Hankige Foundry jaoks lühiajaline Entra tõend ja
salvestage see keskkonnamuutujasse. Ärge kunagi lisage tõendit URL-i.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Käsitlege tõendit nagu parooli. Ärge kuvage seda, jagage ega lisage lähtekoodihoidlasse.
> Käsureale sisestatud tõendid võivad sattuda shelli ajalukku või protsesside
> loendisse, seega tühjendage muutuja, kui olete lõpetanud (vt
> [Puhastamine](#clean-up-when-you-finish)).

## 2. toiming: tööriistade loetlemine MCP Inspectoriga

Käivitage tööriistakasti vastu fikseeritud versiooniga Inspectori CLI. See saadab `tools/list` päringu ja
väljastab tulemuse.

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

Igal tulemuses oleval tööriistal on `name`nimi, `description`kirjeldus `inputSchema`ja
tööriistakasti tööriistadel lisaks `_meta.tool_configuration.require_approval` väärtus. The
Inspector eemaldab väljastamisel tundlikest päistest tundliku teabe. Inspectori lisavalikute kohta vt
lisateavet [Serveri kontrollimine ja silumine](../13-mcp-inspector/README.md).

## 3. toiming: tööriistade loetlemine Pythoniga

See [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) skript logib sisse, kasutades
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
mis kasutab uuesti teie `az login` seanssi. See loob ühenduse tööriistakastiga, loetleb kõik
tööriistad ning väljastab iga tööriista nime, kinnitussätte ja kirjelduse. See ei
kutsu kunagi tööriista ega väljasta tõendit.

Kaustast `16-foundry-toolbox/python` :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Skript loeb väärtuse `TOOLBOX_ENDPOINT` keskkonnast. Selle asemel võite kopeerida
`.env.example` faili `.env` ja kleepida lõpp-punkti sinna; `.env` Git eirab faili
. Kui muutuja puudub, peatub skript enne sisselogimist.

Skripti põhiosa saadab tõendi päisena ja küsib tööriistade loendi:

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

`mode="auto"` võimaldab kliendil kasutada vanemat ühenduse loomise käepigistust, kui
server seda vajab. Skript väljastab kliendi tegelikult läbi räägitud protokolliversiooni,
nii et näete, millist versiooni teie tööriistakast kasutas.

Näidisväljund (on üksnes illustratiivne; teie tööriistade nimed, versioon ja kirjeldused
on teistsugused):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Kui `send_email` kasutaks agent, peaks agendi kood enne selle kutsumist
kasutajalt luba küsima.

## Muud programmeerimiskeeled

Microsoft haldab tööriistakasti integratsioone ainult **Pythoni ja .NET-i jaoks** ning seepärast ei sisalda see
õppetund TypeScripti, Java ega Rusti näiteid. Tööriistakasti kutsumiseks
muust keelest kasutaksite lihtsat MCP Streamable HTTP klienti, hangiksite ise
Entra tõendi ulatusele `https://ai.azure.com/.default`ja rakendaksite ise hostitud agendi
käitusaja lepingu
([Tööriistakasti kasutamine hostitud agendiga](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Muude keelte näited on plaanis lisada, kui seda saab näidata ilma
kohandatud sisselogimiskoodita.

## Tõrkeotsing

| Sümptom | Mida kontrollida |
| --- | --- |
| HTTP 401 | Tõend on aegunud või selle ulatus on vale. Hankige uus tõend ulatusele `https://ai.azure.com/.default`. |
| HTTP 403 | Juurdepääsu kontrollitakse kahes kohas: teie identiteeti tööriistakasti kasutamisel ja tööriistakasti juurdepääsu igale allavoolu tööriistale. Kontrollige esmalt projekti, versiooni ja oma rolli; vt [Tööriistakasti autentimine](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Tööriistu pole või neid on oodatust vähem | Kontrollige tööriistakasti nime ja seda, kas vaikeversioonis on vajalikud tööriistad. MCP-, A2A- või OpenAPI-tööriistade puhul kontrollige nende ühendusi ja õigusi. Sisseehitatud tööriistade ettevalmistamine võib veel käia; oodake mõni sekund ja proovige uuesti. |
| Uue versiooni tööriistu ei kuvata | Tarbija lõpp-punkt pakub ainult vaikeversiooni. [Edenda versiooni](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), või testi seda arendaja lõpp-punktiga. |
| Midagi muud | Järgi [tõrkeotsingu juhiseid](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) ja [diagnoosi avastamise tõrkeid](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Ära kunagi lisa tugipäringutele tokeneid. |

## Kontrolli, kas said aru

1. Milline on hallatav MCP-lõpp-punkt: Foundry Toolkit või Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit on VS Code’i laiendus.*
2. Tööriist on märgitud `require_approval=always`. Kas tööriistakast keeldub
   `tools/call` mida keegi pole heaks kiitnud? *Ei. Sinu agendi kood peab kasutajalt küsima
   kõigepealt.*
3. Miks kasutada agentides tarbija lõpp-punkti? *vaikimisi
   versiooni, seega saad uue versiooni edendada ilma agendi koodi muutmata.*

## Kokkuvõte ja järgmine samm

Foundry Toolbox koondab mitmesugused tööriistad ühe MCP-lõpp-punkti taha ja on autentitud
Microsoft Entra ID-ga. Loetlesid selle tööriistad Inspectorit ja Pythonit kasutades
neist ühtegi käivitamata. Pea meeles [keskkond korrastada](#clean-up-when-you-finish),
ning seejärel naasta [õpiteekonna juurde](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->