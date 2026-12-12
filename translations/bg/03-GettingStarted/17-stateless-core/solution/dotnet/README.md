# Ядро без състояние с .NET

Този урок е насочен към [спецификацията MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Научете как се извършват реално откриване, задаване на метаданни за всяка заявка, използване на изрични дескриптори и оторизация между реплики
. Прочетете [урока и предупреждението за идентичността, предназначена само за локална употреба](../../README.md)
преди да стартирате HTTP режима.

## Предварителни изисквания и настройка

Използвайте .NET SDK 10.0.404 и Python 3.13.17 за тестовия изпълнител, базиран на стандартната библиотека.
В тази директория:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` и `ModelContextProtocol.AspNetCore` са фиксирани към версия
2.4.1, с целева платформа `net10.0`. Минималната поддържана версия на SDK е 2.0.0; в този пример се използва
по-новата целева платформа на хранилището. При компилация предупрежденията се третират като грешки.

## Изпълнете

```powershell
dotnet run --no-build -- --client
```

Очаквайте `Discovered 2026-07-28`, имената на двата инструмента и резултат, съдържащ `guide`.
Клиентът фиксира версията и извършва реално откриване без резервен вариант за остарели версии.

За HTTP оставете този сървър да работи:

```powershell
dotnet run --no-build -- --http
```

В друг терминал:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Очаквайте JSON резултат, съдържащ `guide`. Тестовете проверяват, че създаването и
продължаването използват различни реплики. Спрете сървъра с Ctrl+C.

## Проверете

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Очаквайте пет успешни теста и два изброени инструмента. Тестовете стартират и спират собствените си
сървъри. Произходът на API и ограниченията на доказателствата са описани в [урока](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->