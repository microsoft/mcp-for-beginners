# Elekeza maombi ya zana za MCP

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tumia Python **3.13.17** na `mcp` **2.3.0** kutoka kwenye moduli ya
[mahitaji](../../../../05-AdvancedTopics/requirements.txt).

**Hatua ya 5 · Mahiri · Dakika 60–120 zinazokadiriwa**, bila kujumuisha usanidi, upakuaji,
na maandalizi ya huduma za wingu. Kamilisha [Moduli ya 09](../../09-CaseStudy/README.md)
na uandae [mazingira ya majaribio ya ndani](../README.md#run-and-validate).
Uelekezaji huchagua mahali pa kupeleka ombi ili lishughulikiwe.
Udhibiti wa msongamano hupunguza kasi au kukataa kazi mpya huduma inapofikia uwezo wake.
Operesheni isiyoathiriwa na marudio inaweza kurudiwa bila kusababisha athari ya ziada.

## Malengo ya kujifunza

- Tekeleza uelekezaji unaotegemea maudhui kwenda kwenye huduma zinazojulikana.
- Tofautisha uelekezaji wa programu na uelekezaji kwa jina la/mbinu ya HTTP.
- Panga usawazishaji wa mzigo kwa kutumia vikomo vya muda, ukaguzi wa afya na udhibiti wa msongamano.
- Tekeleza uidhinishaji kabla ya kuchagua seva ya nyuma.

## Endesha mfano

Seva [ya hali ya juu](../../../../05-AdvancedTopics/samples/advanced_server.py) hutoa
`route_query` zana kupitia SDK rasmi ya MCP. Enum ya mada yake huchagua
moja kati ya seva mbili za nyuma zinazojulikana, `weather` au `security`, na kurudisha maandishi yote mawili pamoja na
kitambulisho cha chanzo. Maeneo yasiyotumika hukataliwa wakati wa uthibitishaji wa schema.

Kutoka kwa `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Mteja huchapisha ugunduzi wa itifaki na nyaraka za majaribio; hau
iiti `route_query`. Jaribio huita zana hiyo kwa kutumia `security` na hukagua kwamba
matokeo ya `source` ni `security`; pia hukagua kwamba URL yoyote isiyojulikana
imekataliwa. Tarajia muhtasari wa majaribio yaliyofaulu ya pytest/na yaliyoshindwa. Ikiwa `mcp` haiwezi kuingizwa,
washa mazingira kwenye [usanidi wa moduli](../README.md#run-and-validate).

Daraja la [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
huonyesha modeli ikichagua zana hii, ikiwa na orodha iliyoruhusiwa iliyo wazi na idhini
kabla mwenyeji hajatekeleza mwito huo. Modeli haiwezi kutoa URL yoyote ya
mahali pa kwenda wala kubadilisha zana zinazoruhusiwa.

## Tabaka za uelekezaji

| Tabaka | Wajibu |
| --- | --- |
| Usafirishaji wa HTTP wa MCP | Linganisha `Mcp-Method`/`Mcp-Name` na operesheni |
| Sera ya programu | Kagua utambulisho, ruhusa, ingizo na maeneo ya kwenda |
| Kielekezaji cha maudhui | Chagua seva ya nyuma inayofaa kwa mada iliyoombwa |
| Kisawazishaji cha mzigo | Chagua nakala yenye afya ndani ya seva ya nyuma iliyoidhinishwa |
| Mteja wa mtoa huduma | Weka vikomo vya maombi; tumia vitambulisho vinavyohusu huduma husika |

Vichwa vya uelekezaji si uthibitisho wa utambulisho. Usitumie vichwa vilivyotengenezwa na modeli
kukwepa sera. Mada au jina la hati huchagua muktadha, si mapendeleo.

## Panua uwezo wa uamuzi kwa usalama

Tumia kanuni za uelekezaji zilizo wazi kabla ya kuanzisha kiainishaji kinachotegemea modeli.
Pima makosa ya kiainishaji, ucheleweshaji na gharama kwa kutumia hoja zilizo na lebo. Ikiwa
kiainishaji hakiwezi kufanya uamuzi kwa uhakika, rudisha ombi lisilotumika waziwazi
au omba ufafanuzi kupitia
[ombi la safari nyingi (MRTR)](../mcp-protocol-features/README.md). Katika
MRTR, seva huomba ingizo na mteja hutuma ombi tena pamoja na jibu.
Usitume kimyakimya data nyeti kwa mtoa huduma tofauti.

Ndani ya seva ya nyuma iliyoidhinishwa, tumia kina cha foleni, ucheleweshaji na afya vilivyopimwa
kusawazisha mzigo. Weka vikomo vya miito inayotekelezwa kwa wakati mmoja na majaribio tena; mwito wa zana wenye athari za nje
unahitaji kutekeleza operesheni mara nyingi bila athari ya ziada kabla ya kuhamia seva nyingine. Vivunja-mzunguko lazima viripoti
huduma isiyopatikana, wala visitoe matokeo yaliyobuniwa.

MCP haitoi tena kipindi cha itifaki kwa ajili ya uhusiano wa kudumu. Weka hali inayohitajika kati ya
miito kwenye seva ya nyuma inayoshirikiwa na iliyoidhinishwa, kisha pitisha
[kishikio kilichotolewa na seva](../mcp-root-contexts/README.md). Ugunduzi na
katalogi za zana hazipaswi kutofautiana kulingana na muunganisho.

## Fanya mazoezi

Ongeza mada ya tatu kwenye orodha iliyoruhusiwa, kisha ujaribu njia yake na ukataliwe kwa
URL yoyote isiyojulikana. Buni seva ya nyuma yenye nakala mbili na ubainishe kikomo chake cha muda,
kikomo cha miito ya wakati mmoja, sera ya afya na kanuni za majaribio tena. Mfano wa ndani hau
pimi mzigo wala kujaribu uhamishaji wa kazi uliosambazwa; jaribu mambo hayo kwenye
utumiaji wako kabla ya kuyategemea.

## Kagua na ufupishe

Je, modeli inaweza kuchagua URL yoyote ya seva ya nyuma katika mfano huu? Hapana. Zana hii
inakubali mada za `weather` na `security` pekee. Uelekezaji huchagua mahali pa kwenda
baada ya ukaguzi wa sera; chaguo la uelekezaji lenyewe si uidhinishaji.

## Nini kinachofuata

**Iliyotangulia:** [muktadha wazi](../mcp-root-contexts/README.md) ·
**Inayofuata:** [ita modeli moja kwa moja](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->