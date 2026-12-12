# Вход с множество обмени чрез .NET

Този урок е съобразен с [спецификацията MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Научете за `InputRequiredException`, защитено състояние с ограничен срок и SDK
обработчик за elicitation, който иска реално решение от потребителя. Прочетете
[границите на идентичността и повторното възпроизвеждане](../../README.md#protect-continuation-state).

## Предварителни изисквания и настройка

Използвайте .NET SDK 10.0.404 и Python 3.13.17 за тестовия изпълнител от стандартната библиотека.
В тази директория:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` и `ModelContextProtocol.AspNetCore` са фиксирани на версия
2.4.1 с целева версия `net10.0`. Минималната поддържана версия на SDK е 2.0.0; този пример използва
по-нова целева версия на хранилището. При компилация предупрежденията се третират като грешки.

## Изпълнете

```powershell
dotnet run --no-build -- --client
```

Очаквайте `input_required: original request has ended`. Въведете `brief` когато
бъдете подканени, след което очаквайте `complete: brief note about MCP`Повторете с `decline`
или `cancel`; не трябва да има бележка. SDK повтаря състоянието и прави нов опит само след като
обработчикът върне решението на потребителя.

За HTTP оставете този сървър да работи:

```powershell
dotnet run --no-build -- --http
```

В друг терминал:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Взаимодействието е същото. Спрете сървъра с Ctrl+C.

## Проверка

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Очаквайте пет успешно преминали теста и `preview_note` инструмента. Тестовете стартират и спират
собствените си сървъри. Inspector проверява откриването; клиентските тестове на SDK упражняват
целия обмен. Вижте [изходния код на API и доказателствата](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->