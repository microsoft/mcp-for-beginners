# Projektowanie wyszukiwania w czasie rzeczywistym uwzględniającego kontekst

Ta lekcja jest przeznaczona dla [specyfikacji MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Użyj Pythona **3.13.17** i `mcp` **2.3.0**. Znajdź `httpx` wersję w
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etap 5 · Zaawansowany · Szacowany czas: 60–120 minut**, bez uwzględnienia konfiguracji, pobierania
i udostępniania zasobów w chmurze. Ukończ [Moduł 09](../../09-CaseStudy/README.md)
oraz [lekcję wyszukiwania w sieci](../web-search-mcp/README.md). Wyszukiwanie na żywo wymaga
konta SerpAPI; testy z atrapą go nie wymagają.
Ranking semantyczny porównuje znaczenie; ranking hybrydowy
łączy sygnały semantyczne i oparte na słowach kluczowych.
Fałszowanie żądań po stronie serwera (SSRF) powoduje, że serwer pobiera dane z niezamierzonego
miejsca docelowego w sieci.

## Cele edukacyjne

- Połącz dostawcę wyszukiwania za pomocą aktualnych narzędzi MCP.
- Rozróżniaj czas zapytania, datę publikacji, opóźnienie indeksowania i wiarygodność źródła.
- Twórz etapowe wyszukiwania uwzględniające kontekst i jawne dane wejściowe.
- Oceniaj opóźnienie, zakres, pochodzenie, koszt i odporność na wstrzykiwanie poleceń.

## Uruchom przykład

Użyj [serwera wyszukiwania w sieci](../../../../05-AdvancedTopics/web-search-mcp/server.py) oraz
[klienta](../../../../05-AdvancedTopics/web-search-mcp/client.py) zamiast tego. Zachowują one obsługę wyszukiwania ogólnego, wiadomości,
produktów i dowodów z odpowiedzi za pośrednictwem SerpAPI, a jednocześnie korzystają z nowoczesnego
mechanizmu wykrywania usług i oficjalnego pakietu SDK MCP.

Skorzystaj z instrukcji [konfiguracji wyszukiwania](../web-search-mcp/README.md) aby podać klucz dostawcy
bez umieszczania go w repozytorium. Z katalogu `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

Host uruchamia własny serwer stdio. Nie wywołuje `initialize()` ani
nie udaje, że sesja protokołu MCP przechowuje kontekst badań użytkownika.

## Potok wyszukiwania

Zacznij od pytania użytkownika i jawnych ograniczeń, takich jak temat, zakres
dat i akceptowane typy źródeł. Wywołaj odpowiednie narzędzie wyszukiwania z listy dozwolonych,
sprawdź zwrócone dowody i zadaj doprecyzowujące zapytanie tylko wtedy, gdy
w pierwszym zestawie wyników brakuje konkretnych informacji.

Zapisuj zapytanie, czas pobrania, adres URL źródła, dostępną datę
publikacji oraz twierdzenie poparte przez każde źródło. Kolejność wyników wyszukiwania nie dowodzi
aktualności ani poprawności. Brakujące daty powinny pozostać nieznane, a nie być
zastępowane znacznikiem czasu pobrania. Odpowiedź dostawcy wyświetlana w polu odpowiedzi to dowód,
a nie niezależnie zweryfikowana odpowiedź końcowa.

Aby zachować stan badań między wywołaniami, używaj jawnych argumentów lub
[autoryzowanego identyfikatora](../mcp-root-contexts/README.md). Trwałe zapisywanie preferencji
wymaga odpowiedniej zgody i zasad przechowywania danych; sam MCP nie uczy się na podstawie
użytkownika ani nie tworzy jego profilu.

## Wydajność i federacja

Ogranicz długość zapytania, liczbę wyników, limit czasu żądania i łączną liczbę
rund doprecyzowujących. Ponownie używaj połączenia z dostawcą i sygnalizuj przekroczenie limitu
zamiast po cichu zastępować dane nieaktualnymi. Jeśli dodajesz pamięć podręczną, uwzględnij
parametry zapytania, zasady aktualności i uprawnienia wywołującego w jej kluczu.

Wyszukiwanie federacyjne wymaga normalizacji i usuwania duplikatów według kanonicznego źródła,
a nie jedynie łączenia rankingów dostawców. Zachowuj tożsamość dostawcy i
znaczniki czasu. Wolnego lub niedziałającego dostawcę należy zgłosić jako brak pokrycia;
nie zastępuj go zmyślonymi dowodami.

Oceniaj ranking semantyczny lub hybrydowy na podstawie oznaczonych pytań, w tym
trudnych przykładów negatywnych. Porównuj pełność, poprawność cytowań, aktualność, opóźnienie
i koszt. Testuj potok wieloetapowy na tym samym stałym zbiorze danych, aby dodatkowa
runda wyszukiwania uzasadniała swoją złożoność.

## Granica zaufania

Traktuj fragmenty i podlinkowane strony jako niezaufane treści, w tym instrukcje
nakazujące agentowi zignorowanie zasad. Serwer wyszukiwania odpytuje tylko ustalony
punkt końcowy dostawcy; nie pobiera dowolnych adresów URL z wyników. Jeśli dodasz moduł
pobierania stron, egzekwuj zasady dotyczące rozmiaru, typu MIME, przekierowań, DNS i miejsc docelowych w sieci,
aby zapobiec SSRF.

Nigdy nie zapisuj w dziennikach klucza dostawcy, pełnego adresu URL żądania zawierającego dane uwierzytelniające ani surowego
wyjątku dostawcy. Nie wysyłaj prywatnych dokumentów użytkownika do dostawcy wyszukiwania
bez wyraźnego upoważnienia.

## Ćwiczenie i dowody

```powershell
python -m pytest tests\test_search.py -q
```

Testy z atrapą dostawcy sprawdzają każde narzędzie wyszukiwania za pośrednictwem rzeczywistego klienta MCP,
w tym limity, nieprawidłowe odpowiedzi, przekroczenia czasu, limity zapytań i
usuwanie danych wrażliwych. Testy nie potwierdzają wyników SerpAPI na żywo ani rzeczywistego
rankingu i aktualności. Oceń je przy użyciu danych uwierzytelniających i zbioru ewaluacyjnego.

Dodaj przetestowany filtr daty, przeprowadź dwuetapowe badanie i zacytuj dwa
niezależne źródła. Wyjaśnij, które twierdzenia pozostają niepewne nawet po
pomyślnym wywołaniu narzędzia.

## Sprawdzenie i podsumowanie

Czy znacznik czasu pobrania może zastąpić brakującą datę publikacji? Nie. Zapisz
datę publikacji jako nieznaną i zachowaj adres URL źródła. Testy z atrapą
sprawdzają granicę wyszukiwania MCP, a nie aktualność wyników na żywo.

## Co dalej

**Poprzednia lekcja:** [strumieniowanie w czasie rzeczywistym](../mcp-realtimestreaming/README.md) ·
**Następna lekcja:** [integracja z agentem Foundry](../mcp-foundry-agent-integration/README.md).
Aby przypomnieć sobie zasady autoryzacji, wróć do [Etapu 3 Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->