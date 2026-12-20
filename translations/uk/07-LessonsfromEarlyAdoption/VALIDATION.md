# Докази перевірки модуля 07

**Перевірено:** 2026-12-03. **Обсяг:** англомовне джерело та новий локальний Python
лише зразок під `07-LessonsfromEarlyAdoption` лише. Цей запис не засвідчує
інші модулі, перекладені копії, зовнішні сервери чи розгортання у виробничому середовищі.

## Результат

Замінені сервер Python і клієнт працюють з офіційним
`mcp==2.3.0` пакетом. **Дев’ять інтеграційних тестів пройшли успішно** після відновлення
зафіксованих прямих залежностей у новому середовищі. Вони перевіряють фактичні
підпроцеси stdio та необроблені сучасні запити, а не імітацію SDK.

Три бізнес-сценарії є ілюстративними. Раніше заявлені результати для клієнтів
і запевнення щодо відповідності не були підтверджені доказами у
статтях і були вилучені. Реальні результати клієнтів залишаються **НЕ ПЕРЕВІРЕНИМИ**.

## Докази щодо виявлених проблем і замін

Посилання на джерела нижче зафіксовані на перевіреній базовій версії,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`а не на гілці, що постійно змінюється.

| Виявлена проблема | Початкові докази | Виправлення та докази |
| --- | --- | --- |
| 07-01: Не підтверджені джерелами користувачі та числові результати | [Заява про результат](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) стверджує про зниження витрат на 30% і підвищення узгодженості на 45%; [заява про фінансовий результат](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) стверджує про розгортання на 40% швидше. Ці цифри не супроводжуються дослідженням, атрибуцією клієнта, набором даних чи методикою вимірювання. | **НЕ ПЕРЕВІРЕНО**, не виміряні результати. [README.md](README.md) тепер вказує, що сценарії вигадані, зберігає галузеві уроки та описує, як можна було б виміряти результати. Жодних альтернативних показників продуктивності не заявлено. |
| 07-02: Фрагмент Python не є прикладом для офіційного SDK, який можна запустити | [Початкові імпорти та обробники](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) використовують `modelcontextprotocol.create_server`, `ServerConfig`, а також невизначені обробники програми. У чистому середовищі з офіційним SDK `find_spec("modelcontextprotocol")` успішно `None`; `mcp.server.mcpserver.MCPServer` імпортувалися. | Замінено на [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) і [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), створені на основі [офіційного прикладу реєстрації](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), а також реальними тестами stdio. |
| 07-03: Фрагмент для сфери охорони здоров’я та запевнення щодо відповідності не мають виконуваної основи | [Початковий фрагмент C# фрагмент](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) використовує `MCPHostClient`, `EncryptionLevel.Medical`, а також `HIPAACompliantAuthProvider` без реалізації в проєкті пакета/заявляє про повну відповідність HIPAA. | Замінено виконаним інструментом для синтетичних довідкових даних у сфері охорони здоров’я. Клінічна корисність і відповідність залишаються **НЕ ПЕРЕВІРЕНИМИ**; клінічної чи юридичної оцінки не проводилося. Не стверджується, що вилучений фрагмент було скомпільовано. |
| 07-04: Фрагмент для фінансової сфери не має виконуваної реалізації | [Початковий фрагмент Java](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) посилається на `org.mcp`, `SOCCompliantAccessControl`, а також специфічні для програми постачальники без вихідного коду чи маніфесту збірки. | Замінено обмеженою десятковою арифметикою через MCP. Тести охоплюють відомий результат, нуль/повні ймовірності та відновлення, максимальний ризик, округлення половини цента та некоректне введення. Компіляція старого фрагмента Java **НЕ ПЕРЕВІРЕНА**; у цьому модулі не було повного проєкту Java. |
| 07-05: Реконструйовані приклади Playwright та Azure не є виконуваними реалізаціями видавців | [Початковий код браузера](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) використовує `createServer` з `modelcontextprotocol`; [розділу Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) описує керований хостинг і `mcp.microsoft.com/v1` власний ресурс без реалізації. | Замінено посиланнями на джерела видавців і конкретними межами експерименту. Джерело [Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) вказує на його фактичний пакет. Джерело [Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) розрізняє сервісні інструменти та віддалений хостинг. Жодну із зовнішніх реалізацій не запускали. |
| 07-06: Інструкції з налаштування містять невідповідні пакети та застарілі рекомендації щодо хоста | [Початковий посібник постачальника](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) спрямовує конфігурацію VS Code до `settings.json`; у рядках 278, 319 і 338 вказано застарілі назви пакетів MarkItDown, Playwright і Dev Box. | [Оновлений посібник](microsoft-mcp-servers.md) посилається на актуальні рекомендації щодо хоста та зафіксовані докази видавців. Правильні задокументовані назви: Python `markitdown-mcp`, npm `@playwright/mcp`і назва з каталогу `@microsoft/devbox-mcp`. Встановлення залишається **НЕ ПЕРЕВІРЕНИМ**; не зафіксовані команди встановлення одним натисканням було вилучено, а не замінено непомітно. |
| 07-07: Стара команда Foundry не є актуальною інструкцією для поточної служби | [Початкове налаштування Foundry](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) встановлює експериментальну реалізацію на основі Git. | Повідомлення [видавця](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) прямо позначає цю інформацію як застарілу та скеровує читачів до віддаленої попередньої версії. Посібник тепер зберігає цю відмінність. Доступність попередньої версії та підтримка протоколу залишаються **НЕ ПЕРЕВІРЕНИМИ**. |
| 07-08: Описи зовнішніх серверів перебільшують сумісність і результати | [Початковий огляд](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) стверджує про реальний вплив без вимірювань; [анекдот про браузер](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) стверджує, що створений тест пройшов із першого запуску, але виконуваного артефакту немає. | Для кожної зовнішньої інтеграції тепер чітко вказано **НЕ ПЕРЕВІРЕНУ** межу/виконання протоколу. Описи джерел не є результатами виявлення, сертифікатами безпеки чи доказами виміряного підвищення продуктивності. Посилання на недоступний блог про SQL і непідтверджені анекдоти вилучено. |

Ці висновки стосуються документації та відтворюваності зразків. Цей запис
не оприлюднює приватної інформації про вразливості й не заявляє про проведення вичерпної
оцінки безпеки.

## Джерела та перевірки версій

URL [останньої специфікації](https://modelcontextprotocol.io/specification/latest)
під час цієї перевірки перенаправляв на `2026-07-28.md` версії. У
[журналі змін із версіями](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
визначено запити без збереження стану, виявлення, метадані результатів, поля кешу та
зміни кодів помилок, використані в тестах.

Тег офіційного Python SDK `v2.3.0` було визначено через API посилань Git у GitHub
до коміту `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
У встановленого пакета була версія `2.3.0`. Посилання на джерела щодо реєстрації, підказок,
виявлення та прийняття наведено в [README зразка](samples/python/README.md).
Предметні дані для тестів і формула — це оригінальний навчальний код.

Описи зовнішніх можливостей перевірено за такими джерелами видавців:

| Репозиторій видавця | Переглянута ревізія | Джерело |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Каталог](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) і [README Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Повідомлення про припинення підтримки](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Описи Dev Box, SQL і Microsoft 365 Agents Toolkit приписано
каталогу Microsoft, а не дослідженню їхніх реалізацій.
Не стверджується, що будь-яку з десяти зовнішніх інтеграцій запускали.

## Відтворення локальних перевірок

У PowerShell із кореня репозиторію:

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

Під час зафіксованого запуску віртуальне середовище було розміщено в сховищі артефактів сеансу,
а не додано до репозиторію. У командах використовувався абсолютний шлях до виконуваного файла Python цього
середовища; наведений вище варіант із відносним шляхом —
еквівалентний робочий процес для учасників розробки.

| Перевірка | Зафіксований результат |
| --- | --- |
| Середовище виконання | Windows x64, CPython `3.13.17` |
| Відновлення залежностей у чистому середовищі | Код завершення 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Код завершення 0; `No broken requirements found.` |
| Компіляція Python | Код завершення 0 |
| Pytest | Код завершення 0; `9 passed` |
| Задокументований клієнт | Код завершення 0; нижче наведено зафіксовані поля |
| Перевірка Markdown | Код завершення 0; CLI `0.24.2`, рушій `0.42.2` |

Зафіксовані поля клієнта (фрагмент, а не повний вивід):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Інтеграційні [тести](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) підтверджують:

- Фактичне виявлення засобів сервера з вимкненим кешуванням, а потім типізовані
  перевірки можливостей, інструментів, ресурсів і підказок.
- Обидві теми підтримки та маркери перевірки людиною, фіксований медичний тестовий приклад
  і `"12.00"` очікуваний збиток.
- П’ять граничних фінансових випадків, зокрема нуль/межі повного збитку, максимальний
  ризик і округлення половини вгору на рівні половини цента.
- Явні помилки для невідомих/відсутні аргументи тестового прикладу та чотирнадцять некоректних
  фінансових значень, зокрема нечислові скінченні значення, від’ємні, поза діапазоном,
  із надмірною точністю, неправильного типу, у науковому записі та з кінцевим символом нового рядка.
- JSON-RPC для відсутнього ресурсу `-32602`.
- Повністю задокументований клієнт як окремий процес.
- Виявлення через необроблений stdio та отримання списків **без ініціалізації**, обов’язкові поля результату
  та кешу, метадані ідентифікації сервера й непідтримуваної версії `-32022`.

Необроблені запити не залежать від серіалізації високорівневого клієнта.
Це не є вичерпним тестуванням відповідності протоколу.

## Незалежна перевірка за допомогою Inspector CLI

2026-12-03 офіційна CLI Inspector повідомила версію `2.17.0` і
успішно показала список інструментів нового сервера та викликала їх у **сучасному** режимі.
Версію лише для читання у вихідному коді перевірено на
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js повідомив версію `v26.14.0`. Це свідчить про роботу CLI, **зібраної з вихідного коду,**,
а не опублікованого пакета npm, інтерфейсу браузера чи аудиту дерева коду Inspector.

Обидва виклики завершилися з кодом 0. `tools/list` повернув три інструменти:
`lookup_support_article`, `get_training_case`, і `estimate_demo_expected_loss`.
Виклик `estimate_demo_expected_loss` повернув `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, і `formula_version="demo-el-v1"`.

Наведені нижче команди використовують те саме середовище Python, що й вище. Задайте `$node` як
виконуваний файл Node, `$inspector` як
`clients\cli\build\index.js`зі збірки з вихідного коду, а `$artifacts` як наявний приватний тимчасовий
каталог, що містить `inspector-client.json` із `{}`. Конфігурація та стан залишаються
у цьому тимчасовому каталозі, а не в конфігурації Inspector іншого користувача.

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

`--tool-args-json` зберігає десяткові вхідні значення як рядки, а не покладається на
перетворення/значень. Кожна команда запускає окремий серверний процес stdio.
Під час зафіксованого запуску повні файли JSON із результатами та відповідні
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, а також
`module07-inspector-loss.stderr.log` було збережено у сховищі артефактів сеансу. Розібрані
результати перевірено: у них рівно три інструменти й успішний синтетичний
результат очікуваного збитку `"12.00"`.

Це додає докази перевірки локального сервера ще одним клієнтом. Це не перевіряє
зовнішні інтеграції, HTTP, робочі процеси інтерфейсу користувача чи повну відповідність протоколу.

## Обмеження та подальша перевірка

**НЕ ПЕРЕВІРЕНО:** Транспорт HTTP і заголовки, віддалена авторизація OAuth/та хмарне
розгортання, робочі процеси браузера, інтеграції з базами даних/електронних медичних записів, виклики постачальників,
клінічна ефективність, валідність моделі ризику, відповідність вимогам, ревізії зовнішніх серверів,
виконання не у Windows і версії середовища виконання, відмінні від CPython
`3.13.17`. Локальні тести на тестових даних цього не вимагали й не перевіряли.

Версії прямих залежностей зафіксовано, але це не повний транзитивний lock-файл.
Для підтвердження майбутньої доступності пакетів і відновлення в новому середовищі знадобляться нові докази.
Успішне проходження цих перевірок не підтверджує майбутню актуальність чи безпечність.

Контракт перевірки складається з `requirements-test.txt`, команди pytest
вище та задокументованої команди клієнта. Його передано
відповідальному за кореневий CI; зміни лише цього модуля не змінюють кореневі робочі процеси
й не стверджують, що ці робочі процеси запускалися.

Зміни англомовного тексту, що потребують звичайного автоматизованого повторного перекладу:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, і
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Файли в `translations/` чи `translated_images/` не змінювалися.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->