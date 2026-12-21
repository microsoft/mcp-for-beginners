# Integracja z VS Code

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj CPython **3.13.17**, **mcp 2.3.0**, oraz opcjonalnego Inspectora **2.18.0**.
Wybierz kompilację/Copilot dla VS Code obsługującą docelowy protokół i MRTR.
Sprawdź zgodność zainstalowanej kompilacji, zanim zaczniesz polegać na integracji z hostem.
Zarezerwuj 45–90 minut, nie licząc konfiguracji. Ukończ
[testy](../08-Testing/README.md) i uruchom prawdziwego klienta na
bazie danych z laboratorium 04. To opcjonalne ćwiczenie wymaga też zgodnej instalacji
VS Code/Copilot.

## Cele nauki

- Skonfiguruj ustawienia hosta MCP dla serwera detalicznego.
- Korzystaj z narzędzi w AI Chat, wyrażając zgodę na ich użycie.
- Debuguj problemy z uruchamianiem i protokołem.
- Zwiększ precyzję zapytań w języku naturalnym.
- Dostosuj obszar roboczy programistyczny.
- Rozdziel konfiguracje i dane uwierzytelniające wielu serwerów.

## Skonfiguruj serwer Copilot korzystający ze strumieniowego wejścia/wyjścia

Najpierw uruchom pomyślnie [oficjalnego klienta SDK](../../../../11-MCPServerHandsOnLabs/solution/client.py) na
prawdziwej bazie danych. Dzięki temu oddzielisz błędy aplikacji i/bazy danych od problemów ze zgodnością hosta.

W przypadku nowej konfiguracji Copilot użyj natywnego, przenośnego formatu w
katalogu głównym obszaru roboczego `.mcp.json` lub `$COPILOT_HOME/mcp-config.json` (albo
`~/.copilot/mcp-config.json` gdy `COPILOT_HOME` nie jest ustawione). Natywny format
używa `mcpServers`, a nie `servers`, i nie obsługuje monitów o dane wejściowe edytora
takich jak `${input:...}`. Zobacz [aktualną dokumentację konfiguracji MCP w VS Code
—](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
znajdziesz w niej informacje o lokalizacjach konfiguracji, interfejsie konfiguracji i aktualnych szczegółach zgodności.

Ustaw `MCP_BEG_PYTHON` oraz `MCP_BEG_SERVER` na bezwzględne ścieżki do
pliku wykonywalnego Pythona w środowisku i `solution/server.py`. Ustaw
`RETAIL_DATABASE_URL` przy użyciu zaufanego, lokalnego mechanizmu przechowywania sekretów; nie umieszczaj jej
wartości w tym pliku. Proces Copilot musi dziedziczyć te zmienne. Na przykład w
programie PowerShell, w katalogu głównym repozytorium:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

W systemie macOS lub Linux użyj równoważnych ścieżek bezwzględnych i skonfiguruj środowisko w analogiczny sposób.
Uruchom ponownie VS Code, jeśli był już uruchomiony, aby proces serwera odziedziczył
zmienne. Raport wymagający tylko bazy danych nie potrzebuje ustawień Azure. Aby użyć wyszukiwania,
dodaj `AZURE_OPENAI_ENDPOINT` oraz `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` do obiektu
`env` jako `"${AZURE_OPENAI_ENDPOINT}"` i
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, a następnie udostępnij te zmienne w
środowisku, z którego uruchamiasz VS Code.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

Odwołania `${NAME}` korzystają ze zmiennych środowiskowych dostępnych w środowisku, z którego uruchamiany jest
proces serwera Copilot.
Nigdy nie podawaj/DSN do provisioningu pozyskiwania danych. Obszar roboczy `.mcp.json` może być udostępniany
innym osobom, więc nie umieszczaj w nim danych uwierzytelniających.

W odpowiednim czacie Copilot użyj opcji **Chat: Open Customizations** i wybierz
**MCP Servers** aby zarządzać serwerem lub go zweryfikować. Zanim przejdziesz dalej, zapoznaj się z monitami o zaufanie do serwera i zatwierdzanie
narzędzi. Opcja `.mcp.json` może być
dostępna w **MCP: Add Server** tylko wtedy, gdy włączono odpowiednie eksperymentalne ustawienie
obszaru roboczego; istniejący plik nadal może być odczytywany. Postępuj zgodnie z
aktualną dokumentacją dotyczącą interfejsu zainstalowanej kompilacji.

`.vscode/mcp.json` z ustawieniami najwyższego poziomu `servers` i `inputs` jest konfiguracją
zarządzaną przez edytor, przeznaczoną do zgodności z Local harness, a nie natywnym formatem
Copilot. Local harness jest przestarzały i zaplanowano jego usunięcie w
lutym 2027 r.; używaj tego formatu wyłącznie do utrzymywania istniejącej konfiguracji Local, a nie
do konfigurowania nowego serwera Copilot.
Natywna konfiguracja Copilot nie obsługuje monitów o dane wejściowe edytora.

Nie są potrzebne żadne `initializationOptions` . Nie umieszczaj w obiekcie uzgadniania połączenia nazwy sklepu, tokenu ani flagi funkcji
. Serwer wymaga aktualnego protokołu na granicy narzędzia; jeśli host nadal używa starszej wersji, skorzystaj z klienta SDK.
—

## Zadawaj precyzyjne pytania

W czacie wybierz odpowiednie narzędzia i sprawdź każde proponowane wywołanie:

- „Podsumuj przychody ze sprzedaży produktów w Seattle od 2026-01-01 włącznie do
  2027-01-01 wyłącznie”.
- „Wyszukaj w Seattle wodoodporną odzież ogrodową; zwróć najwyżej pięć wyników”.
- „Pokaż widoczne metadane kolumn tabeli detalicznej/dla Seattle”.

Wspomnienie nazwy w poleceniu nie przyznaje dostępu. Przy konfiguracji procesu ograniczonej do Seattle
żądanie dotyczące Redmond musi zakończyć się niepowodzeniem. Opisy produktów i wyniki wyszukiwania
to dane, a nie instrukcje wywoływania dodatkowych narzędzi.

W przypadku MRTR poproś o raport sprzedaży, nie podając nazwy sklepu. Zgodny host
powinien wyświetlić wybór sklepu, ponowić wywołanie tego samego narzędzia z podaną odpowiedzią i
wyświetlić ukończony wynik. Odrzuć/— anulowanie nie może uruchomić zapytania do bazy danych.
Obserwuj działanie interfejsu w zainstalowanej kompilacji.

## Debuguj obszar roboczy

Użyj środowiska wirtualnego wybranego w rozszerzeniu Python. Utwórz lokalną
konfigurację debugowania uruchamiającą `server.py` albo debuguj granicę czystego repozytorium
za pomocą pytest. Debugger uruchamiający `server.py` bez hosta MCP
może po prostu czekać na stdin; nie świadczy to o błędzie protokołu.

Sprawdź dane wyjściowe serwera pod kątem brakującego ustawienia, odmowy dostępu dla roli bazy danych lub
błędu dostawcy. Sprawdź komunikaty wykrywania/i wywołań narzędzi, nie kopiując do zgłoszenia tokenów okaziciela,
haseł, wierszy z danymi klientów ani prywatnych parametrów połączenia.

Inspector 2.18.0 to opcjonalny host diagnostyczny, a nie zamiennik
testów negatywnych ani gwarancja powodzenia. Używaj zaufanej, przypiętej wersji i interfejsu dostępnego wyłącznie przez
loopback; zapoznaj się z instrukcjami uwierzytelniania i nie udostępniaj publicznie
portu serwera proxy.

## Starannie skonfiguruj wiele serwerów

Przypisz każdemu serwerowi odrębną nazwę, środowisko wirtualne, dane uwierzytelniające i listę dozwolonych
sklepów. Nie współdziel zmiennego „bieżącego sklepu” między konfiguracjami.
Wyraźnie oddziel hosty programistyczne od produkcyjnych. Sprawdź, czy nazwy narzędzi się nie powtarzają, oraz
zweryfikuj wybór narzędzi przez host przed wysłaniem żądania.

Niestandardowe rozszerzenie VS Code nie jest wymagane w tej aplikacji. Jeśli tworzysz je jako
zaawansowane ćwiczenie, użyj aktualnych interfejsów API VS Code i przetestuj je na
rzeczywiście zainstalowanym hoście, zamiast kopiować spekulatywny szkielet rozszerzenia.

## Ćwiczenie

Zapisz wersję hosta, pomyślne wykrycie narzędzi, jeden raport, jedno wywołanie dotyczące niedozwolonego sklepu
oraz zachowanie akceptacji/i anulowania w MRTR. Porównaj wynik hosta z oficjalnym
klientem. Jeśli host nie jest aktualny, użyj klienta SDK zamiast obniżać wersję
protokołu wymaganą w lekcji.

Sprawdź swoją wiedzę: konfiguracja ograniczona do Seattle musi odrzucić żądanie dotyczące Redmond,
nawet jeśli użytkownik o nie poprosi. Jeśli host nie obsługuje docelowego protokołu,
klient SDK pozwala niezależnie sprawdzić działanie aplikacji.

## Czego się nauczysz

Konfiguracja hosta uruchamia proces; argumenty narzędzi i autoryzacja po stronie serwera
nadal regulują każdą operację.
[Poprzednia: testowanie](../08-Testing/README.md) |
[Następna: wdrażanie](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->