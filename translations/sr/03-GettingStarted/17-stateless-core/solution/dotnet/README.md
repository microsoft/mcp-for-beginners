# Језгро без стања са .NET

Ова лекција прати [спецификацију MCP-а 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Научите како функционишу стварно откривање, метаподаци по захтеву, експлицитне ручке и
овлашћивање између реплика. Прочитајте [лекцију и упозорење о идентитету само за локалну употребу](../../README.md)
пре покретања HTTP режима.

## Предуслови и подешавање

Користите .NET SDK 10.0.404 и Python 3.13.17 за тестни покретач из стандардне библиотеке.
У овом директоријуму:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` и `ModelContextProtocol.AspNetCore` су закључани на верзију
2.4.1, за циљни оквир `net10.0`. Минимална подржана верзија SDK-а је 2.0.0; овај пример користи
новији циљни оквир репозиторијума. Упозорења се при компилацији третирају као грешке.

## Покрените

```powershell
dotnet run --no-build -- --client
```

Очекујте `Discovered 2026-07-28`, називе оба алата и резултат који садржи `guide`.
Клијент фиксира ревизију и обавља стварно откривање без резервног преласка на застарели начин.

За HTTP режим оставите овај сервер покренут:

```powershell
dotnet run --no-build -- --http
```

У другом терминалу:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Очекујте JSON резултат који садржи `guide`. Тестови потврђују да се креирање и
наставак обављају на различитим репликама. Зауставите сервер помоћу Ctrl+C.

## Проверите

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Очекујте пет успешних тестова и два наведена алата. Тестови покрећу и заустављају сопствене сервере.
Сопствени сервери. Порекло API-ја и ограничења доказа наведени су у [лекцији](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->