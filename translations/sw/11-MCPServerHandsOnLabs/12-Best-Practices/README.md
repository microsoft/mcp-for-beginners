# Mbinu bora na uboreshaji

Somo hili linalenga [Vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia CPython **3.13.17**, **mcp 2.3.0**, na Inspector ya hiari **2.18.0**.
Kamilisha [suluhisho la pamoja](../solution/README.md) kabla ya mradi wa mwisho.
Tenga dakika 45–90, bila kujumuisha usanidi na ugawaji wa rasilimali. Pitia maabara zilizotangulia
kwanza. Kazi za moja kwa moja za urejeshaji wa taarifa, hifadhidata, ufungashaji na wingu zinahitaji
vitegemezi vya hiari husika.

## Malengo ya kujifunza

- Tumia uboreshaji wa utendaji uliopimwa.
- Imarisha mipaka ya programu, utambulisho, mtandao na hifadhidata.
- Buni mifumo ya uwekaji inayoweza kupanuka.
- Weka taratibu za ufuatiliaji, matengenezo na urejeshaji.
- Dhibiti gharama bila kuficha hitilafu.
- Changia maboresho yanayoweza kuzalishwa upya katika jumuiya ya MCP.

## Boresha kutokana na ushahidi

Dumisha mipaka ya named-query na tenant wakati wa kurekebisha utendaji. Anza na
mipango ya query, muda wa kusubiri wa pool, na ucheleweshaji wa provider kwenye seti ya data inayojulikana. Hifadhi
matokeo sahihi kabisa na utengaji wa tenant unapolinganisha mabadiliko ya index, cache, au ranking.

Usizime uchanganuzi wa mfuatano kwa jumla, usiweke mipangilio ya seva yenye ruhusa za juu kwenye
miunganisho ya kawaida ya bwawa, wala usiongeze vikomo vya bwawa kwa kutegemea idadi ya CPU pekee. Zingatia
kila nakala, mchakato wa uingizaji data, kazi ya matengenezo na kikomo cha matumizi cha mfumo tegemezi.
Muda wa kuisha na kughairi lazima virejeshe mabadiliko na kuachilia miunganisho.

Kuweka matokeo kwenye akiba huongeza mpaka mpya wa data. Panga matokeo kwa ufunguo unaojumuisha mpangaji na utambulisho unaohusika na uidhinishaji
utambulisho/toleo la sera, vigezo vya query, na modeli/toleo la mkusanyiko wa data inapofaa.
Weka kikomo kwa ukubwa na muda wa akiba. Kughairi ruhusa na masasisho ya data yanahitaji kufuta akiba.
Programu ya kufundishia huepuka kimakusudi akiba ya matokeo ya/embedding ya kiwango cha mchakato,
ili hakuna akiba fiche inayoweza kuvuja matokeo ya hifadhi moja kwenda nyingine.

## Dumisha muundo wa usalama kama ulivyo

Kagua [maabara ya usalama](../02-Security/README.md) kabla ya kufichua mtandao wowote
endpoint. Orodha ya ukaguzi wa uzalishaji inajumuisha metadata ya sasa ya OAuth/PKCE/rasilimali
viashiria, uthibitishaji sahihi wa jibu la issuer, ukaguzi wa audience, hakuna tokeni
upitishaji, Host/Origin/ulinzi wa DNS, haki za kiwango cha chini, SQL yenye vigezo,
funguo salama kwa tenant, na majaribio halisi hasi ya RLS.

Hakuna modeli/au hoja ya zana inayotoa ufikiaji wa hifadhi. Kishikio cha kuendeleza lazima kiwe
wazi, kifungwe kwa mwitaji, kiwekwe katika wigo maalum, kiwe na muda wa kuisha, na kiweze kubatilishwa, huku idhini
ikikaguliwa upya katika kila matumizi. Usigeuze kamwe requestState, ugunduzi, mpangilio wa hifadhidata,
au muunganisho endelevu kuwa kitambulisho cha uthibitishaji.

Weka tofauti utambulisho wa runtime, ingestion, migration, backup na deployment.
Badilisha vitambulisho kwa kufuata mtiririko wa kazi ulioidhinishwa wa opereta na uhakikishe kwamba vya zamani
vitambulisho/havifanyi kazi tena. Usibadilishe vitambulisho halisi wala kudhoofisha mipangilio ya usalama
kama sehemu ya amri ya kawaida ya majaribio ya mafunzo.

## Panga shughuli za kuaminika

Peleka artefakti zisizobadilika pamoja na marekebisho ya chanzo chake, utatuzi wa vitegemezi,
ushahidi wa majaribio yaliyotekelezwa na mapungufu yanayojulikana. Kagua tena tabia ya itifaki baada ya kusasisha SDK:
ugunduzi, aina za matokeo zinazohitajika, hitilafu za toleo, MRTR na metadata ya ombi ni
tabia zinazoweza kuonekana, si kisanduku tu cha kuteua toleo la kifurushi.

Dumisha nakala rudufu iliyojaribiwa/mwongozo wa kurejesha, mpango wa kuhamia mfumo mbadala, kifaa cha kurejesha mabadiliko,
mmiliki wa zamu ya dharura, sera ya kuhifadhi, na sera ya majaribio ya kurudia yenye kikomo. Tenga bajeti kwa ajili ya logi,
hifadhi ya hifadhidata/faharasa, embeddings, mitandao, na uwezo usiotumika. Mtoa huduma
hitilafu si ruhusa ya kurudisha embeddings za kubuni au kudai matokeo matupu
yaliyofanikiwa.

Utekelezaji wa wingu, mwingiliano wa mifumo ya seva pangishi, na malengo ya kiwango cha huduma yanahitaji
ukaguzi katika mazingira husika.

## Tathmini ya mwisho ya kozi

| Kazi | Ushahidi wa kukubalika |
| --- | --- |
| Zindua mteja rasmi | Ugunduzi wa sasa pamoja na ripoti iliyopangwa yenye jumla tarajiwa za data za mwanzo |
| Onyesha MRTR | Mzunguko wa maswali bila kazi ya DB; matokeo ya kukubali na kughairi |
| Kataa hifadhi isiyoidhinishwa | Hakuna/mwito wa provider wa repository na hitilafu iliyo wazi |
| Thibitisha uunganishaji wa SQL/muktadha | Majaribio ya offline contract pamoja na jaribio halisi la RLS lenye pool ya muunganisho mmoja |
| Linganisha urejeshaji | matokeo ya kisemantiki yaliyoidhinishwa/na mseto, pamoja na seti ya umuhimu iliyopimwa kwa kutumia embeddings halisi |
| Rekebisha query | Kabla ya/baada ya mipango, usahihi uleule, data halisi ya ucheleweshaji |
| Fungasha programu | Yaliyomo kwenye picha yaliyokaguliwa, runtime isiyo ya root, hakuna vitambulisho vilivyopachikwa |
| Buni utumiaji wa mbali | Token iliyojaribiwa/Origin/na mpaka wa tenant kabla ya kufichua ingress |
| Fanya mazoezi ya operesheni | Matokeo ya urejeshaji, vigezo vya kurudisha nyuma, mmiliki wa arifa na telemetry iliyofichwa taarifa nyeti |

Kamilisha kila ukaguzi unaohusika kabla ya kuzingatia mradi wa mwisho kuwa umekamilika.
Kufaulu majaribio ya nje ya mtandao pekee hakuthibitishi tabia ya hifadhidata ya moja kwa moja ya/wingu
au utayari wa uzalishaji.

## Changia kwa uwajibikaji

Fungua mabadiliko ukiwa na mfano mdogo wa kuzalisha tatizo, SDK ya sasa/toleo la vipimo, lililoainishwa wazi
amri za majaribio, na chanzo cha kila sampuli. Tumia nyenzo za hazina:
[mwongozo wa uchangiaji](../../CONTRIBUTING.md) na
[sera ya usalama](../../SECURITY.md) kwa njia inayofaa ya kuripoti.

Kwa kazi zaidi, ongeza ripoti moja ya biashara yenye wigo maalum au tathmini mkakati tofauti wa
urejeshaji. Usipanue seva ili iruhusu SQL yoyote kwa ajili tu ya kufanya
onyesho liwe rahisi kubadilika zaidi.

## Ulichojifunza

Njia kamili inajumuisha mbinu za sasa za MCP, mamlaka iliyo wazi, na uwiano mzuri
wa muundo wa hifadhidata, adapta halisi za urejeshaji, na utendaji unaotegemea ushahidi.
[Iliyotangulia: ufuatiliaji](../11-Monitoring/README.md) |
[Inayofuata: moduli ya 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->