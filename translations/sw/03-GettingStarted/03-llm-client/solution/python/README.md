# Unganisha modeli na zana za MCP

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Unganisha modeli na kikokotoo cha MCP cha ndani kupitia mteja wa Python.

## Utajifunza nini

Iruhusu modeli ichague zana na irudishe matokeo yake kwa ajili ya jibu la mwisho.

## Mahitaji ya awali

Tumia CPython **3.13.17**, **mcp==2.3.0**, na **openai==3.44.0**.
Unahitaji mtoa huduma anayooana na OpenAI na modeli iliyosanidiwa.
Kagua [mfano wa mteja wa Python](../../../02-client/solution/python/README.md)
wa ugunduzi na stdio (ingizo na towe la kawaida).

## Sanidi na uendeshe

Kutoka kwenye saraka hii:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Kwenye macOS au Linux, tumia `source .venv/bin/activate` na
`[ -e .env ] || cp .env.example .env`. Hatua ya kunakili huhifadhi faili iliyopo
`.env` faili.
Jaza `OPENAI_BASE_URL`, `OPENAI_API_KEY`, na `OPENAI_MODEL` ndani ya `.env`.
Tumia kituo cha mwisho kinachooana na OpenAI, kama kile cha rasilimali yako ya Azure OpenAI
`https://<resource>.openai.azure.com/openai/v1/`, na jina la modeli uliyosambaza.
Usiwahi kuweka `.env` au kutuma kitambulisho cha mtoa huduma kwa seva ya MCP.
Weka faili hiyo kuwa ya faragha; maombi kwa mtoa huduma yanaweza kutozwa.
Mtoa huduma hupokea kidokezo, maelezo ya zana na matokeo ya zana. Tumia
mifano isiyo na taarifa nyeti na ukague sera za mtoa huduma wako kuhusu utunzaji wa data.

```powershell
python client.py
```

Kagua jina la zana na hoja zinazopendekezwa, kisha ingiza `y` ili kuidhinisha
mwito. Kukataa au ingizo lisiloingiliana huzuia mwito bila kuiita
zana. Mteja huchapisha jibu la mwisho la modeli kwenye `Add 2 to 20`. Jibu sahihi la
hesabu ni `22`, lakini maneno na tabia ya modeli vinaweza kutofautiana.

Mteja huwasha `server.py` kupitia stdio, hugundua seva ya kisasa kwa uwazi,
hutangaza miundo ya zana zake kwa modeli, huomba idhini kabla ya kutekeleza zana iliyochaguliwa ya MCP,
na kurudisha matokeo ya zana kwa mtoa huduma ili kupata jibu la mwisho.
Majina ya zana yasiyojulikana na hoja za JSON zisizo sahihi husababisha hitilafu zilizo wazi.

## Utatuzi wa matatizo

Ikiwa `OPENAI_` kigezo kinachohitajika hakipo, hakikisha kwamba `.env` kimo ndani ya saraka hii
na kina kituo cha mwisho, ufunguo wa API na jina la modeli iliyosambazwa. Ikiwa
mtoa huduma atakataa ombi, hakikisha thamani hizo na upatikanaji wa usambazaji huo
bila kushiriki ufunguo wako.

## Unachojifunza na kuthibitisha

Modeli huchagua zana; mteja wa MCP huiendesha. Muundo wa zana hufafanua
vigezo vyake vya ingizo. Kuhifadhi mwito asilia wa zana wa msaidizi na
`tool_call_id` (kitambulisho kinachounganisha matokeo na mwito) katika mazungumzo ya
mtoa huduma huiwezesha modeli kutumia matokeo badala ya kuyakisia.

Endesha [majaribio ya Python yaliyoshirikiwa](../../../tests/python/README.md) kutoka kwenye
mzizi wa hifadhi. Kiigaji cha mtoa huduma cha nje ya mtandao huomba `add(2, 20)` kupitia
mteja halisi wa SDK na huthibitisha kuwa `22` hurudishwa kwa mtoa huduma.
Uendeshaji halisi wa wingu unahitaji vitambulisho vya mtoa huduma na modeli iliyosambazwa.

Muundo wa chanzo: [mteja rasmi wa SDK](https://py.sdk.modelcontextprotocol.io/client/).

## Jipime uelewa wako

Nani huendesha zana iliyochaguliwa na modeli? Mteja wa MCP huiita seva ya MCP,
kisha hurudisha matokeo kwa modeli.

## Muhtasari

Mteja huendesha zana iliyochaguliwa na modeli na kurudisha matokeo yake kwa modeli.

## Hatua inayofuata

Endelea na [kwa kutumia seva katika VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->