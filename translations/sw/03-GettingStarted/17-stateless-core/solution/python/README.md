# Kiini kisicho na hali katika Python

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jifunze ugunduzi, metadata ya kila mwito, vishikio vilivyo wazi, na
uidhinishaji kati ya nakala. Soma [somo na onyo kuhusu utambulisho wa matumizi ya ndani pekee](../../README.md)
kabla ya kuendesha hali ya HTTP.

## Mahitaji ya awali na usanidi

Tumia Python 3.13.17. Katika saraka hii, unda na uwashe mazingira pepe,
kisha usakinishe matoleo yaliyobainishwa haswa:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Kwenye macOS/Linux, washa kwa kutumia `source .venv/bin/activate` badala yake.
Matoleo yaliyobainishwa ni MCP SDK 2.3.0, Uvicorn 0.54.0, na httpx2 2.17.0.
Kiwango cha chini cha usaidizi wa SDK ni 2.0.0; 2.3.0 ndilo toleo linalolengwa na hazina.

## Endesha

```powershell
python -W error client.py
```

Tarajia ugunduzi wa `2026-07-28`, kukataliwa kwa
toleo (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`, na
`Documents: guide`. Miito yote miwili ya STDIO huripoti nakala `stdio`.

Kwa HTTP, iache seva hii ikiendelea kufanya kazi:

```powershell
python -W error server.py --http
```

Katika kituo kingine cha terminal chenye mazingira sawa:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Tarajia nakala tofauti za uundaji na uendelezaji, pamoja na `Documents: guide`.
Simamisha seva kwa Ctrl+C.

Lango hupitisha vipande vya jibu mara moja, ikijumuisha uthibitisho wa
usajili. Ni `subscriptions/listen` haina muda wa kusubiri usomaji; miito ya kawaida ya
huendelea kutumia muda wa kusubiri wa sekunde tano kwa seva ya juu. Hufunga jibu la seva ya juu
mtiririko wa upande wa chini unapoisha. Tazama [somo la 3.19](../../../19-subscriptions/README.md)
kwa matukio ya mabadiliko na kusikiliza tena; katalogi ya kikapu hiki haibadiliki.
Toleo dhahiri la seva hutoa metadata inayopendekezwa ya utambulisho wa jibu
Metadata hiyo ya utambulisho haichukui kamwe nafasi ya kitambulisho cha kufundishia.

## Thibitisha

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Tarajia majaribio matano kufaulu na zana mbili kuorodheshwa. Majaribio hayo huanzisha na kusimamisha seva zao
zenyewe. Asili ya API na mipaka ya ushahidi imefafanuliwa katika [somo](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->