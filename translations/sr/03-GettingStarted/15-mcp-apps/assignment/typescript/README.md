# Задатак: апликација „Камен, папир, маказе“

Ова лекција се односи на [MCP спецификацију 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ово је почетни пројекат за stdio, а не скуп датотека које треба копирати у други пројекат.

## Шта ћете научити

Проширите приказ резултата алата у MCP апликацији.

## Предуслови

Прегледајте [лекцију MCP Apps](../../README.md) и користите Node.js 26.14.0 LTS
уз потпуни клон репозиторијума.

## Прављење и покретање

Из овог директоријума:

```sh
cd my-app
npm ci
npm run build
```

Из `my-app`, подесите савремени хост који подржава MCP Apps да покрене сервер
помоћу `node --import tsx main.ts`, или користите Inspector да бисте га покренули и позвали:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Rezultat prikazuje pobedu, poraz ili nerešeno; serverov izbor je nasumičan.
Host ili Inspector pokreće server preko standardnog ulaza i izlaza
(stdio), zato nemojte pokretati zaseban `npm start` za tu vezu.

## Проширите апликацију

Алатка `play-rps` се повезује са приложеним `ui://get-time/mcp-app.html` ресурсом.
Проширите приказ резултата у `src/mcp-app.ts`, а затим поново изградите. Користите
[потпун HTTP пример](../../code/typescript/README.md) да бисте повезали
уграђени хост прегледача уместо да конфигуришете десктопски stdio хост.

## Решавање проблема

Ако ресурс корисничког интерфејса не може да се учита, поново га изградите из `my-app` да бисте генерисали његов HTML.
Ако Inspector не може да се инсталира из вашег регистра, погледајте
[алтернативу са изградњом из изворног кода](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Проверите своје разумевање

Да ли овај почетни пројекат за stdio укључује хост прегледача? Не. Користите повезани HTTP
пример и његов хост за тестирање у прегледачу.

## Резиме

Хост приказује ресурс апликације повезан са `play-rps` алатом.

## Шта следи

Упоредите своје измене са [комплетним HTTP примером](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->