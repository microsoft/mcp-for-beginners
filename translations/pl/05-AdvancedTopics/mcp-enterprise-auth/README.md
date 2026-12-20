# Kto wydał ten token i dla kogo?

> Ta lekcja jest zgodna ze specyfikacją [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Każdy token dostępu odpowiada na dwa pytania: kto go wydał i dla kogo jest. W
tym laboratorium uruchomisz obok siebie trzy sposoby uzyskiwania tokenu dla serwera MCP,
na lokalnych elementach testowych. Następnie odczytasz wystawcę każdego tokenu (`iss`), podmiot
(`sub`)i odbiorcę (`aud`), a także zobaczysz, jak serwery odrzucają tokeny, które
błędnie odpowiadają na którekolwiek z tych pytań.

Wyobraź sobie biurowiec. Identyfikator **gościa** oznacza delegowanie uprawnień użytkownika: recepcja
wydaje go jednemu gościowi, na jedno piętro, po tym, jak gość się zaloguje. Identyfikator **pojazdu
dostawczego** oznacza poświadczenia klienta: wpuszcza pojazd, ale za jego kierownicą nie siedzi
żadna osoba, więc nie może otworzyć niczyjego biura. Identyfikator **pracownika** wydany przez centralę
to autoryzacja zarządzana przez przedsiębiorstwo (EMA): centrala ręczy za
pracownika, a lokalna recepcja wymienia to pismo na identyfikator piętra. Nikt
nie używa pisma z centrali, by bezpośrednio otworzyć drzwi.

Laboratorium obejmuje dwa stabilne rozszerzenia autoryzacji, zmianę sposobu, w jaki klienci
odkrywają metadane, oraz kontrole zapobiegające niewłaściwemu użyciu tokenów:

- [Autoryzacja zarządzana przez przedsiębiorstwo](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, stabilne)
- [Poświadczenia klienta OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, stabilne)
- [Odkrywanie serwera autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  dla wystawców ze ścieżką (SEP-2351)
- [Tokeny odświeżania](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  których serwer autoryzacji może odmówić wydania (SEP-2207)
- Kontrole wystawcy w odpowiedzi autoryzacyjnej
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), oraz dane
  uwierzytelniające klienta przechowywane osobno dla każdego wystawcy

> [!IMPORTANT]
> Wszystkie przedstawione tu elementy to pomoce dydaktyczne. Dostawca tożsamości, serwery
> autoryzacji i serwery MCP to obiekty Pythona, które podpisują tokeny za pomocą jednorazowych
> kluczy ES256 i stałego zegara. Żądania nigdy nie opuszczają procesu. Nie kopiuj tych
> elementów do środowiska produkcyjnego. Zamiast tego użyj swojego dostawcy tożsamości i SDK MCP.

## Cele nauki

- Narysuj trzy przepływy: delegowanie uprawnień użytkownika z kodem autoryzacyjnym i PKCE,
  komunikacja między maszynami (M2M) z rozszerzeniem poświadczeń klienta oraz
  wymianę potwierdzenia tożsamości na token dostępu.
- Wskaż wystawcę, podmiot i odbiorcę każdego tokenu w każdym przepływie oraz
  wyjaśnij, dlaczego token ID, ID-JAG i token dostępu mają trzech
  różnych odbiorców.
- Porównaj tożsamość usługi z użytkownikiem delegowanym przez korporacyjnego
  dostawcę tożsamości (IdP).
- Wykryj, gdy serwer autoryzacji nie ogłasza obsługi rozszerzenia, i przejdź
  do podstawowego przepływu albo zakończ działanie w kontrolowany sposób.
- Utwórz adresy URL metadanych dla wystawcy ze ścieżką, w kolejności wymaganej przez MCP.
- Obsłuż sytuację, w której serwer autoryzacji odmawia wydania tokenu odświeżania,
  nie prosząc o szerszy dostęp.
- Rozróżnij trzy kontrole wystawcy: wystawcę w metadanych, wystawcę w odpowiedzi
  autoryzacyjnej i wystawcę tokenu dostępu.
- Przechowuj dane uwierzytelniające klienta według wystawcy serwera autoryzacji i rejestruj je
  w zalecanej kolejności.

## Wymagania wstępne

Przeczytaj sekcje OAuth w [Zabezpieczenia MCP](../../02-Security/README.md). Lekcja o
[Entra ID](../mcp-security-entra/README.md) i
[demonstracja OAuth 2.0](../mcp-oauth2-demo/README.md) przedstawiają prawdziwą dzierżawę i serwer autoryzacji Spring.
To laboratorium nie wymaga żadnego z nich.

| Język | Środowisko uruchomieniowe | Przypięty SDK | Instrukcje |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Rozwiązanie w Pythonie](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Brak; TypeScript `6.0.3` do kompilacji | [Rozwiązanie w TypeScript](solution/typescript/README.md) |
| HTTP | Dowolna przeglądarka Markdown | Brak | [Transkrypcje](#run-the-lab) |

Nie są potrzebne zasoby w chmurze, konta ani dostęp do sieci. Wersja TypeScript
realizuje podstawowy kontrakt z użyciem tych samych lokalnych wystawców. Nie powtarza
wszystkich testów Pythona; zobacz plik README.

Przeznacz na to od 60 do 90 minut.

## Poznaj uczestników

| Uczestnik | Identyfikator | Rola |
| --- | --- | --- |
| Korporacyjny dostawca tożsamości | `https://idp.example.com` | Loguje użytkowników i wydaje tokeny ID oraz ID-JAG |
| Serwer autoryzacji MCP, dzierżawa 1 | `https://auth.example.com/tenant1` | Wydaje tokeny dostępu dla obu serwerów MCP. Jego wystawca ma ścieżkę. |
| Serwer autoryzacji MCP, dzierżawa 2 | `https://auth.example.com/tenant2` | Używany wyłącznie przy przeniesieniu serwera notatek |
| Serwer MCP A | `https://mcp.example.com/notes` | Narzędzia do notatek: `list_my_notes`, `create_note`, `index_stats` |
| Serwer MCP B | `https://mcp.example.com/reports` | Narzędzie raportów: `nightly_summary` |
| Użytkownicy | `00u-alice` (finanse), `00u-bob` (sprzedaż) | Polityka przedsiębiorstwa daje działowi finansów dostęp do odczytu i zapisu, a działowi sprzedaży tylko do odczytu |

Klientami są `notes-desktop` (aplikacja komputerowa, do której loguje się użytkownik),
`notes-agent` (agent AI, za którego ręczy korporacyjny dostawca tożsamości), oraz dwie usługi
bez użytkownika: `notes-indexer` oraz `nightly-report-bot`.

## Trzy sposoby uzyskiwania tokenu dostępu

### Delegowanie uprawnień użytkownika z kodem autoryzacyjnym i PKCE

To podstawowy przepływ MCP. Alicja korzysta z aplikacji komputerowej. Aplikacja przekierowuje jej przeglądarkę
do serwera autoryzacji MCP z wyzwaniem PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) oraz `resource`
parametrem ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) wskazującym
serwer MCP. Zwrócony token dostępu dotyczy Alicji i jest przeznaczony dla tego jednego
serwera.

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

Gdy `create_note` zwraca `403 insufficient_scope`, aplikacja uruchamia przepływ
[z podwyższeniem uprawnień](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
i prosi o sumę tego, o co prosiła wcześniej, oraz tego, co wskazuje wyzwanie
nazywa (SEP-2350). Zobacz [transkrypcję 01](transcripts/01-user-delegation.md).

### Komunikacja między maszynami z rozszerzeniem poświadczeń klienta

Nocne zadanie nie ma użytkownika. Potwierdza własną tożsamość za pomocą podpisanego
potwierdzenia klienta ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) i używa
grantu `client_credentials` . Nie ma przeglądarki ani ekranu zgody.

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

Zobacz [transkrypcję 02](transcripts/02-client-credentials.md). Pokazuje ona również
`notes-indexer`, drugą usługę uwierzytelniającą się za pomocą sekretu klienta.

### Autoryzacja zarządzana przez przedsiębiorstwo

Alicja zalogowała się już do agenta AI za pośrednictwem dostawcy tożsamości swojej firmy, więc agent
ma jej token ID. Agent prosi dostawcę tożsamości o wymianę tego tokenu ID na
grantu JWT z asercją tożsamości (ID-JAG) przy użyciu wymiany tokenów
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Następnie przedstawia
ID-JAG serwerowi autoryzacji MCP za pomocą grantu JWT bearer. Alicja nie widzi
ekranu zgody, a polityka dostawcy tożsamości określa, co agent może zrobić.

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

Zobacz [transkrypcję 03](transcripts/03-enterprise-managed-authorization.md). Jego
ostatnie żądanie wysyła ID-JAG bezpośrednio do serwera MCP, który je odrzuca.

## Odczytaj wystawcę i odbiorcę każdego tokenu

### Wystawcy i odbiorcy w wymianie ID-JAG

Trzy tokeny, dwóch wystawców, trzech odbiorców. Każdy token jest ważny tylko na
następnym etapie. Etykiety to rzeczywiste wartości oświadczeń z elementu testowego, a test
porównuje je z tokenami przesyłanymi w żądaniach.

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- Token **ID**'ma jako odbiorcę klienta SSO (`notes-agent-sso`). Potwierdza, że
  Alicja zalogowała się do agenta. Nigdzie indziej się nie przyda.
- Token **ID-JAG**'ma jako odbiorcę wystawcę serwera autoryzacji MCP. Specyfikacja EMA
  mówi, że wymiana tokenu `audience` "**MUSI** być identyfikatorem wystawcy
  serwera autoryzacji zasobu”, a `resource`, jeśli ustawione,
  "**MUSI** być identyfikatorem zasobu serwera MCP”
  ([sekcja 4 specyfikacji EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Token **dostępu**'ma jako odbiorcę serwer MCP. Serwer autoryzacji
  "**MUSI**" ograniczyć go „do serwera MCP wskazanego przez oświadczenie `resource` aud
  w ID-JAG” (sekcja 5.1 specyfikacji EMA).

Serwer MCP akceptuje wyłącznie `at+jwt` tokeny
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) pochodzące z jego własnego
serwera autoryzacji, w których sam jest odbiorcą. Dlatego nigdy nie akceptuje
ID-JAG, mimo że Alicja jest podmiotem obu tokenów.

### Wystawcy i odbiorcy w kontrakcie poświadczeń klienta

W modelu M2M klient wystawia własne potwierdzenie i nie ma w nim żadnego użytkownika.

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

Rozszerzenie poświadczeń klienta określa, że oświadczenia `iss` i `sub` to
identyfikator klienta, a `aud` to identyfikator wystawcy serwera autoryzacji „jako
jedyna wartość”, a nie adres URL punktu końcowego tokenu
([Poświadczenia klienta OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Element testowy odrzuca potwierdzenie skierowane do punktu końcowego tokenu, a także
odrzuca ponownie użyte potwierdzenie.

### Każdy token w laboratorium

| Token | Wystawca (`iss`) | Podmiot (`sub`) | Odbiorca (`aud`) | Działa w imieniu | Sprawdza |
| --- | --- | --- | --- | --- | --- |
| Token dostępu przy delegowaniu uprawnień użytkownika | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alicja, za pośrednictwem `notes-desktop` | serwera MCP A |
| Potwierdzenie klienta | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Nikt. Potwierdza tożsamość klienta. | Serwer autoryzacji MCP |
| Token dostępu z poświadczeniami klienta | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Sama usługa | Serwer MCP B |
| Token ID | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alicja, logująca się do agenta | Agent |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alicja, za pośrednictwem `notes-agent` | serwera autoryzacji MCP |
| Token dostępu EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alicja, za pośrednictwem `notes-agent` | serwera MCP A |

Token przeznaczony dla serwera B zostaje odrzucony przez serwer A; tak samo dzieje się z tokenem zawierającym obu
serwerów wśród odbiorców, tokenem z dzierżawy 2, tokenem wskazującym głównego wystawcę
`https://auth.example.com`, a także tokenem, którego ważność wygasła. Każdy z nich otrzymuje
`401 invalid_token`.

## Tożsamość usługi a delegowanie uprawnień użytkownika

Oba rozszerzenia pomijają przeglądarkę, więc łatwo je pomylić. Różnica polega na tym,
kogo dotyczy token. Tutaj `notes-indexer` używa poświadczeń klienta, a
`notes-agent` używa EMA wobec tego samego serwera notatek.

| Pytanie | Poświadczenia klienta (tożsamość usługi) | Autoryzacja zarządzana przez przedsiębiorstwo (delegowanie uprawnień użytkownika) |
| --- | --- | --- |
| Rozszerzenie | `io.modelcontextprotocol/oauth-client-credentials` (Stabilne) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stabilne) |
| Kto rozpoczyna | Zaplanowane zadanie, bez obecności użytkownika | Alicja, za pośrednictwem agenta AI, do którego się zalogowała |
| Kto ręczy za wywołującego | Sam klient, za pomocą sekretu lub podpisanego potwierdzenia | Korporacyjny dostawca tożsamości za pomocą ID-JAG dotyczącego Alicji |
| Grant w serwerze autoryzacji MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Przekierowanie przeglądarki | Brak | Brak. Agent nie odwiedza punktu końcowego autoryzacji serwera autoryzacji MCP. |
| Token dostępu `sub` | `notes-indexer`, klient | `00u-alice`, użytkownik |
| Token dostępu `client_id` | `notes-indexer` | `notes-agent` |
| Token dostępu `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Kto ogranicza zakresy | Uprawnienia przyznane temu klientowi przez serwer autoryzacji (`notes:read`) | Polityka IdP dotycząca grupy użytkownika, a następnie serwer autoryzacji |
| `list_my_notes` (działa w imieniu użytkownika) | 403 `user_delegation_required` | 200, działając w imieniu `00u-alice` |
| `index_stats` (narzędzie usługi) | 200, bez użytkownika: usługa działa jako ona sama | 200, działając w imieniu `00u-alice` |
| Token odświeżania | Brak. Zażądaj nowego tokenu, używając tych samych danych uwierzytelniających. | Brak. Pobierz nowy ID-JAG od dostawcy tożsamości. |

Token poświadczeń klienta ma `sub` równe `client_id`. Serwer notesów
traktuje to jako „brak użytkownika” i odmawia dostępu do narzędzi działających w czyimś imieniu. To
polityka serwera w tym laboratorium, a nie reguła rozszerzenia. To serwer decyduje, do których
narzędzi może uzyskać dostęp usługa. Nigdy nie pozwalaj, by identyfikator klienta przypadkowo zgodny z identyfikatorem użytkownika
działał jako ten użytkownik; serwer autoryzacji w tym laboratorium odmawia
rejestracji takiego klienta.

Zasady działają tak samo przez EMA. Bob pracuje w dziale sprzedaży, więc dostawca tożsamości przyznaje mu
`notes:read` tylko. Gdy `create_note` żąda `notes:write`, agent podejmuje próbę uzyskania wyższych uprawnień,
dostawca tożsamości nadal zezwala wyłącznie na odczyt, a agent kończy działanie z błędem
`403 insufficient_scope` zamiast ponawiać próbę.

## Negocjuj rozszerzenie i przechodź na tryb awaryjny, gdy go brakuje

Rozszerzenia są opcjonalne: „Rozszerzenia są opcjonalne i nigdy nie są domyślnie aktywne”
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Każda ze stron określa obsługiwane funkcje:

- Klient umieszcza rozszerzenie w każdym żądaniu w
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`.
  transkrypcje pokazują je w każdym `tools/call`.
- W przypadku EMA klient sprawdza metadane serwera autoryzacji MCP pod kątem
  `urn:ietf:params:oauth:grant-profile:id-jag` w
  `authorization_grant_profiles_supported` (sekcji 6 EMA), a metadane dostawcy tożsamości pod kątem
  metadanych `urn:ietf:params:oauth:token-type:id-jag` w
  `identity_chaining_requested_token_types_supported`.
- W przypadku poświadczeń klienta serwer autoryzacji wymienia `client_credentials`
  w `grant_types_supported`. Serwer MCP może również ogłosić rozszerzenie w
  swoich `server/discover` możliwościach; rozszerzenie określa to jako opcjonalne, ale
  zalecane.

Gdy jedna ze stron nie obsługuje rozszerzenia, „strona, która je obsługuje, musi
albo przejść na podstawowe zachowanie protokołu, albo odrzucić żądanie z
odpowiednim błędem, jeśli rozszerzenie jest wymagane”
([Łagodne przejście do trybu awaryjnego](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Laboratorium sprawdza oba przypadki:

| Sytuacja | Działanie klienta | Przyznany dostęp |
| --- | --- | --- |
| Serwer autoryzacji nie ogłasza profilu ID-JAG, a agent ma mechanizm awaryjny | Używa podstawowego przepływu kodu autoryzacyjnego. Nigdy nie wywołuje dostawcy tożsamości. | To samo `notes:read` o co poprosiłby |
| To samo, ale agent wymaga EMA | Zgłasza `ExtensionUnavailable` przed wysłaniem jakiegokolwiek żądania tokenu | Nic |
| Serwer autoryzacji nie obsługuje `client_credentials` | Zgłasza `ExtensionUnavailable`. Nie są wysyłane żadne dane uwierzytelniające. | Nic |
| Serwer MCP nie ogłasza rozszerzenia poświadczeń klienta | Nadal działa: o tym decydują metadane serwera autoryzacji | `reports:read` tylko |

Przejście awaryjne nigdy nie oznacza proszenia o więcej. Klient awaryjny żąda
zakresów wskazanych przez serwer MCP, a nie dowolnych zakresów, na które mogłoby zezwolić rozszerzenie. Zobacz
[transkrypcję 04](transcripts/04-extension-not-advertised.md).

## Odnajdź metadane wystawcy ze ścieżką

Wystawca dzierżawcy 1 ma ścieżkę: `https://auth.example.com/tenant1`. Istnieją dwa
sposoby umieszczenia `/.well-known/` nazwy w takim adresie URL:

- **Wstawianie ścieżki** umieszcza nazwę dobrze znanego zasobu między hostem a ścieżką.
- **Dopisywanie ścieżki** dodaje nazwę dobrze znanego zasobu po ścieżce.

W przypadku adresów URL wystawców zawierających elementy ścieżki „klienci **MUSZĄ** próbować punktów końcowych w następującej
kolejności priorytetów”
([Odnajdywanie serwera autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Metadane serwera autoryzacji OAuth 2.0 z wstawianiem ścieżki:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Odnajdywanie OpenID Connect z wstawianiem ścieżki:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Odnajdywanie OpenID Connect z dopisywaniem ścieżki:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

W przypadku wystawcy bez ścieżki, takiego jak dostawca tożsamości, klient próbuje
`/.well-known/oauth-authorization-server` a następnie
`/.well-known/openid-configuration` w katalogu głównym.

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

Środowisko testowe może udostępniać metadane dzierżawcy 1 pod każdym z tych trzech adresów URL. Udostępnia też
w katalogu głównym hosta dokument-wabik, który wskazuje wystawcę `https://auth.example.com`
i oferuje zakres `notes:admin` . Klient kończy sprawdzanie przy pierwszym `200`, nigdy nie
żąda adresu URL katalogu głównego i odrzuca każdy dokument, którego `issuer` nie jest dokładnie równe
wartości wystawcy, której szukał. Specyfikacja mówi, że jeśli wartości wystawców się różnią,
„klient **NIE MOŻE** używać metadanych”. MCP Python SDK tworzy tę samą
listę, a test porównuje obie. Zobacz
[transkrypcję 05](transcripts/05-pathful-issuer-discovery.md), w której dwa pierwsze
adresy URL zwracają `404`.

## Nie licz na token odświeżania

Zasady dotyczące tokenów [odświeżania](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) przyznają klientom uprawnienie, a nie dają gwarancji. Klient "**MOŻE** dodać
`offline_access` do parametru `scope` „gdy serwer autoryzacji wymienia
go w `scopes_supported`, i "**NIE MOŻE** zakładać, że tokeny odświeżania zostaną
wydane; serwer autoryzacji zachowuje swobodę decyzji”. Serwery MCP "**NIE POWINNY**" wymieniać
`offline_access` w metadanych chronionego zasobu.

Dzierżawca 1 wymienia `offline_access` i przyznanie `refresh_token` , ale w tym
scenariuszu odmawia wydania tokenu. Przyznaje `notes:read` i pomija
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

Klient nie ponawia próby, żądając dodatkowych zakresów, ani nie wysyła żądania
odświeżenia, do którego nie ma tokenu. Gdy token dostępu wygaśnie, ponownie przeprowadza autoryzację
dokładnie z tymi zakresami, o które poprosił za pierwszym razem. Zobacz
[transkrypcję 06](transcripts/06-refresh-token-declined.md).

W całym laboratorium obowiązują dwie powiązane zasady:

- Odświeżenie nigdy nie rozszerza zakresu. Żądanie odświeżenia proszące o szerszy zakres niż
  pierwotne przyznanie kończy się błędem `invalid_scope`
  ([sekcji 6 RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  , token odświeżania nie może być użyty dla innego zasobu, a każdy obrócony token odświeżania
  działa tylko raz. Szerszy zakres zawsze wymaga ponownego zapytania użytkownika.
- Tokeny dostępu EMA nie są dostarczane z tokenem odświeżania. Serwer autoryzacji
  „NIE POWINIEN zwracać tokenu odświeżania” dla ID-JAG, a klient otrzymuje nowy
  ID-JAG po wygaśnięciu tokenu dostępu
  ([sekcja 4.4.3 ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Sprawdź trzech różnych wystawców

„Wystawca” pojawia się w trzech oddzielnych kontrolach, z których każda powstrzymuje inny
atak:

| Kontrola | Porównanie | Z | Reguła | W razie niezgodności |
| --- | --- | --- | --- | --- |
| Wystawca metadanych | `issuer` w dokumencie metadanych | Wystawca, na podstawie którego zbudowano adres URL | [sekcja 3 RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Nie używaj metadanych |
| Wystawca odpowiedzi autoryzacyjnej | `iss` w odpowiedzi przekierowującej z powrotem do aplikacji | Wystawca, do którego przekierowano użytkownika | [sekcja 2.4 RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Nie wymieniaj kodu ani nie wyświetlaj błędu |
| Wystawca tokenu dostępu | `iss` deklaracja w tokenie | Własny serwer autoryzacji serwera MCP | [sekcja 4 RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Druga kontrola powstrzymuje atak typu mix-up, w którym złośliwy serwer autoryzacji
nakłania aplikację do wysłania mu kodu innego serwera. Klienci MCP "**MUSZĄ**
zastosować walidację opisaną w sekcji 2.4 RFC 9207, zanim przekażą
kod autoryzacyjny do dowolnego punktu końcowego tokenu”, a porównanie wykonują zwykłym porównaniem ciągów znaków,
bez zmiany wielkości liter ani normalizacji końcowego ukośnika
([Walidacja odpowiedzi autoryzacyjnej](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` w odpowiedzi | Działanie klienta |
| --- | --- | --- |
| `true` | Obecny | Porównaj z zapamiętanym wystawcą |
| `true` | Nieobecny | Odrzuć odpowiedź |
| `false` lub nieobecny | Obecny | Porównaj z zapamiętanym wystawcą |
| `false` lub nieobecny | Nieobecny | Kontynuuj |

Testy laboratorium sprawdzają każdy wiersz tej tabeli względem
`validate_authorization_response_iss`MCP Python SDK i upewniają się, że niezgodność zatrzymuje
klienta, zanim zostanie wysłane jakiekolwiek żądanie tokenu. Przykład TypeScript w
[zabezpieczeniach MCP](../../02-Security/samples/cimd-dcr-auth/README.md) zawiera takie same
kontrole w
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
„niezgodność wystawcy musi zatrzymać działanie przed wymianą tokenu”.

> [!WARNING]
> Podmiot tokenu nie wskazuje, kto go wystawił. Zarówno ID-JAG, jak i token dostępu
> dotyczą `00u-alice`. Zawsze sprawdzaj `iss`, `aud`, a także `typ`
> i ufaj wyłącznie skonfigurowanym wystawcom.

## Rejestruj raz dla każdego serwera autoryzacji

Klienci obsługujący wszystkie opcje "**POWINNI**" rejestrować się w następującej kolejności
([Rejestracja klienta](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Wstępnie zarejestrowane informacje o kliencie dla danego serwera autoryzacji.
2. Dokument metadanych identyfikatora klienta (CIMD), jeśli serwer autoryzacji skonfigurował
   `client_id_metadata_document_supported`.
3. Dynamiczną rejestrację klienta (DCR), która jest przestarzała i zachowana dla
   zgodności wstecznej.
4. Zapytaj użytkownika.

Dane uwierzytelniające należą do serwera autoryzacji, który je wydał. Klienci
"**MUSZĄ** powiązać te dane uwierzytelniające z konkretnym serwerem autoryzacji,
który je wydał, używając jako klucza jego `issuer` identyfikatora, oraz
"**NIE MOGĄ** ponownie używać danych uwierzytelniających klienta pochodzących z innego serwera autoryzacji”
(ta sama strona, powiązanie z serwerem autoryzacji).

W [transkrypcji 07](transcripts/07-client-registration.md), serwer notesów
przechodzi z dzierżawcy 1 do dzierżawcy 2. Trzej klienci desktopowi mają `notes-desktop`,
dane wydane przez dzierżawcę 1, więc żaden nie wysyła ich do dzierżawcy 2:

- Klient CIMD używa swojego identyfikatora klienta HTTPS, który działa na dowolnym serwerze autoryzacji
  obsługującym CIMD. Nigdy nie wywołuje punktu końcowego rejestracji.
- Klient DCR pomijający `application_type` zostaje odrzucony, ponieważ OIDC
  traktuje go jako `web` a aplikacja `web` nie może używać identyfikatora URI przekierowania z adresem loopback. Klienci DCR
  klienci "**MUSZĄ** wskazać odpowiedni `application_type`".
- Klient DCR wysyłający `application_type: "native"` zostaje pomyślnie zarejestrowany i zapisuje
  nowy identyfikator klienta pod wystawcą dzierżawcy 2.

DCR nie może też utworzyć tożsamości usługi. Serwer autoryzacji w tym
laboratorium rejestruje wyłącznie klientów publicznych z przyznaniami `authorization_code` i
`refresh_token` , a dokument CIMD nie może nadać sobie
`client_credentials`.

## Wysyłaj metadane żądania, które serwer może sprawdzić

Każde żądanie MCP w transkrypcjach zawiera `Mcp-Method` oraz `Mcp-Name`
nagłówki wraz z treścią JSON-RPC
([Strumieniowe HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Serwer MCP środowiska testowego sprawdza token, a następnie odrzuca żądanie, którego nagłówki
nie zgadzają się z treścią, zwracając HTTP `400` i błąd JSON-RPC `-32020`, zanim
uruchomi jakiekolwiek narzędzie. Klient
wysyła również wersję protokołu i informacje o kliencie w `_meta` przy każdym
żądaniu, ponieważ żadna sesja ich nie zapamiętuje.

## Uruchom laboratorium

Skorzystaj z [rozwiązania w Pythonie](solution/python/README.md) aby przeprowadzić konfigurację, a następnie uruchom
demonstrację z `solution/python`:

```powershell
python -W error demo.py
```

Demonstracja uruchamia osiem scenariuszy i wyświetla jeden raport JSON. Zatwierdzone transkrypcje HTTP
pokazują te same żądania przesyłane przez sieć:

| Transkrypcja | Na co zwrócić uwagę |
| --- | --- |
| [01 Delegowanie użytkownika](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` w przekierowaniu, podwyższenie uprawnień do `notes:read notes:write` |
| [02 Poświadczenia klienta](transcripts/02-client-credentials.md) | Asercja klienta, `sub` równa się `client_id`, `403 user_delegation_required` |
| [03 Autoryzacja zarządzana przez przedsiębiorstwo](transcripts/03-enterprise-managed-authorization.md) | Wymiana tokenu `audience`, przyznanie JWT bearer, ID-JAG odrzucony przez serwer MCP |
| [04 Nie ogłoszono rozszerzenia](transcripts/04-extension-not-advertised.md) | Brak żądania do dostawcy tożsamości, powrót do przepływu kodu autoryzacyjnego |
| [05 Odnajdywanie wystawcy ze ścieżką](transcripts/05-pathful-issuer-discovery.md) | Dwie `404` odpowiedzi, a następnie metadane pod trzecim adresem URL |
| [06 Odrzucenie tokenu odświeżającego](transcripts/06-refresh-token-declined.md) | `offline_access` zażądano, `notes:read` przyznano, ponowna autoryzacja |
| [07 Rejestracja klienta](transcripts/07-client-registration.md) | CIMD, odrzucone żądanie DCR, a następnie `application_type` `native` |

### Oczekiwany wynik

Raport jest tu skrócony: pominięto niektóre klucze, a każda pokazana wartość
dokładnie odpowiada demonstracji. Test porównuje ten blok z `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## Weryfikacja działania

Z katalogu `solution/python`, uruchom:

```powershell
python -W error -m pytest -q
```

Oczekuj 33 zaliczonych testów. Każdy test kończy się audytem, który odczytuje dziennik
żądań, weryfikuje każdy wydany lub zaakceptowany token i sprawdza go pod kątem
limitów odczytanych z konfiguracji: zakresów zdefiniowanych przez każdy serwer MCP, limitów
każdej usługi i polityki IdP każdej grupy. Odświeżenie jest również sprawdzane
względem uprawnienia, z którego wynika. Żaden test nie może więc przejść, gdyby jakiś przepływ po cichu
rozszerzał dostęp, a metatest dowodzi, że audyt wykrywa każdy rodzaj rozszerzenia.

| Kryterium | Test |
| --- | --- |
| Wystawcy i odbiorcy na diagramie wymiany ID-JAG odpowiadają rzeczywistym tokenom | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Wystawcy i odbiorcy na diagramie kontraktu client credentials odpowiadają rzeczywistym tokenom | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Tabela tożsamości usługi i delegowania użytkownika odpowiada zestawom testowym | `test_c2_service_identity_versus_user_delegation_table` |
| Tylko lokalne metadane, gniazda wyłączone | `test_c3_all_metadata_comes_from_local_fixtures` |
| Wystawca ze ścieżką: wstawianie, a następnie dołączanie, zgodnie z kolejnością SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Serwer autoryzacji odrzuca token odświeżający, a klient ponownie autoryzuje się z tymi samymi zakresami | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Delegowanie użytkownika z PKCE i `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Trzy różne grupy odbiorców, a serwer MCP nigdy nie akceptuje ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Token z niewłaściwym odbiorcą zostaje odrzucony | `test_wrong_audience_token_rejected` |
| Powrót do trybu awaryjnego, gdy EMA nie jest reklamowane | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Client credentials nie są obsługiwane | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` niezgodność zostaje odrzucona przed żądaniem tokenu | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Trzy odrębne kontrole wystawcy | `test_three_issuer_checks_are_distinct` |
| Odświeżenie nigdy nie rozszerza zakresu | `test_refresh_never_broadens_scope` |
| EMA odnawia token za pomocą nowego ID-JAG, a nie tokenu odświeżającego | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Serwer autoryzacji odrzuca nieprawidłowe ID-JAG: nieprawidłowy `aud`, `resource`, `client_id`, `typ`, lub klucz podpisujący, wygasły token, brak podmiotu albo zakres wykraczający poza ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP stosuje politykę grup i reguły odbiorców podczas wymiany tokenu | `test_idp_enforces_policy_on_token_exchange` |
| Client credentials pozostają w ramach limitu każdej usługi | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Oba punkty końcowe tokenów odrzucają wiele metod uwierzytelniania klienta z HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` i `Mcp-Name` muszą być zgodne z treścią żądania | `test_mcp_request_headers_must_match_body` |
| Dane logowania przypisane do wystawcy | `test_credentials_keyed_by_issuer_after_server_moves` |
| Kolejność rejestracji, CIMD i DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Dostawcy MCP Python SDK działają z zestawami testowymi | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Audyt wykrywa rozszerzenie | `test_audit_detects_each_kind_of_broadening` |
| Transkrypcje i ten plik README odpowiadają zestawom testowym | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Port [TypeScript](solution/typescript/README.md) uruchamia testy z
tym samym audytem. Z katalogu `solution/typescript`uruchom `npm ci`, `npm run build`oraz
`npm test`. Obejmują trzy grupy odbiorców, odrzucenie tokenu z niewłaściwym odbiorcą,
tryb awaryjny i jego prawidłową obsługę błędu, niezgodność `iss` RFC 9207, odrzucony token
odświeżający, wykrywanie zasobów ze ścieżką oraz dane logowania przypisane do wystawcy.

## Wypróbuj z rzeczywistą dzierżawą

Aby powtórzyć ćwiczenie z rzeczywistym dostawcą tożsamości, najpierw sprawdź jego opublikowane
metadane. Poszukaj `authorization_grant_profiles_supported` na serwerze autoryzacji MCP oraz
na IdP. Jeśli któregoś brakuje, dostawca nie obsługuje EMA, a klient `identity_chaining_requested_token_types_supported`
powinien przejść w tryb awaryjny, jak w transkrypcji 04. Następnie porównaj zdekodowane tokeny
z tabelą w
Każdy token w ćwiczeniu [To ćwiczenie nie było uruchamiane z Microsoft Entra ID, Okta ani żadnym innym](#every-token-in-the-lab).

> [!NOTE]
> hostowanym IdP. Nie zweryfikowano, czy dany dostawca wydaje ID-JAG i z jakimi deklaracjami.
> NIEZWERYFIKOWANE
> **tutaj. Lekcja** Entra ID [pokazuje działającą konfigurację delegowania użytkownika z rzeczywistą dzierżawą.](../mcp-security-entra/README.md)
> Czego to ćwiczenie nie weryfikuje

## Poniższe elementy wykraczają poza zakres testów i każdy z nich oznaczono jako

NIEZWERYFIKOWANE **Działanie rzeczywistych dostawców tożsamości, w tym Microsoft Entra ID i Okta.**:

- Rzeczywista komunikacja sieciowa i TLS. Wszystkie żądania są wywołaniami funkcji w tym samym procesie.
- Elementy ćwiczenia w Pythonie, których nie powtórzono w porcie TypeScript, takie jak
- testy dostawców SDK oraz rejestracja CIMD i DCR. Wymienia je plik README.
  Lintowanie Markdown i renderowanie Mermaid w tym pliku README.
- Pełna zgodność serwera MCP. Serwer testowy odpowiada
- tylko. `tools/call` Jego obiekt capabilities jest taki, jaki zwracałby wynik
  , `server/discover` ale serwer nie udostępnia metody
  . `server/discover` Asercje SAML ani tokeny odświeżające IdP jako podmiot wymiany tokenu.
- Zarządzanie kluczami w środowisku produkcyjnym. Zestawy testowe generują tymczasowe klucze podczas uruchamiania.
- Związek z innymi lekcjami

## Bezpieczeństwo MCP

- [wprowadza OAuth dla MCP i zawiera przykładową implementację CIMD i DCR w TypeScript.](../../02-Security/README.md) Entra ID
  wydaje ogólne tokeny dostępu Entra do delegowania użytkownika. Nie pokazuje wymiany ID-JAG.
- [Demonstracja OAuth 2.0](../mcp-security-entra/README.md) uruchamia serwer autoryzacji Spring
  z
- [. Powstała przed kontraktem rozszerzenia client credentials, który obejmuje m.in. odbiorcę asercji klienta.](../mcp-oauth2-demo/README.md) Pochodzenie źródeł
  Zweryfikowano 2026-12-03 na podstawie opublikowanych niżej stron. Oba rozszerzenia `client_credentials`autoryzacji są wymienione jako
  stabilne

## w

przeglądzie rozszerzeń
Źródła normatywne **Temat** Źródło
[Status](https://modelcontextprotocol.io/extensions/overview).

### EMA: wymiana tokenu

| i | MUST | , odbiorca tokenu dostępu |
| --- | --- | --- |
| MUST `audience` , wykrywanie przez `resource` (Przegląd EMA)Specyfikacja EMA 2026-07-28 (sekcje 4, 5.1, 6)SEP-990, stabilny `authorization_grant_profiles_supported` | [Format ID-JAG,](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [, brak tokenu odświeżającego](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) SHOULD NOT | , metadane IdP |
| draft-ietf-oauth-identity-assertion-authz-grant-04 `typ` `oauth-id-jag+jwt`sekcje 4.4.1, 4.4.3, 7 (projekt Internet-Draft IETF)Client credentials: asercja | [, i](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) tylko wystawca | , możliwości klienta w |
| , opcjonalne ogłoszenie serwera `iss`, `sub`OAuth Client Credentials `aud` (Specyfikacja 2026-07-28)SEP-1046, stabilny `_meta`Rozszerzenia są opcjonalne; w razie braku obsługi przejdź w tryb awaryjny lub odrzuć | [Przegląd rozszerzeń](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [Aktualny](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | Kolejność wykrywania wystawcy ze ścieżką |
| MUST | [, dokładny wystawca metadanych](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | MUST |
| Wykrywanie serwera autoryzacji (SEP-2351, 2026-07-28)MAY (, brak zakładanego tokenu odświeżającego) | [MUST NOT](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | , nie w metadanych zasobu |
| `offline_access` (SHOULD NOT)Tokeny odświeżające (SEP-2207, 2026-07-28)Żądanie podwyższenia uprawnień obejmuje sumę zakresów (Przepływ autoryzacji podwyższający uprawnienia) | [SEP-2350, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | Walidacja |
| odpowiedzi autoryzacji | [MUST](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | , bez normalizacji |
| MUST NOT `iss` Walidacja odpowiedzi autoryzacji (RFC 9207)Kolejność rejestracji (SHOULD) | [MUST](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [, dane logowania przypisane do wystawcy](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| MUST (Rejestracja klienta), `application_type` (2026-07-28; DCR przestarzałe)Odświeżenie nie może rozszerzać zakresu (RFC 6749, sekcja 6) | [RFC](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | Adresy URL metadanych i zgodność wystawcy |
| RFC 8414 | [sekcje 3.1 i 3.3](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Token dostępu | [i](https://datatracker.ietf.org/doc/html/rfc8414) i | kontrole |
| RFC 9068 `typ` `at+jwt` sekcja 4 `iss` RFC `aud` Wymiana tokenów, grant JWT bearer i asercje klienta, PKCE, wskaźniki zasobów, metadane chronionych zasobów | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc9068) RFC 7523 | RFC 7636 |
| RFC 8707 | [RFC 9728](https://datatracker.ietf.org/doc/html/rfc8693), [RFC](https://datatracker.ietf.org/doc/html/rfc7523), [Praktyki ćwiczenia, a nie specyfikacja](https://datatracker.ietf.org/doc/html/rfc7636), [Błąd](https://datatracker.ietf.org/doc/html/rfc8707), [i reguła zabraniająca tokenom usług wywoływania narzędzi użytkownika to polityka serwera przyjęta w tym ćwiczeniu.](https://datatracker.ietf.org/doc/html/rfc9728) | Polityka grup IdP, limity zakresów dla poszczególnych usług oraz |

### decyzja serwera autoryzacji o pominięciu

- są ustawieniami zestawów testowych. `user_delegation_required` Ponowna autoryzacja z tymi samymi zakresami po odrzuceniu tokenu odświeżającego to bezpieczna
  praktyka wynikająca z powyższego wymogu MUST NOT. Specyfikacja nie
- określa, co klient powinien zrobić dalej.
  Odrzucanie identyfikatora klienta zgodnego z podmiotem użytkownika, odrzucanie ponownie użytych `offline_access` asercji i ograniczenie czasu ważności asercji do 300 sekund to wybory
- zwiększające bezpieczeństwo.
  zastępuje sesję przeglądarki. Rzeczywiste serwery autoryzacji
  używają plików cookie i strony logowania.
- Wróć do
  Tematy zaawansowane
  placeholder
- `X-Fixture-User` placeholder
  placeholder

placeholder [placeholder](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->