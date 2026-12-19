# Utekelezaji wa seva ya MCP

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia CPython **3.13.17**, **mcp 2.3.0**, na Inspector ya hiari **2.18.0**.
Msimbo wa [chanzo cha pamoja](../../../../11-MCPServerHandsOnLabs/solution/server.py) hutumia SDK rasmi ya
kiwango cha juu `MCPServer` darasa.
Tenga dakika 45–90, bila kujumuisha usanidi. Kamilisha [lab 04](../04-Database/README.md)
na usanidi kuingia kwa hifadhidata kwa ruhusa zilizozuiliwa ili kuendesha mteja halisi. Majaribio ya
itifaki ya nje ya mtandao yanahitaji tu [usanidi wa ndani](../solution/README.md#run-without-external-services).

## Malengo ya kujifunza

- Jenga seva ya MCP iliyopangwa vizuri kwa kutumia SDK rasmi ya sasa.
- Unganisha ukusanyaji wa miunganisho na ushughulikiaji dhahiri wa hitilafu.
- Unda zana za kukagua schema na kutekeleza hoja.
- Weka muktadha wa RLS kwenye operesheni moja pekee.
- Ongeza ukaguzi wa hali na ufuatiliaji.
- Jaribu ndani na uunganishe na mwenyeji wa VS Code unaooana.

## Soma sehemu kuu za kuunganisha vipengele

Kiwanda cha [seva](../../../../11-MCPServerHandsOnLabs/solution/server.py) hukubali `Repository`,
`Embedder`, na inayoaminika `Principal`. Husajili zana tano kwa mpangilio thabiti.
Msimbo wa uzalishaji `main` huunda vitegemezi hivyo ndani ya muda wa maisha wa SDK;
majaribio huingiza mipaka ya nje lakini bado hutumia kipanga njia halisi cha SDK.

Uingizaji mbili muhimu, zilizonakiliwa kutoka kwenye chanzo kilichojaribiwa, ni:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` inafungamanishwa na ombi. Hutoa metadata ya sasa ya itifaki na MRTR
majibu ya ingizo. Si mahali pa kuhifadhi chaguo la/store ya mtumiaji kwa ajili ya
miito ya baadaye, na visaidizi vyake vya arifa za kumbukumbu za itifaki vimepitwa na wakati katika
2026-07-28; andika kumbukumbu kupitia moduli ya Python ya `logging` badala yake kwenye stderr.

`dependencies` Katika [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) hufungua na kufunga pool ya asyncpg
, kitambulisho cha Entra, na mteja wa HTTP. Uanzishaji hukataa majukumu ya superuser na
`BYPASSRLS` ya wakati wa utekelezaji. Fuata [lab 04](../04-Database/README.md) ili kuhakikisha
kwamba jukumu pia si mmiliki na lina ruhusa zilizokusudiwa pekee.

## Gundua kabla ya kuita zana

Endesha [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), si mfuatano wa uanzishaji uliopitwa na wakati.
Hutumia `Client(..., mode="2026-07-28")` na hutuma waziwazi
`client.session.send_discover("2026-07-28")` kabla ya `client.call_tool`.
Huthibitisha jibu kwa kutumia `types.DiscoverResult.model_validate`, hupitisha
matokeo hayo, na hukagua `client.session.protocol_version` ni `2026-07-28`.
Katika SDK 2.3.0, hali isiyobadilika hupakia mapema ugunduzi wa sintetiki: kuita
`client.session.discover()` pekee kunaweza kurudisha akiba hiyo bila kuwasiliana na
seva. Kutuma ombi hilo waziwazi kunathibitisha usaidizi halisi wa seva.

SDK huunda metadata iliyohifadhiwa kwa kila ombi na kusanifu sehemu za Python
snake_case kuwa majina ya itifaki. Majibu ya waya yaliyofaulu huwa na
`resultType: "complete"`; majibu ya MRTR huwa na `resultType: "input_required"`.
Matoleo yasiyotumika husababisha hitilafu ya `-32022`, kama ilivyoonekana kwenye jaribio la waya.

Usiongeze chaguo za uanzishaji wa muunganisho/wa session. Hoja za store na date
zinahusu kila ombi. Programu hutumia stdio kimakusudi kwa zoezi la ndani;
Streamable HTTP ya mbali inahitaji mpaka tofauti wa
[uidhinishaji](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Endesha programu

Kamilisha [usanidi](../solution/README.md) na uandae hifadhidata kwanza.
Kutoka `solution`, huku thamani za mazingira zinazoaminika zikitolewa:

```powershell
.\.venv\Scripts\python.exe client.py
```

Hii huzindua seva kama mchakato mtoto, huigundua, na kuomba ripoti ya
Seattle ya `[2026-01-01, 2027-01-01)`. Kwa data ya mbegu ya sintetiki,
ripoti ina Rain jacket, vipande viwili, mapato ya `"160.00"`. Hitilafu husababisha
mteja kushindwa badala ya kuchapisha matokeo tupu ya "mafanikio".

Ili kuruhusu mwenyeji mwingine kuzindua mchakato, isanidi ili iendeshe `server.py`
kwa kutumia mazingira yale yale ya virtual. Usichapishe mwenyewe mabango au data za uchunguzi
kwenye stdout; usafirishaji wa stdio unamiliki stdout. Uwekaji kumbukumbu hutumia stderr.

## Kagua hali na hitilafu

`health(store_id)` huidhinisha store na hukagua hifadhidata kwa kutumia njia ile ile yenye
upeo wa muamala inayotumiwa na zana za data. Si sehemu ya mwisho ya umma ya
usimamizi isiyohitaji uthibitishaji. `schema(store_id)` hurejesha metadata ya jedwali/ya safu wima
zinazoonekana kwa jukumu lenye vizuizi, si maudhui ya rekodi za wateja.

Endesha majaribio ya itifaki ya nje ya mtandao kabla ya kuunganisha huduma za nje:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Majaribio hutekeleza kila zana kupitia uelekezaji rasmi wa SDK na hukagua itifaki ghafi ya
stdio kivyake. Hayathibitishi utayari wa hifadhidata inayotumika.

## Fanyia mazoezi

Fuatilia `sales_summary` kipambaji, schema, uthibitishaji wa hoja, ukaguzi wa
principal, mwito wa hazina, na matokeo yaliyosarifiwa. Kutoka `solution`, endesha
jaribio lililopo la ombi batili:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Kagua hali ya safu ya tarehe na uthibitishe kuwa jaribio linadai kwamba hakuna miito ya vitegemezi.
Linganisha hitilafu ya zana na hitilafu ya itifaki kwa toleo lisilotumika.

Hakiki uelewa wako: safu ya tarehe batili ni hitilafu ya zana; toleo la itifaki lisilotumika hukataliwa kwenye mpaka wa itifaki kwa kutumia
toleo la itifaki `-32022`.

## Ulich Jifunze

SDK hutoa mbinu za itifaki; msimbo wa programu hutoa
operesheni zenye mipaka na uidhinishaji. [Iliyotangulia: usanifu wa hifadhidata](../04-Database/README.md) |
[Inayofuata: uundaji wa zana](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->