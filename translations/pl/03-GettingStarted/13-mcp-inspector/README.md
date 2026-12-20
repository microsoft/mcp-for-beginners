# Debugowanie za pomocą MCP Inspector

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Początkujący. **Szacowany czas:** 30–45 minut, bez czasu na konfigurację.
**Wymagania wstępne:** [Twój pierwszy serwer](../01-first-server/README.md) oraz
[Streamable HTTP](../06-http-streaming/README.md).

**Ścieżka nauki:** [Poprzednia: Streamable HTTP](../06-http-streaming/README.md) |
[Następna: Zabezpieczenia MCP](../../02-Security/README.md).

> [!NOTE]
> Przykłady sieciowe w tym przewodniku korzystają z transportu **Streamable HTTP** i punktu końcowego serwera
> (`--transport http`) oraz `/mcp` . Starszy transport HTTP+SSE
> transport (`/sse` punkt końcowy) został uznany za przestarzały w specyfikacji MCP `2025-03-26`; używaj go
> `--transport sse` wyłącznie do testowania starszych serwerów, które nie zostały jeszcze zmigrowane.

Narzędzie **MCP Inspector** jest niezbędnym narzędziem do debugowania, które pozwala interaktywnie testować serwery MCP i rozwiązywać problemy z nimi bez potrzeby korzystania z pełnej aplikacji hostującej AI. Można o nim myśleć jak o „Postmanie dla MCP” — udostępnia wizualny interfejs do wysyłania żądań, przeglądania odpowiedzi i sprawdzania, jak zachowuje się serwer.

## Czego się nauczysz

Połączysz Inspector z serwerem, sprawdzisz jego narzędzia i odpowiedzi oraz wykorzystasz szczegóły błędów
do rozwiązywania problemów z żądaniami.

## Dlaczego warto używać MCP Inspector?

Podczas tworzenia serwerów MCP często napotkasz następujące problemy:

- **"Czy mój serwer w ogóle działa?"** — Inspector pokazuje stan połączenia
- **"Czy moje narzędzia zostały prawidłowo zarejestrowane?"** — Inspector wyświetla wszystkie dostępne narzędzia
- **"Jaki jest format odpowiedzi?"** — Inspector wyświetla pełne odpowiedzi JSON
- **"Dlaczego to narzędzie nie działa?"** — Inspector pokazuje szczegółowe komunikaty o błędach

## Wymagania wstępne

- Node.js 26.14.0 LTS (używany do sprawdzania w wierszu poleceń)
- npm (dołączony do Node.js)
- Serwer MCP do przetestowania (zobacz [Moduł 3.1 — Pierwszy serwer](../01-first-server/README.md))

## Instalacja

Wersja Inspector 2.17.0 jest objęta [ostrzeżeniem o zabezpieczeniach dotyczącym zależności](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Zamiast niej użyj poprawionej wersji 2.18.0.

Te polecenia wymagają dostępności Inspector 2.18.0 w Twoim rejestrze npm.
Jeśli rejestr nie może znaleźć tej wersji, skorzystaj z
[instrukcji kompilacji ze źródeł](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
jako alternatywy działającej wyłącznie w CLI, zamiast używać starszej wersji.

### Opcja 1: Uruchom za pomocą npx (Zalecane do szybkiego testowania)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Opcja 2: Zainstaluj globalnie

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Opcja 3: Dodaj do projektu

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Dodaj do `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Łączenie z serwerem

Wybierz generację protokołu **nowoczesny** w interfejsie. Polecenia CLI muszą zawierać
`--protocol-era modern`; w przypadku celu ad hoc domyślnie może być używana starsza wersja.
Opisana powyżej alternatywa kompilacji ze źródeł dotyczy CLI, a nie interfejsu WWW.

Aby uzyskać kompletny przykład lokalny, skorzystaj z przewodnika
[TypeScript: pierwszy serwer](../01-first-server/solution/typescript/README.md):
zainstaluj go i zbuduj, a następnie użyj polecenia CLI Inspector, aby wyświetlić `add`
narzędzie. Poniższe polecenia zawierają przykładowe ścieżki serwera; zastąp je ścieżkami
do własnego serwera.

### Serwery stdio (Proces lokalny)

W przypadku serwerów komunikujących się za pomocą standardowego wejścia/i wyjścia:

Inspector uruchamia serwer w minimalnym środowisku, więc zmienne powłoki
nie są automatycznie przekazywane. Używaj `-e` wyłącznie w przypadku wartości niebędących danymi wrażliwymi.
W przypadku serwerów wymagających poświadczeń używaj bezpiecznego mechanizmu
odpowiedniego dla Twojego środowiska, zamiast umieszczać sekrety w argumentach.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Argumenty polecenia mogą być widoczne na liście procesów i w historii powłoki. Nie
umieszczaj prawdziwych poświadczeń w wierszu poleceń.

### Serwery Streamable HTTP (Sieć)

W przypadku serwerów działających jako usługi HTTP:

1. Najpierw uruchom serwer:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Uruchom Inspector i połącz się:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Przegląd interfejsu Inspector

Poniższy diagram poglądowy przedstawia sesję Inspector; nie jest to
dokładny zrzut ekranu bieżącego interfejsu:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Testowanie narzędzi

### Wyświetlanie dostępnych narzędzi

Schemat wejściowy opisuje parametry akceptowane przez narzędzie.

1. Kliknij kartę **Narzędzia** tab
2. Inspector automatycznie wywołuje `tools/list`
3. Zobaczysz wszystkie zarejestrowane narzędzia wraz z:
   - nazwą narzędzia
   - opisem
   - schematem wejściowym (parametry)

### Wywoływanie narzędzia

1. Wybierz narzędzie z listy
2. Wypełnij wymagane parametry w formularzu
3. Kliknij **Uruchom narzędzie**
4. Wyświetl odpowiedź w panelu wyników

**Przykład: testowanie narzędzia kalkulatora**

To wynik poglądowy; dokładny tekst zależy od serwera.

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### Debugowanie błędów narzędzi

Gdy narzędzie nie działa, Inspector wyświetla:

Poniżej przedstawiono poglądowy błąd protokołu. Niektóre błędy narzędzi zamiast tego
zwracają wynik narzędzia zawierający `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Typowe kody błędów:
| Kod | Znaczenie |
|------|---------|
| -32700 | Błąd parsowania (nieprawidłowy JSON) |
| -32600 | Nieprawidłowe żądanie |
| -32601 | Nie znaleziono metody |
| -32602 | Nieprawidłowe parametry |
| -32603 | Błąd wewnętrzny |

---

## Testowanie zasobów

### Wyświetlanie zasobów

Identyfikator URI wskazuje zasób; jego typ MIME opisuje rodzaj zwracanej
zawartości, na przykład `application/json`.

1. Kliknij kartę **Zasoby** tab
2. Inspector wywołuje `resources/list`
3. Zobaczysz:
   - identyfikatory URI zasobów
   - nazwy i opisy
   - typy MIME

### Odczytywanie zasobu

1. Wybierz zasób
2. Kliknij **Odczytaj zasób**
3. Wyświetl zwróconą zawartość

**Wynik poglądowy:** Zasoby i ich zawartość na Twoim serwerze będą inne.

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## Testowanie promptów

### Wyświetlanie promptów

1. Kliknij kartę **Prompty** tab
2. Inspector wywołuje `prompts/list`
3. Wyświetl dostępne szablony promptów

### Pobieranie promptu

1. Wybierz prompt
2. Wypełnij wymagane argumenty
3. Kliknij **Pobierz prompt**
4. Wyświetl wyrenderowane wiadomości promptu

---

## Analiza dziennika wiadomości

Dziennik wiadomości pokazuje komunikaty protokołu MCP. `2026-07-28` nie ma
`initialize` uzgadniania, a żadne żądanie nie musi być wysłane jako pierwsze. Każdy serwer MUSI
implementować `server/discover`; klient MOŻE je wywołać albo MOŻE najpierw wysłać zwykłe
żądanie, ponieważ każde żądanie zawiera własną wersję i możliwości
w `_meta`.

Poniższe dwa zapisy to **przykłady dwóch prawidłowych kolejności**, a nie reguła
stosowana przez Inspector ani przez jakiegokolwiek innego klienta. Zostały skrócone: pominięto
wymagane metadane żądań i zawartość, aby ułatwić lekturę. W przypadku surowych żądań skorzystaj z pełnego
[ręcznego przykładu HTTP](../08-testing/README.md#manual-testing) dla surowych żądań.

**Przykład A: ten klient najpierw sprawdza możliwości.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Przykład B: ten klient pomija sprawdzanie możliwości.** `tools/list` to pierwsze nowoczesne
żądanie i kończy się powodzeniem:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

Krok `first-request-without-discovery` wspólnego
[zapisu komunikacji 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) sprawdza
Przykład B na rzeczywistym serwerze. Uruchom go za pomocą
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Na co zwrócić uwagę

- **Żądanie/Pary odpowiedzi**: Każde `→` powinno mieć odpowiadające mu `←`
- **Komunikaty o błędach**: Szukaj `"error"` w odpowiedziach
- **Czas**: Duże odstępy mogą wskazywać na problemy z wydajnością
- **Wersja protokołu**: Każde żądanie `_meta` deklaruje wersję serwera z `supportedVersions`; nieobsługiwana wersja powoduje zwrócenie błędu `-32022`

---

## Integracja z VS Code

Możesz uruchomić Inspector bezpośrednio z VS Code:

### Używanie launch.json

Otwórz zbudowany [przykładowy projekt TypeScript: pierwszy serwer](../01-first-server/solution/typescript/README.md)
jako obszar roboczy VS Code. Poniższe konfiguracje korzystają z jego
`build/index.js`; najpierw zbuduj przykład.

Najpierw wygeneruj nowy, losowy `MCP_INSPECTOR_API_TOKEN` w środowisku
używanym do uruchomienia VS Code. Na przykład w powłoce z dostępnym Node.js:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Uruchom VS Code z tego środowiska, aby jego zadania i konfiguracja uruchamiania
odziedziczyły tę samą wartość. Nie udostępniaj tokenu.

Dodaj do `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### Używanie zadań

Dodaj do `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

Zadanie i przeglądarka używają tego samego tokenu przekazanego przez środowisko. Zadanie wyłącza
własne okno przeglądarki Inspector; jego `endsPattern` oczekuje na komunikat o gotowości usługi WWW. Chroń token i lokalny adres URL.
Usługa WWW wysyła komunikat o gotowości. Chroń token i lokalny adres URL.

---

## Typowe scenariusze debugowania

### Scenariusz 1: Serwer nie chce się połączyć

**Objawy:** Inspector pokazuje „Rozłączono” lub zawiesza się na „Łączenie…”

**Lista kontrolna:**
1. ✅ Czy polecenie serwera jest prawidłowe?
2. ✅ Czy wszystkie zależności są zainstalowane?
3. ✅ Czy ścieżka serwera jest bezwzględna lub względna względem bieżącego katalogu?
4. ✅ Czy ustawiono wymagane zmienne środowiskowe?

**Kroki debugowania:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Scenariusz 2: Nie widać narzędzi

**Objawy:** Karta Narzędzia pokazuje pustą listę

**Możliwe przyczyny:**
1. Narzędzia nie zostały zarejestrowane podczas inicjalizacji serwera
2. Serwer uległ awarii po uruchomieniu
3. `tools/list` procedura obsługi zwracająca pustą tablicę

**Kroki debugowania:**
1. Sprawdź, czy dziennik wiadomości zawiera odpowiedź `tools/list` odpowiedź
2. Dodaj rejestrowanie do kodu rejestrującego narzędzia
3. Sprawdź, czy `@mcp.tool()` dekoratory są obecne (Python)

### Scenariusz 3: Narzędzie zwraca błąd

**Objawy:** Wywołanie narzędzia zwraca odpowiedź z błędem

**Podejście do debugowania:**
1. Uważnie przeczytaj komunikat o błędzie
2. Sprawdź, czy typy parametrów są zgodne ze schematem
3. Dodaj blok try/catch ze szczegółowymi komunikatami o błędach
4. Sprawdź dzienniki serwera pod kątem śladów stosu

**Przykład ulepszonej obsługi błędów:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Scenariusz 4: Zawartość zasobu jest pusta

**Objawy:** Zasób zostaje zwrócony, ale jego zawartość jest pusta lub ma wartość null

**Lista kontrolna:**
1. ✅ Ścieżka pliku lub identyfikator URI są prawidłowe
2. ✅ Serwer ma uprawnienia do odczytu zasobu
3. ✅ Zawartość zasobu jest prawidłowo zwracana

---

## Zaawansowane funkcje Inspector

### Niestandardowe nagłówki (HTTP i SSE)

Te polecenia używają przykładowego tokenu. Nie przekazuj prawdziwych poświadczeń w
wierszu poleceń, gdzie mogą zostać ujawnione innym procesom lub w historii powłoki.

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Ślady stosu dla błędów Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (lub `DEBUG`) powoduje, że Inspector drukuje pełne ślady stosu w razie błędu. Aby sprawdzić działanie serwera, zajrzyj do jego standardowego strumienia błędów, który Inspector pokazuje w interfejsie WWW, oraz do wiadomości w panelu historii.

### Rejestrowanie sesji

Inspector może eksportować dzienniki wiadomości do późniejszej analizy:
1. Kliknij **Eksportuj dziennik** w panelu wiadomości
2. Zapisz plik JSON
3. Przed udostępnieniem usuń z dziennika poświadczenia, tokeny, dane osobowe i inne
   informacje wrażliwe.

---

## Najlepsze praktyki

1. **Testuj wcześnie i często** — używaj Inspector podczas tworzenia, a nie tylko wtedy, gdy coś przestanie działać
2. **Zacznij od prostych rzeczy** — sprawdź podstawową łączność przed złożonymi wywołaniami narzędzi
3. **Sprawdź schemat** — wiele błędów wynika z niezgodności typów parametrów
4. **Czytaj komunikaty o błędach** — błędy MCP są zwykle opisowe
5. **Miej Inspector otwarty** — pomaga wykrywać problemy podczas pracy

---

## Podsumowanie

Inspector pomaga odkrywać i wywoływać funkcje serwera oraz analizować
odpowiedzi. W przykładach z tej lekcji używaj nowoczesnego trybu protokołu.

## Sprawdź swoją wiedzę

1. Co pokazuje Inspector podczas wyświetlania narzędzi?
2. Czy pomyślne lokalne wywołanie narzędzia dowodzi, że wdrożenie zdalne jest bezpieczne?

Lista narzędzi opisuje narzędzia dostępne na serwerze. Pomyślne wywołanie pomaga
sprawdzić działanie, ale nie potwierdza bezpieczeństwa zdalnego wdrożenia.

## Co dalej

Przejdź do [Zabezpieczenia MCP](../../02-Security/README.md). Następnie zapoznaj się z
[prostym uwierzytelnianiem](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), a także
[zabezpieczeniami Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
Potem wróć do [testowania](../08-testing/README.md) i
[wdrażania](../09-deployment/README.md).

---

## Dodatkowe materiały

- [Repozytorium MCP Inspector w serwisie GitHub](https://github.com/modelcontextprotocol/inspector)
- [Specyfikacja MCP — komunikaty protokołu](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Specyfikacja JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->