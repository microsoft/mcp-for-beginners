# Кеширајте каталог у TypeScript-у

> Ова лекција прати [MCP спецификацију 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Овај порт [лекције о кеширању](../README.md) нуди исти каталог помоћу
TypeScript SDK-а. Његови тестови броје захтеве који стижу до сервера у сваком
сценарију из
[табеле бројања преузимања](../README.md#count-the-requests-that-reach-the-server),
зато прво завршите лекцију за Python.

## Предуслови и подешавање

Користите Node.js 26.14.0. У овом директоријуму:

```powershell
npm ci
npm run build
```

Модуларни пакети client, server и core су закључани на верзију 2.4.0, а Zod на
4.6.7, `@types/node` 26.0.0, а TypeScript на 6.0.3.

Директива `cross-spawn` закључава upstream commit издања 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, пратећи конвенцију репозиторијума
за закрпљену зависност која покреће процесе у Windows-у. npm проверава интегритет архиве у
lockfile-у; није потребно заобилазити TLS.

## Покрените

```powershell
npm run client
```

Клијент покреће сервер преко stdio-а и исписује шта је свако читање вратило.
Као и у лекцији за Python, поновљен број одговора значи да је клијент послужио
то читање из свог кеша:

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

Стварни излаз је преломљен у више редова. Свако читање извештаја захтева два
захтева: један `input_required` круг, а затим поновни покушај који носи одговор.
Ниједан се не кешира, па се бројеви прескачу.

`npm start` нуди исти каталог преко stdio-а за било који MCP клијент.

## Разумевање датотека

| Датотека | Намена |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Сервер каталога, са `RequestLog` бројачем сваког захтева који стигне до њега и in-process Streamable HTTP крајњом тачком иза bearer токена за тестне фикстуре. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` за контекст ауторизације, `createCatalogClient()`, и `readWithInput()` за MRTR рунде. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) и [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Демо преко stdio-а изнад. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | По један тест за сваки сценарио бројања преузимања. |

Сервер користи нисконивојски `Server` јер каталог сам контролише своје
странице. Поставља наговештај листе на нивоу сервера помоћу `cacheHints` и враћа
`ttlMs` и `cacheScope` при сваком читању, као Python сервер.

`createCatalogClient()` фиксира `2026-07-28`, прослеђује `cachePartition` и један
опциони дељени `responseCacheStore`, и искључује аутоматско испуњавање MRTR-а.
Следећи одељак објашњава зашто.

## Како TypeScript клијент кешира

TypeScript клијент подразумевано кешира, са приватним складиштем у меморији за сваког
клијента. Разликује се од Python клијента на начине који су видљиви у тестовима:

| Понашање | Python `mcp` 2.3.0 | TypeScript клијент 2.4.0 |
| --- | --- | --- |
| Листање без курсора | Кешира само прву страницу. | Обилази све странице и кешира један збирни резултат под наговештајима прве странице. Хладан списак овде шаље два захтева. |
| Листање са курсором, укључујући `""` | Увек стиже до сервера. Грешка `-32602` избацује кеширану прву страницу. | Увек стиже до сервера. Грешка `-32602` не избацује ништа из кеша, па лабораторијска вежба мора `cacheMode: 'refresh'` да почне поново. |
| Приватна партиција | `CacheConfig(partition=...)` | Параметар `cachePartition` опција. |
| Сат | `CacheConfig(clock=...)` | `Date.now`, очитава се при креирању клијента. Тестови симулирају `Date` прво. |
| Промена листе или ажурирање ресурса у `subscriptions/listen` току | SDK аутоматски избацује унос из кеша. | SDK аутоматски избацује унос из кеша. |
| Резултат добијен преко `input_required`, или поновни покушај са унапред задатим подацима | Никада се не кешира. | `readResource()` кешира коначни резултат размене са аутоматским испуњавањем, под кључем URI-ја, и тај унос послужује каснијем поновном покушају са унапред задатим подацима. |

Спецификација каже да резултати из поновног покушаја који носи `inputResponses` или
`requestState` **НЕ СМЕЈУ** да се кеширају. Такође каже да клијенти **НЕ СМЕЈУ** да послуже
кеширани одговор за захтев чији се метод или параметри разликују од
захтева који га је произвео. Последњи ред крши оба правила. Тест-канаринац
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` то доказује: поновни покушај са унапред задатим подацима `json` добија кеширани `csv` извештај.

Зато клијент лабораторијске вежбе поставља `inputRequired: { autoFulfill: false }`. Затим
`readResource()` одбија `input_required` резултат са
`UNSUPPORTED_RESULT_TYPE`, и `readWithInput()` спроводи сваку рунду кроз
`client.request()`, који никада не чита нити уписује у кеш одговора. Ако
тест-канаринац почне да пада после надоградње SDK-а, проверите белешке о издању пре
него што уклоните ову заштиту.

Спецификација описује сваку страницу као одговор који се може кеширати независно.
Збирни резултат је избор дизајна SDK-а; овде остаје безбедан зато што
сервер примењује један `cacheScope` на сваку страницу, како спецификација
захтева.

## Проверите

```powershell
npm test
```

Очекујте `pass 8` и `fail 0`. Тестови покрећу сервер унутар процеса преко
Streamable HTTP-а са прилагођеним `fetch`, тако да ништа не слуша на порту. Токени
за фикстуре `Bearer local-alice` и `Bearer local-bob` служе као
акредитиви за проверу; они нису стварна аутентификација.

Као вежбу, нека `cachePartition()` враћа константну вредност, па покрените
тестове поново. Тест за пребацивање позиваоца пада јер се Бобу послужује Алисин
кеширани профил:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Вратите хеш пре него што наставите.

## Порекло извора

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` и
  `ClientResponseCache` у објављеном `dist` пакету.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` и `acceptedContent()`.
- [Спецификација кеширања](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  и [спецификација пагинације](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->