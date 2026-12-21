# Seva na mteja wa vitendo wa Python

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia CPython `3.13.17`, rasmi `mcp` SDK `2.3.0`, na pytest `9.2.0`.
Hii ni mojawapo ya chaguo katika [somo la utekelezaji wa vitendo](../../README.md):
tenga dakika 60–120 kwa somo hili, bila kujumuisha usanidi na upakuaji. Unapaswa
uweze kuendesha Python na kuelewa zana na rasilimali.
Utaendesha mteja, kufuatilia mwito wa zana, na kutofautisha kidokezo na
jibu la modeli.
SDK ni maktaba ya kujenga programu ya MCP. Kiolezo cha rasilimali
hufafanua familia ya anwani za rasilimali, kama vile `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) hutoa vipengele hivi:

| Aina | Jina au URI | Madhumuni |
| --- | --- | --- |
| Zana | `completion` | Rudisha jibu lililoigwa kutoka kwa `demo-model` |
| Zana | `add` | Jumlisha nambari kamili mbili |
| Rasilimali | `models://` | Eleza modeli ya onyesho la ndani |
| Kiolezo cha rasilimali | `greeting://{name}` | Rudisha salamu iliyobinafsishwa |
| Kidokezo | `review_code` | Unda kidokezo cha ukaguzi wa msimbo |

Hakuna mtoa huduma wa modeli anayewasiliana naye. Vigezo vya temperature na token ni
ingizo za mfano, si ushahidi wa uzalishaji au matumizi halisi ya modeli.
Tokeni ni vipande vya maandishi vinavyotumiwa na modeli; kwa kawaida temperature huathiri
kiwango cha utofauti wa majibu ya modeli. Mipangilio yote miwili haibadilishi uigaji huu.

## Sakinisha na uendeshe

Kutoka kwenye saraka hii, ukitumia mkalimani wa Python unaolengwa:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) huanzisha na kufunga mchakato wake mdogo wa seva kwa kutumia
mkalimani yuleyule wa Python. Usianzishe seva nyingine kwenye dirisha tofauti la terminal.
Huchapisha JSON yenye toleo lililogunduliwa, majina ya zana, jumla, `12`,
ukamilishaji ulioigwa, maelezo ya modeli, salamu, na kidokezo cha ukaguzi.
Kwa mfano, tafuta `"sum": "12"` na `"greeting": "Hello, MCP Explorer!"`.

Ikiwa uanzishaji umezuiwa, endesha
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
kisha `.\.venv\Scripts\python.exe client.py` bila kuiwasha. Tumia
mkalimani huyo huyo kwa majaribio yaliyo hapa chini. Ikiwa uingizaji wa moduli hautafaulu, hakikisha kwamba
usakinishaji ulifaulu kwa mkalimani anayeendesha mteja.

**Kizuizi cha Windows:** Ugunduzi ulipitwa na muda wakati wa majaribio kwa Python
`3.13.14` na `mcp` `2.3.0`. Mipangilio iliyo hapo juu huondoa uakibishaji wa matokeo ya mteja, lakini
SDK haisambazi `PYTHONUNBUFFERED` kwa mchakato mdogo wa seva. Ili kuondoa uakibishaji wa matokeo ya
mchakato huo, isanidi waziwazi `env={"PYTHONUNBUFFERED": "1"}` katika
`StdioServerParameters` au ongeza `-u` kabla ya hati ya seva kwenye hoja zake za Python.
Hakuna kati ya mabadiliko hayo ambayo ni suluhisho lililothibitishwa la kuisha kwa muda kwa ugawaji wa kurasa.

Ili kuruhusu mteja mwingine wa stdio kuanzisha seva, sanidi `python server.py`.
Kuanzisha amri hiyo moja kwa moja husubiri ujumbe wa MCP kupitia ingizo la kawaida
ingizo/matokeo (stdio). Kumbukumbu za seva huenda kwenye kosa la kawaida (stderr), kamwe si kwenye
matokeo ya kawaida (stdout), ambayo hubeba ujumbe wa itifaki. Katika mfano huu hakuna kisikilizaji cha mbali
wala OAuth. OAuth ni mfumo wa kutoa ruhusa ya kufikia
huduma.

## Elewa ugunduzi wa itifaki ya sasa

Ugunduzi humwezesha mteja kujifunza kile ambacho seva inasaidia. Mteja huchagua
`mode="2026-07-28"` ili isiweze kutumia kimyakimya toleo la zamani
Katika SDK `2.3.0`, kuchagua toleo pia hujaza mapema matokeo ya ugunduzi ya ndani
Kuita `session.discover()` peke yake kunaweza kurudisha matokeo hayo yaliyohifadhiwa
bila kuuliza seva. Ili kuangalia seva halisi, mteja hutuma
`session.send_discover`, huthibitisha jibu, hukagua toleo lililotolewa,
kisha hutumia jibu hilo.

Maombi yanayofuata hubeba toleo la itifaki na metadata ya mteja,
taarifa zinazomtambulisha mteja. Hakuna `initialize` /
`notifications/initialized` ubadilishanaji katika mtiririko huu wa kisasa.

## Endesha majaribio

```powershell
python -m pytest -q tests
```

Ukaguzi huo mitano huanzisha seva halisi za SDK, hujaribu kila kipengele, hukataa
modeli zisizotumika na hoja zisizo sahihi, huendesha wateja wote wawili walioandikwa,
na huthibitisha metadata ghafi ya matokeo ya stdio pamoja na hitilafu za matoleo yasiyotumika.
Seti hiyo ya majaribio pia hushughulikia seva na mteja wa
[ugawaji wa kurasa](../../pagination/README.md), ikijumuisha kurasa zote,
viashiria vilivyopitwa na wakati na visivyo sahihi, pamoja na rasilimali zisizopatikana.

## Kagua seva

Fuata [usanidi wa Inspector CLI](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Acha mazingira pepe yakiwa yamewashwa ili Inspector azindue mkalimani yuleyule
na SDK iliyosakinishwa.

## Kagua na uendelee

Tafuta `add` katika [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) na mwito wake katika [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Kwa nini `review_code` si ukaguzi wa msimbo wenyewe? Hurejesha kidokezo; haufanyi
mwito kwa modeli.

Mteja hugundua seva na kutumia zana, rasilimali na kidokezo chake.
Jibu la ukamilishaji limeigwa, halijatengenezwa na modeli. Rudi kwenye
zoezi la [somo](../../README.md#exercise) au jaribu
[ugawaji wa kurasa](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->