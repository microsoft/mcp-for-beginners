# Utangulizi wa Itifaki ya Muktadha wa Modeli (MCP)

[![Video ya hiari: utangulizi wa Itifaki ya Muktadha wa Modeli](../../../translated_images/sw/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Video ni ya hiari; somo hili lililoandikwa lina taarifa unazohitaji.
Video ina manukuu ya kiotomatiki ya Kiingereza, lakini usahihi wake
haujathibitishwa. Huenda ikaeleza marekebisho ya awali ya itifaki.

Somo hili linahusu [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Huenda msaidizi wa AI akahitaji kutafuta hati au kukokotoa matokeo kabla ya
kujibu. Programu yake inaunganishaje na vipengele hivi bila
kujenga muunganisho tofauti kwa kila kimoja? MCP hutoa njia ya pamoja kwa
programu kuwasiliana na programu zinazotoa vipengele hivyo.

**Muda unaokadiriwa:** dakika 20–40 za dhana, bila kujumuisha usanidi. Hakuna
usakinishaji, akaunti, ufunguo wa API, au uzoefu wa upangaji programu unaohitajika ili kusoma
somo hili au kukamilisha zoezi lake la kufikiri. Kuwa na ufahamu wa msaidizi wa AI
kunasaidia lakini si lazima. Mazoezi ya hiari ya ndani mwishoni huchukua
dakika 45–90 za ziada, bila kujumuisha upakuaji wa vifurushi.

## Malengo ya kujifunza

Baada ya somo hili, utaweza:

- Kueleza MCP inaunganisha nini na kwa nini itifaki ya pamoja husaidia.
- Kutambua mwenyeji, mteja, seva na modeli katika mwingiliano rahisi.
- Kutofautisha zana, rasilimali na vidokezo.
- Kueleza mahali ruhusa na idhini ya mtumiaji vinapohusika katika ombi la zana.

## Itifaki ya Muktadha wa Modeli ni nini?

Itifaki ya **Muktadha wa Modeli (MCP)** ni **itifaki huria** ambayo kupitia hiyo programu za AI
huunganisha programu na data na shughuli. A **itifaki** ni seti ya kanuni
za kubadilishana ujumbe. A **modeli kubwa ya lugha (LLM)** ni modeli iliyofunzwa
kuelewa na kuzalisha lugha. A **zana** ni shughuli ambayo programu
inaweza kuomba, kama utafutaji au hesabu. MCP **seva** ni programu
inayotoa zana au data. MCP **mteja** ni sehemu ya programu ambayo
hutuma maombi kwa seva. Kiolesura cha programu tumizi (API) ni
njia ya programu kuomba utendaji wa kipengele kingine. LLM inaweza
kupendekeza hatua, lakini programu huamua kama itaichukua na matokeo gani
ya kushiriki na modeli.

---

## Kwa nini itifaki ya pamoja ni muhimu

Kadiri programu za AI zinavyokua, itifaki ya pamoja inaweza kurahisisha
kujenga, kubadilisha na kutumia tena miunganisho. MCP husaidia kwa:

- Kutoa kiolesura cha pamoja kati ya wateja na seva za programu
- Kupunguza suluhisho dhaifu za kipekee zilizoundwa kwa matumizi moja
- Kuwezesha seva zinazooana kutumiwa tena katika programu tofauti za mwenyeji

Fuata
[hazina rasmi ya MCP](https://github.com/modelcontextprotocol/modelcontextprotocol)
kwa mabadiliko ya itifaki na usimamizi. Kuwa itifaki huria hakuhakikishi
kwamba kila utekelezaji unaunga mkono marekebisho au vipengele vya hiari vilevile.

## Jinsi MCP inavyopunguza kazi za kurudia za kuunganisha

Bila itifaki ya pamoja, programu inaweza kuhitaji muunganisho tofauti
kwa kila zana au chanzo cha data. MCP hubadilisha sehemu ya kazi hiyo ya kurudia kwa
ujumbe wa pamoja. Kila seva bado inahitaji muunganisho wake na huduma
inayotoa, na uoanifu pamoja na matengenezo bado ni muhimu.

### Faida za itifaki ya pamoja

| Faida | Maelezo |
| --- | --- |
| Uoanifu | Njia ya pamoja ya programu tofauti kuwasiliana |
| Uthabiti | Miundo ya ujumbe ya pamoja |
| Utumiaji tena | Seva zinaweza kushirikiwa na wenyeji walio na ruhusa ya kuzitumia |
| Kasi ya uendelezaji | Maktaba za pamoja hupunguza kazi za kurudia za kuunganisha |

---

## Muundo wa MCP

MCP hufuata **muundo wa mteja na seva**, ambapo:

- **Mwenyeji wa MCP** ni programu, kama kihariri cha msimbo au msaidizi, zinazoratibu
  ufikiaji wa modeli, mwingiliano wa mtumiaji na ruhusa. Mwenyeji anaweza kutumia modeli
  ya ndani au mtoa huduma wa modeli wa mbali.
- **Wateja wa MCP** ni vipengele vya itifaki ndani ya mwenyeji vinavyotuma maombi kwa
  seva za MCP.
- **Seva za MCP** hutoa zana, rasilimali, vidokezo na vipengele vingine vya itifaki.

### Seva inaweza kutoa nini

- **Rasilimali** – Data ambayo mteja anaweza kusoma, kama hati.
- **Vidokezo** – Violezo vya ujumbe vinavyoweza kutumiwa tena na kusaidia watumiaji au programu
  kuongoza modeli.
- **Zana** – Shughuli ambazo mteja anaweza kuomba, kama utafutaji au hesabu.

Maelezo ya hiari ya itifaki yafuatayo hayahitajiki kwa zoezi:

- **Ingizo la ziada** – Ikiwa seva inahitaji maelezo zaidi ili kukamilisha
  shughuli, inaweza kuiomba mwenyeji atafute maelezo hayo. Mwenyeji anaweza kumuuliza
  mtumiaji, kuangalia kanuni zake na kutuma ombi jipya lenye jibu lililoidhinishwa.
- **Sampling** – Kipengele cha zamani kilichoruhusu seva kumwomba mwenyeji atumie
  modeli yake. Sampling imeacha kutumika (haipendekezwi tena kwa utekelezaji mpya
  wa MCP) katika `2026-07-28`. Seva mpya hazipaswi kutumia Sampling.
  Seva inayohitaji modeli inaweza kutumia muunganisho tofauti ulioidhinishwa kwa
  huduma inayotoa modeli. MCP haiendeshi modeli.
- **Roots** – Kipengele cha zamani cha kushiriki maeneo ya mfumo wa faili na seva.
  Roots imeacha kutumika (haipendekezwi tena kwa utekelezaji mpya) wa MCP
  `2026-07-28`. Badala yake, tumia ingizo za zana, vitambulishi vya rasilimali au usanidi wa seva
  unaoaminika.

### Jinsi ujumbe unavyosafiri

MCP hufafanua ujumbe na jinsi unavyosafiri:

- **Ujumbe**: MCP hutumia JSON-RPC 2.0, njia ya kawaida ya programu kutuma
  maombi na majibu.
- **Usafirishaji**: Ingizo na matokeo ya kawaida (stdio) huruhusu mwenyeji kuwasiliana
  na programu ya ndani. HTTP Inayoweza Kutiririshwa huunganisha na seva kupitia HTTP;
  seva inaweza kufanya kazi kwenye kompyuta hiyo hiyo au nyingine. Inaweza kutumia
  matukio yanayotumwa na seva (SSE) kutuma jibu kwa sehemu kadiri yanavyokuwa tayari. Usafirishaji wa zamani wa HTTP+SSE
  umeacha kutumika (haupendekezwi tena kwa utekelezaji mpya).

Bado huhitaji kukariri maelezo ya ujumbe. Katika MCP `2026-07-28`, kila
ombi hujumuisha maelezo ya itifaki na mteja kwenye metadata (ya ziada
taarifa zilizoambatishwa kwenye ombi). Seva inaweza kumwambia mteja vipengele
inavyounga mkono. Ikiwa matoleo yao ya itifaki hayalingani, seva
hurejesha hitilafu. Programu bado inawajibika kufuatilia hali yake yenyewe
na kuamua nani anayeruhusiwa kutekeleza kila hatua.

---

## Jinsi ombi la MCP linavyofanya kazi

Kwa mfano, msaidizi anaweza kutumia seva ya kikokotoo kujibu swali:

1. Mtumiaji huuliza swali kwa mwenyeji. Mwenyeji hukagua vipengele ambavyo seva
   inatoa na kuorodhesha zana zinazopatikana kupitia mteja wake wa MCP.
2. Modeli hupokea muktadha unaoruhusiwa na maelezo ya zana, na inaweza kupendekeza
   mwito wa zana.
3. Mwenyeji hukagua kanuni zake kuhusu hatua zinazoruhusiwa, hupata idhini yoyote inayohitajika,
   kisha hutuma mwito kupitia mteja. Seva hujitegemea kukagua
   kama ombi linaruhusiwa.
4. Seva hutekeleza shughuli na kurudisha matokeo kwa mwenyeji. Mwenyeji
   anaweza kuyashiriki na modeli, kisha kumwonyesha mtumiaji jibu.

Mchoro ufuatao pia unaonyesha seva ya pili ya hiari. Mwenyeji
huwasiliana na modeli yake kando na wateja wake wa MCP.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Maelezo ya maandishi:** Programu huwasiliana na modeli ya AI kando. Inatumia
mteja mmoja wa MCP kuwasiliana na seva ya ndani ya kikokotoo na mteja mwingine wa MCP
kuwasiliana na seva ya mbali ya utafutaji. Mtumiaji hutuma swali kwa programu
na kupokea jibu lake.

## Jenga seva baadaye

Seva za MCP huruhusu programu za AI kutumia zana na data zaidi.

Baada ya somo la dhana kuu, masomo ya kuanza yanakuongoza katika
kujenga seva na mteja. Kifurushi cha uendelezaji wa programu (SDK) hutoa
maktaba na mifano ya kufanya kazi na MCP:

- [SDK ya Python](https://github.com/modelcontextprotocol/python-sdk)

- [SDK ya TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)

- [SDK ya Java](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

Somo la [seva ya kwanza](../03-GettingStarted/01-first-server/README.md) ndilo
sehemu ya kuanzia ya vitendo baada ya dhana kuu. Utekelezaji wa
[vitendo](../04-PracticalImplementation/README.md) ni
marejeleo ya hiari ya baadaye. Fuata mwongozo wa usanidi na uoanifu wa kila somo; toleo la SDK pekee halihakikishi uoanifu wa itifaki.
Fuata mwongozo wa usanidi na uoanifu wa kila somo; toleo la SDK pekee halihakikishi uoanifu wa itifaki.

## Mifano ya matumizi ya MCP

MCP huruhusu programu za AI kutumia zana na data mbalimbali:

| Programu | Maelezo |
| --- | --- |
| Taarifa za biashara | Tafuta taarifa katika mifumo ya biashara iliyoidhinishwa |
| Kazi za hatua nyingi | Unganisha zana zinazoruhusiwa ili kukamilisha kazi |
| Programu za maandishi, picha na sauti | Fanya kazi na aina za maudhui zinazotumika |
| Data ya sasa | Pata taarifa za hivi karibuni kutoka chanzo cha data |

### Kiolesura cha pamoja, si API ya modeli

Mlinganisho wa USB-C ni muhimu kwa kuelewa kiolesura cha pamoja, lakini una
mipaka yake. MCP husawazisha mawasiliano kati ya wateja na seva za programu,
si jinsi modeli ya lugha inavyounda jibu au jinsi kila huduma inavyofanya kazi. Seva
bado inahitaji msimbo wa kuunganisha na chanzo chake cha data, na mwenyeji bado anahitaji
kuunganisha na modeli ya lugha, kukagua ruhusa zake na kutumia toleo lilelile la MCP
kama seva zake.

Seva inaweza kutoa zana nyingi. Kila zana ina jina, maelezo na
skima ya ingizo (maelezo ya taarifa inayotarajia). Mteja
anayeoana anaweza kuorodhesha zana na kuomba seva iendeshe mojawapo. Zana ni shughuli moja
inayotolewa na seva, si jina jingine la seva.

### Ufikiaji wa taarifa

Seva pia inaweza kuweka taarifa kupatikana kwa programu. Kwa mfano,
seva inaweza kuruhusu programu kutafuta hati katika maktaba ya kampuni. Seva nyingine
inaweza kutoa zana za kutuma barua pepe au kusasisha rekodi. Mteja anaweza kusoma
hati kama rasilimali au kuomba seva iendeshe zana ya utafutaji; rasilimali na
zana ni vipengele tofauti.

Baada ya seva kusanidiwa na kuidhinishwa kutumika, mwenyeji anaweza kujua vipengele
inavyotoa na kuorodhesha zana au rasilimali zinazoruhusiwa kwa kutumia muundo
wa kawaida. Usanidi, maelezo ya kuingia, idhini ya mtumiaji au modeli inayotumika
huenda bado zikahitajika. Maelezo na maudhui yanayorejeshwa ni data isiyoaminika, si
ruhusa ya kubatilisha kanuni za mwenyeji.

Mchoro ufuatao unaonyesha programu ikitumia seva mbili kwa taarifa na
shughuli tofauti.

### Mfano: programu yenye seva mbili

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Maelezo ya maandishi:** Mtumiaji huuliza programu swali. Programu
hutumia muunganisho wa modeli kwa modeli ya AI na wateja tofauti wa MCP kwa seva mbili.
Kila seva inaweza kutoa taarifa na zana. Programu
hudhibiti matokeo ya kushiriki na modeli.

Mwenyeji huunganisha zana na data zinazoruhusiwa kutoka seva nyingi. MCP hai
ziunganishi seva zenyewe kiotomatiki. Seva inaweza pia kutumia mteja wa MCP
kuunganisha na seva nyingine, lakini hilo linahitaji usanidi wake,
maelezo ya kuingia, ruhusa na ukaguzi wa usalama.

Kuunganisha seva hakuunganisha ruhusa zake. Ipe kila muunganisho ufikiaji unaohitaji tu.
Usiwahi kupitisha tokeni ya ufikiaji ya huduma moja (kitambulisho kinachothibitisha
ufikiaji) kwa huduma nyingine.

### Hiari: ingizo la ziada wakati wa mwito wa zana

Mfano huu wa hiari unapanua kipengele cha ingizo la ziada kilichoelezwa hapo juu. Ikiwa
seva haiwezi kukamilisha shughuli bila maelezo zaidi, humwomba mwenyeji
maelezo hayo. Mwenyeji huamua kama atamuuliza mtumiaji na kama jibu
inaruhusiwa. Kisha mwenyeji hutuma ombi jipya kwa seva. Seva hurudisha
matokeo kwa mwenyeji, ambaye huamua taarifa gani ya kushiriki na modeli.

## Faida na mipaka ya vitendo

MCP inaweza kusaidia programu:

- **Kupata taarifa za sasa**: Modeli zinaweza kutumia taarifa kutoka chanzo kilicho nje ya
  data yake ya mafunzo.
- **Kutumia shughuli maalumu**: Modeli zinaweza kuomba zana zifanye kazi ambazo haziwezi
  kuzifanya zenyewe.
- **Kutumia muktadha wa ziada**: Taarifa zilizopatikana zinaweza kusaidia kujibu swali,
  lakini zinaweza kuwa pungufu, zisizo sahihi au hasidi, na zinahitaji kukaguliwa.
- **Kudhibiti data inayoshirikiwa**: Mwenyeji anaweza kuzuia data inayofika kwenye modeli.
  MCP pekee haihakikishi faragha wala kuzuia data nyeti kuingia kwenye
  vidokezo, kumbukumbu au matokeo ya zana

## Hiari ya vitendo: endesha seva ya ndani ya kikokotoo

Zoezi la kufikiri hapa chini halihitaji programu yoyote. Ikiwa ungependa kuona mteja wa MCP
akiwasiliana na seva halisi, endesha jaribio la kikokotoo cha Python kwenye hazina.
Jaribio huanzisha seva kama mchakato wa ndani, hukagua uungaji mkono wake wa itifaki,
na kuita zana zake za kikokotoo kupitia ingizo na matokeo ya kawaida
(stdio). Haliiti huduma ya wingu wala kuhitaji ufunguo wa API. Msimbo chanzo wa seva
na majaribio yake viko katika
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Mahitaji:** Nakala ya ndani ya hazina hii, CPython 3.13.17 na
muunganisho wa intaneti wa kupakua vifurushi. Pakua na utoe hazina,
au tumia nakala iliyopo. Katika amri hizi, mzizi wa hazina ni
folda iliyo na `03-GettingStarted`; anza hapo. Mfano huu umeweka SDK ya Python ya
MCP kwenye toleo la 2.3.0. Amri hizi huunda mazingira pepe ndani ya
folda ya mfano, kwa hiyo vifurushi havisakinishwi kwenye Python ya mfumo wako. Huhitaji
kuwasha mazingira au kuanzisha seva mwenyewe.

1. Nenda kwenye folda ya mfano na uhakikishe Python imesakinishwa. Amri ya toleo
   inapaswa kuonyesha `Python 3.13.17`.
2. Unda mazingira yaliyotengwa, sakinisha mfano na vitegemezi vya majaribio,
   kisha endesha jaribio.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS na Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Matokeo yanayotarajiwa:** Pytest huripoti `1 passed`. Jaribio huthibitisha kwamba
mteja hugundua uungaji mkono wa seva kwa MCP `2026-07-28`, kisha huita
zana za kikokotoo ili kuthibitisha kuwa kujumlisha, kutoa, kuzidisha, na
kugawanya kunatoa matokeo yanayotarajiwa na kugawanya kwa sifuri kunatoa hitilafu.

**Utatuzi wa matatizo:** Ikiwa Python itaonyesha toleo tofauti, sakinisha CPython
3.13.17 na utumie mkalimani huyo kuunda mazingira. Ukiona
`ModuleNotFoundError` kwa `mcp` au `pytest`, endesha tena `pip install` amri
iliyo hapo juu kisha endesha jaribio kwa kutumia kitekelezaji cha Python cha mazingira yale yale ya mtandaoni
ya Python. Ikiwa folda ya sampuli haipatikani, rudi kwenye mzizi wa hazina
kisha ujaribu tena. Jaribio lililoshindwa linajumuisha dai au hitilafu ya seva inayohitaji
kushughulikiwa; usilichukulie kama matokeo yaliyofaulu.

## Zoezi: fuatilia ombi

Hakuna programu wala akaunti inayohitajika kwa zoezi hili. Wazia ukiomba msaidizi
ahesabu `12 + 8`. Mfumo unaomwandalia una ufikiaji wa seva ya MCP ya kikokotoo.

1. Tambua mfumo mwenyeji, mteja, seva na modeli katika hali hii.
2. Fuatilia ombi kuanzia swali la mtumiaji hadi jibu. Nani huamua
   iwapo hesabu iliyopendekezwa itatekelezwa?
3. Ikiwa seva pia inatoa zana inayofuta faili, je, pendekezo la modeli pekee
   linapaswa kuidhinisha kitendo hicho?

### Jipime uelewa wako

1. Programu ya msaidizi ndiyo **mfumo mwenyeji**. Mteja wake wa MCP **hutuma** maombi kwa kikokotoo
   seva **ya MCP**. Modeli ya lugha **huchambua** swali na inaweza kupendekeza
   hesabu.
2. Mfumo mwenyeji huipa modeli maelezo ya zana zinazoruhusiwa. Ikiwa modeli
   itapendekeza hesabu, mfumo mwenyeji hukagua sera na idhini yoyote inayohitajika,
   kisha mteja wake hutuma ombi kwa seva. Seva hurejesha `20`;
   matokeo ambayo mfumo mwenyeji unaweza kumpa modeli na kuonyesha jibu. Hakuna seva
   iliyotekelezwa katika zoezi hili la kufikirika.
3. Hapana. Mfumo mwenyeji lazima utekeleze sera yake na upate idhini yoyote inayohitajika;
   seva nayo hutekeleza udhibiti wa ufikiaji kivyake. Chukulia matokeo ya zana kuwa
   data zisizoaminika, wala si maagizo ya kukwepa ukaguzi huo.

Ikiwa ulichanganya mteja na seva, pitia tena [usanifu wa MCP](#mcp-architecture)
na usome maelezo mbadala ya maandishi baada ya mchoro wake. Ikiwa huna uhakika kuhusu
idhini, pitia [Jinsi ombi la MCP linavyofanya kazi](#how-an-mcp-request-works).

## Mambo muhimu ya kukumbuka

Yafuatayo ni mambo muhimu ya kukumbuka kuhusu matumizi ya MCP:

- **MCP** huweka kiwango cha jinsi wateja wa programu wanavyowasiliana na seva zinazotoa
  zana na data; uunganishaji wa modeli ni jambo tofauti
- Hurahisisha **kuongeza zana na data** kwenye programu
- Hutumia **ujumbe thabiti** kwa mawasiliano
- Huwezesha programu **kutumia tena seva zinazooana** kwa kazi zaidi

## Rasilimali za ziada

- [Hazina ya MCP kwenye GitHub](https://github.com/modelcontextprotocol)

## Endelea na safari

Iliyotangulia: [Muhtasari wa mtaala](../README.md) · Inayofuata:
[Dhana kuu](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->