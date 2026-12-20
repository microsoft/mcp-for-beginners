# Kalkulator bezpieczeństwa treści

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Użyj Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 i
LangChain4j 1.24.1. Klient MCP jawnie wybiera `2026-07-28`, bez
starszego mechanizmu awaryjnego.

To zaawansowana, opcjonalna część
[lekcji praktycznej implementacji](../../../README.md), której realizacja zajmuje szacunkowo 60–120
minut, nie licząc konfiguracji, pobierania plików i udostępniania zasobów w chmurze. Powinieneś
swobodnie posługiwać się Javą, uruchamiać serwer HTTP MCP i korzystać ze zmiennych środowiskowych.
Testy offline nie wymagają zasobów Azure; ćwiczenie internetowe wymaga wdrożenia modelu Microsoft
Foundry, zasobu Azure Content Safety oraz działającego serwera
kalkulatora. Usługi chmurowe mogą generować opłaty.

Prześledzisz prompt przechodzący przez kontrolę, model i narzędzie kalkulatora, a także
ustalisz, których kontroli nie zastępują uwierzytelnianie ani autoryzacja.
LangChain4j to biblioteka Java, która łączy model z klientem MCP. Punkt końcowy
to adres, którego aplikacja używa do połączenia się z usługą. Wdrożenie modelu
to model udostępniony pod punktem końcowym usługi.

## Architektura systemu

Ten projekt pokazuje aplikację internetową, która sprawdza bezpieczeństwo treści przed przekazaniem promptów użytkownika do usługi kalkulatora za pośrednictwem Model Context Protocol (MCP).

![Diagram sekwencji przedstawiający sprawdzanie promptu, wywołania kalkulatora i sprawdzanie odpowiedzi.](../../../../../../translated_images/pl/plant.b079fed84e945b7c.webp)

Krok „Wyświetl ostrzeżenie” na diagramie jest niepełny w przypadku niebezpiecznej odpowiedzi:
wyświetlana analiza bezpieczeństwa zawiera również oznaczony tekst odpowiedzi.

### Jak to działa

1. **Dane wejściowe użytkownika**: Użytkownik wpisuje prompt z działaniem matematycznym w interfejsie internetowym
2. **Sprawdzanie bezpieczeństwa treści (Dane wejściowe)**: Prompt jest analizowany przez interfejs API Azure Content Safety
3. **Decyzja dotycząca bezpieczeństwa (Dane wejściowe)**:
   - Jeśli treść jest bezpieczna (poziom istotności < poniżej 2 we wszystkich kategoriach), jest przekazywana do kalkulatora
   - Jeśli treść zostanie oznaczona jako potencjalnie szkodliwa, proces zostaje przerwany i wyświetlone zostaje ostrzeżenie
4. **Integracja z kalkulatorem**: Bezpieczna treść jest przetwarzana przez LangChain4j, który komunikuje się z serwerem kalkulatora MCP
5. **Sprawdzanie bezpieczeństwa treści (Dane wyjściowe)**: Odpowiedź bota jest analizowana przez interfejs API Azure Content Safety
6. **Decyzja dotycząca bezpieczeństwa (Dane wyjściowe)**:
   - Jeśli odpowiedź bota jest bezpieczna, zostaje wyświetlona użytkownikowi
   - Jeśli odpowiedź bota zostanie oznaczona jako potencjalnie szkodliwa, pole odpowiedzi
     wyświetla ostrzeżenie, ale wyświetlana analiza bezpieczeństwa nadal zawiera
     oznaczony tekst odpowiedzi
7. **Odpowiedź**: Wyniki (jeśli są bezpieczne) są wyświetlane użytkownikowi wraz z obiema analizami bezpieczeństwa

## Używanie Model Context Protocol z usługami kalkulatora

Ten projekt pokazuje, jak używać Model Context Protocol (MCP) do wywoływania usług kalkulatora MCP z LangChain4j. Implementacja korzysta z lokalnego serwera MCP działającego na porcie 8080, który udostępnia operacje kalkulatora.

### Konfigurowanie Azure Content Safety

Aby korzystać z funkcji bezpieczeństwa treści, musisz utworzyć zasób usługi Azure Content Safety:

1. Zaloguj się w [Azure Portal](https://portal.azure.com)
2. Kliknij „Utwórz zasób” i wyszukaj „Content Safety”
3. Wybierz „Content Safety” i kliknij „Utwórz”
4. Wprowadź unikatową nazwę zasobu
5. Wybierz subskrypcję i grupę zasobów (lub utwórz nową)
6. Wybierz obsługiwany region (sprawdź [dostępność regionów](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) szczegóły)
7. Wybierz odpowiedni poziom cenowy
8. Kliknij „Utwórz”, aby wdrożyć zasób
9. Po zakończeniu wdrażania kliknij „Przejdź do zasobu”
10. W lewym panelu, w sekcji „Zarządzanie zasobami”, wybierz „Klucze i punkt końcowy”
11. Skopiuj jeden z kluczy oraz adres URL punktu końcowego; przydadzą się w następnym kroku

### Konfigurowanie zmiennych środowiskowych

Ustaw punkt końcowy modelu Microsoft Foundry, klucz API i nazwę istniejącego
wdrożenia w terminalu, z którego uruchomisz aplikację. Poniższy
przykład dotyczy programu PowerShell; zastąp symbole zastępcze lokalnie i nigdy nie zatwierdzaj kluczy w repozytorium:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

W powłoce POSIX użyj `export` zamiast tego:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Aby korzystać z funkcji bezpieczeństwa treści, ustaw:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Aplikacja wymaga prawidłowych poświadczeń. Brak ustawień Content Safety
powoduje użycie wartości zastępczych, które nie umożliwiają uwierzytelnienia; brak
punktu końcowego modelu uniemożliwia też uruchomienie aplikacji. Nie wklejaj sekretów do promptów ani
nie udostępniaj zawierających je wyników z terminala.

### Uruchamianie serwera kalkulatora MCP

W osobnym terminalu postępuj zgodnie z
[instrukcjami dotyczącymi serwera kalkulatora Java](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
aby zbudować i uruchomić serwer pod adresem localhost:8080. Pozostaw go uruchomionego podczas korzystania z
aplikacji. Klient łączy się z `http://127.0.0.1:8080/mcp` przez transport Streamable
HTTP.

## Opis projektu

Ten projekt pokazuje integrację Model Context Protocol (MCP) z LangChain4j do wywoływania usług kalkulatora. Najważniejsze funkcje:

- Używanie MCP do łączenia się z usługą kalkulatora wykonującą podstawowe działania matematyczne
- Dwuwarstwowe sprawdzanie bezpieczeństwa treści zarówno w promptach użytkowników, jak i odpowiedziach bota
- Integracja wdrożonego modelu Microsoft Foundry za pośrednictwem LangChain4j
- Używanie transportu Streamable HTTP dla MCP (LangChain4j `StreamableHttpMcpTransport`)
- Aplikacja została zbudowana przy użyciu Java 25 LTS, Spring Boot 4.1.2 i LangChain4j 1.24.1

## Budowanie i testowanie

```powershell
mvn clean verify
```

Uruchom to z `04-PracticalImplementation/samples/java/containerapp` i
spodziewaj się, że Maven wyświetli `BUILD SUCCESS`. Jeśli Maven lub Java nie zostaną znalezione, sprawdź
zainstalowane wersje i terminal `PATH`; jeśli pobieranie zależności się nie powiedzie, sprawdź
połączenie z rejestrem i ponów próbę po zdiagnozowaniu błędu.

Testy offline uruchamiają lokalny serwer testowy i sprawdzają, czy klient MCP może
wykrywać narzędzia, wyświetlać ich listę i wywoływać je przy użyciu wymaganej wersji i nagłówków HTTP.
Inne testy zastępują usługi modelu i Content Safety atrapami testowymi,
dzięki czemu można sprawdzić kontrolę danych wejściowych i wyjściowych bez Azure. Lista
narzędzi kalkulatora jest stała; klient nie subskrybuje zmian na liście narzędzi.

Microsoft Entra ID to usługa firmy Microsoft do zarządzania tożsamością i dostępem.
Wywołania działającej usługi Content Safety, modelu Microsoft Foundry i Entra ID oraz wdrożenie na platformie Azure
wymagają osobnych poświadczeń i należy je sprawdzać niezależnie.
Aplikacja internetowa domyślnie nasłuchuje na `127.0.0.1` ; przed udostępnieniem jej poza swoim komputerem sprawdź uwierzytelnianie i zabezpieczenia
HTTP.

## Integracja z Content Safety

Projekt sprawdza zarówno dane wejściowe użytkownika, jak i odpowiedzi systemu:

1. **Sprawdzanie danych wejściowych**: Wszystkie prompty użytkowników są analizowane pod kątem kategorii szkodliwych treści, takich jak mowa nienawiści, przemoc, samookaleczenia i treści seksualne, zanim zostaną przetworzone.

2. **Sprawdzanie danych wyjściowych**: System sprawdza wygenerowane odpowiedzi przy użyciu
   tych samych filtrów bezpieczeństwa treści. Analiza pokazuje sprawdzany tekst,
   w tym oznaczone odpowiedzi.

Kontrola ogranicza ryzyko, ale nie gwarantuje wykrycia wszystkich
szkodliwych treści. Zapoznaj się z kategoriami i progami usługi, uwzględniając swój przypadek użycia.

## Klient internetowy

Aplikacja zawiera przyjazny dla użytkownika interfejs internetowy, który umożliwia korzystanie z systemu Kalkulator bezpieczeństwa treści:

### Funkcje interfejsu internetowego

- Prosty i intuicyjny formularz do wpisywania promptów z działaniami matematycznymi
- Dwuwarstwowa weryfikacja bezpieczeństwa treści (wejściowych i wyjściowych)
- Informacje zwrotne w czasie rzeczywistym o bezpieczeństwie promptu i odpowiedzi
- Wskaźniki bezpieczeństwa oznaczone kolorami ułatwiające interpretację
- Przejrzysty, responsywny projekt działający na różnych urządzeniach
- Przykładowe bezpieczne prompty, które pomagają użytkownikom

### Korzystanie z klienta internetowego

1. Uruchom aplikację:
   ```sh
   mvn spring-boot:run
   ```

2. Otwórz przeglądarkę i przejdź pod adres `http://localhost:8087`

3. Wpisz prompt z działaniem matematycznym w udostępnionym polu tekstowym (np. „Oblicz sumę 24,5 i 17,3”)

4. Kliknij „Prześlij”, aby przetworzyć żądanie

5. Wyświetl wyniki, które obejmują:
   - analizę bezpieczeństwa treści promptu
   - obliczony wynik (jeśli prompt był bezpieczny)
   - analizę bezpieczeństwa treści odpowiedzi bota
   - wszelkie ostrzeżenia, jeśli oznaczono dane wejściowe lub wyjściowe

W powyższym przykładzie prawidłowa odpowiedź powinna zawierać wynik `41.8`
oraz obie analizy bezpieczeństwa. Sformułowanie odpowiedzi modelu może się różnić. Jeśli aplikacja nie uruchomi się,
sprawdź zmienne środowiskowe i upewnij się, że kalkulator nasłuchuje na
porcie 8080. Jeśli sprawdzanie lub wywołania modelu się nie powiodą, sprawdź odpowiedni punkt końcowy,
wdrożenie, poświadczenia i dostęp do usługi; podczas
udostępniania błędów nie publikuj poświadczeń. Naciśnij Ctrl+C w każdym terminalu, aby zatrzymać oba procesy lokalne.
Po zakończeniu usuń zasoby chmurowe utworzone wyłącznie na potrzeby tego ćwiczenia.

## Sprawdź i kontynuuj

**Sprawdź:** Czy pomyślne sprawdzenie danych wejściowych oznacza, że wygenerowana odpowiedź jest bezpieczna
albo że użytkownik ma uprawnienia do wywołania narzędzia? Nie. Aplikacja osobno sprawdza
odpowiedź, a kontrola bezpieczeństwa nie przyznaje uprawnień ani nie gwarantuje
bezpieczeństwa.

Aplikacja sprawdza prompt, wywołuje model i kalkulator dla zaakceptowanych danych wejściowych,
a następnie sprawdza odpowiedź. Ten przykład to lokalna demonstracja, a nie
produkcyjna granica bezpieczeństwa.
Wróć do [ćwiczenia z lekcji](../../../README.md#exercise) lub przejdź do
[najlepszych praktyk](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->