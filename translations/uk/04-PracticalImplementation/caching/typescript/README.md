# Кешування каталогу в TypeScript

> Цей урок орієнтований на [специфікацію MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Цей порт [уроку з кешування](../README.md) обслуговує той самий каталог за допомогою
TypeScript SDK. У тестах підраховуються запити, які доходять до сервера в кожному
сценарії з
[таблиці кількості запитів](../README.md#count-the-requests-that-reach-the-server),
тому спершу завершіть урок Python.

## Передумови та налаштування

Використовуйте Node.js 26.14.0. У цьому каталозі:

```powershell
npm ci
npm run build
```

Модульні пакети client, server і core закріплено на версії 2.4.0, а Zod — на
4.6.7, `@types/node` версії 26.0.0, TypeScript — на версії 6.0.3.

Параметр `cross-spawn` override закріплює коміт upstream-релізу 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, відповідно до прийнятого в репозиторії
підходу до пропатченої залежності для запуску процесів у Windows. npm перевіряє
цілісність архіву з lockfile; вимикати TLS не потрібно.

## Запустіть

```powershell
npm run client
```

Клієнт запускає сервер через stdio і виводить результат кожного читання.
Як і в уроці Python, повторення номера відповіді означає, що клієнт отримав
цей результат читання з кешу:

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

Фактичний вивід розбитий на більше рядків із відступами. Кожне читання звіту потребує двох
запитів: `input_required` раунд, а потім повторна спроба з відповіддю.
Жоден із них не кешується, тому номери пропускаються.

`npm start` обслуговує той самий каталог через stdio для будь-якого MCP-клієнта.

## Огляд файлів

| Файл | Призначення |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Сервер каталогу, `RequestLog` для кожного запиту, що доходить до нього, і кінцева точка Streamable HTTP у процесі, захищена тестовими bearer-токенами. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` для контексту авторизації, `createCatalogClient()`і `readWithInput()` для раундів MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) і [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Демонстрація stdio вище. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Один тест для кожного сценарію підрахунку запитів. |

Сервер використовує низькорівневий `Server` оскільки каталог сам керує своїми
сторінками. Він установлює підказку списку для всього сервера за допомогою `cacheHints` і повертає
`ttlMs` і `cacheScope` під час кожного читання, як і сервер Python.

`createCatalogClient()` закріплює `2026-07-28`, передає `cachePartition` і необов’язковий
спільний `responseCacheStore`, а також вимикає автоматичне виконання MRTR.
У наступному розділі пояснюється чому.

## Як клієнт TypeScript кешує дані

Клієнт TypeScript типово використовує кеш із приватним сховищем у пам’яті для кожного
клієнта. Він відрізняється від клієнта Python особливостями, які демонструють тести:

| Поведінка | Python `mcp` 2.3.0 | Клієнт TypeScript 2.4.0 |
| --- | --- | --- |
| Список без курсора | Кешує лише першу сторінку. | Обходить усі сторінки й кешує один зведений результат із підказками першої сторінки. За відсутності кешу список тут спричиняє два запити. |
| Список із курсором, зокрема `""` | Завжди звертається до сервера. Помилка `-32602` видаляє з кешу першу сторінку. | Завжди звертається до сервера. Помилка `-32602` нічого не видаляє з кешу, тому лабораторна робота проходить `cacheMode: 'refresh'` і може початися знову. |
| Приватний розділ | `CacheConfig(partition=...)` | Параметр `cachePartition` параметр. |
| Годинник | `CacheConfig(clock=...)` | `Date.now`, зчитується під час створення клієнта. У тестах імітується `Date` спершу. |
| Зміна списку або оновлення ресурсу в `subscriptions/listen` потоці | SDK автоматично видаляє запис із кешу. | SDK автоматично видаляє запис із кешу. |
| Результат, отриманий через `input_required`, або повторна спроба з початковими даними | Ніколи не кешується. | `readResource()` кешує кінцевий результат автоматично виконаного обміну, ключем якого є лише URI, і повертає цей запис під час наступної повторної спроби з початковими даними. |

У специфікації зазначено, що результати повторної спроби, яка містить `inputResponses` або
`requestState` **НЕ ПОВИННІ** кешуватися. Також зазначено, що клієнти **НЕ ПОВИННІ** повертати
кешовану відповідь на запит, метод або параметри якого відрізняються від
запиту, що її створив. Останній рядок порушує обидва правила. Це
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` підтверджує canary-тест: повторна спроба з початковими даними `json` отримує з кешу `csv` звіт.

Тому клієнт лабораторної роботи встановлює `inputRequired: { autoFulfill: false }`. Тоді
`readResource()` відхиляє результат `input_required` із
`UNSUPPORTED_RESULT_TYPE`, а `readWithInput()` виконує кожен раунд через
`client.request()`, який ніколи не читає відповіді з кешу й не записує їх туди. Якщо
canary-тест почне завершуватися невдало після оновлення SDK, перевірте примітки до випуску, перш ніж
прибирати цей захист.

У специфікації кожна сторінка описується як відповідь, яку можна кешувати окремо.
Зведений результат — це рішення SDK; тут воно залишається безпечним, оскільки
сервер застосовує одну й ту саму `cacheScope` до кожної сторінки, як того вимагає
специфікація.

## Перевірка

```powershell
npm test
```

Очікуйте `pass 8` і `fail 0`. Тести запускають сервер у тому самому процесі через
Streamable HTTP із власним `fetch`, тож жоден порт не прослуховується. Тестові
токени `Bearer local-alice` і `Bearer local-bob` імітують
перевірені облікові дані; це не справжня автентифікація.

Для практичної перевірки змініть `cachePartition()` так, щоб він повертав сталу величину, і запустіть
тести ще раз. Тест перемикання користувача завершується невдало, бо Бобу повертається кешований профіль Аліси:
Профіль із кешу:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Відновіть хеш, перш ніж продовжити.

## Походження вихідного коду

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` і
  `ClientResponseCache` в опублікованому `dist` пакеті.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` і `acceptedContent()`.
- [Специфікація кешування](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  і [специфікація пагінації](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->