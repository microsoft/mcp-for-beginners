# Bezpieczeństwo i obsługa wielu dzierżawców

Ta lekcja dotyczy [specyfikacji MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj CPython **3.13.17**, **mcp 2.3.0**, i opcjonalnego Inspectora **2.18.0**.
Przeczytaj aktualne [wymagania dotyczące autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
oraz [najlepsze praktyki w zakresie bezpieczeństwa](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
wraz z [działającą aplikacją](../solution/README.md).
Przeznacz na to 45–90 minut, nie licząc konfiguracji i pobierania. Najpierw przeczytaj
[laboratorium architektury](../01-Architecture/README.md) ; test izolacji na żywo wymaga również dedykowanej bazy danych z
laboratorium 04 [— zobacz też](../04-Database/README.md).

## Cele nauki

- Zaimplementuj i zweryfikuj RLS, aby zapewnić izolację danych wielu dzierżawców.
- Zaprojketuj uwierzytelnianie i autoryzację za pomocą Microsoft Entra ID.
- Skonfiguruj rejestrowanie audytowe z odpowiednią ochroną danych.
- Zastosuj ochronę warstwową w aplikacji i bazie danych.
- Zweryfikuj zabezpieczenia za pomocą systematycznych testów.
- Monitoruj zdarzenia związane z bezpieczeństwem i określ procedurę reagowania.

## Wyznacz granicę zaufania

Dostarczona aplikacja działa wyłącznie przez **stdio**. Zaufany lokalny operator przekazuje jej
`DATABASE_URL` i `ALLOWED_STORES`. Argumenty narzędzi, odpowiedzi na żądania dodatkowych informacji,
metadane klienta i pobrany tekst opisów produktów są niezaufane. Żaden z tych elementów nie może dodać sklepu
do listy dozwolonych dla podmiotu. Dla każdej lokalnej granicy bezpieczeństwa używaj oddzielnego procesu i ograniczonych
poświadczeń bazy danych.

`Principal.authorize` jest uruchamiane przed dostępem/dostawcy
przy każdej operacji narzędzia. MRTR jedynie pobiera brakujący wybór sklepu; nigdy nie przyznaje dostępu.
Wywołujący może wysłać dowolną odpowiedź na żądanie dodatkowych informacji, dlatego autoryzacja jest ponownie sprawdzana
po dokonaniu wyboru. Żadne wcześniejsze wywołanie narzędzia, odpowiedź na zapytanie o zasoby, połączenie
ani nieprzejrzysty stan kontynuacji nie stanowią dowodu tożsamości.

## Wprowadź zabezpieczenia na poziomie bazy danych

Sprawdź [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) oraz
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Użyj konta wykonawczego, które nie jest właścicielem ani superużytkownikiem, i które dziedziczy uprawnienia z roli `mcp_reader`,
   nie ma `BYPASSRLS`oraz nie ma uprawnień do zapisu ani tworzenia schematów.
1. Włącz RLS i wymuś jego stosowanie w każdej tabeli należącej do dzierżawcy, w tym w tabelach z osadzeniami
   i pozycjami. Złożone klucze obce muszą zawierać klucz dzierżawcy.
1. Użyj zasad SELECT z bezpiecznym domyślnym blokowaniem przy braku/pustego ustawienia sklepu.
1. Rozpocznij transakcję tylko do odczytu przed ustawieniem kontekstu za pomocą
   `set_config('app.store_id', $1, true)`.
1. Parametryzuj każdą wartość zapytania. Udostępniaj nazwane operacje, a nie SQL dostarczany przez wywołującego ani dowolne identyfikatory
   tabeli/kolumny.
1. Ogranicz zakres dat, liczbę wyników, rozmiar puli i czas wykonania.

Własne ustawienie PostgreSQL **nie jest mechanizmem uwierzytelniania**. Każdy posiadacz
danych logowania do bazy danych może być w stanie je ustawić. Aplikacja musi chronić swoje
poświadczenia bazy danych, odrzucać nieautoryzowane sklepy i nie udostępniać żadnej trasy
do wykonywania dowolnego SQL. Aby zapewnić silniejszą ochronę przed przejętą aplikacją, użyj
oddzielnych poświadczeń dzierżawców,/baz danych lub mapowania tożsamości wymuszanego przez bazę danych.

`FORCE ROW LEVEL SECURITY` nie ogranicza superużytkowników ani `BYPASSRLS` ról.
Inicjowanie i pobieranie danych wymagają odrębnych uprawnień operatora. Nigdy nie umieszczaj tych
poświadczeń w konfiguracji hosta MCP. Przykład odczytuje wyłącznie syntetyczne nazwy klientów; dodanie danych osobowych wymaga przeglądu klasyfikacji danych i okresu ich przechowywania.
Przykład odczytuje wyłącznie syntetyczne nazwy klientów; dodanie danych osobowych wymaga przeglądu klasyfikacji danych i okresu ich przechowywania.

## Zaprojketuj zdalną granicę autoryzacji HTTP

Lokalna tożsamość podmiotu nie wystarcza w przypadku Azure Container Apps ani współdzielonego serwera HTTP.
OAuth deleguje dostęp za pomocą tokenów; **wystawca** tworzy token, a
jego **odbiorca** wskazuje zamierzonego odbiorcę. Mechanizm Proof Key for Code
Exchange (PKCE) wiąże kod autoryzacyjny z klientem, który o niego poprosił.
Atak polegający na fałszowaniu żądań między witrynami (CSRF) nakłania przeglądarkę do wysłania niechcianego żądania;
atak polegający na fałszowaniu żądań po stronie serwera (SSRF) nakłania serwer do pobrania niechcianego
miejsca docelowego. DNS rebinding zmienia wyniki rozpoznawania nazw, aby przekierować
żądanie na niezamierzony adres. Transport Layer Security (TLS) chroni
ruch sieciowy. Przed udostępnieniem punktu końcowego wdroż następujące zabezpieczenia:

| Obszar | Wymagany projekt |
| --- | --- |
| Odnajdywanie chronionego zasobu | Opublikuj metadane RFC 9728 i użyteczne wyzwanie `WWW-Authenticate` ; klienci odnajdują metadane zaufanego serwera autoryzacji za pomocą RFC 8414 lub mechanizmu odnajdywania OpenID Connect. |
| Przepływ kodu autoryzacyjnego | Użyj OAuth 2.1, PKCE z S256, dokładnego dopasowania URI przekierowania, ochrony CSRF i krótkotrwałego stanu jednorazowego użytku. |
| Wskaźniki zasobów | Uwzględnij RFC 8707 `resource` zarówno w żądaniach autoryzacji, jak i tokenu, wskazując kanoniczny identyfikator URI serwera MCP. |
| Weryfikacja tokenu | Przy każdym żądaniu zweryfikuj podpis,/algorytm, zaufanego wystawcę, odbiorcę będącego serwerem MCP, datę wygaśnięcia,/datę rozpoczęcia ważności oraz zakresy właściwe dla operacji; mapuj zweryfikowaną tożsamość na sklepy po stronie serwera. |
| Weryfikacja odpowiedzi wystawcy | Zapisz zweryfikowanego oczekiwanego wystawcę wraz z żądaniem PKCE. Porównaj każdą obecną wartość `iss` dokładnie, także w odpowiedziach błędów, przed wysłaniem kodu do punktu końcowego tokenu. Odrzuć brakującą wartość `iss` jeśli metadane ją reklamują `authorization_response_iss_parameter_supported=true`; jeśli jej nie reklamują i jej brakuje, specyfikacja dopuszcza kontynuowanie. Nie normalizuj ciągu wystawcy. |
| Rejestracja klienta | Preferuj dokumenty metadanych identyfikatora klienta (CIMD) lub wstępną rejestrację, jeśli są obsługiwane. Dynamiczna rejestracja klientów jest przestarzała i nie jest domyślnym rozwiązaniem w nowym przykładzie. Traktuj pobrane metadane jako niezaufane i chroń się przed SSRF oraz DNS rebinding. |
| Poświadczenia systemów podrzędnych | Nigdy nie przekazuj tokenu dostępu klienta MCP do PostgreSQL ani Foundry. Uzyskaj oddzielny token systemu podrzędnego o odpowiednio ograniczonym zakresie/poświadczeń. |
| Granica sieciowa | Używaj TLS, weryfikuj Host i Origin na podstawie jawnych list dozwolonych, odrzucaj nieprawidłowe źródła, chroń rozpoznawanie DNS i ogranicz lokalne nasłuchujące serwery do interfejsu loopback. Brak nagłówka Origin nie jest uwierzytelnieniem. |
| Zgoda i zakres | Żądaj minimalnych uprawnień i podnoś je tylko na potrzeby bieżącej operacji. Przed autoryzacją strony trzeciej serwer proxy wymaga zgody użytkownika dla każdego klienta. |

Użyj aktualnej, bezstanowej obsługi Streamable HTTP w SDK oraz klientów korzystających z aktualnego protokołu
. Surowe żądania HTTP wymagają zgodnych nagłówków routingu, (`Mcp-Method`,
oraz `Mcp-Name` dla nazwanych operacji,)metadanych wersji i nagłówka Authorization
w każdym żądaniu. Nie przywracaj uzgadniania połączenia, identyfikatora sesji, starszego punktu końcowego SSE
ani trwałego ustawienia `logging/setLevel` .

Ta lekcja opisuje zdalną granicę; aplikacja nie zawiera weryfikatora tokenów
ani punktu końcowego w chmurze. Sprawdź współdziałanie serwera autoryzacji, bramy i Entra
w rzeczywistym wdrożeniu, uwzględniając testy negatywne.

## Przeprowadź audyt i weryfikację

Zachowuj zdarzenia audytowe operatora dotyczące odmów autoryzacji, wyniku narzędzia, czasu trwania
i niewrażliwego identyfikatora korelacji. Ogranicz dostęp i okres przechowywania.
Nie rejestruj tokenów okaziciela, ciągów połączenia, pełnych argumentów, osadzeń
produktów ani danych klientów. Komunikat dziennika stanowi materiał dowodowy na potrzeby dochodzenia,
ale nie dowodzi, że PostgreSQL odmówił dostępu.

Uruchom [testy offline](../solution/README.md#run-without-external-services)
weryfikujące odrzucanie sklepów i anulowanie MRTR. Uruchom
[test bazy danych na żywo](../solution/README.md#verify-real-postgresql-isolation)
sprawdzający rzeczywiste działanie RLS, ponowne użycie puli, wycofywanie transakcji i uprawnienia tylko do odczytu. Atrapy testują wyłącznie kontrakt aplikacji; testy parsowania SQL sprawdzają jedynie składnię.
Atrapy testują wyłącznie kontrakt aplikacji; testy parsowania SQL sprawdzają jedynie składnię.

## Przećwicz

Utwórz tabelę zagrożeń obejmującą niezaufanego wywołującego narzędzie, przejęty host, złośliwy
opis produktu, wyciek poświadczeń bazy danych i błędnie przypisaną rolę operatora.
Dla każdego zagrożenia wskaż środki zapobiegawcze, sposób wykrywania, ryzyko szczątkowe i osobę odpowiedzialną.

W przypadku zdalnej autoryzacji dodaj plany testów negatywnych obejmujące nieprawidłowego odbiorcę, wygasły
token, nieprawidłowego wystawcę, obecną, ale niezgodną wartość `iss`, brak reklamowanej wartości `iss`,
niezaufany Origin, cofnięty dostęp do sklepu i ponowne użycie uchwytu między dzierżawcami. Zapisz
oczekiwaną awarię protokołu/HTTP i potwierdź, że nie nastąpiło żadne wywołanie systemu podrzędnego.

Sprawdź tabelę zagrożeń: wyciek poświadczeń wykonawczych bazy danych stanowi ryzyko
szczątkowe, ponieważ samo ustawienie bazy danych nie uwierzytelnia sklepu. Odrzucone
wywołanie narzędzia nie powinno dotrzeć do repozytorium ani dostawcy.

W przypadku incydentu ogranicz dostęp, zachowaj oczyszczone dowody, unieważnij dotknięte
poświadczenia i/uchwyty zgodnie z zatwierdzoną procedurą, zweryfikuj granice dzierżawców
i postępuj zgodnie z [zasadami bezpieczeństwa](../../SECURITY.md)repozytorium. Nie publikuj
publicznie szczegółów nieujawnionej podatności.

## Czego się nauczono

Uwierzytelnianie ustala, kto wywołuje usługę; autoryzacja ogranicza operacje;
RLS stanowi dodatkowe zabezpieczenie na poziomie bazy danych.
[Poprzednia: architektura](../01-Architecture/README.md) |
[Następna: konfiguracja środowiska](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->