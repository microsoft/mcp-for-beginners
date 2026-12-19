# Свидетельства проверки модуля 07

**Проверено:** 2026-12-03. **Область:** англоязычный исходный код и новый локальный Python
пример только под `07-LessonsfromEarlyAdoption` . Эта запись не подтверждает
другие модули, переведённые копии, внешние серверы или развёртывания в рабочей среде.

## Результат

Заменяющие сервер Python и клиент работают с официальным
`mcp==2.3.0` пакетом. **Девять интеграционных тестов пройдены** после восстановления
зафиксированных прямых зависимостей в чистом окружении. Тесты проверяют реальные
подпроцессы stdio и необработанные современные запросы, а не имитацию SDK.

Три бизнес-сценария носят иллюстративный характер. Ранее заявленные результаты для клиентов
и заверения в соответствии требованиям не подтверждались свидетельствами в
статьях и были удалены. Реальные результаты для клиентов остаются **НЕ ПРОВЕРЕНЫ**.

## Свидетельства по выводам и заменам

Ссылки на исходные материалы ниже зафиксированы на проверенной базовой версии,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`а не на изменяющейся ветке.

| Вывод | Исходные свидетельства | Решение и подтверждающие материалы |
| --- | --- | --- |
| 07-01: неподтверждённые сведения о внедрении и численные результаты | [Заявление о результате](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) утверждает снижение затрат на 30% и повышение согласованности на 45%; [финансовый результат](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) утверждает, что развёртывание выполняется на 40% быстрее. Для этих цифр не указаны исследование, клиент, набор данных или метод измерения. | **НЕ ПРОВЕРЕНО**, это не измеренные результаты. [README.md](README.md) теперь поясняет, что сценарии вымышлены, сохраняет их отраслевую ценность и описывает, как можно было бы измерить результаты. Альтернативные показатели производительности не приводятся. |
| 07-02: фрагмент Python не является работающим примером с официальным SDK | [Исходные импорты и обработчики](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) используют `modelcontextprotocol.create_server`, `ServerConfig`, а также неопределённые обработчики приложения. В чистом окружении с официальным SDK `find_spec("modelcontextprotocol")` успешно импортировался `None`; `mcp.server.mcpserver.MCPServer` . Заменено на | реализации в [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) и [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), основанные на [официальном примере регистрации](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), а также на реальные тесты stdio. |
| 07-03: фрагмент для здравоохранения и заверение о соответствии требованиям не имеют работающей основы | [Исходный фрагмент C# использует](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) и `MCPHostClient`, `EncryptionLevel.Medical`, а также `HIPAACompliantAuthProvider` без реализации проекта с пакетом, после чего заявляет о полном соответствии HIPAA./Заменён выполненным инструментом для работы с синтетическими справочными данными в здравоохранении. Клиническая полезность и соответствие требованиям остаются | НЕ ПРОВЕРЕНЫ **клиническая или юридическая оценка не проводилась. Утверждений о компиляции удалённого фрагмента нет.**; 07-04: финансовый фрагмент не имеет работающей реализации |
| Исходный фрагмент Java | [ссылается на](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) и специфичные для приложения поставщики без исходного кода или манифеста сборки. `org.mcp`, `SOCCompliantAccessControl`Заменён ограниченной десятичной арифметикой на основе MCP. Тесты охватывают известный результат, нулевые | полные вероятности и восстановление, максимальную величину риска, округление половины цента и неверные входные данные. Компиляция старого фрагмента Java/НЕ ПРОВЕРЕНА **в этом модуле не было полноценного проекта Java.**; 07-05: реконструированные примеры Playwright и Azure не являются исполняемыми реализациями издателей |
| Исходный код браузера | [использует](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) из раздела `createServer` Azure `modelcontextprotocol`; [описывает размещённый в управляемой среде хостинг и](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) пользовательский ресурс без реализации. `mcp.microsoft.com/v1` Заменено ссылками на исходный код издателей и чёткими границами экспериментов. В | исходном коде Playwright [указан фактический пакет. В](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) исходном коде Azure [различаются сервисные инструменты и удалённый хостинг. Ни одна из внешних реализаций не запускалась.](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) 07-06: в инструкциях по настройке указаны несоответствующие пакеты и устаревшие рекомендации по хостам |
| Исходное руководство поставщика | [направляет к настройке VS Code в](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) ; в строках 278, 319 и 338 указаны устаревшие названия пакетов MarkItDown, Playwright и Dev Box. `settings.json`Переработанное руководство | [ссылается на актуальные рекомендации по хостам и закреплённые свидетельства издателей. Правильные документированные идентификаторы: Python](microsoft-mcp-servers.md) , npm `markitdown-mcp`и указанный в каталоге `@playwright/mcp`. Установка остаётся `@microsoft/devbox-mcp`НЕ ПРОВЕРЕНА **не закреплённые версии команд установки в один клик были удалены, а не заменены незаметно.**; 07-07: старая команда Foundry не отражает актуальные рекомендации по сервису |
| Исходная настройка Foundry | [устанавливает экспериментальную реализацию на основе Git.](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) В | уведомлении издателя [прямо указано, что эта информация устарела, и читателям предлагается удалённая предварительная версия. В руководстве теперь сохраняется это различие. Доступность предварительной версии и поддержка протокола остаются](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) НЕ ПРОВЕРЕНЫ **07-08: описания внешних серверов преувеличивают совместимость и результаты**. |
| В исходном обзоре | [заявлено о влиянии на реальные условия без измерений;](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) в анекдотическом примере с браузером [утверждается, что сгенерированный тест прошёл с первой попытки, хотя исполняемого артефакта нет.](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) Для каждой внешней интеграции теперь явно указана граница | НЕ ПРОВЕРЕННОГО **выполнения по протоколу. Описания исходного кода не являются результатами обнаружения, сертификатами безопасности или подтверждёнными измерениями производительности. Сведения об авторстве недоступного блога SQL и неподтверждённые анекдоты удалены.** Это выводы о документации и воспроизводимости примеров. В этой записи/не публикуются сведения о частных уязвимостях и не заявляется, что была проведена исчерпывающая |

оценка безопасности.
Источники и проверка версий
Ссылка на

## последнюю спецификацию

во время этой проверки перенаправляла на [. В](https://modelcontextprotocol.io/specification/latest)
журнале изменений с версиями `2026-07-28.md` определены использованные в тестах запросы без сохранения состояния, обнаружение, метаданные результатов, поля кеша и изменения кодов ошибок.
[Тег официального Python SDK](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
через API ссылок GitHub разрешился
в коммит

Установленный пакет сообщил версию `v2.3.0` . Ссылки на исходный код регистрации, промптов,
обнаружения и внедрения приведены в `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
README примера `2.3.0`. Отраслевые фикстуры и формула — оригинальный учебный код.
Описания возможностей внешних продуктов сверены со следующими источниками издателей: [Репозиторий издателя](samples/python/README.md).
Проверенная ревизия

Источник

| README.md | Каталог | и |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README Azure](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [README.md](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) README.md [README MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [Уведомление об устаревании](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README.md](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [Описания Dev Box, SQL и Microsoft 365 Agents Toolkit приводятся со ссылкой на](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [каталог Microsoft, а не на результаты изучения их реализаций.](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [Утверждений о запуске какой-либо из десяти внешних интеграций нет.](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Воспроизведение локальных проверок
Из корня репозитория в PowerShell:
В зафиксированном запуске виртуальная среда находилась в хранилище артефактов сеанса

## и не добавлялась в репозиторий. В командах использовался абсолютный путь к исполняемому файлу Python из этой среды; приведённый выше вариант с относительным путём

эквивалентен рабочему процессу участника проекта.

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

Проверка
Наблюдаемый результат
Среда выполнения
Windows x64, CPython

| Восстановление зависимостей в чистой среде | Код завершения 0; |
| --- | --- |
| Компиляция Python | Код завершения 0; `3.13.17` |
| Pytest | Код завершения 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Документированный клиент `No broken requirements found.` |
| Код завершения 0; наблюдаемые поля ниже | Проверка Markdown |
| Код завершения 0; CLI | , движок `9 passed` |
| Наблюдаемые поля клиента | фрагмент, а не полный вывод |
| Интеграционные тесты | подтверждают: `0.24.2`Фактическое обнаружение сервера с отключённым кешированием, а затем типизированные `0.42.2` |

проверки возможностей, инструменты, ресурсы и промпты. (Обе темы поддержки и маркеры проверки человеком, фиксированная медицинская фикстура):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

и результат [ожидаемого убытка.](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) Пять граничных финансовых случаев, в том числе нулевой

- полный предел потерь, максимальная
  величина риска и округление половины вверх при значении в полцента.
- Явные ошибки для неизвестных
  отсутствующих аргументов фикстуры и четырнадцати неверных `"12.00"` финансовых значений, включая не конечные, отрицательные, выходящие за допустимый диапазон,
- с чрезмерной точностью, неверного типа, в научной нотации и с завершающим переводом строки./JSON-RPC для отсутствующего ресурса
  Полный документированный клиент как отдельный процесс.
- Обнаружение и получение списков по необработанному stdio/без инициализации
  обязательные поля результата
  и кеша, метаданные идентификации сервера и неподдерживаемые версии
- Необработанные запросы независимы от сериализации высокоуровневого клиента. `-32602`.
- Это не исчерпывающее тестирование соответствия протоколу.
- Независимая проверка через CLI Inspector **3 декабря 2026 года официальный CLI Inspector сообщил версию**, и
  успешно вывел список инструментов нового сервера и вызвал их в `-32022`.

современном
режиме.

## Проверено, что исходная копия репозитория доступна только для чтения и находится на ревизии

Node.js сообщил версию `2.17.0` . Это свидетельство относится к CLI,
собранному из исходного кода, **а не к опубликованному пакету npm, браузерному интерфейсу или аудиту дерева исходного кода Inspector.** Оба вызова завершились с кодом 0.
вернул три инструмента:
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
и `v26.14.0`Вызов **вернул**,
и

Команды ниже используют ту же среду Python, что и выше. Укажите `tools/list` как
`lookup_support_article`, `get_training_case`исполняемый файл Node, `estimate_demo_expected_loss`.
как `estimate_demo_expected_loss` сборку исходного кода `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, а также `formula_version="demo-el-v1"`.

существующий закрытый `$node` каталог для временных файлов
содержащий `$inspector` и
`clients\cli\build\index.js`. Конфигурация и состояние остаются `$artifacts` в этом временном каталоге, а не в конфигурации Inspector другого пользователя.
сохраняет десятичные входные значения в виде строк, не полагаясь на `inspector-client.json` преобразование `{}`ключа
и значения. Каждая команда запускает собственный процесс сервера stdio.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` В зафиксированном запуске полные JSON-файлы результатов и соответствующие
и/были сохранены в хранилище артефактов сеанса. Разобранные
результаты проверены: ровно три инструмента и успешный синтетический
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`результат ожидаемого убытка, равный
`module07-inspector-loss.stderr.log` Это добавляет свидетельства проверки локального сервера другим клиентом. Проверка не охватывает
внешние интеграции, HTTP, сценарии интерфейса или полное соответствие протоколу.
Ограничения и дальнейшая проверка `"12.00"`.

НЕ ПРОВЕРЕНЫ
транспорт HTTP и заголовки, удалённая

## авторизация OAuth, развёртывание в облаке, сценарии браузера, интеграции с базами данных

**EHR, вызовы поставщиков,:** клиническая эффективность, достоверность модели риска, соответствие требованиям,/редакции внешних серверов, выполнение не в Windows и версии среды выполнения, отличные от CPython
. Ничего из этого не требовалось для локальных тестов фикстур и не проверялось ими./Для зависимостей зафиксированы прямые версии, но не создан полный транзитивный файл блокировки.
Доступность пакетов в будущем и последующее восстановление в чистой среде потребуют новых свидетельств.
Успешное прохождение этих проверок не подтверждает актуальность или безопасность в будущем.
`3.13.17`Контракт проверки состоит из

, приведённой выше команды pytest
и задокументированной команды клиента. Он передан ответственному за корневой CI; это изменение только данного модуля не затрагивает корневые рабочие процессы
и не утверждает, что эти процессы запускались.

Изменения на английском, требующие обычного автоматизированного повторного перевода: `requirements-test.txt`, а также
Файлы в
и
не изменялись.

Пример клиента
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`команда
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
каталог `translations/` и `translated_images/` изменены.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->