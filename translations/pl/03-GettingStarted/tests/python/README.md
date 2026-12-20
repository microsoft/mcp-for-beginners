# Weryfikacja przykładów Pythona z modułu 03

Ta lekcja jest przeznaczona dla [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Użyj CPython **3.13.17** i MCP Python SDK. **2.3.0**.

## Czego się nauczysz

Użyj tego opcjonalnego materiału pośredniego poziomu razem z
[Testowanie i debugowanie](../../08-testing/README.md).
To część szacowanego czasu tej lekcji: 45–90 minut, bez uwzględnienia konfiguracji.
Uruchomisz testy przykładów w Pythonie i odróżnisz rzeczywisty ruch MCP od
symulowanych odpowiedzi dostawcy.

## Wymagania wstępne

Ukończ lekcję [Pierwszy serwer w Pythonie](../../01-first-server/solution/python/README.md)
i przeczytaj [Moduł 02](../../../02-Security/README.md) przed przykładami
autoryzacji. Jeśli chcesz odświeżyć wiedzę o klientach, narzędziach i transportach, zobacz
[Podstawowe koncepcje](../../../01-CoreConcepts/README.md). Zacznij
od katalogu głównego repozytorium, mając aktywne środowisko wirtualne z lekcji o pierwszym serwerze. Uruchom
`python --version` aby potwierdzić, że interpreter działa.

## Jak działają testy

Element *fixture* przygotowuje test i sprząta po jego zakończeniu. Te elementy fixture uruchamiają
serwery na komputerze lokalnym i generują tymczasowe klucze podpisujące. Dostawca
modelu jest symulowany, a żądania do serwerów MCP są rzeczywiste. Nie potrzebujesz
konta w chmurze ani tokenu dostępu.

## Uruchom zestaw testów

### Krok 1: Zainstaluj pakiety testowe

W aktywnym środowisku uruchom:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Krok 2: Uruchom oba zestawy testów

Przekaż pytest oba katalogi, aby przetestować przykłady i kalkulator:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Pomyślne uruchomienie kończy się podsumowaniem pytest: `passed` łączną liczbą testów i brakiem błędów. Jeśli
pytest nie może zaimportować pakietu, użyj `python -m pip --version` aby sprawdzić
środowisko przed ponownym wykonaniem kroku 1. Jeśli test się nie powiedzie, ponownie wykonaj krok 2 z opcją
`-x` aby zatrzymać się przy pierwszym błędzie i zobaczyć nazwę testu.

## Zakres testów według katalogu głównego przykładu

Wszystkie poniższe ścieżki są względne względem `03-GettingStarted`. Terminologię dotyczącą tokenów wyjaśniają
(JWT i klucze publiczne używane do jego weryfikacji), zobacz
[Proste uwierzytelnianie](../../11-simple-auth/README.md).
MRTR oznacza [żądanie z wieloma rundami][mrtr]: czyli
serwer może poprosić klienta o dodatkowe dane wejściowe.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Katalog główny przykładu | Zakres testów |
| --- | --- |
| `01-first-server/solution/python` | Wykrywanie, oba narzędzia i szablon |
| `02-client/solution/python` | Klient uruchamiany spoza własnego katalogu; opcjonalne wyszukiwanie kodu przez stdio |
| `03-llm-client/solution/python` | Wynik narzędzia zwrócony do symulowanego modelu |
| `05-stdio-server/solution/python` | Cztery narzędzia i nieprawidłowe argumenty |
| `06-http-streaming/solution/python` | Postęp, routing i nagłówki HTTP |
| `10-advanced/code/python` | Definicje narzędzi, walidacja i klient |
| `11-simple-auth/code/basic/python` | Weryfikacja tokenów i `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Podpisywanie tokenów; bez serwera MCP |
| `11-simple-auth/solution/python` | Weryfikacja tokenów i `Admin.Write` |
| `16-foundry-toolbox/python` | Nagłówek Bearer, lista narzędzi i metadane zatwierdzeń testowane z lokalnym zamiennikiem; bez Azure |
| `samples/python` | Narzędzia kalkulatora, dzielenie przez zero i klient |

Niektóre przykłady korzystają ze wspólnych funkcji pomocniczych: oba przykłady uwierzytelniania używają tych samych
testów tokenów.
W kroku 2 uruchom obie ścieżki, aby sprawdzić zarówno wspólny kod, jak i
kalkulator. Zestaw testów kompiluje też fragmenty kodu Python z wybranych lekcji
i uruchamia offline przykład testowania oraz kalkulator Toolkit.

## Testy protokołu i bezpieczeństwa

Wykrywanie pozwala zapytać serwer, jakie funkcje obsługuje. Klienci przypinają `mode="2026-07-28"`,
wysyłają rzeczywiste `server/discover` z
`client.session.send_discover("2026-07-28")`weryfikują `DiscoverResult`i
przyjmują go. W tym SDK `session.discover()` samodzielnie zwraca syntetyczny
wynik z pamięci podręcznej zainstalowany przez tryb przypięty. Automatyczny powrót do starszej wersji oraz
wynik syntetyczny nie są dowodem obsługi nowoczesnego protokołu.
Pozostałe testy sprawdzają bezpośrednio komunikaty. Weryfikują typ wyniku,
możliwość ponownego użycia wyników, zachowanie tej samej kolejności kolejnych list narzędzi
oraz to, czy nieobsługiwana wersja zwraca `-32022`.
Testy sprawdzają narzędzia, zasoby i szablony zasobów. Te
serwery nie udostępniają promptów.

Testy HTTP wymagają żądań POST z pasującymi metadanymi wersji/metody/i nazwy, a także bez
starszej inicjalizacji, nagłówków sesji ani samodzielnego strumienia GET.
Testy autoryzacji odróżniają brakujące lub nieprawidłowe dane uwierzytelniające (401)
od danych bez uprawnień do wykonania operacji (403). Sprawdzają też
podpisy, wygaśnięcie oraz wystawcę i zamierzonego odbiorcę tokenu.
Testy MRTR używają [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), serwera
do testów elicitation, zamiast usuniętych przykładów Sampling. Sprawdzają
rzeczywiste wywołania stdio i HTTP, zatwierdzenie/odrzucenie/anulowanie, manipulowanie danymi, wygaśnięcie,
zmienione argumenty, odrzucanie kontynuacji między narzędziami i wywołującymi oraz
identyczne ponowne odtworzenie. Test uwierzytelnionego podmiotu nadal używa rzeczywistego weryfikatora JWT
z rozwiązania uwierzytelniania.

## Ograniczenia

Zestaw testów nie sprawdza rzeczywistego dostawcy modelu, logowania ani wdrożenia.
Fixture testowy przechowuje rekordy w pamięci; ponowne uruchomienie usuwa te dane.
Zapieczętowany stan nie zapobiega utworzeniu kolejnego rekordu przy identycznym ponownym odtworzeniu.
Zmiany w środowisku produkcyjnym wymagają trwałej idempotencji powiązanej z wywołującym oraz
autoryzacji dla każdej operacji. Fixture nie jest przykładem wdrożenia.

Więcej informacji: [oficjalne testowanie SDK](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
i [autoryzacja](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Sprawdź swoją wiedzę

Jeśli test klienta modelu przechodzi pomyślnie, jaką ścieżkę sprawdza? Symulowany model
może zażądać użycia narzędzia i otrzymać jego wynik za pośrednictwem rzeczywistego klienta i
serwera MCP. Test nie obejmuje Twojego aktywnego konta u dostawcy.

## Podsumowanie i następny krok

Możesz użyć lokalnych testów do sprawdzenia narzędzi, transportów i autoryzacji
bez wysyłania danych do dostawcy. Wróć do
[Testowanie i debugowanie](../../08-testing/README.md) i zaprojektuj własny test.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->