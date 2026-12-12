# .NET пример: хостван агент с Foundry Toolbox

**Незадължително – изисква облак.** Този пример е част от
[урок 5.18](../README.md), който е извън безплатната програма за начинаещи.

> [!WARNING]
> **Изисква Azure (платени ресурси).** Нужни са ви абонамент за Azure,
> проект Microsoft Foundry с toolbox и внедрен модел. Тези
> ресурси може да струват пари, докато съществуват. Следвайте
> [Почистване](#clean-up) когато приключите.

<!-- Separate callouts. -->

> Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Забележка за хостваната крайна точка:** Това се отнася за локалния код на този курс
и инструментите, а не за хостваната крайна точка на Foundry Toolbox. Този пример не
потвърждава коя версия на MCP използва тази крайна точка. Прочетете забележката в
[урок 5.18](../README.md) преди да разчитате на каквото и да е `2026-07-28` поведение и
следете напредъка в [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Какво има тук

| Проект | Предназначение |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Хостван агент в `http://localhost:8088`Получава инструментите си от toolbox с `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Изпраща въпрос към агента и пита вас, преди да се изпълни инструмент, за който е необходимо одобрение. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Проверка на одобрението. Няма зависимости от пакети, така че е лесна за тестване. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Офлайн тестове за проверка на одобрението. Azure не е необходим. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Шаблон за настройките ви. Копирайте го в `.env`; никога не го добавяйте към комит `.env`. |

`HostedAgent` използва `Microsoft.Agents.AI.Foundry` и
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, които са
пакети с предварителни версии.

## Предварителни изисквания

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Абонамент за Azure, проект Foundry, внедрен модел за чат и
  toolbox. За демонстрацията на одобрение маркирайте един инструмент в toolbox като
  `require_approval=always`. Вижте
  [Вземане на крайната точка на toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- В [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  трябва да сте влезли с `az login`, като имате достъп до проекта.

## Настройка

Изпълнете тези команди от тази `dotnet` папка:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Редактирайте `.env` и задайте:

- `FOUNDRY_PROJECT_ENDPOINT`: крайната точка на проекта ви,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: името на внедряването на модела ви.
- `TOOLBOX_NAME`: името на toolbox.

Агентът спира с грешка, ако някоя от тези стойности липсва. `AddFoundryToolboxes`
се свързва с крайната точка за потребители на toolbox, така че този пример винаги използва
версията по подразбиране на toolbox. За да използвате нова версия, публикувайте я; вижте
[Фиксиране на версия на toolbox](../README.md#pin-a-toolbox-version).

## Изпълнение на офлайн тестовете

```bash
dotnet run --project tests
```

При изпълнение се извежда `PASS` за всяка проверка и процесът завършва с ненулев код, ако някоя
проверка е неуспешна.

## Стартиране на агента и клиента

1. Стартирайте хоствания агент в един терминал:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Във втори терминал задайте въпрос, за който е необходим инструментът ви за одобрение:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Когато агентът поиска инструмент, който изисква одобрение, клиентът показва името на инструмента
   и аргументите и пита `Approve this MCP tool call? (y/N):`Въведете `n`
   (или натиснете Enter) и се уверете, че инструментът не се изпълнява. Стартирайте клиента
   отново и въведете `y` за да му позволите да се изпълни.

Ако пренасочите входа към клиента, той отказва всяка заявка за одобрение
без да пита. Клиентът никога не изпраща `"store": false`, защото хостът трябва да има
съхранено състояние, за да свърже отговора ви със заявката си. Вижте
[Одобрението е отговорност на вашия код](../README.md#approval-is-your-codes-job).

## Почистване

1. Спрете агента с Ctrl+C и изтрийте `.env`.
2. Изтрийте toolbox и всички други ресурси, които сте създали. Следвайте
   [Почистване, когато приключите](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->