# Проверете сървърите на работилницата

Този урок е насочен към [спецификацията на MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector е незадължителен клиент за изброяване и извикване на
възможностите на сървър. Използвайте го с [лабораторни упражнения 2–4](../README.md#learning-path) след
инсталирането на Python средата на модула. Нужни са ви Inspector, **2.18.0**,
Node.js **26.14.0 LTS**, Git и достъп до хранилището с изходния код и npm.
Дръжте Inspector отделно от зависимостите по време на изпълнение на Python сървърите.
Тази процедура използва официалния изходен код при неизменяемата ревизия
`20660ba5501e9a2637f46301782fdb4c595cad7e`, означена с `2.18.0`.

Тази компилация от изходния код избягва зависимостта от наличността в регистъра на съответния
пакет на Inspector. Ако прегледът или инсталирането на зависимостите се провали, отстранете този
проблем, преди да продължите, вместо да заменяте Inspector с по-стара версия.

## Компилиране на официалния CLI

Изпълнете командите от директорията Module 10 в PowerShell. Ако клонираното хранилище в Windows
се доближава до максималното ограничение за дължина на пътя, използвайте вместо това кратък път за клониране:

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

Очаквайте `2.18.0`. Ревизията на изходния код остава фиксирана. Изричните локални
замени на зависимостите запазват фиксираната версия 7.1.1 на официалния изходен код на cross-spawn за работилницата
и фиксираната версия на shell-quote, както и актуализират minimatch. Ограничената по обхват
актуализация на lock файла записва целостта на артефактите им преди `npm ci`; запазете получения
локален lock файл. Инсталиранията потискат скриптовете за жизнения цикъл; компилацията е
изрична стъпка, подлежаща на преглед. Не изпълнявайте `npm audit fix` и не отслабвайте проверките за цялост
за да премине настройката. Неуспешният или недостъпен одит изисква преглед, а не твърдение, че резултатът е чист.
Използвайте одобрен npm регистър, ако официалният регистър не е
достъпен.

## Изпробвайте и трите лабораторни упражнения чрез stdio

Задайте `$python` на [средата за валидиране на модула](../README.md#install-and-test-the-complete-module).
Изпълнете командите от Module 10, а не от тази `inspector` директория с документацията:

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

Съвременната ера използва `server/discover`, а не `initialize`. Очаквайте резултатът от браузъра
да включва `MCP browser lesson`, а резултатът за времето да посочва
синтетични метеорологични данни за Сиатъл. Inspector нормализира резултатите от CLI и може да пропусне полето
`resultType: "complete"`; тестовете с реалния SDK проверяват това сурово поле. Примерът за
Git/редактор
умишлено изброява инструменти, без да предоставя възможност за странични ефекти. Неговите
[изолирани тестове](../lab4/code/github_mcp_server/README.md#debug-and-test)
проверяват действителното клониране на временен образец и улавят стартирането на редактора.

## Изпробвайте Streamable HTTP

Стартирайте по един сървър, като използвате документираната му `http` команда. В друг
терминал се върнете в Module 10 и задайте `$inspector` и `$modern` отново, а след това
изпълнете:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Повторете за сървърите на браузъра, времето и редактора за/Git. Спрете всеки слушател
преди да използвате повторно неговия порт. Проверете заглавките за маршрутизиране и метаданните в
[HTTP тестовете с реалния SDK](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); сам по себе си HTTP отговор 200
не доказва съответствие с протокола.

## Незадължителен уеб интерфейс и визуално отстраняване на грешки

Компилацията само за CLI по-горе не включва уеб интерфейса или стартовия панел. За да ги компилирате
от същия проверен изходен код, инсталирайте поддиректориите на проектите и изпълнете скриптовете за компилация от upstream:
скриптове:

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

Отворете пълния локален URL адрес, показан от Inspector, включително всички токени. Запазете
токена и проксито в тайна, свържете се с loopback
крайната точка, избройте възможностите и извикайте инструмента за образци. Не изключвайте
удостоверяването на Inspector и не излагайте проксито публично.

Замяната на зависимостите за уеб интерфейса е независима от тази в кореновата директория, защото npm третира
тази директория като отделен проект. Ако незадължителният интерфейс не е наличен,
използвайте командите за CLI по-горе. След приключване спрете стартовия панел и сървъра.

## Отстраняване на проблеми

- Ако ревизията на изходния код се различава, спрете и проверете етикета и мрежовия източник.
- Ако инсталиране или одит се провали, прегледайте съобщената зависимост или грешката на регистъра
  ; не заобикаляйте проверките.
- Ако клиентът не може да се свърже чрез HTTP, проверете дали сървърът работи на показания
  URL адрес и дали друг процес не заема порта.

Върнете се към [лабораторно упражнение 2](../lab2/README.md), [лабораторно упражнение 3](../lab3/README.md), или
[лабораторно упражнение 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->