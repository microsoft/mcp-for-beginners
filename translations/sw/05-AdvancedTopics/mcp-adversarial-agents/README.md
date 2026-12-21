# Hoja pinzani za mawakala wengi kwa kutumia MCP

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tumia Python **3.13.17**, `mcp` **2.3.0**, na `openai` **3.44.0**, zimewekwa matoleo maalum katika
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Hatua ya 5 · Juu · Dakika 60–120 zilizokadiriwa**, bila kujumuisha usanidi, upakuaji,
na usanidi wa huduma za wingu. Kamilisha [Moduli ya 09](../../09-CaseStudy/README.md)
na uandae [mazingira ya majaribio ya ndani](../README.md#run-and-validate).
Hapa, pinzani maana yake ni kwamba mawakala huzingatia hoja zinazopingana kimakusudi;
hii haiwapi ruhusa ya kupuuza ulinzi wa zana.
Msingi wa kulinganisha ni mbinu ya kulinganisha, kama vile kujibu maswali yaleyale
kwa kutumia wakala mmoja, ambayo unaitumia kutathmini mjadala.

## Malengo ya kujifunza

- Wape mawakala huru majukumu ya hoja zinazopingana kuhusu ushahidi wa MCP wanaoshiriki.
- Hifadhi chanzo cha taarifa huku ukitenganisha mazungumzo ya kila wakala.
- Ongeza hatua ya hakimu yenye mipaka inayoripoti kutokuwa na uhakika.
- Tofautisha makubaliano katika mjadala na usahihi, na utekeleze sera ya zana katikati.

## Chunguza mfano

Kitendaji cha [mjadala](../../../../05-AdvancedTopics/samples/debate.py) kinatumia SDK ya sasa ya mtoa huduma na
MCP rasmi `Client`. Hurejesha ushahidi uleule wa kusoma pekee kupitia
`route_query`, kisha huutuma kwa miito miwili huru ya Responses:

| Jukumu | Maelekezo |
| --- | --- |
| Kwa | Tetea dai, ukinukuu chanzo na kutokuwa na uhakika |
| Dhidi ya | Pinga dai kwa kutumia ushahidi uleule |
| Hakimu | Linganisha hoja zote mbili na ushahidi; kukubaliana si uthibitisho |

`asyncio.TaskGroup` huweka kikomo kwa kazi mbili za hoja zinazotekelezwa sambamba na kughairi
ya mwenzake iwapo mojawapo itashindwa. Simu ya tatu tofauti ya mtoa huduma huhukumu matokeo.
Kila hoja ina kikomo cha matokeo cha tokeni 400; hakimu ana kikomo cha tokeni 500.
Hakuna uanzishaji wa mawakala tena kwa kujirudia wala mzunguko wa mjadala usio na kikomo.

Ushahidi unatokana na data ya majaribio ya kubuni iliyoainishwa wazi katika
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Haujawasilishwa kama
hali ya hewa ya moja kwa moja wala kama mbadala iwapo mtoa huduma atashindwa. Kwa zoezi la utafiti wa moja kwa moja,
badilisha data hiyo kimakusudi na
[seva ya utafutaji iliyojaribiwa](../web-search-mcp/README.md), huku ukihifadhi URL na tarehe.

## Endesha na ujaribu

Kutoka `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Jaribio hili huita `debate` kwa kutumia mteja halisi wa kisasa wa MCP na mtoa huduma wa kuigiza.
Hukagua ushahidi unaoshirikiwa, majukumu yanayopingana, miito tofauti,
ingizo la hakimu, vikomo vya matokeo na ushughulikiaji wa hitilafu. Daraja la
[Foundry](../mcp-foundry-agent-integration/README.md) hutoa muundo wa
usambazaji na vitambulisho vya kuingia kwa programu-tumizi ya mwenyeji wa moja kwa moja.

Ili kuanzisha mjadala kutoka kwa mwenyeji huyo, toa mteja wake wa mtoa huduma uliosanidiwa,
`Client(..., mode="2026-07-28")`, jina la usambazaji na dai lenye mipaka.
Weka vitambulisho vya mtoa huduma nje ya vidokezo na hoja za zana.
Majaribio ya ndani hayajaribu mijadala ya modeli za moja kwa moja wala kuthibitisha
uboreshaji wa ubora na mwenendo wa malipo ya wingu. Kutathmini hayo kunahitaji vitambulisho vya kuingia
na seti ya data ya tathmini.

## Vikomo na usalama

Mawakala wawili wanaweza kushiriki dhana potofu ileile. Hakimu anaweza kupendelea lugha fasaha
badala ya ushahidi. Tathmini muundo huu kwa kuulinganisha na msingi wa wakala mmoja kwa kutumia
maswali yenye majibu yanayojulikana, ukaguzi wa marejeo na mapitio ya binadamu. Pima ongezeko la
muda wa kusubiri na gharama pamoja na kiwango cha makosa.

Ufikiaji wa zana hubaki kuwa uamuzi wa sera wa seva ya/mwenyeji. Majukumu yanayopingana hayatoi
ruhusa ya kutekeleza msimbo, kuvinjari rasilimali za faragha au kupuuza idhini.
Mfano huu hauonyeshi kimakusudi zana yoyote ya kutekeleza msimbo wa kiholela.
Maandishi yaliyorejeshwa hubaki kuwa data isiyoaminika, hata pale mawakala wote wawili wanaponukuu.

MCP haina kipindi cha itifaki kinachoshiriki historia ya mawakala moja kwa moja. Kitendaji hiki
hutuma kifurushi cha ushahidi kilichoainishwa wazi kwa miito tofauti ya mtoa huduma.
Ukihifadhi vizalia vya mjadala, husisha vitambulishi na mhusika aliyethibitishwa,
punguza muda wa uhifadhi na uidhinishe upya usomaji.

## Zoezi

Unda seti ndogo ya tathmini yenye madai yenye utata na madai ya uongo. Linganisha matokeo ya
wakala mmoja, mjadala na mapitio ya binadamu. Ongeza hali ya mtoa huduma kushindwa
na uthibitishe kuwa programu huripoti hitilafu badala ya kutunga
hoja au kutangaza makubaliano.

## Kagua na fanya muhtasari

Ikiwa mawakala wote wawili wanakubaliana, je, dai limethibitishwa? Hapana. Wanaweza kushiriki dhana potofu
au ushahidi unaopotosha. Kagua vyanzo kivyake na linganisha mjadala
na msingi wa kulinganisha; mwenyeji bado hutekeleza ruhusa zilezile za zana.

## Kinachofuata

**Iliyotangulia:** [vipengele vya itifaki](../mcp-protocol-features/README.md) ·
**Inayofuata:** rudi kwenye [orodha ya mada za juu](../README.md) ili kuchagua mada nyingine.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->