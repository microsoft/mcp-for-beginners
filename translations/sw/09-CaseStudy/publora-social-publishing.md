# Uchunguzi wa Kisa: Kuchapisha kwenye Mitandao ya Kijamii kupitia Wakala wenye Seva ya MCP ya Mbali

> **Kanusho:** Huduma kadhaa na miradi huria inaweza kuchapisha kwenye mitandao ya kijamii, na timu inaweza pia kuunganisha API ya kila mtandao moja kwa moja. Hali iliyo hapa chini ni mfano mmoja wa hatua kwa hatua unaoonyesha jinsi **seva ya mbali ya MCP yenye uwezo wa kuandika** inaweza kubuniwa na kutumiwa. Publora ni huduma ya kibiashara yenye kiwango cha bila malipo; mbinu zilizoelezwa hapa zinatumika kwa seva yoyote ya MCP inayotekeleza vitendo visivyoweza kutenduliwa kwa niaba ya mtumiaji.

## Muhtasari

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Cha kati. **Muda:** Dakika 20–40, bila kujumuisha usanidi wa akaunti.
Kamilisha [kisa cha nyaraka](./docs-mcp/README.md) na upitie
[usalama](../02-Security/README.md). Hili ni zoezi la maandishi;
halihitaji akaunti ya Publora wala ufikiaji wa mtandao wa kijamii.

Zana yenye uwezo wa *kuandika* hubadilisha data au kutekeleza kitendo cha nje. Rasimu
si sawa na kizuizi cha idhini kinachotekelezwa. *Kutokuwa na athari ya kurudia* kunamaanisha kuwa kurudia
ombi lilelile kunakuwa na athari iliyokusudiwa mara moja tu, chini ya mkataba ulioandikwa.
OAuth ni njia ya mtumiaji kuipa programu ufikiaji wenye mipaka bila
kushiriki nenosiri. PKCE (Uthibitisho Muhimu kwa Kubadilishana Msimbo) husaidia kulinda msimbo wa
uidhinishaji wa OAuth dhidi ya kunaswa.

## Malengo ya kujifunza

- Tofautisha rasimu na mpaka wa idhini unaotekelezwa na seva.
- Tambua tabia salama wakati matokeo ya ombi la kuchapisha hayana uhakika.

Uwezo wa bidhaa ulio hapa chini umehusishwa na
[README ya mchuuzi katika marekebisho baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Picha ya chanzo na huduma inayopangishwa vinatofautiana. Tabia ya itifaki, uchapishaji,
majaribio ya kurudia na majaribio ya huduma inayopangishwa haijathibitishwa hapa; wala
hakuna toleo lililothibitishwa hapa kuwa utekelezaji wa MCP 2026-07-28.

Wakala anaweza kuandaa chapisho kwa mitandao kadhaa, kila mmoja ukiwa na API na
kanuni zake za midia. Zana ya uchapishaji inaweza kutekeleza hatua inayofuata, lakini simu isiyo sahihi
inaweza kufanya maudhui yaonekane hadharani. Kisa hiki kinazingatia kinga za uandishi huo.

## Hali

Timu ndogo ya mahusiano ya wasanidi programu huandaa machapisho ndani ya wakala (Claude, VS Code, Cursor — mteja si muhimu). Wanataka wakala aweze:

- kuona akaunti za mitandao ya kijamii ambazo timu imeunganisha,
- kuandaa chapisho na kulihifadhi kama rasimu ili binadamu aliidhinishe,
- kuambatisha picha,
- kulipangia muda wa kuchapishwa kwenye mitandao kadhaa kwa wakati uliochaguliwa,
- na baadaye kuripoti jinsi lilivyofanya.

La muhimu zaidi, wanataka wakala *asiweze* kuchapisha kimakosa wanapokuwa bado wanafanya majaribio.

## Zana Zilizotumika

- [Seva ya MCP ya Publora](https://github.com/publora/mcp-server) — mchuuzi
  anaeleza huduma ya Streamable HTTP inayopangishwa, yenye zana za kuchapisha, kupanga ratiba,
  midia na akaunti. README yake ya sasa inasema kuwa takwimu za LinkedIn
  zinapatikana kupitia REST API yake, **si** MCP inayopangishwa. Orodha za sajili na
  majina ya zana si uthibitisho wa ufuataji wa itifaki au usalama wa uidhinishaji.

## Mtiririko wa kazi wa dhana

Mlolongo ulio hapa chini unaeleza mtiririko wa kazi uliokusudiwa, si utekelezaji wa huduma inayopangishwa ambao umethibitishwa.
Kagua miundo ya sasa ya zana na ruhusa kabla ya kutegemea
operesheni yoyote. Kwa somo hili, usiunganishe akaunti wala kuchapisha chapisho.

1. **Unganisha seva.** Mchuuzi anaeleza kuingia kupitia kivinjari kwa wateja wa
   OAuth wanaotumika na funguo za API kwa mazingira mengine. Utekelezaji usiohitaji uangalizi
   haumaanishi moja kwa moja kuwa OAuth haitumiki. Thibitisha uwezo halisi wa mteja na
   seva; usiweke vitambulisho katika usanidi unaowasilishwa kwenye hazina.
2. **Orodhesha miunganisho.** Wakala anaita `list_connections` na kupokea akaunti zilizounganishwa pamoja na vitambulishi vyake.
3. **Andaa rasimu.** Wakala anaita `create_post` *bila* muda wa kuratibiwa. Chapisho huhifadhiwa kama rasimu — hakuna kinachochapishwa.
4. **Ambatisha midia.** URL za picha za umma hupitishwa katika simu hiyo hiyo; seva huzipakua na kuzithibitisha.
5. **Panga ratiba.** Baada ya binadamu kuidhinisha, `update_post` huweka hali kuwa imeratibiwa kwa muda wa ISO 8601.
6. **Pima.** Gundua zana za takwimu zinazopatikana kwa mtandao wako.
   Mchuuzi anaeleza `post_stats` kwa akaunti zinazotumia Mastodon na Bluesky;
   tumia nyaraka za REST API yake kwa takwimu za LinkedIn badala ya kudhani
   kuwa zana ya zamani ya `linkedin_post_stats` MCP bado inapatikana kwenye huduma inayopangishwa.

## Mfano wa Maelekezo

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Mchoro wa Mtiririko wa Mermaid

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Utekelezaji wa Kiufundi

Mafunzo yaliyo hapa chini ni mahitaji ya usanifu ya kutathminiwa katika
muunganisho wenye uwezo wa kuandika, si madai kwamba tabia ya mchuuzi ambayo haijatekelezwa imethibitishwa.

### Ugunduzi wazi, utekelezaji ulioidhinishwa

Utekelezaji unaweza kuweka miundo ya zana wazi kwa umma huku ukihitaji uidhinishaji
kwa utekelezaji, au unaweza kulinda vyote viwili. Usidhani kuwa Publora inaruhusu
bila jina `tools/list`: picha ya chanzo iliyochapishwa hukagua ufunguo wa API kabla ya kushughulikia
maombi ya MCP
([chanzo](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Kwa utekelezaji unaofuata itifaki ya sasa, tumia metadata ya kila ombi na
`server/discover`, si `initialize` makubaliano ya awali. Kwa operesheni zinazolindwa na OAuth,
fuata mahitaji ya vipimo vya sasa kuhusu `401` changamoto, metadata ya rasilimali iliyolindwa,
na ugunduzi wa seva ya uidhinishaji. Ugunduzi wazi ni chaguo la uwekaji
hudumani, si ruhusa ya kuita zana.

### Usajili: usajili wa mteja unaobadilika na mbadala wake

Mchuuzi anaeleza kuingia kwa OAuth kupitia kivinjari, lakini metadata ya huduma inayopangishwa, PKCE,
tabia ya tokeni za kuonyesha upya na mbinu za usajili hazijathibitishwa hapa.
Kagua metadata halisi ya rasilimali iliyolindwa na seva ya uidhinishaji
inayohusishwa nayo kabla ya kuchagua mtiririko wa usajili.

Usajili wa mteja unaobadilika (DCR) humwezesha mteja kujisajili kwenye seva ya
uidhinishaji. Katika MCP 2026-07-28, ichukulie kama tabia ya uoanifu iliyopitwa na wakati.
Mbadala unaopendekezwa ni Hati ya Metadata ya Kitambulisho cha Mteja (CIMD): mteja
hupangisha metadata yake kwenye URL ya HTTPS inayotumika kama `client_id`. Usajili wa awali
pia unatumika. Wateja huthibitisha mtoaji wa jibu la uidhinishaji, hutumia PKCE,
na huomba tokeni za rasilimali inayokusudiwa. Kagua seva halisi kabla ya
kudhani kuwa inatumia CIMD.

### Maelezo ya zana si mapambo

Kwa utekelezaji wako, zipe zana vichwa vinavyofaa na vidokezo vinavyohusika:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, na `openWorldHint`.

Wateja wanaweza kutumia vidokezo hivi wanapowasilisha chaguo za uthibitishaji. Ni
vidokezo visivyoaminika, si utekelezaji wa uidhinishaji au idhini; seva lazima itekeleze
kanuni zake yenyewe. Kagua mahitaji ya sasa ya ukaguzi ya kila saraka ya viunganishi
badala ya kudhani kuna sera moja ya kila mahali.

### Fanya vitambulishi visiweze kubuniwa

Nakili vitambulishi vya jukwaa kutoka `list_connections` badala ya kuvibashiri.
Katika seva yako, thibitisha vitambulishi hivyo na umiliki wake kabla ya kubadilisha
au kuchapisha chapisho. Tabia ya kukataa upande wa mchuuzi haijathibitishwa hapa.

Kataa vitambulishi visivyojulikana au visivyoidhinishwa badala ya kutenda kwa kutumia thamani iliyobashiriwa.

### Zuia uchapishaji mapema, kwa ujumbe unaoelekeza hatua ya kuchukua

Baadhi ya mitandao huhitaji midia. Thibitisha mahitaji mahususi ya jukwaa kabla ya
kupanga ratiba, na urudishe hitilafu inayoonyesha hitaji ambalo halijatimizwa.

Kwa mfano, “Instagram inahitaji midia — ambatisha picha au video” unaelekeza hatua zaidi
kuliko ujumbe wa jumla wa `400` hitilafu.

### Fanya majaribio ya kurudia yawe salama

Usidhani kuwa `create_post` au `update_post` inakubali au kutekeleza ufunguo wa
kutokuwa na athari ya kurudia: tabia yake kwenye huduma inayopangishwa haikuthibitishwa. Gundua miundo ya sasa
na usome mkataba wa mtoa huduma kuhusu majaribio ya kurudia. Muda ukiisha na matokeo ya uchapishaji yakawa
hayana uhakika, kagua chapisho lililopo kabla ya kujaribu tena badala ya kuunda
chapisho jingine.

Kwa seva unayoidhibiti, kubali ufunguo wa kutokuwa na athari ya kurudia, uufunge kwenye mpigaji simu na
ombi, kataa matumizi yanayokinzana ya ufunguo huo, na urudishe matokeo yaliyorekodiwa kwa majaribio
yanayofanana ya kurudia. Jaribu maombi yanayojirudia na yanayotokea kwa wakati mmoja kwa kutumia mtoa huduma wa uchapishaji aliyeingizwa
kabla ya kutegemea dhamana hiyo.

### Toa njia ya kupima bila kuchapisha chochote

Tumia mazingira ya majaribio yaliyoandikwa na mtoa huduma au mfumo wa uchapishaji ulioingizwa unapojaribu njia za uandishi
wa data. Mfuatano wa lengo uliobuniwa si kizuizi cha usalama; usidhani kuwa
unazuia uchapishaji.

Kwa seva unayoidhibiti, tenga vitambulisho vya majaribio na maeneo lengwa na
mazingira ya uzalishaji, jaribu kushughulikia idhini na maombi yanayorudiwa, na thibitisha kuwa
mfumo wa uchapishaji haukupokea ombi lolote la akaunti halisi. Usifanye majaribio ya mabadiliko ili tu
kugundua kama kuna utendaji usiobadilisha chochote ambao haujaandikwa.

## Fanya Mazoezi na Uhakiki

Kwa kutumia hali iliyo hapo juu, andika pendekezo la hatua tatu: mwonyeshe binadamu rasimu na
eneo lengwa, rekodi idhini, kisha panga ratiba ya maudhui yaliyoidhinishwa.
Sasa tuseme muda wa simu ya kupanga ratiba umeisha. Usitume ombi la pili la kuandika data bila kufikiri:
kwanza kagua chapisho lililopo na mkataba wa mtoa huduma kuhusu majaribio ya kurudia. Maelekezo
peke yake hayatekelezi idhini; safu ya sera au vitambulisho tofauti lazima
vitekeleze.

Ombi la ugunduzi la kusoma pekee likishindwa, kagua nyaraka za uidhinishaji na
itifaki za mtoa huduma. Usichunguze ruhusa kwa kuchapisha kwenye
akaunti halisi. Bila mazingira ya majaribio yaliyoandikwa, fanya zoezi hili kwa maandishi.

## Muhtasari

- Hatua ya kuchapisha ilihamishwa kutoka kivinjari hadi kwenye mazungumzo yale yale ambamo maudhui yanaandikwa, na desturi ya kuanza na rasimu humshirikisha binadamu. Eleza kwa usahihi maana yake: rasimu ni desturi, si kizuizi. Kitambulisho kilekile kinaweza kupanga ratiba au kuchapisha, kwa hiyo mtu yeyote anayehitaji kizuizi halisi cha idhini lazima akitekeleze nje ya uso wa zana — kwa kutumia vitambulisho tofauti au safu ya sera mbele ya seva.
- Tofauti za kila mtandao — mahitaji ya midia, mpangilio wa machapisho katika mfululizo na vidhibiti vya majibu — hushughulikiwa mara moja kwenye seva badala ya kushughulikiwa na kila wakala anayeitumia.
- Mchuuzi anaeleza miunganisho kadhaa ya wateja. Iwapo muunganisho fulani
  unaunga mkono ugunduzi wa itifaki ya sasa au CIMD lazima kuthibitishwe
  kando; hakuna kati ya hivyo vilivyothibitishwa hapa.

## Marejeleo

- [Seva ya MCP ya Publora (chanzo)](https://github.com/publora/mcp-server)
- [Nyaraka za Publora API na MCP](https://docs.publora.com)
- [Ingizo la Sajili ya MCP: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [Vipimo vya MCP — Uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Vipimo vya MCP — Zana na maelezo](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Nini Kifuatacho

- Kisa cha hiari kilichotangulia: [Usimamizi wa API](./apimsample.md)
- Rudi kwenye: [Muhtasari wa visa vya uchunguzi](./README.md)
- Baada ya visa: [Mada za kina](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->