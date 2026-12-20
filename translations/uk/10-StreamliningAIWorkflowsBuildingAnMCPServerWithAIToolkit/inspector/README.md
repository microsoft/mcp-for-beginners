# Перевірка серверів практикуму

Цей урок відповідає [специфікації MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector — необов’язковий клієнт для перегляду та виклику
можливостей сервера. Використовуйте його в [лабораторних роботах 2–4](../README.md#learning-path) після
встановлення середовища Python модуля. Для Inspector потрібні **2.18.0**,
Node.js **26.14.0 LTS**, Git і доступ до вихідного репозиторію та npm.
Не додавайте Inspector до залежностей середовища виконання серверів Python.
У цій процедурі використовується офіційний вихідний код із незмінною ревізією
`20660ba5501e9a2637f46301782fdb4c595cad7e`, позначеною тегом `2.18.0`.

Ця збірка з вихідного коду не залежить від доступності в реєстрі відповідної
версії пакета Inspector. Якщо перевірка залежностей або встановлення завершиться помилкою, усуньте цю
проблему, перш ніж продовжувати, замість того щоб підміняти Inspector старішою версією.

## Збірка офіційного CLI

Виконуйте команди з каталогу Module 10 у PowerShell. Якщо шлях до вашої копії репозиторію у Windows
наближається до максимальної довжини шляху, використайте коротший шлях до копії:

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

Очікуйте `2.18.0`. Ревізія вихідного коду залишається незмінною. Явні локальні
перевизначення залежностей зберігають незмінну офіційну фіксовану версію cross-spawn для практикуму
7.1.1 і фіксовану версію shell-quote, а також оновлюють minimatch. Цільове
оновлення lock-файла фіксує цілісність артефактів перед `npm ci`; збережіть
отриманий локальний lock-файл. Під час встановлення сценарії життєвого циклу вимикаються; збірка є
окремим перевіреним кроком. Не запускайте `npm audit fix` і не послаблюйте перевірки цілісності
заради успішного налаштування. Невдалий або недоступний аудит потребує перевірки, а не безпідставного
твердження про успішний результат. Використовуйте затверджений реєстр npm, якщо офіційний реєстр недоступний
.

## Перевірка всіх трьох лабораторних робіт через stdio

Задайте `$python` для [середовища перевірки модуля](../README.md#install-and-test-the-complete-module).
Запускайте з Module 10, а не з цього `inspector` каталогу документації:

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

У сучасній версії використовується `server/discover`, а не `initialize`. Очікуйте, що результат браузера
міститиме `MCP browser lesson`, а результат погоди вказуватиме на
синтетичну погоду для Сіетла. Inspector нормалізує результати CLI і може опускати поле
`resultType: "complete"`; тести реального SDK перевіряють це необроблене поле. У
Git/прикладі редактора
навмисно наведено інструменти без надання їм права виконувати побічні ефекти. Його
[ізольовані тести](../lab4/code/github_mcp_server/README.md#debug-and-test)
перевіряють фактичне клонування тимчасового тестового проєкту та фіксують запуск редактора.

## Перевірка Streamable HTTP

Запускайте по одному серверу, використовуючи задокументовану `http` команду. В іншому
терміналі поверніться до Module 10 і задайте `$inspector` і `$modern` ще раз, а потім
виконайте:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Повторіть для серверів браузера, погоди та/редактора Git. Зупиняйте кожен слухач
перед повторним використанням його порту. Перевірте заголовки маршрутизації та метадані в
[HTTP-тестах реального SDK](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); сама по собі відповідь HTTP 200
не підтверджує відповідність протоколу.

## Необов’язковий вебінтерфейс і візуальне налагодження

Збірка лише CLI, описана вище, не містить вебінтерфейсу чи засобу запуску. Щоб зібрати їх
із того самого перевіреного вихідного коду, установіть підпроєкти та запустіть сценарії збірки
проєкту-джерела:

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

Відкрийте повну локальну URL-адресу, яку вивів Inspector, разом із будь-яким токеном. Зберігайте
токен і проксі приватними, підключайтеся до кінцевої точки loopback
перелічіть можливості та викличте інструмент тестового стенда. Не вимикайте
автентифікацію Inspector і не відкривайте проксі для публічного доступу.

Перевизначення для вебінтерфейсу не залежать від кореневих перевизначень, оскільки npm розглядає
цей каталог як окремий проєкт. Якщо додатковий інтерфейс недоступний,
скористайтеся наведеними вище командами CLI. Після завершення зупиніть засіб запуску та сервер.

## Усунення несправностей

- Якщо ревізія вихідного коду відрізняється, зупиніться та перевірте тег і мережеве джерело.
- Якщо встановлення або аудит завершиться помилкою, перевірте повідомлення про залежність чи
  помилку реєстру; не обходьте перевірки.
- Якщо клієнт не може підключитися через HTTP, переконайтеся, що сервер запущено за адресою
  URL, яку показано, і що жоден інший процес не використовує цей порт.

Поверніться до [лабораторної роботи 2](../lab2/README.md), [лабораторної роботи 3](../lab3/README.md)або
[лабораторної роботи 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->