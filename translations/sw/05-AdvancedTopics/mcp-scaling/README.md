# Kuongeza ukubwa wa programu ya MCP isiyohifadhi hali

Somo hili linahusu [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Mifano inayoweza kuendeshwa hutumia Python **3.13.17**, `mcp` **2.3.0**, na
[vitegemezi vilivyobainishwa vya moduli](../../../../05-AdvancedTopics/requirements.txt).

**Hatua ya 5 · Juu · Makadirio ya dakika 60–120**, bila kujumuisha usanidi, upakuaji,
na ugawaji wa rasilimali za wingu. Kamilisha [Moduli ya 09](../../09-CaseStudy/README.md)
na uandae [mazingira ya majaribio ya ndani](../README.md#run-and-validate).
Kuongeza ukubwa huongeza uwezo kwa kuongeza rasilimali au nakala za huduma (nakala).
Kwa mfano, muda wa kusubiri wa p95 ni muda wa majibu ambao 95% ya
maombi yaliyopimwa yalimalizika ndani yake au kabla yake.
Muda wa kuishi (TTL) ni muda ambao matokeo yaliyohifadhiwa kwenye akiba yanaweza kutumika tena.
Operesheni isiyoathiriwa na kurudiwa inaweza kurudiwa bila kusababisha athari ya ziada.
Matukio yanayotumwa na seva (SSE) hubeba matukio ya seva kupitia HTTP. JSON-RPC ndiyo
umbizo la ujumbe linalotumika kwa maombi na majibu.

## Malengo ya kujifunza

- Ongeza idadi ya nakala bila kutegemea hali ya muunganisho wa MCP.
- Weka mipaka ya CPU, I/O, concurrency, na gharama za mtoa huduma.
- Tumia vidokezo vya akiba bila kuvuka mipaka ya uidhinishaji.
- Buni ushughulikiaji wa hitilafu na upime upitishaji na muda wa kusubiri katika ncha za usambazaji.

## Anza na itifaki halisi

Tumia [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Inatoa zana ya hesabu, hutumia Streamable HTTP, na
hufungamana na loopback pekee, huku ikikagua Host na Origin.
Hii ni fixture ya data ya umma ya ndani, si utumizi uliothibitishwa kwa uhalisi.

Kutoka kwa `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

Seva husikiliza kwenye `http://127.0.0.1:8000` na huendelea kufanya kazi hadi
ubonyeze Ctrl+C. Mchakato unaoendelea pekee hauthibitishi kuwa mfumo unaweza kupanuliwa. Ikiwa
lango tayari linatumika, simamisha huduma nyingine ya ndani au chagua lango lisilotumika kwenye
nakala ya mfano kabla ya kujaribu tena.

Hii ni **fixture ya ndani**, ya data ya umma, si utumizi uliothibitishwa kwa uhalisi.
Kwa kazi zinazolindwa, anza na
[sampuli ya OAuth](../mcp-oauth2-demo/README.md) na
[mahitaji ya usalama](../mcp-security/README.md) kabla ya kufichua huduma.

## Upanuzi wa mlalo na wima

Kila ombi la sasa hubeba toleo la itifaki na uwezo wa mteja;
hakuna mazungumzo ya kuanzisha muunganisho wala `Mcp-Session-Id`. Nakala
zisizohifadhi hali zinaweza kuhudumia maombi huru. Ugunduzi hausababishi
kuundwa kwa kipindi kinachobaki kwenye seva moja, na orodha za katalogi hazibadiliki kulingana na muunganisho.

Hifadhi hali ya programu katika huduma ya pamoja iliyoidhinishwa, ukirejelea kwa
vitambulishi vilivyoundwa wazi na seva. Fixture ya
[muktadha](../../../../05-AdvancedTopics/samples/advanced_server.py) inahifadhi kimakusudi
vitambulishi vyake vya muda mfupi katika mchakato mmoja: huonyesha umiliki na muda wa kuisha,
**si** hifadhi iliyosambazwa. Kuihamisha nyuma ya kisawazisha mizigo bila
kubadilisha hifadhi hiyo kungefanya vitambulishi visipatikane kwenye nakala nyingine.

Kwa upanuzi wa wima, tumia tena miunganisho ya mtoa huduma, fanya I/O iweze kughairiwa,
epuka kuzuia kitanzi cha matukio, na uweke kikomo kwa kazi ya kila mwito. Seva ya utafutaji
hutumia tena mteja mmoja wa HTTP; `stream_observations` inakubali rekodi 1–10 pekee.
Tumia kundi lenye kikomo la wafanyakazi kwa kazi nzito za CPU badala ya kuunda
majukumu yasiyo na kikomo.

## Kuhifadhi kwenye akiba

Ugunduzi, orodha na usomaji wa rasilimali hujumuisha `ttlMs` na `cacheScope`.
Heshimu TTL ya sifuri na tofauti kati ya data ya akiba ya umma na ya faragha.
Vifunguo vya akiba vya maudhui yaliyolindwa lazima vijumuishe muktadha wa uidhinishaji na
vigezo vinavyohusika; URI ya pamoja pekee haitoshi.

Rejesha zana kwa mpangilio thabiti na ubatilishe data ya akiba kwa makusudi.
Usihifadhi kamwe muda wa kusubiri wa mfumo wa juu au hitilafu ya uidhinishaji kama matokeo tupu
yanayoonekana kufanikiwa. Heshimu muda wa uhalisi na masharti ya leseni ya mtoa huduma.

## Uaminifu na uangalizi

Weka makataa ya mwisho hadi mwisho na muda wa kusubiri kwa kila mtoa huduma. Weka mipaka ya majaribio tena, ongeza mabadiliko ya nasibu
panapofaa, na hitaji programu ihakikishe kutorudiwa kwa athari kwa vitendo vya pembeni vinavyojaribiwa tena.
Jibu lililokatika halithibitishi kuwa operesheni haikutekelezwa.
Vitambulisho vya matukio ya SSE na `Last-Event-ID` uwasilishaji tena si sehemu ya usafirishaji wa sasa;
tuma ombi linalofaa tena kwa kutumia kitambulisho kipya cha JSON-RPC.

Pima kiwango cha maombi, kiwango cha hitilafu, kina cha foleni, matumizi ya rasilimali, na muda wa kusubiri wa p50/p95/p99
wa kusubiri. Usijumuishe tokeni na data ya zana ya faragha katika data za ufuatiliaji. Tofautisha
hitilafu za kuruhusu maombi, hitilafu za watoa huduma na hitilafu za itifaki.

## Fanya majaribio na kusanya ushahidi

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Haya ni ukaguzi wa utendaji, si kipimo cha uwezo. Buni jaribio la mzigo
lenye mzigo usiobadilika, kikomo cha ulinganifu, muda lengwa wa kusubiri na bajeti ya hitilafu.
Lifanye kwenye nakala mbili zilizolindwa na hifadhi ya pamoja ya muktadha. Ukaguzi wa ndani
hauthibitishi mzigo uliosambazwa, upanuzi wa kiotomatiki au uwezo wa kuendelea kufanya kazi wingu likipata hitilafu; hayo
yanahitaji utumizi uliotengewa rasilimali na vipimo.

## Kagua na ufupishe

Je, nakala mbili zinaweza kushiriki kwa usalama vitambulishi vya muktadha vya fixture hii kama ilivyo? Hapana.
Vitambulishi viko katika mchakato mmoja. Utumizi wenye nakala nyingi unahitaji
hifadhi ya pamoja iliyoidhinishwa, ukaguzi kila inapotumika, na uwezo uliopimwa badala ya
kudhani kwamba majaribio ya utendaji yanathibitisha lengo la upitishaji.

## Kinachofuata

**Iliyotangulia:** [ita modeli moja kwa moja](../mcp-sampling/README.md) ·
**Inayofuata:** [usalama](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->