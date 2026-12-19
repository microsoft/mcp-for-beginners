# Памятка по миграции TypeScript

> Этот урок рассчитан на [спецификацию MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Используйте эту памятку, чтобы перенести сервер и клиент MCP на TypeScript с версии v1
`@modelcontextprotocol/sdk` пакета ((от 2025-11-25 и более ранних версий)) на v2.4.0
модульные пакеты (2026-07-28). Все названия API здесь сверены с
[тегом v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
исходного кода SDK.

> [!IMPORTANT]
> Шаг 5 выполнялся с Node.js 26.14.0 и Python 3.13.14 (2026-12-04). Остальные
> фрагменты не запускались отдельно. Названия API и описанное поведение
> взяты из помеченного тегом исходного кода и документации, на которые есть ссылки в каждом разделе.

Два официальных руководства:

- [Переход с v1.x на v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  перенос пакетов.
- [Поддержка ревизии от 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  перенос протокола. Номера строк ниже относятся к этому файлу, если не указано иное.

## Шаг 1: откажитесь от монолитного v1

В v1 всё поставлялось в составе `@modelcontextprotocol/sdk`. В v2 это разделено:

| Пакет | Версия | Что из него импортировать |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio находится в подпути `./stdio` : `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio находится в подпути `./stdio` : `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Константы `*Schema` Zod. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. У адаптера Node собственная последовательность версий. |

Запускайте codemod в корне пакета, а не в `./src`, поскольку он также переписывает
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemod обрабатывает большинство переименований. Вот те, что вы заметите:

- **Импорты Stdio переносятся в подпуть**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` превращается в
  `@modelcontextprotocol/client/stdio`.
- **Вариативный аргумент `server.tool()` удалён**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Используйте `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` теперь `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Локальные ошибки — это `SdkError`, а ошибки HTTP — это
  `SdkHttpError` с типизированным `.status`.

## Шаг 2: после одного лишь обновления всё ещё используется версия 2025-11-25

Перенос пакетов не меняет протокол передачи данных. В руководстве по обновлению это указано в шаге 7
(`SKILL.md` L38-44): сервер, который по-прежнему вызывает
`server.connect(new StdioServerTransport())` обслуживает только клиентов эпохи 2025 года, а
«клиент, зафиксированный на версии 2026-07-28, не может к нему подключиться». На стороне клиента
«По умолчанию `Client.connect()` выполняет то же рукопожатие `initialize` 2025 года
что и v1.x, байт в байт» (L43-44).

Таким образом, клиент, созданный вручную с настройками по умолчанию, всё ещё является устаревшим клиентом:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Шаг 3: включите поддержку на клиенте

Добавьте `versionNegotiation` в параметры клиента (L47-58;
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

`VersionNegotiationMode` находится `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
и `getNegotiatedProtocolVersion()` находятся в `client.ts` L1397 и L1386.

| `mode` | Поведение при подключении к узлу, поддерживающему только версию 2025 года |
| --- | --- |
| отсутствует или `'legacy'` (по умолчанию) | Проверка не выполняется. `initialize`, как и в v1. |
| `'auto'` | Выполняется проверка `server/discover`, затем происходит переход к `initialize`. `getProtocolEra()` возвращает `'legacy'`. |
| `{ pin: '2026-07-28' }` | Без перехода к запасному варианту. `connect()` отклоняет подключение с ошибкой `SdkError(EraNegotiationFailed)` (L57-58; «в режиме фиксации версии перехода к запасному варианту нет» в `versionNegotiation.ts` L528-530). |

Строка с фиксацией версии — это правило этой практической работы «незаметное понижение версии завершается ошибкой», встроенное в SDK.

### Что `'auto'` считает признаком эпохи

Политика проверок в руководстве (L68-89) соответствует правилам спецификации для
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
и
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
обратной совместимости и строже, чем Python SDK 2.3.0, в отношении аутентификации:

- **Аутентификация никогда не определяет эпоху.** «HTTP `401` или `403` отклонение проверки
  никогда не является признаком эпохи». `connect()` отклоняет запрос с `SdkHttpError` , код которого —
  `ClientHttpAuthentication` или `ClientHttpForbidden`, и не переходит к запасному варианту
  (L75-82). В исходном коде проверка классифицирует это как `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Ошибка 5xx также не является признаком эпохи.** Запрос отклоняется с
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Тайм-ауты зависят от транспорта.** В stdio отсутствие ответа в течение `timeoutMs`
  означает устаревшую версию, поэтому клиент переходит к запасному варианту. В HTTP запрос отклоняется с
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` находится в
  `versionNegotiation.ts` L53.
- **Проверка stdio выполняется в отдельном дочернем процессе.** В `StdioClientTransport`,
  SDK выполняет проверку из второго кратковременно запущенного процесса. Собственный процесс сеанса
  не видит `server/discover` (L91-98). Причина, указанная в руководстве: серверы rmcp завершают работу
  при любом запросе, поступившем до `initialize`. Поэтому в записи обмена TypeScript по протоколу
  проверка не будет видна так же, как в трассировке Python из этой практической работы, если выбран переход к запасному варианту
  . Записывайте работу дочернего процесса или проверьте `getProtocolEra()`.

В руководстве также указано, кому не следует выбирать по умолчанию `'auto'`: CLI с запуском отдельного процесса для каждого вызова
и средства отладки, поскольку проверка меняет записанные сеансы обмена (L118-123).

## Шаг 4: обслуживайте обе эпохи на сервере

Созданный на основе `McpServer` сервер не меняется. Меняется его точка входа.

**Stdio.** Замените `await server.connect(new StdioServerTransport())` на
`serveStdio(() => buildServer())` из `@modelcontextprotocol/server/stdio`
(L197-213). Передайте `{ legacy: 'reject' }` , чтобы отклонять подключения эпохи 2025 года. Параметр
объявлен как `legacy?: 'serve' | 'reject'` в
`packages/server/src/server/serveStdio.ts` L98, а `serveStdio` находится в L375.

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
(L138-155; `createMcpHandler.ts` L682). По умолчанию он `legacy: 'stateless'`
обслуживает запросы эпохи 2025 года без сеансов и `'reject'` отклоняет их
(`createMcpHandler.ts` L168). В Node оберните его один раз с помощью `toNodeHandler(handler)`
из `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Если у вас есть HTTP-сервер v1 с сеансами, направляйте трафик 2025 года к нему, используя
`isLegacyRequest(request)` перед `{ legacy: 'reject' }` обработчиком
(L157-174).

Собственный пример SDK с
[поддержкой обеих эпох](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
показывает оба варианта: `serveStdio(buildServer)` (`server.ts` L47) и
`createMcpHandler(buildServer)` (`server.ts` L50), а клиент подключается
один раз с `mode: 'legacy'` и один раз с `mode: 'auto'` (`client.ts` L24-43).

## Шаг 5: запустите общий сеанс обмена

В [решении на TypeScript для урока по stateless core](../../17-stateless-core/solution/typescript/README.md)
уже используются `serveStdio(..., { legacy: 'reject' })` и
`createMcpHandler(..., { legacy: 'reject' })` с пакетами, зафиксированными на версии 2.4.0
и адаптером Node версии 2.1.2. Используйте Node.js 26.14.0 и Python 3.13.17. Из
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Ожидается, что `Ran 1 test` и `OK`. `npm test` запускает этот сеанс обмена после
собственного `test_protocol.py`урока, а примеры CI запускают `npm test`Тест
повторно воспроизводит общий
[сеанс обмена по протоколу](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), тот же, что и
всех остальных языках.

### Известная проблема: stdio в SDK 2.4.0 проверяет версию только при открытии

Согласно спецификации, если сервер не поддерживает запрошенную версию, он
**ДОЛЖЕН** ответить `UnsupportedProtocolVersionError`, а «сервер
принимает или отклоняет каждый запрос независимо»
([Согласование версии протокола](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

В SDK 2.4.0 `serveStdio` классифицируются только начальные сообщения. После
первого современного запроса, который не является `server/discover`, соединение фиксируется на этой версии
и последующие запросы передаются серверу напрямую, без проверки версии. Это выявил
этап `unsupported-version` сеанса обмена: после `tools/list` в
`2026-07-28`сервер, `tools/list` заявляющий `1900-01-01` , вернул результат вместо
. Это не затрагивает обработчик HTTP, поскольку он проверяет каждый запрос. `-32022`Обработчик HTTP не затронут, поскольку он проверяет каждый запрос.

Сервер из урока обходит эту проблему с помощью небольшого `VersionCheckedStdio`
транспорта, переданного через параметр `serveStdio`в `transport` Транспорт
отвечает на любой запрос, в котором заявлена неподдерживаемая версия, сообщением `-32022` и значениями
`supported` и `requested` , а все остальное пропускает. Удалите
после выхода версии SDK, проверяющей каждый запрос stdio. **НЕ ПРОВЕРЕНО:** исправляет ли это более поздняя версия SDK. Для этого курса не создавалась задача в upstream-репозитории.
Для этого курса не создавалась задача в upstream-репозитории.
Для этого курса не создавалась задача в upstream-репозитории.

## Шаг 6: выполните упражнение со старым узлом

В [решении упражнения со старым узлом на TypeScript](../solution/typescript/README.md) используется
`@modelcontextprotocol/client` версия 2.4.0 для работы с теми же неизменяемыми узлами Python, что и
решение на Python, и записывается каждое сообщение в сети. Используйте Node.js
26.14.0 и Python версии 3.10 или новее. Из
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Ожидается, что `tests 30` и `pass 30`. Тесты подтверждают таблицу режимов из шага 3:
`'auto'` сохраняет современный режим при работе с узлом от 2026-07-28 и переходит к `initialize`
при любом ответе на проверку для устаревшей версии, а `{ pin: '2026-07-28' }` отклоняет запрос с ошибкой
`EraNegotiationFailed` до `initialize`. Также были обнаружены следующие детали,
не упомянутые в пунктах шага 3:

- **Проверка в дочернем процессе скрывает эпоху от вашей собственной трассировки.** При использовании
  `StdioClientTransport`в трассировке сеанса нет `server/discover`, поэтому она
  не может подтвердить `2026-07-28` ни то, ни другое. Пустой подкласс
  `StdioClientTransport` выполняет проверку в собственном процессе сеанса, где вы можете
  записать её.
- **Ответ 403 может выйти наружу как `InsufficientScopeError`.** Простой ответ 403 приводит к
  `SdkHttpError(ClientHttpForbidden)`, но ответ 403 с
  `error="insufficient_scope"` и без поставщика OAuth приводит к
  `InsufficientScopeError`, что не является `SdkError`. Ни один из вариантов не отправляет
  `initialize`.
- **В stdio ошибка доступа при пробном запросе действительно определяет эпоху.** Если
  проверка получает `-32010`, `'auto'` считает это устаревшим форматом и отправляет `initialize`.
  Используйте режим pin или самостоятельно запретите резервный вариант — именно так
  `refusePermissionFallback()` и поступает. Эта защита — практика этой лабораторной работы, а не
  правило спецификации.
- **Для проверки выходных данных нужно `listTools()` сначала.** `callTool()` отклонять
  структурированное содержимое, нарушающее контракт инструмента `outputSchema`, в обеих эпохах, но
  только если ранее `listTools()` схема была кэширована.

Вернуться к [обзору урока](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->