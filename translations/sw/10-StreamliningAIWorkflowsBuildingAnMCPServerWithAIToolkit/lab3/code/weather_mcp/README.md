# Seva ya MCP ya Hali ya Hewa

Jifunze zana, rasilimali na vidokezo vyenye aina maalum.
Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tumia CPython **3.13.17**, SDK ya MCP **2.3.0**, debugpy ya hiari **1.8.22**,
na Inspector ya hiari **2.18.0**. Data ya hali ya hewa ni data tuli inayotabirika,
si utabiri wa moja kwa moja; hakuna akaunti ya nje ya huduma ya hali ya hewa inayohitajika.

Hii ndiyo nyongeza inayoweza kuendeshwa ya [Lab 3](../../README.md). Zana hutekeleza
utafutaji wa hali ya hewa, rasilimali hufafanua data tuli, na kidokezo hutoa
ombi linaloweza kutumiwa tena kwa modeli.

## Sakinisha na uendeshe

Kutoka kwenye saraka hii katika PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Iache seva ikiendelea kufanya kazi. Mwisho wake wa kuunganisha ni `http://127.0.0.1:3001/mcp`.
Badala yake, kwa stdio, endesha `& $python .\src\__init__.py stdio` kupitia kiteja cha MCP
; stdout imetengwa kwa ujumbe wa itifaki. Simamisha seva ya HTTP kwa kutumia
Ctrl+C ukimaliza.

Kwa uv, weka `UV_PROJECT_ENVIRONMENT` kwenye njia fupi maalum kama
`$env:TEMP\mcp10-weather-uv`Ili kutumia utatuzi wa utegemezi uliowekwa kwenye hazina, endesha
`uv sync --frozen --extra dev
--python 3.13.17`, kisha `uv run --frozen python src/__init__.py http`.
Tazama maelezo ya usanidi na jukwaa ya [moduli](../../../README.md#install-and-test-the-complete-module).

## Jaribu uwezo wote

Fuata [usanidi wa pamoja wa Inspector](../../../inspector/README.md) badala ya
kusakinisha kifurushi cha zamani cha utegemezi cha Inspector 2.0. Ni cha hiari na si
sehemu ya vitegemezi vya wakati wa utekelezaji vya seva.

| Operesheni | Ingizo | Matokeo yanayotarajiwa |
| --- | --- | --- |
| `server/discover` | Hakuna hoja | Inajumuisha `2026-07-28` na utambulisho wa seva |
| `tools/list` | Hakuna hoja | `get_weather` pamoja na skima za ingizo na matokeo |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`, na chanzo cha data ya kubuni |
| `resources/read` | `weather://guide` | Hufafanua data tuli |
| `prompts/get` | `weather_report`, Seattle | Tahadhari kuhusu data ya kubuni |

Orodhesha rasilimali na vidokezo kabla ya kuvisoma. Maeneo yasiyo na kitu hutoa
matokeo ya zana yenye `isError: true`; rasilimali ambazo hazipo hutumia hitilafu ya JSON-RPC
`-32602`. SDK hutoa `resultType`zinazohitajika, metadata ya utambulisho, na
vidokezo vya akiba bila kusimba itifaki maalum.

Kwa Agent Builder, ongeza mwenyewe mwisho wa eneo la ndani wa HTTP la Streamable na
uchague deployment yako inayopatikana. Hakuna `.aitk` usanidi au
muunganisho wa kiotomatiki unaotolewa. Wakala mwenyeji wa wingu hawezi kufikia seva ya loopback kwenye kompyuta yako.

## Tatua hitilafu na ujaribu

Simamisha kisikilizaji kilichopo, chagua mazingira haya katika VS Code, kisha uanze:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Ambatisha Python Debugger kwa `127.0.0.1:5678`, weka sehemu ya kusimama ndani ya `get_weather`,
na uunganishe Inspector kivyake. Hakuna wasifu wa uanzishaji wa pamoja uliosanidiwa mapema
. Kwa uthibitishaji wa kiotomatiki, sakinisha mazingira ya majaribio ya
[mzizi wa moduli](../../../README.md#install-and-test-the-complete-module),
kisha endesha kutoka kwenye saraka ya moduli:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Majaribio hufunika zana ya hali ya hewa, rasilimali na kidokezo kupitia SDK halisi.
Utatuzi wa hitilafu kwa picha na miunganisho ya Agent Builder huhitaji ukaguzi shirikishi.

## Sanidi HTTP kwa usalama

Weka `PORT` kabla ya kuanzisha ili kuchagua mlango mwingine, na usasishe URL ya kiteja.
Seva inakubali Host ya loopback inayolingana pekee//Origin. Haina
uthibitishaji: usiichapishe kupitia handaki wala kuifunga kwenye anwani ya umma.
Kwa uidhinishaji wa uzalishaji, TLS, utengaji na ruhusa kwa kila mtumiaji, tazama
maelezo ya [mipaka ya deployment](../../../README.md#connect-and-deploy-safely).

## Utatuzi wa matatizo

- Ikiwa kisikilizaji hakiwezi kuanza kwa sababu mlango 3001 unatumika, simamisha seva nyingine
  au weka `PORT` na usasishe URL ya kiteja chako.
- Ikiwa Inspector haiwezi kuunganisha, hakikisha seva inaendelea kufanya kazi na kwamba
  umechagua HTTP kwa URL ya loopback au stdio kwa amri ya Python.
- Ikiwa zana inaripoti eneo lisilo sahihi, toa mfuatano usio tupu wenye urefu usiozidi
  herufi 120. Rasilimali isiyopatikana ni hitilafu ya itifaki, si data ya hali ya hewa.

Rudi kwenye [Lab 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->