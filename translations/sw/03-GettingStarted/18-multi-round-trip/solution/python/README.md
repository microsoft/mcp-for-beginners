# Ingizo la kwenda na kurudi mara nyingi katika Python

Somo hili linalenga [maelezo ya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jifunze kurudisha `input_required`, kulinda hali, kupata uamuzi wa mtumiaji, na
kujaribu tena kwa mwangwi sahihi wa hali. Soma
[utambulisho wa somo na mipaka ya kurudia](../../README.md#protect-continuation-state).

## Masharti ya awali na usanidi

Tumia Python 3.13.17. Katika saraka hii:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Kwenye macOS/Linux, washa kwa kutumia `source .venv/bin/activate` badala yake.
Matoleo yaliyobainishwa ni MCP SDK 2.3.0, Uvicorn 0.54.0, na httpx2 2.17.0.
Toleo la chini linalotumika la SDK ni 2.0.0; mfano huu unatumia toleo jipya zaidi lililolengwa na hifadhi ya msimbo.

## Endesha

```powershell
python -W error client.py
```

Tarajia `input_required: original request has ended`. Andika `brief` unapoombwa, kisha tarajia
unapoombwa, kisha tarajia `complete: brief note about MCP`Rudia kwa kutumia `decline`
au `cancel`; tarajia kutoona dokezo. Mteja hatoi idhini kiotomatiki kamwe.

Kwa HTTP, iache seva hii ikiendelea kufanya kazi:

```powershell
python -W error server.py --http
```

Katika kituo kingine chenye mazingira yaleyale:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Mwingiliano ni uleule. Simamisha seva kwa Ctrl+C.

## Tekeleza maabara ya modi ya URL

`url_server.py` hutoa `demo_forecast`, ambayo hukusanya ufunguo wa API wa kubuniwa kwenye ukurasa wake wa loopback.
Ukurasa wake wa loopback. `url_client.py` huonyesha URL halisi na kuuliza kabla ya
kufungua kivinjari, haifungui URL yenyewe kamwe, na hujaribu tena mwito wa awali ili kupata matokeo. Soma
mwongozo wa somo
[mwongozo wa somo](../../README.md#ask-in-the-browser-without-exposing-credentials)
kwanza.

```powershell
python -W error url_client.py
```

Andika `open`, ingia kwenye ukurasa kama `local-process`, weka ufunguo kama
`demo-key-12345`, kisha ubonyeze Enter kwenye kituo. Tarajia
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Andika `decline` badala yake ili kuona
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Ongeza `--no-browser` ili kuchapisha URL badala ya kufungua kivinjari.

Kwa HTTP, iache `python -W error url_server.py --http` ikiendelea kufanya kazi, kisha endesha:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Ingia kwenye ukurasa kama `local-alice`, utambulisho unaotumwa na mteja huyu.

Wateja wote wawili hukataa `resultType` wasiyoitambua badala ya kuichukulia
kuwa imekamilika; tazama
[Kagua resultType kabla ya kuchukua hatua](../../README.md#check-resulttype-before-you-act).

## Thibitisha

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Tarajia majaribio matano ya itifaki kufaulu, `Ran 27 tests` kwa kutumia `OK` kwa modi ya URL ya
na `resultType` majaribio, pamoja na zana ya `preview_note` zana.
Majaribio huanzisha na kusimamisha seva zao zenyewe na kusubiri kila seva ya HTTP ijibu kabla ya kuanza.
Inspector hukagua ugunduzi; majaribio ya mteja wa SDK hukagua mzunguko mzima wa kwenda na kurudi.
Tazama [misimbo chanzo ya API na ushahidi](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->