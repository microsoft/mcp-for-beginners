# Картица за миграцију TypeScript-а

> Ова лекција је усмерена на [спецификацију MCP-а 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Користите ову картицу да пребаците TypeScript MCP сервер и клијент са v1
`@modelcontextprotocol/sdk` пакета (и старије) на v2.4.0
модуларне пакете (2026-07-28). Свако име API-ја овде је проверено према
[ознаци v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
изворног кода SDK-а.

> [!IMPORTANT]
> Корак 5 је покренут са Node.js 26.14.0 и Python 3.13.14 (2026-12-04). Остали
> исечци нису покретани засебно. Њихова имена API-ја и наведено понашање
> преузети су из изворног кода са ознаком и документације повезане у сваком одељку.

Два званична водича су:

- [Надоградња са v1.x на v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  прелазак на други пакет.
- [Подршка за ревизију од 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  прелазак на други протокол. Бројеви редова у наставку односе се на ову датотеку, осим ако није наведено другачије.

## Корак 1: Напустите монолитни пакет v1

У v1 је све било испоручено у `@modelcontextprotocol/sdk`. v2 то раздваја:

| Пакет | Верзија | Шта увозите из њега |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio је у `./stdio` подпутањи: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio је у `./stdio` подпутањи: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` константе. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Node адаптер има сопствени низ верзија. |

Покрените codemod у корену пакета, а не у `./src`, јер преписује и
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` редове 21–26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemod обрађује већину преименовања. Она која ћете приметити:

- **Stdio увози се пребацују у подпутању**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  редове 14–30). `@modelcontextprotocol/sdk/client/stdio.js` постаје
  `@modelcontextprotocol/client/stdio`.
- **Варијантни `server.tool()` је уклоњен**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  редове 3–17). Користите `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` сада је `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  редове 5–9, 33–35). Локалне грешке су `SdkError`, а HTTP грешке су
  `SdkHttpError` са типизованим `.status`.

## Корак 2: Сама надоградња и даље користи верзију 2025-11-25

Промена пакета не мења протокол. Водич за надоградњу то каже у кораку 7
(`SKILL.md` редове 38–44): сервер који и даље позива
`server.connect(new StdioServerTransport())` опслужује само клијенте из ере 2025, а
„клијент фиксиран на 2026-07-28 не може да се повеже с њим“. На страни клијента,
„Подразумевано `Client.connect()` обавља исто руковање `initialize` успостављањем везе
као v1.x, бајт по бајт“ (редове 43–44).

Дакле, ручно направљени подразумевани клијент и даље је застарели клијент:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Корак 3: Изричито укључите подршку на клијенту

Додајте `versionNegotiation` опцијама клијента (редове 47–58;
`packages/client/src/client/client.ts` ред 234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` је на `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` реду 90). `getProtocolEra()`
а `getNegotiatedProtocolVersion()` су на `client.ts` редовима 1397 и 1386.

| `mode` | Шта се дешава са равноправним учесником који подржава само 2025 |
| --- | --- |
| одсутно или `'legacy'` (подразумевано) | Нема пробе. `initialize`, као у v1. |
| `'auto'` | Покушава `server/discover`, па прелази на резервну опцију `initialize`. `getProtocolEra()` враћа `'legacy'`. |
| `{ pin: '2026-07-28' }` | Нема резервне опције. `connect()` одбија са `SdkError(EraNegotiationFailed)` (редове 57–58; „нема резервне опције у режиму фиксиране верзије“ на `versionNegotiation.ts` редовима 528–530). |

Ред за фиксирани режим је правило овог практичног рада: „тихи прелазак на старију верзију не успева“, уграђено у SDK.

### Шта `'auto'` сматра доказом ере

Политика пробе у водичу (редове 68–89) подудара се са правилима спецификације за
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
и
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
компатибилност са старијим верзијама, а у погледу аутентификације је строжа од Python SDK-а 2.3.0:

- **Аутентификација никада не одређује еру.** „HTTP `401` или `403` одбијање пробе
  никада нису доказ ере“. `connect()` одбија са `SdkHttpError` чији је код
  `ClientHttpAuthentication` или `ClientHttpForbidden`, и не прелази на резервну опцију
  (редове 75–82). У изворном коду проба га класификује као `'auth-required'`
  (`versionNegotiation.ts` ред 410).
- **Ни одговор 5xx није доказ ере.** Одбија са
  `SdkHttpError(EraNegotiationFailed)` (редове 82–83).
- **Временска ограничења зависе од транспорта.** На stdio-у, ако одговор не стигне у року од `timeoutMs`
  то значи да се ради о старој верзији, па клијент прелази на резервну опцију. На HTTP-у одбија са
  `SdkError(RequestTimeout)` (редове 83–87). `timeoutMs` је на
  `versionNegotiation.ts` реду 53.
- **Stdio проба се покреће у засебном процесу.** У случају `StdioClientTransport`,
  SDK покреће пробу из другог, краткотрајног процеса. Сопствени процес ваше сесије
  никада не види `server/discover` (редове 91–98). Водич наводи разлог: rmcp сервери се гасе
  на сваки захтев који стигне пре `initialize`. Зато TypeScript запис комуникације на жици
  неће приказати пробу као повратак на резервну опцију онако како је приказује Python траг из овог практичног рада
  . Забележите засебни процес или проверите `getProtocolEra()`.

Водич такође наводи коме не би требало подразумевано поставити `'auto'`: CLI алати који се покрећу за сваки позив
и алати за отклањање грешака, јер проба мења забележене транскрипте (редове 118–123).

## Корак 4: Омогућите обе ере на серверу

Направљен на основу `McpServer` сервер се не мења. Мења се његова улазна тачка.

**Stdio.** Замените `await server.connect(new StdioServerTransport())` са
`serveStdio(() => buildServer())` из `@modelcontextprotocol/server/stdio`
(редове 197–213). Проследите `{ legacy: 'reject' }` да бисте одбили отварања из ере 2025. Опција
декларисана је као `legacy?: 'serve' | 'reject'` на
`packages/server/src/server/serveStdio.ts` реду 98, а `serveStdio` је на реду 375.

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

**HTTP.** Користите `createMcpHandler(factory)` из `@modelcontextprotocol/server`
(редове 138–155; `createMcpHandler.ts` ред 682). Подразумевано `legacy: 'stateless'`
опслужује захтеве из ере 2025 без сесија, а `'reject'` одбија их
(`createMcpHandler.ts` ред 168). На Node-у га једном омотајте помоћу `toNodeHandler(handler)`
из `@modelcontextprotocol/node` (реда 176; `packages/middleware/node/src/toNodeHandler.ts`
ред 129). Ако имате v1 HTTP сервер са сесијама, усмерите саобраћај из 2025 ка њему, стављајући
`isLegacyRequest(request)` испред `{ legacy: 'reject' }` обрађивача
(редове 157–174).

Сам SDK-ов
[пример за обе ере](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
приказује оба случаја: `serveStdio(buildServer)` (`server.ts` ред 47) и
`createMcpHandler(buildServer)` (`server.ts` ред 50), са клијентом који се повезује
једном помоћу `mode: 'legacy'` и једном помоћу `mode: 'auto'` (`client.ts` редове 24–43).

## Корак 5: Покрените заједнички транскрипт

Текстуално [TypeScript решење лекције о језгру без стања](../../17-stateless-core/solution/typescript/README.md)
већ користи `serveStdio(..., { legacy: 'reject' })` и
`createMcpHandler(..., { legacy: 'reject' })` са пакетима фиксираним на верзију 2.4.0
и Node адаптером верзије 2.1.2. Користите Node.js 26.14.0 и Python 3.13.17. Из
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Очекујте да `Ran 1 test` и `OK`. `npm test` покреће овај транскрипт након
сопственог дела лекције `test_protocol.py`, а узорци CI покрећу `npm test`Тест
поново репродукује заједнички
[транскрипт комуникације на жици](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), исти онај који
поново репродукује сваки други језик.

### Познати проблем: stdio у SDK-у 2.4.0 проверава верзију само приликом отварања

Спецификација каже да, ако сервер не подржава захтевану верзију, он
**МОРА** да одговори са `UnsupportedProtocolVersionError`, и да „сервер
прихвата или одбија сваки захтев засебно“
([Преговарање о верзији протокола](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

У SDK-у 2.4.0, `serveStdio` класификују се само почетне поруке. После
првог модерног захтева који није `server/discover`, веза се фиксира
и каснији захтеви прослеђују се директно серверу без провере верзије. Ово је уочио
корак транскрипта `unsupported-version` : након `tools/list` на
`2026-07-28`, један `tools/list` који је тврдио да подржава верзију `1900-01-01` вратио је резултат уместо
одбијања са `-32022`. HTTP обрађивач није погођен, јер проверава сваки захтев.

Сервер у лекцији заобилази проблем малим `VersionCheckedStdio`
транспортом, прослеђеним преко опције `serveStdio`у `transport` . Тај транспорт
одговара на сваки захтев који тврди да користи неподржану верзију са `-32022` и
`supported` вредностима, а све остало прослеђује даље. Уклоните `requested` га када неко издање SDK-а почне да проверава сваки stdio захтев.
УКОЛИКО НИЈЕ ПРОВЕРЕНО **није проверено:** да ли неко касније издање SDK-а решава ово. За овај курс није пријављен проблем узводном пројекту.
није поднета пријава узводном пројекту из овог курса.
курса.

## Корак 6: Покрените вежбу са старим равноправним учесником

Текстуално [TypeScript решење за стари равноправни учесник](../solution/typescript/README.md) покреће
`@modelcontextprotocol/client` верзију 2.4.0 уз исте замрзнуте Python равноправне учеснике као
Python решење и бележи сваку поруку на жици. Користите Node.js
26.14.0 и Python 3.10 или новији. Из
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Очекујте да `tests 30` и `pass 30`потврђују табелу режима из корака 3:
`'auto'` остаје у модерном режиму са равноправним учесником верзије 2026-07-28, прелази на резервну опцију за `initialize`
сваки одговор пробе који указује на стару верзију и `{ pin: '2026-07-28' }` одбија са
`EraNegotiationFailed` пре `initialize`. Такође су уочени следећи детаљи,
који нису наведени у ставкама корака 3:

- **Проба у засебном процесу скрива еру од вашег трага.** Уз
  `StdioClientTransport`, траг сесије не садржи `server/discover`, па њиме
  не можете доказати `2026-07-28` ни једно ни друго. Празна подкласа од
  `StdioClientTransport` покреће пробу у сопственом процесу сесије, где можете
  да је забележите.
- **Одговор 403 може се појавити као `InsufficientScopeError`.** Сам одговор 403 даје
  `SdkHttpError(ClientHttpForbidden)`, али одговор 403 са
  `error="insufficient_scope"` и без OAuth добављача даје
  `InsufficientScopeError`, што није `SdkError`. Ниједан од њих се не шаље
  `initialize`.
- **Код stdio-а, грешка дозволе при проби заиста одређује еру.** Ако
  проба добије `-32010`, `'auto'` третира то као legacy и шаље `initialize`.
  Користите pin режим или сами одбијте резервни прелаз, као што то ради режим
  `refusePermissionFallback()` у решењу. Та заштита је пракса ове лабораторијске вежбе, а не
  правило спецификације.
- **За проверу излаза потребно је `listTools()` најпре.** `callTool()` одбацује
  структурирани садржај који нарушава алатски `outputSchema`, у обе ере, али
  само ако је претходни `listTools()` кеширао шему.

Вратите се на [преглед лекције](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->