# Porównanie Skills, Server Cards i Events

> Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards i Events to oficjalne rozszerzenia MCP. Wszystkie trzy są
w **wersji Beta**: "„Zachęcamy do używania w praktyce. Zmiany niezgodne są dokumentowane”. Każde
łatwo pomylić z czymś, czym nie jest, a żadne z nich nie daje upoważnienia
do zrobienia czegokolwiek. Ta strona wyjaśnia, co każde z nich standaryzuje, jak działa jego przepływ
oraz czego nie potwierdza.

Pomyśl o hotelu. Skill to wydrukowana procedura, którą przekazuje ci recepcja,
ostemplowana nazwą recepcji, która ci ją wręczyła. Server Card to szyld przed
wejściem. Event to telefon z recepcji do twojego pokoju, gdy przyjdzie paczka. Najpierw
czytasz procedurę, zanim jej użyjesz, sprawdzasz szyld względem osoby przy
recepcji, a potem i tak sam decydujesz, czy zejść po paczkę.

Rozszerzenia są domyślnie wyłączone. Serwer reklamuje rozszerzenie w
`server/discover`, a klient korzysta z niego dopiero po wyrażeniu zgody i zobaczeniu tej
Pakiet Python SDK przypięty w tym laboratorium, `mcp==2.3.0`, nie ma wbudowanej
obsługi żadnego z tych trzech rozszerzeń: przeszukanie jego kodu źródłowego nie znajduje `skills/list`,
`skills/get`, `events/list`, `events/poll`ani `server-card`. Dlatego
jedyną częścią tej strony, którą można uruchomić, jest opcjonalny wariant Server Card, zaimplementowany
w laboratorium ręcznie.

## W skrócie

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Rozszerzenie** | `io.modelcontextprotocol/skills` | MCP Server Card, typ MIME `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Etap** | Beta, nie określono jeszcze docelowego etapu | Beta, nie określono jeszcze docelowego etapu | Beta, nie określono jeszcze docelowego etapu |
| **Oznaczenie Beta na stronie przeglądu rozszerzeń od** | 2026-10-29 (specyfikacja została również przeniesiona do `specification/beta/` tego dnia) | 2026-10-29 | 2026-11-20 (specyfikacja została dodana jako Beta 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), końcowy. Otwarto 2026-04-23, scalono 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), końcowy. Otwarto 2026-01-21, scalono 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), końcowy. Otwarto 2026-10-05, scalono 2026-11-19. |
| **Co standaryzuje** | Udostępnianie Agent Skills przez MCP: `skills/list`, `skills/get`, opcjonalne `resources/directory/read`, oraz wpis umiejętności z nagłówkiem frontmatter i manifestem skrótów plików. Pliki są odczytywane za pomocą `resources/read`. | Dokument JSON opisujący tożsamość i szczegóły połączenia z jednym serwerem przed nawiązaniem połączenia; można go znaleźć za pośrednictwem AI Catalog pod adresem `/.well-known/ai-catalog.json` | Subskrybowanie zdarzeń z systemu nadrzędnego z argumentami: `events/list`, a następnie odpytywanie (`events/poll`), dostarczanie (`events/stream`)lub webhook (`events/subscribe`) z możliwością wznowienia na podstawie kursora |
| **Kto to udostępnia** | Połączony serwer MCP, przez połączenie MCP | Operator serwera, w źródle HTTP. Katalog może wskazywać karty w innych domenach. | Połączony serwer MCP, który łączy się z systemem nadrzędnym, takim jak poczta lub system obsługi incydentów |
| **Kiedy to odczytujesz** | Po tym, jak `server/discover` reklamuje rozszerzenie, gdy host tworzy listę umiejętności albo model lub użytkownik wybiera umiejętność | Przed połączeniem ze zdalnym serwerem HTTP, na przykład podczas konfigurowania połączenia | Po tym, jak `server/discover` reklamuje rozszerzenie, gdy subskrybujesz i za każdym razem, gdy nadejdzie zdarzenie |
| **Czego to nie potwierdza** | Że umiejętność jest bezpieczna lub została napisana przez osobę, za którą ją uważasz. Skróty potwierdzają zgodność pliku z wpisem, a nie wiarygodność któregokolwiek z nich. Nazwa umiejętności nie potwierdza autorstwa ani poparcia. | Niczego, co ma moc wiążącą. Klienci NIE MOGĄ traktować zawartości karty jako wiążącej przy podejmowaniu decyzji dotyczących bezpieczeństwa lub kontroli dostępu. Obsługa rozszerzeń może być różna dla poszczególnych użytkowników. Karta nie zawiera listy narzędzi. | Że ładunek jest prawdziwy lub bezpieczny. Ładunki są niezaufane, podobnie jak wyniki narzędzi. Otrzymanie zdarzenia nigdy nie upoważnia agenta do działania. |
| **Czym to nie jest** | Umiejętności dostawcy, takie jak [umiejętności w agentach Microsoft Foundry (w wersji zapoznawczej)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), które tworzysz i wersjonujesz w ramach tego produktu. Umiejętności z lokalnego systemu plików, których hosty NIE MOGĄ pozwolić naśladować umiejętnościom udostępnianym przez MCP. Narzędzie, które działa na serwerze, zamiast instruować model. | Rejestr `server.json`, do którego wydawca zgłasza wpis w MCP Registry w uwierzytelnionej przestrzeni nazw. `server/discover`, która jest bieżąca i dotyczy pojedynczego połączenia. Katalog narzędzi, z których może korzystać dany użytkownik. | `notifications/tools/list_changed` i pozostałe elementy z `list_changed` rodziny, które jedynie informują o zmianie listy i nie zawierają argumentów, ładunku ani kursora. `notifications/resources/updated`. Zadania, które śledzą operację rozpoczętą samodzielnie przez klienta. |
| **Obsługa w `mcp==2.3.0`** | Brak | Brak. To laboratorium pobiera i weryfikuje karty za pomocą własnego kodu. | Brak |
| **W tym laboratorium** | Porównano, nie uruchomiono | Opcjonalny wariant [Beta](README.md#elective-check-a-server-card-against-serverdiscover) | Porównano, nie uruchomiono |

Porównanie wpisu w rejestrze, Server Card, `server/discover`, a także `tools/list`
obok siebie: zobacz
[Cztery sposoby poznania serwera](README.md#four-ways-to-learn-about-a-server).

## Odkrywanie Skills powiązane z originem

Tożsamość umiejętności stanowi para: etykieta serwera przypisana przez hosta, który ją udostępnił,
oraz URI umiejętności. Dwa serwery mogą udostępniać
`skill://refunds/SKILL.md`, a będą to dwie niezwiązane ze sobą umiejętności.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. Serwer deklaruje `resources` oraz `io.modelcontextprotocol/skills` w
   `server/discover`. Klienci wywołują `skills/list` oraz `skills/get` dopiero po tym, jak
   zobaczą tę deklarację.
2. `skills/list` zwraca nagłówek frontmatter każdej umiejętności oraz kompletny manifest
   jej plików wraz z rozmiarami i skrótami SHA-256. Gdy host ma tylko URI,
   `skills/get` zwraca ten jeden wpis. Nieznane URI zwraca `-32602`.
3. Gdy host odczytuje plik z listy, MUSI zweryfikować jego rozmiar i skrót, a
   NIE MOŻE używać zawartości, która nie jest zgodna. MUSI także porównać
   `SKILL.md` frontmatter z wpisem.
4. Hosty MUSZĄ oznaczać treść umiejętności serwerem źródłowym w chwili, gdy
   trafia ona do kontekstu modelu, oraz MUSZĄ identyfikować serwery za pomocą etykiety przypisanej przez hosta,
   a nie przez `serverInfo.name`.
5. Jeśli host zapisuje zgodę, MUSI powiązać ją z każdym elementem `uri` i
   `digest` wpisu. Inny zestaw oznacza cofnięcie zgody, a
   host MUSI ponownie zapytać przed wczytaniem lub wykonaniem.

Odkrycie nie oznacza upoważnienia. Hosty MUSZĄ traktować treść umiejętności jako niezaufane dane wejściowe
i NIE MOGĄ nadawać jej wyższego poziomu zaufania niż innym elementom kontekstu. Wykonywanie kodu
po stronie hosta oraz pole `allowed-tools` wymagają jawnej zgody dla każdej umiejętności. Specyfikacja
pozwala hostom uzależnić samo wczytanie od zgody; w tym laboratorium należy
tak postępować i ponownie pytać za każdym razem, gdy zmieni się manifest.

Opcjonalny wariant [Skills](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
sprawdza każdy ponumerowany krok względem zarejestrowanych migawek w
`SkillsElectiveTests` w
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
W tym laboratorium nie ma działającego `skills/list` serwera.

## Pobieranie publicznych Server Cards

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. Klienci korzystający z odkrywania na poziomie domeny POWINNI próbować
   `/.well-known/ai-catalog.json`.
2. Wpis Server Card zawiera `identifier`, `type` z
   `application/mcp-server-card+json`oraz dokładnie jedno z pól `url` lub `data`.
3. Klient POWINIEN wysłać `Accept: application/mcp-server-card+json` gdy
   otrzyma kartę. Serwer MOŻE hostować swoją kartę pod adresem
   `<streamable-http-url>/server-card`.
4. W środowisku produkcyjnym hostowane karty MUSZĄ korzystać z HTTPS. HTTP służy wyłącznie do lokalnego programowania,
   dlatego ten wariant pozostaje ograniczony do `127.0.0.1`.
5. Klienci POWINNI weryfikować deklaracje karty względem aktywnego połączenia i
   w razie rozbieżności preferować wartości uzyskane w czasie działania. Klienci NIE MOGĄ traktować zawartości karty
   jako wiążącej przy podejmowaniu decyzji dotyczących bezpieczeństwa lub kontroli dostępu.

Odkrycie nie oznacza upoważnienia. Karta to publiczny opis przedstawiający informacje z wyprzedzeniem. Nie
wymienia narzędzi, nie jest przypisana do użytkownika, a obsługę rozszerzeń
uzgadnia się w `server/discover`.

## Dostarczanie zdarzeń z systemu nadrzędnego

Ta sekwencja pokazuje dostarczanie przez odpytywanie. Dostarczanie push i przez webhook przekazuje ten sam
kształt wystąpienia.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. Klient NIE MOŻE wysyłać `events/*` żądań do serwera, który nie
   reklamował rozszerzenia.
2. `events/list` opisuje każdy typ zdarzenia. Klient subskrybuje, podając nazwę
   i argumenty, a `null` kursor oznacza „rozpocznij od teraz”.
3. Każde wystąpienie to `{eventId, name, timestamp, data, cursor}`. Klient
   zapisuje kursor i wznawia od niego.
4. `truncated: true` oznacza, że niektóre zdarzenia mogły zostać pominięte. Klienci POWINNI traktować
   to jako lukę i zapisać nowy kursor.
5. Z ładunkami NALEŻY obchodzić się z taką samą ostrożnością jak z wynikami narzędzi, a
   klienci POWINNI je oczyszczać lub izolować przed przekazaniem modelowi.

Odkrycie nie oznacza upoważnienia. Otrzymanie zdarzenia nie upoważnia agenta do
działania. Wywołania narzędzi w ramach dalszych czynności podlegają standardowej autoryzacji MCP, a w
hoście takim jak to laboratorium — tej samej procedurze zatwierdzania narzędzi.

> [!NOTE]
> Te trzy przepływy są w wersji Beta i są opcjonalne. Nie są potrzebne do ukończenia
> laboratorium. Sprawdź [przegląd rozszerzeń](https://modelcontextprotocol.io/extensions/overview)
> aby poznać ich aktualny etap, zanim zaczniesz z nich korzystać.

## Pochodzenie informacji źródłowych

Etapy i daty etapów:

- [Przegląd rozszerzeń](https://modelcontextprotocol.io/extensions/overview),
  to źródło informacji o etapie każdego rozszerzenia i opisu wersji Beta. Historia zmian pod adresem
  `modelcontextprotocol/modelcontextprotocol` podaje daty oznaczeń:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills i Server
  Cards) oraz `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  „Przenieś specyfikację Skills do wersji/Beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  „Dodaj specyfikację rozszerzenia Events w wersji Beta”, 2026-11-19.
- Daty pull requestów SEP pochodzą z GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  oraz [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Przepływy i reguły:

- Skills:
  [omówienie](https://modelcontextprotocol.io/extensions/skills/overview) oraz
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (uzgadnianie możliwości L35-67, URI umiejętności L196-205, integralność L476-512,
  zagadnienia bezpieczeństwa L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) oraz
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (dobrze znany URI L20-31, wpisy katalogu L33-43, przepływ klienta L102-126,
  spójność L146-179, lokalizacja hostowanych kart L181-200, bezpieczeństwo transportu
  L287-290).
- Events:
  [omówienie](https://modelcontextprotocol.io/extensions/events/overview) oraz
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (wprowadzenie L11-17, rozwiązanie zastępcze L78, kursor odpytywania L281,
  luki L689, niezaufane ładunki L823-831, autoryzacja L837-843).
- Umiejętności dostawcy:
  [Korzystanie z umiejętności w agentach Microsoft Foundry (w wersji zapoznawczej)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  NIE ZWERYFIKOWANO, czy ta funkcja może korzystać z umiejętności udostępnianych przez MCP.
- Obsługa SDK: wyszukanie w zainstalowanym `mcp==2.3.0` pakiecie nazw metod
  i identyfikatorów rozszerzeń wymienionych powyżej nie zwróciło żadnych wyników.

Wróć do [laboratorium](README.md) lub przejdź do [wkładu społeczności](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->