# Mfano wa wakala wa kivinjari

Tumia CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, na debugpy ya hiari **1.8.22**.
Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Seva hufunga Playwright moja kwa moja badala ya kuanzisha seva ya nje ya
MCP ambayo haijafungwa kwa toleo maalumu.

Hii ndiyo nyenzo saidizi inayoweza kuendeshwa ya [Lab 2](../README.md). Huanzisha seva ya MCP
kwa ukurasa uliowekwa pamoja na mteja anayeita zana yake moja ya kusoma pekee.
Sakinisha Python 3.13.17 kabla ya kutekeleza amri zilizo hapa chini.

## Sakinisha na uendeshe

Kutoka kwenye saraka hii katika PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Chaguo-msingi lisilohitaji vitambulisho hutumia stdio. Huitafuta seva kwa uwazi,
huchapisha itifaki `2026-07-28`, na kurejesha muhtasari wa ukurasa wenye kichwa
`MCP browser lesson` na vichwa vidogo vitatu. Chromium huelekeza
`https://lesson.invalid/`, lakini Playwright hutimiza ombi hilo kutoka
`lesson.html`; kila ombi jingine la mtandao huzuiwa.

Kwa uv, weka `UV_PROJECT_ENVIRONMENT` kwenye njia fupi maalumu
`$env:TEMP\mcp10-browser-uv` kabla ya kusawazisha. Tekeleza amri hizi:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Tazama
[maelezo ya usanidi na mifumo ya moduli](../../README.md#install-and-test-the-complete-module).

## Tumia Streamable HTTP

Katika terminal moja, rudi kwenye saraka ya mfano huu na uweke `$python` kuwa
mkalimani wa mazingira uliyounda. Kwa pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Kwa uv, weka mazingira ya mradi kwenye njia ile ile uliyotumia kwa `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Anzisha seva:

```powershell
& $python .\browser_server.py http
```

Katika terminal ya pili, rudi kwenye saraka ya mfano huu na uweke `$python` kuwa
mkalimani wa mazingira uliyounda. Kwa pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Kwa uv, weka mazingira ya mradi kwenye njia ile ile uliyotumia kwa `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Kisha anzisha mteja kwa kutumia mojawapo ya mazingira:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` hubadilisha msikilizaji na orodha ya ruhusa ya Host/na Origin kwa pamoja. Sasisha
URL ya mteja pia. Seva hufungamana na loopback pekee; usiweke seva hii ya
mafunzo isiyo na uthibitishaji wazi kwa umma. Isimamishe kwa Ctrl+C ukimaliza.

## Hitimisho la hiari kwa kutumia Microsoft Foundry

Tumia deployment iliyopo inayoweza kutumia zana. Endpoint lazima iwe URL ya msingi ya rasilimali ya HTTPS,
si URL ya mradi au URL ambayo tayari inaishia kwa `/openai/v1/`.
Weka vitambulisho kwenye terminal yako au kidhibiti siri kilichoidhinishwa, kamwe kwenye
msimbo wa chanzo. Kwa mfano:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Hii huwezesha hitimisho linalolipiwa. Mteja huita
[API ya v1 chat-completions](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
kwa jina la deployment yako, simu zisizosawazishwa, bila majaribio ya kiotomatiki ya hitimisho tena,
na mzunguko wa zana wenye kikomo. Haitumii MCP Sampling au endpoint ya GitHub Models iliyostaafishwa.
Ripoti hitilafu za mtoa huduma badala ya kubadilisha vitambulisho vinavyokosekana
au deployments zisizopatikana kwa modeli iliyowekwa moja kwa moja.

## Kagua, tatua hitilafu na ujaribu

Tumia [maelekezo ya pamoja ya Inspector](../../inspector/README.md) pamoja na
`browser_server.py stdio` au endpoint ya HTTP. Ita `inspect_lesson_page`
kwa kutumia `{}`. Kukosekana kwa Chromium husababisha hitilafu ya zana: endesha amri ya kusakinisha kivinjari badala ya kudhani kivinjari cha mfumo kinaoana.
Kukosekana kwa Chromium husababisha hitilafu ya zana: endesha amri ya kusakinisha kivinjari badala ya kudhani kivinjari cha mfumo kinaoana.

Kwa kutumia breakpoints za Python, chagua mazingira haya pepe katika VS Code na
uzindue hati kupitia Python Debugger, au endesha:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Ambatisha kitatuzi kwenye port 5678 na uunganishe mteja kando.
Wasifu wa utatuzi wa Toolkit uliosanidiwa mapema haujajumuishwa.

Kwa majaribio yote, tengeneza [mazingira ya uthibitishaji kwenye mzizi wa moduli](../../README.md#install-and-test-the-complete-module),
kisha endesha kutoka kwenye saraka ya moduli:

```powershell
& $python -m pytest -q tests
```

Hii hufunika utekelezaji halisi wa kivinjari, ugunduzi wa stdio wa kisasa/wa HTTP na metadata ya waya,
ujumbe wa zana za mtoa huduma wenye aina, na miito batili ya mtoa huduma. Hitimisho la moja kwa moja la
Foundry na seva pangishi za kuona zinahitaji uthibitishaji shirikishi tofauti.

## Utatuzi wa matatizo

- Ikiwa zana ya kivinjari itaripoti kuwa Chromium haipo, endesha
  `& $python -m playwright install chromium` katika mazingira yale yale.
- Ikiwa HTTP itashindwa kuunganisha, anzisha seva kwanza, kagua URL na port,
  na usimamishe seva nyingine yoyote inayotumia port hiyo.
- Ikiwa `server/discover` itazidi muda wa kusubiri, kagua toleo la Python lililochaguliwa na
  mazingira na utafute hitilafu za seva. Muda wa kusubiri kuisha humaanisha ugunduzi haukukamilika;
  usiuchukulie kama utekelezaji uliofanikiwa au kutumia kimyakimya
  itifaki ya zamani. Ikiwa stdio bado haipatikani, jaribu hatua za ndani za
  [Streamable HTTP](#use-streamable-http) badala yake.
- Ikiwa `--model` itaripoti kuwa vigezo vya mazingira havipo, weka thamani tatu za
  `AZURE_OPENAI_...` zilizoelezwa hapo juu. Kagua ufikiaji wa deployment na
  maelezo ya hitilafu ya mtoa huduma badala ya kuweka vitambulisho kwenye faili za msimbo.

Rudi kwenye [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->