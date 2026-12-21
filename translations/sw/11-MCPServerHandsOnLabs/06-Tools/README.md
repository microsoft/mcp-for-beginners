# Uendelezaji wa zana

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia CPython **3.13.17**, **mcp 2.3.0**, na Inspector ya hiari **2.18.0**.
Zana zote ziko ndani ya [seva rasmi](../../../../11-MCPServerHandsOnLabs/solution/server.py); usiunde
programu ya pili kutokana na vipande vya msimbo.
Tenga dakika 45–90, bila kujumuisha usanidi. Kamilisha
[utekelezaji wa seva](../05-MCP-Server/README.md) na usakinishe
[mahitaji ya majaribio](../solution/README.md#run-without-external-services).

## Malengo ya kujifunza

- Buni zana zenye vigezo vilivyothibitishwa.
- Tekeleza ufikiaji wa hifadhidata unaostahimili udungaji wa SQL.
- Toa uwezo muhimu wa kukagua muundo wa hifadhidata.
- Unda uchanganuzi maalum wa mauzo.
- Onyesha makosa waziwazi na punguza utendakazi bila kubuni data.
- Weka mipaka ya kazi za zana na pima utendakazi.

## Chagua mkataba finyu

| Zana | Hoja za lazima za biashara | Matokeo |
| --- | --- | --- |
| `health` | `store_id` | Utayari wa hifadhidata |
| `schema` | `store_id` | Jedwali la rejareja linaloonekana/metadata ya safu wima |
| `sales_summary` | `start`, `end`; `store_id` iliyotolewa au iliyochaguliwa kupitia MRTR | Jumla za mapato ya bidhaa 50 bora |
| `search_products` | `store_id`, `query`; ya hiari yenye kikomo `limit`, `mode` | Ulinganifu wa bidhaa wa kisemantiki au mseto |
| `recommend_products` | `store_id`, chanya `product_id`; ya hiari yenye kikomo `limit` | Bidhaa zilizoidhinishwa zinazofanana, isipokuwa bidhaa chanzo |

Tarehe hufafanua kipindi kinachojumuisha mwanzo lakini si mwisho `[start, end)` kisichozidi siku 366. Tafuta kwa
maandishi yenye herufi 1-1000; vikomo vya matokeo ni 1-50. Vitambulisho vya maduka vina
muundo wenye mipaka, lakini **orodha ya ruhusa ya mtumiaji mkuu**, ndiyo inayotoa ufikiaji, si muundo huo.

Maelezo ya zana ya kusoma pekee husaidia mifumo mwenyeji kufanya maamuzi. Hayatekelezi
ruhusa. Uidhinishaji, miamala ya kusoma pekee, ruhusa za SELECT pekee, RLS,
na uwasilishaji wa vigezo ndivyo vinavyotekeleza ruhusa.

## Badilisha SQL holela kwa hoja zilizopewa majina

Programu hii inasaidia ugunduzi wa muundo na uchanganuzi wa mapato kupitia
shughuli zilizo wazi. Muundo hauwezi kuwasilisha SQL, kuchagua jukumu la
muunganisho, kuweka muktadha wa RLS moja kwa moja, wala kutoa vitambulisho holela.

Kagua `SALES_SQL` na `SEARCH_SQL` ndani ya [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Vitambulisho vya maduka, tarehe, vekta, maandishi na vikomo huwasilishwa kama thamani zilizounganishwa. Orodha ya maneno yaliyokatazwa
au ukaguzi wa mfuatano wa herufi wa "SELECT pekee" si kichanganuzi cha SQL wala mpaka wa usalama.

Ili kuongeza ripoti mpya, bainisha vigezo vyake vya biashara, andika hoja isiyobadilika,
weka mipaka ya miunganisho ya wapangaji wake, na ujaribu uidhinishaji na uunganishaji wa SQL kabla ya kusajili
zana hiyo. Ikiwa vitambulisho lazima vibadilike, unganisha enum ndogo iliyo wazi na vipande vya SQL visivyobadilika;
vishikilia nafasi huunganisha thamani, si sintaksia ya SQL.

## Fuata mtiririko wa MRTR

Piga `sales_summary` ukitumia tarehe lakini bila duka:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Hiki ni kitu cha vigezo vya mwito wa zana, si bahasha kamili ghafi ya JSON-RPC.
SDK huongeza metadata ya ombi la sasa.

Seva hurejesha `input_required` ikiwa na `inputRequests.store` ingizo ambalo
mbinu yake ni `elicitation/create` na ambalo `params.requestedSchema` ni schema ya kitu
inayolingana. Mteja anayeoana hupokea chaguo, kisha hujaribu tena zana ileile
na hoja hizo hizo pamoja na `inputResponses`. Rudisha thamani isiyo wazi `requestState` bila kuibadilisha ikiwa
SDK iliirejesha.

Kidhibiti hutumia `ctx.input_responses` na `types.ElicitResult` katika Python,
si makisio ya sifa za camelCase za mtindo wa waya. Hukagua kukubali/kukataa/au kughairi,
huthibitisha thamani iliyochaguliwa, na hufanya uidhinishaji upya kabla ya kuuliza hifadhidata. Hakuna kazi ya hifadhidata
inayofanyika wakati wa kuuliza au kughairi.

Mtiririko wa sasa hauhitaji kishikio cha kuendeleza kutoka kwenye programu: tarehe hubaki
wazi, na jibu la duka si ruhusa. Usiamini majibu ya ingizo yaliyochezwa tena au
yaliyotumwa bila kuombwa kama uidhinishaji. Ikiwa zoezi la baadaye litaongeza kazi inayohitaji
idhini, unganisha hali ya/idhini na mpigaji simu aliyethibitishwa pamoja na
kitendo halisi; mfano huu wa kuchagua duka si idhini ya madhara ya pembeni.

## Rejesha ukweli na makosa yenye manufaa

Ripoti hutumia `CallToolResult` yenye maudhui yanayoeleweka na binadamu pamoja na
`structured_content`. Zana nyingine hurejesha kamusi ambazo SDK huzifunga ndani ya
matokeo ya sasa. Duka lililokataliwa, masafa yasiyo halali, embedding isiyopatikana au hitilafu ya utegemezi
ni hitilafu, kamwe si matokeo tupu yanayoonekana kuwa yamefaulu.

Utafutaji haurudishi kimyakimya matokeo ya maneno muhimu ikiwa huduma ya embedding itashindwa.
Fanya hitilafu ionekane ili mfumo mwenyeji uweze kuieleza, kujaribu tena kwa sera iliyo wazi
na yenye mipaka, au kuchagua zana nyingine. Usifichue majibu ya watoa huduma au
maelezo ya muunganisho wa hifadhidata kwa muundo.

## Zoezi

Kutoka `solution`, endesha majaribio ya MRTR na uthibitishaji:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Linganisha miito ya duka lisilotajwa, duka lililoghairiwa na duka lisiloidhinishwa katika
[msimbo wa majaribio](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Thibitisha
kwamba kuchagua Redmond chini ya mtumiaji aliyeidhinishwa kwa Seattle pekee hakufikii hazina
wala mtoa huduma.

Buni ripoti ya hesabu yenye mipaka ukitumia safu wima iliyopo ya akiba ya bidhaa.
Bainisha mkataba wa uidhinishaji na matokeo kabla ya kuiongeza. Pima
hoja kwa kutumia data halisi badala ya kuchukulia muda mfupi wa majaribio ya nje ya mtandao kuwa matokeo
ya majaribio ya mzigo.

Kagua uelewa wako: kuomba duka kupitia MRTR hutoa ingizo,
si ruhusa. Seva lazima iidhinishe duka lililochaguliwa kabla ya kufikia
hazina au mtoa huduma.

## Umejifunza nini

Zana bora huonyesha shughuli za biashara, si mamlaka ghafi.
[Iliyotangulia: utekelezaji wa seva](../05-MCP-Server/README.md) |
[Inayofuata: utafutaji wa kisemantiki](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->