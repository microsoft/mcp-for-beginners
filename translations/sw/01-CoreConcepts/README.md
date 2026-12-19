# Dhana kuu za MCP: hosts, clients na servers

**Iliyotangulia:** [Utangulizi wa MCP](../00-Introduction/README.md) ·
**Inayofuata:** [Toleo la tarehe 2026-07-28](./mcp-2026-07-28.md)

Somo hili linahusu [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Dhana Kuu za MCP](../../../translated_images/sw/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Chagua picha iliyo hapo juu ili kutazama video ya hiari ya somo. Huenda ikaonyesha toleo
la awali la itifaki; tumia somo hili kwa muundo wa sasa wa maombi.

Itifaki ya [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
hutoa njia sanifu ya programu kuunganishwa na zana na
data za nje. Muundo mkubwa wa lugha (LLM) huenda ukapendekeza kutumia zana, lakini
programu ndiyo huamua kama itatuma ombi na itashiriki nini.

**Sharti la awali:** Soma [utangulizi](../00-Introduction/README.md). Hakuna
mazingira ya programu, akaunti, au uzoefu wa awali wa MCP unaohitajika kwa
zoezi la kimawazo.

**Muda unaokadiriwa:** dakika 20–40, bila kujumuisha usanidi na upakuaji. Soma
usanifu, vipengele msingi vya seva, mtiririko wa taarifa na mambo muhimu ya kukumbuka, kisha
kamilisha zoezi. Maelezo ya itifaki na msimbo mahususi kwa lugha ni
marejeleo ya hiari; yarudie baada ya somo la kwanza la seva.

## Maneno ya kufahamu

- **Itifaki:** kanuni zilizokubaliwa za kubadilishana ujumbe.
- **Mwenyeji:** programu unayotumia. Mteja wake **client** hutuma ujumbe wa MCP kwa
  **server**, programu inayotoa uwezo.
- **Usafirishaji:** jinsi ujumbe unavyosafiri. Ingizo/na towe sanifu (stdio) huunganisha
  michakato ya ndani; Streamable HTTP hutuma ujumbe kupitia HTTP.
- **JSON-RPC:** muundo wa maombi na majibu ulioandikwa kwa JSON. Aina
  **schema** hueleza muundo na vizuizi vya data, kama vile ingizo za zana.
- **Uwezo:** kipengele kinachotumika. **Ugunduzi** humwezesha mteja kujua kile ambacho
  seva inaweza kufanya; a **URI** ni kitambulisho cha rasilimali.
- **Ombi la safari nyingi za kwenda na kurudi (MRTR):** ombi ambapo seva hurejesha matokeo yanayohitaji
  ingizo, na mteja anaweza kujaribu tena kwa kutumia ingizo lililoombwa.

## Malengo muhimu ya kujifunza

Mwisho wa somo hili, utaweza:

- Kuelewa usanifu wa MCP wa mteja na seva.
- Kutambua majukumu na wajibu wa Hosts, Clients na Servers.
- Kuchanganua vipengele msingi vinavyoifanya MCP kuwa safu ya ujumuishaji inayoweza kunyumbulika.
- Kujifunza jinsi taarifa inavyotiririka katika mfumo ikolojia wa MCP.
- Kueleza ombi salama la zana na kupima uelewa wako kwa mfano.

## Usanifu wa MCP: uchunguzi wa kina zaidi

Mfumo ikolojia wa MCP umejengwa kwa muundo wa mteja na seva. Muundo huu wa moduli huruhusu programu za AI kuingiliana kwa ufanisi na zana, hifadhidata, API na rasilimali za muktadha. Hebu tuchanganue usanifu huu katika vipengele vyake vya msingi.

Katika msingi wake, MCP hufuata usanifu wa mteja na seva ambapo programu mwenyeji inaweza kuunganishwa na seva nyingi:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **MCP Hosts**: Programu kama VSCode, Claude Desktop, IDE au zana za AI zinazotaka kufikia data kupitia MCP
- **MCP Clients**: Vipengele vya itifaki vinavyodumisha uhusiano mmoja wa kimantiki
  na seva; maombi ya MCP `2026-07-28` hayategemei
  muunganisho au kipindi kimoja kinachoendelea
- **MCP Servers**: Programu nyepesi ambazo kila moja hutoa uwezo mahususi kupitia Model Context Protocol sanifu
- **Vyanzo vya Data vya Ndani**: Faili, hifadhidata na huduma za kompyuta yako ambazo seva za MCP zinaweza kufikia kwa usalama
- **Huduma za Mbali**: Mifumo ya nje inayopatikana kupitia intaneti ambayo seva za MCP zinaweza kuunganishwa nayo kupitia API.

Vipimo vya MCP ni kiwango kinachoendelea kubadilika kinachotumia matoleo yanayotegemea tarehe
(muundo wa YYYY-MM-DD). Toleo thabiti la sasa la itifaki ni **2026-07-28**
(lililokaguliwa tarehe 3 Desemba 2026). Tazama
[vipimo vya itifaki vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Toleo la sasa:** MCP `2026-07-28` hufanya itifaki isiwe na hali katika
> safu ya usafirishaji kwa kuondoa `initialize` mabadilishano ya kuanzisha muunganisho na
> vitambulisho vya vipindi vya kiwango cha itifaki. Pia hurasimisha mfumo wa Extensions na kuacha kutumia
> Roots, Sampling na Logging ili kupendelea mifumo mipya. Tazama
> [Mabadiliko katika MCP: Vipimo vya 2026-07-28](./mcp-2026-07-28.md)
> kwa maelezo na mwongozo wa uhamishaji. Mifano ya hiari ya msimbo iliyo hapa chini
> inalenga toleo `2026-07-28`; somo la toleo linataja ulinganisho wake wa kihistoria.

### 1. Hosts

Katika Model Context Protocol (MCP), **Hosts** ni programu za AI zinazotumika kama kiolesura kikuu ambacho watumiaji hutumia kuingiliana na itifaki. Hosts huratibu seva nyingi za MCP kupitia clients maalum, uhusiano mmoja wa kimantiki wa client kwa kila seva. Mifano ya Hosts ni pamoja na:

- **Programu za AI**: Claude Desktop, Visual Studio Code, Claude Code
- **Mazingira ya Utengenezaji**: IDE na vihariri vya msimbo vilivyounganishwa na MCP  
- **Programu Maalum**: Mawakala na zana za AI zilizoundwa kwa madhumuni maalum

**Hosts** ni programu zinazoratibu mwingiliano wa miundo ya AI. Hufanya yafuatayo:

- **Kurahisisha Uendeshaji wa Miundo ya AI**: Kuendesha au kuingiliana na LLM ili kuzalisha majibu na kuratibu michakato ya AI
- **Kusimamia Uhusiano wa Clients**: Kuunda na kusimamia client moja ya MCP kwa kila
  seva ambayo host hutumia
- **Kudhibiti Kiolesura cha Mtumiaji**: Kushughulikia mtiririko wa mazungumzo, mwingiliano wa watumiaji na uwasilishaji wa majibu  
- **Kutekeleza Usalama**: Kudhibiti ruhusa, vizuizi vya usalama na uthibitishaji
- **Kushughulikia Idhini ya Mtumiaji**: Kusimamia idhini ya mtumiaji ya kushiriki data na kutekeleza zana

### 2. Clients

**Clients** ni vipengele vya itifaki vinavyoundwa na host kwa ajili ya
seva mahususi za MCP. Huu ni uhusiano wa kimantiki wa moja kwa moja, si sharti la
muunganisho wa mtandao unaoendelea. Katika MCP `2026-07-28`, kila ombi
hujitosheleza na linaweza kushughulikiwa na mfano wowote wa seva.

**Clients** ni vipengele vya kiunganishi ndani ya programu mwenyeji. Hufanya yafuatayo:

- **Mawasiliano ya Itifaki**: Kutuma maombi ya JSON-RPC 2.0 kama vile `tools/call`, `resources/read`, na `prompts/get`; ujumbe wa gumzo wa mtumiaji wenyewe si ombi la MCP
- **Ugunduzi wa Uwezo**: Kutumia `server/discover` ili kujifunza matoleo ya itifaki, uwezo na
  viendelezi vinavyotumika na seva
- **Utekelezaji wa Zana**: Kutuma miito ya zana iliyoidhinishwa na host na kurudisha matokeo yake kwa host
- **Masasisho ya Wakati Halisi**: Kuchagua kupokea arifa za mabadiliko zinazotumika kupitia `subscriptions/listen`
- **Uchakataji wa Majibu**: Kusimbua matokeo ya itifaki; host huamua kile kinachofikishwa kwa modeli na kiolesura cha mtumiaji

### 3. Servers

**Servers** ni programu zinazotoa muktadha, zana na uwezo kwa clients za MCP. Zinaweza kuendeshwa ndani ya mfumo (kwenye kompyuta ileile na Host) au kwa mbali (kwenye mifumo ya nje), na zina jukumu la kushughulikia maombi ya mteja na kutoa majibu yaliyopangwa. Servers hutoa utendaji mahususi kupitia Model Context Protocol sanifu.

**Servers** ni huduma zinazotoa muktadha na uwezo. Hufanya yafuatayo:

- **Usajili wa Vipengele**: Kusajili na kufichua vipengele msingi vinavyopatikana (rasilimali, vidokezo na zana) kwa clients
- **Uchakataji wa Maombi**: Kupokea na kutekeleza miito ya zana, maombi ya rasilimali na maombi ya vidokezo kutoka kwa clients
- **Utoaji wa Muktadha**: Kutoa taarifa na data ya muktadha ili kuboresha majibu ya modeli
- **Usimamizi wa Hali**: Kudumisha hali ya programu kwa kutumia vishikizo bayana vinavyopitishwa
  katika maombi inapohitajika; MCP `2026-07-28` haina vipindi vya kiwango cha itifaki
- **Arifa za Wakati Halisi**: Kutuma arifa za mabadiliko kwa clients zilizochagua kupokea kupitia `subscriptions/listen`; maendeleo yanayohusiana na ombi hubaki kwenye mtiririko wa majibu wa ombi lililoanzishwa

Mtu yeyote anaweza kutengeneza seva ili kupanua uwezo wa modeli kwa utendaji maalum, na seva hizo zinaunga mkono hali za usambazaji wa ndani na wa mbali.

### 4. Vipengele msingi vya seva

Seva katika Model Context Protocol (MCP) hutoa vipengele msingi vitatu **vya msingi** vinavyofafanua vitengo vya msingi vya mwingiliano tajiri kati ya clients, hosts na miundo ya lugha. Vipengele hivi hubainisha aina za taarifa za muktadha na vitendo vinavyopatikana kupitia itifaki.

Seva za MCP zinaweza kutoa mchanganyiko wowote wa vipengele hivi vitatu vya msingi:

#### Rasilimali

**Rasilimali** ni vyanzo vya data vinavyotoa taarifa za muktadha kwa programu za AI. Huwa maudhui tuli au yanayobadilika yanayoweza kuboresha uelewa na ufanyaji maamuzi wa modeli:

- **Data ya Muktadha**: Taarifa na muktadha uliopangwa kwa matumizi ya modeli za AI
- **Misingi ya Maarifa**: Hifadhi za hati, makala, miongozo na makala za utafiti
- **Vyanzo vya Data vya Ndani**: Faili, hifadhidata na taarifa za mfumo wa ndani  
- **Data ya Nje**: Majibu ya API, huduma za wavuti na data ya mifumo ya mbali
- **Maudhui Yanayobadilika**: Data ya wakati halisi inayosasishwa kulingana na hali za nje

Rasilimali hutambuliwa kwa URI na zinaunga mkono ugunduzi kupitia `resources/list` na urejeshaji kupitia `resources/read` mbinu:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

URI hizi ni vitambulisho vya mfano tu, si maombi ya kufikia mifumo hiyo.
Rasilimali zenye vigezo hutangazwa kupitia `resources/templates/list`.
Host huchagua maudhui ya rasilimali yatakayojumuishwa katika muktadha wa modeli.

#### Vidokezo

**Vidokezo** ni violezo vinavyoweza kutumika tena vinavyosaidia kupanga mwingiliano na miundo ya lugha. Hutoa mifumo sanifu ya mwingiliano na mtiririko wa kazi wenye violezo:

- **Mwingiliano Unaotegemea Violezo**: Ujumbe uliopangwa mapema na vianzio vya mazungumzo
- **Violezo vya Mtiririko wa Kazi**: Mfuatano sanifu wa kazi na mwingiliano wa kawaida
- **Mifano ya Few-shot**: Violezo vya maagizo ya modeli vinavyotegemea mifano
- **Maagizo Yanayochaguliwa na Host**: Violezo ambavyo host inaweza kujumuisha katika muktadha wa modeli; si njia ya seva kubadilisha maagizo ya mfumo ya host
- **Violezo Vinavyobadilika**: Vidokezo vyenye vigezo vinavyojirekebisha kulingana na miktadha mahususi

Vidokezo vinaunga mkono ubadilishaji wa vigezo na vinaweza kugunduliwa kupitia `prompts/list` na kurejeshwa kwa kutumia `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Haya ni maandishi ya mfano wa kiolezo, si ujumbe wa MCP unaotumwa kupitia waya wala
sintaksia inayohitajika ya uingizaji wa thamani. Seva hutekeleza ubadilishaji wa hoja; kwa kawaida mtumiaji
huchagua kidokezo kupitia host.

#### Zana

**Zana** ni vitendaji vinavyoweza kutekelezwa ambavyo modeli inaweza kupendekeza vitumike. Host hutekeleza ukaguzi wa sera na idhini, kisha client yake ya MCP hutuma ombi la matumizi kwa seva. Zana ni "vitenzi" vya mfumo ikolojia wa MCP:

- **Vitendaji Vinavyotekelezeka**: Shughuli mahsusi ambazo modeli zinaweza kuita kwa kutumia vigezo mahususi
- **Ujumuishaji wa Mifumo ya Nje**: Miito ya API, maswali ya hifadhidata, shughuli za faili na mahesabu
- **Utambulisho wa Kipekee**: Kila zana ina jina, maelezo na schema ya vigezo ya kipekee
- **Ingizo na Towe Zilizopangwa/I**: Zana hupokea vigezo vilivyothibitishwa na kurudisha majibu yaliyopangwa na yenye aina bainifu
- **Uwezo wa Kutenda**: Huwezesha modeli kutekeleza vitendo katika ulimwengu halisi na kupata data ya moja kwa moja

Zana hufafanuliwa kwa JSON Schema ili kuthibitisha vigezo na hugunduliwa kupitia `tools/list` na kutekelezwa kupitia `tools/call`. Zana pia zinaweza kujumuisha **ikoni** kama metadata ya ziada kwa uwasilishaji bora wa kiolesura cha mtumiaji.

**Vidokezo vya Zana**: Zana zinaunga mkono vidokezo vya kitabia (kwa mfano, `readOnlyHint`, `destructiveHint`) vinavyoeleza tabia iliyokusudiwa. Hivi ni vidokezo visivyoaminika, si ruhusa wala uthibitisho wa usalama.

Ufafanuzi huu wa zana wa kimawazo ni data ya itifaki, si mwito wa usajili wa SDK:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

Seva huthibitisha hoja na kutumia thamani chaguomsingi za hoja zilizoachwa katika
utekelezaji wake; maelezo ya JSON Schema `default` hayajazi thamani.
Unaporekebisha zana za MCP kwa ajili ya mtoa huduma wa modeli, hifadhi
`inputSchema`kamili, ikijumuisha `$defs`, marejeleo na maneno muhimu ya utungaji. Usiiunde upya
kwa kutumia tu `properties` na `required`. Ikiwa mtoa huduma
hakaiuni kipengele cha schema, ripoti kizuizi hicho badala ya kukiondoa kimyakimya
vizuizi. Endelea na uthibitishaji upande wa seva hata kama host pia huthibitisha.
Tazama [kanuni za mwisho za schema ya zana](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Vipengele msingi vya mteja

Katika Model Context Protocol (MCP), **clients** zinaweza kutoa vipengele msingi vinavyowezesha seva kuomba uwezo wa ziada kutoka kwa programu mwenyeji. Vipengele hivi vya upande wa mteja huruhusu utekelezaji wa seva ulio tajiri na shirikishi zaidi, unaoweza kufikia uwezo wa modeli za AI na mwingiliano wa watumiaji.

### Sampling

> **Imeacha kutumika katika MCP `2026-07-28`:** Sampling bado inapatikana kwa ajili ya
> utangamano, lakini utekelezaji mpya unapaswa kuunganishwa moja kwa moja na API ya mtoa huduma wa LLM
> na inaweza kuondolewa katika toleo la kwanza la vipimo litakalotolewa
> tarehe 28 Julai 2027 au baadaye. Tazama
> [Mabadiliko katika MCP: Vipimo vya 2026-07-28](./mcp-2026-07-28.md).

**Sampling** huruhusu seva kuomba ukamilishaji wa modeli ya lugha kutoka kwa programu ya AI ya mteja. Kipengele hiki huwezesha seva kufikia uwezo wa LLM bila kujumuisha utegemezi wa modeli zake:

- **Ufikiaji Usiofungamana na Modeli**: Seva zinaweza kuomba ukamilishaji bila kujumuisha SDK za LLM au kusimamia ufikiaji wa modeli
- **AI Inayohusu Ombi Mahususi**: Seva inaweza kuomba ukamilishaji inaposhughulikia ombi la mteja linaloungwa mkono, kwa kutegemea sera ya host
- **Mwingiliano wa LLM wa Kujirudia**: Husaidia hali changamano ambapo seva zinahitaji usaidizi wa AI katika uchakataji
- **Uzalishaji wa Maudhui Yanayobadilika**: Hurusu seva kuunda majibu ya muktadha kwa kutumia modeli ya host
- **Usaidizi wa Kuita Zana**: Seva zinaweza kujumuisha `tools` na `toolChoice` vigezo ili kuruhusu modeli ya mteja kuita zana wakati wa sampling

Katika toleo hili, sampling ya utangamano hujumuisha `sampling/createMessage` ndani ya
a `InputRequiredResult`; si RPC huru kutoka seva kwenda kwa mteja.

### Roots

> **Imeacha kutumika katika MCP `2026-07-28`:** Roots bado zinapatikana kwa ajili ya
> utangamano, lakini utekelezaji mpya unapaswa kupitisha saraka au faili kupitia
> vigezo vya zana, URI za rasilimali, au usanidi wa seva. Roots zinaweza
> kuondolewa katika marekebisho ya kwanza ya vipimo yatakayotolewa kuanzia Julai
> 28, 2027. Tazama
> [Mabadiliko katika MCP: Vipimo vya 2026-07-28](./mcp-2026-07-28.md).

**Roots** hutoa njia sanifu kwa wateja kutambua maeneo ya mfumo wa faili
yanayohusika na seva:

- **Vidokezo vya Mfumo wa Faili**: Tambua saraka na faili zinazohusika na ombi
- **Uidhinishaji Tofauti**: Usitoe ufikiaji au kuweka mpaka wa usalama
- **Uwezo kwa Kila Ombi**: Wateja hutangaza uwezo wa Roots katika metadata ya ombi
- **Utambulisho Unaotegemea URI**: Roots hutumia `file://` URI kutambua saraka na faili zinazoweza kufikiwa

Katika MCP `2026-07-28`, seva huomba `roots/list` kupitia
`InputRequiredResult` wakati wa kushughulikia ombi linaloungwa mkono la mteja. Mteja
hurejesha roots mteja anapojaribu tena ombi hilo la awali.

### Uchochezi wa Taarifa

**Uchochezi wa Taarifa** huwezesha seva kuomba maelezo ya ziada au uthibitisho kutoka kwa watumiaji kupitia kiolesura cha mteja:

- **Maombi ya Ingizo la Mtumiaji**: Seva zinaweza kuomba maelezo ya ziada yanapohitajika ili kutekeleza zana
- **Vidadisi vya Uthibitisho**: Omba idhini ya mtumiaji kwa shughuli nyeti au zenye athari kubwa
- **Mtiririko wa Kazi Shirikishi**: Wezesha seva kuunda mwingiliano wa mtumiaji wa hatua kwa hatua
- **Ukusanyaji wa Vigezo kwa Nguvu**: Kusanya vigezo vinavyokosekana au vya hiari wakati wa utekelezaji wa zana

Uchochezi wa taarifa hutumia mbinu ya `elicitation/create` ndani ya
`InputRequiredResult` kukusanya ingizo la mtumiaji kupitia kiolesura cha mteja.
Mwenyeji lazima atangaze uwezo husika wa uchochezi wa taarifa. Anaweza kukataa
au kughairi, na seva haipaswi kudhani kuwa jaribio jingine litafanyika. Uchochezi wa taarifa kwa fomu
haupaswi kukusanya manenosiri, tokeni au taarifa nyingine nyeti za uthibitishaji.

**Uchochezi wa Taarifa kwa Hali ya URL**: Seva zinaweza kuomba mwingiliano wa wavuti nje ya mfumo.
Mwenyeji huonyesha lengwa ili mtumiaji alipitie; kukamilisha mwingiliano huo
si idhini yenyewe ya kutekeleza kitendo cha zana kisichohusiana. Katika
marekebisho haya, mteja hujua matokeo kwa kujaribu tena ombi la awali, si
kupitia `notifications/elicitation/complete`.

### Uwekaji wa Kumbukumbu

> **Imepitwa na wakati katika MCP `2026-07-28`:** Uwekaji wa kumbukumbu bado unapatikana kwa
> uendelezaji wa uoanifu, lakini utekelezaji mpya unapaswa kutumia `stderr` pamoja na stdio na
> OpenTelemetry kwa uangalizi uliopangwa. Uwekaji wa kumbukumbu unaweza kuondolewa
> katika marekebisho ya kwanza ya vipimo yatakayotolewa kuanzia Julai 28, 2027. Tazama
> [Mabadiliko katika MCP: Vipimo vya 2026-07-28](./mcp-2026-07-28.md).

**Uwekaji wa Kumbukumbu** huruhusu seva kutuma ujumbe wa kumbukumbu uliopangwa kwa wateja kwa ajili ya utatuzi, ufuatiliaji na mwonekano wa shughuli:

- **Usaidizi wa Utatuzi**: Wezesha seva kutoa kumbukumbu za kina za utekelezaji kwa ajili ya kutatua matatizo
- **Ufuatiliaji wa Uendeshaji**: Tuma masasisho ya hali na vipimo vya utendaji kwa wateja
- **Kuripoti Hitilafu**: Toa muktadha wa kina wa hitilafu na maelezo ya uchunguzi
- **Rekodi za Ukaguzi**: Unda kumbukumbu za kina za shughuli na maamuzi ya seva

Uwekaji wa kumbukumbu kwa ajili ya uoanifu unahitaji `io.modelcontextprotocol/logLevel` katika
ya ombi lililoanzisha `_meta`; bila hiyo, seva haipaswi kutoa
`notifications/message`. `logging/setLevel` iliondolewa. Usiandike kamwe kumbukumbu za uchunguzi
kwenye stdout ya seva ya stdio, ambayo imetengwa kwa ujumbe wa itifaki.

## Mtiririko wa taarifa katika MCP

Itifaki ya Muktadha wa Modeli (MCP) hufafanua mtiririko wa taarifa uliopangwa kati ya wenyeji, wateja, seva na modeli. Kuelewa mtiririko huu husaidia kufafanua jinsi maombi ya mtumiaji yanavyoshughulikiwa na jinsi zana na data za nje zinavyounganishwa katika majibu ya modeli.

- **Mwenyeji Huunda Mteja**
  Mwenyeji huunda mteja wa itifaki kwa seva kwa kutumia stdio au HTTP Inayotiririka, ambazo ndizo njia mbili sanifu za usafirishaji. Njia maalum za usafirishaji zinahitaji makubaliano ya wazi; WebSocket si njia sanifu ya usafirishaji ya MCP.

- **Ugunduzi wa Toleo na Uwezo**
  Mteja anaweza kuita `server/discover` ili kujua matoleo na uwezo unaoungwa mkono na seva. Kila ombi hubeba toleo lake na uwezo wa mteja katika `_meta`; hakuna mchakato wa kuanzisha mawasiliano unaoweka kipindi.

- **Ombi la Mtumiaji**  
  Mtumiaji huwasiliana na mwenyeji (kwa mfano, huingiza kidokezo au amri). Mwenyeji huratibu mazungumzo ya modeli; mteja wa MCP hamchukui nafasi mwenyeji wala kuiita modeli kwa niaba yake.

- **Matumizi ya Rasilimali au Zana**  
  - Mteja anaweza kuomba muktadha au rasilimali za ziada kutoka kwa seva (kama vile faili, maingizo ya hifadhidata au makala za hifadhidata ya maarifa) ili kuboresha uelewa wa modeli.
  - Ikiwa modeli itapendekeza zana (kwa mfano, kupata data au kufanya hesabu), mwenyeji hukagua ruhusa na idhini yoyote inayohitajika kabla mteja wake hajatuma jina na hoja kwa seva.

- **Utekelezaji wa Seva**  
  Seva hupokea ombi la rasilimali au zana, kisha hutekeleza shughuli zinazohitajika (kama vile kuendesha kitendakazi, kuuliza hifadhidata au kupata faili), na kurudisha matokeo kwa mteja katika muundo uliopangwa.

- **Uundaji wa Jibu**  
  Mteja hurudisha matokeo ya itifaki kwa mwenyeji. Mwenyeji huchukulia maudhui ya seva kuwa data isiyoaminika na huamua cha kujumuisha katika mwingiliano wa modeli.

- **Uwasilishaji wa Matokeo**  
  Mwenyeji huwasilisha jibu la modeli na matokeo husika ya zana au rasilimali kwa mtumiaji. MCP haisanifishi API ya mtoa modeli au kiolesura cha mtumiaji cha mwenyeji.

Mtiririko huu huwezesha MCP kusaidia programu za AI za hali ya juu, shirikishi na zinazozingatia muktadha kwa kuunganisha modeli na zana na vyanzo vya data vya nje bila usumbufu.

## Usanifu na tabaka za itifaki

MCP ina tabaka mbili tofauti za usanifu zinazofanya kazi pamoja ili kutoa mfumo kamili wa mawasiliano:

### Tabaka la data

The **Tabaka la Data** hutekeleza itifaki kuu ya MCP kwa kutumia **JSON-RPC 2.0** kama msingi wake. Tabaka hili hufafanua muundo wa ujumbe, maana zake na mifumo ya mwingiliano:

#### Vipengele vya msingi

- **Itifaki ya JSON-RPC 2.0**: Mawasiliano yote hutumia muundo sanifu wa ujumbe wa JSON-RPC 2.0 kwa miito ya mbinu, majibu na arifa
- **Utoaji wa Matoleo na Ugunduzi**: Hutangaza toleo la itifaki na uwezo wa mteja kwa kila ombi; `server/discover` huonyesha usaidizi wa seva
- **Vipengele vya Seva**: Huwezesha seva kutoa utendakazi wa msingi kupitia zana, rasilimali na vidokezo
- **Ingizo la Mteja**: Hutumia MRTR kwa uchochezi wa taarifa kwa mtumiaji (kuomba ingizo la ziada); Sampling na Roots bado ni vipengele vya uoanifu vilivyopitwa na wakati
- **Arifa**: Hutenganisha usajili wa hiari wa mabadiliko na maendeleo yanayohusiana na ombi

#### Sifa muhimu

- **Majadiliano ya Toleo la Itifaki**: Hutumia utoaji wa matoleo unaotegemea tarehe (YYYY-MM-DD) ili kuhakikisha uoanifu
- **Ugunduzi wa Uwezo**: Wateja wanaweza kugundua uwezo wa seva na kutangaza uwezo wao katika kila ombi
- **Hali ya Programu Iliyo Wazi**: Hali hurejelewa kupitia hoja za kawaida kama vile kishikio cha kikapu kilichotolewa na seva, si kupitia vipindi fiche vya itifaki; kishikio hakichukui nafasi ya uidhinishaji

### Tabaka la usafirishaji

The **Tabaka la Usafirishaji** husimamia njia za mawasiliano, uundaji wa fremu za ujumbe na uthibitishaji kati ya washiriki wa MCP:

#### Mbinu za usafirishaji zinazoungwa mkono

1. **Usafirishaji wa STDIO**:
   - Hutumia JSON iliyotenganishwa kwa mistari mipya kupitia ingizo la kawaida/na matokeo kwa mawasiliano ya moja kwa moja ya mchakato
   - Inafaa kwa michakato ya ndani kwenye mashine moja bila msikilizaji wa HTTP
   - Hutumika kwa kawaida katika utekelezaji wa seva za MCP za ndani

2. **Usafirishaji wa HTTP Inayotiririka**:
   - Hutumia HTTP POST kwa ujumbe kutoka kwa mteja kwenda kwa seva  
   - Hurejesha JSON au Matukio Yanayotumwa na Seva yanayohusu ombi (SSE) jibu, mtiririko wa matukio kupitia HTTP; wateja wa HTTP lazima waunge mkono yote mawili
   - Huwezesha mawasiliano ya seva za mbali kupitia mitandao
   - Hutumia vipimo vya uidhinishaji vya OAuth vya MCP kwa seva za mbali zinazolindwa
   - Haina mtiririko wa pekee wa matukio wa GET; mabadiliko yaliyochaguliwa hutumia mtiririko wa majibu ya `subscriptions/listen` POST

#### Uondoaji wa utegemezi wa usafirishaji

Tabaka la usafirishaji huficha maelezo ya mawasiliano kutoka kwa tabaka la data, na kuwezesha kutumia muundo uleule wa ujumbe wa JSON-RPC 2.0 katika mbinu zote za usafirishaji. Uondoaji huu huruhusu programu kubadilisha seva za ndani na za mbali kwa urahisi.

### Mazingatio ya usalama

Utekelezaji wa MCP lazima uzingatie kanuni kadhaa muhimu za usalama ili kuhakikisha mwingiliano salama na wa kuaminika katika shughuli zote za itifaki:

- **Idhini na Udhibiti wa Mtumiaji**: Watumiaji lazima watoe idhini ya wazi kabla ya kufikia data au kutekeleza shughuli zozote. Wanapaswa kuwa na udhibiti dhahiri juu ya data inayoshirikiwa na vitendo vinavyoidhinishwa, huku wakiwezeshwa na violesura angavu vya kupitia na kuidhinisha shughuli.

- **Faragha ya Data**: Data ya mtumiaji inapaswa kufichuliwa tu kwa idhini ya wazi na lazima ilindwe kwa vidhibiti vinavyofaa vya ufikiaji. Utekelezaji wa MCP lazima ulinde dhidi ya uhamishaji wa data usioidhinishwa na kuhakikisha faragha inadumishwa katika mwingiliano wote.

- **Usalama wa Zana**: Fanya zana zinazopatikana na matumizi yake yaonekane, hakikisha watumiaji wanaweza kuzikataa, na uthibitishe shughuli nyeti au zenye matokeo makubwa. MCP haihitaji kidadisi tofauti cha uthibitisho kwa kila mwito. Uidhinishaji wa upande wa seva bado unahitajika hata kama mwenyeji ameidhinisha mwito huo.

Haya ni majukumu ya utekelezaji, si dhamana zinazotolewa kwa sababu tu ya
kutumia MCP. Kwa HTTP, thibitisha `Origin`, funga wasikilizaji wa uundaji wa ndani kwenye
loopback, na uthibitishe maombi yaliyolindwa. Tazama
[mahitaji ya usalama wa usafirishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Mifano ya msimbo: vipengele muhimu

Seva hizi kamili za stdio hutoa `add` zana. Hesabu hufanya mfano huu
uwe wa matokeo yanayojirudia: hauhitaji API ya hali ya hewa, vitambulisho vya kuingia au akaunti ya mtoa modeli.
Kila SDK hushughulikia uundaji wa fremu, ugunduzi, metadata ya kila ombi na bahasha za matokeo.
Tumia mteja aliyesanidiwa kwa MCP `2026-07-28`, si mteja wa `initialize`pekee.
Hii ni utekelezaji wa marejeleo, si sharti la zoezi la
dhana. Kwa usanidi unaoongozwa, endesha
[somo la seva ya kwanza](../03-GettingStarted/01-first-server/README.md) badala yake;
linatoa mazingira na mtiririko wa kazi wa majaribio.

### .NET: sifa na uwekaji wa utegemezi

Ukitumia .NET SDK 10, unda mradi wa kiweko na uongeze vifurushi vilivyowekwa matoleo haya:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Badilisha `Program.cs` na:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Jenga kwa kutumia `dotnet build`. Sanidi mteja wako wa MCP ili azindue `dotnet` kwa kutumia
iliyokusanywa `ConceptsServer.dll` kama hoja yake. Tumia DLL iliyokusanywa
badala ya `dotnet run` ili matokeo ya ujenzi yasiharibu stdout.
Sifa hufafanua zana; mwenyeji wa jumla wa .NET huisajili na kumiliki
kuzima kwa mchakato wa seva. Muundo huu wa upangishaji wa .NET si mwenyeji wa AI
aliyeelezwa awali katika somo.
Toleo la itifaki lililobainishwa wazi hukataa uanzishaji wa urithi.

Vyanzo: [Mwongozo wa kuanza haraka wa# SDK ya C# v2.4.0](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
na [chaguo la toleo la itifaki](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: vipengele vya kisasa vya seva

SDK ya Java hutenganisha itifaki ya kisasa katika
`io.modelcontextprotocol.modern`. Kipengele cha zana hutoa operesheni ya orodha
na utafutaji kwa jina; usafirishaji huhudumia itifaki bila mchakato wa
kuanzisha mawasiliano.

Ukitumia JDK 25 na Maven, unda saraka tupu ya mradi na uweke hii
`pom.xml` ndani yake:

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Unda saraka za `src/main/java` ndani ya mradi, kisha hifadhi hii kama
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Jenga darasa na unakili vitegemezi vyake vya utekelezaji:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Sanidi mteja wako ili azindue `java` pamoja na hoja `-cp`,
`target/classes;target/dependency/*`, na `AddServer`, ukitumia saraka ya mradi
kama saraka yake ya kazi. Kwenye Linux na macOS, tumia `:` badala ya
`;` kama kitenganishi cha njia ya darasa. Kipengele huthibitisha hoja kabla ya
kiunganishi kuendeshwa. Weka mchakato ukiendelea kwa kutumia `start().block()` hadi stdin ifungwe.

Kwa mradi wa Java unaotumia mfumo wa uundaji na maelekezo ya ujenzi, tumia
[suluhisho la seva ya kwanza la Java](../03-GettingStarted/01-first-server/solution/java/README.md).
Vyanzo: [kifaa cha majaribio cha seva ya kisasa ya stdio](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
na [kipengele cha zana kilichothibitishwa](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: vidokezo vya aina na mapambo

Tumia Python 3.13.17 na kifurushi rasmi cha `mcp` , si kifurushi tofauti cha
mtu mwingine `fastmcp` :

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Endesha amri ya usakinishaji kwa toleo jipya la pip linalounga mkono `--python`, au
amilisha `.venv` na uendeshe `python -m pip install "mcp==2.3.0"`.
Hifadhi hii kama `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Sanidi mteja wako ili azindue mkalimani wa Python wa mazingira pepe
kwa kutumia njia kamili ya `server.py` . Vidokezo vya aina huunda skima ya hoja;
mapambo husajili kitendakazi. Seva hii hutumia maombi ya kisasa;
SDK pia hutumia wateja wa urithi, kwa hivyo sanidi mteja wako waziwazi kwa
`2026-07-28` unapokagua somo hili.

Chanzo: [seva ndogo ya Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
na [utekelezaji wa seva](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: skima na kiunda seva

Tumia Node.js 26.14.0. Katika saraka tupu, sakinisha kifurushi cha seva cha moduli
na Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Hifadhi hii kama `server.mjs` (kiendelezi cha `.mjs` huwezesha moduli za ES):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

Sanidi mteja wako ili azindue `node` kwa kutumia njia kamili ya `server.mjs` .
`registerTool` huunganisha skima iliyothibitishwa na utekelezaji wake.
`serveStdio` huchagua tabia ya kisasa ya kuhudumia; kuunganisha seva moja kwa moja na
`StdioServerTransport` ndiyo njia ya urithi katika SDK hii, hata kama toleo lime
sanidiwa. `legacy: "reject"` huzuia kurejea kwa bahati mbaya.

Vyanzo: [Mifano ya usajili wa TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
na [kiingilio cha kisasa cha stdio](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Jaribu operesheni hiyo hiyo katika lugha mbalimbali

Ikiwa tayari umesanidi mteja wa kisasa, tuma `server/discover`, kisha `tools/list`, na uite `add`
kwa `{"a": 2, "b": 3}`. Matokeo yanapaswa kuwakilisha `5`. SDK zinaweza kufunika
matokeo ya msingi kwa njia tofauti, kwa hivyo kagua `content` na, inapokuwapo,
`structuredContent` badala ya kudhani kwamba kila SDK hurejesha maandishi yanayofanana.
Pia tuma hoja isiyo ya nambari na uthibitishe kuwa inashindwa badala ya kutoa jumla
iliyofaulu. Kagua matoleo yanayotumika ya ugunduzi na metadata halisi ya ombi
: mchakato unaoendelea peke yake hauthibitishi itifaki inayotumika.

Seva zote nne za ndani hutumia stdio na husubiri ingizo la mteja; kuiendesha
kwenye kituo cha kawaida hakutachapisha jibu la mazungumzo. Tumia stdout pekee
kwa ujumbe wa MCP na stderr kwa uchunguzi. Ikiwa mteja hawezi kuanzisha
seva, kagua kitekelezaji na njia kamili ya hati au DLL, saraka yake ya
kazi, na toleo la SDK lililosakinishwa. Ugunduzi ukishindwa, hakikisha kuwa
mteja anatumia `2026-07-28` badala ya utaratibu wa zamani wa kuanzisha.
Kagua stderr ya seva badala ya kudhani kuwa mchakato unaoendelea unajibu.
Kwa mteja unaoelekezwa, tazama
[somo la mteja](../03-GettingStarted/02-client/README.md).

## Usalama na uidhinishaji

MCP inajumuisha dhana na mbinu kadhaa zilizojengewa ndani za kudhibiti usalama na uidhinishaji katika itifaki nzima:

1. **Udhibiti wa Ruhusa za Zana**:  
  Wateja wanaweza kubainisha ni zana zipi ambazo modeli inaweza kutumia kwa kila ombi au mtiririko wa kazi.
  Hii hupunguza kufichuliwa kwa modeli kwa bahati mbaya, lakini si udhibiti wa ufikiaji
  wa upande wa seva. Seva lazima ijitegemee kuidhinisha mpigaji simu kwa kila ombi.

2. **Uthibitishaji**:  
  Seva za mbali zilizolindwa hufuata ubainifu wa uidhinishaji wa OAuth wa MCP.
  Thibitisha tokeni za bearer kwa rasilimali inayokusudiwa, na tofautisha
  uthibitishaji (nani anayepiga simu) na uidhinishaji (anayeruhusiwa kufanya nini).

3. **Uthibitishaji wa ingizo**:  
  Kila zana hufafanua aina na vizuizi vinavyotarajiwa, na seva lazima ithibitishe
  hoja kabla ya utekelezaji. Uthibitishaji wa schema pekee hauzuii udungaji:
  tumia hoja za hifadhidata zilizo na vigezo, API salama za michakato midogo, na mipaka ya njia
  iliyobainishwa wazi katika utekelezaji.

4. **Udhibiti wa Kiwango cha Maombi**:  
  Ili kuzuia matumizi mabaya na kuhakikisha matumizi ya haki ya rasilimali za seva, seva za MCP zinaweza
  kutekeleza udhibiti wa kiwango cha maombi kwa miito ya zana na ufikiaji wa rasilimali. Vikomo vya kiwango vinaweza
  kutumika kwa kila mtumiaji, kitambulisho, operesheni, au kwa jumla.

Kwa kuunganisha mbinu hizi, MCP hutoa msingi salama wa kuunganisha modeli za lugha na zana na vyanzo vya data vya nje, huku ikiwapa watumiaji na wasanidi udhibiti wa kina wa ufikiaji na matumizi.

## Ujumbe wa itifaki na mtiririko wa mawasiliano

Mawasiliano ya MCP hutumia ujumbe wa **JSON-RPC 2.0** ulioundwa ili kuwezesha mwingiliano ulio wazi na wa kuaminika kati ya wapangishi, wateja na seva. Itifaki hufafanua ruwaza maalum za ujumbe kwa aina mbalimbali za operesheni:

### Aina kuu za ujumbe

#### Metadata ya ombi na ugunduzi

- **Metadata kwa kila ombi**: Kila `2026-07-28` ombi hujitosheleza.
  Toleo la itifaki na uwezo wa mteja katika `_meta` vinahitajika. Utambulisho wa mteja
  ni (`clientInfo`) SHOULD: mifano ya kozi hii huituma kama
  utaratibu wa kawaida na hukubali maombi bila hiyo. Vyote vitatu ni madai
  yanayojitangaza kutoka kwa mteja, si uthibitishaji; usiwahi kuidhinisha ombi kwa kutegemea
  hayo. Hatua ya `identity-is-optional` katika
  [nakala ya mawasiliano ya 3.17](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  hujaribu hili.
- **`server/discover` Ombi**: Hupata matoleo ya itifaki yanayotumika, utambulisho wa seva,
  uwezo na viendelezi seva vinavyopatikana mteja anapovihitaji.
- **Vichwa vya Streamable HTTP**: Maombi ya HTTP yanajumuisha `MCP-Protocol-Version` na
  `Mcp-Method`; `tools/call`, `resources/read`, na `prompts/get` pia hujumuisha
  `Mcp-Name`, zinazolingana na `name` au rasilimali za mwili wa ujumbe. Kichwa cha itifaki `uri`lazima kilingane na metadata ya toleo katika mwili wa ujumbe.
  lazima kilingane na metadata ya toleo katika mwili wa ujumbe.

Vitambulisho vya kipindi vya `initialize`/`notifications/initialized` utaratibu wa kuanzisha mawasiliano na kiwango cha itifaki ni vya
marekebisho ya zamani ya itifaki na si sehemu ya MCP `2026-07-28`.

#### Ujumbe wa ugunduzi

- **`tools/list` Ombi**: Hugundua zana zinazopatikana kutoka kwa seva
- **`resources/list` Ombi**: Huorodhesha rasilimali zinazopatikana (vyanzo vya data)
- **`prompts/list` Ombi**: Hupata violezo vya vidokezo vinavyopatikana

#### Ujumbe wa utekelezaji

- **`tools/call` Ombi**: Hutekeleza zana maalum kwa kutumia vigezo vilivyotolewa
- **`resources/read` Ombi**: Hupata maudhui kutoka kwa rasilimali maalum
- **`prompts/get` Ombi**: Hupata kiolezo cha kidokezo chenye vigezo vya hiari

#### Maombi ya ingizo upande wa mteja

- **`elicitation/create`**: Seva huomba ingizo la mtumiaji kupitia mteja
  wakati wa kushughulikia ombi la mteja.
- **`sampling/createMessage`**: Ombi la seva lililopitwa na wakati la ukamilishaji wa LLM.
- **`roots/list`**: Ombi la seva lililopitwa na wakati la mizizi ya mfumo wa faili wa mteja.

Chini ya `2026-07-28`, maombi ya ingizo kutoka seva kwenda kwa mteja hutumia muundo wa
`InputRequiredResult` mizunguko mingi ya ombi na jibu badala ya kutegemea kipindi endelevu.

#### Ujumbe wa arifa

Arifa za mabadiliko zinahitaji ombi linalotumika la `subscriptions/listen` pamoja na
kichujio husika cha kujijumuisha na uthibitisho wa kupokelewa. Hazipeperushwi
kwa kila mteja aliyeunganishwa:

- **`notifications/tools/list_changed`**: Seva humjulisha mteja kuhusu mabadiliko ya zana
- **`notifications/resources/list_changed`**: Seva humjulisha mteja kuhusu mabadiliko ya rasilimali  
- **`notifications/prompts/list_changed`**: Seva humjulisha mteja kuhusu mabadiliko ya vidokezo

Maendeleo yanayohusishwa na ombi `notifications/progress` yanahitaji tokeni ya maendeleo kutoka kwa
mteja na hubaki kuhusishwa na ombi lililoianzisha, si mtiririko wa
usajili wa mabadiliko. Matokeo yaliyokamilika na yanayoweza kuwekwa akiba ya ugunduzi, uorodheshaji na usomaji wa
rasilimali yanahitaji `ttlMs` na `cacheScope`; tumia vigezo vilivyotangazwa vya
upya na tenganisha akiba za faragha kulingana na muktadha wa uidhinishaji, si
mtumiaji pekee. Usiweke akiba ya matokeo ya muda ya MRTR au matokeo ya majaribio upya yenye
`inputResponses` au `requestState`. Tazama
[usajili](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
na [uwekaji akiba](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Muundo wa ujumbe

Ujumbe wote wa MCP hufuata muundo wa JSON-RPC 2.0 wenye:

- **Ujumbe wa Ombi**: Hujumuisha `id` na `method`; maombi ya kisasa ya MCP pia yanahitaji `params._meta`, ingawa JSON-RPC ya msingi hufanya `params` kuwa hiari
- **Ujumbe wa Jibu**: Hujumuisha `id` na mojawapo ya `result` au `error`  
- **Ujumbe wa Arifa**: Hujumuisha `method` na hiari `params` (hakuna `id` au jibu linalotarajiwa)

Vitu vya matokeo yaliyofaulu pia vinahitaji `resultType`: `"complete"` kwa matokeo ya mwisho
au `"input_required"` kwa matokeo ya muda ya MRTR. Chukulia kukosekana kwa
`resultType` kuwa `"complete"` kunakubalika tu kutoka kwa seva inayotumia marekebisho ya awali ya itifaki
; seva ya tarehe 2026-07-28 LAZIMA itume hicho. Mteja LAZIMA achukulie
`resultType` thamani asiyoitambua kuwa batili. Makosa ya itifaki
hutumia `error`ya JSON-RPC; hitilafu ya utekelezaji wa zana inaweza badala yake kuwa
matokeo ya zana yaliyokamilika yenye `isError: true`. Usichukulie mojawapo kuwa matokeo yaliyofaulu.

Mawasiliano haya yaliyoundwa huhakikisha mwingiliano wa kuaminika, unaoweza kufuatiliwa na kupanuliwa, unaosaidia hali za kina kama vile masasisho ya wakati halisi, kuunganisha zana na ushughulikiaji thabiti wa hitilafu.

### Kiendelezi cha Tasks

Katika MCP `2026-07-28`, Tasks ni kiendelezi rasmi badala ya kipengele cha majaribio cha
msingi. Kinatumia `tasks/get`, `tasks/update`iliyoundwa upya, na
`tasks/cancel` mzunguko wa maisha; `tasks/list` kiliondolewa. API ya majaribio ya
`2025-11-25` Tasks haiendani na kiendelezi hiki kwa matoleo ya awali. Tazama
[Mabadiliko katika MCP: Ubainifu wa 2026-07-28](./mcp-2026-07-28.md).

**Tasks** hutoa vifungashio vya utekelezaji vinavyodumu kwa ajili ya kupata matokeo yaliyoahirishwa na
kufuatilia hali:

- **Operesheni Zinazochukua Muda Mrefu**: Fuatilia hesabu zinazogharimu sana, uotomatishaji wa mtiririko wa kazi na uchakataji wa kundi
- **Matokeo Yaliyoahirishwa**: Chunguza hali ya kazi na upate matokeo operesheni zinapokamilika
- **Ufuatiliaji wa Hali**: Fuatilia maendeleo ya kazi kupitia hali zilizobainishwa za mzunguko wa maisha
- **Operesheni za Hatua Nyingi**: Tumia mitiririko changamano ya kazi inayohusisha mwingiliano mwingi

Tasks hufunika maombi ya kawaida ya MCP ili kuwezesha mifumo ya utekelezaji usiolandanisha kwa operesheni ambazo haziwezi kukamilika mara moja.

## Mambo muhimu ya kukumbuka

- **Usanifu**: MCP hutumia usanifu wa mteja na seva ambapo wapangishi husimamia miunganisho mingi ya wateja kwenye seva
- **Washiriki**: Mfumo ikolojia unajumuisha wapangishi (programu za AI), wateja (viunganishi vya itifaki), na seva (watoa uwezo)
- **Mbinu za Usafirishaji**: Mawasiliano yanaunga mkono stdio (ya ndani) na Streamable
  HTTP (ya mbali); `2026-07-28` huondoa mtiririko huru wa matukio wa GET
- **Vipengele vya Msingi**: Seva hutoa zana (vitendaji vinavyoweza kutekelezwa), rasilimali (vyanzo vya data), na vidokezo (violezo)
- **Vipengele vya Mteja**: Elicitation huwezesha ingizo la mtumiaji, huku Sampling na
  Roots zikihifadhiwa tu kama vipengele vya uoanifu vilivyopitwa na wakati
- **Viendelezi**: Kiendelezi rasmi cha Tasks hutoa utekelezaji unaodumu
  vifungashio vya operesheni za muda mrefu
- **Msingi wa Itifaki**: Imejengwa juu ya JSON-RPC 2.0 yenye uwekaji matoleo unaotegemea tarehe
  (ya sasa: `2026-07-28`)
- **Uwezo wa Wakati Halisi**: Inasaidia usajili wa mabadiliko wa kujijumuisha na arifa za maendeleo zinazohusishwa na ombi
- **Usalama Kwanza**: Idhini wazi ya mtumiaji, ulinzi wa faragha ya data na usafirishaji salama ni mahitaji ya msingi

## Zoezi

Fanya mazoezi bila kusakinisha chochote:

1. Mtumiaji anamwomba msaidizi aongeze 2 na 3. Tambua mwenyeji, mteja, seva,
   zana, ingizo na matokeo katika hali hii.
2. Taja hatua moja ambayo mwenyeji anapaswa kuchukua kabla ya kuita zana yenye matokeo muhimu.
3. Buni zana inayofaa katika eneo lako. Andika jina lake, vigezo vya ingizo,
   matokeo yanayotarajiwa na hali ambayo modeli inaweza kuipendekeza.

**Kagua kazi yako:** Programu ya msaidizi ndiyo mwenyeji, kipengele chake cha MCP
ndicho mteja, na programu ya kikokotoo ndiyo seva. Zana yake ya `add` zana
hupokea `2` na `3` na kurejesha `5`. Mwenyeji anapaswa kuonyesha kitendo na kuomba
uthibitisho kinapokuwa nyeti au chenye matokeo muhimu; seva bado lazima
iidhinishe ombi. Jibu la zana yako mwenyewe litatofautiana.

---

## Kinachofuata

Endelea hadi [marekebisho ya 2026-07-28](./mcp-2026-07-28.md) ili kuelewa
muundo wa sasa wa maombi na kutambua mifano ya zamani. Kisha tengeneza
[seva yako ya kwanza](../03-GettingStarted/01-first-server/README.md).
[Somo la](../02-Security/README.md) usalama linafuata mfululizo wa utangulizi wa vitendo
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->