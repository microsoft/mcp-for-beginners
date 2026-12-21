# Лаборатория за удостоверяване в Enterprise: решение на TypeScript

> Този урок е съобразен със [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Тази адаптация изпълнява основния договор на лабораторията в рамките на един процес, със същите локални издатели,
аудитории и идентификатори на клиенти като в [решението на Python](../python/README.md). Тя
не се нуждае от MCP SDK, защото разглежда издаването и проверките на токени, а не транспорт на MCP. При всяко изпълнение се генерират ключове за подписване, така че хранилището не съдържа
ключове
.

## Предварителни изисквания

- Node.js 26.14.0
- Не са необходими облачни ресурси, акаунти или достъп до мрежата

## Стартиране

В тази папка изпълнете:

```powershell
npm ci
npm run build
npm test
```

Очаквайте `tests 13`, `pass 13`и `fail 0`. За да изведете обобщение без токени за всеки сценарий, изпълнете
За да изведете обобщение без токени за всеки сценарий, изпълнете `npm start`.

## Какво доказват тестовете

Всеки тест завършва с одит в `src/audit.ts`, който проверява всеки токен
издаден или приет, и прекъсва изпълнението, ако някой поток е разширил достъпа. Поток, който трябва да
спре, също няма отговор с токен или резултат от инструмент.

| Критерий | Тест |
| --- | --- |
| Три различни аудитории в обмена ID-JAG, а MCP сървърът отхвърля ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Токенът с идентификационни данни на клиента няма потребителски субект и не може да извиква инструмент, делегиран на потребител | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Токен с грешна аудитория се отхвърля, а контролният токен с правилната аудитория се приема | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Преминаване към делегиране на потребител, когато EMA не е обявен | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Чист отказ, когато EMA е задължителен или няма резервен вариант | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Несъответствие по RFC 9207 `iss` прекъсва изпълнението от клиента преди заявка за токен | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Отхвърлен токен за обновяване води до повторно оторизиране със същите обхвати | `handles a declined refresh token by re-authorizing with the same scopes` |
| Няма `offline_access` заявка, ако AS не го посочва | `doesn't ask for offline_access when the AS doesn't list it` |
| Обновяването никога не добавя обхвати | `never lets a refresh add scopes` |
| URL адреси на метаданни с път, в реда на SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Идентификационните данни се индексират по издател | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Делегиране на потребител с PKCE, `resource`и повишаване на нивото | `user delegation steps up to notes:write and acts for Alice` |

Ако премахнете `iss` сравнението от `checkAuthorizationResponse` в
`src/client.ts`, двата теста по RFC 9207 се провалят.

## Какво не повтаря тази адаптация

Лабораторията на Python разглежда и следните неща, които тази адаптация не включва:

- Доставчиците за удостоверяване на MCP Python SDK спрямо фикстурите
- Регистрация чрез CIMD и DCR след преместването на сървъра, както и DCR `application_type`
- Таблиците с нарушения на твърденията в ID-JAG и груповите правила на IdP
- Тест, който изпраща несъответстващи `Mcp-Method` или `Mcp-Name` заглавки. Сървърът на ресурсите ги проверява, но нито един тест в тази адаптация не изпраща несъответствие.
  Сървърът на ресурсите ги проверява, но нито един тест в тази адаптация не изпраща несъответствие.
- Проверки за съответствие между транскрипта и README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->