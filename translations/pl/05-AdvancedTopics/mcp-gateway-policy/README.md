# Polityka bramy: autoryzacja żądania rzeczywiście przekazywanego przez bramę

> Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

W wielu wdrożeniach MCP przed serwerem znajduje się brama. Kieruje ona ruchem,
ogranicza częstotliwość żądań i autoryzuje je, często bez analizowania JSON. Od
2026-07-28 klienci HTTP kopiują metodę JSON-RPC, nazwę narzędzia lub zasobu
oraz wybrane argumenty narzędzia do nagłówków HTTP, aby bramy mogły robić to
niewielkim kosztem. Te nagłówki to deklaracje klienta, a nie fakty. W tym ćwiczeniu
zbudujesz bramę, która sprawdza zgodność nagłówków z treścią, uwierzytelnia
token, a następnie autoryzuje na podstawie tokenu i przekazywanej treści, nigdy
na podstawie samego nagłówka.

Wyobraź sobie recepcję w biurowcu. Twoja plakietka gościa mówi: „Piętro 3,
spotkanie z Samem”. Pracownik ochrony sprawdza, czy plakietka zgadza się z wpisem w
rejestrze gości, sprawdza Twój dokument tożsamości i podejmuje decyzję na podstawie wpisu i
dokumentu. Jeśli plakietka nie zgadza się z wpisem, odsyła Cię do recepcji,
a sama plakietka nigdy nie otwiera drzwi.

## Cele nauki

- Sprawdź `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`oraz `Mcp-Param-*`
  względem treści JSON-RPC i odrzuć niezgodność, zwracając HTTP 400 i `-32020`.
- Oznacz adnotacją niejawny argument narzędzia za pomocą `x-mcp-header`i rozpoznawaj
  adnotacje zabronione przez specyfikację.
- Oddziel uwierzytelnianie (podpis, wystawca, odbiorca, termin ważności) od
  autoryzacji (zakresy uprawnień)i wykaż, że nagłówki będące odwzorowaniem treści nigdy nie przyznają dostępu.
- Zwróć wyzwanie `403 insufficient_scope` , a następnie przeprowadź ograniczone rozszerzenie uprawnień, które
  żąda sumy zakresów i obsługuje odmowę użytkownika.
- Przekaż W3C `traceparent`, `tracestate`i `baggage` przez połączenie MCP do
  dostawcy i usuń po drodze wrażliwe dane baggage.
- Ponów zapis, którego odpowiedź została utracona, z nowym identyfikatorem żądania i tym samym
  kluczem operacji, tak aby zapis nastąpił tylko raz.

## Wymagania wstępne

Ukończ [Powitanie MCP chronione przez OAuth](../mcp-oauth2-demo/README.md),
[Kierowanie żądań narzędzi MCP](../mcp-routing/README.md)oraz
[Żądania bezstanowe i jawne uchwyty](../../03-GettingStarted/17-stateless-core/README.md).
Przykład [autoryzacji CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
wprowadza kontrole nagłówków i RFC 9207, na których opiera się to ćwiczenie.

| Język | Środowisko uruchomieniowe | Przypięta wersja SDK | Instrukcje |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Rozwiązanie w Pythonie](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` i `@modelcontextprotocol/client` 2.4.0 | [Rozwiązanie w TypeScript](solution/typescript/README.md) |

Nie potrzebujesz subskrypcji chmury, prawdziwego dostawcy tożsamości ani produkcyjnych
danych uwierzytelniających. Wszystko działa na `127.0.0.1` z lokalnym wystawcą, którego klucz
podpisujący jest celowo publiczny, więc nigdy nie używaj go ponownie. Polityka Azure API Management
na końcu lekcji to opcjonalny, nieprzetestowany materiał dodatkowy.

## Przebieg żądania

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

Każde rozwiązanie ma te same cztery części:

| Część | Python | TypeScript | Działanie |
| --- | --- | --- | --- |
| Brama | `gateway.py` | `src/gateway.ts` | Waliduje, uwierzytelnia, autoryzuje, rejestruje span i przekazuje dokładnie te bajty, które sprawdziła. |
| Serwer MCP | `server.py` | `src/server.ts` | Udostępnia `get_forecast(region)` i `book_slot(operation_key, region, slot)`, ponownie sprawdza zakresy i wywołuje dostawcę. |
| Klient hosta | `client.py` | `src/client.ts` | Odwzorowuje nagłówki, rozszerza zakresy, propaguje kontekst śledzenia i bezpiecznie ponawia żądania, których odpowiedzi utracono. |
| Wystawca ćwiczeniowy | `tokens.py` | `src/tokens.ts` | Wystawia i weryfikuje tokeny HS256 oraz przeprowadza symulowaną zgodę i wymianę kodu. |

## Uruchom ćwiczenie

Z katalogu [`solution/python`](solution/python/README.md)zainstaluj przypiętą wersję SDK i
uruchom klienta hosta. Uruchamia on dostawcę, serwer MCP i bramę
na wolnych portach interfejsu loopback.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Oczekiwane wyniki:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Wynik | Co pokazuje |
| --- | --- |
| `tools/list` | Żadne z narzędzi nie jest wykluczone, więc obie adnotacje `x-mcp-header` są prawidłowe. |
| `same_trace` | Span serwera ma ten sam identyfikator śladu co host. |
| `provider hop` | Host wysłał `tenant=contoso,user.email=alice@example.com`. Tylko element `tenant` z listy dozwolonych dotarł do dostawcy. |
| `step-up consent` | Token zawierał `forecast:read`. Wyzwanie `book_slot` żądało `slots:book`, a klient zażądał sumy obu zakresów. |
| `book_slot` | Brama odrzuciła pierwszą odpowiedź po zatwierdzeniu rezerwacji. Ponowne żądanie użyło nowego identyfikatora żądania i tego samego klucza operacji, więc magazyn zwrócił poprzedni wynik rezerwacji zamiast tworzyć drugą. |

Rozwiązanie w TypeScript zawiera tylko testy. Z katalogu
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Sprawdź nagłówki routingu względem treści

Klient Streamable HTTP wysyła te nagłówki w każdym żądaniu POST. Brama może
je odczytać bez analizowania JSON, musi więc najpierw sprawdzić, czy są prawdziwe.

| Nagłówek | Źródło w treści | Wymagany w |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Każdym żądaniu |
| `Mcp-Method` | `method` | Każdym żądaniu |
| `Mcp-Name` | `params.name` | `tools/call` i `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Metoda, która niczego nie wskazuje, taka jak `tools/list` lub `server/discover`, nie ma
`Mcp-Name`i brama ją akceptuje:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Zacznij od prawidłowego żądania i zmień jedną rzecz, a brama je odrzuci
przed przekazaniem czegokolwiek. To te same przypadki negatywne, które
[przykład zabezpieczeń 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
wysyła do swojego serwera:

| Zmiana w prawidłowym żądaniu | Wynik | Test w Pythonie |
| --- | --- | --- |
| Usuń `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Wyślij `Mcp-Method: tools/list` z treścią `tools/call` typu | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Wyślij `tools/call` bez `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Wyślij `resources/read` z `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Usuń `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Wyślij `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` z `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Prawidłowe żądanie `tools/list` powyżej, bez `Mcp-Name`, to
`test_tools_list_without_mcp_name_passes`.

W przypadku `resources/read`, `Mcp-Name` zawiera identyfikator URI, na przykład
`Mcp-Name: forecast://regions`. Wartość, której nie można przesłać jako zwykłego ASCII, używa
znacznika `=?base64?...?=` , a brama dekoduje ją przed porównaniem.

Brama wykonuje kontrole w ustalonej kolejności, a każde niepowodzenie zatrzymuje
żądanie przed przekazaniem czegokolwiek:

1. Odrzuć przeglądarkowy `Origin` (403), treść inną niż JSON (415)lub treść większą niż
   64 KB (413).
2. Uwierzytelnij token bearer (401).
3. Przeanalizuj jedno żądanie JSON-RPC (`-32700` lub `-32600`).
4. Odrzuć powtórzony nagłówek routingu, brakujący `MCP-Protocol-Version`
   (`-32020`)lub wersję nieobsługiwaną przez bramę (`-32022`).
5. Sprawdź `Mcp-Method` i `Mcp-Name` względem treści (`-32020`).
6. Wyszukaj narzędzie lub metodę w polityce bramy. Wszystko, czego nie ma na liście, otrzymuje
   403 `access_denied`.
7. Sprawdź każdy nagłówek `Mcp-Param-*` względem argumentów narzędzia (`-32020`).
8. Sprawdź zakresy (403 `insufficient_scope`).
9. Zarejestruj span bramy i przekaż zwalidowane bajty.

Nagłówek niezgodny z treścią powoduje zwrócenie HTTP 400 i błędu JSON-RPC,
na przykład:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Odwzoruj niejawny argument za pomocą `Mcp-Param-Region`

Serwer może poprosić klientów o skopiowanie argumentu narzędzia do nagłówka `Mcp-Param-{Name}`
. Region prognozy nie jest tajny, więc serwer Python oznacza go adnotacją:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` zwraca następnie ten schemat właściwości, a klient wysyła
`Mcp-Param-Region: north` przy każdym wywołaniu:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Według specyfikacji adnotacja jest nieprawidłowa, gdy jej wartość jest pusta, nie jest
tokenem RFC 9110 lub powtarza inną adnotację bez uwzględnienia wielkości liter. Jest
również nieprawidłowa dla parametru `number`, `object`, lub `array` albo dla właściwości
osiąganej przez `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
lub `$ref`. Klienci muszą usuwać narzędzia z nieprawidłową adnotacją ze swojej
listy narzędzi. Python SDK idzie dalej i odmawia rejestracji takiego narzędzia.

> [!IMPORTANT]
> Serwery proxy, systemy równoważenia obciążenia i dzienniki mogą widzieć wartości nagłówków. Nigdy nie oznaczaj adnotacją
> hasła, klucza API, tokenu ani danych osobowych. Specyfikacja mówi, że serwery
> **NIE POWINNY** tego robić.

Brama przekazuje również nierozpoznany nagłówek `Mcp-Param-*` , zgodnie z wymaganiami
specyfikacji, ale taki nagłówek nigdy nie zmienia decyzji wynikającej z polityki.

## Uwierzytelnij, a następnie autoryzuj na podstawie treści

Brama wykonuje dwie oddzielne kontrole, a test obejmuje każde niepowodzenie
z osobna.

**Uwierzytelnianie** odpowiada na pytanie „Kto wywołuje?”. Brama weryfikuje
podpis, `iss`, `aud`oraz `exp`. Token od innego wystawcy jest odrzucany nawet
wtedy, gdy zawiera wszystkie zakresy, a token wystawiony dla innego zasobu jest odrzucany,
ponieważ odbiorcą musi być URL tej bramy. Oba otrzymują 401 `invalid_token`.
Żądanie bez tokenu otrzymuje 401 bez kodu błędu, a także `scope` i
`resource_metadata` aby klient wiedział, od czego zacząć:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Autoryzacja** odpowiada na pytanie „Czy ten wywołujący może zrobić to, o co prosi treść?”. Brama
odczytuje nazwę narzędzia z treści (po potwierdzeniu zgodności nagłówków z treścią) i
wyszukuje wymagany zakres. `slots:admin` implikuje `slots:book`, ponieważ
serwery muszą uwzględniać hierarchie zakresów. Brakujący zakres powoduje jedno
wyzwanie zawierające wszystkie zakresy wymagane przez operację:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Nagłówki będące odwzorowaniem treści nigdy nie autoryzują. Żądanie, którego nagłówki wskazują
`get_forecast` a treść wywołuje `book_slot` nie przechodzi kontroli nagłówków, zanim
zostanie uruchomiona logika zakresów. Tożsamość wywołującego pochodzi wyłącznie z deklaracji `sub`
tokenu. Brama ignoruje `clientInfo` i przekazuje tylko nagłówki z listy dozwolonych,
więc nagłówek taki jak `X-User: admin` nigdy nie dociera do serwera.

Serwer MCP ponownie waliduje ten sam token i sprawdza zakresy, więc żądanie,
które omija bramę, nadal nie może zrobić więcej, niż pozwala jego token. Gdy
serwer wywołuje dostawcę, używa własnych danych uwierzytelniających, nigdy tokenu użytkownika.

## Rozszerz uprawnienia, gdy brakuje zakresu

Gdy host otrzyma `403 insufficient_scope`, wykonuje następujące czynności:

1. Odczytuje `scope` z wyzwania.
2. Żąda sumy zakresów, o które prosił wcześniej, i zakresów wskazanych w
   wyzwaniu. W Pythonie `union_scopes()` z `mcp.client.auth.utils` realizuje tę czynność.
3. Przeprowadza procedurę zgody. Wystawca ćwiczeniowy wywołuje funkcję zwrotną zgody, którą test może ustawić
   tak, aby zatwierdziła, odmówiła lub przyznała tylko niektóre zakresy.
4. Weryfikuje `iss` w odpowiedzi autoryzacyjnej zgodność z zapisanym wystawcą
   przed wymianą kodu (RFC 9207).
5. Ponawia pierwotne żądanie jeden raz, używając nowego tokenu i nowego identyfikatora żądania.

Klient zezwala na jedno podwyższenie poziomu autoryzacji dla każdego serwera i operacji. Jeśli użytkownik
odmówi, klient zgłasza `StepUpDeclined`, zachowuje dotychczasowy token i
nie wyświetla ponownie monitu dla tej operacji. Wywołania, na które poprzedni token już
zezwalał, nadal działają. Jeśli wystawca przyzna tylko część zakresów, ponowienie
również się nie powiedzie i klient przerwie działanie zamiast ponawiać w pętli.

> [!NOTE]
> Laboratoryjny wystawca nie obsługuje przekierowania przeglądarki, PKCE, wykrywania ani
> rejestracji klienta. Pokazuje jedynie logikę zgody, sumy `iss`i ponowienia. Użyj
> przykładu autoryzacji [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> lub prawdziwego dostawcy tożsamości, aby zrealizować pełny przepływ kodu autoryzacyjnego.

## Przenoszenie śladu przez przeskok MCP

Host umieszcza kontekst śledzenia W3C w `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Każdy przeskok rozpoczyna ślad podrzędny z tym samym identyfikatorem śladu i nowym identyfikatorem śladu podrzędnego:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Ślady bramy i serwera są równorzędne, ponieważ brama przekazuje
niezmienione ciało, więc `_meta.traceparent` nadal wskazuje ślad hosta. Aby
brama była rodzicem serwera, musiałaby zmodyfikować właśnie
zweryfikowane ciało.

Podczas komunikacji z dostawcą serwer przesyła ślad w standardowych nagłówkach HTTP. Przekazuje
dalej `tracestate` tylko wtedy, gdy `traceparent` został sparsowany, i zachowuje wyłącznie
dozwolone klucze baggage. Usuwa właściwości elementów oddzielone średnikami,
ponieważ lista dozwolonych kluczy nie autoryzuje tych właściwości. Usuwa to
`user.email` zarówno jako osobny element, jak i jako właściwość w `tenant`. Nieprawidłowo sformatowany
`traceparent` nie powoduje niepowodzenia wywołania. Serwer rozpoczyna nowy ślad i odrzuca
`tracestate`, zgodnie z wymaganiami W3C Trace Context.

## Ponowienie żądania po utracie odpowiedzi bez powtórzenia skutku ubocznego

W dniu 2026-07-28 uszkodzony strumień odpowiedzi powoduje utratę żądania będącego w toku. Nie ma
możliwości `Last-Event-ID` odtworzenia. Klient musi ponownie wysłać żądanie z nowym
identyfikatorem żądania, dlatego aplikacja musi bezpiecznie obsłużyć ponowienie.

Testowa brama przekazuje wywołanie `book_slot` , pozwala zatwierdzić rezerwację, a
następnie zwraca pusty strumień zdarzeń. Klient nie otrzymuje odpowiedzi i zgłasza
`ResponseLost`. Następnie wysyła te same argumenty, w tym ten sam
`operation_key`, z nowym identyfikatorem JSON-RPC. Magazyn rezerwacji jest indeksowany według wywołującego
i klucza operacji, więc zwraca pierwszą rezerwację z `replayed: true`
zamiast tworzyć kolejną. Odpowiadający test pokazuje, że nowy klucz spowodowałby utworzenie
dwóch rezerwacji, a inny test pokazuje, że ponowne użycie klucza z innymi argumentami kończy się błędem.

> [!TIP]
> Wygeneruj klucz operacji raz dla każdej intencji użytkownika, przed pierwszą
> próbą, i używaj go ponownie przy każdym ponowieniu tej intencji.

## Wymagania normatywne i praktyka laboratoryjna

| Reguła | Poziom | Źródło | Dowody z laboratorium |
| --- | --- | --- | --- |
| Wysyłaj `Mcp-Method` w każdym żądaniu oraz `Mcp-Name` w `tools/call`, `resources/read`, a także `prompts/get` | WYMAGANE | [Standardowe nagłówki żądania](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Testy routingu |
| Odrzucaj brakujący lub niezgodny nagłówek routingu kodem 400 i `-32020` | MUSI | [Walidacja serwera](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Testy routingu |
| Pośrednik, który polega na lustrzanych nagłówkach, odrzuca brakującą lub starszą wersję | POWINIEN | [Walidacja serwera](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Testy wersji |
| Serwery mogą dodawać adnotacje do parametrów; klienci odwzorowują je w nagłówkach i odrzucają narzędzia z nieprawidłowymi adnotacjami | MOŻE / MUSI | [Niestandardowe nagłówki z parametrów narzędzia](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` testy |
| Nie dodawaj adnotacji do parametrów poufnych | NIE POWINIEN | [Narzędzia: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` to jedyna wartość z adnotacją |
| Weryfikuj wartości nagłówków względem treści; przekazuj nierozpoznane `Mcp-Param-*` nagłówki | MUSI | [Zachowanie serwera w przypadku niestandardowych nagłówków](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` testy |
| Weryfikuj nagłówek `Origin` i odrzucaj nieprawidłowy kodem 403 | MUSI | [Zabezpieczenia i punkt końcowy](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Test origin |
| Weryfikuj odbiorcę tokenu; zwracaj 401 w przypadku nieprawidłowego lub wygasłego tokenu | MUSI | [Obsługa tokenów](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Testy uwierzytelniania |
| Nie przekazuj tokenu klienta do nadrzędnego interfejsu API | NIE MOŻE | [Uwagi dotyczące bezpieczeństwa](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Test poświadczeń dostawcy |
| Zwracaj 403 z `insufficient_scope`, `scope`i `resource_metadata`, wymieniając wszystkie wymagane zakresy w jednym wyzwaniu | POWINIEN | [Błędy środowiska wykonawczego z niewystarczającym zakresem](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Testy zakresów |
| Uwzględniaj hierarchie zakresów | MUSI | [Przepływ podwyższania poziomu autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` test |
| Żądaj sumy zakresów, ponawiaj najwyżej kilka razy i śledź liczbę prób | POWINIEN | [Przepływ podwyższania poziomu autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Testy podwyższania poziomu |
| Weryfikuj obecny parametr `iss` przed wymianą kodu | MUSI | [Weryfikacja odpowiedzi autoryzacyjnej](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Testy RFC 9207 |
| Jeśli występuje, `traceparent`, `tracestate`oraz `baggage` muszą być zgodne z formatami W3C | MUSI | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Testy śledzenia |
| Ponownie wysyłaj żądanie z uszkodzonego strumienia, używając nowego identyfikatora żądania | MUSI | [Pozycja 9 dziennika zmian](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Testy utraconych odpowiedzi |
| Odrzucaj nieznane narzędzia, stosuj listę dozwolonych przekazywanych nagłówków, filtruj baggage i używaj klucza operacji | Praktyka | To laboratorium | Wszystkie grupy testów |

## Odwzorowanie kontroli na Azure API Management (opcjonalne)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) przedstawia te same kontrole jako szkic zasad Azure API
Management, zgodnie z
[Konfiguracja granicy APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Wykorzystuje `validate-jwt` do uwierzytelniania, parsuje treść za pomocą
`preserveContent: true`, porównuje `Mcp-Method`, `Mcp-Name`oraz
`Mcp-Param-Region` z treścią, sprawdza zakresy z zweryfikowanego tokenu i
przekazuje żądanie za pomocą `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` To opcjonalne, nieprzetestowane ćwiczenie. Nie zostało wdrożone ani uruchomione. Przetestuj
> je w środowisku API Management innym niż produkcyjne, zanim zaczniesz na nim polegać. Testy
> w Pythonie i TypeScript stanowią zachowanie referencyjne.

## Zauważalne różnice między SDK

- **Nieprawidłowe adnotacje:** Python zgłasza `InvalidSignature` podczas rejestrowania
  narzędzia. TypeScript 2.4.0 rejestruje ostrzeżenie i mimo to je rejestruje, więc
  test TypeScript sprawdza własny skaner adnotacji bramy.
- **Kontrole routingu:** Pythonowe `classify_inbound_request()` sprawdzają `Mcp-Name`.
  SDK TypeScript ukrywa wewnętrznie kontrole obecności i nazwy, więc
  `src/gateway.ts` wykonuje je samodzielnie.
- **Wyzwanie przy braku tokenu:** Obie bramy laboratoryjne nie wysyłają kodu błędu, gdy
  brakuje tokenu, zgodnie z zaleceniem sekcji 3.1 RFC 6750. Własne
  SDK TypeScript `requireBearerAuth` dodaje `invalid_token`.
- **Topologia:** Python uruchamia bramę, serwer i dostawcę jako trzy
  nasłuchujące lokalnie procesy. TypeScript uruchamia lokalnie tylko bramę i wywołuje
  serwer oraz dostawcę w procesie.

## Weryfikacja zachowania

Python ma 44 testy w `test_gateway.py`, a TypeScript ma 27 testów w
`test/gateway.test.ts`. Testy działają offline i używają tymczasowych portów lokalnych.

| Kryterium | Test w Pythonie | Test w TypeScript |
| --- | --- | --- |
| Prawidłowe żądanie bez `Mcp-Name` przechodzi | `test_tools_list_without_mcp_name_passes` | "tools/list bez Mcp-Name przechodzi" |
| `Mcp-Name` to URI w `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Nieprzeniesione |
| Brakujący lub niezgodny `Mcp-Method` kończy się kodem 400, a `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "brakujący Mcp-Method jest odrzucany kodem 400 i -32020", "Mcp-Method niezgodny z treścią jest odrzucany" |
| Brakujący lub niezgodny `Mcp-Name` jest odrzucany i nie jest przekazywany dalej | `test_missing_mcp_name_on_tools_call_rejected` | "Mcp-Name niezgodny z treścią jest odrzucany i nie jest przekazywany dalej", "wywołanie tools/bez Mcp-Name jest odrzucane i nie jest przekazywane dalej" |
| Weryfikowana jest wersja protokołu | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "brak wersji protokołu daje -32020, a starsza wersja -32022" |
| Powtórzone nagłówki, `Origin`, a także GET są odrzucane | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "powtórzony nagłówek routingu jest odrzucany" |
| Prawidłowa adnotacja `Mcp-Param-Region` jest odwzorowywana w nagłówku i weryfikowana | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "wymieniony schemat zawiera x-mcp-header, a klient SDK go odwzorowuje" |
| Nieprawidłowa adnotacja jest odrzucana | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "prawidłowe i nieprawidłowe adnotacje x-mcp-header" |
| Niezgodność nagłówka/z treścią lub brak `Mcp-Param` nagłówka jest odrzucany | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "nagłówek Region niezgodny z treścią jest odrzucany i nie jest przekazywany dalej", "brakujący nagłówek Region jest odrzucany" |
| Nierozpoznany `Mcp-Param` nagłówek jest przekazywany dalej, ale nie przyznaje żadnych uprawnień | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Nieprzeniesione |
| Uwierzytelnianie: brak tokenu, wystawca, odbiorca, wygaśnięcie, podpis | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "brakujący token daje 401 z metadanymi zasobu i bez kodu błędu", "token od niewłaściwego wystawcy daje 401 nawet przy wszystkich zakresach", "token dla innego zasobu daje 401", "wygasły token daje 401" |
| Autoryzacja: zakresy, niezależne od wystawcy | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "brakujący zakres daje 403 insufficient_scope z zakresem do zażądania" |
| Odwzorowane nagłówki i `clientInfo` nie nadają uprawnień | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "odwzorowane nagłówki nie nadają uprawnień: nagłówki wskazują dozwolone narzędzie, a treść inne", "tożsamość pochodzi z tokenu, a nie z clientInfo ani nagłówka" |
| Serwer ponownie sprawdza zakresy | `test_server_rechecks_scope_when_gateway_bypassed` | "serwer ponownie sprawdza zakresy, gdy pominięto bramę" |
| Podwyższenie poziomu: wyzwanie, zgoda, suma, jedno ponowienie | `test_step_up_challenge_consent_union_and_single_retry` | "wyzwanie, zgoda, suma zakresów i jedno ponowienie" |
| Odmowa podwyższenia poziomu zachowuje dotychczasowy dostęp i nie powoduje zapętlenia | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "odmowa zachowuje dotychczasowy dostęp i nie powoduje zapętlenia" |
| Liczba ponowień przy podwyższaniu poziomu jest ograniczona | `test_step_up_bounded_when_issuer_grants_subset` | "liczba ponowień jest ograniczona, gdy wystawca przyznaje tylko część zakresów" |
| RFC 9207 `iss` jest sprawdzane przed wymianą kodu | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: nieprawidłowa lub brakująca wartość iss zatrzymuje działanie przed wymianą tokenu" |
| Ten sam identyfikator śladu i prawidłowe relacje rodzic-dziecko u dostawcy | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "ten sam identyfikator śladu, nowe identyfikatory śladów podrzędnych, zachowany tracestate, odrzucone poufne baggage" |
| `tracestate` zachowany, poufne baggage odrzucone, token użytkownika nieprzekazany | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "ten sam identyfikator śladu, nowe identyfikatory śladów podrzędnych, zachowany tracestate, odrzucone poufne baggage" |
| Nieprawidłowo sformatowany `traceparent` rozpoczyna nowy ślad | `test_malformed_traceparent_starts_new_trace_not_rejected` | "nieprawidłowy traceparent rozpoczyna nowy ślad zamiast powodować niepowodzenie wywołania" |
| Utracona odpowiedź: nowy identyfikator, ten sam klucz, jeden skutek uboczny, brak `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "nowy identyfikator żądania, ten sam klucz operacji, jedna rezerwacja" |
| Utracona odpowiedź, gdy nie ma już prób ponowienia, powoduje zgłoszenie `ResponseLost` | `test_fresh_key_retry_would_double_book` | „utracona odpowiedź jest zgłaszana jako ResponseLost po wyczerpaniu prób ponowienia” |
| Nowy klucz powoduje podwójną rezerwację, a ponowne użycie klucza z nowymi argumentami kończy się błędem | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Nie przeniesiono |
| Udokumentowany przykładowy wynik jest zgodny | `test_documented_demo_output` | Nie dotyczy |

## Czego nie obejmuje to laboratorium

- Rzeczywisty dostawca tożsamości, przekierowania przeglądarki, PKCE, odnajdywanie serwera autoryzacji,
  rejestracja klienta i tokeny odświeżania.
- SDK OpenTelemetry i eksporter. Laboratorium zapisuje ślady w pamięci, aby testy
  mogły je sprawdzać.
- Buforowanie odpowiedzi na bramie. Sprawdź `cacheScope` przed tym, zanim
  zbuforuje je współdzielony pośrednik.
- Rozszerzenie Tasks, ograniczanie liczby żądań i zarządzanie kluczami w środowisku produkcyjnym.

## Pochodzenie źródeł

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, oraz
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (odrzuca nieprawidłowy `x-mcp-header` podczas rejestracji) oraz
  `src/mcp/client/auth/utils.py` (`union_scopes` oraz
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) oraz
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Wzorce z laboratorium są zgodne z `02-Security/samples/cimd-dcr-auth` w tym
  repozytorium, nie wprowadzając w nim zmian.
- [Transport Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autoryzacja](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  i [dziennik zmian z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), oraz
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Wróć do [lekcji „Zaawansowane zagadnienia”](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->