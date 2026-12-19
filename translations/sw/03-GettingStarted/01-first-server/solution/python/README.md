# Seva ya kwanza ya MCP katika Python

Somo hili linalenga [Uainisho wa MCP wa 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Unda seva ya ndani inayotoa zana za hesabu na rasilimali ya salamu.
Seva hutumia ingizo na toleo la kawaida (stdio) kubadilishana
ujumbe wa JSON-RPC na mteja.

## Utajifunza nini

Anzisha seva ya stdio na uunganishe mteja kwenye zana na rasilimali yake.

## Mahitaji ya awali

Tumia CPython **3.13.17** na SDK rasmi ya Python **mcp==2.3.0**.

## Sanidi na uendeshe

Kutoka kwenye saraka hii, unda na uwashe mazingira pepe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Kwenye macOS au Linux, washa kwa kutumia `source .venv/bin/activate` badala yake.
Seva husubiri JSON-RPC kwenye stdin; ni kawaida terminal kutokuwa na shughuli.
Bonyeza Ctrl+C ili kuisimamisha. Ili kujaribu mfano wa mteja, fungua terminal ya pili,
washa mazingira pepe yale yale, na uendeshe kutoka kwenye saraka hii:

```sh
python ../../../02-client/client_example_python.py
```

Mteja huanzisha seva yake yenyewe, huigundua, huita `add` na `subtract`,
na kusoma `greeting://World`. Matokeo yake yanajumuisha majibu `8` na `6` pamoja na
salamu `Hello, World!`. Hutafuta njia ya seva bila kutegemea
saraka yako ya sasa. Simamisha seva ya kwanza kivyake ukimaliza.

## Unachojifunza

`MCPServer` hupata skima za zana kutokana na vidokezo vya aina na kusajili kiolezo cha
rasilimali chenye nguvu. Skima hufafanua ingizo linalotarajiwa la zana; kiolezo cha rasilimali
hujumuisha kigezo, kama vile `{name}` katika `greeting://{name}`. Kidokezo cha aina
kama vile `a: int`, hutangaza aina ya thamani ya Python inayotarajiwa. SDK hushughulikia
ugunduzi, metadata ya ombi (maelezo yanayoambatana na ombi), na hitilafu.
Hakuna adapta maalum ya mtiririko wa itifaki au mchakato wa kupeana mkono wakati wa uanzishaji unaohitajika.

Kutoka kwenye mzizi wa hazina, fuata
[maelekezo ya pamoja ya majaribio ya Python](../../../tests/python/README.md).
Hujaribu seva halisi ya stdio, zana zote mbili, kiolezo cha rasilimali,
hoja batili, orodha zisizobadilika, vidokezo vya akiba, na matoleo yasiyotumika.

Mwelekeo wa msimbo: [hatua za kwanza za SDK rasmi](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Utatuzi wa matatizo

Ikiwa mteja hawezi kuleta `mcp`, washa mazingira ambamo ulisakinisha
mahitaji. Ikiwa seva inaonekana kutokuwa na shughuli, hilo linatarajiwa hadi mteja
utume ombi kupitia stdio.

## Jipime

Je, mfano wa mteja unahitaji seva uliyoanzisha kwenye terminal ya kwanza?
Hapana. Huanzisha mchakato wake wa seva.

## Muhtasari

Seva hutoa zana za hesabu na rasilimali ya salamu kupitia stdio.

## Hatua inayofuata

Endelea na [mteja wako wa kwanza](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->