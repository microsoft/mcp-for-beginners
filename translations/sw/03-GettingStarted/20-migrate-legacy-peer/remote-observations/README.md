# Chunguza endpoint iliyopangishwa bila kudhani toleo lake

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Maabara ya uhamishaji ya ndani inathibitisha tabia ya kozi ya Julai. Huduma iliyopangishwa ni
uchunguzi tofauti, si dhamana. Rekodi hizi zenye tarehe zinaonyesha huduma ya umma ya
[Microsoft Learn MCP endpoint](https://github.com/MicrosoftDocs/mcp) ikijibu
mteja wa SDK. Hakuna zana iliyoitwa, hakuna kitambulisho kilichotolewa, na hakuna
rasilimali ya kulipia iliyotumika.

## Imeangaliwa tarehe 5 Desemba 2026

Mteja: Python 3.13.14, `mcp==2.3.0`, Windows. Endpoint:
`https://learn.microsoft.com/api/mcp`.

| Mwanzo wa UTC | Hali na ushahidi | Matokeo | Inachothibitisha |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Ya kisasa inayohitajika](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), ombi moja `server/discover` ombi lenye Julai `_meta` | HTTP 200 yenye JSON-RPC `-32601`: `Method 'server/discover' is not available.` Mteja hutoka kwa msimbo 1 na hatumi `initialize`. | Jaribio hili halikuthibitisha usaidizi wa Julai. Mafanikio ya HTTP pekee si mafanikio ya RPC. Hitilafu pekee haitambui toleo la zamani. |
| 01:47:56.823829 | [Urithi uliowekwa wazi](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), muunganisho tofauti wenye `initialize`, `notifications/initialized`, na `tools/list` | Handshake iliomba 2025-11-25 na seva ikachagua **2025-06-18**. Ukurasa mmoja wa katalogi ulionyesha `microsoft_docs_search`, `microsoft_code_sample_search`, na `microsoft_docs_fetch`, bila kishale kinachofuata. | Muunganisho uliorekodiwa ulitumia 2025-06-18. Kuorodhesha zana hakuthibitishi utekelezaji wake, tabia ya Julai, uwasilishaji wa usajili, au usaidizi wa viendelezi. |

Kushindwa kwa toleo la kisasa ni hali isiyoungwa mkono inayotarajiwa kwa uchunguzi huu wenye tarehe,
si ruhusa ya kushusha toleo kimyakimya. Amri ya pili hapa chini ni chaguo tofauti la
uoanifu lililowekwa wazi. HTTP 401 au 403 ni hitilafu ya uidhinishaji,
si ushahidi wa itifaki ya zamani; mtazamaji huibua hitilafu badala ya kurekodi
uchunguzi wa zamani uliofanikiwa.

Hizi ni fremu za JSON-RPC zilizofasiriwa na uchunguzi wa hali za HTTP, si kunasa
pakiti. `event` rekodi ni maelezo ya kinasa. SDK ya zamani pia ilijaribu
utunzaji wa usafirishaji; rekodi mbili za hali ya HTTP 405 hazina mbinu ya RPC na
hazitambui toleo la itifaki. Ufuatiliaji wowote kati ya hii miwili haurekodi vitambulisho vya HTTP,
vidakuzi, au vishikio vya kipindi.
Maelekezo ya seva na maelezo ya zana katika rekodi ni data isiyoaminika,
si maagizo kwa msomaji au ruhusa ya kuita zana.

## Rudia kwa makusudi

Maabara ya kawaida na CI hubaki nje ya mtandao. Baada ya
[usanidi wa Python](../solution/python/README.md#prerequisites-and-setup), endesha kutoka
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Kwa uchunguzi ulio hapo juu, tarajia msimbo wa kutoka **1**, `Wire evidence: unproven`,
na hitilafu ya ugunduzi. Usijaribu tena kiotomatiki katika hali ya urithi. Ili kufanya
uchunguzi huru wa urithi kwa makusudi:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Tarajia msimbo wa kutoka **0** na
`Wire evidence: legacy (initialize negotiated 2025-06-18)` kwa toleo la huduma lililonaswa.
Majibu yajayo yanaweza kutofautiana. Amri zote mbili zina kikomo cha jumla cha sekunde 45
na huhifadhi mihuri ya muda ya UTC, matoleo ya mteja na fremu. Mtazamaji
una endpoint ya umma isiyobadilika, hauna chaguo la kitambulisho na hauna `tools/call` njia.
Bila `--live`, hushindwa kabla ya kuunganisha au kuandika uchunguzi.

Hifadhi faili mpya yenye tarehe unapokagua tena; usifute rekodi za kihistoria
ili kufanya jaribio lipite. Ainisha matokeo yaliyobadilika kwa ushahidi wake wa waya.

## Thibitisha nje ya mtandao

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` hutumia wenza wa loopback kuangalia kukataa, uorodheshaji wa urithi ulio wazi
wazi, hitilafu za uidhinishaji na chaguo la kujijumuisha kwenye huduma ya moja kwa moja. Pia husoma rekodi zilizowekwa kwenye hifadhi
na kuthibitisha kuwa **hakuna kati ya hizo** inayotimiza `require_modern`. Ukaguzi huu huendeshwa
katika CI ya sampuli bila ombi lolote kwa Microsoft Learn. Hulinda tafsiri
ya ushahidi wenye tarehe, si upatikanaji endelevu wa huduma ya moja kwa moja.

## Mipaka

- Mifano miwili iliyopangishwa ya Foundry Toolbox inabaki **HAIJATHIBITISHWA**: hakuna mradi
  endpoint au kitambulisho halisi kilichotumika. Tazama [somo la 3.16](../../16-foundry-toolbox/README.md)
  na [somo la juu la Foundry](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Huyu ni mteja wa Python dhidi ya seva moja ya umma ya mbali, si Inspector,
  VS Code, kivinjari, mpangaji aliyethibitishwa au uthibitishaji wa mifumo mbalimbali ya seva.
- Kutangaza `listChanged` si ushahidi kwamba arifa iliwasilishwa.
  Tasks, Apps, uidhinishaji na utekelezaji wa zana havikujaribiwa kwa mbali.
- The [uchunguzi wa Desemba 3](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  unawekwa kama historia; rekodi hizi zinaongeza ushahidi unaoweza kuzalishwa tena bila
  kubadilisha lengo la Julai la kozi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->