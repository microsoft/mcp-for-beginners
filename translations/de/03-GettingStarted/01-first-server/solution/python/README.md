# Erster MCP-Server in Python

Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Erstelle einen lokalen Server, der Rechenwerkzeuge und eine Begrüßungsressource bereitstellt.
Der Server verwendet die Standardein- und -ausgabe (stdio) um strukturierte
JSON-RPC-Nachrichten mit einem Client auszutauschen.

## Das lernst du

Starte einen stdio-Server und verbinde einen Client mit seinen Tools und seiner Ressource.

## Voraussetzungen

Verwende CPython **3.13.17** und das offizielle Python-SDK **mcp==2.3.0**.

## Einrichten und ausführen

Erstelle und aktiviere in diesem Verzeichnis eine virtuelle Umgebung:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Unter macOS oder Linux aktivierst du sie mit `source .venv/bin/activate` stattdessen.
Der Server wartet in stdin auf JSON-RPC-Nachrichten; ein inaktives Terminal ist zu erwarten.
Drücke Strg+C, um ihn zu beenden. Um den Beispielclient auszuprobieren, öffne ein zweites Terminal,
aktiviere dieselbe virtuelle Umgebung und führe den folgenden Befehl in diesem Verzeichnis aus:

```sh
python ../../../02-client/client_example_python.py
```

Der Client startet einen eigenen Server, sucht ihn, ruft `add` und `subtract`,
auf und liest `greeting://World`. Seine Ausgabe umfasst Ergebnisse `8` und `6` sowie die
Begrüßung `Hello, World!`. Der Serverpfad wird unabhängig von deinem
aktuellen Verzeichnis aufgelöst. Beende den ersten Server separat, wenn du fertig bist.

## Was du lernst

`MCPServer` leitet Tool-Schemas aus Typhinweisen ab und registriert eine dynamische
Ressourcenvorlage. Ein Schema beschreibt die erwarteten Eingaben eines Tools; eine Ressourcenvorlage
enthält eine Variable, zum Beispiel `{name}` in `greeting://{name}`. Ein Typ
hinweis, wie `a: int`, gibt den erwarteten Python-Werttyp an. Das SDK übernimmt
die Erkennung, Anforderungsmetadaten (Informationen, die eine Anfrage begleiten)und Fehler.
Ein benutzerdefinierter Protokoll-Stream-Adapter oder ein Initialisierungs-Handshake ist nicht erforderlich.

Folge im Stammverzeichnis des Repositorys den
[gemeinsamen Python-Testanweisungen](../../../tests/python/README.md).
Sie testen den tatsächlichen stdio-Server, beide Tools, die Ressourcenvorlage,
ungültige Argumente, deterministische Listen, Cache-Hinweise und nicht unterstützte Versionen.

Quellcodevorlage: [den ersten Schritten des offiziellen SDK](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Fehlerbehebung

Wenn der Client `mcp`nicht importieren kann, aktiviere die Umgebung, in der du
die Abhängigkeiten installiert hast. Wenn der Server inaktiv zu sein scheint, ist das zu erwarten, bis ein Client
eine Anfrage über stdio sendet.

## Überprüfe dein Verständnis

Benötigt der Beispielclient den Server, den du im ersten Terminal gestartet hast?
Nein. Er startet seinen eigenen Serverprozess.

## Zusammenfassung

Der Server stellt über stdio Rechenwerkzeuge und eine Begrüßungsressource bereit.

## Wie geht es weiter?

Fahre fort mit [deinem ersten Client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->