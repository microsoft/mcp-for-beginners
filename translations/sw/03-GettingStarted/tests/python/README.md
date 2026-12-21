# Thibitisha sampuli za Python za Module 03

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tumia CPython **3.13.17** na MCP Python SDK **2.3.0**.

## Utajifunza nini

Tumia rejeleo hili la hiari la kiwango cha kati pamoja na
[Upimaji na utatuzi wa hitilafu](../../08-testing/README.md).
Ni sehemu ya makadirio ya dakika 45–90 ya somo hilo, bila kujumuisha usanidi.
Utaendesha ukaguzi wa sampuli za Python na kutofautisha trafiki halisi ya MCP na
majibu ya mtoa huduma yaliyoigwa.

## Masharti ya awali

Kamilisha [Seva ya kwanza ya Python](../../01-first-server/solution/python/README.md)
na usome [Module 02](../../../02-Security/README.md) kabla ya mifano ya uidhinishaji
mifano. Ili kupata ukumbusho kuhusu wateja, zana na njia za usafirishaji, tazama
[Dhana kuu](../../../01-CoreConcepts/README.md). Anza kwenye
mzizi wa hazina huku mazingira pepe ya somo la seva ya kwanza yakiwa yamewashwa. Endesha
`python --version` ili kuthibitisha kitafsiri.

## Jinsi ukaguzi unavyofanya kazi

A *fixture* huandaa jaribio na kufanya usafishaji baada yake. Fixture hizi huwasha
seva kwenye mashine ya ndani na hutengeneza funguo za muda za kusaini. Mtoa huduma wa modeli
anaigwa; maombi yanayotumwa kwa seva za MCP ni halisi. Huhitaji
akaunti ya huduma ya wingu wala tokeni ya ufikiaji.

## Endesha seti ya majaribio

### Hatua ya 1: Sakinisha vifurushi vya majaribio

Katika mazingira yako yaliyowashwa, endesha:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Hatua ya 2: Endesha seti zote mbili za majaribio

Ipe pytest saraka zote mbili ili ukague sampuli na kikokotoo:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Uendeshaji ukifanikiwa huishia kwa `passed` idadi ya majaribio na bila hitilafu. Ikiwa
pytest haiwezi kuleta kifurushi, tumia `python -m pip --version` ili kukagua
mazingira kabla ya kurudia hatua ya 1. Jaribio likishindwa, endesha tena hatua ya 2 ukitumia
`-x` ili kusimama kwenye hitilafu ya kwanza na kuona jina lake.

## Ujumuishaji wa majaribio kwa kila mzizi wa sampuli

Njia zote zilizo hapa chini zinahusiana na `03-GettingStarted`. Kuhusu istilahi za tokeni
(JWT na funguo za umma zinazotumiwa kuthibitisha tokeni hiyo), tazama
[Uthibitishaji rahisi](../../11-simple-auth/README.md).
MRTR inamaanisha [ombi la safari nyingi za kwenda na kurudi][mrtr]:
seva inaweza kumwomba mteja wake maelezo zaidi.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Mzizi wa sampuli | Ujumuishaji wa majaribio |
| --- | --- |
| `01-first-server/solution/python` | Ugunduzi, zana zote mbili na kiolezo |
| `02-client/solution/python` | Mteja aliyeanzishwa kutoka nje ya saraka yake; utafutaji wa hiari wa msimbo kupitia stdio |
| `03-llm-client/solution/python` | Matokeo ya zana yanarudishwa kwa modeli iliyoigwa |
| `05-stdio-server/solution/python` | Zana nne na hoja batili |
| `06-http-streaming/solution/python` | Maendeleo, uelekezaji na vichwa vya HTTP |
| `10-advanced/code/python` | Ufafanuzi wa zana, uthibitishaji na mteja |
| `11-simple-auth/code/basic/python` | Uthibitishaji wa tokeni na `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Utiaji saini wa tokeni; hakuna seva ya MCP |
| `11-simple-auth/solution/python` | Uthibitishaji wa tokeni na `Admin.Write` |
| `16-foundry-toolbox/python` | Kichwa cha Bearer, uorodheshaji wa zana na metadata ya idhini dhidi ya seva ya ndani ya kuigiza; hakuna Azure |
| `samples/python` | Zana za kikokotoo, kugawanya kwa sifuri na mteja |

Baadhi ya mifano hutumia visaidizi vilevile: sampuli mbili za uthibitishaji hutumia ukaguzi uleule wa
tokeni.
Endesha njia zote mbili katika hatua ya 2 ili ujaribu msimbo unaotumiwa pamoja na
kikokotoo. Seti ya majaribio pia hukompaila vijisehemu vya Python kutoka kwa masomo yaliyochaguliwa
na huendesha mfano wa upimaji na kikokotoo cha Toolkit bila muunganisho wa intaneti.

## Ukaguzi wa itifaki na usalama

Ugunduzi huuliza seva inachounga mkono. Wateja hufunga `mode="2026-07-28"`,
hutuma `server/discover` halisi kwa kutumia
`client.session.send_discover("2026-07-28")`na kuthibitisha `DiscoverResult`, kisha
huitumia. Katika SDK hii, `session.discover()` peke yake hurejesha matokeo ya kubuni
yaliyohifadhiwa kwenye akiba na kusakinishwa na hali ya kufunga. Kurudi kiotomatiki kwenye tabia ya zamani na
matokeo ya kubuni si ushahidi wa usaidizi wa kisasa.
Majaribio mengine hukagua ujumbe moja kwa moja. Hukagua aina ya matokeo,
ikiwa matokeo yanaweza kutumiwa tena, ikiwa orodha za zana zinazorudiwa hudumisha
mpangilio uleule, na ikiwa toleo lisilotumika hurejesha `-32022`.
Majaribio hujaribu zana, rasilimali na violezo vya rasilimali. Seva hizi
hazitoi vidokezo.

Ukaguzi wa HTTP huhitaji POST zenye metadata zinazolingana za/mbinu/na jina, bila
uanzishaji wa zamani, vichwa vya kipindi, au mtiririko wa GET unaojitegemea.
Majaribio ya uidhinishaji hutofautisha sifa za kuingia ambazo hazipo au si halali (401)
na sifa za kuingia zisizo na ruhusa ya kufanya operesheni hiyo (403). Pia
hukagua sahihi, muda wa kuisha, mtoaji na mpokeaji aliyekusudiwa wa tokeni.
Majaribio ya MRTR hutumia [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), seva ya
elicitation ya majaribio pekee, badala ya mifano ya Sampling iliyoondolewa. Hujaribu
miito halisi ya stdio na HTTP, idhini ya/kukataa/kughairi, kuchezea data, kuisha kwa muda,
hoja zilizobadilishwa, kukataa mwendelezo kati ya zana na kati ya wapigaji tofauti, na
kurudia ombi lilelile. Jaribio la mada iliyothibitishwa bado hutumia kithibitishaji halisi cha JWT
kutoka kwenye suluhisho la uthibitishaji.

## Vizuizi

Seti ya majaribio haikagui mtoa huduma halisi wa modeli, kuingia kwenye akaunti au uwekaji kwenye mazingira ya uzalishaji.
Fixture ya majaribio huhifadhi rekodi kwenye kumbukumbu; kuwasha upya hupoteza data hiyo.
Hali iliyofungwa haizuii kurudia ombi lilelile na kuunda rekodi nyingine.
Mabadiliko ya uzalishaji yanahitaji utaratibu wa kudumu wa kutorudia operesheni, unaohusishwa na mpigaji, pamoja na
uidhinishaji kwa kila operesheni. Fixture hii si mfano wa uwekaji kwenye mazingira ya uzalishaji.

Soma zaidi: [upimaji rasmi wa SDK](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
na [uidhinishaji](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Jipime uelewa wako

Jaribio la mteja wa modeli likifaulu, lilikagua njia ipi? Modeli iliyoigwa
inaweza kuomba zana na kupokea matokeo yake kupitia mteja na
seva halisi ya MCP. Halikujaribu akaunti yako halisi ya mtoa huduma.

## Muhtasari na hatua inayofuata

Unaweza kutumia ukaguzi wa ndani kujaribu zana, njia za usafirishaji na uidhinishaji
bila kutuma data kwa mtoa huduma. Rudi kwenye
[Upimaji na utatuzi wa hitilafu](../../08-testing/README.md) ili kubuni ukaguzi wako mwenyewe.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->