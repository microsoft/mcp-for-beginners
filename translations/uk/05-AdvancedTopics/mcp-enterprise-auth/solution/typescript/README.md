# Лабораторія корпоративної автентифікації: рішення на TypeScript

> Цей урок орієнтований на [специфікацію MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Цей порт виконує основний контракт лабораторії в межах одного процесу, з тими самими локальними емітентами,
аудиторіями та ідентифікаторами клієнтів, що й у [рішенні Python](../python/README.md). Він
не потребує MCP SDK, оскільки розглядає видачу токенів і перевірки, а не
транспорт MCP. Під час кожного запуску генеруються ключі підпису, тому в репозиторії немає
ключів.

## Передумови

- Node.js 26.14.0
- Жодних хмарних ресурсів, облікових записів чи доступу до мережі

## Запуск

З цієї папки виконайте:

```powershell
npm ci
npm run build
npm test
```

Очікуйте `tests 13`, `pass 13`, а також `fail 0`. Щоб вивести зведення без токенів для кожного сценарію, виконайте
Щоб вивести зведення без токенів для кожного сценарію, виконайте `npm start`.

## Що доводять тести

Кожен тест завершується аудитом у `src/audit.ts`, який перевіряє кожен токен
виданий або прийнятий, і завершується помилкою, якщо якийсь потік розширив доступ. Потік, який має
припинитися, також не повертає відповіді з токеном і результату інструмента.

| Критерій | Тест |
| --- | --- |
| Три окремі аудиторії в обміні ID-JAG, а сервер MCP відхиляє ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Токен за обліковими даними клієнта не має суб’єкта-користувача й не може викликати інструмент із делегуванням користувача | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Токен із неправильною аудиторією відхиляється, а контрольний токен із правильною аудиторією приймається | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Резервний перехід до делегування користувача, якщо EMA не оголошено | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Чистий збій, коли EMA обов’язковий або резервного варіанта немає | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Невідповідність `iss` за RFC 9207 зупиняє клієнт до будь-якого запиту токена | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Відмова в оновленні токена призводить до повторної авторизації з тими самими областями дії | `handles a declined refresh token by re-authorizing with the same scopes` |
| Жодного `offline_access` запиту, якщо AS не вказує його | `doesn't ask for offline_access when the AS doesn't list it` |
| Оновлення ніколи не додає областей дії | `never lets a refresh add scopes` |
| URL-адреси метаданих зі шляхом у порядку SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Облікові дані прив’язані до емітента | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Делегування користувача з PKCE, `resource`і посилення автентифікації | `user delegation steps up to notes:write and acts for Alice` |

Якщо вилучити `iss` порівняння з `checkAuthorizationResponse` у
`src/client.ts`, два тести RFC 9207 завершаться помилкою.

## Що цей порт не відтворює

Лабораторія Python також охоплює наведене нижче, а цей порт — ні:

- Провайдери автентифікації MCP Python SDK щодо тестових даних
- Реєстрація CIMD і DCR після переміщення сервера, а також DCR `application_type`
- Таблиці порушень вимог до тверджень ID-JAG і політики груп IdP
- Тест, який надсилає невідповідні `Mcp-Method` або `Mcp-Name` заголовки. Сервер ресурсів
  перевіряє їх, але жоден тест у цьому порту не надсилає невідповідність.
- Перевірки узгодженості стенограми та README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->