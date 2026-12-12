# Кеширане на каталог в TypeScript

> Този урок е съобразен със [спецификацията MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Този порт на [урока за кеширане](../README.md) предоставя същия каталог чрез
SDK на TypeScript. Тестовете му преброяват заявките, достигнали до сървъра във всеки
сценарий от
[таблицата с броя на извличанията](../README.md#count-the-requests-that-reach-the-server),
затова първо завършете урока по Python.

## Предварителни изисквания и настройка

Използвайте Node.js 26.14.0. В тази директория:

```powershell
npm ci
npm run build
```

Модулните пакети за клиент, сървър и ядро са фиксирани на 2.4.0, а Zod — на
4.6.7, `@types/node` на 26.0.0, а TypeScript — на 6.0.3.

Файлът `cross-spawn` фиксира версията към комита на upstream версията 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, следвайки установената практика в хранилището
за коригираната зависимост за стартиране на процеси в Windows. npm проверява целостта на архива от
lockfile; не е необходимо заобикаляне на TLS.

## Стартирайте

```powershell
npm run client
```

Клиентът стартира сървъра чрез stdio и извежда резултата от всяко прочитане.
Както и в урока по Python, повтарящ се номер на отговор означава, че клиентът е обслужил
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

Реалният изход е разнесен на повече отстъпени редове. Всяко прочитане на отчета включва две
заявки: едно `input_required` преминаване, след което повторен опит, който носи отговора.
Нито една от тях не се кешира, затова номерата прескачат.

`npm start` обслужва същия каталог през stdio за всеки MCP клиент.

## Запознайте се с файловете

| Файл | Предназначение |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Сървърът на каталога, регистър `RequestLog` на всяка заявка, която достига до него, и вътрешнопроцесна крайна точка Streamable HTTP зад фиктивни токени bearer. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` за контекст на оторизация, `createCatalogClient()`, и `readWithInput()` за MRTR рундовете. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) и [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Демонстрацията чрез stdio по-горе. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | По един тест за всеки сценарий с броя на извличанията. |

Сървърът използва нисконивневия `Server` защото каталогът управлява собствените си
страници. Задава подсказката за списъка глобално за сървъра чрез `cacheHints` и връща
`ttlMs` и `cacheScope` при всяко прочитане, както сървърът на Python.

`createCatalogClient()` фиксира `2026-07-28`, подава `cachePartition` и
незадължителен споделен `responseCacheStore`, и изключва автоматичното изпълнение на MRTR.
Следващият раздел обяснява защо.

## Как кешира клиентът на TypeScript

Клиентът на TypeScript кешира по подразбиране, като всеки клиент има собствено хранилище в паметта.
Той се различава от клиента на Python по начини, които тестовете показват ясно:

| Поведение | Python `mcp` 2.3.0 | Клиент на TypeScript 2.4.0 |
| --- | --- | --- |
| Списък без курсор | Кешира само първата страница. | Обхожда всички страници и кешира обединен резултат под подсказките на първата страница. При студен кеш извикването на списък изпраща две заявки. |
| Списък с курсор, включително `""` | Винаги достига до сървъра. Грешка `-32602` изтрива кешираната първа страница. | Винаги достига до сървъра. Грешка `-32602` не изтрива нищо, затова лабораторното упражнение подава `cacheMode: 'refresh'` за да започне отново. |
| Частен дял | `CacheConfig(partition=...)` | Опцията `cachePartition` опция. |
| Часовник | `CacheConfig(clock=...)` | `Date.now`, задава се при създаването на клиента. Тестовете подменят `Date` първо. |
| Промяна в списъка или актуализация на ресурс в `subscriptions/listen` поток | SDK автоматично изтрива записа. | SDK автоматично изтрива записа. |
| Резултат, получен чрез `input_required`, или повторен опит със seed | Никога не се кешира. | `readResource()` кешира крайния резултат от автоматично изпълнен обмен, индексира го само по URI и предоставя този запис при последващ повторен опит със seed. |

Спецификацията казва, че резултатите от повторен опит, който носи `inputResponses` или
`requestState` **НЕ ТРЯБВА** да се кешират. Тя казва също, че клиентите **НЕ ТРЯБВА** да предоставят
кеширан отговор за заявка, чийто метод или параметри се различават от тези на
заявката, която го е породила. Последният ред нарушава и двете правила. Тестът canary
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` го доказва: повторен опит със seed `json` получава кеширания `csv` отчет.

Затова клиентът на лабораторното упражнение задава `inputRequired: { autoFulfill: false }`. След това
`readResource()` отхвърля резултат `input_required` с
`UNSUPPORTED_RESULT_TYPE`, и `readWithInput()` провежда всеки рунд през
`client.request()`, който никога не чете от кеша на отговорите и не записва в него. Ако тестът
canary започне да се проваля след надстройка на SDK, проверете бележките към версията, преди
да премахнете тази защита.

Спецификацията описва всяка страница като отговор, който може да се кешира независимо.
Обединеният резултат е проектантски избор на SDK; тук той остава безопасен, защото
сървърът задава една `cacheScope` за всяка страница, както спецификацията
изисква.

## Проверка

```powershell
npm test
```

Очаквайте `pass 8` и `fail 0`. Тестовете стартират сървъра в процеса чрез
Streamable HTTP с персонализиран `fetch`, така че нищо не слуша на порт. Токените
фиктивни `Bearer local-alice` и `Bearer local-bob` заместват
валидирани идентификационни данни; те не са истинско удостоверяване.

Като упражнение, накарайте `cachePartition()` да връща константа и стартирайте
тестовете отново. Тестът за смяна на повикващия се проваля, защото на Боб се предоставя кешираният профил на Алиса:
кешираният профил на Алиса:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Възстановете хеша, преди да продължите.

## Произход на източника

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