# Карточка миграции TypeScript

> Этот урок посвящён [спецификации MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Используйте эту карточку, чтобы перевести сервер и клиент MCP на TypeScript с пакета v1
`@modelcontextprotocol/sdk` пакета (2025-11-25 и более ранних версий) на модульные пакеты v2.4.0
модульные пакеты (2026-07-28). Все названия API здесь сверены с
[тегом v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
исходного кода SDK.

> [!IMPORTANT]
> Шаг 5 выполнен с Node.js 26.14.0 и Python 3.13.14 (2026-12-04).
> Остальные примеры отдельно не запускались. Названия API и описания поведения
> взяты из исходного кода с указанным тегом и документации, ссылки на которые приведены в каждом разделе.

Два официальных руководства:

- [Переход с v1.x на v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  переход на новые пакеты.
- [Поддержка версии 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  переход на новую версию протокола. Приведённые ниже номера строк относятся к этому файлу, если не указано иное.

## Шаг 1: Откажитесь от монолита v1

В v1 всё поставлялось в `@modelcontextprotocol/sdk`. В v2 содержимое разделено:

| Пакет | Версия | Что из него импортируется |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio находится по вложенному пути `./stdio` : `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio находится по вложенному пути `./stdio` : `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Константы Zod `*Schema` . |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Адаптер Node имеет собственную последовательность версий. |

Запускайте codemod в корне пакета, а не в `./src`, поскольку он также переписывает
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` строки 21–26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemod выполняет большую часть переименований. Вот изменения, которые вы заметите:

- **Импорты Stdio перемещены на вложенный путь**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  строки 14–30). `@modelcontextprotocol/sdk/client/stdio.js` заменяется на
  `@modelcontextprotocol/client/stdio`.
- **Вариадический `server.tool()` удалён**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  строки 3–17). Используйте `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` теперь называется `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  строки 5–9, 33–35). Локальные сбои представлены как `SdkError`, а сбои HTTP — как
  `SdkHttpError` с типизированным `.status`.

## Шаг 2: После обновления по-прежнему используется протокол 2025-11-25

Переход на новые пакеты не меняет протокол обмена. Об этом сказано в шаге 7 руководства по обновлению
(`SKILL.md` строки 38–44): сервер, который по-прежнему вызывает
`server.connect(new StdioServerTransport())` , обслуживает только клиентов эпохи 2025 года, и
«клиент, закреплённый на 2026-07-28, не может к нему подключиться». На стороне клиента
«по умолчанию `Client.connect()` выполняет то же рукопожатие 2025 года `initialize` ,
что и v1.x, байт в байт» (строки 43–44).

Таким образом, созданный вручную клиент с настройками по умолчанию всё ещё является устаревшим клиентом:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Шаг 3: Включите новую версию на клиенте

Добавьте `versionNegotiation` в параметры клиента (строки 47–58;
`packages/client/src/client/client.ts` строка 234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` находится в `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` строка 90). `getProtocolEra()`
и `getNegotiatedProtocolVersion()` находятся в строках `client.ts` 1397 и 1386.

| `mode` | Что происходит при взаимодействии с узлом, поддерживающим только версию 2025 года |
| --- | --- |
| отсутствует или `'legacy'` (по умолчанию) | Проверки нет. `initialize`, как в v1. |
| `'auto'` | Проверяет `server/discover`, затем возвращается к `initialize`. `getProtocolEra()` возвращает `'legacy'`. |
| `{ pin: '2026-07-28' }` | Возврата к старой версии нет. `connect()` завершается ошибкой `SdkError(EraNegotiationFailed)` (строки 57–58; «в режиме закрепления возврата нет» в `versionNegotiation.ts` строках 528–530). |

Строка с закреплённой версией соответствует правилу этой лабораторной работы «тихий переход на старую версию завершается ошибкой», встроенному в SDK.

### Что `'auto'` считает признаком эпохи протокола

Политика проверки в руководстве (строки 68–89) соответствует правилам обратной совместимости спецификации для
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
и
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
и строже, чем в Python SDK 2.3.0, в отношении аутентификации:

- **Аутентификация никогда не определяет эпоху протокола.** «Ответ HTTP `401` или `403` , отклоняющий проверку,
  никогда не является признаком эпохи протокола». `connect()` завершается ошибкой `SdkHttpError` с кодом
  `ClientHttpAuthentication` или `ClientHttpForbidden`и не возвращается к старой версии
  (строки 75–82). В исходном коде проверка классифицирует это как `'auth-required'`
  (`versionNegotiation.ts` строка 410).
- **Ответ 5xx тоже не является признаком эпохи протокола.** Выполнение завершается ошибкой
  `SdkHttpError(EraNegotiationFailed)` (строки 82–83).
- **Тайм-ауты зависят от транспорта.** Для stdio отсутствие ответа в течение `timeoutMs`
  указывает на старую версию, поэтому клиент возвращается к ней. Для HTTP выполнение завершается ошибкой
  `SdkError(RequestTimeout)` (строки 83–87). `timeoutMs` находится в
  `versionNegotiation.ts` строке 53.
- **Проверка stdio выполняется в отдельном процессе.** При использовании `StdioClientTransport`SDK
  выполняет проверку из второго, кратковременного процесса. Собственный процесс сеанса
  никогда не получает `server/discover` (строки 91–98). В руководстве указана причина: серверы rmcp завершают работу
  при любом запросе, поступившем до `initialize`. Поэтому запись обмена TypeScript
  при возврате к старой версии не покажет проверку так, как трассировка Python в этой лабораторной работе.
  Запишите отдельный процесс или проверьте `getProtocolEra()`.

В руководстве также указано, кому не следует использовать по умолчанию `'auto'`: инструментам CLI, создающим процесс для каждого вызова,
и средствам отладки, поскольку проверка меняет записанные протоколы обмена (строки 118–123).

## Шаг 4: Поддержите обе эпохи протокола на сервере

Сервер, построенный на `McpServer` , не меняется. Меняется его точка входа.

**Stdio.** Замените `await server.connect(new StdioServerTransport())` на
`serveStdio(() => buildServer())` из `@modelcontextprotocol/server/stdio`
(строки 197–213). Передайте `{ legacy: 'reject' }` , чтобы отклонять начальные запросы эпохи 2025 года. Параметр
объявлен как `legacy?: 'serve' | 'reject'` в
`packages/server/src/server/serveStdio.ts` строке 98, а `serveStdio` находится в строке 375.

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

**HTTP.** Используйте `createMcpHandler(factory)` из `@modelcontextprotocol/server`
(строки 138–155; `createMcpHandler.ts` строка 682). Его значение по умолчанию `legacy: 'stateless'`
обслуживает запросы эпохи 2025 года без сеансов, а `'reject'` отклоняет их
(`createMcpHandler.ts` L168). В Node оберните его один раз с помощью `toNodeHandler(handler)`
from `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Если у вас есть HTTP-сервер v1 с состоянием сеанса, направляйте на него трафик 2025 года с помощью
`isLegacyRequest(request)` перед `{ legacy: 'reject' }` обработчиком
(L157-174).

Собственный SDK
[пример для двух эпох](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
показывает оба варианта: `serveStdio(buildServer)` (`server.ts` L47) и
`createMcpHandler(buildServer)` (`server.ts` L50), с клиентом, который подключается
один раз с `mode: 'legacy'` и один раз с `mode: 'auto'` (`client.ts` L24-43).

## Шаг 5. Запустите общий транскрипт

Решение [TypeScript-решение урока о stateless core](../../17-stateless-core/solution/typescript/README.md)
уже использует `serveStdio(..., { legacy: 'reject' })` и
`createMcpHandler(..., { legacy: 'reject' })` с пакетами, зафиксированными на версии 2.4.0
и Node-адаптером версии 2.1.2. Используйте Node.js 26.14.0 и Python 3.13.17. Из каталога
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Ожидается `Ran 1 test` и `OK`. `npm test` запускает этот транскрипт после
собственного для урока `test_protocol.py`, а пример запуска CI `npm test`. Тест
воспроизводит общий
[транскрипт обмена по сети](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), тот же самый
который воспроизводят все остальные языки.

### Известная проблема: stdio в SDK 2.4.0 проверяет версию только при открытии

В спецификации сказано, что если сервер не поддерживает запрошенную версию, он
**ДОЛЖЕН** ответить с `UnsupportedProtocolVersionError`, и что «сервер
принимает или отклоняет каждый запрос независимо»
([Согласование версии протокола](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

В SDK 2.4.0 `serveStdio` классифицирует только начальные сообщения. После
первого современного запроса, который не является `server/discover`, соединение фиксируется
и последующие запросы отправляются прямо серверу без проверки версии. В
транскрипте `unsupported-version` этот шаг выявил проблему: после `tools/list` с
`2026-07-28`, запрос `tools/list` с заявленной `1900-01-01` вернул результат
вместо `-32022`. HTTP-обработчик не затронут, поскольку он проверяет каждый запрос.

Сервер урока обходит эту проблему с помощью небольшого `VersionCheckedStdio`
транспорта, передаваемого через `serveStdio`'s `transport` параметр. Транспорт
отвечает на любой запрос с неподдерживаемой версией `-32022` и
`supported` и `requested` значениями, а все остальное передает дальше. Удалите
его, когда в выпуске SDK появится проверка каждого запроса stdio. **НЕПРОВЕРЕНО:** исправляет ли это
более поздний выпуск SDK. В upstream не заводили issue по этому
курсу.

## Шаг 6. Выполните упражнение со старым узлом

Решение [TypeScript-решение для старого узла](../solution/typescript/README.md) запускает
`@modelcontextprotocol/client` версию 2.4.0 с теми же зафиксированными Python-узлами, что и
решение на Python, и записывает каждое сообщение в сети. Используйте Node.js
26.14.0 и Python 3.10 или новее. Из каталога
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Ожидается `tests 30` и `pass 30`. Тесты подтверждают таблицу режимов из шага 3:
`'auto'` остается в современном режиме при взаимодействии с узлом от 2026-07-28 и переключается на `initialize`
при любом ответе на проверочный запрос от старого узла, а также `{ pin: '2026-07-28' }` отклоняет запрос с
`EraNegotiationFailed` до `initialize`. Кроме того, тесты выявили следующие детали,
которые не указаны в пунктах шага 3:

- **Параллельная проверка скрывает эпоху в вашей собственной трассировке.** При использовании
  `StdioClientTransport`трассировка сеанса не содержит `server/discover`, поэтому она
  не может подтвердить `2026-07-28` ни один из вариантов. Пустой подкласс
  `StdioClientTransport` выполняет проверку в собственном процессе сеанса, где можно
  зафиксировать это.
- **Ответ 403 может пройти как `InsufficientScopeError`.** Обычный ответ 403 приводит к
  `SdkHttpError(ClientHttpForbidden)`, но ответ 403 с
  `error="insufficient_scope"` и без OAuth-провайдера приводит к
  `InsufficientScopeError`, что не является `SdkError`. Ни один из них не отправляет
  `initialize`.
- **При использовании stdio ошибка доступа при проверке действительно выбирает эпоху.** Если
  проверочный запрос получает `-32010`, `'auto'` считает его старым и отправляет `initialize`.
  Используйте режим pin или самостоятельно запретите откат, как это делает
  `refusePermissionFallback()` . Эта защита — практика этой лабораторной работы, а не
  требование спецификации.
- **Для проверки выходных данных требуется сначала `listTools()` проверить.** `callTool()` отклоняет
  структурированное содержимое, нарушающее `outputSchema`, в обеих эпохах, но
  только если предыдущий `listTools()` сохранил схему в кэше.

Вернуться к [обзору урока](../README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->