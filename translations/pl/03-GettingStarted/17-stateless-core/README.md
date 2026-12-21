# Bezstanowe żądania i jawne uchwyty

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utwórz koszyk na serwerze A, a następnie dodaj dokument na serwerze B. Zwykła
brama round-robin przełącza żądania bez routingu z przyklejeniem do serwera. Koszyk to
dane aplikacji, a nie sesja protokołu.

## Cele nauki

- Wykryj serwer przez STDIO i wybierz obsługiwaną wersję protokołu.
- Wysyłaj niezależne metadane żądania i odpowiadające im nagłówki routingu HTTP.
- Przekazuj między wywołaniami uchwyt utworzony przez serwer i autoryzuj każde jego użycie.
- Zastąp Roots argumentem dokumentu z listy dozwolonych.
- Obserwuj `resultType`, prywatne wskazówki dotyczące pamięci podręcznej i błędy wersji w transmisji.

## Wymagania wstępne

Ukończ [swój pierwszy serwer](../01-first-server/README.md) oraz
[swojego pierwszego klienta](../02-client/README.md). Wybierz jedną lokalną implementację:

| Język | Środowisko uruchomieniowe | Przypięta wersja SDK | Instrukcje |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Rozwiązanie w Pythonie](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Pakiety modułowe 2.4.0; adapter Node 2.1.2 | [Rozwiązanie w TypeScript](solution/typescript/README.md) |
| C# | SDK .NET 10.0.404, `net10.0` | `ModelContextProtocol` oraz integracja z ASP.NET Core 2.4.1 | [Rozwiązanie w# C](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (nowoczesne API) | [Rozwiązanie w Javie](solution/java/README.md) |
| Rust | Rust 1.100.1, edycja 2024 | `rmcp` 3.12.1 | [Rozwiązanie w Rust](solution/rust/README.md) |

Nie są wymagane zasoby chmurowe, API modelu ani prywatne dane uwierzytelniające. Pierwsze
stabilne wydania SDK obsługujące te funkcje opisano w
[tabeli minimalnych obsługiwanych wersji](../../working/mcp-2026-07-28-migration.md#sdk-support).
Te przykłady przypinają nowsze wersje docelowe repozytorium, zamiast obniżać je do tych
minimalnych wersji. Wszystkie pięć serwerów przechodzi te same `test_protocol.py` oraz
`test_transcript.py` testy transmisji. Porty w Javie i Ruście obejmują tylko podstawową
wymianę: wykrywanie, metadane każdego żądania `_meta`, `-32022`, uporządkowane `tools/list`,
oraz uchwyt koszyka. Pliki README opisują funkcje, których nie uwzględniono.

## Uruchom ćwiczenie

W wybranym folderze rozwiązania wykonaj polecenia konfiguracyjne. Najpierw uruchom klienta:
uruchamia on prawdziwy serwer STDIO i sprawdza wykrywanie, zamiast zakładać, że przypięta
wersja pakietu gwarantuje zgodność. W trybie HTTP uruchom serwer w jednym terminalu
i uruchom klienta z `--url http://127.0.0.1:8017/mcp` w drugim.

Program HTTP uruchamia dwa niezależne odbiorniki MCP i bramę w jednym
procesie. Oba odbiorniki korzystają ze współdzielonego, ograniczonego rozmiarem magazynu aplikacji. Program wyświetla:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Klient tworzy koszyk i przekazuje jego nieprzewidywalny `basket_id` do
`add_document` przy użyciu `document: "guide"`. Wynik zawiera `guide`; Python wyświetla również
informację, że `Created on A; continued on B` (kolejność można odwrócić).
Testy protokołu sprawdzają, czy utworzenie i kontynuacja docierają do różnych
replik w każdym języku.

Każde żądanie HTTP zawiera `Mcp-Method`, `MCP-Protocol-Version`, a w przypadku
`tools/call`, `Mcp-Name`. Brama zachowuje te nagłówki; SDK sprawdza
je względem obwiedni JSON-RPC. Metadane zawierają wersję protokołu, możliwości klienta
oraz informacje o kliencie przy **każdym** wywołaniu.

## Istotne ograniczenia

> [!WARNING]
> Publiczne ciągi znaków `Bearer local-alice` oraz `Bearer local-bob` są przykładowymi
> tożsamościami, a nie mechanizmem uwierzytelniania do zastosowań produkcyjnych. Każdy lokalny użytkownik, który je zna, może
> podszyć się pod dowolną z tych tożsamości. Wszystkie odbiorniki są powiązane z interfejsem loopback, ograniczają nagłówek Host
> i akceptują wyłącznie nagłówki `http` Origin dla `localhost` lub `127.0.0.1`.
> . Puste, nieprawidłowe i inne nagłówki Origin są odrzucane. Nie udostępniaj tych
> punktów końcowych ani nie tuneluj do nich ruchu.

Granica procesu STDIO zapewnia stałą tożsamość `local-process`.
. Ani `clientInfo` , ani argument narzędzia nie ustanawia tożsamości. Nieznane
poświadczenie testowe HTTP jest odrzucane przed przekazaniem żądania do procedury obsługi SDK.

Koszyk należy do jego twórcy, wygasa po pięciu minutach i zawiera wyłącznie
klucze dokumentów z listy dozwolonych. Inna tożsamość nie może go użyć. Traktuj
`basket_id` jak kwit odbioru, a nie klucz do cudzego koszyka: wskazuje on
serwerowi, o który koszyk chodzi, ale nie dowodzi, że możesz go użyć. Serwer
przy każdym wywołaniu sprawdza tożsamość wywołującego względem właściciela koszyka.
`../private.txt`
nie jest ścieżką do otwarcia pliku, lecz nieznanym kluczem. Ponowne dodanie nie tworzy
duplikatów. Magazyn przechowuje najwyżej 100 aktywnych koszyków i jest usuwany po ponownym uruchomieniu.

To **nie** jest przykład trwałego przechowywania rozproszonego: oddzielne procesy
wymagałyby współdzielonej bazy danych z atomową autoryzacją i aktualizacjami. Tworzenie uchwytu
nie jest idempotentne; nie ponawiaj go bez zastanowienia po niepewnej odpowiedzi.

## Obserwuj zgodność, buforowanie i błędy

Zwykłe wyniki zawierają `resultType: "complete"`. Wyniki/wykrywania ujawniają wskazówki SDK dotyczące pamięci podręcznej; w tym ćwiczeniu listy narzędzi mają
wskazówki buforowania SDK; to ćwiczenie pozostawia listy narzędzi z wartością `ttlMs: 0`,
`cacheScope: "private"`. Nie implementuje pamięci podręcznej ani nie gwarantuje izolacji trafień
w pamięci podręcznej. Nigdy nie udostępniaj danych z pamięci podręcznej dotyczących konkretnego wywołującego tylko dlatego, że nazwa metody
jest taka sama.

Testy wysyłają nieobsługiwaną wersję w nowym procesie STDIO i oczekują
`-32022`, a następnie demonstrują prawidłowe żądanie HTTP po odrzuceniu wersji.
Klient w Pythonie dodatkowo demonstruje bezpośrednio ten mechanizm odzyskiwania tylko do odczytu.
Automatyczna negocjacja TypeScript dopuszcza tylko `2026-07-28`; C# przypina tę wersję.
Żadna implementacja nie przechodzi po cichu do starszego uzgadniania.

Te same testy sprawdzają stabilną kolejność narzędzi, brakujące metadane (`-32602`),
oraz niezgodne nazwane nagłówki (`-32020`), prywatność właściciela, niedozwolone klucze dokumentów
, wielokrotne dodawanie i metadane HTTP rzeczywistych klientów SDK. Przezroczysty
rejestrator testowy przekazuje żądania do prawdziwych serwerów SDK; nie
zastępuje serwera MCP atrapą. Oddzielne żądania dzielone na fragmenty trafiają bezpośrednio
do bramy, z pominięciem rejestratora. Podczas buforowania żądania brama
TypeScript usuwa przychodzące nagłówki ramkowania, aby `fetch` ramkować kolejne przeskoki.

## Inspector i pochodzenie kodu źródłowego

Użyj poleceń Inspector 2.18.0 z pliku README danego języka. Jawnie wybierz tryb
nowoczesny: domyślnie Inspector używa trybu starszego. `tools/list` powinno pokazywać
`create_basket` oraz `add_document`; `tools/call create_basket` zwraca uchwyt.
Polecenie Inspector uruchamia nowy proces STDIO, więc uchwyt nie przetrwa
między oddzielnymi wywołaniami CLI. Do tego przepływu użyj klienta SDK lub testów.

Źródła potwierdzające użyte API:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` oraz
  `src/mcp/server/mcpserver/server.py`
  ([wydanie](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([kod źródłowy](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([kod źródłowy](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Zobacz [zasady wersjonowania](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
oraz [rejestr przestarzałych funkcji](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Zapisane przebiegi i ograniczenia opisano w [raporcie migracji](../../working/mcp-2026-07-28-migration.md).

## Co dalej

Kontynuuj, poznając [dane wejściowe użytkownika w wielu rundach](../18-multi-round-trip/README.md),
wróć do [ścieżki nauki modułu](../README.md#your-learning-path), albo zapoznaj się z
[klientami bezpośrednio korzystającymi z dostawcy](../03-llm-client/README.md) w celu integracji z modelem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->