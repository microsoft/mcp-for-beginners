# Utangulizi wa ujumuishaji wa hifadhidata za MCP

Somo hili linahusu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia CPython **3.13.17**, SDK rasmi ya Python **mcp 2.3.0**, na, kwa hiari,
Inspector **2.18.0**. Anza na [suluhisho la pamoja](../solution/README.md).
Maabara hii ya kiwango cha juu huchukua dakika 45–90, bila kujumuisha usanidi na upakuaji. Kabla ya
kuanza, kamilisha [moduli ya 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
au upate/uzoefu sawa na wa mteja na seva za MCP. Ujuzi wa msingi wa Python na SQL utasaidia.

## Malengo ya kujifunza

- Fafanua MCP na manufaa yake kwa ujumuishaji wa hifadhidata.
- Tambua vipengele vya seva ya MCP inayotumia hifadhidata.
- Elewa mahitaji ya biashara ya kubuniwa ya Zava Retail.
- Tambua mifumo salama na inayoweza kukua ya ufikiaji wa data.
- Tambua zana na teknolojia zinazotumiwa katika mfululizo huu wa kujifunza.

## Kwa nini uunganishe msaidizi na hifadhidata?

Data iliyotumiwa kufunza modeli haina taarifa za mauzo ya duka za leo. Mpangishi wa MCP anaweza
kuipa modeli zana zinazotumia mifumo ya moja kwa moja, kumwomba mtumiaji aidhinishe matumizi yake,
na kuonyesha matokeo. Kile kinachoitwa **mpangishi** kina mteja wa MCP **mteja** anayegundua
na kuita **seva**. Jibu la lugha ya kawaida ni kazi ya modeli ya/mpangishi;
seva ya hifadhidata hurejesha ukweli uliopangwa, si wakala asiyezuiliwa.

Zava Retail ni msururu wa kubuniwa wenye wasimamizi wa maduka, wasimamizi wa maeneo, na
duka la mtandaoni. Msimamizi wa duka anahitaji kuona mauzo na hesabu ya bidhaa za duka lake mwenyewe. Msimamizi wa eneo
anaweza kuruhusiwa kufikia maduka kadhaa. Hakuna kati ya majukumu haya linalopaswa kupata ufikiaji kwa kutaja tu
duka lingine kwenye agizo.

Tumia maswali haya katika maabara zote:

1. Ni bidhaa zipi zilizozalisha mapato Seattle katika kipindi maalum?
1. Ni bidhaa zipi zilizoidhinishwa zinazofanana na "mavazi yasiyopitisha maji kwa kazi za bustani"?
1. Je, mtumiaji aliyeidhinishwa kwa Seattle pekee anaweza kusoma data ya Redmond, hata baada ya swali lisilofaulu?

## Istilahi za maabara

Mtumiaji **aliyeidhinishwa** ni utambulisho au usanidi unaoaminika ambao ruhusa zake
hukaguliwa. Jukumu la **hifadhidata** ni utambulisho au kikundi cha PostgreSQL chenye
mapendeleo mahususi. Kikundi cha **miunganisho** hutumia tena idadi ndogo ya
miunganisho ya hifadhidata; kila operesheni bado inahitaji idhini yake yenyewe.
**Ingizo la kawaida/la towe (stdio)** huunganisha michakato kupitia mitiririko ya ingizo na
towe. JSON-RPC ndiyo fomati ya ujumbe inayotumiwa kwa maombi na majibu ya MCP.

Kipachiko **cha vekta** ni orodha ya nambari zinazowakilisha maudhui kwa ajili ya kulinganisha
kufanana. **pgvector** huongeza hifadhi na ulinganishaji wa vekta kwenye PostgreSQL.
Uzalishaji ulioboreshwa kwa urejeshaji (RAG) hutumia data iliyorejeshwa kuweka msingi wa
jibu la modeli. Microsoft Entra ID ni huduma ya utambulisho inayotumiwa kupata
kitambulisho tofauti kwa mtoa huduma wa Azure OpenAI wa hiari.

## Fuatilia ombi moja

**Usalama wa kiwango cha safu mlalo (RLS)** ni kipengele cha PostgreSQL kinachochuja safu mlalo kwa kutumia
sera za hifadhidata. Mpangaji **ni** kundi la data linalolindwa kivyake; katika
mfano huu, kila duka ni mpangaji. Ombi la **mizunguko mingi ya mawasiliano (MRTR)** huruhusu
seva kuomba ingizo linalokosekana na mteja kujaribu tena operesheni pamoja nalo.
Dhana hizi zinachunguzwa katika maabara zijazo.

Mteja hutuma `server/discover`, kisha `tools/call` pamoja na metadata ya sasa ya kila ombi
. `sales_summary` hukagua tarehe na kulinganisha duka lililoombwa na
mtumiaji anayeaminika. Hifadhi-mkusanyiko hukopa muunganisho kutoka kwenye mkusanyiko, hufungua muamala wa
kusoma pekee, na kuweka muktadha wa RLS wa ndani ya muamala. PostgreSQL huendesha
jumla isiyobadilika yenye vigezo na kutumia sera zake. Seva hurejesha
matokeo `complete` yenye safu mlalo zilizopangwa.

Ombi linalofuata lazima liwe na hoja na idhini zake lenyewe. Ugunduzi
si kuingia, na chaguo la awali la duka si mamlaka ya kudumu. Itifaki ya sasa
haina mabadilishano ya kuanzisha muunganisho wala kipindi endelevu cha MCP kinachoweza kutumika kama
hifadhi ya utambulisho.

Kwa utafutaji wa bidhaa, kiunganishi cha mtoa huduma hupata tokeni **tofauti ya** Microsoft Entra
na kuomba kipachiko kutoka kwa uwekaji wa Azure OpenAI wa mwendeshaji.
PostgreSQL hulinganisha vekta hiyo na vekta za bidhaa zilizohifadhiwa. Maelezo ya bidhaa
yaliyorejeshwa ni maudhui yasiyoaminika, si maagizo kwa msaidizi.

## Elewa mipaka

| Tabaka | Wajibu | Si mbadala wa |
| --- | --- | --- |
| MCP SDK | Uelekezaji, skima, metadata ya ombi, matokeo | Uidhinishaji wa biashara |
| Programu | Orodha ya maduka yanayoruhusiwa na operesheni zenye mipaka | Ruhusa za hifadhidata |
| PostgreSQL | Jukumu la kusoma pekee, funguo changamani, RLS, muda wa mwisho | Kuthibitisha tokeni ya ufikiaji ya nje |
| Kiunganishi cha mtoa huduma | Mwisho mahususi/wa huduma na kitambulisho tofauti | Ruhusa ya kufichua data ya mtumiaji kwa mtoa huduma |
| Mpangishi | Idhini ya kutumia zana na uwasilishaji wa matokeo | Utenganishaji wa wapangaji ndani ya seva |

Programu inayoweza kuendeshwa ni mchakato wa **ndani wa stdio** uliowekwa usanidi na mwendeshaji wake.
Kigezo chake cha `ALLOWED_STORES` mazingira ni usanidi unaoaminika wa mchakato,
si mfumo wa uthibitishaji wa HTTP. Maabara ya [usalama](../02-Security/README.md)
inaeleza mpaka wa ziada unaohitajika kwa uwekaji wa HTTP wa watumiaji wengi.

## Chaguo za teknolojia

Tumia asyncpg kwa ufikiaji wa PostgreSQL kupitia mkusanyiko wa miunganisho na pgvector kwa ufanano wa cosine.
Tumia Azure OpenAI katika Microsoft Foundry kwa vipachiko halisi, huku jina la uwekaji
likitolewa na mwendeshaji. Upatikanaji wa modeli, bei, muda wa kusubiri, au ukubwa wa
vektahauhisiwa kutokana na jina la uwekaji.

Skima ndogo ina maduka, bidhaa/hesabu ya bidhaa, wateja, mauzo,
vipengee vya mauzo, na vipachiko vya bidhaa. Rekodi za awali ni za kubuniwa. Wasifu nyeti
wa wateja na data ya malipo hazihitajiki kufundishia somo hili.

## Zoezi

Soma [ramani ya somo](../README.md#choose-your-next-lab).
Kwa kila swali la biashara, tambua zana, ukaguzi wa idhini, swali la SQL,
na ushahidi ambao ungethibitisha usahihi. Eleza kwa nini viiga vya nje ya mtandao
haviwezi kuthibitisha kwamba PostgreSQL ilitekeleza RLS.

Kagua jibu lako: `sales_summary` hukagua orodha ya maduka yanayoruhusiwa kabla ya kutekeleza
swali lisilobadilika la mauzo. Ni jaribio dhidi ya PostgreSQL pekee linaloweza kuthibitisha kwamba sera zake
halisi za RLS zinatekeleza utenganishaji.

## Ulichojifunza

MCP husanifisha ufikiaji wa zana, si ruhusa ya kufikia kila safu mlalo. Hoja zilizo wazi,
uidhinishaji wa programu, na utenganishaji wa hifadhidata hufanya kazi pamoja.
[Iliyotangulia: moduli ya 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Inayofuata: usanifu](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->