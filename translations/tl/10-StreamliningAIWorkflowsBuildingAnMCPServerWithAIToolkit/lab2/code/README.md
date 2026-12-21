# Halimbawa ng browser agent

Gamitin ang CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, at opsyonal na debugpy **1.8.22**.
Tinatarget ng araling ito ang [Espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Direktang binabalutan ng server ang Playwright sa halip na magpatakbo ng hindi naka-pin na panlabas na
MCP server.

Ito ang maisasagawang kasamang halimbawa para sa [Lab 2](../README.md). Nagpapatakbo ito ng MCP
server para sa kasamang pahina at client na tumatawag sa iisang read-only na tool nito.
I-install ang Python 3.13.17 bago patakbuhin ang mga command sa ibaba.

## Mag-install at magpatakbo

Mula sa direktoryong ito sa PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Gumagamit ng stdio ang default na walang kredensyal. Tahasan nitong tinutuklas ang server,
inii-print ang protocol `2026-07-28`, at nagbabalik ng buod ng pahina na may pamagat
`MCP browser lesson` at tatlong heading. Nagna-navigate ang Chromium
`https://lesson.invalid/`, pero tinutupad ng Playwright ang kahilingang iyon mula sa
`lesson.html`; ina-abort ang lahat ng iba pang kahilingan sa network.

Para sa uv, itakda ang `UV_PROJECT_ENVIRONMENT` sa maikli at nakalaang path
`$env:TEMP\mcp10-browser-uv` bago magsagawa ng sync. Patakbuhin ang mga command na ito:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Tingnan ang
[mga tala ng module tungkol sa setup at mga platform](../../README.md#install-and-test-the-complete-module).

## Gumamit ng Streamable HTTP

Sa isang terminal, bumalik sa direktoryo ng halimbawang ito at itakda ang `$python` sa
interpreter para sa environment na ginawa mo. Para sa pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Para sa uv, itakda ang project environment sa parehong path na ginamit mo para sa `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Simulan ang server:

```powershell
& $python .\browser_server.py http
```

Sa pangalawang terminal, bumalik sa direktoryo ng halimbawang ito at itakda ang `$python` sa
interpreter para sa environment na ginawa mo. Para sa pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Para sa uv, itakda ang project environment sa parehong path na ginamit mo para sa `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Pagkatapos, simulan ang client gamit ang alinman sa mga environment:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` sabay na binabago ang listener at ang allowlist ng Host/at Origin. I-update rin ang
URL ng client. Nagb-bind lang ang server sa loopback; huwag ilantad sa publiko ang
teaching server na ito na walang authentication. Ihinto ito gamit ang Ctrl+C kapag tapos na.

## Opsyonal na inference gamit ang Microsoft Foundry

Gumamit ng umiiral na deployment na may kakayahang gumamit ng mga tool. Dapat HTTPS ang endpoint
resource base URL, hindi project URL o URL na nagtatapos na sa `/openai/v1/`.
Itakda ang mga kredensyal sa terminal mo o sa aprubadong secret manager, hindi kailanman sa source
control. Halimbawa:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Pinipili nito ang bayad na inference. Tinatawag ng client ang
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
gamit ang pangalan ng deployment mo, mga asynchronous na tawag, walang awtomatikong muling pagsubok sa inference,
at limitadong loop ng tool. Hindi nito ginagamit ang MCP Sampling o ang hindi na ginagamit na endpoint ng GitHub Models.
Iulat ang mga error ng provider sa halip na palitan ng hardcoded na modelo ang nawawalang mga kredensyal
o mga deployment na hindi available.

## Siyasatin, i-debug, at subukan

Gamitin ang [mga tagubilin para sa pinagsasaluhang Inspector](../../inspector/README.md) kasama ang
`browser_server.py stdio` o ang HTTP endpoint. Tawagin ang `inspect_lesson_page`
gamit ang `{}`. Kapag walang Chromium, magkakaroon ng tool error: patakbuhin ang command para i-install ang browser
sa halip na ipagpalagay na tugma ang isang system browser.

Para sa mga Python breakpoint, piliin ang virtual environment na ito sa VS Code at
ilunsad ang script gamit ang Python Debugger, o patakbuhin ang:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Ikabit ang debugger sa port 5678 at ikonekta nang hiwalay ang client.
Walang kasamang naka-preconfigure na Toolkit debug profile.

Para sa lahat ng test, gawin ang [validation environment sa root ng module](../../README.md#install-and-test-the-complete-module),
pagkatapos ay patakbuhin mula sa direktoryo ng module:

```powershell
& $python -m pytest -q tests
```

Sinasaklaw nito ang aktuwal na pagpapatakbo ng browser, modernong stdio/pagtuklas sa HTTP at metadata ng wire
, mga naka-type na mensahe ng tool mula sa provider, at mga di-wastong tawag ng provider. Nangangailangan ng hiwalay na interactive na validation ang live na
inference sa Foundry at mga visual host.

## Pag-troubleshoot

- Kung iniulat ng browser tool na nawawala ang Chromium, patakbuhin ang
  `& $python -m playwright install chromium` sa kaparehong environment.
- Kung hindi makakonekta ang HTTP, simulan muna ang server, tiyakin ang URL at port,
  at ihinto ang anumang ibang server na gumagamit sa port na iyon.
- Kung `server/discover` nag-time out, tingnan ang napiling bersyon ng Python at ang
  environment, at hanapin ang mga error ng server. Nangangahulugan ang timeout na hindi
  nakumpleto ang pagtuklas; huwag itong ituring na matagumpay na pagpapatakbo o tahimik na gumamit ng mas lumang
  protocol. Kung hindi pa rin available ang stdio, subukan ang lokal na
  [mga hakbang para sa Streamable HTTP](#use-streamable-http) sa halip.
- Kung `--model` nag-ulat ng nawawalang mga environment variable, itakda ang tatlong
  `AZURE_OPENAI_...` halagang inilarawan sa itaas. Suriin ang access sa deployment at ang
  mga detalye ng error ng provider sa halip na ilagay ang mga kredensyal sa mga source file.

Bumalik sa [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->