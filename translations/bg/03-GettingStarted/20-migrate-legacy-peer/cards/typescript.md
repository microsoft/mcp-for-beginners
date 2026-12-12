# Карта за миграция на TypeScript

> Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Използвайте тази карта, за да прехвърлите TypeScript MCP сървър и клиент от монолитния пакет v1
`@modelcontextprotocol/sdk` пакет (от 2025-11-25 и по-рано) към v2.4.0
модулни пакети (2026-07-28). Всички имена на API тук бяха проверени спрямо
[тага v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
на изходния код на SDK.

> [!IMPORTANT]
> Стъпка 5 беше изпълнена с Node.js 26.14.0 и Python 3.13.14 (2026-12-04). Другите
> фрагменти не бяха изпълнявани поотделно. Имената на API и цитираните описания на поведението им
> са взети от маркирания изходен код и документацията, към които има връзки във всеки раздел.

Двата официални наръчника са:

- [Надграждане от v1.x до v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  преместването на пакетите.
- [Поддръжка на ревизията от 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  преместването на протокола. Номерата на редовете по-долу се отнасят за този файл, освен ако не е посочено друго.

## Стъпка 1: Оставете монолита v1 зад гърба си

Във v1 всичко беше включено в `@modelcontextprotocol/sdk`. Във v2 пакетите са разделени:

| Пакет | Версия | Какво импортирате от него |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio е в подпътя `./stdio` : `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio е в подпътя `./stdio` : `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` константи. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Версионирането на Node адаптера е отделно. |

Изпълнете codemod в корена на пакета, а не в `./src`, защото той също пренаписва
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemod се справя с повечето преименувания. Ето кои ще забележите:

- **Импортите на Stdio се преместват в подпът**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` става
  `@modelcontextprotocol/client/stdio`.
- **Вариадичният `server.tool()` е премахнат**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Използвайте `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` вече е `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Локалните грешки са `SdkError`, а HTTP грешките са
  `SdkHttpError` с типизиран `.status`.

## Стъпка 2: Самото надграждане все още използва версията от 2025-11-25

Преместването на пакетите не променя протокола по мрежата. В стъпка 7 ръководството за надграждане го казва изрично
(`SKILL.md` L38-44): сървър, който все още извиква
`server.connect(new StdioServerTransport())` обслужва само клиенти от ерата на 2025 г., а
„клиент, фиксиран към 2026-07-28, не може да се свърже с него“. От страна на клиента,
„По подразбиране `Client.connect()` изпълнява същото ръкостискане от `initialize` ерата на 2025 г.
като v1.x, побайтно“ (L43-44).

Следователно клиент с ръкостискане по подразбиране, създаден ръчно, все още е наследен клиент:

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

`VersionNegotiationMode` се намира в `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
а `getNegotiatedProtocolVersion()` са на `client.ts` L1397 и L1386.

| `mode` | Какво се случва при свързване с партньор, който поддържа само версия от 2025 г. |
| --- | --- |
| липсва или е `'legacy'` (по подразбиране) | Без проба. `initialize`, както във v1. |
| `'auto'` | Изпраща проба `server/discover`, след което се връща към `initialize`. `getProtocolEra()` връща `'legacy'`. |
| `{ pin: '2026-07-28' }` | Без резервен вариант. `connect()` отхвърля с `SdkError(EraNegotiationFailed)` (L57-58; „без резервен вариант в режим на фиксирана версия“ на `versionNegotiation.ts` L528-530). |

Редът за фиксирана версия задава правилото на тази лабораторна работа за „неуспешно тихо понижаване на версията“, вградено в SDK.

### Какво `'auto'` приема за доказателство за епохата

Политиката за проби в ръководството (L68-89) съвпада с правилата на спецификацията за
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
и
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
за съвместимост назад, а при удостоверяване е по-строга от Python SDK 2.3.0:

- **Удостоверяването никога не определя епохата.** „HTTP `401` или `403` отказът на пробата
  никога не е доказателство за епохата“. `connect()` отхвърля с `SdkHttpError` чийто код е
  `ClientHttpAuthentication` или `ClientHttpForbidden`, и не преминава към резервния вариант
  (L75-82). В изходния код пробата класифицира това като `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Грешка 5xx също не е доказателство за епохата.** Отхвърля с
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Изтичането на времето зависи от транспорта.** При stdio липсата на отговор в рамките на `timeoutMs`
  означава наследен режим, затова клиентът преминава към резервния вариант. При HTTP той отхвърля с
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` се намира на
  `versionNegotiation.ts` L53.
- **Пробата stdio се изпълнява в отделен процес.** При `StdioClientTransport`,
  SDK изпраща проби от втори, краткотраен процес. Собственият процес на сесията
  никога не вижда `server/discover` (L91-98). Причината, посочена в ръководството: сървърите rmcp приключват работа
  при всяка заявка, която пристигне преди `initialize`. Затова TypeScript запис
  на обмена по мрежата при преминаване към резервния вариант няма да покаже пробата така, както я показва трасето на Python в тази лабораторна работа.
  Запишете обмена в отделния процес или проверете `getProtocolEra()`.

В ръководството също се посочва кой не бива да използва по подразбиране `'auto'`: CLI инструменти, които стартират процес при всяко извикване,
и инструменти за отстраняване на грешки, защото пробата променя записаните транскрипти (L118-123).

## Стъпка 4: Обслужвайте и двете епохи на сървъра

Сървър, изграден на `McpServer` не се променя. Променя се точката му за вход.

**Stdio.** Заменете `await server.connect(new StdioServerTransport())` с
`serveStdio(() => buildServer())` от `@modelcontextprotocol/server/stdio`
(L197-213). Подайте `{ legacy: 'reject' }` за да отказвате установяването на връзки от ерата на 2025 г. Опцията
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
(`createMcpHandler.ts` L168). В Node обвийте го веднъж с `toNodeHandler(handler)`
от `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Ако имате HTTP сървър v1 със сесии, насочвайте трафика от 2025 г. към него с
`isLegacyRequest(request)` пред `{ legacy: 'reject' }` обработчик
(L157-174).

Собственият на SDK
[пример с поддръжка на двете епохи](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
показва и двете: `serveStdio(buildServer)` (`server.ts` L47) и
`createMcpHandler(buildServer)` (`server.ts` L50), като клиентът се свързва
веднъж с `mode: 'legacy'` и веднъж с `mode: 'auto'` (`client.ts` L24-43).

## Стъпка 5: Изпълнете общия транскрипт

Решението на TypeScript за [основния урок без състояние](../../17-stateless-core/solution/typescript/README.md)
вече използва `serveStdio(..., { legacy: 'reject' })` и
`createMcpHandler(..., { legacy: 'reject' })` с пакети, фиксирани към версия 2.4.0
и Node адаптер версия 2.1.2. Използвайте Node.js 26.14.0 и Python 3.13.17. От
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Очаквайте `Ran 1 test` и `OK`. `npm test` изпълнява този транскрипт след собствената
на урока `test_protocol.py`, а примерните CI изпълнения използват `npm test`. Тестът
възпроизвежда общия
[транскрипт на обмена по мрежата](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), същия, който
възпроизвеждат всички останали езици.

### Известен проблем: stdio в SDK 2.4.0 проверява версията само при отваряне

Според спецификацията, ако сървър не поддържа заявената версия, той
**ТРЯБВА** да отговори с `UnsupportedProtocolVersionError`, и „сървърът
приема или отхвърля всяка заявка независимо“
([Съгласуване на версията на протокола](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

В SDK 2.4.0 `serveStdio` класифицира само отварящите съобщения. След
първата модерна заявка, която не е `server/discover`, връзката се фиксира към версията
и следващите заявки се предават директно на сървъра без проверка на версията. Това беше засечено от
стъпката с транскрипта `unsupported-version` : след `tools/list` на
`2026-07-28`, `tools/list` твърдеше, че `1900-01-01` е върнал резултат, вместо
да върне `-32022`. Това не засяга HTTP обработчика, защото той проверява всяка заявка.

Сървърът в урока заобикаля проблема с малък `VersionCheckedStdio`
транспорт, подаден чрез опцията `serveStdio`на `transport` транспорта
отговаря на всяка заявка, която посочва неподдържана версия, с `-32022` и стойностите
`supported` и `requested` и пропуска останалите заявки. Премахнете
го, щом версия на SDK проверява всяка заявка stdio. **НЕПОТВЪРДЕНО:** дали
по-нова версия на SDK отстранява това. Няма подаден доклад за проблема нагоре по веригата от този
курс.

## Стъпка 6: Изпълнете упражнението със стар партньор

Решението на [упражнението TypeScript със стар партньор](../solution/typescript/README.md) изпълнява
`@modelcontextprotocol/client` версия 2.4.0 спрямо същите замразени Python партньори като
решението на Python и записва всяко съобщение по мрежата. Използвайте Node.js
26.14.0 и Python 3.10 или по-нова версия. От
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Очаквайте `tests 30` и `pass 30`. Тестовете потвърждават таблицата с режимите от стъпка 3:
`'auto'` остава в модерния режим спрямо партньор от 2026-07-28, преминава към `initialize`
при всеки отговор на проба от наследен партньор и `{ pin: '2026-07-28' }` отхвърля с
`EraNegotiationFailed` преди `initialize`. Освен това бяха наблюдавани следните подробности,
които не са изрично посочени в елементите от списъка в стъпка 3:

- **Пробата в отделния процес скрива епохата от собственото ви трасе.** При
  `StdioClientTransport`, в трасето на сесията няма `server/discover`, затова то
  не може да докаже `2026-07-28` нито едното. Празен подклас на
  `StdioClientTransport` изпраща проби в собствения процес на сесията, където можете да
  ги запишете.
- **403 може да се върне като `InsufficientScopeError`.** Гола грешка 403 дава
  `SdkHttpError(ClientHttpForbidden)`, но грешка 403 с
  `error="insufficient_scope"` и без доставчик на OAuth дава
  `InsufficientScopeError`, което не е `SdkError`. Нито едното не изпраща
  `initialize`.
- **При stdio грешка за достъп при проверката действително избира поколение.** Ако сондата
  получи `-32010`, `'auto'` третира я като наследен режим и изпраща `initialize`.
  Използвайте режим с фиксиране или сами откажете резервния вариант, както прави решението с
  `refusePermissionFallback()` него. Тази защита е практика в тази лабораторна работа, а не
  правило от спецификацията.
- **Проверката на изхода изисква `listTools()` първо.** `callTool()` отхвърля
  структурирано съдържание, което нарушава `outputSchema`, и в двата режима, но
  само когато предишно `listTools()` извикване е кеширало схемата.

Върнете се към [общия преглед на урока](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->