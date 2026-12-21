# Картка міграції TypeScript

> Цей урок орієнтовано на [специфікацію MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Скористайтеся цією карткою, щоб перенести сервер і клієнт MCP на TypeScript із версії v1
`@modelcontextprotocol/sdk` пакета (від 2025-11-25 і старіших) до v2.4.0
модульних пакетів (2026-07-28). Усі назви API тут звірено з
[тегом v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
вихідного коду SDK.

> [!IMPORTANT]
> Крок 5 виконано з Node.js 26.14.0 і Python 3.13.14 (2026-12-04). Інші
> фрагменти коду не запускали окремо. Назви API та цитований опис поведінки
> взято з вихідного коду з відповідним тегом і документації, на які є посилання в кожному розділі.

Два офіційні посібники:

- [Оновлення з v1.x до v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  перенесення пакетів.
- [Підтримка редакції 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  перенесення протоколу. Наведені нижче номери рядків стосуються цього файлу, якщо не зазначено інше.

## Крок 1: Відмовтеся від монолітного пакета v1

У v1 усе постачалося в `@modelcontextprotocol/sdk`. У v2 усе розділено на окремі частини:

| Пакет | Версія | Що з нього імпортувати |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio міститься в підшляху `./stdio` : `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio міститься в підшляху `./stdio` : `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` константи. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Версії адаптера Node мають окрему нумерацію. |

Запускайте codemod у корені пакета, а не в `./src`, оскільки він також переписує
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemod виконує більшість перейменувань. Ось ті, що впадають в око:

- **Імпорти Stdio переміщено до підшляху**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` стає
  `@modelcontextprotocol/client/stdio`.
- **Варіативний параметр `server.tool()` видалено**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Використовуйте `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` тепер `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Локальні помилки — це `SdkError`, а помилки HTTP — це
  `SdkHttpError` із типізованим `.status`.

## Крок 2: Саме оновлення все ще використовує версію 2025-11-25

Переміщення пакетів не змінює протокол обміну. У посібнику з оновлення про це сказано на кроці 7
(`SKILL.md` L38-44): сервер, який і далі викликає
`server.connect(new StdioServerTransport())` обслуговує лише клієнтів епохи 2025, а
«клієнт, закріплений за версією 2026-07-28, не може під’єднатися до нього». На боці клієнта
За замовчуванням `Client.connect()` виконує те саме рукостискання 2025 року `initialize` рукостискання
що й v1.x, побайтно» (L43-44).

Тож клієнт із параметрами за замовчуванням, створений вручну, усе ще є застарілим клієнтом:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Крок 3: Увімкніть підтримку на клієнті

Додайте `versionNegotiation` до параметрів клієнта (L47-58;
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` є `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
а `getNegotiatedProtocolVersion()` на рівні `client.ts` L1397 і L1386.

| `mode` | Що відбувається у взаємодії з вузлом, який підтримує лише версію 2025 року |
| --- | --- |
| відсутній або `'legacy'` (типовий) | Перевірки немає. `initialize`, як і у v1. |
| `'auto'` | Виконує перевірку `server/discover`, а потім переходить до `initialize`. `getProtocolEra()` повертає `'legacy'`. |
| `{ pin: '2026-07-28' }` | Резервного переходу немає. `connect()` відхиляє запит із помилкою `SdkError(EraNegotiationFailed)` (L57-58; «у режимі закріплення резервного переходу немає» на `versionNegotiation.ts` L528-530). |

Рядок для режиму закріплення в цьому практичному завданні реалізує правило «непомітне зниження версії завершується помилкою».

### Що `'auto'` вважає ознакою епохи

Політика перевірки в посібнику (L68-89) відповідає правилам зворотної сумісності специфікації для
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
і
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
, але щодо автентифікації вона суворіша, ніж у Python SDK 2.3.0:

- **Автентифікація ніколи не визначає епоху.** «Відповідь HTTP `401` або `403` відхилення перевірки — це
  ніколи не ознака епохи». `connect()` відхиляє запит із помилкою `SdkHttpError` з кодом
  `ClientHttpAuthentication` або `ClientHttpForbidden`, не переходячи до резервного варіанта
  (L75-82). У вихідному коді перевірка класифікує її як `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Відповідь 5xx також не є ознакою епохи.** Запит відхиляється з помилкою
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Час очікування залежить від транспорту.** Для stdio відсутність відповіді протягом `timeoutMs`
  означає застарілу версію, тож клієнт переходить до резервного варіанта. Для HTTP запит відхиляється з помилкою
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` знаходиться на рівні
  `versionNegotiation.ts` L53.
- **Перевірка stdio виконується в дочірньому процесі.** Для `StdioClientTransport`,
  SDK виконує перевірку в окремому короткоживучому процесі. Власний процес сеансу
  не бачить `server/discover` (L91-98). Причина, наведена в посібнику: сервери rmcp завершують роботу
  у разі будь-якого запиту, отриманого до `initialize`. Тому запис обміну даними TypeScript
  під час резервного переходу не покаже перевірку так, як це видно у трасуванні Python з цього практичного завдання
  . Запишіть дані дочірнього процесу або перевірте `getProtocolEra()`.

У посібнику також зазначено, кому не слід використовувати типове значення `'auto'`: CLI із запуском окремого процесу для кожного виклику
та інструменти налагодження, оскільки перевірка змінює записані стенограми (L118-123).

## Крок 4: Підтримуйте обидві епохи на сервері

Сервер, зібраний на основі `McpServer` , не змінюється. Змінюється його точка входу.

**Stdio.** Замініть `await server.connect(new StdioServerTransport())` на
`serveStdio(() => buildServer())` з `@modelcontextprotocol/server/stdio`
(L197-213). Передайте `{ legacy: 'reject' }` щоб відхиляти підключення за версією 2025 року. Параметр
оголошено як `legacy?: 'serve' | 'reject'` на рівні
`packages/server/src/server/serveStdio.ts` L98, а `serveStdio` розташовано на рівні L375.

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**HTTP.** Використовуйте `createMcpHandler(factory)` з `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). За замовчуванням він `legacy: 'stateless'`
обслуговує запити версії 2025 року без сеансів і `'reject'` відхиляє їх
(`createMcpHandler.ts` L168). У Node обгорніть його один раз за допомогою `toNodeHandler(handler)`
з `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Якщо у вас є HTTP-сервер v1 із сеансами, спрямовуйте запити версії 2025 року до нього, розмістивши
`isLegacyRequest(request)` перед обробником `{ legacy: 'reject' }` запитів
(L157-174).

Власний приклад SDK
[підтримки обох епох](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
показує обидва варіанти: `serveStdio(buildServer)` (`server.ts` L47) і
`createMcpHandler(buildServer)` (`server.ts` L50), а клієнт підключається
один раз за допомогою `mode: 'legacy'` і один раз за допомогою `mode: 'auto'` (`client.ts` L24-43).

## Крок 5: Запустіть спільну стенограму

У [розв’язанні уроку TypeScript про stateless core](../../17-stateless-core/solution/typescript/README.md)
вже використовуються `serveStdio(..., { legacy: 'reject' })` і
`createMcpHandler(..., { legacy: 'reject' })` з пакетами, закріпленими на версії 2.4.0
та адаптером Node версії 2.1.2. Використовуйте Node.js 26.14.0 і Python 3.13.17. Із
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Очікуйте, що `Ran 1 test` і `OK`. `npm test` запустить цю стенограму після власного
кроку уроку `test_protocol.py`, а зразкові запуски CI — `npm test`. Тест
відтворює спільну
[стенограму обміну даними](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), ту саму
, яку відтворюють усі інші мови.

### Відома проблема: stdio у SDK 2.4.0 перевіряє версію лише під час відкриття з’єднання

Специфікація вимагає, щоб сервер, який не підтримує запитану версію,
**ОБОВ’ЯЗКОВО** відповідав `UnsupportedProtocolVersionError`, а також зазначає, що «сервер
приймає або відхиляє кожен запит незалежно від інших»
([Узгодження версії протоколу](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

У SDK 2.4.0 `serveStdio` класифікує лише початкові повідомлення. Після
першого сучасного запиту, який не є `server/discover`, з’єднання закріплюється за версією
і наступні запити надсилаються безпосередньо серверу, без перевірки версії. Цей випадок виявив
крок `unsupported-version` стенограми: після `tools/list` на рівні
`2026-07-28`, сервер `tools/list` із заявленою версією `1900-01-01` повернув результат замість
. Обробник HTTP не має цієї проблеми, оскільки перевіряє кожен запит. `-32022`Обробник HTTP не має цієї проблеми, оскільки перевіряє кожен запит.

Сервер у цьому уроці обходить проблему за допомогою невеликого `VersionCheckedStdio`
транспорту, переданого через параметр `serveStdio`у `transport` транспорті
відповідає на будь-який запит із непідтримуваною заявленою версією повідомленням `-32022` та значеннями
`supported` і `requested` , а решту запитів пропускає далі. Приберіть
його, коли у випуску SDK з’явиться перевірка кожного запиту stdio. **НЕ ПЕРЕВІРЕНО:** чи
у пізнішій версії SDK виправлено цю проблему. У межах цього
курсу не створювали запитів на виправлення у вищестоящому проєкті.

## Крок 6: Виконайте вправу зі старим вузлом

У [розв’язанні TypeScript для старого вузла](../solution/typescript/README.md) виконується
`@modelcontextprotocol/client` версія 2.4.0 проти тих самих незмінних вузлів Python, що й у розв’язанні Python,
і записується кожне повідомлення в мережі. Використовуйте Node.js
26.14.0 і Python 3.10 або новішої версії. Із
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Очікуйте, що `tests 30` і `pass 30`підтвердять таблицю режимів із кроку 3:
`'auto'` залишається в сучасному режимі для вузла з версією 2026-07-28, переходить на `initialize`
для кожної відповіді на перевірку застарілої версії та `{ pin: '2026-07-28' }` відхиляє запит із помилкою
`EraNegotiationFailed` перед `initialize`. Крім того, було помічено такі деталі,
яких не зазначено в пунктах кроку 3:

- **Перевірка в дочірньому процесі приховує епоху у вашому трасуванні.** За допомогою
  `StdioClientTransport`у трасуванні сеансу немає `server/discover`, тож воно
  не може нічого довести `2026-07-28` . Порожній підклас
  `StdioClientTransport` виконує перевірку в процесі самого сеансу, де її можна
  записати.
- **Відповідь 403 може повернутися як `InsufficientScopeError`.** Звичайна відповідь 403 дає
  `SdkHttpError(ClientHttpForbidden)`, але відповідь 403 із
  `error="insufficient_scope"` і без постачальника OAuth дає
  `InsufficientScopeError`, що не є `SdkError`. Ні те, ні інше не надсилає
  `initialize`.
- **У stdio помилка прав доступу під час пробного запиту справді визначає покоління.** Якщо
  пробний запит отримує `-32010`, `'auto'` трактує це як застарілий режим і надсилає `initialize`.
  Використовуйте режим pin або самостійно відмовтеся від цього резервного переходу, як це робить розв’язок
  `refusePermissionFallback()` робить. Цей захист — практика цієї лабораторної роботи, а не
  правило специфікації.
- **Перевірка виводу потребує `listTools()` спершу.** `callTool()` відхиляє
  структурований вміст, який порушує правила інструмента `outputSchema`, в обох поколіннях, але
  лише якщо раніше `listTools()` кешував схему.

Повернутися до [огляду уроку](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->