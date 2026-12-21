# Microsoft Foundry agentide ühendamine praeguse MCP-ga

See õppetund on suunatud [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kasuta Pythonit **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, ja `openai` **3.44.0**, fikseeritud failis
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. etapp · Edasijõudnutele · Hinnanguliselt 60–120 minutit**, välja arvatud seadistamine, allalaadimised
ja pilveressursside ettevalmistamine. Lõpeta [moodul 09](../../09-CaseStudy/README.md)
ja [Entra 3. etapi õppetund](../mcp-security-entra/README.md).
Võrguühenduseta testid ei vaja Foundry projekti, kuid reaalajas sild küll.
Rollipõhine juurdepääsu reguleerimine (rollipõhine juurdepääsu reguleerimine) annab õigused määratud rollide kaudu.

## Õpieesmärgid

- Avasta päris MCP-server ja tee selle tööriistad Foundry agendile kättesaadavaks.
- Seadista projekti lõpp-punkt ja olemasolev mudelijuurutus.
- Suuna agendi funktsioonikutsed ametliku, kindlale versioonile lukustatud MCP-kliendi kaudu.
- Nõua heakskiitu, säilita lähteandmed ja kuva tööriistavead.
- Puhasta rakenduse loodud vestlused ja agendiversioonid.

## Miks kasutada hostipoolset silda

See näide kasutab **Foundry funktsioonitööriistu ja ametlikku MCP-klienti**
tööriistade orkestreerimiseks, heakskiidu küsimiseks ja vastuste käsitlemiseks. See ei
eelda, et majutatud omatoimeline MCP-ühendus toetab sihtversiooni.

See [sild](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) loob `PromptAgentDefinition` koos
`FunctionTool` MCP-serverist avastatud skeemidega. Kohalik host käivitab
heakskiidetud funktsioonikutsed, kasutades `Client(..., mode="2026-07-28")`, seejärel saadab
`function_call_output` üksused tagasi Foundry Responses API kaudu. Lubatud loend
sisaldab ainult kirjutuskaitstud `route_query` tööriista.

Microsoft Foundry on toote nimi; Pythoni paketi nimi jääb
`azure-ai-projects`. Installitud SDK kasutab `agents.create_version` ja
`get_openai_client()`, mitte lõime/vanemast Persistent Agents API-st pärinevaid käivitusi.
Iga Responsesi päring sisaldab `AgentReference` loodud agendiversiooniga seotud
versiooni. Sild ei kasuta ainult eelvaates saadaolevat agendi lõpp-punkti ega lülitu märkamatult uusimale versioonile, mille on loonud mõni teine protsess.
versioonile.

## Sild vs. Toolkit vs. Toolbox

Selle õppetunni sild on kursuse lahendus, mitte Microsofti toode: sinu hosti
kood pakub Foundry agendile MCP-tööriistu funktsioonitööriistadena ja kiidab iga
kutse heaks. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
on teistsugune: Foundry projekti hallatav MCP-lõpp-punkt. Toolboxi tööriist, millel on märge
„ `require_approval=always` ei blokeeri `tools/call`“, seega peab agendi kood
endiselt esmalt kasutajalt küsima, nagu see sildki teeb. Toolboxi ühilduvust
MCP 2026-07-28-ga **pole testitud**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) on
VS Code'i laiendus. Võrdle kõiki kolme lahendust:
[Toolkit vs. Toolbox vs. sild](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Käivita sild

Agendi loomine ja mudeli käivitamine võivad olla tasulised; kasuta volitatud
eelarvega projekti.

Ava `05-AdvancedTopics`installi fikseeritud versioonidega sõltuvused, logi sisse käsuga
`az login`ja kasuta aadressi, mida näitab **sinu** Foundry projekt:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Anna oma identiteedile vajalikud projekti- ja mudeliõigused. Mudelite,
tööriistade ja piirkondade saadavus on erinev; kontrolli seda oma projektis, mitte ära tugine kindlale piirkondade loendile või kõvakodeeritud mudelinimele.
selle asemel.

Sild käivitab [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) kohaliku
stdio-alamprotsessina. Kontrolli iga taotletud tööriista puhul selle täpseid argumente
ja sisesta `yes` heakskiitmiseks. Iga muu sisendiga toiming keelatakse. Agent ei
saa lubatud loendit laiendada. Tsükkel peatub hiljemalt kuue vastuse järel.

Tööriista tulemused säilitavad `source` päritolu välja. Allika silt ei ole
väline viide; veebiotsingut kasutades säilita URL-id ja kuupäevad ning
kontrolli väiteid sõltumatult. Tööriista väljund pole usaldusväärne juhis.

## Märkmikud

Kasuta [Pythoni märkmikku](./mcp_support_python.ipynb) sama silla käivitamiseks.
Võrguühenduseta märkmik [harjutab avastamist, tööriistu,](./mcp_support_local.ipynb) ressursse, viipasid ja MRTR-i.
Kohalik märkmik õpetab ühenduse loomist ja tööriistade orkestreerimise piire

enne Foundry käivitamist.
Foundry käivitamist.

## Piiride testimine

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Testid loovad praegused Foundry SDK mudelitüübid, matkivad pilveklienti
ja ühendavad õppetunni serveriga tegeliku nüüdisaegse MCP-kliendi. Need hõlmavad
heakskiitu ja keeldumist, tulemuse edastamist, tundmatute tööriistade tagasilükkamist ja puhastamist.
Programm kustutab ainult enda loodud vestluse ja agendiversiooni.
Veateated jäävad nähtavaks, sealhulgas puhastamisega seotud vead.

Võrguühenduseta testid ei hõlma Foundry agendi loomist reaalajas, mudeli käivitamist,
arveldamist ega Entra autoriseerimist; need nõuavad seadistatud ressursse ja
mandaate. Testid ei tõenda ka majutatud MCP-adapteri omatoimelist
ühilduvust. Ära asenda silda
majutatud MCP-tööriistaga enne, kui oled kontrollinud selle avastamist, versiooniläbirääkimist,
HTTP-suunamist, [mitme edasi-tagasi vooruga päringuid](../mcp-protocol-features/README.md#mrtr)
(MRTR-i)ja autoriseerimiskäitumist. MRTR võimaldab serveril enne seda sisendit küsida,
kui klient proovib toimingut vastusega uuesti.

## Juurutuse turvalisus

stdio puhul hangi teenusepakkuja mandaadid keskkonnast või hallatud
identiteedist. Ära saada Foundry luba MCP-loana. Kaug-MCP-ressurss
vajab oma sihtrühmaga seotud mandaati, kaitstud ressursi metaandmeid ja
autoriseerimiskontrolle; vaata [Entra ID-d](../mcp-security-entra/README.md).
Ära kasuta otseteena piiranguteta kohandatud Authorization-päiseid ega automaatset heakskiitu.
ega automaatset heakskiitu.

## Harjutus

Asenda lubatud loendis olev näidistööriist ühe testitud
[otsingutööriistaga](../web-search-mcp/README.md). Säilita selle skeem ja allika
URL-id, nõua heakskiitu ning lisa testid keelatud kutsete ja päringukiiruse piirangu
ületamise korral. Tee pilveharjutust ainult volitatud projekti ja eelarvega.

## Kontrolli ja tee kokkuvõte

Kas mudeli tööriistataotlus käivitab tööriista automaatselt? Ei. Sild kontrollib
selle lubatud loendist ja palub kasutajal täpsed argumendid heaks kiita. See saadab
Foundryle eraldi tulemuse tagasi ja puhastab enda loodud ressursid.

## Viited

- [Foundry funktsioonikutsed](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry viibaagendid](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Mis järgmiseks

**Eelmine:** [reaalajas veebiotsing](../mcp-realtimesearch/README.md) ·
**Järgmine:** [konteksti kujundamine](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->