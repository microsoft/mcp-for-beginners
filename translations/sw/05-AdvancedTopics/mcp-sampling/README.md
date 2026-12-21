# Ita modeli moja kwa moja

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tumia Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, na
`azure-identity` **1.27.1**, zilizowekwa katika [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Hatua ya 5 · Juu · Dakika 60–120 zilizokadiriwa**, bila kujumuisha usanidi, upakuaji,
na utoaji wa rasilimali za wingu. Kamilisha [Moduli ya 09](../../09-CaseStudy/README.md)
na uandae [mazingira ya majaribio ya ndani](../README.md#run-and-validate).
Mtoa huduma wa modeli hutoa huduma inayozalisha majibu ya modeli.
API ya Responses ndiyo kiolesura cha mtoa huduma kinachotumika hapa kuomba uzalishaji.

## Malengo ya kujifunza

- Chagua vigezo vya uzalishaji kwa uchimbaji wa taarifa, ufafanuzi na kujadiliana mawazo.
- Weka mipaka ya ukubwa wa ingizo, ukubwa wa toleo, muda wa kusubiri na gharama.
- Unganisha moja kwa moja na mtoa huduma badala ya kutumia MCP Sampling ambayo imeacha kutumika.
- Tenganisha malengo ya kurudiwa kwa matokeo na mambo ambayo huduma ya modeli haihakikishi.
- Weka idhini ya binadamu na vitambulisho vya mtoa huduma nje ya ingizo la modeli lisiloaminika.

## Muundo wa usanifu

Seva ya [uzalishaji](../../../../05-AdvancedTopics/samples/generation_server.py) hutoa `generate`
zana kupitia SDK rasmi ya MCP. Huita uwekaji wa modeli ya Microsoft Foundry
uliowekwa kupitia API ya Responses inayooana na OpenAI. Usafirishaji wa MCP
husafirisha ombi la zana na matokeo; hauchagui wala kuendesha modeli.

| Kazi | Jitihada za kufikiri | Idadi ya juu ya tokeni za toleo |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Hivi ni vigezo vilivyowekwa na programu, si sehemu za MCP wala vigezo vya modeli
vinavyoungwa mkono kote. Sampuli hii hutumia jitihada za kufikiri za GPT-5 kupitia API ya Responses;
chagua uwekaji unaounga mkono vyote viwili. Jitihada kubwa zaidi zinaweza kuongeza muda wa kusubiri na
matumizi ya tokeni za kufikiri. Kikomo cha `max_output_tokens` tokeni kinajumuisha za kufikiri na
toleo linaloonekana, kwa hiyo jibu linaweza kuwa halijakamilika ikiwa bajeti ni ndogo mno.
Vigezo visivyotumika lazima vishindwe kwa kuonyesha wazi; usijaribu tena kimyakimya ukitumia
modeli nyingine au kuondoa vidhibiti.

Jitihada za kufikiri hudhibiti kiasi cha kufikiri kwa modeli; si kidhibiti cha
nasibu na **hazihakikishi matokeo yasiyobadilika**. Mabadiliko ya toleo la mtoa huduma,
miundombinu na shughuli zisizo bainifu yanaweza kubadilisha majibu.
Weka toleo la uwekaji ikiwa linaungwa mkono, hifadhi ingizo za tathmini na vitambulisho vya mtoa huduma,
na linganisha vipimo vya ubora badala ya kuahidi
kurudia matokeo yanayolingana kikamilifu, hadi kiwango cha baiti.

## Endesha ukitumia uwekaji wako

Kuitisha modeli iliyosanidiwa kunaweza kutozwa; tumia uwekaji ulioidhinishwa
na ufuatilie bajeti.

Kutoka `05-AdvancedTopics`, sakinisha mahitaji yaliyowekwa, ingia katika akaunti ukitumia
`az login`, na uweke endpoint na **jina halisi la uwekaji wako**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Endpoint lazima itumie HTTPS na iishie kwa `/openai/v1/`. `DefaultAzureCredential`
hupata tokeni ya huduma ya Foundry; hakuna ufunguo wa API wala tokeni ya ufikiaji ya mtumiaji
inayowekwa katika hoja ya zana. Toa jukumu la kuitisha modeli linalohitajika pekee.
Endesha mchakato huu wa stdio kutoka kwa mwenyeji wa MCP, au usanidi mwenyeji auanzishe.
Usitume vidokezo visivyo na muundo maalum vyenye vitambulisho au data binafsi.

Seva hukagua urefu wa ingizo na enum ya kazi, hutuma
uwekaji ulioainishwa wazi na kigezo kilicho na mipaka, na hukataa majibu ya mtoa huduma
ambayo hayajakamilika au ni tupu. Hitilafu za mtoa huduma huwa hitilafu za zana za MCP badala ya
jibu lililobuniwa. Kagua sera ya hitilafu na majaribio tena kabla ya kuongeza majaribio ya kiotomatiki kwa
operesheni inayolipishwa.

## Jaribu bila ufikiaji wa wingu

```powershell
python -m pytest tests\test_providers.py -q
```

Majaribio huingiza mtoa huduma wa kubeza na kuthibitisha vigezo halisi vya ombi la SDK,
ushughulikiaji wa majibu yasiyokamilika na uenezaji wa hitilafu. Hawayajaribu uzalishaji wa moja kwa moja wa
Foundry, unaohitaji uwekaji uliosanidiwa na vitambulisho.
Majaribio ya kubeza hayathibitishi upatikanaji wa eneo, uungwaji mkono wa modeli au
idhini ya moja kwa moja.

## Udhibiti wa binadamu

Mipangilio ya uzalishaji si idhini, na kuita modeli si bure. Tenganisha
masuala haya matatu:

| Suala | Limefundishwa wapi |
| --- | --- |
| **Gharama**: weka mipaka ya tokeni, muda wa kusubiri, ulinganifu wa shughuli na matumizi ya fedha kwa mtoa huduma | [Upanuzi: vikomo vya gharama za mtoa huduma](../mcp-scaling/README.md) na vigezo vilivyowekwa hapo juu |
| **Idhini**: idhinisha kabla zana haijatuma ujumbe, kutumia fedha au kurekebisha data | [Mbinu za usalama: tathmini ombi la zana](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Ingizo linalokosekana**: seva inahitaji thamani isiyo nyeti kutoka kwa mtumiaji | [Maombi ya mizunguko mingi ya 3.18](../../03-GettingStarted/18-multi-round-trip/README.md) |

Tumia 3.18 kukusanya ingizo linalokosekana pekee. Seva hurudisha
`resultType: "input_required"` pamoja na ombi la elicitation, kisha mteja
hujaribu tena simu ya awali kwa jibu la mtumiaji. Jibu hilo ni ingizo, si
idhini ya kutumia fedha, na si MCP Sampling: somo hili huita
mtoa huduma wa modeli yenyewe.
Tumia stderr au OpenTelemetry kwa kumbukumbu za uendeshaji; ikiwa unadumisha kumbukumbu za itifaki,
zingatia thamani ya
`io.modelcontextprotocol/logLevel` ya kila ombi kutoka kwa mpigaji na usitoe kumbukumbu ya itifaki bila hiyo.

## Zoezi

Ongeza kigezo kilichojaribiwa cha kufanya muhtasari chenye bajeti ndogo zaidi ya toleo. Kipime
kwa kutumia ingizo zilezile kama `explain`, pima muda wa kusubiri na ubora wa majibu, na
rekodi toleo la uwekaji. Eleza kwa nini kubadilisha jitihada za kufikiri si
dhamana ya usahihi au kutobadilika kwa matokeo.

## Dokezo kuhusu mfumo wa zamani

MCP Sampling imeacha kutumika katika `2026-07-28`; utekelezaji mpya unapaswa kuita
API za watoa huduma moja kwa moja. Wakati wa kudumisha uoanifu, maombi ya sampling
hutumia MRTR badala ya simu `sampling/createMessage` zisizoombwa. Usiongeze uwezo wa
sampling kwenye mfano.

## Kagua na ufupishe

Je, kuweka jitihada za kufikiri kuwa `none` kunahakikisha jibu lilelile kila mara?
Hapana. Uwekaji na mtoa huduma bado wanaweza kutoa matokeo tofauti. MCP husafirisha
ombi la zana; mtoa huduma aliyesanidiwa huzalisha matokeo na lazima atekeleze
vidhibiti vyake vya ufikiaji na gharama.

## Marejeo

- [Vipengele vilivyoacha kutumika](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Endpoint ya Foundry inayoendana na OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Nini kinafuata

**Iliyotangulia:** [uelekezaji](../mcp-routing/README.md) ·
**Ifuatayo:** [upanuzi](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->