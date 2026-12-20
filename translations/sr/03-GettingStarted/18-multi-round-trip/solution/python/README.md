# Вишеструка размена у Python-у

Ова лекција се односи на [спецификацију MCP-а 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Научите да вратите `input_required`, заштитите стање, добијете одлуку корисника и
поновите покушај уз тачно поновљено стање. Прочитајте
[границе идентитета и поновног извођења лекције](../../README.md#protect-continuation-state).

## Предуслови и подешавање

Користите Python 3.13.17. У овом директоријуму:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

На macOS-у/Linux-у, активирајте помоћу `source .venv/bin/activate` уместо тога.
Користе се MCP SDK 2.3.0, Uvicorn 0.54.0 и httpx2 2.17.0.
Најстарија подржана верзија SDK-а је 2.0.0; овај пример користи новију верзију коју циља репозиторијум.

## Покретање

```powershell
python -W error client.py
```

Очекујте `input_required: original request has ended`. Унесите `brief` када
се то затражи, па очекујте `complete: brief note about MCP`. Поновите са `decline`
или `cancel`; не би требало да се појави никаква белешка. Клијент никада аутоматски не даје сагласност.

За HTTP, оставите овај сервер покренут:

```powershell
python -W error server.py --http
```

У другом терминалу, у истом окружењу:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Интеракција је иста. Зауставите сервер помоћу Ctrl+C.

## Покрените лабораторијску вежбу у режиму URL-а

`url_server.py` излаже `demo_forecast`, који прикупља измишљени API кључ на
сопственој повратној страници. `url_client.py` приказује тачну URL адресу и пита пре него што
отвори прегледач, сам не преузима URL и поново покреће првобитни позив
да би добио резултат. Најпре прочитајте
[водич кроз лекцију](../../README.md#ask-in-the-browser-without-exposing-credentials)
најпре.

```powershell
python -W error url_client.py
```

Унесите `open`, пријавите се на страници као `local-process`, унесите кључ као што је
`demo-key-12345`, па притисните Enter у терминалу. Очекујте
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Унесите `decline` уместо тога да бисте видели
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Додајте `--no-browser` да бисте одштампали URL уместо да отворите прегледач.

За HTTP, оставите `python -W error url_server.py --http` покренут, па покрените:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Пријавите се на страници као `local-alice`, идентитет који овај клијент шаље.

Оба клијента одбацују `resultType` који не препознају, уместо да га сматрају завршеним; погледајте
као завршен; погледајте
[Проверите resultType пре него што поступите](../../README.md#check-resulttype-before-you-act).

## Проверка

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Очекујте пет успешно положених протоколарних тестова, `Ran 27 tests` са `OK` за режим URL-а
и `resultType` тестовима, као и `preview_note` алатом. Тестови покрећу и заустављају
сопствене сервере и чекају да сваки HTTP сервер одговори пре него што почну.
Inspector проверава откривање; тестови SDK клијента испитују целокупну размену.
Погледајте [изворе API-ја и доказе.](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->