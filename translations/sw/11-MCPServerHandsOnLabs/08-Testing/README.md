# Kupima na kutatua hitilafu

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia CPython **3.13.17**, **mcp 2.3.0**, na Inspector ya hiari **2.18.0**.
Saraka ya [majaribio](../../../../11-MCPServerHandsOnLabs/solution/tests) ni msimbo unaotekelezeka, si pseudocode.
Tenga dakika 45–90, bila kujumuisha usanidi. Kamilisha
[utengenezaji wa zana](../06-Tools/README.md) na
[usanidi wa nje ya mtandao](../solution/README.md#run-without-external-services).
Ukaguzi wa hifadhidata ya moja kwa moja na mtoa huduma unahitaji huduma za hiari katika maabara 04
na 07; bado unaweza kukamilisha njia ya nje ya mtandao bila huduma hizo.

## Malengo ya kujifunza

- Tekeleza seti za majaribio ya vipimo na ujumuishaji.
- Chagua mipaka inayofaa ya majaribio ya zana/na hifadhidata.
- Tatua hitilafu za itifaki, programu, hifadhidata na mtoa huduma.
- Thibitisha utendaji chini ya mzigo halisi.
- Fuatilia matokeo kwa kutumia telemetry inayowezesha kuchukua hatua.
- Weka ukaguzi unaoweza kurudiwa kiotomatiki katika CI.

## Endesha seti ya majaribio ya nje ya mtandao

Kutoka `solution`, baada ya kusakinisha `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Faili ya jaribio | Ushahidi | Haithibitishi |
| --- | --- | --- |
| `test_protocol.py` | Mteja rasmi halisi/uelekezaji wa seva, zana zote, mpangilio thabiti wa orodha, MRTR, uthibitishaji, maduka yaliyokataliwa, hitilafu za utegemezi | Utekelezaji wa sera ya hifadhidata |
| `test_stdio.py` | Usafirishaji halisi wa JSON-RPC kupitia subprocess, ugunduzi, `resultType`, hitilafu ya toleo, hitilafu ya rasilimali inayokosekana, MRTR, uwekaji kumbukumbu wa stderr bila arifa za kumbukumbu za itifaki | Uidhinishaji wa HTTP au uingiliano na seva pangishi |
| `test_database.py` | Mipangilio ya ndani ya muamala, uunganishaji wa vigezo, urejeshaji wa muamala/mkataba wa toleo | utekelezaji wa RLS na PostgreSQL |
| `test_embeddings.py` | Mteja halisi wa HTTP mwenye usafirishaji uliodungwa, utumiaji/wa mwili/mkataba wa hadhira, hitilafu za mtoa huduma | Ombi halisi kwa Foundry |
| `test_documents.py` | Kauli lengwa za sasa, Python/sintaksia ya SQL, maumbo ya JSON, dondoo za msimbo chanzo, viungo vya ndani | Wingu/tabia ya wakati wa utekelezaji wa usanidi |
| `test_live_database.py` | RLS ya jukumu lenye ruhusa chache na utumiaji upya wa pool halisi ikiwa imesanidiwa | HA ya wingu au ukubwa wa uzalishaji |

Vibadala vya majaribio hutekeleza violesura vya hazina ya nje/na vya mtoa huduma. Programu
haina hali ya kuiga wala alama ya kuruka ukaguzi. Kiunzi cha mawasiliano hutumia
mzizi wa muundo wa programu wa majaribio pekee wenye usajili uleule wa zana na SDK halisi.

## Kagua tabia ya mawasiliano ya raundi nyingi

Jaribio la MRTR linalofanywa kwa mkono hukagua matokeo ya kati `InputRequiredResult`, huthibitisha
umbo la skima la mbinu hiyo/na kujaribu tena kwa kutumia `ElicitResult`. Pia hujaribu jibu la duka lisiloidhinishwa na matokeo ya kukataa
na kughairi. Jaribio la JSON-RPC/huchunguza mtiririko huohuo kupitia bomba halisi la stdio.
Mteja wa jaribio hutumia hali ya sasa na hutuma waziwazi

huthibitisha na kupokea jibu, na hukagua toleo la itifaki lililochaguliwa. `server/discover`,
Jaribio la urejeshaji huendesha sehemu ya kuingilia ya mteja wa mfano kupitia uelekezaji halisi wa SDK
na huhitaji ombi la ugunduzi licha ya akiba ya ugunduzi ya kubuni ya hali isiyobadilika.
Halifanyi uanzishaji wa kipindi cha zamani wala kukisia usaidizi wa itifaki kutokana na
toleo la kifurushi pekee.
ni matokeo ya kati, si ripoti iliyokamilika kwa mafanikio.
`input_required` Thibitisha PostgreSQL halisi kando

## Tayarisha na upandikize data katika hifadhidata maalum kama ilivyoelezwa katika

maabara 04
[. Weka](../04-Database/README.md)kwa `TEST_DATABASE_URL` kuingia kwa wakati wa utekelezaji kwa jukumu lenye ruhusa chache, kisha endesha:
Jaribio halitengenezi wala kufuta hifadhidata. Halikubali akaunti ya mtumiaji mkuu au

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

vitambulisho kama ushahidi halali. Hutumia pool yenye muunganisho mmoja ili
`BYPASSRLS` kujaribu utumiaji upya wa muktadha, kuthibitisha jumla zinazojulikana za Seattle
na Redmond, kukagua kukataliwa bila muktadha, kulazimisha urejeshaji wa muamala, na kujaribu uandishi uliopigwa marufuku./Bila DSN hiyo, pytest huruka ukaguzi wa moja kwa moja. Sehemu iliyobaki ya seti ya majaribio
haithibitishi kuwa PostgreSQL imetekeleza RLS. Tumia hifadhidata ya majaribio iliyopandikizwa data ambayo inaweza kutupwa, si

vitambulisho vya uzalishaji.
Tatua hitilafu kwa kufuata mipaka
Anza na

## kwa tabia ya biashara, kisha

kwa `test_protocol.py` usanifishaji `test_stdio.py` wa fremu. Kwa hitilafu za moja kwa moja, angalia muunganisho wa hifadhidata ukitumia
kuingia kwa jukumu lenye ruhusa chache kabla ya kuzindua seva pangishi ya MCP. Thibitisha usanidi wa mtoa huduma/kando kwa kutumia zana zilizoidhinishwa na kumbukumbu zilizosafishwa.
Tumia vituo vya kuvunja utekelezaji katika
, muamala wa hazina, na adapta ya mtoa huduma. Weka kumbukumbu ya jina la zana, matokeo na muda, si thamani za ingizo au tokeni za ufikiaji.

Weka stderr ionekane kwa mwendeshaji; usiongeze kamwe `operation`miito ya uchunguzi kwenye
stdout ya seva ya stdio.
Seva huandika kumbukumbu kupitia moduli ya `print` Python kwenda stderr. Uwekaji kumbukumbu wa itifaki ya MCP
umepitwa na wakati katika 2026-07-28, kwa hiyo mfano huu hauiti kisaidizi cha SDK cha arifa za kumbukumbu. Jaribio la mawasiliano hukagua kuwa ombi linalotoa

ufunguo wa `logging` metadata bado halipati
, kwamba mstari wa kumbukumbu ya mwendeshaji unaonekana kwenye stderr, na
kwamba stdout inabaki kuwa JSON-RPC pekee. Haliiti mbinu iliyoondolewa ya kiwango endelevu cha kumbukumbu. Endesha seti ya majaribio huku maonyo yakichukuliwa kama hitilafu ili kuthibitisha kuwa programu haitumii
kisaidizi cha SDK kilichopitwa na wakati: `io.modelcontextprotocol/logLevel` Buni majaribio ya maana ya mzigo
`notifications/message`Ucheleweshaji ni muda ambao ombi huchukua. Ucheleweshaji wa p95 ni thamani ambayo iko juu au sawa na ucheleweshaji wa 95% ya maombi yaliyozingatiwa. Kazi ya ujumuishaji endelevu
CI
huendesha ukaguzi kiotomatiki kila kunapokuwa na mabadiliko.
Tumia data ya kubuni na utambulisho tofauti kwa majaribio ya mzigo. Ongeza ulinganifu kwa hatua,

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## ukidumisha mkusanyiko wa maswali wenye umuhimu usiobadilika. Pima p50

na p95
na p99 ya ucheleweshaji, kiwango cha muda kuisha (cha maombi, muda wa kusubiri pool, CPU ya hifadhidata)
na I

O, udhibiti wa kasi wa mtoa huduma, na
usahihi kati ya maduka. Jumuisha kughairi, makosa ya 429/na 5xx ya mtoa huduma, akiba tupu, na swali moja la polepole/wakati duka jingine lina shughuli./Eleza ukubwa wa seti ya data, mipaka ya pool, usanidi wa faharasa, maunzi
na kiwango cha huduma,/mchanganyiko wa maombi, na muda ulioonekana. Mzunguko wa haraka wa zana ya kuiga ni/kipimo kifupi cha uelekezaji, si matokeo ya upitishaji wa uzalishaji au utengaji wa wapangaji.
Mkataba wa CI/CI inapaswa kutumia CPython 3.13.17, kusakinisha
, na kuendesha

kutoka/. Fanya kazi ishindwe ikiwa msimbo wa kutoka si sifuri.
Ukaguzi wa kawaida hauhitaji vitambulisho vya huduma za moja kwa moja. Weka vitambulisho vya ujumuishaji
vikiwa na ruhusa finyu katika kazi iliyolindwa ya hiari; usivifichue kwa msimbo usioaminika.

## Miundo ya kontena, uenezaji kwenye wingu na mwingiliano wa kiolesura cha mtumiaji ni ukaguzi tofauti

badala ya dhana zinazotokana na jaribio la kitengo kufaulu. `solution/requirements-test.txt`Fanya majaribio ya
`python -m pytest -q` Ingiza duka lisilo sahihi katika ombi la majaribio pekee na jibu batili la mtoa huduma `solution`katika usafirishaji wa kuiga. Thibitisha kuwa kila moja inashindwa kwenye mpaka unaotarajiwa.
Kisha ondoa mabadiliko hayo na uendeshe tena. Andika ushahidi ambao ungehitajika
ili kukagua kila utegemezi wa nje katika mazingira halisi.

Kagua uelewa wako: kufaulu kwa
kunathibitisha mkataba wa muamala ulioigwa, si utekelezaji halisi wa RLS. Jaribio la hifadhidata ya moja kwa moja lililosanidiwa

## linahitajika ili kukagua sera yenyewe.

Mambo uliyojifunza
Majaribio huthibitisha sifa katika mipaka tu ambayo yanatekeleza.
Iliyotangulia: utafutaji wa kisemantiki
Inayofuata: ujumuishaji wa VS Code.

Kagua uelewa wako: kufaulu kwa `test_database.py` kunathibitisha mkataba wa muamala ulioigwa, si utekelezaji halisi wa RLS. Jaribio la hifadhidata ya moja kwa moja lililosanidiwa
linahitajika ili kukagua sera yenyewe.
Mambo uliyojifunza

## Majaribio huthibitisha sifa katika mipaka tu ambayo yanatekeleza.

Iliyotangulia: utafutaji wa kisemantiki
[Inayofuata: ujumuishaji wa VS Code](../07-Semantic-Search/README.md) |
[.](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->