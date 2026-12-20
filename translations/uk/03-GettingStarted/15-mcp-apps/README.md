# MCP Apps

Цей урок відповідає [специфікації MCP від 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Рівень:** Просунутий; необов’язково. **Орієнтовний час:** 60–120 хвилин, не враховуючи
налаштування. **Передумова:** Створіть і протестуйте сервер у
[основному навчальному маршруті](../README.md#your-learning-path).

**Необов’язковий маршрут:** Ознайомтеся з
[елісітацією MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) або
поверніться до [навчального маршруту](../README.md#your-learning-path).

MCP Apps дає серверу змогу надавати інтерактивний інтерфейс поряд із результатом
виклику інструмента. Сумісний хост може відобразити цей інтерфейс, тож учень може працювати
з результатом, не створюючи окремий інтерфейс.

## Огляд

У цьому уроці розглядається розширення MCP Apps і показано, як створити та
випробувати простий застосунок у сумісному хості.

## Навчальні цілі

Щоб отримати повний приклад TypeScript у `code/typescript/my-app`, виконайте
`npm ci` після чого запустіть `npm test` із цього каталогу. Тест збирає інтерфейс
і використовує офіційний клієнт SDK через stdio, щоб викликати кожен інструмент і прочитати кожен
ресурс. У прикладах використовуються модульний SDK 2.4.0, розширення MCP Apps 2.0.4
і протокол `2026-07-28`.

Наприкінці цього уроку ви зможете:

- Пояснити, що таке MCP Apps.
- Визначати, коли використовувати MCP Apps.
- Створювати й інтегрувати власні MCP Apps.

## MCP Apps — як це працює

Ідея MCP Apps полягає в тому, щоб надавати відповідь, яка, по суті, є компонентом для відображення. Такий компонент може мати як візуальне оформлення, так і інтерактивні елементи, наприклад натискання кнопок, введення даних користувачем тощо. Почнімо із серверної частини та нашого MCP-сервера. Щоб створити компонент MCP App, потрібно створити інструмент, а також ресурс застосунку. Ці дві частини поєднує resourceUri. 
Наведені нижче фрагменти демонструють складові; скористайтеся
[повним прикладом](./code/typescript/README.md) для перегляду всіх імпортів, реєстрацій ресурсів
і вказівок із запуску.

Ось приклад. Спробуймо візуалізувати, що саме потрібно і за що відповідають різні частини:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

На цій схемі показано архітектуру створення компонента та його логіки.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Register tools: registerAppTool()"]
    C["Register component resource: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Parent Web Page]
    H[Host application]
    IFRAME[IFrame container]
    H -->|Inject MCP App UI| IFRAME
  end

  subgraph Frontend[Frontend: MCP App inside IFrame]
    UI["User interface: mcp-app.html"]
    EH["Event handlers: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Click triggers server tool call| T
  T -->|Tool result data| EH
  EH -->|Send message to parent page| H
```

Тепер опишімо обов’язки серверної частини та інтерфейсу відповідно.

### Серверна частина

Тут потрібно зробити дві речі:

- Зареєструвати інструменти, з якими хочемо взаємодіяти.
- Визначити компонент. 

**Реєстрація інструмента**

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

Наведений вище код описує поведінку: він надає інструмент під назвою `get-time`. Він не отримує вхідних даних, але зрештою повертає поточний час. Також ми можемо визначити `inputSchema` для інструментів, яким потрібно приймати введені користувачем дані. 

**Реєстрація компонента**

У тому самому файлі також потрібно зареєструвати компонент:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Register the resource, which returns the bundled HTML/JavaScript for the UI.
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

Зверніть увагу, що ми вказуємо `resourceUri` для з’єднання компонента з його інструментами. Також варто звернути увагу на зворотний виклик, який завантажує файл інтерфейсу й повертає компонент.

### Інтерфейс компонента

Як і в серверній частині, тут є дві складові:

- Інтерфейс, написаний на звичайному HTML.
- Код, який обробляє події та визначає, що робити, наприклад викликати інструменти або надсилати повідомлення батьківському вікну.

**Інтерфейс користувача**

Розгляньмо інтерфейс користувача.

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

**Підключення обробників подій**

Остання складова — підключення обробників подій. Тобто ми визначаємо, для яких елементів інтерфейсу потрібні обробники подій і що робити, коли виникають події:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Get element references
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Create app instance
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Handle tool results from the server. Set before `app.connect()` to avoid
// missing the initial tool result.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Wire up button click
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` lets the UI request fresh data from the server
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Connect to host
app.connect();
```

Як видно з наведеного вище, це звичайний код для прив’язування подій до елементів DOM. Варто звернути увагу на виклик `callServerTool` , який зрештою викликає інструмент на серверній частині.

## Хости з підтримкою MCP Apps і без неї

MCP Apps — це необов’язкове стабільне розширення під назвою `io.modelcontextprotocol/ui`.
Хост, який його підтримує, повідомляє про розширення в
`io.modelcontextprotocol/clientCapabilities` у кожному запиті. В
[огляді розширень](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
зазначено, що відсутнє розширення слід вважати непідтримуваним, а сервер, який пропонує
інструменти з розширеним інтерфейсом, усе одно має повертати змістовний текстовий вміст для клієнтів, які
не підтримують розширення інтерфейсу.

| Етап | Хост, який повідомляє про `io.modelcontextprotocol/ui` | Хост без розширення |
| --- | --- | --- |
| Перелік інструментів | Зчитує `_meta.ui.resourceUri` і може попередньо завантажити `ui://` ресурс. | Бачить звичайний інструмент і не використовує метадані інтерфейсу. |
| Виклик інструмента | Відображає ресурс інтерфейсу, зазвичай у ізольованому iframe, який застосовує `_meta.ui.csp`і передає йому результат. | Показує лише `content`інструмента, наприклад рядок із часом, отриманий від `get-time`. |
| Подальші дії | Застосунок викликає `callServerTool()` через хост. | Модель або користувач безпосередньо викликає інструменти. |
| Що може припускати сервер | Лише те, що про розширення повідомлено. Хост може вирішити не відображати інтерфейс. | Нічого щодо відображення. Текстовий результат має бути самодостатнім. |

Кожен інструмент у прикладі з цього уроку повертає текстовий результат, тож він працює і в
хості, який не може відображати інтерфейс. У прикладі
[тест сервера](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) використовує звичайний клієнт SDK
який не повідомляє про підтримку розширення інтерфейсу, викликає кожен інструмент і перевіряє текст
у кожному результаті. Як правило, не розміщуйте інформацію лише в інтерфейсі й
не вважайте підтримку протоколу `2026-07-28` підтримкою MCP Apps; натомість перевіряйте
заявлене розширення.

## Робота з даними користувача

Досі ми бачили компонент із кнопкою, яка під час натискання викликає інструмент. Спробуймо додати інші елементи інтерфейсу, наприклад поле введення, і передавати аргументи інструменту. Реалізуймо функцію пошуку в поширених запитаннях. Вона має працювати так:

- Потрібні кнопка й поле введення, у якому користувач вводить ключове слово для пошуку, наприклад «Доставка». Це має викликати інструмент на серверній частині, який шукає в даних поширених запитань.
- Інструмент, який підтримує згаданий пошук у поширених запитаннях.

Спершу додаймо потрібну підтримку на серверній частині:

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

Тут ми заповнюємо `inputSchema` і задаємо йому `zod` схему ось так:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

У наведеній вище схемі ми оголошуємо вхідний параметр під назвою `query` і вказуємо, що він необов’язковий, а його значення за замовчуванням — «shipping». 

Гаразд, перейдімо до *mcp-app.html* і подивімося, який інтерфейс потрібно створити:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Видима мітка описує поле введення. Тепер додаймо обробники подій у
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

У наведеному вище коді ми:

- Створюємо посилання на інтерактивні елементи інтерфейсу.
- Обробляємо натискання кнопки, щоб отримати значення поля введення, а також викликаємо `app.callServerTool()` з `name` і `arguments` , де останній параметр передає `query` як значення. 

Під час виклику `callServerTool` надсилається повідомлення батьківському вікну, яке зрештою викликає MCP-сервер.

### Спробуйте

Тепер після запуску ми маємо побачити таке:
На цих зображеннях показано приклад; інтерфейси хостів можуть відрізнятися.

![Поле запиту до поширених запитань із повідомленням про завантаження та кнопкою «Отримати відповідь»](../../../../translated_images/uk/faq.f78abe6b2cc68c83.webp)

а ось приклад пошуку за запитом «гарантія»

![Запит про гарантію, у відповіді — гарантія на один рік і час сервера](../../../../translated_images/uk/faq-input.3e276f1c3d7e061e.webp)

Щоб запустити цей код, перейдіть до [розділу «Код»](./code/README.md)

## Тестування у Visual Studio Code

Коли сервер із прикладу запущено, виберіть **Copilot** як сеанс VS Code
для цільового середовища. Запустіть команду **MCP: Add Server**, виберіть **HTTP**, і введіть
`http://127.0.0.1:3001/mcp`. Назвіть сервер, а потім виберіть **Global** >
**Copilot Global**. Перегляньте запити на підтвердження довіри, перш ніж погоджуватися. Інші місця для налаштування див. у
[довідці з конфігурації](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
.

Попросіть хост використати `get-faq` і перевірте відомості про виклик інструмента. Вибір
моделі та інтерфейс хоста можуть відрізнятися:

![VS Code просить дозвіл на запуск інструмента пошуку поширених запитань.](../../../../translated_images/uk/vscode-run.16cbab9436499f32.webp)

Наприклад, хост може відобразити інтерфейс поширених запитань:

![Інтерфейс поширених запитань у VS Code із відповіддю про гарантію.](../../../../translated_images/uk/vscode-ui.f2771dcfce25ca0f.webp)

## Завдання

Створіть гру «камінь, ножиці, папір». Вона має складатися з таких елементів:

Інтерфейс:

- випадний список із варіантами
- кнопка для надсилання вибору
- мітка, яка показує, хто що вибрав і хто переміг

Сервер:

- має містити інструмент для гри «камінь, ножиці, папір», який приймає на вхід «choice». Він також має робити вибір за комп’ютера й визначати переможця

## Розв’язання

[Розв’язання](./assignment/README.md)

## Підсумок

MCP Apps дає серверу змогу надавати інтерфейс разом із даними. Хост може
відображати інтерфейс у iframe і передавати його повідомлення серверу.
Бібліотеки для JavaScript і React допомагають керувати цією взаємодією.

## Основні висновки

Ось що ви дізналися:

- MCP Apps — це новий стандарт, корисний, коли потрібно надавати і дані, і функції інтерфейсу.
- Хости можуть ізолювати інтерфейси застосунків в iframe. Сама ізоляція не
  замінює перевірку застосунку, його дозволів і засобів безпеки хоста.

## Перевірте засвоєне

Чи достатньо помістити застосунок в iframe, щоб йому можна було довіряти? Ні. Також перевірте
застосунок, дозволи, обробку повідомлень і засоби безпеки хоста.

## Що далі

Поверніться до [навчального маршруту](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->