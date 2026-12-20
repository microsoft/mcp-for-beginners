# Карточка за миграция на TypeScript

> Този урок е насочен към [спецификацията MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Използвайте тази карточка, за да преминете с TypeScript MCP сървър и клиент от пакета v1
`@modelcontextprotocol/sdk` пакет (и по-стари версии) към модулните пакети v2.4.0
модулни пакети (2026-07-28). Имената на всички API тук бяха проверени спрямо
[тага v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
на изходния код на SDK.

> [!IMPORTANT]
> Стъпка 5 беше изпълнена с Node.js 26.14.0 и Python 3.13.14 (2026-12-04). Другите
> фрагменти не бяха изпълнени отделно. Имената на API и поведението в кавички
> са взети от изходния код с този таг и документацията, към която има връзки във всеки раздел.

Двата официални наръчника са:

- [Надграждане от v1.x до v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  преместването на пакета.
- [Поддръжка на редакцията от 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  преместването на протокола. Номерата на редовете по-долу се отнасят за този файл, освен ако не е посочено друго.

## Стъпка 1: Напуснете монолитния пакет v1

Във v1 всичко беше включено в `@modelcontextprotocol/sdk`. Във v2 пакетът е разделен:

| Пакет | Версия | Какво импортирате от него |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio е в подпътя `./stdio` : `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio е в подпътя `./stdio` : `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` константи. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Версията на Node адаптера има собствена последователност. |

Изпълнете codemod в корена на пакета, а не в `./src`, защото той също пренаписва
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

codemod обработва повечето преименувания. Ето кои ще забележите:

- **Импортите на Stdio се преместват в подпът**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` става
  `@modelcontextprotocol/client/stdio`.
- **Вариадичният параметър `server.tool()` е премахнат**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Използвайте `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` вече е `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Локалните грешки са `SdkError`, а грешките по HTTP са
  `SdkHttpError` с типизиран `.status`.

## Стъпка 2: Само надграждането все още използва 2025-11-25

Преместването на пакети не променя протокола. Наръчникът за надграждане го уточнява в стъпка 7
(`SKILL.md` L38-44): сървър, който все още извиква
`server.connect(new StdioServerTransport())` обслужва само клиенти от ерата на 2025 г., а
„клиент, фиксиран към 2026-07-28, не може да се свърже с него“. От страна на клиента,
„По подразбиране `Client.connect()` извършва същото ръкостискане от 2025 г. `initialize` на
като v1.x, байт по байт“ (L43-44).

Следователно клиент със зададени на ръка настройки по подразбиране все още е стар клиент:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Стъпка 3: Включете поддръжката от страна на клиента

Добавете `versionNegotiation` към опциите на клиента (L47-58;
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

`VersionNegotiationMode` е в `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
а `getNegotiatedProtocolVersion()` са на `client.ts` L1397 и L1386.

| `mode` | Какво се случва при свързване с партньор, който поддържа само 2025 г. |
| --- | --- |
| липсва или е `'legacy'` (по подразбиране) | Не се изпраща проба. `initialize`, както във v1. |
| `'auto'` | Изпраща проба `server/discover`, след което преминава към резервния вариант `initialize`. `getProtocolEra()` връща `'legacy'`. |
| `{ pin: '2026-07-28' }` | Няма резервен вариант. `connect()` отхвърля с `SdkError(EraNegotiationFailed)` (L57-58; „няма резервен вариант в режим на фиксиране“ на `versionNegotiation.ts` L528-530). |

Редът за фиксиране е правилото на тази лабораторна работа „тихото понижаване на версията се проваля“, вградено в SDK.

### Какво `'auto'` счита за признак за ерата

Политиката за пробите в наръчника (L68-89) съответства на правилата в спецификацията за
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
и
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
за обратна съвместимост, като при удостоверяването е по-строга от Python SDK 2.3.0:

- **Удостоверяването никога не определя ерата.** „HTTP `401` или `403` отхвърлянето на пробата
  никога не е признак за ерата.“ `connect()` отхвърля с `SdkHttpError` чийто код е
  `ClientHttpAuthentication` или `ClientHttpForbidden`, и не преминава към резервния вариант
  (L75-82). В изходния код пробата класифицира това като `'auth-required'`
  (`versionNegotiation.ts` L410).
- **И кодът 5xx не е признак за ерата.** Отхвърля с
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Изчакванията зависят от транспорта.** При stdio липсата на отговор в рамките на `timeoutMs`
  означава стара версия, затова клиентът преминава към резервния вариант. При HTTP отхвърля с
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` е на
  `versionNegotiation.ts` L53.
- **Пробата на stdio се изпълнява в паралелен процес.** При `StdioClientTransport`,
  SDK изпраща проби от втори, краткотраен процес. Собственият процес на сесията
  никога не вижда `server/discover` (L91-98). Причината, посочена в наръчника: rmcp сървърите излизат
  при всяка заявка, която пристигне преди `initialize`. Затова запис на протокола в TypeScript
  за преминаването към резервния вариант няма да показва пробата така, както го прави Python проследяването в тази лабораторна работа.
  Запишете паралелния процес или проверете `getProtocolEra()`.

В наръчника се казва също кои не бива да задават като стойност по подразбиране `'auto'`: CLI инструменти, които се стартират за всяко извикване,
и инструменти за отстраняване на грешки, защото пробата променя записаните транскрипти (L118-123).

## Стъпка 4: Обслужвайте и двете ери на сървъра

Сървър, създаден на базата на `McpServer` не се променя. Променя се входната му точка.

**Stdio.** Заменете `await server.connect(new StdioServerTransport())` с
`serveStdio(() => buildServer())` от `@modelcontextprotocol/server/stdio`
(L197-213). Подайте `{ legacy: 'reject' }` за да отказвате връзки от ерата на 2025 г. Опцията
е декларирана като `legacy?: 'serve' | 'reject'` на
`packages/server/src/server/serveStdio.ts` L98, а `serveStdio` е на L375.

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

**HTTP.** Използвайте `createMcpHandler(factory)` от `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). По подразбиране той `legacy: 'stateless'`
обслужва заявки от ерата на 2025 г. без сесии, а `'reject'` ги отказва
(`createMcpHandler.ts` L168). В Node го обвийте еднократно с `toNodeHandler(handler)`
от `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Ако имате HTTP сървър v1 със сесии, насочвайте трафика от 2025 г. към него с
`isLegacyRequest(request)` пред `{ legacy: 'reject' }` обработчик
(L157-174).

Собственият пример на SDK за
[двете ери](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
показва и двата варианта: `serveStdio(buildServer)` (`server.ts` L47) и
`createMcpHandler(buildServer)` (`server.ts` L50), като клиентът се свързва
веднъж с `mode: 'legacy'` и веднъж с `mode: 'auto'` (`client.ts` L24-43).

## Стъпка 5: Изпълнете общия транскрипт

Решението на TypeScript за [основния урок без състояние](../../17-stateless-core/solution/typescript/README.md)
вече използва `serveStdio(..., { legacy: 'reject' })` и
`createMcpHandler(..., { legacy: 'reject' })` пакети с фиксирана версия 2.4.0
и Node адаптер версия 2.1.2. Използвайте Node.js 26.14.0 и Python 3.13.17. От
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Очаквайте `Ran 1 test` и `OK`. `npm test` изпълнява този транскрипт след
собствения раздел на урока `test_protocol.py`, а примерните CI изпълнения са `npm test`Тестът
възпроизвежда общия
[транскрипт на протокола](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), същия, който
възпроизвежда всеки друг език.

### Известен проблем: stdio проверките в SDK 2.4.0 проверяват версията само при отваряне

Според спецификацията, ако сървърът не поддържа заявената версия, той
**ТРЯБВА** да отговори с `UnsupportedProtocolVersionError`, а „сървърът
приема или отхвърля всяка заявка независимо от останалите“
([Преговорите за версията на протокола](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

В SDK 2.4.0 `serveStdio` се класифицират само началните съобщения. След първата съвременна заявка, която не е
, връзката се фиксира `server/discover`и по-късните заявки се предават директно на сървъра без проверка на версията. Това
улови стъпката в
транскрипта `unsupported-version` : след `tools/list` на
`2026-07-28`, `tools/list` който твърдеше `1900-01-01` върна резултат вместо
на `-32022`. HTTP обработчикът не е засегнат, защото проверява всяка заявка.

Сървърът в урока заобикаля проблема с малък `VersionCheckedStdio`
транспорт, подаден чрез опцията `serveStdio`на `transport` Транспортът
отговаря на всяка заявка, която посочва неподдържана версия, с `-32022` и
`supported` и `requested` стойностите, а всичко останало предава нататък. Премахнете
го, когато дадена версия на SDK проверява всяка stdio заявка. **НЕПОТВЪРДЕНО:** дали по-нова
версия на SDK отстранява това. От името на този
курс не е подаден проблем нагоре по веригата.

## Стъпка 6: Изпълнете упражнението със стар партньор

Решението на [TypeScript за стар партньор](../solution/typescript/README.md) изпълнява
`@modelcontextprotocol/client` версия 2.4.0 спрямо същите замразени Python партньори като
решението на Python и записва всяко съобщение в протокола. Използвайте Node.js
26.14.0 и Python 3.10 или по-нова версия. От
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Очаквайте `tests 30` и `pass 30`. Тестовете потвърждават таблицата с режимите от стъпка 3:
`'auto'` остава в съвременен режим при свързване с партньор от 2026-07-28, преминава към `initialize`
при всеки отговор на пробата за стара версия и `{ pin: '2026-07-28' }` отхвърля с
`EraNegotiationFailed` преди `initialize`. Те също установиха следните подробности,
които не са уточнени в точките от стъпка 3:

- **Паралелната проба скрива ерата от собственото ви проследяване.** При
  `StdioClientTransport`, в проследяването на сесията няма `server/discover`, така че то
  не може да докаже `2026-07-28` нито едното. Празен подклас на
  `StdioClientTransport` изпраща проби в собствения процес на сесията, където можете да
  го запишете.
- **Код 403 може да се появи като `InsufficientScopeError`.** Гол код 403 дава
  `SdkHttpError(ClientHttpForbidden)`, но код 403 с
  `error="insufficient_scope"` и без OAuth доставчик дава
  `InsufficientScopeError`, което не е `SdkError`. Нито едното не изпраща
  `initialize`.
- **При stdio грешка с разрешенията при проверката действително избира епоха.** Ако
  проверката получи `-32010`, `'auto'` я приема за наследена и изпраща `initialize`.
  Използвайте режим pin или сами откажете резервния вариант, както
  `refusePermissionFallback()` го прави. Тази защита е практика в тази лабораторна работа, а не
  правило на спецификацията.
- **Валидирането на изхода изисква `listTools()` първо.** `callTool()` отхвърля
  структурирано съдържание, което нарушава `outputSchema`, и в двете епохи, но
  само когато по-ранен `listTools()` е кеширал схемата.

Върнете се към [прегледа на урока](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->