# Проверка на сървърите за практическото занятие

Този урок е съобразен със [спецификацията на MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector е незадължителен клиент за изброяване и извикване на
възможностите на сървъра. Използвайте го с [Лабораторни упражнения 2–4](../README.md#learning-path) след
инсталиране на Python средата на модула. Нужни са ви Inspector, **2.18.0**,
Node.js **26.14.0 LTS**, Git и достъп до хранилището на изходния код и npm.
Дръжте Inspector отделно от зависимостите по време на изпълнение на Python сървърите.
Тази процедура използва официалния изходен код при неизменяемата ревизия
`20660ba5501e9a2637f46301782fdb4c595cad7e`, маркирана с етикет `2.18.0`.

Тази компилация от изходния код избягва зависимостта от наличността в хранилището на съответния
пакет на Inspector. Ако проверката на зависимостите или инсталирането се провали, отстранете този
проблем, преди да продължите, вместо да заменяте с по-стара версия на Inspector.

## Компилиране на официалния CLI

Изпълнете от директорията Module 10 в PowerShell. Ако пътят до работното копие на Windows
се доближава до ограничението за максимална дължина на пътя, използвайте вместо това кратък път за работното копие:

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
замествания на зависимости запазват фиксираната версия на официалния cross-spawn
7.1.1 от изходния код и фиксираната версия на shell-quote, както и актуализират minimatch. Тясно обхванатата
актуализация на lock-файла записва целостта на артефактите им преди `npm ci`; запазете получения
локален lock-файл. При инсталирането скриптовете за жизнения цикъл се потискат; компилацията е
изрична, прегледана стъпка. Не изпълнявайте `npm audit fix` нито отслабвайте проверките за цялост
за да накарате настройката да премине. Неуспешен или недостъпен одит изисква преглед, а не твърдение, че всичко е наред.
Използвайте одобрено npm хранилище, ако официалното хранилище не е
достъпно.

## Изпробване на трите лабораторни упражнения през stdio

Задайте `$python` на [средата за валидиране на модула](../README.md#install-and-test-the-complete-module).
Изпълнете от Module 10, а не от тази `inspector` директория с документацията:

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

В съвременния период използвайте `server/discover`, а не `initialize`. Очаквайте браузърният
резултат да включва `MCP browser lesson`, а резултатът за времето да посочва
синтетично време за Сиатъл. Inspector нормализира резултатите от CLI и може да пропусне полето в обвивката на wire протокола
`resultType: "complete"`; тестовете с реалния SDK проверяват това сурово поле. Примерът с
Git/редактора
умишлено изброява инструменти, без да разрешава странични ефекти. Неговите
[изолирани тестове](../lab4/code/github_mcp_server/README.md#debug-and-test)
проверяват реалното клониране на временен примерен репозиториум и прихващат стартирането на редактора.

## Изпробване на Streamable HTTP

Стартирайте по един сървър, като използвате документираната му `http` команда. В друг
терминал се върнете в Module 10 и задайте `$inspector` и `$modern` отново, след което
изпълнете:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Повторете за сървърите на браузъра, времето и Git/редактора. Спрете всеки слушател
преди да използвате повторно порта му. Проверете заглавките за маршрутизиране и метаданните в
[HTTP тестовете с реалния SDK](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); сам по себе си HTTP отговор 200
не доказва съответствие с протокола.

## Незадължителен уеб интерфейс и визуално отстраняване на грешки

Компилацията само с CLI по-горе не включва уеб интерфейса или стартовия модул. За да ги компилирате
от същия проверен изходен код, инсталирайте зависимостите в техните подпроекти и изпълнете скриптовете за компилация от оригиналния проект:
скриптовете за компилация:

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

Отворете пълния локален URL адрес, изведен от Inspector, включително всеки токен. Пазете
токена и проксито в тайна, свържете се с крайна точка на loopback интерфейса,
избройте възможностите и извикайте инструмента за примерните данни. Не изключвайте
удостоверяването на Inspector и не излагайте проксито публично.

Заместващите зависимости за уеб интерфейса са независими от тези в основната директория, тъй като npm третира
тази директория като отделен проект. Ако незадължителният интерфейс не е наличен,
използвайте командите за CLI по-горе. След приключване спрете стартовия модул и сървъра.

## Отстраняване на проблеми

- Ако ревизията на изходния код е различна, спрете и проверете етикета и източника в мрежата.
- Ако инсталирането или одитът се провали, прегледайте съобщената грешка относно зависимост или хранилище
  ; не заобикаляйте проверките.
- Ако клиентът не може да се свърже по HTTP, проверете дали сървърът работи на
  показания URL адрес и дали друг процес не заема порта.

Върнете се към [Лабораторно упражнение 2](../lab2/README.md), [Лабораторно упражнение 3](../lab3/README.md), или
[Лабораторно упражнение 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->