# Доказателства за валидация на модул 07

**Проверено:** 2026-12-03. **Обхват:** Английският изходен код и новият локален Python
пример само под `07-LessonsfromEarlyAdoption` . Този запис не удостоверява
други модули, преведени копия, външни сървъри или продукционни внедрявания.

## Резултат

Заместващият Python сървър и клиентът работят с официалния
`mcp==2.3.0` пакет. **Девет интеграционни теста преминаха** след възстановяване на
фиксираните директни зависимости в чиста среда. Те използват реални
stdio подпроцеси и сурови съвременни заявки, а не симулиран SDK.

Трите бизнес сценария са илюстративни. Преди това посочените клиентски
резултати и уверения за съответствие не бяха подкрепени с доказателства в
статиите и бяха премахнати. Реалните резултати за клиентите остават **НЕПОТВЪРДЕНИ**.

## Доказателства за констатациите и замените

Връзките към оригиналните източници по-долу са фиксирани към прегледаната базова версия,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, а не към променящ се клон.

| Констатация | Първоначални доказателства | Решение и доказателства |
| --- | --- | --- |
| 07-01: Непотвърдени данни за внедрявания и числови резултати | [Резултат за поддръжката](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) твърдения за намаляване на разходите с 30% и подобряване на последователността с 45%; [финансов резултат](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) твърдения за внедрявания с 40% по-бързи темпове. Тези цифри не са придружени от проучване, посочен клиент, набор от данни или методика за измерване. | **НЕПОТВЪРДЕНО**, не са измерени резултати. [README.md](README.md) сега посочва, че сценариите са измислени, запазва поуките им за съответните области и описва как биха могли да се измерят резултатите. Не се твърдят алтернативни показатели за ефективност. |
| 07-02: Фрагментът на Python не е изпълним пример с официалния SDK | [Първоначалните импорти и обработчици](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) използват `modelcontextprotocol.create_server`, `ServerConfig`, както и недефинирани обработчици на приложението. В чистата среда с официалния SDK `find_spec("modelcontextprotocol")` се `None`; `mcp.server.mcpserver.MCPServer` импортираха успешно. | Заменени с [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) и [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), базирани на [официалния пример за регистрация](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), както и с реални stdio тестове. |
| 07-03: Фрагментът за здравеопазване и уверението за съответствие нямат изпълнима основа | [Оригиналният C# фрагмент](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) използва `MCPHostClient`, `EncryptionLevel.Medical`, и `HIPAACompliantAuthProvider` без реализация на пакетен/проект, след което твърди пълно съответствие с HIPAA. | Заменен е с изпълнен синтетичен инструмент за справка в здравеопазването. Клиничната полезност и съответствието остават **НЕПОТВЪРДЕНИ**; не е извършена клинична или правна оценка. Не се твърди, че премахнатият фрагмент е бил компилиран. |
| 07-04: Финансовият фрагмент няма изпълнима реализация | [Оригиналният Java фрагмент](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) използва `org.mcp`, `SOCCompliantAccessControl`, както и специфични за приложението доставчици без изходен код или манифест за компилация. | Заменен е с ограничена аритметика с десетични числа през MCP. Тестовете обхващат известен резултат, нулева вероятност/за пълна загуба и възстановяване, максимална експозиция, закръгляне на половин цент и невалиден вход. Компилацията на стария Java фрагмент е **НЕПОТВЪРДЕНА**; в този модул не е имало завършен Java проект. |
| 07-05: Възстановените примери за Playwright и Azure не са изпълними реализации на издателя | [Оригиналният код за браузъра](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) използва `createServer` от `modelcontextprotocol`; [раздела за Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) представя управляван хостинг и `mcp.microsoft.com/v1` персонализиран ресурс без реализация. | Заменено е с връзки към източниците на издателите и конкретни граници на експериментите. Източникът за [Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) посочва действителния пакет. Източникът за [Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) прави разграничение между инструменти на услугата и отдалечен хостинг. Нито една от двете външни реализации не е изпълнявана. |
| 07-06: Инструкциите за настройка включват несъответстващи пакети и остарели указания за хост | [Оригиналното ръководство на доставчика](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) насочва конфигурацията на VS Code към `settings.json`; на редове 278, 319 и 338 са включени стари имена на пакети за MarkItDown, Playwright и Dev Box. | [Преработеното ръководство](microsoft-mcp-servers.md) съдържа връзки към актуалните указания за хост и фиксирани доказателства от издателите. Правилните, документирани имена са Python `markitdown-mcp`, npm `@playwright/mcp`и името, посочено в директорията `@microsoft/devbox-mcp`. Инсталирането остава **НЕПОТВЪРДЕНО**; нефиксираните команди за инсталиране с едно щракване бяха премахнати, вместо тихомълком да бъдат заменени. |
| 07-07: Старата команда на Foundry не отразява текущите указания за услугата | [Първоначалната настройка на Foundry](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) инсталира експерименталната реализация, базирана на Git. | Съобщението на [издателя](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) изрично отбелязва тази информация като остаряла и насочва читателите към отдалечена предварителна версия. Ръководството вече запазва това разграничение. Наличността на предварителната версия и поддръжката на протокола остават **НЕПОТВЪРДЕНИ**. |
| 07-08: Описанията на външните сървъри преувеличават съвместимостта и резултатите | [Първоначалният обзор](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) твърди реално въздействие без измервания; [анекдотът за браузъра](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) твърди, че генериран тест е преминал още при първото изпълнение, без изпълним артефакт. | Всяка външна интеграция вече има изрично посочена граница за **НЕПОТВЪРДЕНО** протоколно/изпълнение. Описанията на източниците не са резултати от откриване, сертификати за сигурност или измерени доказателства за производителност. Премахнати са непровереното приписване на статията за SQL и неподкрепените анекдоти. |

Това са констатации относно документацията и възпроизводимостта на примерите. Този запис
не публикува поверителна информация за уязвимости и не претендира за изчерпателна
оценка на сигурността.

## Източници и проверки на версиите

Адресът на [най-новата спецификация](https://modelcontextprotocol.io/specification/latest)
пренасочваше към `2026-07-28.md` при този преглед. Версионираният
[дневник на промените](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
определя използваните от тестовете заявки без състояние, откриването, метаданните на резултатите, полетата за кеш и
промените в кодовете за грешки.

Официалният таг на Python SDK `v2.3.0` беше разрешен чрез Git reference API на GitHub
до комит `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Инсталираният пакет отчете версия `2.3.0`. Връзките към изходния код за регистрация, промпт,
откриване и приемане са в [README на примера](samples/python/README.md).
Фикстурите за областта и формулата са оригинален учебен код.

Описанията на външните възможности бяха проверени спрямо следните източници на издателите:

| Хранилище на издателя | Прегледана ревизия | Източник |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Директория](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) и [README на Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README на MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Известие за прекратяване на поддръжката](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Описанията на Dev Box, SQL и Microsoft 365 Agents Toolkit са приписани на
директорията на Microsoft, а не на проверка на техните реализации.
Не се твърди, че някоя от десетте външни интеграции е била изпълнена.

## Повторно изпълнение на локалните проверки

От основната директория на хранилището в PowerShell:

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

При записаното изпълнение виртуалната среда беше разположена в хранилището на артефактите на сесията
вместо да бъде добавена към хранилището. Командите използваха
абсолютния път до изпълнимия файл на Python в тази среда; версията с относителен път по-горе е
еквивалентният работен процес за сътрудниците.

| Проверка | Наблюдаван резултат |
| --- | --- |
| Среда за изпълнение | Windows x64, CPython `3.13.17` |
| Възстановяване на чистите зависимости | Код за изход 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Код за изход 0; `No broken requirements found.` |
| Компилация на Python | Код за изход 0 |
| Pytest | Код за изход 0; `9 passed` |
| Документиран клиент | Код за изход 0; наблюдаваните полета по-долу |
| Проверка на Markdown | Код за изход 0; CLI `0.24.2`, машина `0.42.2` |

Наблюдавани полета на клиента (откъс, а не пълният изход):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Тестовете за [интеграция](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) потвърждават:

- Реално откриване от сървъра с изключено кеширане, последвано от типизирани
  проверки на възможностите, инструменти, ресурси и промптове.
- И двете теми за поддръжка и маркерите за човешка проверка, фиксираната здравна фикстура
  и резултатът за `"12.00"` очакваната загуба.
- Пет гранични финансови случая, включително нулева/и пълна граница на загубата, максимална
  експозиция и закръгляване половин нагоре при половин цент.
- Изрични грешки за непознат/липсващи аргументи на фикстурата и четиринадесет невалидни
  финансови стойности, включително некрайни, отрицателни, извън обхвата,
  с прекомерна точност, от грешен тип, в научен запис и с нов ред в края.
- JSON-RPC за липсващ ресурс `-32602`.
- Целият документиран клиент като отделен процес.
- Сурово откриване и списъци през stdio **без инициализация**, задължителни полета в резултата
  и кеша, метаданни за идентичността на сървъра и неподдържана версия `-32022`.

Суровите заявки не зависят от сериализацията на високонивовия клиент.
Това не е изчерпателно тестване на съответствието с протокола.

## Независима проверка с Inspector CLI

На 2026-12-03 официалният Inspector CLI отчете версия `2.17.0` и
успешно изведе списъка и извика инструментите на новия сървър в **съвременен** режим.
Проверена е копията на изходния код само за четене при
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js отчете `v26.14.0`. Това е доказателство за този **CLI, компилиран от изходния код,**,
а не за публикувания npm пакет, потребителския интерфейс в браузъра или одит на дървото на изходния код на Inspector.

И двете извиквания завършиха с код за изход 0. `tools/list` върна три инструмента:
`lookup_support_article`, `get_training_case`, и `estimate_demo_expected_loss`.
Извикването на `estimate_demo_expected_loss` върна `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, и `formula_version="demo-el-v1"`.

Посочените по-долу команди използват същата Python среда като по-горе. Задайте `$node` на изпълнимия файл на
Node, `$inspector` на
`clients\cli\build\index.js`компилацията от изходния код, и `$artifacts` на съществуваща поверителна временна
директория, съдържаща `inspector-client.json` със `{}`. Конфигурацията и състоянието остават
в тази временна директория, а не в конфигурацията на Inspector на друг потребител.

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

`--tool-args-json` запазва десетичните входни стойности като низове, вместо да разчита на
ключ/преобразуването на стойността. Всяка команда стартира собствен stdio сървър като отделен процес.
При записаното изпълнение в хранилището на артефактите на сесията бяха запазени пълните JSON файлове с резултатите, както и съответните
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, и
`module07-inspector-loss.stderr.log` в него. Анализираните
резултати бяха проверени дали съдържат точно три инструмента и успешен синтетичен
резултат за очаквана загуба от `"12.00"`.

Това добавя доказателства от различен клиент само за локалния сървър. Не проверява
външни интеграции, HTTP, работни процеси в интерфейса или пълно съответствие с протокола.

## Ограничения и текуща валидация

**НЕПОТВЪРДЕНО:** HTTP транспорт и заглавки, отдалечено OAuth/упълномощаване, облачно
внедряване, работни процеси в браузъра, интеграции с EHR/бази данни, извиквания към доставчици,
клинична ефективност, валидност на рисковия модел, съответствие, версии на външни сървъри,
изпълнение извън Windows и версии на средата за изпълнение, различни от CPython
`3.13.17`. Нищо от това не беше необходимо за локалните тестове на фикстурите и не беше обхванато от тях.

Зависимостите са директни фиксирани версии, а не пълен транзитивен lockfile.
Наличността на бъдещи пакети и бъдещите чисти възстановявания изискват нови доказателства.
Успешното преминаване на тези проверки не доказва бъдеща актуалност или безопасност.

Договорът за валидация се състои от `requirements-test.txt`, командата pytest
по-горе и документираната команда за клиента. Той беше предоставен
на отговорника за координацията на кореновия CI; тази промяна, ограничена до модула, не редактира работните процеси на кореновото хранилище
и не твърди, че тези работни процеси са изпълнени.

Промени на английски, изискващи обичайно автоматично повторно превеждане:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, и
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Няма променени файлове в `translations/` или `translated_images/` .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->