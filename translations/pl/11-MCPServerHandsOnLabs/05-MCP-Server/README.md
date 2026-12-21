# Implementacja serwera MCP

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj CPythona **3.13.17**, **mcp 2.3.0**, oraz opcjonalnie Inspector **2.18.0**.
Współdzielony [kod źródłowy](../../../../11-MCPServerHandsOnLabs/solution/server.py) korzysta z oficjalnego SDK i jego
wysokopoziomowej `MCPServer` klasy.
Zarezerwuj 45–90 minut, nie licząc czasu na konfigurację. Ukończ [lab 04](../04-Database/README.md)
i skonfiguruj ograniczone uprawnienia logowania do bazy danych, aby uruchomić prawdziwego klienta. Do
testów protokołu w trybie offline wystarczy [konfiguracja lokalna](../solution/README.md#run-without-external-services).

## Cele nauki

- Zbuduj uporządkowany serwer MCP z użyciem aktualnego oficjalnego SDK.
- Zintegruj pulę połączeń i jawne obsługiwanie błędów.
- Utwórz narzędzia do introspekcji schematu i wykonywania zapytań.
- Ogranicz kontekst RLS do pojedynczej operacji.
- Dodaj kontrole stanu i obserwowalność.
- Testuj lokalnie i połącz się ze zgodnym hostem VS Code.

## Poznaj główne punkty składania

Fabryka [serwera](../../../../11-MCPServerHandsOnLabs/solution/server.py) przyjmuje `Repository`,
`Embedder`oraz `Principal`. Rejestruje pięć narzędzi w stałej kolejności.
Kod produkcyjny `main` tworzy te zależności w ramach cyklu życia SDK;
testy wstrzykują zewnętrzne granice, ale nadal korzystają z prawdziwego routera SDK.

Dwa kluczowe importy, skopiowane z przetestowanego kodu źródłowego, to:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` ma zakres pojedynczego żądania. Udostępnia bieżące metadane protokołu i
odpowiedzi wejściowe MRTR. Nie jest miejscem do przechowywania wyboru użytkownika/magazynu do wykorzystania w przyszłych
wywołaniach, a jego pomocnicze funkcje wysyłania powiadomień o logach protokołu są przestarzałe od
2026-07-28; zapisuj logi za pomocą modułu Pythona `logging` do stderr zamiast tego.

`dependencies` w [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) otwiera i zamyka pulę asyncpg, poświadczenie Entra oraz klienta HTTP. Uruchomienie odrzuca role superużytkownika i
role czasu wykonania. Postępuj zgodnie z
`BYPASSRLS` lab 04 [, aby upewnić się, że](../04-Database/README.md) rola jest również rolą niebędącą właścicielem i ma tylko zamierzone uprawnienia.
Odkryj możliwości przed wywołaniem narzędzi

## Uruchom

client.py [, a nie starszą sekwencję inicjalizacji.](../../../../11-MCPServerHandsOnLabs/solution/client.py)Korzysta z
i jawnie wysyła `Client(..., mode="2026-07-28")` przed
`client.session.send_discover("2026-07-28")` Weryfikuje odpowiedź za pomocą `client.call_tool`.
, przyjmuje `types.DiscoverResult.model_validate`ten wynik i sprawdza, czy
jest `client.session.protocol_version` W SDK 2.3.0 tryb stały wstępnie ładuje syntetyczne informacje o możliwościach: samo wywołanie `2026-07-28`.
może zwrócić tę pamięć podręczną bez kontaktowania się z
`client.session.discover()` serwerem. Jawne wysłanie żądania potwierdza rzeczywistą obsługę po stronie serwera.
SDK tworzy zarezerwowane metadane dla każdego żądania i serializuje pola Pythona

do nazw protokołu. Pomyślne odpowiedzi przesyłane przez sieć zawierają
snake_case ; odpowiedzi MRTR zawierają
`resultType: "complete"`Nieobsługiwane wersje kończą się błędem `resultType: "input_required"`.
, co potwierdza test komunikacji sieciowej. `-32022`Nie dodawaj opcji inicjalizacji sesji połączenia. Argumenty magazynu i daty

należą do każdego żądania. Aplikacja celowo używa stdio na potrzeby lokalnego ćwiczenia;/zdalny Streamable HTTP wymaga osobnej
granicy autoryzacji
Uruchom aplikację
[Najpierw ukończ](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## konfigurację

i przygotuj bazę danych. [Uruchom z](../solution/README.md) , po dostarczeniu zaufanych wartości środowiskowych:
To uruchamia serwer jako proces potomny, odkrywa jego możliwości i wysyła żądanie raportu dla Seattle za `solution`. Przy syntetycznych danych początkowych

```powershell
.\.venv\Scripts\python.exe client.py
```

raport zawiera kurtkę przeciwdeszczową, dwie sztuki i przychód w wysokości
. Błędy powodują, że `[2026-01-01, 2027-01-01)`klient kończy działanie zamiast wyświetlać pusty „pomyślny” wynik.
Aby umożliwić innemu hostowi uruchomienie procesu, skonfiguruj go tak, by uruchamiał `"160.00"`z użyciem tego samego środowiska wirtualnego. Nie wypisuj ręcznie banerów ani diagnostyki
na stdout; transport stdio zarządza stdout. Logowanie korzysta ze stderr.

Sprawdź stan i błędy `server.py`
autoryzuje magazyn i sprawdza bazę danych tą samą ścieżką ograniczoną do transakcji co narzędzia danych. Nie jest to publiczny, nieuwierzytelniony
punkt administracyjny.

## zwraca metadane tabeli

`health(store_id)` kolumn
widocznych dla ograniczonej roli, a nie zawartość rekordów klientów.
Uruchom testy protokołu w trybie offline przed połączeniem z usługami zewnętrznymi: `schema(store_id)` Testy wykonują każde narzędzie przez oficjalny routing SDK i niezależnie sprawdzają surowy/protokół stdio. Nie potwierdzają gotowości działającej bazy danych.
Przećwicz

Prześledź dekorator

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

, schemat, walidację argumentów, sprawdzenie tożsamości podmiotu, wywołanie repozytorium i serializowany wynik. Z
, uruchom

## istniejący test nieprawidłowego żądania:

Sprawdź przypadek zakresu dat i upewnij się, że test weryfikuje brak wywołań zależności. `sales_summary` Porównaj błąd narzędzia z błędem protokołu dotyczącym nieobsługiwanej wersji.
Sprawdź swoją wiedzę: nieprawidłowy zakres dat jest błędem narzędzia; nieobsługiwana `solution`wersja protokołu zostaje odrzucona na granicy protokołu z
Czego się nauczyłeś

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

SDK zapewnia mechanizmy protokołu; kod aplikacji zapewnia ograniczone
operacje i autoryzację.

Poprzednia: projekt bazy danych
Następna: tworzenie narzędzi. `-32022`.

## Współdzielony

kod źródłowy
korzysta z oficjalnego SDK i jego [Poprzednia: projekt bazy danych](../04-Database/README.md) |
[Następna: tworzenie narzędzi](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->