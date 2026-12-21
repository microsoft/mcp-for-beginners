# Вишекратна размена уноса са .NET-ом

Ова лекција је усмерена на [MCP спецификацију 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Научите `InputRequiredException`, временски ограничено заштићено стање и SDK
обрађивач за прикупљање уноса који од корисника тражи да донесе стварну одлуку. Прочитајте
[границе идентитета и поновног пуштања](../../README.md#protect-continuation-state).

## Предуслови и подешавање

Користите .NET SDK 10.0.404 и Python 3.13.17 за покретач тестова из стандардне библиотеке.
У овом директоријуму:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` и `ModelContextProtocol.AspNetCore` су фиксирани на
2.4.1, за циљни оквир `net10.0`. Минимална подржана верзија SDK-а је 2.0.0; овај пример користи
новији циљни оквир репозиторијума. Компилација третира упозорења као грешке.

## Покретање

```powershell
dotnet run --no-build -- --client
```

Очекивајте `input_required: original request has ended`. Унесите `brief` када
се то затражи, а затим очекујте `complete: brief note about MCP`. Поновите са `decline`
или `cancel`; не очекујте напомену. SDK враћа стање и покушава поново тек након што
обрађивач врати корисникову одлуку.

За HTTP, оставите овај сервер покренут:

```powershell
dotnet run --no-build -- --http
```

У другом терминалу:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Интеракција је иста. Зауставите сервер помоћу Ctrl+C.

## Провера

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Очекивајте пет успешно завршених тестова и `preview_note` алатку. Тестови покрећу и заустављају
сопствене сервере. Inspector проверава откривање; тестови SDK клијента проверавају
цео циклус размене. Погледајте [API изворе и доказе](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->