# Kutumia seva za MCP katika programu ya GitHub Copilot

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Iliyotangulia:** [Muhtasari wa Moduli ya 12](../README.md)

**Kiwango:** Wa kati. **Muda:** Dakika 45–90, bila kujumuisha usakinishaji,
upakuaji wa vitegemezi, na utoaji wa rasilimali za wingu.

Unganisha seva ya nyaraka na kikokotoo cha ndani kwenye
[programu ya GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Programu hiyo ndiyo **mwenyeji**: mteja wake wa MCP huunganisha kwa kila seva na kufanya zana zilizochaguliwa
zipatikane kwa wakala. **Zana** ni operesheni ambayo seva hutoa, kama vile
kuongeza nambari mbili. Kidokezo pekee hakithibitishi kuwa zana ilitekelezwa; kagua
mwito wa zana na matokeo yake.

Mazoezi hutumia njia mbili za kuwasiliana, zinazoitwa **mbinu za mawasiliano**. HTTP huunganisha
kwenye sehemu ya mwisho ya mtandao, au URL. Kwa kutumia **stdio**, programu huanzisha seva ya ndani
kama mchakato na hubadilishana ujumbe kupitia ingizo na towe lake sanifu.

## Malengo ya kujifunza

- Tafuta na udhibiti seva za MCP kwenye programu.
- Unganisha seva ya nyaraka iliyopangishwa na uangalie matokeo ya zana zake.
- Sajili seva ya ndani ya stdio yenye kitekelezi na hoja.
- Tofautisha mipangilio ya usafirishaji, uthibitishaji na uoanifu wa itifaki.

## Kabla hujaanza

Unahitaji [programu ya GitHub Copilot](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
akaunti iliyoingia ambayo inaruhusiwa kuitumia, na ruhusa ya kuongeza seva za MCP.
Zoezi la Microsoft Learn linahitaji ufikiaji wa intaneti. Zoezi la kikokotoo
linahitaji kipindi cha ndani, nakala iliyounganishwa ya hazina hii, na CPython 3.13.17.
Rasilimali za wingu na funguo za API hazihitajiki.

Kwa zoezi la ndani, unda mazingira pepe na usakinishe
[vitegemezi vya sampuli ya kikokotoo](../../03-GettingStarted/samples/python/README.md).
Huenda programu isirithi mazingira yaliyoamilishwa kwenye terminal yako au saraka ya kufanya kazi, kwa hiyo rekodi njia kamili za kitekelezi chake cha Python na za
saraka ya kufanya kazi
`mcp_calculator_server.py`.

Hatua zinafuata [maelekezo ya kubinafsisha programu](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Picha za skrini zinaonyesha mpangilio wa zamani. Kiolesura cha sasa cha programu na muunganisho wake
kwa seva hizi havijajaribiwa hapa, kwa hivyo lebo na maelekezo yanayoonekana yanaweza kutofautiana.
Ikiwa sera ya shirika inakuzuia, muulize msimamizi wako.

## Hatua ya 1: Tafuta vidhibiti vya MCP

1. Katika upau wa kando wa programu, chagua **Geuza kukufaa**, kisha **MCP**.
2. Vinjari seva zinazopatikana au uchague chaguo la kuongeza seva maalum.
3. Ili kudhibiti seva ambayo tayari imesakinishwa, fungua **Zilizosakinishwa**.

Seva za MCP zilizosanidiwa kwenye hazina na kupitia CLI pia zinapatikana kwa programu,
kulingana na maagizo rasmi. Angalia wigo wa usanidi kabla ya
kuubadilisha: usakinishaji wa kibinafsi na seva iliyofafanuliwa kwenye hazina si
mpangilio mmoja. Usinakili mipangilio ya VS Code kwenye programu au kudhani kwamba kila kiteja
hutumia taratibu ileile ya usanidi.

Kagua mchapishaji wa seva, chanzo, ufikiaji unaoombwa na amri ya kuizindua
kabla ya kuisakinisha. Seva ya ndani huendesha msimbo kwenye mashine inayoizindua.
Washa tu zana zinazohitajika kwa zoezi hilo na kagua ruhusa za zana kabla ya
kuruhusu utekelezaji. Usidhani kwamba kuongeza seva kunatoa ufikiaji usio na vizuizi
au kwamba kila toleo la programu linahitaji kuwashwa upya; kagua hali yake na maagizo yoyote ya
kupakia upya.

## Hatua ya 2: Unganisha Microsoft Learn

Hii [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
hutafuta nyaraka rasmi na kupata makala na sampuli za msimbo. Ncha yake ya ufikiaji
iliyochapishwa hutumia Streamable HTTP na haihitaji uthibitishaji.
Streamable HTTP inaweza kurejesha jibu kama mtiririko wa matukio. Matukio yanayotumwa na seva
(SSE) ndiyo umbizo linalotumiwa kwa mtiririko kama huo; usafirishaji wa zamani wa SSE ni
chaguo tofauti.

1. Katika **Binafsisha** > **MCP**, tafuta Microsoft Learn. Ikiwa imeorodheshwa, iteue
   na ukague vidokezo vya usakinishaji. Ikiwa haijaorodheshwa, ongeza seva maalum
   kwa kutumia thamani hizi:

   | Mpangilio | Thamani |
   | --- | --- |
   | Jina | `Microsoft Learn` |
   | Itifaki ya usafirishaji | HTTP (Streamable HTTP), si usafirishaji wa zamani wa SSE |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Uthibitishaji | Hakuna; usiongeze taarifa za kuingia |

2. Thibitisha sehemu ya mwisho na ukamilishe usakinishaji. Katika **Zilizosakinishwa**, kagua
   hali ya muunganisho na hitilafu zozote zilizoripotiwa.
3. Katika mazungumzo ambapo seva inapatikana, tuma:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Kagua mwito wa zana, hoja zake na nyaraka zilizorejeshwa
   viungo. Jibu kutoka kwa modeli bila matokeo ya zana si ushahidi kwamba
   muunganisho huu ulifanya kazi. Ikiwa zana haipatikani, kagua hali ya seva,
   vizuizi vya sera na hitilafu badala ya kuchukulia jibu kuwa mafanikio.

Endpoint imerejesha matokeo kwa kutumia toleo la zamani `2025-03-26` la marekebisho.
Uwezo wake wa kutumia `2026-07-28` haujathibitishwa; utafutaji uliofaulu
hauthibitishi ni toleo gani ambalo programu yako ilitumia.

Kufungua endpoint kwenye kivinjari si jaribio la MCP. Nyaraka za Learn
zinaeleza kwamba kufikia kupitia kivinjari kunaweza kurudisha HTTP 405. Muunganisho ulioshindwa pia si
sababu ya kuzima uthibitishaji wa TLS au kuongeza sifa za kuingia kwenye endpoint hii ya umma.

## Hatua ya 3: Unganisha seva yako mwenyewe ya stdio

Tumia [kikokotoo cha Python](../../03-GettingStarted/samples/python/README.md).
Kinatoa `add`, `subtract`, `multiply`, na `divide`, na hakihitaji ufunguo wa API
au hifadhidata.

1. Katika terminal, nenda kwenye `03-GettingStarted/samples/python` katika nakala yako,
   washa mazingira pepe yaliyoelezwa kwenye README ya mfano, kisha endesha:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Amri zilezile hufanya kazi kwenye macOS na Linux baada ya kuwasha mazingira.
   Tarajia `1 passed`. Jaribio huwasha kikokotoo kwa kutumia `-u` ambalo ni chaguo
   la matokeo yasiyohifadhiwa kwenye bafa. Hukagua kikokotoo kupitia stdio, si muunganisho wake
   na programu. Tatua matatizo yoyote ya vitegemezi au majaribio kabla ya kuendelea.
2. Katika **Customize** > **MCP**, ongeza seva maalum kwa mipangilio ifuatayo.
   Majina halisi ya sehemu hutegemea toleo la programu; picha ya skrini ya zamani iliyo hapa chini
   hutaja usafirishaji wa stdio kama **Ya ndani**.

   | Mpangilio | Thamani |
   | --- | --- |
   | Jina | `Calculator` |
   | Usafirishaji | stdio (Ya ndani), si HTTP wala SSE ya zamani |
   | Amri | Njia kamili ya faili ya Python inayotekelezeka kwenye mazingira pepe yako |
   | Hoja | `-u`, kisha njia kamili ya `mcp_calculator_server.py`, kama hoja mbili |
   | Vigeu vya mazingira | Hakuna vinavyohitajika na mfano huu |

   Kwa mfano, kwenye Windows amri inaweza kuwa
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   na hoja ya hati inaweza kuwa
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Badilisha zote mbili ziwe njia zako halisi. Ikiwa njia ina nafasi, hakikisha
   faili inayotekelezeka imetenganishwa na hoja zake. Weka `-u` kabla ya njia ya hati,
   na uhifadhi njia ya hati kama hoja moja kwa kufuata
   kanuni za kuingiza hoja za fomu. Hii husanidi mchakato wa seva wa programu kando na jaribio.

   ![Picha ya skrini ya fomu ya zamani ya seva maalum inayoonyesha usafirishaji wa ndani, amri, hoja na vigeu vya mazingira.](../../../../translated_images/sw/config-stdio.7f605ca4d41a23a1.webp)

   Vishikilia nafasi vya seva ya mfumo wa faili vilivyo kwenye picha ya skrini si thamani za zoezi hili la
   kikokotoo. Programu mwenyeji huwasha mchakato wa stdio; usiwashie kisikilizaji tofauti cha HTTP wala kuweka URL. Nje ya Windows, chagua faili ya Python inayotekelezeka ya mazingira pepe yako
   kwa mfumo huo wa uendeshaji.
   Hifadhi usanidi na ukague hali ya seva pamoja na zana zinazofichuliwa.

3. Hifadhi usanidi na ukague hali ya seva pamoja na zana zinazofichuliwa.
4. Katika mazungumzo ambamo seva inapatikana, tuma:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Thibitisha kwamba ombi la `add` liliendeshwa kwa hoja hizo na
   lilirudisha `8`. Kwa hiari, rudia kwa kutumia `divide`, ukitumia `a=10` na `b=0`, ili
   ukague hitilafu ya zana badala ya kuitafsiri kama matokeo halali.

Kwa stdio, stdout hubeba ujumbe wa MCP. Taarifa za uchunguzi wa seva zinapaswa kwenda stderr
badala yake. Mchakato unaosubiri ingizo la MCP kwenye terminal hauthibitishi kushindwa au
kufanikiwa; tumia mteja wa MCP kuangalia ugunduzi, uorodheshaji na kuitisha.

Muunganisho wa programu na kikokotoo, pamoja na uonyeshaji wa hitilafu zake, havijafanyiwa
majaribio hapa. Jaribio la pekee halithibitishi ni toleo gani ambalo programu yako iliyosakinishwa itatumia.
?

## Hatua ya 4: Sanidi uthibitishaji na vigezo vya mazingira

Kwa seva ya HTTP inayohitaji uthibitishaji, fuata maelekezo ya mtoa huduma
wake. Pendelea mtiririko wa kuingia kwa OAuth unaoungwa mkono na seva pangishi wakati mtoa huduma
anahitaji OAuth, itifaki ya kutoa ufikiaji wenye mipaka kwa huduma. Kitambulisho cha
mteja cha OAuth hutambulisha mteja; si tokeni ya ufikiaji,
na kuiingiza peke yake hakukamilishi uidhinishaji.

Ikiwa mtoa huduma anahitaji wazi kichwa cha API-key, kiweke tu katika
usanidi wa seva uliokusudiwa na uthibitishe jinsi seva pangishi inavyokihifadhi. Usibandike
tokeni kwenye vidokezo, picha za skrini, msimbo chanzo, au usanidi unaoshirikiwa. Tumia
HTTPS kwa vituo vya mbali; hakikisha msikilizaji wowote wa HTTP wa usanidi umefungwa kwenye
loopback kwenye mashine inayoendesha mteja.

![Picha ya skrini ya fomu ya zamani ya seva ya HTTP inayoonyesha URL, vichwa, na sehemu ya hiari ya kitambulisho cha mteja wa OAuth.](../../../../translated_images/sw/config-http.b30537274d2c549a.webp)

Fomu hii ya zamani inaonyesha sehemu mahususi za usafirishaji, si usaidizi uliothibitishwa
kwa mtiririko wa OAuth wa kila mtoa huduma. Uhifadhi wa vitambulisho, usajili wa OAuth,
kuhuisha tokeni, na miunganisho iliyothibitishwa haijajaribiwa hapa.

Kwa stdio, toa vigeu vya mazingira vinavyohitajika kwa mchakato wa mtoto badala ya
kuweka siri katika hoja za amri zake. Usidhani kwamba vigeu holela kutoka kwenye ganda shirikishi hurithishwa.
Kikokotoo hakihitaji siri.
Kagua ruhusa za seva hata pale ambapo hakuna taarifa za uthibitishaji zinazohitajika.

## Angalia uoanifu wa itifaki kando

Hivi [vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
ndio msingi, wala si dai la jumla kuhusu kila seva pangishi na huduma ya nje.

- [Uwekaji matoleo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  kila ombi la kisasa hubeba metadata za itifaki; hakuna `initialize`
  mabadilishano ya kuanzisha muunganisho. Seva hutekeleza `server/discover`, ambayo wateja wanaweza kuitumia ili
  kujifunza matoleo yanayotumika na uwezo unaoungwa mkono.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  maombi hutumia POST, vichwa vya toleo na mbinu, pamoja na metadata ya ombi inayolingana.
  `tools/call` pia inahitaji `Mcp-Name`. Vipindi vya itifaki na mtiririko wa zamani wa GET SSE
  huondolewa. Jibu la ombi bado linaweza kuwa mtiririko wa SSE.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  mchakato wa ndani wa mtoto huwasiliana kupitia stdin na stdout. Kuchagua stdio
  hakuchagui itifaki ya kisasa peke yake.

Ya zamani **SSE** chaguo la usafirishaji si sawa na jibu la SSE kwa
ombi la Streamable HTTP. Litumie tu unapounganisha kimakusudi huduma ya zamani
na mteja anayooana. Rekodi muunganisho wowote wa zamani kuwa wa zamani,
si kama ushahidi wa uoanifu wa kisasa.

Jaribio la kikokotoo linalojitegemea hukagua ugunduzi na miito ya kisasa; halithibitishi
toleo ambalo programu imechagua. Kwa muunganisho wako mwenyewe, rekodi muundo wa
mwenyeji, toleo la seva, usafirishaji, toleo la itifaki lililoonekana, hoja za zana,
na matokeo au hitilafu. Matoleo ya SDK na kiashirio cha muunganisho kilicho kijani si
ushahidi wa mawasiliano ya waya.

## Utatuzi wa matatizo

| Dalili | Cha kuangalia |
| --- | --- |
| Microsoft Learn haijaorodheshwa | Iongeze kama seva maalum ya HTTP ukitumia URL iliyo hapo juu; angalia sera ya shirika lako na ufikiaji wa mtandao. |
| Kikokotoo hakianzi | Angalia njia kamili za Python na hati, usafirishaji uliochaguliwa wa stdio, na ikiwa vitegemezi vimesakinishwa katika mazingira hayo ya Python. Tekeleza tena amri ya pytest. |
| Jaribio la kikokotoo linaisha muda wake kwenye `server/discover` | Angalia matoleo yako ya Python na SDK kisha urudie jaribio. Jaribio huanzisha seva kwa kutumia `-u`; likishindwa tena, rekodi hitilafu badala ya kudhani kuwa muunganisho unafanya kazi. |
| Muunganisho wa kikokotoo wa programu unaisha muda wake | Hakikisha kwamba `-u` inakuja kabla ya njia ya hati katika hoja za seva za programu. Muunganisho ukiendelea kushindwa, kagua hali ya seva na hitilafu. |
| Zana haipatikani kwenye gumzo | Angalia hali ya seva na zana zilizowezeshwa katika **Zilizosakinishwa**, kisha kagua kidokezo chochote cha ruhusa au hitilafu. Thibitisha kuwa gumzo linatumia mazingira ambamo seva inapatikana. |
| Jibu halina mwito wa zana | Omba waziwazi zana iliyotajwa na ukague mwito wake. Usichukulie jibu lisilotumia zana kuwa muunganisho uliofanikiwa. |
| Kugawanya kwa sifuri kunarudisha hitilafu | Hili linatarajiwa: sampuli inakataa kigawanyo cha sifuri. Jaribu kigawanyo kisicho sifuri ili upate matokeo yaliyofaulu. |

Usizime uthibitishaji wa TLS au kushiriki vitambulisho vya kuingia ili kukwepa hitilafu.

## Muhtasari

Umejifunza jinsi ya kusanidi seva ya HTTP inayopangishwa na seva ya ndani ya stdio,
kisha kutofautisha mwito halisi wa zana na jibu ambalo halijathibitishwa. Hakikisha
uthibitishaji, ruhusa za zana, na uoanifu wa itifaki ni ukaguzi tofauti
unapounganisha huduma zako mwenyewe.

Kama ukaguzi wa mwisho, eleza kwa nini matokeo yenye mafanikio `add` hayathibitishi kuwa programu
ilitumia `2026-07-28`: muunganisho wa zamani unaooana ungeweza kutoa matokeo hayo hayo.
Ukimaliza, zima au uondoe seva ya kikokotoo katika **Geuza kukufaa** >
**Zilizosakinishwa** ikiwa huhitaji tena.

Rudi kwenye [muhtasari wa moduli](../README.md#finish-the-journey) ili kuchagua
mradi unaofuata au ushiriki ulichojifunza.

## Rasilimali za ziada

- [Geuza kukufaa programu ya GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Marejeleo ya usanidi wa hazina ya programu](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Hutumia `.github/github-app.yml` kwa mipangilio ya hazina ya programu; usidhani kuwa ni
  skima ya usanidi wa seva ya MCP.
- [Seva ya MCP ya Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp)
- [Vituo vya mawasiliano vya jumuiya ya MCP](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->