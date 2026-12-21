# Kamusi ya MCP

Tumia kamusi hii unapokutana na istilahi usiyoifahamu, kisha rudi kwenye
[mwongozo wa somo](../study_guide.md) au [utangulizi](./README.md).
Ufafanuzi unaeleza MCP, wala si kiolesura cha programu yoyote maalum ya mwenyeji.
Maingizo matatu ya mwisho yanataja bidhaa za Microsoft Foundry na muundo wa kozi.

Somo hili linahusu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Marejeleo ya itifaki hapa chini yalihakikiwa tarehe 3 Desemba 2026.

## Tafuta istilahi

[MCP](#model-context-protocol-mcp), [Mwenyeji](#host), [Mteja](#client),
[Seva](#server), [LLM](#large-language-model-llm), [Wakala](#agent),
[Zana](#tool), [Rasilimali](#resource), [Kidokezo](#prompt),
[Muktadha](#context), [Usafirishaji](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Schema](#schema), [SDK](#software-development-kit-sdk),
[Ugunduzi](#discovery), [Uwezo](#capability),
[Metadata ya ombi](#request-metadata), [Aina ya matokeo](#result-type),
[Isiyo na hali](#stateless), [Uombaji wa taarifa](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Kiendelezi](#extension),
[Kazi](#task), [Uthibitishaji](#authentication),
[Uidhinishaji](#authorization), [OAuth](#oauth), [Tokeni](#access-token),
[Wigo](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Uingizaji wa maagizo hasidi](#prompt-injection), [Dokezo la zana](#tool-annotation),
[Ukurasa kwa ukurasa](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Upachikaji](#embedding), [Mizizi](#roots), [Uchukuaji sampuli](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[Daraja la MCP](#mcp-bridge)

## Itifaki ya Muktadha wa Modeli (MCP)

Itifaki iliyo wazi ya kubadilishana muktadha na kutumia uwezo kati ya
programu na seva. MCP husanifisha mpaka kati ya mteja na/seva, si
API inayotumika kuita modeli. Anza na [utangulizi](./README.md).

## Mwenyeji

Programu inayoratibu kiolesura cha mtumiaji, ufikiaji wa modeli, ruhusa,
na wateja wa MCP. Kwa mfano, kihariri kinaweza kuwa mwenyeji. Mwenyeji huamua iwapo
itume mwito wa zana uliopendekezwa na modeli; modeli yenyewe si mteja wa MCP.

## Mteja

Kipengele cha itifaki kinachoundwa na mwenyeji ili kuwasiliana na seva moja ya MCP.
Mwenyeji anaweza kusimamia wateja kadhaa, kila mmoja akihusishwa na seva tofauti.
Jifunze tofauti hiyo katika [dhana kuu](../01-CoreConcepts/README.md).

## Seva

Mchakato wa ndani au huduma ya mbali inayotoa uwezo wa MCP, kama vile zana,
rasilimali na vidokezo. Seva ya kikokotoo inaweza kutoa `add` zana bila
kuendesha LLM. Jaribu [seva ya kwanza](../03-GettingStarted/01-first-server/README.md).

## Modeli kubwa ya lugha (LLM)

Modeli inayochakata na kuzalisha lugha. Programu inaweza kumpa LLM
maelezo ya zana na kuiomba ipendekeze miito. Programu bado hudhibiti
utekelezaji na matokeo yanayoshirikiwa na modeli.

## Wakala

Mtiririko wa kazi wa programu unaotumia modeli kusaidia kuchagua hatua za kufikia lengo.
Wakala anaweza kutumia zana za MCP, lakini MCP haifafanui mzunguko wake wa kupanga wala
haimpi ruhusa ya kuchukua hatua moja kwa moja.

## Zana

Operesheni yenye jina ambayo mteja anaweza kuita kwa hoja zenye muundo, kama vile
`add(a, b)` au utafutaji wa hati. Zana zinaweza kuwa na athari za pembeni. Schema ya ingizo
hufafanua hoja halali; haithibitishi ruhusa ya kuzitekeleza.

## Rasilimali

Data inayotolewa na seva kupitia URI, kama vile hati au schema ya hifadhidata.
Kiolezo cha rasilimali hufafanua kundi la URI zenye vigezo. Kujua URI ya
rasilimali hakukupi ufikiaji wa maudhui yake.

## Kidokezo

Katika matumizi ya kawaida ya AI, ingizo au maagizo yanayotolewa kwa modeli. A **kidokezo cha MCP**
ni kiolezo cha ujumbe kinachoweza kutumika tena, kinachotolewa na seva na ambacho mteja anaweza kukipata,
pamoja na hoja kwa hiari. Kupata kidokezo hakuiti modeli yenyewe.
Linganisha [zana, rasilimali na vidokezo](../04-PracticalImplementation/README.md).

## Muktadha

Taarifa inayotolewa ili kusaidia modeli au programu kutekeleza kazi, kama vile
dondoo la hati au matokeo ya zana. Muktadha si wa kuaminika moja kwa moja na
hauondoi masharti ya ruhusa. Chunguza
[muktadha uliobainishwa](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Usafirishaji

Utaratibu unaobeba ujumbe wa itifaki. MCP hufafanua viunganishi vya stdio na Streamable
HTTP; vyote hubeba semantiki zilezile za msingi za ujumbe. Tazama
[muhtasari rasmi wa usafirishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Ingizo sanifu na towe sanifu, zinazotumiwa kubadilishana ujumbe na mchakato mdogo ulioanzishwa na
mteja. Tuma kumbukumbu za uchunguzi kwenye towe sanifu la hitilafu (`stderr`),
badala ya towe sanifu la itifaki (`stdout`). Jaribu
[somo la stdio](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

Usafirishaji sanifu wa HTTP wa MCP. Kila ujumbe ni POST ya HTTP kwenda kwenye
mwisho wa MCP; jibu linaweza kuwa JSON au mtiririko wa SSE unaohusu ombi hilo. Hauhitaji
kipindi cha itifaki cha MCP. Jaribu
[utiririshaji wa HTTP](../03-GettingStarted/06-http-streaming/README.md).

## Matukio yaliyotumwa na seva (SSE)

Muundo wa jibu la HTTP wa kutiririsha matukio kutoka kwa seva. Streamable HTTP
inaweza kutumia uundaji wa fremu wa SSE; hilo si sawa na usafirishaji wa HTTP+SSE uliopitwa na wakati.
Jibu la SSE halithibitishi kwamba modeli inatiririsha maandishi inayozalisha.

## JSON-RPC

Muundo wa ujumbe wenye mpangilio wa maombi, majibu, hitilafu na arifa.
MCP hutumia JSON-RPC 2.0. Ombi lina kitambulisho ili liweze kuoanisha jibu lake;
arifa haihitaji jibu.

## Schema

Maelezo yanayosomeka na mashine ya muundo wa data. Schema za ingizo la zana hutumia
JSON Schema kueleza hoja kama vile sifa zinazohitajika na aina za nambari.
Uthibitishaji hukagua muundo, si kama operesheni imeidhinishwa.

## Zana ya kutengeneza programu (SDK)

Maktaba na zana saidizi za kutekeleza mteja au seva katika lugha ya
programu. Matoleo ya vifurushi vya SDK na marekebisho ya vipimo vya MCP
ni vitambulisho tofauti. Kagua vitegemezi vya sampuli na marekebisho ya itifaki
yanayotumika kando katika [Kuanza](../03-GettingStarted/README.md).

## Ugunduzi

Kupata matoleo na uwezo ambao seva inatangaza kupitia
`server/discover`. Ugunduzi si uthibitishaji, na uwezo uliotangazwa si
ruhusa ya kuita zana. Tazama
[ugunduzi wa seva](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Uwezo

Tamko kwamba mteja au seva inaunga mkono kipengele fulani. Wateja hujumuisha uwezo wao
katika kila ombi; seva hutangaza uwezo wake kupitia ugunduzi.
Kipengele cha hiari kinahitaji usaidizi unaohusika kutoka pande zote mbili.
Tazama [usanifu rasmi](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Metadata ya ombi

Taarifa za itifaki zinazobebwa katika `_meta` sehemu za ombi, zikiwemo
toleo lake na uwezo wa mteja. Streamable HTTP pia huakisi sehemu zilizochaguliwa
katika vichwa. Metadata si uthibitisho wa utambulisho wa mwitaji.

## Aina ya matokeo

Sehemu ya `resultType` inayotambua aina ya matokeo ya itifaki yaliyofaulu,
kama vile `complete` au `input_required`. Hitilafu ya JSON-RPC ni jibu tofauti la hitilafu,
si matokeo yaliyofaulu. Jifunze zaidi katika
[somo la vipengele vya itifaki](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Isiyo na hali

Kila ombi la itifaki hujitosheleza badala ya kutegemea hatua ya awali ya kuanzisha
mawasiliano au kipindi cha itifaki. Programu bado zinaweza kudhibiti
hali waziwazi, kwa mfano kupitia vishikio vilivyoidhinishwa. Kutokuwa na hali
hakumaanishi kwamba kila operesheni inaweza kurudiwa au ni salama kujaribu tena.

## Uombaji wa taarifa

Njia ambayo seva huomba ingizo la ziada la mtumiaji kama sehemu ya jibu.
Mwenyeji huwasilisha ombi na kukusanya ingizo lililoidhinishwa. Katika
itifaki ya sasa, hutumia muundo wa MRTR, si mwito usioombwa wa seva.

## Maombi ya safari nyingi (MRTR)

Muundo ambapo seva hurudisha `input_required`, mteja hupata
ingizo lililoombwa, kisha mteja hujaribu tena operesheni pamoja na majibu ya ingizo
na hali ya ombi isiyo wazi. Ombi jipya bado lazima liidhinishwe.
Tazama [ufafanuzi rasmi wa MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Kiendelezi

Nyongeza ya MCP inayochaguliwa kwa hiari na inayohitaji usaidizi wa uwezo ulio wazi.
Viendelezi havipatikani moja kwa moja kwa kila mwenyeji au seva.
Mifano ni Tasks na MCP Apps; tazama
[muhtasari wa vipimo](https://modelcontextprotocol.io/specification/2026-07-28).

## Kazi

Katika kiendelezi cha hiari cha Tasks, operesheni ya muda mrefu huwakilishwa na
kishikio ambacho mteja anaweza kutumia kukagua maendeleo na kupata matokeo.
Hii si sawa na mwito wa kawaida wa zana au zoezi la kozi.
Soma [dhana kuu](../01-CoreConcepts/README.md) kabla ya kutumia kiendelezi hiki.

## Uthibitishaji

Kubaini nani au nini kinachotuma ombi. Kwa mfano, kuthibitisha kitambulisho
kunaweza kubaini utambulisho wa mwitaji. Hii ni tofauti na kuamua ni
operesheni gani hasa ambayo utambulisho huo unaweza kutekeleza.

## Uidhinishaji

Kuamua ni vitu gani mwitaji aliyethibitishwa anaweza kufikia au kufanya. Tumia kwa kila
operesheni na rasilimali inayoombwa, si wakati wa kuunganisha pekee.
Anza na [usalama wa MCP](../02-Security/README.md).

## OAuth

Mfumo wa ufikiaji uliokasimiwa kwa kutumia tokeni za ufikiaji. Katika mtiririko wa
idhinishaji wa HTTP wa MCP, seva ya MCP ni seva ya rasilimali iliyolindwa na mteja wa MCP
hupata tokeni kutoka kwa seva ya uidhinishaji. OAuth peke yake si itifaki ya
kuingia kwa mtumiaji; OpenID Connect huongeza safu ya utambulisho.
Tazama [idhinishaji wa MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
na [zoezi la OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Tokeni ya ufikiaji

Kitambulisho kinachowasilishwa kwa huduma iliyolindwa. Seva lazima ithibitishe
tokeni, ikiwemo mtoaji wake, hadhira iliyokusudiwa, muda wa kuisha na
ruhusa husika. Usiwahi kuweka tokeni kwenye kumbukumbu au kusambaza tokeni iliyokusudiwa kwa huduma moja kwa
huduma nyingine kama njia ya mkato.

## Wigo

Ruhusa yenye jina inayoombwa au kutolewa kupitia mtiririko wa uidhinishaji.
Wigo hupunguza ufikiaji; hauchukui nafasi ya ukaguzi wa data au
operesheni husika. Omba ruhusa zinazohitajika pekee.

## Uthibitishaji wa ufunguo wa uthibitisho kwa ubadilishanaji wa msimbo (PKCE)

Ulinzi wa OAuth unaounganisha ubadilishanaji wa msimbo wa uidhinishaji na
siri inayozalishwa na mteja inayoitwa kithibitishaji cha msimbo. Ombi la uidhinishaji hutuma
changamoto inayotokana na siri hiyo; ombi la tokeni huthibitisha ufahamu wa kithibitishaji.
Uidhinishaji wa MCP hutumia mbinu ya changamoto ya S256.

## Tokeni ya Wavuti ya JSON (JWT)

Muundo wa kuwakilisha madai, unaotumika mara nyingi kwa tokeni za ufikiaji. JWT iliyotiwa saini
si ya kuaminika kwa sababu tu inaweza kusimbuliwa: thibitisha sahihi yake, mtoaji,
hadhira, muda wa kuisha na ruhusa husika kabla ya kuikubali.
Tazama [uthibitishaji rahisi](../03-GettingStarted/11-simple-auth/README.md).

## Hati ya Metadata ya Kitambulisho cha Mteja (CIMD)

Hati ya metadata ya mteja ya OAuth inayopatikana kwa kutumia URL ya HTTPS kama kitambulisho cha mteja.
Seva ya uidhinishaji huthibitisha hati na maeneo yake ya kuelekeza upya yaliyosajiliwa.
Hati hiyo hueleza mteja; haitoi ufikiaji wa data.
Tazama [idhinishaji wa MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Usajili wa Mteja Unaobadilika (DCR)

Utaratibu wa OAuth wa kusajili mteja kwa njia ya programu. DCR imepitwa na wakati
katika MCP 2026-07-28; miunganisho mipya inapaswa kutumia Hati za Metadata za Kitambulisho cha Mteja
au usajili wa awali inapofaa. Sampuli ya
[ulinganisho](../02-Security/samples/cimd-dcr-auth/README.md)
imehifadhi njia ya zamani kwa ajili ya kujifunza, si kama chaguo-msingi la kazi mpya.

## Uingizaji wa maagizo hasidi

Maudhui yasiyoaminika yanayojaribu kuielekeza modeli au programu mbali na
maagizo yake yaliyokusudiwa. Ukurasa uliopatikana au matokeo ya zana yanaweza kuwa na
maudhui hayo. Chukulia maandishi ya nje kama data, na tekeleza ruhusa nje ya modeli.
Chunguza [vidhibiti vya usalama](../02-Security/mcp-security-controls.md).

## Dokezo la zana

Vidokezo vya metadata kuhusu zana, kama vile `readOnlyHint`, `destructiveHint`, au
`idempotentHint`. Vidokezo husaidia mteja kueleza au kushughulikia miito; si
utekelezaji wa usalama wala uthibitisho kwamba zana ni salama.

## Ukurasa kwa ukurasa

Kurejesha sehemu yenye ukubwa unaodhibitiwa ya orodha pamoja na kishale cha ukurasa unaofuata.
Hupunguza ukubwa wa jibu na kuwawezesha wateja kupata yaliyosalia kwa makusudi.
Jaribu [ugawaji wa kurasa](../04-PracticalImplementation/pagination/README.md).

## Uzalishaji ulioboreshwa kwa urejeshaji (RAG)

Muundo wa programu unaorejesha taarifa husika na kuziwasilisha kwa
modeli kabla ya kutoa jibu. MCP inaweza kutoa zana au data za urejeshaji,
lakini haifafanui wala kuhakikisha ubora wa mfumo wa RAG.
Gundua [maabara za hifadhidata na RAG](../11-MCPServerHandsOnLabs/README.md).

## Uwakilishaji wa vekta

Uwakilishaji wa nambari wa maudhui unaotumika kwa shughuli kama vile utafutaji wa
kufanana. Kufanana si uthibitisho wa usahihi au ruhusa ya kufikia matokeo.
Jaribu [utafutaji wa kisemantiki](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

Kipengele cha MCP kilichoacha kutumika, kilichotumika kueleza maeneo husika ya mfumo wa faili.
Roots zilitoa taarifa tu, hazikuwa mpaka wa udhibiti wa ufikiaji. Kwa kazi mpya, pitisha
njia zilizoidhinishwa kupitia hoja za zana, URI za rasilimali, au usanidi wa seva,
na utekeleze udhibiti wa ufikiaji kivyake.

## Sampling

Kipengele cha MCP kilichoacha kutumika, ambacho seva ingeweza kutumia kuomba uzalishaji wa modeli
kutoka kwa mteja. Haimaanishi kwamba uzalishaji wa kawaida wa modeli umeacha kutumika.
Kwa miunganisho mipya ya upande wa seva, tumia API ya mtoa huduma wa modeli iliyoidhinishwa waziwazi;
tazama [uzalishaji wa moja kwa moja kupitia mtoa huduma](../05-AdvancedTopics/mcp-sampling/README.md).
Sajili rasmi ya [kuacha kutumia vipengele](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
inatofautisha vipengele vilivyoacha kutumika na vile vilivyoondolewa.

## Foundry Toolkit

Microsoft Foundry Toolkit ya Visual Studio Code: kiendelezi cha kuunda
na kujaribu mawakala, modeli, na seva za MCP ndani ya kihariri chako. Ni
zana ya usanidi, si sehemu ya mwisho ya MCP, ingawa inaweza kuunda msimbo wa mwanzo
wa [Foundry Toolbox](#foundry-toolbox). Si [MCP bridge](#mcp-bridge).
Jaribu [somo la Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
au soma [muhtasari wa Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Sehemu ya mwisho ya MCP inayosimamiwa katika mradi wa Microsoft Foundry. Huwapa mawakala sehemu moja ya
mwisho ya kutumia zana nyingi, kama vile seva za MCP, OpenAPI, A2A na utafutaji wa wavuti,
na inahitaji rasilimali za Azure (zinazolipiwa). Zana iliyowekwa alama kuwa `require_approval=always`
haizuii `tools/call`; msimbo wa wakala lazima umwombe mtumiaji kwanza.
Utangamano na MCP 2026-07-28 haujajaribiwa
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Linganisha [Foundry Toolkit](#foundry-toolkit) na [MCP bridge](#mcp-bridge), au
soma [muhtasari wa Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP bridge

Katika kozi hii, msimbo wa seva pangishi hutoa zana za seva ya MCP kwa wakala wa Foundry
kama zana za vitendaji. Seva pangishi hukagua orodha ya ruhusa, hukuomba uidhinishe kila
mwito, huutekeleza kwa kutumia mteja wa MCP, na kurudisha matokeo. Huu ni muundo wa
kozi, si bidhaa ya Microsoft, na unatofautiana na
[Foundry Toolbox](#foundry-toolbox) na [Foundry Toolkit](#foundry-toolkit).
Tazama [somo la 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
na [Foundry function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Endelea kujifunza

Rudi kwenye [njia ya kujifunza ya hatua tano](../study_guide.md#five-stage-learning-path)
au [dhana kuu](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->