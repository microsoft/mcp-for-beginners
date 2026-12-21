# Przykłady samodzielnych klientów MCP

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Te samodzielne przykłady uzupełniają [samouczek klienta](./README.md).
Wybierz język, aby zobaczyć, jak klient wykrywa serwer i wywołuje jego narzędzia.
Przykłady nie oferują tych samych operacji.

## Czego się nauczysz

Rozpoznawać transport, uruchamiać klienta i sprawdzać wyniki jego narzędzi.

## Wymagania wstępne

Ukończ lekcje [pierwszy serwer](../01-first-server/README.md) oraz
[pierwszy klient](./README.md) Zainstaluj środowisko uruchomieniowe języka i
zależności wymienione dla wybranego przykładu. Java łączy się z już
uruchomionym serwerem; pozostałe przykłady uruchamiają serwer przez standardowe wejście i
wyjście (stdio).

## Dostępni klienci

### 1. Klient Java (`client_example_java.java`)

- **Transport**: Streamable HTTP
- **Serwer docelowy**: `http://127.0.0.1:8080/mcp`
- **Funkcje**:
  - Nowoczesne wykrywanie i możliwości serwera
  - Wyświetlanie listy narzędzi
  - Operacje kalkulatora (dodawanie, odejmowanie, mnożenie, dzielenie, pomoc)
  - Wyświetla wyniki działania narzędzi

**Uruchamianie:**

Plik deklaruje `SDKClient` i używa oficjalnego, nowoczesnego pakietu Java SDK 2.2.0.
Uruchom pierwszy serwer Java, a następnie skompiluj tę samodzielną kopię za pomocą Java 25
i Maven 3.9.16 z tego katalogu. Ten przykład programu PowerShell używa tymczasowego
katalogu wyjściowego, nie zastępując źródła rozwiązania:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Po zakończeniu usuń ten konkretny katalog tymczasowy.
Dane wyjściowe zawierają dostępne narzędzia oraz wyniki operacji
kalkulatora i narzędzia pomocy.

### 2. C# Klient (`client_example_csharp.cs`)

- **Transport**: stdio (Standardowe wejście/Wyjście)
- **Serwer docelowy**: Skompilowany pierwszy serwer .NET, uruchamiany za pomocą `dotnet`
- **Funkcje**:
  - Automatyczne uruchamianie serwera za pomocą transportu stdio
  - Wyświetlanie listy narzędzi
  - Narzędzie `add` narzędzie (SDK języka C# udostępnia metodę `Add` jako `add`)
  - Wyodrębnianie wyników tekstowych z `CallToolResult`

**Uruchamianie:** użyj .NET SDK 10.0.404. Z tego katalogu skompiluj serwer,
a następnie utwórz projekt konsolowy obok przykładu:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Lista narzędzi i `Add 5 + 3 = Sum 8` pojawią się w danych wyjściowych.
Wybierz nowy `csharp-example` katalog, aby nie nadpisać istniejących plików.

### 3. Klient TypeScript (`client_example_typescript.ts`)

- **Transport**: stdio (Standardowe wejście/Wyjście)
- **Serwer docelowy**: Serwer TypeScript z `01-first-server/solution/typescript`
- **Funkcje**:
  - Wyświetlanie listy narzędzi i narzędzia `add` narzędzie
  - Wyświetlanie listy szablonów zasobów i ich odczyt `greeting://World`
  - Wyświetlanie listy promptów i `review-code` prompt
  - Zamyka połączenie, aby proces się zakończył

**Uruchamianie:** z Node.js 26.14.0; klient uruchamia serwer za pomocą
`node build/index.js`, dlatego uruchom go z projektu TypeScript pierwszego serwera.
Sprawdź, czy `src/client_example_typescript.ts` nie istnieje, zanim skopiujesz:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Dane wyjściowe zawierają `Add 5 + 3 = 8`, zasób powitalny i prompt przeglądu.
Kopia pozostaje w `src` katalogu projektu pierwszego serwera.

### 4. Klient Python (`client_example_python.py`)

- **Transport**: stdio (Standardowe wejście/Wyjście)  
- **Serwer docelowy**: Serwer Python z `01-first-server/solution/python`
- **Funkcje**:
  - Asynchroniczny/wzorzec await dla operacji
  - Wykrywanie narzędzi oraz narzędzia `add` i `subtract` narzędzia
  - Wyświetlanie listy szablonów zasobów i ich odczyt `greeting://World`

**Uruchamianie:** z tego katalogu użyj CPython 3.13.17 i środowiska wirtualnego
z zainstalowanym pakietem MCP Python SDK. Zobacz
[przewodnik po pierwszym serwerze Python](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Dane wyjściowe zawierają listę narzędzi, wyniki dodawania i odejmowania oraz powitanie.
Dokładna reprezentacja wyników strukturalnych zależy od SDK.

## Najważniejsze różnice między implementacjami

| Język | Transport | Uruchamianie serwera | Wykonanie | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | Zewnętrzne | Synchroniczne | Java MCP SDK |
| C# | stdio | Automatyczne | Asynchroniczne/await | .NET MCP SDK |
| TypeScript | stdio | Automatyczne | Asynchroniczne/await | Node MCP SDK |
| Python | stdio | Automatyczne | AsyncIO | Python MCP SDK |

## Sprawdź swoją wiedzę

Który przykład wymaga osobnego uruchomienia serwera? Klient Java; klienci
korzystający ze stdio uruchamiają swoje serwery.

## Podsumowanie

Ci klienci pokazują wykrywanie i wywoływanie narzędzi za pomocą HTTP lub stdio.

## Co dalej

Przejdź do [lekcji o kliencie LLM](../03-llm-client/README.md).

## Rozwiązywanie problemów

### Częste problemy

1. **Odmowa połączenia**: W przypadku Java sprawdź serwer i punkt końcowy.
2. **Nie znaleziono modułu**: Zainstaluj wymagany pakiet MCP SDK dla swojego języka
3. **Brak uprawnień**: Sprawdź uprawnienia do plików dla transportu stdio
4. **Nie znaleziono narzędzia**: Sprawdź, czy serwer implementuje oczekiwane narzędzia

### Wskazówki dotyczące debugowania

1. **Włącz szczegółowe rejestrowanie** w swoim MCP SDK
2. **Sprawdź dzienniki serwera** pod kątem komunikatów o błędach
3. **Sprawdź, czy nazwy i sygnatury narzędzi** są zgodne po stronie klienta i serwera
4. **Najpierw przetestuj za pomocą MCP Inspector** aby sprawdzić działanie serwera

## Powiązana dokumentacja

- [Główny samouczek klienta](./README.md)
- [Przykłady serwerów MCP](../01-first-server/README.md)
- [MCP z integracją LLM](../03-llm-client/README.md)
- [Oficjalna dokumentacja MCP](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->