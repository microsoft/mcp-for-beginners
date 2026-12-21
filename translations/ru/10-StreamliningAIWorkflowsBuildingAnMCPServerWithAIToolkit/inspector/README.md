# Проверка серверов практикума

Этот урок ориентирован на [спецификацию MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector — необязательный клиент для просмотра и вызова
возможностей сервера. Используйте его в [лабораторных работах 2–4](../README.md#learning-path) после
установки окружения Python модуля. Вам понадобятся Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git и доступ к исходному репозиторию и npm.
Не включайте Inspector в зависимости среды выполнения серверов Python.
В этой процедуре используется официальный исходный код с неизменяемой ревизией
`20660ba5501e9a2637f46301782fdb4c595cad7e`, помеченной тегом `2.18.0`.

Эта сборка из исходного кода позволяет не зависеть от доступности соответствующего
пакета Inspector в реестре. Если проверка зависимостей или установка завершится ошибкой, устраните
проблему, прежде чем продолжить, вместо того чтобы использовать более старую версию Inspector.

## Сборка официального CLI

Выполните команды в PowerShell из каталога Module 10. Если путь к вашей копии репозитория в Windows
приближается к ограничению максимальной длины, используйте более короткий путь:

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

Ожидается `2.18.0`. Ревизия исходного кода остается неизменной. Явные локальные
переопределения зависимостей сохраняют привязку практикума к неизменяемому официальному исходному коду cross-spawn
7.1.1 и фиксированной версии shell-quote, а также обновляют minimatch. Обновление lock-файла с ограниченной областью действия
фиксирует целостность их артефактов перед `npm ci`; сохраните
полученный локальный lock-файл. При установке скрипты жизненного цикла не запускаются; сборка является
отдельным проверенным шагом. Не запускайте `npm audit fix` и не ослабляйте проверки целостности
ради успешного завершения настройки. Если аудит завершился ошибкой или недоступен, требуется проверка, а не заявление об отсутствии проблем.
Используйте одобренный реестр npm, если официальный реестр
недоступен.

## Проверка всех трех лабораторных работ через stdio

Задайте для `$python` значение из [окружения для проверки модуля](../README.md#install-and-test-the-complete-module).
Выполняйте команды из Module 10, а не из этого каталога `inspector` с документацией:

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

Для современной эпохи используется `server/discover`, а не `initialize`. В результате браузера
должно присутствовать `MCP browser lesson`, а результат погоды должен указывать,
что данные о погоде в Сиэтле синтетические. Inspector нормализует результаты CLI и может опускать из протокольной оболочки
`resultType: "complete"`; тесты с реальным SDK проверяют это поле в исходном виде. Пример
Git/редактора
намеренно выводит список инструментов, не разрешая действий с побочными эффектами. Его
[изолированные тесты](../lab4/code/github_mcp_server/README.md#debug-and-test)
проверяют фактическое клонирование временного тестового репозитория и фиксируют запуск редактора.

## Проверка Streamable HTTP

Запускайте серверы по одному с помощью указанной в документации команды `http` . В другом
терминале вернитесь в Module 10, снова задайте `$inspector` и `$modern` , а затем
выполните:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Повторите для серверов браузера, погоды и Git/редактора. Останавливайте каждый сервер
перед повторным использованием его порта. Изучите заголовки маршрутизации и метаданные в
[HTTP-тестах с реальным SDK](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); сам по себе ответ HTTP 200
не подтверждает соответствие протоколу.

## Необязательный веб-интерфейс и визуальная отладка

Приведенная выше сборка только с CLI не включает веб-интерфейс или программу запуска. Чтобы собрать их
из того же проверенного исходного кода, установите их подпроекты и запустите
скрипты сборки исходного проекта:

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

Откройте полный локальный URL, выведенный Inspector, включая токен, если он есть. Не раскрывайте
токен и не предоставляйте доступ к прокси посторонним, подключитесь к
конечной точке loopback, выведите список возможностей и вызовите тестовый инструмент. Не отключайте
аутентификацию Inspector и не предоставляйте публичный доступ к прокси.

Переопределения для веб-интерфейса не зависят от корневых переопределений, поскольку npm рассматривает
этот каталог как отдельный проект. Если необязательный интерфейс недоступен,
используйте приведенные выше команды CLI. По завершении остановите программу запуска и сервер.

## Устранение неполадок

- Если ревизия исходного кода отличается, остановитесь и проверьте тег и источник в сети.
- Если установка или аудит завершились ошибкой, изучите сообщение об ошибке зависимости
  или реестра; не обходите проверки.
- Если клиент не может подключиться по HTTP, убедитесь, что сервер запущен по
  указанному URL и что порт не занят другим процессом.

Вернитесь к [лабораторной работе 2](../lab2/README.md), [лабораторной работе 3](../lab3/README.md)или
[лабораторной работе 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->