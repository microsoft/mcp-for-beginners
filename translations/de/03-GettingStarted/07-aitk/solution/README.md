# 📘 Aufgabenlösung: Deinen Calculator-MCP-Server um ein Quadratwurzel-Tool erweitern

Diese Lektion basiert auf der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Schließe zuerst die [Übung des Foundry Toolkit](../README.md) ab. Das folgende Python-
Fragment erweitert einen Rechner-Server; es ist keine vollständige Anwendung
bis du einen Startblock hinzufügst.

## Das lernst du

Ein Quadratwurzel-Tool registrieren und negative Eingaben behandeln.

## Voraussetzungen

Verwende Python 3.13.17 und die in der
[Einrichtung des Python-Rechners](../../samples/python/README.md).

## Überblick
In dieser Aufgabe hast du deinen Calculator-MCP-Server um ein neues Tool erweitert, das die Quadratwurzel einer Zahl berechnet. Damit kann dein KI-Agent mithilfe natürlichsprachiger Eingaben auch anspruchsvollere mathematische Fragen beantworten, etwa „Was ist die Quadratwurzel von 16?“ oder „Berechne √49“.

## 🛠️ Das Quadratwurzel-Tool implementieren
Um diese Funktionalität hinzuzufügen, hast du in deiner Datei server.py eine neue Tool-Funktion definiert. Hier ist die Implementierung:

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

Um dieses Beispiel als stdio-Server auszuführen, speichere den Code unter `server.py` und füge Folgendes hinzu:

```python
if __name__ == "__main__":
    server.run()
```

Verwende die [Einrichtung des Python-Rechners](../../samples/python/README.md) um eine
virtuelle Umgebung zu erstellen und das festgelegte SDK zu installieren. Starte `python server.py` im
Verzeichnis, das deine Datei enthält. Es wartet über die Standard-
eingabe auf einen MCP-Client; es öffnet keine Webseite.

## 🔍 So funktioniert es

- **Importiere das `math` Modul**: Für mathematische Operationen, die über die Grundrechenarten hinausgehen, stellt Python das integrierte `math` Modul bereit. Dieses Modul umfasst eine Vielzahl mathematischer Funktionen und Konstanten. Durch den Import mit `import math`erhältst du Zugriff auf Funktionen wie `math.sqrt()`die die Quadratwurzel einer Zahl berechnet.
- **Funktionsdefinition**: Der `@server.tool()` -Decorator registriert die `sqrt` Funktion als ein Tool, auf das dein KI-Agent zugreifen kann.
- **Eingabeparameter**: Die Funktion akzeptiert ein einzelnes Argument `a` vom Typ `float`.
- **Fehlerbehandlung**: Wenn `a` negativ ist, löst die Funktion einen `ToolError`
  aus, anstatt `math.sqrt()` mit einem nicht unterstützten Wert aufzurufen. Überprüfe das
  Tool-Ergebnis in deinem Client, um zu sehen, wie der Fehler dargestellt wird.
- **Rückgabewert**: Bei nicht negativen Eingaben gibt die Funktion die Quadratwurzel von `a` mithilfe der integrierten Python- `math.sqrt()` Methode zurück.

## 🔄 Server neu starten
Nachdem du das neue `sqrt` Tool hinzugefügt hast, musst du unbedingt deinen MCP-Server neu starten, damit der Agent die neu hinzugefügte Funktionalität erkennt und nutzen kann.

## 💬 Beispielprompts zum Testen des neuen Tools
Hier sind einige natürlichsprachige Prompts, mit denen du die Quadratwurzelfunktion testen kannst:

- „Was ist die Quadratwurzel von 25?“
- „Berechne die Quadratwurzel von 81.“
- „Finde die Quadratwurzel von 0.“
- „Was ist die Quadratwurzel von 2,25?“

Der Agent kann sich dafür entscheiden, `sqrt`aufzurufen; prüfe die Details des Tool-Aufrufs, um dies zu überprüfen.
Zum Beispiel `sqrt(25)` gibt `5.0`zurück; bei einer negativen Eingabe wird `ToolError`.

## Fehlerbehebung

Wenn der Client `sqrt`nicht erkennt, starte den Server nach dem Speichern deiner Änderungen neu
und vergewissere dich, dass der Client die aktualisierte `server.py`.

## Teste dein Verständnis

Was passiert, wenn `sqrt` eine negative Zahl erhält? Es löst `ToolError`
aus, statt ein numerisches Ergebnis zurückzugeben.

## ✅ Zusammenfassung
Mit dieser Aufgabe hast du:

- deinen Calculator-MCP-Server um ein neues `sqrt` Tool erweitert.
- Deinen KI-Agenten in die Lage versetzt, Quadratwurzeln mithilfe natürlichsprachiger Prompts zu berechnen.
- Geübt, neue Tools hinzuzufügen und den Server neu zu starten, um weitere Funktionen zu integrieren.

Experimentiere ruhig weiter und füge weitere mathematische Tools hinzu, etwa für Potenzierung oder logarithmische Funktionen, um die Fähigkeiten deines Agenten weiter auszubauen!

## Wie geht es weiter?

Kehre zur [Foundry-Toolkit-Lektion](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->