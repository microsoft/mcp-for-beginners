# Unganisha mawakala wa Microsoft Foundry na MCP ya sasa

Somo hili linatumia [vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tumia Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, na `openai` **3.44.0**, zilizofungwa kwenye matoleo katika
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Hatua ya 5 · Ya juu · Makadirio ya dakika 60–120**, bila kujumuisha usanidi, upakuaji,
na uwekaji wa rasilimali za wingu. Kamilisha [Moduli ya 09](../../09-CaseStudy/README.md)
na [somo la Entra la Hatua ya 3](../mcp-security-entra/README.md). Majaribio ya nje ya mtandao
hayahitaji mradi wa Foundry; daraja la moja kwa moja linauhitaji.
Udhibiti wa ufikiaji unaotegemea majukumu (RBAC) hutoa ruhusa kupitia majukumu yaliyokabidhiwa.

## Malengo ya kujifunza

- Gundua seva halisi ya MCP na ufanye zana zake zipatikane kwa wakala wa Foundry.
- Sanidi endpoint ya mradi na model deployment iliyopo.
- Elekeza miito ya function ya wakala kupitia mteja rasmi wa MCP aliyefungwa kwenye toleo maalumu.
- Hitaji idhini, hifadhi data ya chanzo, na onyesha hitilafu za zana.
- Safisha mazungumzo na matoleo ya wakala yaliyoundwa na programu.

## Kwa nini utumie daraja la upande wa mwenyeji

Mfano huu unatumia **zana za function za Foundry pamoja na mteja rasmi wa MCP**
kuratibu zana, kuomba idhini, na kushughulikia majibu. Haudhanishi
kwamba kiunganishi asilia cha MCP kinachopangishwa kinaunga mkono toleo lengwa.

Hili [daraja](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) linaunda `PromptAgentDefinition` lenye
`FunctionTool` skimu zilizogunduliwa kutoka kwenye seva ya MCP. Mwenyeji wa ndani hutekeleza
miito ya function iliyoidhinishwa kwa kutumia `Client(..., mode="2026-07-28")`, kisha hutuma
`function_call_output` vipengee tena kupitia Foundry Responses API. Orodha
ya vinavyoruhusiwa ina zana ya kusoma pekee `route_query` tu.

Microsoft Foundry ni jina la bidhaa; kifurushi cha Python bado ni
`azure-ai-projects`. SDK iliyosakinishwa inatumia `agents.create_version` na
`get_openai_client()`, si threads/runs za Persistent Agents API ya zamani.
Kila ombi la Responses linajumuisha `AgentReference` iliyofungwa kwenye
toleo la wakala lililoundwa. Daraja halitumii endpoint ya wakala ya majaribio pekee wala
kubadilisha kimyakimya hadi toleo jipya zaidi lililoundwa na mchakato mwingine.

## Daraja dhidi ya Toolkit na Toolbox

Daraja la somo hili ni mbinu ya kozi, si bidhaa ya Microsoft: msimbo
wa mwenyeji wako hutoa zana za MCP kwa wakala wa Foundry kama zana za function na kuidhinisha kila
mwito. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ni tofauti: ni endpoint ya MCP inayodhibitiwa katika mradi wa Foundry. Zana ya Toolbox
iliyowekwa alama `require_approval=always` haizuii `tools/call`, kwa hivyo msimbo wa wakala
bado lazima umwombe mtumiaji kwanza, kama daraja hili linavyofanya. Uoanifu wa Toolbox na
MCP 2026-07-28 **haujajaribiwa**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) ni
kiendelezi cha VS Code. Linganisha vyote vitatu katika
[Toolkit dhidi ya Toolbox dhidi ya daraja](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Endesha daraja

Kuunda wakala na kuita modeli kunaweza kutoza gharama; tumia
mradi ulioidhinishwa wenye bajeti.

Kutoka `05-AdvancedTopics`, sakinisha utegemezi uliofungwa kwenye matoleo maalumu, ingia kwa kutumia
`az login`, na utumie endpoint inayoonyeshwa na **mradi wako** wa Foundry:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Ipe utambulisho wako ruhusa zinazohitajika za mradi na modeli. Upatikanaji wa modeli,
zana na maeneo hutofautiana; thibitisha katika mradi wako badala
ya kutegemea orodha isiyobadilika ya maeneo au jina la modeli lililowekwa moja kwa moja kwenye msimbo.

Daraja linazindua [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) kama
mchakato mdogo wa stdio wa ndani. Kwa kila zana inayoombwa, kagua hoja zake halisi
na uandike `yes` ili kuidhinisha. Ingizo lingine lolote linakataa operesheni. Wakala
hawezi kupanua orodha ya vinavyoruhusiwa. Mzunguko unasimama baada ya majibu sita au machache zaidi.

Matokeo ya zana huhifadhi sehemu ya `source` kwa ajili ya asili ya data. Lebo ya chanzo si
nukuu ya chanzo cha nje; unapotumia utafutaji wa wavuti badala yake, hifadhi URL na tarehe
na uthibitishe madai kwa kujitegemea. Matokeo ya zana si maagizo yanayopaswa kuaminiwa.

## Notebooks

Tumia [notebook ya Python](./mcp_support_python.ipynb) kuendesha daraja hilo hilo.
Hii [notebook ya nje ya mtandao](./mcp_support_local.ipynb) inajaribu ugunduzi, zana,
rasilimali, prompt na MRTR bila vitambulisho vya Azure.

Notebook ya ndani inafundisha mipaka ya uunganishaji na uratibu wa zana
kabla ya kuita Foundry.

## Mipaka ya majaribio

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Majaribio yanaunda instansi za aina za modeli za Foundry SDK ya sasa, yanaiga mteja wa wingu,
na kuunganisha mteja halisi wa kisasa wa MCP kwenye seva ya somo. Yanashughulikia
uidhinishaji na ukataaji, uwasilishaji wa matokeo, ukataaji wa zana zisizojulikana, na usafishaji.
Programu inafuta tu mazungumzo na toleo la wakala ililounda.
Hitilafu zinaendelea kuonekana, zikiwemo hitilafu za usafishaji.

Majaribio ya nje ya mtandao hayajaribu uundaji wa wakala wa Foundry wa moja kwa moja, uitaji wa modeli,
utozaji, au uidhinishaji wa Entra; hayo yanahitaji rasilimali zilizosanidiwa na
vitambulisho. Majaribio pia hayathibitishi uoanifu wa adapta asilia
ya MCP inayopangishwa. Usibadilishe daraja
kwa zana ya MCP inayopangishwa hadi uthibitishe ugunduzi wake, majadiliano ya toleo,
uelekezaji wa HTTP, [maombi ya mizunguko mingi ya mawasiliano](../mcp-protocol-features/README.md#mrtr)
(MRTR), na jinsi uidhinishaji unavyofanya kazi. MRTR huwezesha seva kuomba ingizo
kabla ya mteja kujaribu tena operesheni kwa kutumia jibu hilo.

## Usalama wa uwekaji

Kwa stdio, pata vitambulisho vya mtoa huduma kutoka kwenye mazingira au utambulisho
unaodhibitiwa. Usitume kamwe token ya Foundry kama token ya MCP. Rasilimali ya mbali ya MCP
inahitaji kitambulisho chake chenye audience maalumu, metadata ya rasilimali iliyolindwa, na
ukaguzi wa uidhinishaji; angalia [Entra ID](../mcp-security-entra/README.md).
Usitumie vichwa maalumu vya Authorization visivyo na vizuizi au uidhinishaji wa kiotomatiki kama
njia ya mkato.

## Zoezi

Badilisha zana ya majaribio iliyo kwenye orodha ya vinavyoruhusiwa kwa mojawapo ya
[zana za utafutaji](../web-search-mcp/README.md)zilizojaribiwa. Hifadhi skimu yake na
URL za chanzo, hitaji idhini, na ongeza majaribio ya miito iliyokataliwa na hitilafu
za kikomo cha kasi. Endesha zoezi la wingu tu kwa mradi ulioidhinishwa wenye bajeti.

## Ukaguzi na muhtasari

Je, ombi la zana la modeli huendesha zana moja kwa moja? Hapana. Daraja hukagua
orodha yake ya vinavyoruhusiwa na kumwomba mtumiaji aidhinishe hoja halisi. Hutuma
matokeo tofauti kwa Foundry na kusafisha rasilimali ilizounda.

## Marejeleo

- [Uiti wa function wa Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Mawakala wa prompt wa Foundry](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Nini kinafuata

**Iliyotangulia:** [utafutaji wa wavuti wa wakati halisi](../mcp-realtimesearch/README.md) ·
**Inayofuata:** [uhandisi wa muktadha](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->