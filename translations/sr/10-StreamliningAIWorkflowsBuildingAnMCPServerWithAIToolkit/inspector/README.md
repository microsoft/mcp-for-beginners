# Прегледајте сервере радионице

Ова лекција је усмерена на [Спецификацију MCP-а за 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector је опциони клијент за приказивање и позивање
могућности сервера. Користите га уз [Лабораторијским вежбама 2–4](../README.md#learning-path) након
инсталирања Python окружења модула. Потребан вам је Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git и приступ изворном репозиторијуму и npm-у.
Држите Inspector одвојеним од зависности Python сервера потребних за извршавање.
Ова процедура користи званични изворни код на непроменљивој ревизији
`20660ba5501e9a2637f46301782fdb4c595cad7e`, означеној ознаком `2.18.0`.

Ова верзија из изворног кода избегава зависност од доступности одговарајућег пакета Inspector у регистру. Ако провера зависности или инсталација не успе, решите тај
проблем пре него што наставите, уместо да замените Inspector старијом верзијом.
Ова верзија из изворног кода избегава зависност од доступности одговарајућег пакета Inspector у регистру. Ако провера зависности или инсталација не успе, решите тај проблем пре него што наставите, уместо да замените Inspector старијом верзијом.

## Изградите званични CLI

Покрените из директоријума Module 10 у PowerShell-у. Ако се путања до ваше Windows радне копије
приближи максималној дужини путање, користите краћу путању за радну копију:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

Очекујте `2.18.0`. Ревизија изворног кода остаје непромењена. Експлицитне локалне
замене зависности задржавају непроменљиву званичну изворну верзију cross-spawn-а за радионицу
7.1.1 и закључану верзију shell-quote-а, а ажурирају minimatch. Уско ограничено
ажурирање lock датотеке бележи интегритет њихових артефаката пре `npm ci`; задржите
насталу локалну lock датотеку. Инсталације не покрећу скрипте животног циклуса; изградња је
експлицитан корак који треба проверити. Немојте покретати `npm audit fix` нити ублажавати провере интегритета
да бисте подесили окружење. Неуспела или недоступна ревизија захтева проверу, а не тврдњу да је резултат чист.
Користите одобрени npm регистар ако званични регистар није
доступан.

## Испробајте све три лабораторијске вежбе преко stdio-а

Подесите `$python` на [окружење за валидацију модула](../README.md#install-and-test-the-complete-module).
Покрените из Module 10, а не из овог `inspector` директоријума документације:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

У савременом приступу користи се `server/discover`, а не `initialize`. Очекујте да резултат прегледача
садржи `MCP browser lesson`, а да резултат за временске прилике означи
синтетичке временске прилике за Сијетл. Inspector нормализује CLI резултате и може да изостави поље из омотача поруке на жици
`resultType: "complete"`; тестови са правим SDK-ом проверавају то сирово поље. Пример за
Git/уређивач
намерно наводи алате без омогућавања споредних ефеката. Његови
[изоловани тестови](../lab4/code/github_mcp_server/README.md#debug-and-test)
проверавају стварно клонирање привременог пробног пројекта и бележе покретање уређивача.

## Испробајте Streamable HTTP

Покрените по један сервер, користећи његову документовану `http` команду. У другом
терминалу се вратите у Module 10 и поново подесите `$inspector` и `$modern` , па затим
покрените:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Поновите за сервере прегледача, временских прилика и Git/уређивача. Зауставите сваки сервер
пре него што поново употребите његов порт. Проверите заглавља рутирања и метаподатке у
[HTTP тестовима са правим SDK-ом](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); сам HTTP 200 одговор
не доказује усклађеност са протоколом.

## Опциони веб-интерфејс и визуелно отклањање грешака

Горња изградња само CLI-ја не обухвата веб-интерфејс ни покретач. Да бисте их изградили
из истог провереног изворног кода, инсталирајте њихове потпројекте и покрените узводне
скрипте за изградњу:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

Отворите пуну локалну URL адресу коју је исписао Inspector, укључујући и евентуални токен. Чувајте
токен и прокси приватним, повежите се са loopback
крајњом тачком, наведите могућности и позовите пробни алат. Немојте онемогућавати
аутентификацију у Inspector-у нити јавно излагати прокси.

Замене за веб независне су од основних замена јер npm тај директоријум третира
као засебан пројекат. Ако опциони интерфејс није доступан,
користите горње CLI команде. Када завршите, зауставите покретач и сервер.

## Решавање проблема

- Ако се ревизија изворног кода разликује, зауставите се и проверите ознаку и мрежни извор.
- Ако инсталација или ревизија не успе, проверите пријављену зависност или грешку регистра
  ; немојте заобилазити провере.
- Ако клијент не може да се повеже преко HTTP-а, проверите да ли сервер ради на
  приказаној URL адреси и да ли неки други процес заузима порт.

Вратите се на [Лабораторијску вежбу 2](../lab2/README.md), [Лабораторијску вежбу 3](../lab3/README.md), или
[Лабораторијску вежбу 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->