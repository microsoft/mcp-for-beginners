# Лабораторија за корпоративну аутентификацију: TypeScript решење

> Ова лекција је намењена спецификацији [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ова верзија покреће основни уговор лабораторије унутар процеса, са истим локалним издаваоцима,
аудиторијумима и ID-овима клијената као у [Python решењу](../python/README.md). Она
не захтева MCP SDK, јер покрива издавање токена и провере, а не
MCP транспорт. При сваком покретању генеришу се кључеви за потписивање, тако да у репозиторијуму нема
кључева.

## Предуслови

- Node.js 26.14.0
- Нису потребни ресурси у облаку, налози нити приступ мрежи

## Покретање

Из ове фасцикле покрените:

```powershell
npm ci
npm run build
npm test
```

Очекујте `tests 13`, `pass 13`, и `fail 0`.
да бисте приказали сажетак сваког сценарија без токена, покрените `npm start`.

## Шта тестови доказују

Сваки тест се завршава ревизијом у `src/audit.ts`, која проверава сваки токен
који је издат или прихваћен и прекида извршавање ако је било који ток проширио приступ. Ток који мора
да се заустави такође нема одговор са токеном нити резултат алатке.

| Критеријум | Тест |
| --- | --- |
| Три различита аудиторијума у размени ID-JAG, а MCP сервер одбија ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Токен за акредитиве клијента нема кориснички субјекат и не може да позове алатку делегирану кориснику | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Токен са погрешним аудиторијумом се одбија, уз исправно адресиран контролни токен | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Прелазак на делегирање корисника ако EMA није оглашен | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Уредан неуспех ако је EMA обавезан или нема резервне могућности | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Неслагање по RFC 9207 `iss` зауставља клијента пре било каквог захтева за токен | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Одбијање токена за освежавање доводи до поновне ауторизације са истим опсезима | `handles a declined refresh token by re-authorizing with the same scopes` |
| Нема `offline_access` захтева ако га AS не наведе | `doesn't ask for offline_access when the AS doesn't list it` |
| Освежавање никада не додаје опсеге | `never lets a refresh add scopes` |
| URL-ови метаподатака са путањама, редоследом према SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Акредитиви се индексирају по издаваоцу | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Делегирање корисника уз PKCE, `resource`, и појачану аутентификацију | `user delegation steps up to notes:write and acts for Alice` |

Ако уклоните `iss` поређење из `checkAuthorizationResponse` у
`src/client.ts`, два теста за RFC 9207 неће проћи.

## Шта ова верзија не обухвата

Python лабораторија обухвата и следеће, а ова верзија не:

- провајдере аутентификације из MCP Python SDK-а уз фикстуре
- регистрацију CIMD и DCR након премештања сервера, као и DCR `application_type`
- табеле кршења тврдњи ID-JAG-а и смернице група IdP-а
- Тест који шаље неусклађена `Mcp-Method` или `Mcp-Name` заглавља. Ресурсни
  сервер их проверава, али ниједан тест у овој верзији не шаље неусклађена заглавља.
- провере доследности транскрипта и README-а

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->