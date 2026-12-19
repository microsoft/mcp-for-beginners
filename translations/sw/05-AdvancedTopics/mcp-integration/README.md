# Unganisha MCP na huduma za AI za kampuni

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tumia Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, na
`azure-ai-ml` **1.35.2**, iliyowekwa katika [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Hatua ya 5 · Juu · Dakika 60–120 zinazokadiriwa**, bila kujumuisha usanidi, upakuaji,
na utoaji wa rasilimali za wingu. Kamilisha [Module 09](../../09-CaseStudy/README.md)
kabla ya kurejea kwenye somo hili. Kwa mazingira ya majaribio ya ndani, fuata
[usanidi wa moduli](../README.md#run-and-validate).
Udhibiti wa ufikiaji unaotegemea majukumu (RBAC) hutoa ruhusa kupitia majukumu yaliyokabidhiwa.
Microsoft Foundry hutoa huduma za kuunda programu za AI. Azure
Machine Learning (Azure ML) hutoa huduma za kusimamia kazi na modeli za ML.

## Malengo ya kujifunza

- Tumia modeli ya Azure OpenAI/Foundry iliyosanidiwa kutoka kwenye zana ya MCP.
- Unganisha wakala wa Microsoft Foundry kwenye zana kupitia kiteja rasmi cha MCP.
- Wasilisha bomba la Azure ML lililosanidiwa na mwendeshaji, na ufichue metadata ya modeli.
- Weka kitambulisho cha wingu na uteuzi wa rasilimali nje ya ingizo linalodhibitiwa na modeli.

## Chagua mfano

Faili hizi za chanzo hutumia SDK za sasa. Majaribio yake hutumia watoa huduma wa kuigiza na
vituo rasmi vya MCP:

| Muunganisho | Chanzo | Mpaka |
| --- | --- | --- |
| Uzalishaji wa modeli wa moja kwa moja | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Zana ya MCP hutumia uwekaji wa Responses API uliosanidiwa |
| Uratibu wa wakala wa Foundry | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Mwenyeji huunganisha miito ya vitendaji iliyoidhinishwa na MCP ya kisasa |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Seva ya ndani hufichua kazi iliyokaguliwa na toleo halisi la modeli iliyosajiliwa |

MCP husafirisha maombi, miundo ya data na matokeo. Utabiri wa modeli,
hali ya mazungumzo ya wakala na rasilimali za kompyuta za ML hubaki kuwa huduma zilizo nje ya itifaki.
Ugunduzi wala ufafanuzi wa zana hautoi ruhusa ya kuzitumia.

## Usanidi wa modeli na wakala wa moja kwa moja

Fuata [uzalishaji wa moja kwa moja kutoka kwa mtoa huduma](../mcp-sampling/README.md) kwa
endpoint inayooana na OpenAI na [muunganisho wa Foundry](../mcp-foundry-agent-integration/README.md)
kwa endpoint ya mradi. Tumia jina halisi la uwekaji kutoka kwenye rasilimali yako,
si jina la modeli lililonakiliwa kutoka kwenye mafunzo. Aina za endpoint haziwezi kubadilishana.

`DefaultAzureCredential` hutumia utambulisho wako wa usanidi ulioidhinishwa au utambulisho unaosimamiwa wa
uwekaji. Toa majukumu yanayohitajika tu kwa kila huduma.
Tokeni ya bearer ya huduma ya modeli si tokeni ya ufikiaji ya MCP; usiipitishie
kwenda kwenye rasilimali nyingine.

## Usanidi wa Azure ML

Mfano wa ML haukubali usajili, modeli, njia ya mfumo wa faili,
au kazi ya programu inayoweza kutekelezwa kiholela kwenye hoja za zana yake. Mwendeshaji huweka:

| Kigezo | Thamani |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Usajili wenye nafasi ya kazi |
| `AZURE_RESOURCE_GROUP` | Kikundi cha rasilimali cha nafasi ya kazi |
| `AZURE_ML_WORKSPACE` | Nafasi ya kazi iliyopo |
| `AZURE_ML_JOB_FILE` | Njia kamili ya kazi iliyokaguliwa/YAML ya bomba |
| `AZURE_ML_MODEL_NAME` | Jina la modeli iliyosajiliwa iliyopo |
| `AZURE_ML_MODEL_VERSION` | Toleo halisi la modeli iliyosajiliwa |

Kutoka `05-AdvancedTopics`, huku mahitaji yaliyowekwa yakisakinishwa na
utambulisho ulioidhinishwa:

```powershell
python samples\ml_server.py
```

Sanidi mwenyeji wako wa MCP ili azindue amri hiyo ya stdio. `model_metadata` husoma
utambulisho na toleo la modeli iliyosanidiwa. `submit_pipeline` hupiga
`MLClient.jobs.create_or_update` kwa kutumia kazi iliyopakiwa na `load_job`; zana
hurejesha jina, kitambulisho na hali ya uwasilishaji, badala ya kudai kuwa umekamilika.
YAML iliyokaguliwa lazima irejelee rasilimali za kompyuta, mazingira na data za ingizo zilizoidhinishwa.

**Uwasilishaji wa bomba ni kitendo chenye athari za baadaye na unaweza kutoza gharama.** Hitaji idhini ya mwenyeji
na Azure RBAC kabla ya utekelezaji. Ufafanuzi wa/vitendo visivyoweza kurudiwa bila matokeo maradufu
ni vidokezo, si njia ya kutekeleza udhibiti. Usifichue mchakato huu wa ndani
kama huduma ya mbali isiyo na uthibitishaji, wala usijaribu tena kiotomatiki
uwasilishaji usio na uhakika. Kuweka endpoint mpya ya modeli mtandaoni ni kazi ya
mwendeshaji kimakusudi, si kitendo kinachofichwa ndani ya ugunduzi wa modeli.

## Uthibitishaji na zoezi

```powershell
python -m pytest tests\test_providers.py -q
```

Majaribio hutumia aina za modeli za SDK za sasa na viigizaji kwa shughuli za wingu/zinazolipiwa.
Hayajaribu uzalishaji wa moja kwa moja wa Foundry, uundaji wa wakala, uwasilishaji wa Azure ML,
ufikiaji wa modeli au uwekaji. Yajaribu haya kwa kutumia vitambulisho na
rasilimali zilizotolewa; tabia ya viigizaji haithibitishi ruhusa za moja kwa moja au upatikanaji wa
modeli.

Chagua muunganisho mmoja na uweke wazi mipaka ya utambulisho, idhini, uhifadhi wa data na
gharama. Jaribu hitilafu ya mtoa huduma na operesheni iliyokataliwa kabla ya kuendesha
zoezi la moja kwa moja. Hifadhi vitambulisho vya kazi zilizorejeshwa ili mwendeshaji aweze kukagua au
kughairi kazi bila kuiwasilisha tena.

## Kagua na ufupishe

Ikiwa `submit_pipeline` hurejesha kitambulisho cha kazi, je, mafunzo yamekamilika? Hapana. Kitambulisho hicho
huthibitisha uwasilishaji, si ukamilishaji; kagua hali ya kazi kando. Mwenyeji
lazima aidhinishe kitendo chenye athari za baadaye, na vitambulisho vya wingu hubaki tofauti na
idhini ya MCP.

## Marejeleo

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Miito ya vitendaji ya Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Usaidizi wa Azure OpenAI SDK](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Nini kinafuata

**Iliyotangulia:** [Uchunguzi kifani wa Module 09](../../09-CaseStudy/README.md) ·
**Inayofuata:** [maudhui ya aina nyingi](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->