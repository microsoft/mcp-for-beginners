# Доказателства за валидирането на модул 07

**Проверено:** 2026-12-03. **Обхват:** изходният текст на английски и новият локален Python
пример само в `07-LessonsfromEarlyAdoption` Този запис не удостоверява
други модули, преведени копия, външни сървъри или внедрявания в продукционна среда.

## Резултат

Заместващите Python сървър и клиент работят с официалния
`mcp==2.3.0` пакет. **Девет интеграционни теста преминаха успешно** след възстановяване на
фиксираните преки зависимости в нова среда. Те проверяват реални
stdio подпроцеси и необработени съвременни заявки, а не емулиран SDK.

Трите бизнес сценария са илюстративни. Преди това заявените резултати за клиенти
и твърденията за съответствие не бяха подкрепени с доказателства в
статията и бяха премахнати. Реалните резултати за клиенти остават **НЕПОТВЪРДЕНИ**.

## Доказателства за констатациите и замените

Връзките към първоизточниците по-долу са фиксирани към прегледаната базова версия,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`а не към променящ се клон.

| Констатация | Доказателства от първоизточника | Корекция и доказателства |
| --- | --- | --- |
| 07-01: Неизточницирани потребители и числови резултати | [Резултат за поддръжката](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) твърди намаляване на разходите с 30% и подобрение на последователността с 45%; [финансовият резултат](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) твърди, че внедряването е с 40% по-бързо. Тези числа не са придружени от проучване, посочване на клиент, набор от данни или методика за измерване. | **НЕПОТВЪРДЕНИ**, не са измерени резултати. [README.md](README.md) сега посочва, че сценарии са измислени, запазва поуките от съответните области и уточнява как биха могли да се измерят резултатите. Не се заявяват заместващи данни за производителността. |
| 07-02: Фрагментът на Python не е изпълним пример с официалния SDK | [Оригиналните импорти и обработчици](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) използват `modelcontextprotocol.create_server`, `ServerConfig`и недефинирани приложни обработчици. В чистата среда с официалния SDK `find_spec("modelcontextprotocol")` се `None`; `mcp.server.mcpserver.MCPServer` импортира успешно. | Заменен с [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) и [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), базирани на [официалния пример за регистрация](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), както и с реални stdio тестове. |
| 07-03: Фрагментът за здравеопазването и твърдението за съответствие нямат изпълнима основа | [Оригиналният фрагмент на C# фрагмент](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) използва `MCPHostClient`, `EncryptionLevel.Medical`и `HIPAACompliantAuthProvider` без имплементация на пакет/или проект, а след това твърди пълно съответствие с HIPAA. | Заменен с изпълнен синтетичен инструмент за справка в здравеопазването. Клиничната полезност и съответствието остават **НЕПОТВЪРДЕНИ**; не е извършена клинична или правна оценка. Не се твърди, че премахнатият фрагмент е бил компилиран. |
| 07-04: Фрагментът за финансите няма изпълнима имплементация | [Оригиналният Java фрагмент](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) препраща към `org.mcp`, `SOCCompliantAccessControl`и специфични за приложението доставчици, без изходен код или манифест за компилиране. | Заменен с аритметика с ограничена точност върху MCP. Тестовете обхващат известен резултат, нулеви/пълни вероятности и възстановяване, максимална експозиция, закръгляване до половин цент и невалидни входни данни. Компилирането на стария Java фрагмент е **НЕПОТВЪРДЕНО**; в този модул не е имало цялостен Java проект. |
| 07-05: Възстановените примери за Playwright и Azure не са изпълними имплементации на издателите | [Оригиналният код за браузър](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) използва `createServer` от `modelcontextprotocol`; [раздела за Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) представя управляван хостинг и `mcp.microsoft.com/v1` персонализиран ресурс без имплементация. | Заменено с връзки към изходния код на издателите и конкретни граници на експеримента. В [изходния код на Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) е посочен реалният му пакет. В [изходния код на Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) се разграничават инструментите на услугата от отдалечения хостинг. Нито една от двете външни имплементации не е изпълнявана. |
| 07-06: Инструкциите за настройка съдържат несъответстващи пакети и остарели указания за хоста | [Оригиналното ръководство на доставчика](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) насочва конфигурацията на VS Code към `settings.json`; редове 278, 319 и 338 включват стари имена на пакети за MarkItDown, Playwright и Dev Box. | [В преработеното ръководство](microsoft-mcp-servers.md) има връзки към актуални указания за хоста и фиксирани доказателства от издателите. Правилните документирани идентификатори са Python `markitdown-mcp`, npm `@playwright/mcp`и посоченият в директорията `@microsoft/devbox-mcp`. Инсталирането остава **НЕПОТВЪРДЕНО**; нефиксираните команди за еднократно инсталиране бяха премахнати, а не подменени мълчаливо. |
| 07-07: Старата команда за Foundry не е актуално указание за услугата | [Оригиналната настройка на Foundry](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) инсталира експерименталната имплементация, базирана на Git. | В [известието на издателя](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) изрично се отбелязва, че тази информация е остаряла, и читателите се насочват към отдалечена предварителна версия. В ръководството вече се запазва това разграничение. Наличността на предварителната версия и поддръжката на протокола остават **НЕПОТВЪРДЕНИ**. |
| 07-08: Описанията на външните сървъри преувеличават съвместимостта и резултатите | [В оригиналния обзор](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) се твърди реално въздействие без измервания; [в анекдота за браузъра](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) се твърди, че генериран тест е преминал от първия опит, но липсва изпълним артефакт. | За всяка външна интеграция вече има изрично посочена граница за **НЕПОТВЪРДЕНИ** протоколни/изпълнения. Описанията на изходния код не са резултати от откриване, сертификати за сигурност или доказателства за измерена производителност. Премахнати са непотвърденото приписване на блог за SQL и неподкрепените анекдоти. |

Това са констатации за документацията и възпроизводимостта на примерите. Този запис
не публикува поверителна информация за уязвимости и не претендира за изчерпателна
оценка на сигурността.

## Източници и проверки на версиите

URL адресът на [най-новата спецификация](https://modelcontextprotocol.io/specification/latest)
пренасочи към `2026-07-28.md` по време на този преглед. В
[регистъра на промените по версии](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
са описани заявки без състояние, откриване, метаданни за резултати, полета за кеширане и
промените в кодовете за грешки, използвани от тестовете.

Официалният таг на Python SDK `v2.3.0` беше разрешен чрез API за препратки към Git на GitHub
до комит `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Инсталираният пакет отчете версия `2.3.0`. Връзките към изходния код за регистрация, подкани,
откриване и възприемане са в [README на примера](samples/python/README.md).
Фикстурите за областта и формулата са оригинален учебен код.

Описанията на външните възможности бяха проверени спрямо тези източници на издателите:

| Хранилище на издателя | Прегледана ревизия | Източник |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Директория](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) и [README на Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README за MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Известие за извеждане от употреба](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Описанията на Dev Box, SQL и Microsoft 365 Agents Toolkit са приписани на
директорията на Microsoft, а не на преглед на техните имплементации.
Не се твърди, че някоя от десетте външни интеграции е била изпълнявана.

## Възпроизвеждане на локалните проверки

От корена на хранилището в PowerShell:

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

При записаното изпълнение виртуалната среда беше поставена в хранилището
на артефакти на сесията, а не записана в хранилището на проекта. Командите използваха
абсолютния път до изпълнимия файл на Python в тази среда; вариантът с относителни пътища по-горе е
еквивалентният работен процес за сътрудниците.

| Проверка | Наблюдаван резултат |
| --- | --- |
| Среда за изпълнение | Windows x64, CPython `3.13.17` |
| Възстановяване на зависимости в чиста среда | Код на изхода 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Код на изхода 0; `No broken requirements found.` |
| Компилиране на Python | Код на изхода 0 |
| Pytest | Код на изхода 0; `9 passed` |
| Документиран клиент | Код на изхода 0; наблюдаваните полета са по-долу |
| Проверка на Markdown | Код на изхода 0; CLI `0.24.2`, енджин `0.42.2` |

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

Тестванията за [интеграция](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) потвърждават:

- Реално откриване от сървъра с изключено кеширане, последвано от типизирани
  проверки на възможностите, инструментите, ресурсите и подканията.
- И двете теми за поддръжка и маркерите за човешки преглед, фиксираната фикстура за здравеопазването
  и резултатът за `"12.00"` очакваната загуба.
- Пет гранични финансови случая, включително нулеви/и максимални граници на загубата, максимална
  експозиция и поведение при закръгляване нагоре при половин цент.
- Изрични грешки за непознати/липсващи аргументи на фикстурата и четиринадесет невалидни
  финансови стойности, включително непосочени като число, отрицателни, извън допустимия диапазон,
  с прекомерна точност, от грешен тип, в научен запис и с нов ред в края.
- JSON-RPC за липсващ ресурс `-32602`.
- Цялостният документиран клиент като отделен процес.
- Необработено откриване и изброяване през stdio **без инициализация**, задължителни полета на резултата
  и кеша, метаданни за идентичността на сървъра и неподдържана версия `-32022`.

Необработените заявки са независими от сериализацията на клиента от високо ниво.
Това не е изчерпателно тестване на съответствието с протокола.

## Независима проверка с Inspector CLI

На 2026-12-03 официалният Inspector CLI отчете версия `2.17.0` и
успешно изброи инструментите на новия сървър и извика един от тях в **съвременен** режим.
Копието на изходния код само за четене беше проверено при
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js отчете `v26.14.0`. Това е доказателство за този **CLI, компилиран от изходния код,**,
а не за публикувания npm пакет, потребителския интерфейс на браузъра или одит на дървото на Inspector.

И двете извиквания завършиха с код 0. `tools/list` върна три инструмента:
`lookup_support_article`, `get_training_case`, и `estimate_demo_expected_loss`.
Извикването на `estimate_demo_expected_loss` върна `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, и `formula_version="demo-el-v1"`.

Командите по-долу използват същата Python среда като по-горе. Задайте `$node` като
изпълним файл на Node, `$inspector` като
`clients\cli\build\index.js`компилацията от изходния код, а `$artifacts` като съществуващата частна временна
директория, съдържаща `inspector-client.json` с `{}`. Конфигурацията и състоянието остават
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
преобразуване на/стойностите. Всяка команда стартира собствен stdio сървърен процес.
При записаното изпълнение пълните JSON файлове с резултати и съответните
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, и
`module07-inspector-loss.stderr.log` бяха запазени в хранилището на артефакти на сесията. Анализираните
резултати бяха проверени за точно три инструмента и успешен синтетичен
резултат за очаквана загуба от `"12.00"`.

Това добавя доказателства от различен клиент само за локалния сървър. Не проверява
външни интеграции, HTTP, работни потоци на потребителския интерфейс или пълно съответствие с протокола.

## Ограничения и текущо валидиране

**НЕПОТВЪРДЕНО:** HTTP транспорт и заглавки, отдалечено OAuth/упълномощаване, внедряване в облак,
работни потоци в браузър, интеграции с ЕЗД,/бази данни, извиквания към доставчици,
клинична ефективност, валидност на рисковия модел, съответствие, ревизии на външни сървъри,
изпълнение извън Windows и версии на средата за изпълнение, различни от CPython
`3.13.17`. Нито едно от тях не беше необходимо или изпитано в локалните тестове с фикстури.

Зависимостите са фиксирани директно по версия, но не са описани в пълен транзитивен lockfile.
Наличността на пакети в бъдеще и бъдещи чисти възстановявания изискват нови доказателства.
Успешното преминаване на тези проверки не доказва бъдеща актуалност или безопасност.

Договорът за валидиране се състои от `requirements-test.txt`, командата pytest
по-горе и документираната команда на клиента. Той беше предоставен
на отговорника за координиране на кореновия CI; тази промяна, ограничена до модула, не редактира работните потоци на кореновото ниво
и не твърди, че те са били изпълнявани.

Промени на английски, изискващи обичайно автоматизирано повторно превеждане:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, и
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Не бяха променяни файлове в `translations/` или `translated_images/` .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->