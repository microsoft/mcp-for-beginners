# Докази валидације модула 07

**Проверено:** 2026-12-03. **Обим:** енглески извор и нови локални Python
узорак само у оквиру `07-LessonsfromEarlyAdoption` . Овај запис не потврђује
друге модуле, преведене копије, спољне сервере нити продукциона окружења.

## Резултат

Заменски Python сервер и клијент раде са званичним
`mcp==2.3.0` пакетом. **Девет интеграционих тестова је прошло** након враћања
директних зависности са фиксираним верзијама у свеже окружење. Тестови покрећу стварне
stdio под-процесе и сирове захтеве модерног протокола, а не лажни SDK.

Три пословна сценарија су илустративна. Раније наведени резултати за клијенте
и гаранције усаглашености нису били поткрепљени доказима у
чланцима и уклоњени су. Стварни исходи клијената остају **НЕПРОВЕРЕНИ**.

## Докази за налазе и заменска решења

Везе ка изворним материјалима у наставку фиксиране су на прегледану основну верзију,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, а не на грану која се мења.

| Налаз | Изворни докази | Решење и докази |
| --- | --- | --- |
| 07-01: Наводи о корисницима и нумеричким исходима без извора | [Тврдња о подршци](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) наводи смањење трошкова за 30% и побољшање доследности за 45%; [финансијски резултат](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) наводи убрзање примене за 40%. Уз те бројке нису наведени студија, подаци о клијентима, скуп података нити метод мерења. | **НЕПРОВЕРЕНО**, нису измерени резултати. [README.md](README.md) сада означава измишљене сценарије, чува њихове поуке из домена и наводи како би се исходи могли мерити. Не износе се заменске бројке о учинку. |
| 07-02: Python исечак није покретљив пример званичног SDK-а | [Изворни увози и обрађивачи](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) користе `modelcontextprotocol.create_server`, `ServerConfig`, као и недефинисане обрађиваче апликације. У чистом окружењу са званичним SDK-ом, `find_spec("modelcontextprotocol")` враћен `None`; `mcp.server.mcpserver.MCPServer` је успешно увезен. | Замењено са [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) и [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), заснованим на [званичном примеру регистрације](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), уз стварне stdio тестове. |
| 07-03: Здравствени исечак и гаранција усаглашености немају извршиву основу | [Изворни C# исечак](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) користи `MCPHostClient`, `EncryptionLevel.Medical`, и `HIPAACompliantAuthProvider` без имплементације пројекта пакета, а затим тврди потпуну усаглашеност са HIPAA стандардом./Замењено извршеним синтетичким алатом за здравствене референце. Клиничка корисност и усаглашеност остају | НЕПРОВЕРЕНЕ **није спроведена клиничка ни правна процена. Не тврди се да је уклоњени исечак компајлиран.**; 07-04: Финансијски исечак нема извршиву имплементацију |
| Изворни Java исечак | [упућује на](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) , и добављаче специфичне за апликацију, без изворног кода или манифеста за изградњу. `org.mcp`, `SOCCompliantAccessControl`Замењено ограниченом децималном аритметиком преко MCP-а. Тестови покривају познати резултат, нулте | потпуне вероватноће и опоравак, максималну изложеност, заокруживање на пола цента и неважећи унос. Компилација старог Java исечка је/НЕПРОВЕРЕНА **у овом модулу није постојао потпун Java пројекат.**; 07-05: Реконструисани примери за Playwright и Azure нису извршиве имплементације издавача |
| Изворни код прегледача | [користи](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) из `createServer` одељка Azure `modelcontextprotocol`; [представља управљани хостинг и](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) прилагођени ресурс без имплементације. `mcp.microsoft.com/v1` Замењено везама ка изворима издавача и конкретним границама експеримената. Изворни код за | Playwright [наводи његов стварни пакет. Изворни код за](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) Azure [разликује алате услуге од удаљеног хостинга. Ниједна спољна имплементација није извршена.](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) 07-06: Упутства за подешавање садрже неусклађене пакете и застарела упутства за хост |
| Првобитни водич добављача | [усмерава конфигурацију VS Code-а на](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) ; редови 278, 319 и 338 садрже застареле називе пакета MarkItDown, Playwright и Dev Box. `settings.json`Измењени водич | [повезује са актуелним упутствима за хост и фиксираним доказима издавача. Исправни документовани идентитети су Python](microsoft-mcp-servers.md) , npm `markitdown-mcp`, и онај наведен у директоријуму `@playwright/mcp`. Инсталација остаје `@microsoft/devbox-mcp`НЕПРОВЕРЕНА **нефиксиране команде за инсталацију једним кликом уклоњене су уместо да буду тихо замењене.**; 07-07: Стара Foundry команда није упутство за актуелну услугу |
| Првобитно подешавање Foundry-ја | [инсталира експерименталну имплементацију засновану на Git-у.](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) Обавештење | издавача [изричито означава ту информацију као застарелу и упућује читаоце на удаљени преглед. Водич сада чува ту разлику. Доступност прегледа и подршка за протокол остају](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) НЕПРОВЕРЕНЕ **07-08: Описи спољних сервера преувеличавају компатибилност и исходе**. |
| Првобитни преглед | [тврди да постоји утицај у стварном свету без мерења;](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) анегдота о прегледачу [наводи да је генерисани тест прошао из првог покушаја, без извршивог артефакта.](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) Свака спољна интеграција сада има изричиту | НЕПРОВЕРЕНУ **границу извршавања протокола. Описи извора нису резултати откривања, безбедносни сертификати нити докази о продуктивности засновани на мерењима. Уклоњени су недоступна атрибуција SQL блога и непоткрепљене анегдоте.** Ово су налази о документацији и поновљивости узорака. Овај запис/не објављује приватне информације о рањивостима нити тврди да представља исцрпну |

безбедносну процену.
Извори и провере верзија
Током овог прегледа,

## URL најновије спецификације

преусмерен је на [у овом прегледу. Верзионисани](https://modelcontextprotocol.io/specification/latest)
дневник измена `2026-07-28.md` дефинише захтеве без стања, откривање, метаподатке резултата, поља кеша и
[промене кодова грешака које користе тестови.](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
Званична ознака Python SDK-а
разрешена је преко GitHub API-ја за Git референце

у комит `v2.3.0` Инсталирани пакет је пријавио верзију
. Везе ка изворима за регистрацију, упит, `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
откривање и усвајање налазе се у `2.3.0`README датотеци узорка
. Примери из домена и формула су оригинални наставни код. [Описи спољних могућности проверени су у односу на ове изворе издавача:](samples/python/README.md).
Репозиторијум издавача

Прегледана ревизија

| Извор | README.md | Директоријум |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [и](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) README.md [README.md](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [MCP README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [Описи Dev Box, SQL-а и Microsoft 365 Agents Toolkit-а приписани су](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [Microsoft директоријуму, а не прегледу њихових имплементација.](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Не тврди се да је нека од десет спољних интеграција покренута.](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [Поновно покретање локалних провера](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Из корена репозиторијума у PowerShell-у:
У забележеном покретању, виртуелно окружење је смештено у складиште артефаката сесије
уместо да буде уписано у репозиторијум. Команде су користиле апсолутну путању до Python извршне датотеке тог

## окружења; верзија са релативним путањама изнад представља

еквивалентни радни ток за сараднике.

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

Провера
Уочени резултат
Извршно окружење
Windows x64, CPython

| Враћање зависности у свеже окружење | Излаз 0; |
| --- | --- |
| Излаз 0; | Компилација Python кода `3.13.17` |
| Излаз 0 | Pytest `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Излаз 0; `No broken requirements found.` |
| Документовани клијент | Излаз 0; уочена поља су наведена испод |
| Линтовање Markdown-а | Излаз 0; CLI `9 passed` |
| , механизам | Уочена поља клијента |
| извод, а не потпун излаз | Тестови интеграције `0.24.2`потврђују: `0.42.2` |

Стварно откривање на серверу са искљученим кеширањем, а затим проверу (типизираних могућности, алата, ресурса и упита.):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Обе теме подршке и ознаке за људски преглед, фиксни здравствени пример [и](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) очекивани резултат губитка.

- Пет граничних финансијских случајева, укључујући нулту
  пуну границу губитка, максималну
- изложеност и понашање заокруживања на пола нагоре на пола цента.
  Изричите грешке за непознате `"12.00"` аргументе и четрнаест неважећих
- финансијских вредности, укључујући бесконачне, негативне, ван опсега,/са превише децимала, погрешног типа, у научној нотацији и са завршним новим редом.
  JSON-RPC грешку за недостајући ресурс
- Комплетан документовани клијент као засебан процес./Сирово stdio откривање и листинзи
  без иницијализације
  обавезна поља резултата
- и кеша, метаподатке идентитета сервера и неподржану верзију `-32602`.
- Сирови захтеви нису зависни од серијализације клијента високог нивоа.
- Ово није исцрпно тестирање усаглашености са протоколом. **Независна провера Inspector CLI-јем**, Дана 2026-12-03, званични Inspector CLI је пријавио верзију
  и `-32022`.

успешно излистао и позвао алате новог сервера у
модерном

## режиму.

Самостално изграђена копија изворног кода проверена је на `2.17.0` Node.js је пријавио
. Ово је доказ за тај **CLI изграђен из изворног кода,** а не за објављени npm пакет, кориснички интерфејс у прегледачу нити ревизију стабла Inspector-а.
Оба позива су завршена са нултим излазним кодом.
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
вратио је три алата: `v26.14.0`, и **Позивање**,
вратило је

, и `tools/list` Команде у наставку користе исто Python окружење као изнад. Поставите
`lookup_support_article`, `get_training_case`на `estimate_demo_expected_loss`.
Node извршну датотеку, `estimate_demo_expected_loss` на `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`извршну датотеку из изворне изградње, а `formula_version="demo-el-v1"`.

на постојећи приватни привремени `$node` директоријум који садржи
са `$inspector` . Конфигурација и стање остају
`clients\cli\build\index.js`у том привременом директоријуму, а не у Inspector конфигурацији другог корисника. `$artifacts` чува децималне уносе као стрингове, уместо да се ослања на
кључ `inspector-client.json` претварање вредности. Свака команда покреће сопствени stdio серверски процес. `{}`Забележено покретање сачувало је потпуне JSON датотеке резултата и одговарајуће
, и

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

`--tool-args-json` у складиште артефаката сесије. Рашчлањени
резултати проверени су да садрже тачно три алата и успешан синтетички/резултат очекиваног губитка од
Ово додаје доказе из више клијената само за локални сервер. Не проверава
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`спољне интеграције, HTTP, токове рада у корисничком интерфејсу нити потпуну усаглашеност са протоколом.
`module07-inspector-loss.stderr.log` Ограничења и текућа валидација
НЕПРОВЕРЕНО
HTTP транспорт и заглавља, удаљена OAuth `"12.00"`.

ауторизација, примена у облаку,
токови рада у прегледачу, EHR

## интеграције база података, позиви добављачима,

**клиничка ефикасност, валидност модела ризика, усаглашеност, ревизије спољних сервера,:** извршавање на оперативним системима који нису Windows и верзије окружења осим CPython/. Ништа од наведеног није било потребно нити је тестирано у локалним тестовима примера.
Зависности су директне верзије фиксираних пакета, а не потпуна транзитивна lock датотека./За доступност будућих пакета и будућа чиста враћања зависности биће потребни нови докази.
Пролазак ових провера не доказује будућу ажурност нити безбедност.
Уговор о валидацији састоји се од
`3.13.17`, горње pytest

команде и документоване команде клијента. Достављен је
координатору основног CI-ја; ова измена ограничена на модул не мења основне токове рада
нити тврди да су ти токови рада покренути.

Измене енглеског текста које захтевају уобичајено аутоматско поновно превођење: `requirements-test.txt`, и
Ниједна датотека у
ни у
није измењена.

НЕПРОВЕРЕНО
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`извршавање
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
No files under `translations/` or `translated_images/` were changed.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->