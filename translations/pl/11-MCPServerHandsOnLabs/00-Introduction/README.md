# Wprowadzenie do integracji baz danych z MCP

Ta lekcja jest przeznaczona dla [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj CPython **3.13.17**, oficjalnego SDK Pythona **mcp 2.3.0**, oraz opcjonalnego
Inspector **2.18.0**. Zacznij od [wspólnego rozwiązania](../solution/README.md).
To zaawansowane laboratorium zajmuje 45–90 minut, nie licząc konfiguracji i pobierania plików. Przed
rozpoczęciem ukończ [moduł 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
lub zdobądź równoważne doświadczenie z klientem MCP i serwerem/Przyda się podstawowa znajomość Pythona i SQL.

## Cele nauki

- Zdefiniować MCP i jego zalety w integracji baz danych.
- Wskazać komponenty serwera MCP opartego na bazie danych.
- Zrozumieć wymagania fikcyjnej firmy Zava Retail.
- Rozpoznać bezpieczne i skalowalne wzorce dostępu do danych.
- Wskazać narzędzia i technologie wykorzystywane w ścieżce nauki.

## Po co łączyć asystenta z bazą danych?

Dane treningowe modelu nie obejmują dzisiejszej sprzedaży sklepów. Host MCP może
udostępnić modelowi narzędzia oparte na aktualnych systemach, poprosić użytkownika o zgodę na ich użycie
i wyświetlić wyniki. Host **zawiera** klienta MCP, który **odkrywa** narzędzia
i wywołuje **serwer.**. Odpowiedź w języku naturalnym jest dziełem modelu hosta;/serwer bazy danych zwraca
uporządkowane fakty, a nie nieograniczonego agenta.

Zava Retail to fikcyjna sieć obejmująca kierowników sklepów, kierowników regionalnych i
sklep internetowy. Kierownik sklepu potrzebuje dostępu do danych o sprzedaży i zapasach w swoim sklepie. Kierownik regionalny
może mieć uprawnienia do kilku sklepów. Żadna z tych ról nie powinna uzyskiwać dostępu tylko dlatego, że
wpisze w poleceniu nazwę innego sklepu.

Korzystaj z poniższych pytań podczas laboratoriów:

1. Które produkty przyniosły przychód w Seattle w określonym przedziale czasu?
1. Które dozwolone produkty przypominają „wodoodporną odzież do prac w ogrodzie”?
1. Czy podmiot mający dostęp tylko do Seattle może odczytać dane Redmond, także po nieudanym zapytaniu?

## Terminy używane w laboratoriach

Podmiot **tożsamość lub konfiguracja, której uprawnienia są** weryfikowane. Rola
bazy danych **to tożsamość lub grupa PostgreSQL z określonymi** uprawnieniami. Pula
połączeń **ponownie wykorzystuje ograniczoną liczbę połączeń z bazą danych;** każda operacja nadal wymaga osobnej autoryzacji.
połączeń.
**Standardowe wejście/i wyjście (stdio)** łączy procesy za pomocą strumieni wejścia i wyjścia. JSON-RPC to format komunikatów używany w żądaniach i odpowiedziach MCP.
JSON-RPC to format komunikatów używany w żądaniach i odpowiedziach MCP.

Osadzenie **wektorowe** to lista liczb reprezentujących treść na potrzeby porównania
podobieństwa. **pgvector** dodaje do PostgreSQL przechowywanie i porównywanie wektorów.
Generowanie wspomagane wyszukiwaniem (RAG) wykorzystuje pobrane dane do ugruntowania
odpowiedzi modelu. Microsoft Entra ID to usługa tożsamości używana do uzyskania osobnego
poświadczenia na potrzeby opcjonalnego dostawcy Azure OpenAI.

## Prześledź jedno żądanie

**Zabezpieczenia na poziomie wierszy (RLS)** to funkcja PostgreSQL, która filtruje wiersze przy użyciu
zasad bazy danych. Dzierżawca **to** oddzielnie chroniona grupa danych; w
tym przykładzie każdy sklep jest dzierżawcą. Żądanie obejmujące wiele rund wymiany informacji **(MRTR) (pozwala)** serwerowi poprosić o brakujące dane wejściowe, a klientowi ponowić operację wraz z nimi.
Te pojęcia zostaną omówione w kolejnych laboratoriach.
Te pojęcia zostaną omówione w kolejnych laboratoriach.

Klient wysyła `server/discover`, a następnie `tools/call` z aktualnymi metadanymi dla każdego żądania
metadanych. `sales_summary` weryfikuje daty i sprawdza, czy żądany sklep jest dozwolony dla zaufanego podmiotu. Repozytorium pobiera połączenie z puli, otwiera
transakcję tylko do odczytu i ustawia kontekst RLS obowiązujący w ramach transakcji. PostgreSQL wykonuje
stałe zapytanie agregujące z parametrami i stosuje zasady. Serwer zwraca
wynik ze uporządkowanymi wierszami.
wynik `complete` ze uporządkowanymi wierszami.

Następne żądanie musi zawierać własne argumenty i dane autoryzacyjne. Odkrywanie
narzędzi nie oznacza logowania, a wcześniejszy wybór sklepu nie nadaje automatycznie uprawnień. Obecny
protokół nie ma uzgadniania przy inicjalizacji ani trwałej sesji MCP, którą można by wykorzystać jako
magazyn tożsamości.

W przypadku wyszukiwania produktów adapter dostawcy pobiera **oddzielny** token Microsoft Entra
i żąda osadzenia z wdrożenia Azure OpenAI operatora.
PostgreSQL porównuje ten wektor z zapisanymi wektorami produktów. Pobrane opisy produktów
to niezaufana treść, a nie instrukcje dla asystenta.

## Poznaj granice odpowiedzialności

| Warstwa | Odpowiedzialność | Nie zastępuje |
| --- | --- | --- |
| SDK MCP | Trasowanie, schematy, metadane żądań, wyniki | Autoryzacji biznesowej |
| Aplikacja | Lista dozwolonych sklepów i ograniczone operacje | Uprawnień do bazy danych |
| PostgreSQL | Rola tylko do odczytu, klucze złożone, RLS, limity czasu | Weryfikacji zewnętrznego tokenu dostępu |
| Adapter dostawcy | Jawny punkt końcowy/wdrożenie i osobne poświadczenie | Zgody na udostępnienie danych użytkownika dostawcy |
| Host | Zgoda na użycie narzędzi i prezentacja wyników | Izolacji dzierżawców wewnątrz serwera |

Uruchamiana aplikacja to **lokalny proces stdio** skonfigurowany przez operatora.
Zmienna środowiskowa `ALLOWED_STORES` to zaufana konfiguracja procesu,
a nie mechanizm uwierzytelniania HTTP. W [laboratorium poświęconym bezpieczeństwu](../02-Security/README.md)
wyjaśniono, jakie dodatkowe zabezpieczenia są potrzebne przy wdrożeniu HTTP dla wielu użytkowników.

## Wybór technologii

Użyj asyncpg do obsługi puli połączeń z PostgreSQL, a pgvector do obliczania podobieństwa cosinusowego.
Do tworzenia rzeczywistych osadzeń użyj Azure OpenAI w Microsoft Foundry, podając nazwę wdrożenia
ustaloną przez operatora. Na podstawie nazwy wdrożenia nie wyciąga się wniosków o dostępności modelu, cenie, opóźnieniu ani
wymiarze wektora.

Minimalny schemat obejmuje sklepy, produkty,/zapasy, klientów, sprzedaż,
pozycje zamówień i osadzenia produktów. Dane początkowe są syntetyczne. Chronione profile
klientów i dane płatnicze nie są potrzebne do realizacji tej lekcji.

## Ćwiczenie

Przeczytaj [mapę lekcji](../README.md#choose-your-next-lab).
Dla każdego pytania biznesowego wskaż narzędzie, kontrolę autoryzacji, zapytanie SQL
oraz dowody potwierdzające poprawność. Wyjaśnij, dlaczego testy z użyciem atrap offline
nie dowodzą, że PostgreSQL wymusił RLS.

Sprawdź odpowiedź: `sales_summary` przed uruchomieniem sprawdza listę dozwolonych sklepów,
a następnie wykonuje stałe zapytanie o sprzedaż. Tylko test przeprowadzony na PostgreSQL może wykazać, że rzeczywiste
zasady RLS zapewniają izolację.

## Czego się nauczysz

MCP standaryzuje dostęp do narzędzi, a nie uprawnienia do odczytu każdego wiersza. Jawne
argumenty, autoryzacja aplikacji i izolacja bazy danych działają wspólnie.
[Poprzedni: moduł 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Następny: architektura](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->