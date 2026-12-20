# 📘 Rozwiązanie zadania: Rozszerzanie serwera Calculator MCP o narzędzie pierwiastka kwadratowego

Ta lekcja jest zgodna z [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ukończ [ćwiczenie Foundry Toolkit](../README.md) najpierw. Fragment Python
poniżej rozszerza serwer kalkulatora; nie jest kompletną aplikacją
dopóki nie dodasz bloku uruchomieniowego.

## Czego się nauczysz

Zarejestrować narzędzie do obliczania pierwiastka kwadratowego i obsługiwać liczby ujemne.

## Wymagania wstępne

Użyj Pythona 3.13.17 i środowiska opisanego w
[konfiguracji kalkulatora Python](../../samples/python/README.md).

## Przegląd
W tym zadaniu rozszerzysz serwer MCP kalkulatora, dodając nowe narzędzie do obliczania pierwiastka kwadratowego z liczby. Dzięki temu agent AI będzie mógł obsługiwać bardziej zaawansowane zapytania matematyczne, na przykład „Jaki jest pierwiastek kwadratowy z 16?” lub „Oblicz √49”, korzystając z poleceń w języku naturalnym.

## 🛠️ Implementacja narzędzia pierwiastka kwadratowego
Aby dodać tę funkcjonalność, zdefiniuj nową funkcję narzędzia w pliku server.py. Oto implementacja:

```python
"""
Sample MCP Calculator Server implementation in Python.

This module demonstrates how to create a simple MCP server with calculator tools
that can perform basic arithmetic operations (add, subtract, multiply, divide).
"""

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
import math

server = MCPServer("calculator")

@server.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together and return the result."""
    return a + b

@server.tool()
def subtract(a: float, b: float) -> float:
    """Subtract b from a and return the result."""
    return a - b

@server.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together and return the result."""
    return a * b

@server.tool()
def divide(a: float, b: float) -> float:
    """
    Divide a by b and return the result.

    Raises:
        ToolError: If b is zero
    """
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b

@server.tool()
def sqrt(a: float) -> float:
    """
    Return the square root of a.

    Raises:
        ToolError: If a is negative.
    """
    if a < 0:
        raise ToolError("Cannot compute the square root of a negative number.")
    return math.sqrt(a)
```

Aby uruchomić ten przykład jako serwer stdio, zapisz kod jako `server.py` i dodaj:

```python
if __name__ == "__main__":
    server.run()
```

Skorzystaj z [konfiguracji kalkulatora Python](../../samples/python/README.md) aby utworzyć
środowisko wirtualne i zainstalować przypiętą wersję SDK. Uruchom `python server.py` z
katalogu zawierającego plik. Program czeka na klienta MCP na standardowym
wejściu; nie otwiera strony internetowej.

## 🔍 Jak to działa

- **Zaimportuj moduł `math` moduł**: Do wykonywania operacji matematycznych wykraczających poza podstawowe działania arytmetyczne Python udostępnia wbudowany `math` moduł. Zawiera on różnorodne funkcje i stałe matematyczne. Importując go za pomocą `import math`, uzyskujesz dostęp do takich funkcji jak `math.sqrt()`, która oblicza pierwiastek kwadratowy z liczby.
- **Definicja funkcji**: Dekorator `@server.tool()` rejestruje funkcję `sqrt` jako narzędzie dostępne dla agenta AI.
- **Parametr wejściowy**: Funkcja przyjmuje jeden argument `a` typu `float`.
- **Obsługa błędów**: Jeśli `a` jest ujemna, funkcja zgłasza wyjątek `ToolError`
  zamiast wywoływać `math.sqrt()` z nieobsługiwaną wartością. Sprawdź wynik
  narzędzia w kliencie, aby zobaczyć, jak wyświetlany jest błąd.
- **Wartość zwracana**: Dla wartości nieujemnych funkcja zwraca pierwiastek kwadratowy z `a` za pomocą wbudowanej w Pythona metody `math.sqrt()` .

## 🔄 Ponowne uruchomienie serwera
Po dodaniu nowego narzędzia `sqrt` koniecznie uruchom ponownie serwer MCP, aby agent rozpoznał nową funkcjonalność i mógł z niej korzystać.

## 💬 Przykładowe polecenia do przetestowania nowego narzędzia
Oto przykładowe polecenia w języku naturalnym, których możesz użyć do przetestowania obliczania pierwiastka kwadratowego:

- „Jaki jest pierwiastek kwadratowy z 25?”
- „Oblicz pierwiastek kwadratowy z 81.”
- „Znajdź pierwiastek kwadratowy z 0.”
- „Jaki jest pierwiastek kwadratowy z 2,25?”

Agent może zdecydować się wywołać `sqrt`; sprawdź szczegóły wywołania narzędzia.
Na przykład, `sqrt(25)` zwraca `5.0`; dla ujemnej wartości wejściowej zgłaszany jest wyjątek `ToolError`.

## Rozwiązywanie problemów

Jeśli klient nie widzi `sqrt`, uruchom ponownie serwer po zapisaniu zmian
i sprawdź, czy klient uruchamia zaktualizowany `server.py`.

## Sprawdź swoją wiedzę

Co się stanie, jeśli `sqrt` otrzyma liczbę ujemną? Zgłosi wyjątek `ToolError`
zamiast zwrócić wartość liczbową.

## ✅ Podsumowanie
Po wykonaniu tego zadania udało Ci się:

- Rozszerzyć serwer MCP kalkulatora o nowe narzędzie `sqrt` .
- Umożliwić agentowi AI obliczanie pierwiastków kwadratowych na podstawie poleceń w języku naturalnym.
- Przećwiczyć dodawanie nowych narzędzi i ponowne uruchamianie serwera w celu zintegrowania dodatkowych funkcji.

Możesz dalej eksperymentować, dodając kolejne narzędzia matematyczne, takie jak potęgowanie lub funkcje logarytmiczne, aby rozszerzać możliwości swojego agenta!

## Co dalej

Wróć do [lekcji Foundry Toolkit](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->