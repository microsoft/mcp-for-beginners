# Tworzenie narzędzi

Ta lekcja jest zgodna ze [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj CPythona **3.13.17**, **mcp 2.3.0**, oraz opcjonalnego Inspector **2.18.0**.
Wszystkie narzędzia znajdują się w [kanonicznym serwerze](../../../../11-MCPServerHandsOnLabs/solution/server.py); nie składaj
drugiej aplikacji z niekompletnych fragmentów.
Przeznacz 45–90 minut, nie licząc czasu na konfigurację. Ukończ
[implementację serwera](../05-MCP-Server/README.md) i zainstaluj
[wymagania testowe](../solution/README.md#run-without-external-services).

## Cele nauki

- Projektuj narzędzia z walidowanymi parametrami.
- Implementuj dostęp do bazy danych odporny na iniekcje SQL.
- Udostępniaj przydatne informacje o schemacie.
- Twórz niestandardowe analizy sprzedaży.
- Jawnie sygnalizuj błędy i nie zastępuj ich zmyślonymi danymi.
- Ograniczaj zakres pracy narzędzi i mierz wydajność.

## Wybierz wąski kontrakt

| Narzędzie | Wymagane argumenty biznesowe | Wynik |
| --- | --- | --- |
| `health` | `store_id` | Gotowość bazy danych |
| `schema` | `store_id` | Widoczna tabela sprzedaży/metadane kolumn |
| `sales_summary` | `start`, `end`; `store_id` dostarczone lub wybrane przez MRTR | Zagregowane przychody z 50 najlepiej sprzedających się produktów |
| `search_products` | `store_id`, `query`; opcjonalne ograniczone `limit`, `mode` | Semantyczne lub hybrydowe dopasowania produktów |
| `recommend_products` | `store_id`, dodatnie `product_id`; opcjonalne ograniczone `limit` | Podobne autoryzowane produkty, z wyłączeniem produktu bazowego |

Daty określają przedział półotwarty `[start, end)` trwający maksymalnie 366 dni. Tekst wyszukiwania
ma długość od 1 do 1000 znaków; limit wyników wynosi od 1 do 50. Identyfikatory sklepów mają
ograniczony format, ale **lista dozwolonych wartości podmiotu**, a nie ten format, przyznaje dostęp.

Adnotacje narzędzi tylko do odczytu pomagają hostom podejmować decyzje. Nie wymuszają
uprawnień. Wymuszają je autoryzacja, transakcje tylko do odczytu, uprawnienia wyłącznie SELECT, RLS
oraz parametryzacja.

## Zastąp dowolne zapytania SQL nazwanymi zapytaniami

Aplikacja obsługuje wykrywanie schematu i analizę przychodów za pomocą jawnych
operacji. Model nie może przesyłać SQL, wybierać roli
połączenia, bezpośrednio ustawiać kontekstu RLS ani podawać dowolnych identyfikatorów.

Sprawdź `SALES_SQL` i `SEARCH_SQL` w pliku [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Identyfikatory sklepów, daty, wektory, tekst i limity są przekazywane jako wartości wiązane. Lista blokowanych słów kluczowych
ani sprawdzanie ciągu „tylko SELECT” nie są parserem SQL ani granicą bezpieczeństwa.

Aby dodać nowy raport, określ jego parametry biznesowe, napisz stałe zapytanie,
ogranicz zakres złączeń danych najemcy i przetestuj autoryzację oraz wiązanie parametrów SQL przed zarejestrowaniem
narzędzia. Jeśli identyfikatory muszą się zmieniać, mapuj niewielki jawny typ wyliczeniowy na stałe fragmenty
SQL; symbole zastępcze wiążą wartości, a nie składnię SQL.

## Postępuj zgodnie z przepływem MRTR

Wywołaj `sales_summary` z datami, ale bez sklepu:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

To obiekt parametrów wywołania narzędzia, a nie kompletny surowy komunikat JSON-RPC.
SDK dodaje bieżące metadane żądania.

Serwer zwraca `input_required` z `inputRequests.store` wpisem, którego
metoda to `elicitation/create` i którego `params.requestedSchema` jest obiektem
schematu. Zgodny klient zbiera wybór, a następnie ponawia wywołanie tego samego narzędzia
i argumentów z `inputResponses`. Nieprzezroczyste `requestState` odeślij bez zmian, jeśli
zwróciło je SDK.

Procedura obsługi używa `ctx.input_responses` i `types.ElicitResult` w Pythonie,
a nie zgadywanych atrybutów w stylu camelCase używanych w protokole. Obsługuje akceptację,/odrzucenie/anulowanie,
weryfikuje wybraną wartość i ponownie sprawdza autoryzację przed wykonaniem zapytania. Żadne operacje na bazie danych
nie są wykonywane w turze z pytaniem ani po anulowaniu.

Obecny przepływ nie wymaga uchwytu kontynuacji po stronie aplikacji: daty pozostają
jawne, a odpowiedź dotycząca sklepu nie jest uprawnieniem. Nie ufaj ponownie odtwarzanym ani
niezamówionym odpowiedziom wejściowym jako autoryzacji. Jeśli kolejne ćwiczenie doda działania wymagające
zatwierdzenia, powiąż stan zatwierdzenia/z uwierzytelnionym wywołującym i
dokładnym działaniem; ten przykład wyboru sklepu nie stanowi zatwierdzenia działań powodujących skutki uboczne.

## Zwracaj fakty i przydatne błędy

Raport używa `CallToolResult` z czytelną dla człowieka treścią i
`structured_content`. Inne narzędzia zwracają słowniki, które SDK opakowuje w
bieżące wyniki. Odmowa dostępu do sklepu, nieprawidłowy zakres, brak osadzenia lub błąd zależności
to błąd, a nie pomyślny pusty wynik zastępczy.

Wyszukiwanie nie zwraca po cichu wyników słów kluczowych, jeśli usługa osadzania zawiedzie.
Uwidocznij błąd, aby host mógł go wyjaśnić, ponowić próbę zgodnie z jawną
ograniczoną polityką albo wybrać inne narzędzie. Nie ujawniaj modelowi odpowiedzi dostawcy ani
szczegółów połączenia z bazą danych.

## Sprawdź w praktyce

W katalogu `solution`, uruchom testy MRTR i walidacji:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Porównaj wywołania z brakującym sklepem, anulowanym wyborem sklepu i nieautoryzowanym sklepem w
[kodzie testu](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Potwierdź,
że wybór Redmond przez użytkownika z uprawnieniami wyłącznie do Seattle nie powoduje dostępu ani do
repozytorium, ani do dostawcy.

Zaprojektuj ograniczony raport stanów magazynowych, używając istniejącej kolumny zapasów produktu.
Określ kontrakt autoryzacji i wyników, zanim go dodasz. Zmierz
czas zapytania na rzeczywistych danych, zamiast traktować czasy z małych testów offline jako wyniki
testów obciążeniowych.

Sprawdź, czy rozumiesz: żądanie wskazania sklepu przez MRTR dostarcza dane wejściowe,
a nie uprawnienia. Serwer musi autoryzować wybrany sklep przed uzyskaniem dostępu
do repozytorium lub dostawcy.

## Czego się nauczyłeś

Dobre narzędzia udostępniają operacje biznesowe, a nie surowe uprawnienia.
[Poprzednia: implementacja serwera](../05-MCP-Server/README.md) |
[Następna: wyszukiwanie semantyczne](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->