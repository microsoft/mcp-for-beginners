# Пример агента за прегледач

Користите CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, и опциони debugpy **1.8.22**.
Ова лекција је намењена [спецификацији MCP-а 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Сервер директно обавија Playwright уместо да покреће непиновани спољни
MCP сервер.

Ово је извршиви пратећи материјал за [Лабораторијску вежбу 2](../README.md). Покреће MCP
сервер за приложену страницу и клијент који позива његов једини алат само за читање.
Инсталирајте Python 3.13.17 пре него што покренете команде у наставку.

## Инсталирање и покретање

Из овог директоријума у PowerShell-у:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Подразумевани режим без акредитива користи stdio. Он изричито открива сервер,
исписује протокол `2026-07-28`и враћа сажетак странице са насловом
`MCP browser lesson` и три наслова. Chromium отвара
`https://lesson.invalid/`, али Playwright испуњава тај захтев из
`lesson.html`; сви остали мрежни захтеви се прекидају.

За uv, поставите `UV_PROJECT_ENVIRONMENT` на кратку наменску путању
`$env:TEMP\mcp10-browser-uv` пре синхронизације. Покрените ове команде:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Погледајте
[напомене о подешавању модула и платформама](../../README.md#install-and-test-the-complete-module).

## Коришћење Streamable HTTP-а

У једном терминалу вратите се у овај директоријум примера и подесите `$python` на
интерпретатор окружења које сте направили. За pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

За uv, поставите окружење пројекта на исту путању коју сте користили за `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Покрените сервер:

```powershell
& $python .\browser_server.py http
```

У другом терминалу вратите се у овај директоријум примера и подесите `$python` на
интерпретатор окружења које сте направили. За pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

За uv, поставите окружење пројекта на исту путању коју сте користили за `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Затим покрените клијента у било ком од та два окружења:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` мења адресу ослушкивања и Host/и листу дозвољених Origin вредности. Ажурирајте
и URL клијента. Сервер се везује само за loopback адресу; немојте јавно излагати овај
неаутентификовани образовни сервер. Зауставите га помоћу Ctrl+C када завршите.

## Опционално извођење закључака помоћу Microsoft Foundry

Користите постојећу имплементацију која подржава алате. Крајња тачка мора бити HTTPS
основни URL ресурса, а не URL пројекта или URL који се већ завршава са `/openai/v1/`.
Подесите акредитиве у терминалу или одобреном менаџеру тајни, никада у изворном
коду. На пример:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Овим се укључује плаћено извођење закључака. Клијент позива
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
са именом ваше имплементације, асинхроним позивима и без аутоматских поновних покушаја извођења закључака,
уз ограничену петљу алата. Не користи MCP Sampling нити повучену GitHub Models
крајњу тачку. Пријавите грешке добављача уместо да недостајуће акредитиве замените
или недоступне имплементације хардкодованим моделом.

## Прегледање, отклањање грешака и тестирање

Користите [заједничка упутства за Inspector](../../inspector/README.md) са
`browser_server.py stdio` или HTTP крајњом тачком. Позовите `inspect_lesson_page`
са `{}`. Ако Chromium недостаје, алат пријављује грешку: покрените команду за инсталацију прегледача
уместо да претпоставите да је системски прегледач компатибилан.

За тачке прекида у Python-у изаберите ово виртуелно окружење у VS Code-у и
покрените скрипту преко Python Debugger-а или покрените:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Прикључите програм за отклањање грешака на порт 5678 и повежите клијента засебно.
Није укључен унапред конфигурисани профил за отклањање грешака у Toolkit-у.

За све тестове направите [окружење за валидацију у корену модула](../../README.md#install-and-test-the-complete-module),
па покрените из директоријума модула:

```powershell
& $python -m pytest -q tests
```

Ово обухвата стварно извршавање у прегледачу, савремени stdio/HTTP откривање и wire
метаподатке, типизиране поруке алата добављача и неважеће позиве добављача. Активно
извођење закључака преко Foundry-ја и визуелни host-ови захтевају засебну интерактивну валидацију.

## Решавање проблема

- Ако алат прегледача пријави да Chromium недостаје, покрените
  `& $python -m playwright install chromium` у истом окружењу.
- Ако HTTP не успе да се повеже, прво покрените сервер, проверите URL и порт,
  и зауставите сваки други сервер који користи тај порт.
- Ако `server/discover` истекне временско ограничење, проверите изабрану верзију Python-а и
  окружење и потражите грешке сервера. Истек времена значи да откривање није
  завршено; не сматрајте то успешним покретањем и немојте неприметно користити старији
  протокол. Ако stdio и даље није доступан, испробајте локалне
  [кораке за Streamable HTTP](#use-streamable-http) уместо тога.
- Ако `--model` пријави да недостају променљиве окружења, подесите три
  `AZURE_OPENAI_...` вредности описане изнад. Проверите приступ имплементацији и
  детаље грешака добављача уместо да уносите акредитиве у изворне датотеке.

Вратите се на [Лабораторијску вежбу 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->