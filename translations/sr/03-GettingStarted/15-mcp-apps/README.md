# MCP апликације

Ова лекција је усмерена на [MCP спецификацију 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Напредни; опционо. **Процењено време:** 60–120 минута, не рачунајући
подешавање. **Предуслов:** Направите и тестирајте сервер у
[основној путањи учења](../README.md#your-learning-path).

**Опциона путања:** Истражите
[елицитацију MRTR-а](../../05-AdvancedTopics/mcp-protocol-features/README.md) или
вратите се на [путању учења](../README.md#your-learning-path).

MCP Apps омогућава серверу да обезбеди интерактивни интерфејс уз алатни
резултат. Компатибилан хост може да прикаже тај интерфејс, тако да полазник може да ради
са резултатом без израде засебног фронтенда.

## Преглед

Ова лекција представља проширење MCP Apps и показује како да направите и
испробате једноставну апликацију у компатибилном хосту.

## Циљеви учења

За комплетан TypeScript пример у `code/typescript/my-app`, покрените
`npm ci` а затим `npm test` из тог директоријума. Тест прави кориснички интерфејс
и користи званични SDK клијент преко stdio-а за позивање сваке алатке и читање сваког
ресурса. Примери користе модуларни SDK 2.4.0, екстензију MCP Apps 2.0.4,
и протокол `2026-07-28`.

До краја ове лекције бићете у могућности да:

- Објасните шта су MCP апликације.
- Када користити MCP апликације.
- Израдите и интегришете своје MCP апликације.

## MCP апликације – како функционишу

Идеја код MCP Apps-а је да се обезбеди одговор који је у суштини компонента за приказивање. Таква компонента може да има и визуелни приказ и интерактивност, нпр. кликове на дугмад, унос корисника и друго. Почнимо од серверске стране и нашег MCP Server-а. Да бисте направили компоненту MCP App-а, потребно је да направите алатку, али и ресурс апликације. Ове две половине повезане су помоћу resourceUri. 
Фрагменти у наставку илуструју делове; користите
[комплетан пример](./code/typescript/README.md) за све увозе и регистрације ресурса
и упутства за покретање.

Ево једног примера. Хајде да покушамо визуализовати шта је укључено и које делове шта раде:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Ова визуелизација описује архитектуру за креирање компоненте и његове логике.

```mermaid
flowchart LR
  subgraph Backend[Бекенд: MCP Сервер]
    T["Регистрaција алата: registerAppTool()"]
    C["Регистрaција компонентног ресурса: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Родитељска веб страница]
    H[Хост апликација]
    IFRAME[IFrame контејнер]
    H -->|Убаци MCP кориснички интерфејс| IFRAME
  end

  subgraph Frontend[Фронтенд: MCP апликација унутар IFrame]
    UI["Кориснички интерфејс: mcp-app.html"]
    EH["Обрадјивачи догађаја: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Клик покреће позив алата сервера| T
  T -->|Подаци резултата алата| EH
  EH -->|Пошаљи поруку родитељској страници| H
```

Хајде да опишемо одговорности за backend и frontend редом.

### Бекенд

Постоје две ствари које треба да постигнемо овде:

- Регистрацију алата са којима желимо да интерагујемо.
- Дефинисање компоненте.

**Регистрација алата**

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

Горњи код описује понашање, где излаже алат зван `get-time`. Он не прима уносе, али производи тренутно време. Имамо могућност да дефинишемо `inputSchema` за алате када треба да прихвате унос корисника.

**Регистрација компоненте**

У истом фајлу, такође треба да региструјемо компоненту:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Региструјте ресурс, који враћа упаковани HTML/JavaScript за кориснички интерфејс.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```

Обратите пажњу како се помиње `resourceUri` да би се повезала компонента са својим алатима. Такође је занимљив callback где се учитава UI фајл и враћа компонента.

### Фронтенд компоненте

Као и за бекенд, постоје два дела овде:

- Фронтенд написан у чистом HTML-у.
- Код који обрађује догађаје и шта треба урадити, нпр. позив алата или слање порука родитељском прозору.

**Кориснички интерфејс**

Погледајмо кориснички интерфејс.

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```

**Повезивање догађаја**

Последњи део је повезивање догађаја. То значи да идентификујемо који део у нашем UI-ју треба handlere догађаја и шта урадити када се догађаји покрену:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Узми референце елемената
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Креирај инстанцу апликације
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Обради резултате алата са сервера. Постави пре `app.connect()` да би се избегло
// пропуштање почетног резултата алата.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Повежи кликове на дугме
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` омогућава корисничком интерфејсу да затражи нове податке са сервера
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Повежи се на хост
app.connect();
```

Као што видите из горе наведеног, ово је нормалан код за повезивање DOM елемената са догађајима. Вредно је истаћи позив `callServerTool` који позива алат на бекенду.

## Hostovi sa podrškom za MCP Apps i bez nje

MCP Apps је опционо, стабилно проширење под називом `io.modelcontextprotocol/ui`.
Хост који га подржава оглашава проширење у
`io.modelcontextprotocol/clientCapabilities` при сваком захтеву.
[преглед проширења](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
каже да изостављено проширење треба сматрати неподржаним и да сервер који нуди
алате са побољшаним корисничким интерфејсом и даље треба да враћа смислен текстуални садржај клијентима који
не подржавају проширење корисничког интерфејса.

| Корак | Домаћин који оглашава `io.modelcontextprotocol/ui` | Домаћин без проширења |
| --- | --- | --- |
| Излиставање алата | Чита `_meta.ui.resourceUri` и може унапред да учита `ui://` ресурс. | Види обичан алат и нема потребу за метаподацима UI-ја. |
| Позивање алата | Приказује UI ресурс, обично у iframe-у са изолованим окружењем који примењује `_meta.ui.csp`, и прослеђује му резултат. | Приказује само `content`, као што је временски низ из `get-time`. |
| Накнадне радње | Апликација позива `callServerTool()` преко домаћина. | Модел или корисник директно позива алате. |
| Шта сервер може да претпостави | Само да је проширење оглашено. Домаћин и даље може да одлучи да га не прикаже. | Ништа о приказивању. Текстуални резултат мора бити самосталан. |

Сваки алат у примеру из ове лекције враћа текстуални резултат, па и даље ради у
домаћину који не може да прикаже интерфејс. Примеров
[тест сервера](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) користи обичан SDK клијент
који не оглашава проширење корисничког интерфејса, позива сваки алат и проверава текст
у сваком резултату. Као добра пракса, немојте стављати информације само у интерфејс и
немојте третирати подршку за протокол `2026-07-28` као подршку за MCP Apps; проверите
уместо тога оглашено проширење.

## Рад са уносом корисника

До сада смо видели компоненту која има тастер који када се кликне позива алат. Хајде да додамо више UI елемената као што је поље за унос и видимо можемо ли послати аргументе алату. Имплементираћемо FAQ функционалност. Ево како треба да ради:

- Треба да постоји тастер и поље за унос где корисник укуца кључну реч за претрагу, на пример "Shipping". Ово треба да позове алат на бекенду који ради претрагу у FAQ подацима.
- Алат који подржава поменуту FAQ претрагу.

Прво додајмо неопходну подршку на бекенду:

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

Овде видимо како попуњавамо `inputSchema` и дајемо му `zod` шему овако:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

У горе наведеном примеру шеме декларишемо да имамо параметар уноса зван `query` и да је опционалан са подразумеваном вредношћу "shipping".

У реду, хајде да пређемо на *mcp-app.html* да видимо који UI треба да направимо:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Видљива ознака идентификује улаз. Затим повежите догађаје у
*mcp-app.ts*:

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

У горе наведеном коду ми:

- Креирамо референце на интерактивне UI елементе.
- Обрађујемо клик на тастер да раздвојимо вредност из поља за унос и такође позивамо `app.callServerTool()` са `name` и `arguments` где се у овом случају прослеђује `query` као вредност.

Шта се заправо дешава када позовете `callServerTool` је да шаље поруку родитељском прозору и тај прозор позива MCP сервер.

### Испробајте

Ако ово испробамо, сада би требало да видимо следеће:
Ове слике илуструју пример; кориснички интерфејси хоста могу да се разликују.

![Поље за упит у ЧПП-у са одговором који се учитава и дугметом „Преузми одговор на ЧПП“](../../../../translated_images/sr/faq.f78abe6b2cc68c83.webp)

А овако изгледа када пробамо са уносом као што је "warranty"

![Упит о гаранцији који приказује одговор о једногодишњој гаранцији и време сервера](../../../../translated_images/sr/faq-input.3e276f1c3d7e061e.webp)

Да бисте покренули овај код, идите у [Code секцију](./code/README.md).

## Тестирање у Visual Studio Code-у

Када је пример сервера покренут, изаберите **Copilot** у VS Code-у као сесијски
циљ. Покрените **MCP: Add Server**, изаберите **HTTP**, и унесите
`http://127.0.0.1:3001/mcp`. Именујте сервер, а затим изаберите **Global** >
**Copilot Global**. Пре него што прихватите упите о поверењу, прегледајте их. Погледајте
[референцу за конфигурацију](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
за друга одредишта конфигурације.

Затражите од хоста да користи `get-faq` и проверите детаље позива алата. Избор модела
и интерфејс хоста могу да се разликују:

![VS Code тражи дозволу за покретање алатке Search FAQ.](../../../../translated_images/sr/vscode-run.16cbab9436499f32.webp)

На пример, хост може да прикаже интерфејс са често постављаним питањима:

![Интерфејс FAQ-а у VS Code-у који приказује одговор о гаранцији.](../../../../translated_images/sr/vscode-ui.f2771dcfce25ca0f.webp)

## Задатак

Направите игру пијан камен маказе. Требало би да се састоји од следећег:

UI:

- падајућа листа са опцијама
- тастер за слање избора
- етикета која показује ко је шта изабрао и ко је победио

Сервер:

- треба да има алат пијан камен маказе који узима "choice" као унос. Требало би такође да генерише избор рачунара и одреди победника

## Решење

[Решење](./assignment/README.md)

## Резиме

MCP Apps омогућава серверу да понуди интерфејс уз своје податке. Хост може да
прикаже интерфејс у iframe-у и прослеђује његове поруке серверу.
Библиотеке за JavaScript и React помажу у управљању том комуникацијом.

## Кључне поуке

Ево шта сте научили:

- MCP Apps је нови стандард који може бити користан када желите да испоручите и податке и функције корисничког интерфејса.
- Домаћини могу да изолују интерфејсе апликација у iframe-у. Сама изолација не
  замењује преглед апликације, њених дозвола и безбедносних контрола домаћина.

## Проверите своје разумевање

Да ли само постављање апликације у iframe значи да јој се може безбедно веровати? Не. Прегледајте
и апликацију, дозволе, обраду порука и безбедносне контроле хоста.

## Следеће

Вратите се на [путању учења](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->