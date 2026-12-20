# Studium przypadku: publikowanie w sieciach społecznościowych przez agenta za pomocą zdalnego serwera MCP

> **Zastrzeżenie:** Wiele usług i projektów open source umożliwia publikowanie w sieciach społecznościowych, a zespół może też bezpośrednio zintegrować API każdej sieci. Poniższy scenariusz przedstawia jeden konkretny przykład tego, jak **zdalny serwer MCP umożliwiający zapis** można zaprojektować i wykorzystywać. Publora to usługa komercyjna z bezpłatnym poziomem dostępu; opisane tu wzorce dotyczą każdego serwera MCP wykonującego nieodwracalne działania w imieniu użytkownika.

## Omówienie

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Średnio zaawansowany. **Czas:** 20–40 minut, bez konfiguracji konta.
Przeanalizuj [przypadek dotyczący dokumentacji](./docs-mcp/README.md) i zapoznaj się z materiałem o
[bezpieczeństwie](../02-Security/README.md). To ćwiczenie teoretyczne;
nie wymaga konta Publora ani dostępu do sieci społecznościowej.

Narzędzie *umożliwiające zapis* zmienia dane lub wykonuje działanie zewnętrzne. Wersja robocza
nie jest tym samym co wymuszana bramka zatwierdzania. *Idempotentność* oznacza, że powtórzenie
tego samego żądania wywołuje zamierzony skutek tylko raz, zgodnie z udokumentowanymi zasadami.
OAuth to sposób, w jaki użytkownik może przyznać aplikacji ograniczony dostęp bez
udostępniania hasła. PKCE (Proof Key for Code Exchange) pomaga chronić
kod autoryzacyjny OAuth przed przechwyceniem.

## Cele nauki

- Odróżnianie wersji roboczej od wymuszanego przez serwer mechanizmu zatwierdzania.
- Rozpoznawanie bezpiecznego postępowania, gdy wynik żądania publikacji jest niepewny.

Opisane poniżej możliwości produktu przedstawiono na podstawie dokumentu dostawcy:
[README w wersji baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Migawka kodu źródłowego i usługa hostowana różnią się od siebie. Nie zweryfikowano tu
protokołu ani sposobu publikowania, ponawiania żądań i testowania w usłudze hostowanej;
nie potwierdzono też, że którakolwiek wersja implementuje MCP 2026-07-28.

Agent może przygotować post do kilku sieci, z których każda ma własne API i
zasady dotyczące multimediów. Narzędzie do publikowania może wykonać następny krok, ale błędne wywołanie
może upublicznić treść. Ten przypadek skupia się na zabezpieczeniach tej operacji zapisu.

## Scenariusz

Niewielki zespół ds. relacji z deweloperami przygotowuje posty w agencie (Claude, VS Code, Cursor — wybór klienta nie ma znaczenia). Zespół chce, aby agent mógł:

- sprawdzić, które konta społecznościowe zespół połączył,
- przygotować post i zachować go jako wersję roboczą do zatwierdzenia przez człowieka,
- dołączyć obraz,
- zaplanować jego publikację w kilku sieciach na wybrany czas,
- a później przedstawić wyniki posta.

Co najważniejsze, zespół chce, aby agent *nie mógł* przypadkowo opublikować treści podczas eksperymentowania.

## Użyte narzędzia

- [Publora MCP Server](https://github.com/publora/mcp-server) — dostawca
  opisuje hostowaną usługę Streamable HTTP z narzędziami do publikowania, planowania,
  obsługi multimediów i kont. Według aktualnego README analityka LinkedIn
  jest dostępna przez REST API, **a nie** przez hostowane MCP. Wpisy w rejestrach i
  nazwy narzędzi nie stanowią dowodu zgodności z protokołem ani bezpieczeństwa autoryzacji.

## Koncepcyjny przebieg pracy

Poniższa sekwencja opisuje zamierzony przebieg pracy, a nie zweryfikowane
wykonanie w usłudze hostowanej. Przed skorzystaniem z dowolnej operacji sprawdź
aktualne schematy narzędzi i uprawnienia. W ramach tej lekcji nie łącz konta ani nie publikuj posta.

1. **Połącz serwer.** Dostawca opisuje logowanie przez przeglądarkę dla obsługiwanych
   klientów OAuth oraz klucze API dla innych środowisk. Praca bez interfejsu graficznego
   nie oznacza sama w sobie braku obsługi OAuth. Sprawdź rzeczywiste możliwości klienta i
   serwera; nie umieszczaj danych uwierzytelniających w konfiguracji zapisywanej w repozytorium.
2. **Wyświetl połączenia.** Agent wywołuje `list_connections` i otrzymuje listę połączonych kont wraz z ich identyfikatorami.
3. **Przygotuj wersję roboczą.** Agent wywołuje `create_post` *bez* podawania czasu publikacji. Post jest zapisywany jako wersja robocza — nic nie jest publikowane.
4. **Dołącz multimedia.** Publiczne adresy URL obrazów są przekazywane w tym samym wywołaniu; serwer je pobiera i weryfikuje.
5. **Zaplanuj publikację.** Po zatwierdzeniu przez człowieka `update_post` ustawia status zaplanowanej publikacji z czasem w formacie ISO 8601.
6. **Zmierz wyniki.** Sprawdź, jakie narzędzia statystyczne są dostępne dla danej sieci.
   Dostawca dokumentuje `post_stats` dla obsługiwanych kont Mastodon i Bluesky;
   w przypadku analityki LinkedIn skorzystaj z dokumentacji jego REST API, zamiast zakładać,
   że starsze narzędzie MCP `linkedin_post_stats` nadal istnieje w usłudze hostowanej.

## Przykładowy prompt

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Schemat blokowy Mermaid

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Implementacja techniczna

Poniższe wskazówki to wymagania projektowe, które należy ocenić w integracji
umożliwiającej zapis, a nie twierdzenia, że zweryfikowano działanie usługi dostawcy bez jej uruchamiania.

### Otwarte wykrywanie, uwierzytelnione wykonywanie

Implementacja może udostępniać schematy narzędzi publicznie, wymagając autoryzacji
do ich wykonywania, albo chronić oba te elementy. Nie zakładaj, że Publora pozwala na
anonimowe `tools/list`: opublikowana migawka kodu źródłowego sprawdza klucz API przed obsłużeniem
żądań MCP
([źródło](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

W implementacji zgodnej z aktualnym protokołem używaj metadanych dla każdego żądania i
`server/discover`, a nie `initialize` w ramach uzgadniania połączenia. W przypadku operacji chronionych przez OAuth
stosuj wymagania aktualnej specyfikacji dotyczące odpowiedzi `401` , metadanych chronionego zasobu
i wykrywania serwera autoryzacji. Otwarte wykrywanie jest decyzją
wdrożeniową, a nie pozwoleniem na wywoływanie narzędzia.

### Rejestracja: dynamiczna rejestracja klientów i jej zamiennik

Dostawca opisuje logowanie OAuth przez przeglądarkę, ale metadane usługi hostowanej, PKCE,
działanie tokenów odświeżania i mechanizmy rejestracji nie zostały tu zweryfikowane.
Przed wyborem procesu rejestracji sprawdź rzeczywiste metadane chronionego zasobu
i powiązany serwer autoryzacji.

Dynamiczna rejestracja klientów (DCR) umożliwia klientowi rejestrację na serwerze
autoryzacji. W MCP 2026-07-28 traktuj ją jako przestarzały mechanizm zgodności.
Zalecaną alternatywą jest Client ID Metadata Document (CIMD): klient
udostępnia swoje metadane pod adresem HTTPS używanym jako jego `client_id`. Obsługiwana jest
również wcześniejsza rejestracja. Klienci weryfikują wystawcę odpowiedzi autoryzacyjnej, używają PKCE
i żądają tokenów dla docelowego zasobu. Sprawdź rzeczywisty serwer, zanim
założysz, że obsługuje CIMD.

### Adnotacje narzędzi nie są ozdobą

W swojej implementacji nadaj narzędziom użyteczne tytuły i odpowiednie wskazówki:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, oraz `openWorldHint`.

Klienci mogą korzystać z tych wskazówek podczas prezentowania opcji potwierdzenia. Są to
niezaufane wskazówki, a nie mechanizm wymuszania autoryzacji lub zatwierdzenia; serwer musi egzekwować
własne reguły. Sprawdź aktualne wymagania przeglądu każdego katalogu konektorów,
zamiast zakładać istnienie uniwersalnych zasad.

### Uniemożliw zgadywanie identyfikatorów

Kopiuj identyfikatory platform z `list_connections` zamiast je zgadywać.
W swoim serwerze weryfikuj te identyfikatory i ich przynależność przed zmianą
lub publikacją posta. Zachowanie odrzucające po stronie dostawcy nie zostało tu zweryfikowane.

Odrzucaj nieznane lub nieautoryzowane identyfikatory, zamiast działać na podstawie zgadniętej wartości.

### Zatrzymaj operację przed publikacją i zwróć komunikat ze wskazówkami

Niektóre sieci wymagają multimediów. Przed zaplanowaniem publikacji sprawdź wymagania
specyficzne dla platformy i zwróć błąd wskazujący niespełniony wymóg.

Na przykład komunikat „Instagram wymaga multimediów — dołącz obraz lub film” daje więcej
wskazówek niż ogólny błąd `400` .

### Zadbaj o bezpieczeństwo ponawiania żądań

Nie zakładaj, że `create_post` lub `update_post` akceptuje lub egzekwuje
klucz idempotentności: działanie tych narzędzi w usłudze hostowanej nie zostało zweryfikowane. Sprawdź aktualne
schematy i zapoznaj się z zasadami ponawiania żądań dostawcy. Jeśli przekroczenie limitu czasu sprawia, że wynik publikacji
jest niepewny, przed ponowieniem sprawdź istniejący post, zamiast tworzyć
kolejny.

W serwerze, nad którym masz kontrolę, przyjmuj klucz idempotentności, powiąż go z wywołującym i
żądaniem, odrzucaj sprzeczne ponowne użycie i zwracaj zapisany wynik dla identycznych
ponowień. Zanim uznasz tę gwarancję za wiarygodną, przetestuj zduplikowane i równoczesne żądania z wstrzykniętym
dostawcą publikacji.

### Zapewnij możliwość testowania bez publikowania

Podczas testowania operacji zapisu używaj piaskownicy opisanej przez dostawcę lub wstrzykniętego
komponentu publikującego. Wymyślony ciąg docelowy nie stanowi zabezpieczenia; nie zakładaj, że
zapobiega publikacji.

W serwerze, nad którym masz kontrolę, oddziel testowe dane uwierzytelniające i miejsca docelowe od
produkcyjnych, przetestuj zatwierdzanie i obsługę zduplikowanych żądań oraz sprawdź, czy
komponent publikujący nie otrzymał żądania dotyczącego prawdziwego konta. Nie wykonuj próbnych operacji zmieniających dane tylko po to,
by sprawdzić, czy istnieje nieudokumentowana operacja bez skutku.

## Ćwiczenie i sprawdzenie

Na podstawie powyższego scenariusza napisz trzyetapową propozycję: pokaż człowiekowi wersję roboczą i
miejsce docelowe, zapisz zatwierdzenie, a następnie zaplanuj publikację zatwierdzonej treści.
Załóżmy teraz, że wywołanie planowania przekracza limit czasu. Nie wysyłaj w ciemno drugiej operacji zapisu:
najpierw sprawdź istniejący post i zasady ponawiania żądań dostawcy. Sam prompt
nie wymusza zatwierdzenia; musi to robić warstwa zasad lub osobne dane
uwierzytelniające.

Jeśli żądanie wykrywania służące tylko do odczytu się nie powiedzie, sprawdź dokumentację dostawcy dotyczącą uwierzytelniania i
protokołu. Nie sprawdzaj uprawnień przez publikowanie na prawdziwym
koncie. Jeśli nie ma udokumentowanej piaskownicy, wykonaj to ćwiczenie teoretycznie.

## Podsumowanie

- Publikowanie przeniosło się z przeglądarki do tej samej rozmowy, w której powstaje treść, a nawyk tworzenia najpierw wersji roboczej zapewnia udział człowieka. Trzeba jednak precyzyjnie określić jego znaczenie: wersja robocza to konwencja, a nie zabezpieczenie. Te same dane uwierzytelniające mogą służyć do planowania lub publikowania, więc rzeczywistą bramkę zatwierdzania trzeba wymusić poza interfejsem narzędzia — za pomocą osobnych danych uwierzytelniających lub warstwy zasad przed serwerem.
- Różnice między sieciami — wymagania dotyczące multimediów, wątków i ustawień odpowiedzi — są obsługiwane raz na serwerze, zamiast osobno w każdym komunikującym się z nim agencie.
- Dostawca opisuje integracje z wieloma klientami. To, czy dana
  integracja obsługuje wykrywanie zgodne z aktualnym protokołem lub CIMD, trzeba sprawdzić
  niezależnie; żadna z tych możliwości nie została tu zweryfikowana.

## Źródła

- [Publora MCP Server (kod źródłowy)](https://github.com/publora/mcp-server)
- [Dokumentacja Publora API i MCP](https://docs.publora.com)
- [Wpis w MCP Registry: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [Specyfikacja MCP — autoryzacja](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Specyfikacja MCP — narzędzia i adnotacje](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Co dalej

- Poprzedni przypadek opcjonalny: [Zarządzanie API](./apimsample.md)
- Powrót do: [Przegląd studiów przypadków](./README.md)
- Po studiach przypadków: [Tematy zaawansowane](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->