# Кеширане на каталог в TypeScript

> Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Тази версия на [урока за кеширане](../README.md) предоставя същия каталог с
TypeScript SDK. Тестовете отчитат заявките, които достигат до сървъра във всеки
сценарий от
[таблицата с броя на извикванията за извличане](../README.md#count-the-requests-that-reach-the-server),
затова първо завършете урока за Python.

## Предварителни изисквания и настройка

Използвайте Node.js 26.14.0. В тази директория:

```powershell
npm ci
npm run build
```

Модулните пакети client, server и core са фиксирани на версия 2.4.0, а Zod — на
4.6.7, `@types/node` версия 26.0.0, а TypeScript — на версия 6.0.3.

Файлът `cross-spawn` фиксира upstream комита за версия 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, в съответствие с конвенцията на хранилището
за коригираната зависимост за стартиране на процеси в Windows. npm проверява целостта на архива в
lockfile; не е необходимо заобикаляне на TLS.

## Изпълнете

```powershell
npm run client
```

Клиентът стартира сървъра чрез stdio и отпечатва какво е върнало всяко прочитане.
Както и в урока за Python, повторен номер на отговор означава, че клиентът е предоставил
прочитането от кеша:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

Реалният изход е разпределен на повече отстъпени редове. Всяко прочитане на отчет изисква две
заявки: един `input_required` цикъл, а след това повторен опит, който носи отговора.
Нито една от тях не се кешира, затова номерата прескачат.

`npm start` предоставя същия каталог чрез stdio за всеки MCP клиент.

## Запознаване с файловете

| Файл | Предназначение |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Сървърът на каталога, `RequestLog` на всяка заявка, която достига до него, и крайна точка Streamable HTTP в рамките на процеса зад тестови bearer токени. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` за контекст на авторизация, `createCatalogClient()`, и `readWithInput()` за цикли MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) и [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Демонстрацията чрез stdio по-горе. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | По един тест за всеки сценарий с броя на извикванията за извличане. |

Сървърът използва нисконивовия `Server` защото каталогът управлява собствените си
страници. Задава подсказката за списъка за целия сървър чрез `cacheHints` и връща
`ttlMs` и `cacheScope` при всяко прочитане, както и сървърът на Python.

`createCatalogClient()` фиксира `2026-07-28`, подава `cachePartition` и незадължителен споделен
по избор `responseCacheStore`, и изключва автоматичното изпълнение на MRTR.
Следващият раздел обяснява защо.

## Как клиентът на TypeScript кешира

Клиентът на TypeScript кешира по подразбиране, като за всеки клиент има отделно хранилище в паметта.
Той се различава от клиента на Python по начини, които тестовете показват ясно:

| Поведение | Python `mcp` 2.3.0 | Клиент на TypeScript 2.4.0 |
| --- | --- | --- |
| Списък без курсор | Кешира само първата страница. | Обхожда всички страници и кешира обединен резултат под подсказките на първата страница. Заявка за списък при празен кеш изпраща две заявки в този случай. |
| Списък с курсор, включително `""` | Винаги достига до сървъра. Грешка `-32602` изтрива кешираната първа страница. | Винаги достига до сървъра. Грешка `-32602` не изтрива нищо, затова лабораторното упражнение може да премине `cacheMode: 'refresh'` и да започне отначало. |
| Частен дял | `CacheConfig(partition=...)` | Опцията `cachePartition` опция. |
| Часовник | `CacheConfig(clock=...)` | `Date.now`, прочита се при създаването на клиента. Тестовете симулират `Date` първо. |
| Промяна на списък или актуализация на ресурс по `subscriptions/listen` поток | SDK автоматично изтрива записа. | SDK автоматично изтрива записа. |
| Резултат, получен чрез `input_required`, или повторен опит със зададено начално състояние | Никога не се кешира. | `readResource()` кешира крайния резултат от автоматично изпълнен обмен, индексиран само по URI, и предоставя този запис при последващ повторен опит със зададено начално състояние. |

Спецификацията посочва, че резултати от повторен опит, който носи `inputResponses` или
`requestState` **НЕ ТРЯБВА** да се кешират. Тя също така посочва, че клиентите **НЕ ТРЯБВА** да предоставят
кеширан отговор на заявка, чийто метод или параметри се различават от тези на
заявката, която го е породила. Последният ред нарушава и двете правила. Тестът с канарчето
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` го доказва: повторен опит със зададено начално състояние `json` получава кеширания `csv` отчет.

Затова клиентът на лабораторното упражнение задава `inputRequired: { autoFulfill: false }`. След това
`readResource()` отхвърля резултат от `input_required` с
`UNSUPPORTED_RESULT_TYPE`, а `readWithInput()` прекарва всеки цикъл през
`client.request()`, което никога не чете от кеша за отговори и не записва в него. Ако
тестът с канарчето започне да се проваля след надстройване на SDK, проверете бележките към версията, преди
да премахнете тази защита.

Спецификацията описва всяка страница като отговор, който може да се кешира независимо.
Обединеният резултат е проектантско решение на SDK; тук той остава безопасен, защото
сървърът прилага една и съща `cacheScope` към всяка страница, както изисква
спецификацията.

## Проверка

```powershell
npm test
```

Очаквайте `pass 8` и `fail 0`. Тестовете стартират сървъра в процеса чрез
Streamable HTTP с персонализиран `fetch`, така че нищо не слуша на порт. Тестовите
токени `Bearer local-alice` и `Bearer local-bob` представляват
валидирани удостоверения; те не са реална автентикация.

Като упражнение проверете какво става, ако накарате `cachePartition()` да връща константа и отново изпълните
тестовете. Тестът за смяна на извикващия се проваля, защото на Bob се предоставя кешираният профил на Alice:
профил

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Възстановете хеша, преди да продължите.

## Произход на изходния код

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` и
  `ClientResponseCache` в публикувания `dist` пакет.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` и `acceptedContent()`.
- [Спецификация за кеширане](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  и [спецификация за пагинация](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->