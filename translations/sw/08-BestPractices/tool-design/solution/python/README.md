# Muundo wa zana katika Python

> Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jenga dawati la maagizo lenye zana ambazo modeli inaweza kuchagua na mteja anaweza
kuzikagua kabla ya kuziamini. Soma [muhtasari wa somo](../../README.md) kwanza.

## Mahitaji ya awali na usanidi

Tumia Python 3.13.17. Katika saraka hii:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Kwenye macOS/Linux, washa mazingira kwa kutumia `source .venv/bin/activate` badala yake.
`requirements.txt` hufunga MCP SDK 2.3.0 katika toleo maalum, pamoja na Pydantic na matoleo ya `jsonschema`
vipengele inavyotegemea, ili skima zinazozalishwa na heshi katika
`tool_pins.json` zibaki thabiti.

## Endesha

```powershell
python -W error demo.py
python pin_tools.py --check
```

Onyesho linaunganisha kwenye `server.py` na `untrusted_server.py` ndani ya mchakato na kuchapisha
ripoti ya JSON. Linganisha na [matokeo yanayotarajiwa](../../README.md#run-the-lab).
Ukaguzi wa matoleo maalum huchapisha `All 4 tool definitions match their pins.` na kutoka kwa
msimbo 0. Hutoka kwa msimbo 1 ikiwa ufafanuzi wowote wa zana au mpangilio wa zana umebadilika.

Ili kuendesha dawati la maagizo kupitia stdio, kwa mfano kwa kutumia MCP Inspector, tumia:

```powershell
python server.py
```

Ukibadilisha kimakusudi jina, kichwa, maelezo, skima, au vidokezo vya zana kwenye
, kagua ufafanuzi mpya, kisha endesha `python pin_tools.py` ili kuandika upya
`tool_pins.json`.

## Thibitisha

```powershell
python -W error -m unittest -v test_tool_design
```

Tarajia majaribio 37 kufaulu. Mengi yanaunganisha moja kwa moja na seva iliyo ndani ya mchakato. Jaribio moja
huanzisha `server.py` mara mbili kama mchakato mdogo wa stdio ili kuthibitisha kuwa orodha ya zana ni
ileile baada ya kuwasha upya. Jaribio la mtandao huzuia utafutaji wa DNS na miunganisho isiyo ya loopback ya
soketi, na upakuaji wa URL huku likikagua thamani za mbali za `$ref` .

Ikiwa una `pytest` iliyosakinishwa, huendesha kundi hilohilo la majaribio:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->