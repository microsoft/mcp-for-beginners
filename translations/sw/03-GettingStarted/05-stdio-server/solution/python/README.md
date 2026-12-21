# Seva ya Python ya kiwango cha chini ya stdio

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chunguza seva inayoshughulikia maombi ya zana za MCP kupitia ingizo na towe sanifu.
Mwenyeji huanzisha seva kama mchakato mdogo na kubadilishana ujumbe wa JSON-RPC
(maombi na majibu yaliyoundwa) kupitia mitiririko hiyo.

## Utajifunza nini

Tumia vishughulikiaji vya kiwango cha chini kuorodhesha zana na kuthibitisha miito.

## Mahitaji ya awali

Tumia CPython **3.13.17** na **mcp==2.3.0**.

## Sanidi na uendeshe

Kutoka kwenye saraka hii:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Kwenye macOS au Linux, washa mazingira kwa kutumia `source .venv/bin/activate`.
Seva husubiri kwenye stdin. Unganisha mwenyeji wa kisasa wa MCP ukitumia
kitekelezaji cha Python na njia kamili `server.py`.
Weka matokeo ya uchunguzi kwenye stderr: stdout hubeba JSON-RPC pekee.
Seva huandika majina na nambari zilizotolewa kwenye stderr. Tumia thamani za
mfano zisizo nyeti na kagua kumbukumbu kabla ya kuzishiriki.

## Unachojifunza

Seva ya kiwango cha chini `Server` hupokea `on_list_tools` na `on_call_tool` vishughulikiaji,
si vipambaji vya zamani. Hutoa `add`, `multiply`, `get_greeting`, na
`get_server_info`. Tofauti na `MCPServer`, kishughulikiaji cha kiwango cha chini lazima kithibitishe
hoja; mfano huu huthibitisha kila mwito dhidi ya JSON Schema iliyotangazwa.
Schema hufafanua majina na aina za hoja zinazotarajiwa.
Hoja zisizo sahihi na zana zisizojulikana hutoa matokeo ya hitilafu yaliyo wazi.
Kwa mfano, kuita `add` kwa kutumia `{"a": 5, "b": 3}` hurejesha maandishi `8`.

Tekeleza [majaribio ya Python yaliyoshirikiwa](../../../tests/python/README.md) kutoka kwenye
mzizi wa hazina. Majaribio hayo hugundua mchakato mdogo halisi, huita kila zana, na
hukagua metadata ya matokeo ya kisasa na hitilafu za matoleo yasiyotumika.

Mfano wa chanzo: [mwongozo rasmi wa seva ya kiwango cha chini](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Jaribu seva

Baada ya kusakinisha mahitaji ya majaribio yaliyoshirikiwa, endesha hili kutoka kwenye
mzizi katika mazingira yale yale ya Python:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Majaribio yaliyochaguliwa yanapaswa kufaulu. Huanzisha mchakato mdogo wao wenyewe wa seva, kwa hiyo
simamisha seva kwenye kituo cha kwanza unapomaliza.

## Utatuzi wa matatizo

Ikiwa uingizaji wa moduli hautafaulu, washa mazingira yenye sampuli na mahitaji ya
majaribio yaliyoshirikiwa. Ikiwa ugunduzi utachukua muda mrefu na kukatizwa kwenye Windows, jaribu kuweka
`PYTHONUNBUFFERED=1` kwenye kituo cha majaribio kabla ya kutekeleza tena amri.
Katika PowerShell, iweke kwa kutumia `$env:PYTHONUNBUFFERED = "1"`.

## Pima uelewa wako

Kishughulikiaji hiki cha kiwango cha chini lazima kifanye nini kuhusu hoja za zana? Kizithibitishe dhidi ya
schema iliyotangazwa kabla ya kuendesha zana.

## Muhtasari

Seva huthibitisha ingizo la zana na kubadilishana ujumbe wa MCP kupitia stdio.

## Kinachofuata

Endelea na [HTTP Inayotiririka](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->