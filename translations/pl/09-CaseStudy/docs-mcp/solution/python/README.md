# Wyszukiwanie dokumentacji i plany nauki z MCP

Użyj oficjalnego pakietu MCP SDK dla Pythona, aby wyszukiwać dokumentację i tworzyć
tygodniowy plan nauki. Oba scenariusze wiersza poleceń działają domyślnie z rzeczywistym lokalnym
serwerem MCP, bez danych uwierzytelniających i dostępu do sieci po instalacji.
Te same klienty obsługują zdalne punkty końcowe Streamable HTTP.

Ta lekcja dotyczy [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

To rozwiązanie obsługuje [przypadek dokumentacji](../../README.md), czyli
ćwiczenie na poziomie średniozaawansowanym, którego wykonanie zajmuje 45–90 minut, nie licząc konfiguracji. Najpierw ukończ
wprowadzenie do [klienta](../../../../03-GettingStarted/02-client/README.md)
. Klient wysyła zapytanie o wyszukiwanie, a lokalny serwer udostępnia niewielki,
starannie dobrany zestaw materiałów. Poniższy przewodnik łączy się z lokalnym serwerem
przez Streamable HTTP za pomocą `--server`. Bez `--server` (lub z
`--server demo`), klient uruchamia lokalny serwer i komunikuje się za pośrednictwem
standardowego wejścia i wyjścia (stdio) .

## Wymagania wstępne i instalacja

Użyj Pythona w wersji 3.10 lub nowszej. Ten przykład przetestowano z Pythonem 3.13.17 i
`mcp==2.3.0`. W tym katalogu:

```shell
python -m venv .venv
```

Aktywuj środowisko:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Nie jest wymagany żaden model Azure OpenAI, poświadczenia Azure ani płatne wdrożenie.

## Uruchamianie serwera działającego offline

W tym katalogu uruchom demonstracyjną aplikację na interfejsie loopback w aktywowanym terminalu:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Pozostaw ją uruchomioną na czas ćwiczeń, a polecenia klienta poniżej wykonuj w
drugim aktywowanym terminalu w tym samym katalogu. Po zakończeniu zatrzymaj serwer, naciskając Ctrl+C.
Interfejs loopback akceptuje połączenia tylko z Twojego komputera; ta demonstracja
nie ma uwierzytelniania i nie jest wdrożeniem produkcyjnym.

## Scenariusz 1: wyszukiwanie dokumentacji

Uruchom wyszukiwanie interaktywne:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Wpisz `Azure Functions`, `Key Vault`, lub `MCP`; wpisz `exit` lub `quit` , aby zakończyć.
Aby wykonać pojedyncze zapytanie w powtarzalny sposób:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Serwer `demo_server.py` udostępnia narzędzie `microsoft_docs_search` przy użyciu
`MCPServer`. Przeszukuje ono niewielki, starannie dobrany zestaw materiałów i oznacza
każdą odpowiedź `OFFLINE DEMO`; nie udaje pobierania aktualnych treści z Learn.
W przypadku niedopasowanego tematu wyświetlany jest wyraźny komunikat „Brak pasujących lokalnych materiałów referencyjnych”.
W przypadku polecenia z pojedynczym zapytaniem oczekuj `MCP 2026-07-28: server discovery verified.`
oraz `OFFLINE DEMO` wyniku zawierającego adres URL omówienia usługi Azure Functions.

## Scenariusz 2: generowanie planu nauki

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Pomiń argumenty, aby interaktywnie podać temat i czas trwania. Czas trwania jest
ograniczony do 1–12 tygodni, aby ograniczyć liczbę zdalnych żądań. Klient wyszukuje
podstawy w pierwszym tygodniu, samouczki w tygodniach pośrednich i przegląd projektu/w
ostatnim tygodniu. Plan na jeden tydzień rozpoczyna się od podstaw.

Wynik zawiera sekcję dla każdego tygodnia oraz treść dokumentacji zwróconą przez narzędzie,
w tym wszelkie źródłowe adresy URL. Jest to deterministyczny plan oparty na wyszukiwaniu, **a nie**
odpowiedź wygenerowana przez LLM ani zweryfikowany program przygotowujący do certyfikacji. Wyniki mogą się pokrywać
między tygodniami; demonstracja offline celowo zawiera tylko kilka materiałów. Sprawdź
źródła i dostosuj ćwiczenia do swoich celów nauki.
W przypadku powyższego polecenia sprawdź, czy pojawia się `# Study plan: Azure Functions` oraz sekcje
`## Week 1` do `## Week 4`. Wartość zero tygodni zostaje odrzucona przed nawiązaniem połączenia.

## Rozwiązywanie problemów

- **`No module named mcp`:** Aktywuj środowisko wirtualne i ponownie wykonaj powyższe
  polecenia instalacji, używając tego samego `python` interpretera.
- **Aktywacja jest zablokowana w PowerShell:** Uruchom bezpośrednio
  interpreter środowiska wirtualnego za pomocą `-m pip` podczas instalacji oraz w poleceniach serwera
  i klienta powyżej, zastępując `python` przez `.\.venv\Scripts\python.exe`.
- **Brak pasujących lokalnych materiałów referencyjnych:** Spróbuj `Azure Functions`, `Key Vault`, lub `MCP`.
  Demonstracja offline nie przeszukuje dowolnych tematów.
- **Nie można odnaleźć zdalnego serwera:** Sprawdź adres URL oraz obsługiwaną przez dostawcę wersję.
  Używaj `--legacy-server` celowo wyłącznie w przypadku starszego punktu końcowego; nie
  potwierdza to obsługi bieżącego protokołu.
- **Brakuje narzędzia wyszukiwania:** Upewnij się, że wybrany serwer udostępnia
  `microsoft_docs_search`; nie każdy serwer MCP oferuje to narzędzie.
- **Przekroczono limit czasu lokalnego wykrywania stdio:** W systemie Windows z Pythonem 3.13.14 i
  `mcp==2.3.0`, domyślna demonstracja przekroczyła limit czasu podczas `server/discover` w jednym
  środowisku. Ustawienie `$env:PYTHONUNBUFFERED = "1"` w PowerShell pozwoliło
  na pomyślne wykonanie niektórych wywołań stdio w tym środowisku, ale nie wyeliminowało wszystkich
  przekroczeń limitu czasu. Jeśli wywołanie nadal się nie powiedzie, użyj [serwera HTTP na interfejsie loopback](#start-the-offline-server) zamiast tego
  . Wyniki mogą się różnić w innych konfiguracjach.

## Nowoczesne serwery zdalne

Wybierz własny nowoczesny punkt końcowy za pomocą `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Powyższy [serwer działający offline](#start-the-offline-server) to jeden z przykładów. Pozostaw go
powiązanego z interfejsem loopback; nie ma uwierzytelniania.

Klient jawnie używa **MCP 2026-07-28** . Przesyła `server/discover`,
weryfikuje wynik serwera dotyczący `supportedVersions`, przyjmuje ten wynik, wyświetla listę narzędzi, a następnie
wywołuje `microsoft_docs_search`. Sam tryb daty SDK może lokalnie zainicjować wykrywanie, dlatego jawne
jest ważne podczas sprawdzania serwera. `send_discover` ma znaczenie podczas sprawdzania serwera.
Nie ma nowoczesnego `initialize` uzgadniania. SDK przekazuje metadane dla każdego żądania
oraz nagłówki routingu HTTP, w tym `Mcp-Method` i `Mcp-Name` w przypadku wywołań narzędzi.

Odrzucone wykrywanie kończy się niezerowym kodem procesu. Klient nigdy nie
przechodzi automatycznie na starszą wersję. Treść tekstowa nie jest traktowana jako JSON; wyniki zawierające wyłącznie dane strukturalne
są serializowane, a błędy narzędzi, puste wyniki i nieobsługiwana zawartość nietekstowa
są jawnie zgłaszane jako błędy, zamiast prowadzić do utworzenia pozornie poprawnego planu nauki.

## Microsoft Learn: jawna zgodność ze starszym protokołem

Dnia **3 grudnia 2026 r.**, rzeczywiste żądanie SDK do
`https://learn.microsoft.com/api/mcp` zwróciło
`Method 'server/discover' is not available.` Wyszukiwanie na żywo i plan na dwa tygodnie
powiodły się wyłącznie przy jawnej zgodności ze starszym protokołem, uzgadniając **2025-06-18**.
Nie dowodzi to, że usługa zewnętrzna obsługuje MCP 2026-07-28.

Obserwacje [z 5 grudnia dotyczące komunikacji sieciowej](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
zachowują nowoczesny błąd wykrywania oraz osobny katalog/uzgodniony podczas uzgadniania starszego protokołu
. Ponownie zaobserwowano wersję 2025-06-18, bez wywoływania jakiegokolwiek narzędzia. Te datowane
zapisy uzupełniają obserwację z 3 grudnia, ale jej nie zastępują.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Są to wywołania sieciowe tylko do odczytu. `--legacy-server` wypisuje faktycznie uzgodnioną
wersję na stderr i wymaga jawnie wybranego punktu końcowego. Używaj go tylko wtedy, gdy
zamierzasz przetestować starszy serwer zewnętrzny, a nie potwierdzać obsługę nowoczesnej wersji.
Gdy dostawca dokona aktualizacji, usuń flagę i ponownie przeprowadź rygorystyczne sprawdzanie wykrywania.
Do tych zapytań do Learn nie jest potrzebny klucz API ani konto Azure.

## Powtarzalna walidacja offline

W katalogu głównym repozytorium, po zainstalowaniu wymagań tego przykładu:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Testy uruchamiają rzeczywiste instancje `MCPServer` , używają zainstalowanego `Client`i
wstrzykują wyłącznie dane wyjściowe dostawcy dokumentacji. Testy HTTP sprawdzają żądania rzeczywiście
wysłane przez interfejs loopback: wykrywanie, listowanie narzędzi, wywoływanie/narzędzi, metadane wersji,
`Mcp-Method`, `Mcp-Name`oraz brak uzgadniania inicjalizacyjnego lub nagłówka sesji.
Testują także podprocesy CLI, domyślny tryb stdio, treść tygodniową, limity danych wejściowych i przekazywanie błędów. Nie łączą się z usługami w chmurze.
Nie łączą się z usługami w chmurze.

Testy offline nie potwierdzają, że VS Code, uwierzytelnieni dostawcy ani
wdrożenia chmurowe innych firm obsługują docelową wersję.

## Scenariusz 3: dokumentacja w edytorze

Informacje o natywnej konfiguracji Copilot znajdziesz w `mcpServers` przykładzie w
[przewodniku po edytorze](../scenario3/README.md). Towarzyszący mu
[plik konfiguracyjny](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) używa formatu zarządzanego przez edytor `servers`
wyłącznie w celu zachowania zgodności z istniejącym lokalnym środowiskiem testowym; nie używaj go jako
głównego katalogu obszaru roboczego `.mcp.json`. VS Code samodzielnie obsługuje zgodność protokołu, dlatego
sama konfiguracja nie potwierdza obsługi docelowej wersji.

## Źródła

- [Oficjalne SDK dla Pythona w wersji v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Implementacja klienta](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Implementacja wykrywania sesji](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [Wersjonowanie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Serwer MCP Microsoft Learn](https://github.com/MicrosoftDocs/mcp)

## Co dalej

Wróć do [studium przypadku](../../README.md#check-your-understanding) , aby porównać
wyszukiwanie lokalne i zdalne, albo wypróbuj opcjonalną gałąź [VS Code](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->