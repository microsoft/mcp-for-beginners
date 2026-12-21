# Вход с няколко обмени в Python

Този урок е съобразен със [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Научете се да връщате `input_required`, да защитавате състоянието, да получавате решение от потребителя и
да повтаряте заявката с точно ехо на състоянието. Прочетете
[урока за идентичността и границите на повторното възпроизвеждане](../../README.md#protect-continuation-state).

## Предварителни изисквания и настройка

Използвайте Python 3.13.17. В тази директория:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

В macOS//Linux активирайте с `source .venv/bin/activate` вместо това.
Фиксираните версии са MCP SDK 2.3.0, Uvicorn 0.54.0 и httpx2 2.17.0.
Минималната поддържана версия на SDK е 2.0.0; този пример използва по-нова целева версия на хранилището.

## Изпълнете

```powershell
python -W error client.py
```

Очаквайте `input_required: original request has ended`. Въведете `brief` когато
се появи подкана, след което очаквайте `complete: brief note about MCP`. Повторете с `decline`
или `cancel`; не очаквайте бележка. Клиентът никога не предоставя съгласие автоматично.

За HTTP оставете този сървър да работи:

```powershell
python -W error server.py --http
```

В друг терминал със същата среда:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Взаимодействието е същото. Спрете сървъра с Ctrl+C.

## Изпълнете лабораторното упражнение с URL режим

`url_server.py` предоставя `demo_forecast`, което събира измислен API ключ на
собствената си страница за loopback адрес. `url_client.py` показва точния URL и пита, преди да го
отвори в браузър; самият той никога не извлича URL адреса, а повтаря първоначалното извикване
за резултата. Прочетете първо
[обяснението на урока](../../README.md#ask-in-the-browser-without-exposing-credentials)
.

```powershell
python -W error url_client.py
```

Въведете `open`, влезте в страницата като `local-process`, въведете ключ, например
`demo-key-12345`, след което натиснете Enter в терминала. Очаквайте
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Въведете `decline` вместо това, за да видите
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Добавете `--no-browser` за да изведете URL адреса, вместо да отваряте браузър.

За HTTP оставете `python -W error url_server.py --http` да работи, след което изпълнете:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Влезте в страницата като `local-alice`, самоличността, която този клиент изпраща.

И двата клиента отхвърлят непозната стойност на `resultType` , която не разпознават, вместо да я третират
като завършена; вижте
[Проверете resultType, преди да предприемете действие](../../README.md#check-resulttype-before-you-act).

## Проверете

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Очаквайте пет успешни протоколни теста, `Ran 27 tests` с `OK` за тестовете в URL режим
и `resultType` тестове, както и инструмента `preview_note` . Тестовете стартират и спират
собствените си сървъри и изчакват всеки HTTP сървър да отговори, преди да започнат.
Inspector проверява откриването; клиентските тестове на SDK проверяват целия обмен.
Вижте [изходния код на API и доказателствата](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->