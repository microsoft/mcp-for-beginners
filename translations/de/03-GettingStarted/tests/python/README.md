# Python-Beispiele aus Modul 03 überprüfen

Dieses Modul richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Verwende CPython **3.13.17** und das MCP Python SDK **2.3.0**.

## Das lernst du

Verwende diese optionale Referenz für Fortgeschrittene zusammen mit
[Testen und Debuggen](../../08-testing/README.md).
Sie ist Teil der für diese Lektion veranschlagten 45–90 Minuten, ohne Einrichtungszeit.
Du führst die Python-Beispielprüfungen aus und unterscheidest echten MCP-Datenverkehr von
simulierten Provider-Antworten.

## Voraussetzungen

Schließe den [Python first server](../../01-first-server/solution/python/README.md)
ab und lies [Modul 02](../../../02-Security/README.md) bevor du dich mit den Autorisierungs
beispielen befasst. Eine Auffrischung zu Clients, Tools und Transporten findest du unter
[Grundlegende Konzepte](../../../01-CoreConcepts/README.md). Beginne im Stammverzeichnis des Repositorys
mit aktivierter virtueller Umgebung aus der Lektion zum ersten Server. Führe
`python --version` aus, um den Interpreter zu überprüfen.

## So funktionieren die Prüfungen

Ein *Test-Fixture* bereitet einen Test vor und räumt danach auf. Diese Fixtures starten
Server auf dem lokalen Rechner und erzeugen temporäre Signaturschlüssel. Der Modell
Provider wird simuliert; Anfragen an die MCP-Server sind echt. Du benötigst
weder ein Cloud-Konto noch ein Zugriffstoken.

## Testsuite ausführen

### Schritt 1: Testpakete installieren

Führe in deiner aktiven Umgebung Folgendes aus:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Schritt 2: Beide Testsätze ausführen

Übergib pytest beide Verzeichnisse, damit du die Beispiele und den Taschenrechner prüfst:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Ein erfolgreicher Lauf endet mit pytests `passed` Anzahl der Tests und keinen Fehlern. Wenn
pytest ein Paket nicht importieren kann, verwende `python -m pip --version` um die
Umgebung zu prüfen, bevor du Schritt 1 wiederholst. Schlägt ein Test fehl, führe Schritt 2 erneut aus mit
`-x` damit beim ersten Fehler abgebrochen und dessen Name angezeigt wird.

## Abdeckung nach Beispielverzeichnis

Alle folgenden Pfade sind relativ zu `03-GettingStarted`. Eine Erklärung der Token-Terminologie zu
(JWT und den öffentlichen Schlüsseln, mit denen es überprüft wird), findest du unter
[Einfache Authentifizierung](../../11-simple-auth/README.md).
MRTR steht für [Anfrage mit mehreren Hin-und-Rückläufen][mrtr]: Der
Server kann seinen Client um weitere Eingaben bitten.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Beispielverzeichnis | Abdeckung |
| --- | --- |
| `01-first-server/solution/python` | Erkennung, beide Tools und eine Vorlage |
| `02-client/solution/python` | Client, der außerhalb seines eigenen Verzeichnisses gestartet wird; optionale Codeabfrage über stdio |
| `03-llm-client/solution/python` | Tool-Ergebnis, das an ein simuliertes Modell zurückgegeben wird |
| `05-stdio-server/solution/python` | Vier Tools und ungültige Argumente |
| `06-http-streaming/solution/python` | Fortschrittsmeldungen, Routing und HTTP-Header |
| `10-advanced/code/python` | Tooldefinitionen, Validierung und Client |
| `11-simple-auth/code/basic/python` | Tokenüberprüfung und `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Tokensignierung; kein MCP-Server |
| `11-simple-auth/solution/python` | Tokenüberprüfung und `Admin.Write` |
| `16-foundry-toolbox/python` | Bearer-Header, Toolauflistung und Genehmigungsmetadaten mit einem lokalen Ersatz; kein Azure |
| `samples/python` | Taschenrechner-Tools, Division durch null und Client |

Einige Beispiele verwenden gemeinsame Hilfsfunktionen: Die beiden Authentifizierungsbeispiele verwenden dieselben
Tokenprüfungen.
Führe in Schritt 2 beide Pfade aus, damit du sowohl den gemeinsam verwendeten Code als auch
den Taschenrechner testest. Die Testsuite kompiliert außerdem Python-Codeausschnitte aus ausgewählten Lektionen
und führt das Testbeispiel sowie den Toolkit-Taschenrechner offline aus.

## Protokoll- und Sicherheitsprüfungen

Bei der Erkennung fragt ein Client einen Server nach dessen unterstützten Funktionen. Clients pinnen `mode="2026-07-28"`,
senden ein echtes `server/discover` mit
`client.session.send_discover("2026-07-28")`, validieren `DiscoverResult`und
übernehmen es. In diesem SDK `session.discover()` allein liefert das synthetische,
im Pinning-Modus installierte, zwischengespeicherte Ergebnis zurück. Ein automatischer Fallback auf das ältere Protokoll und ein
synthetisches Ergebnis sind kein Beleg für Unterstützung des modernen Protokolls.
Andere Tests untersuchen die Nachrichten direkt. Sie prüfen den Ergebnistyp,
ob Ergebnisse wiederverwendet werden können, ob wiederholte Toollisten in derselben
Reihenfolge bleiben und ob eine nicht unterstützte Version zurückgibt `-32022`.
Die Tests prüfen die Tools, Ressourcen und Ressourcenvorlagen. Diese
Server stellen keine Prompts bereit.

HTTP-Prüfungen erfordern POST-Anfragen mit übereinstimmenden Angaben zu Version/Methode/Namensmetadaten und ohne
Initialisierung des älteren Protokolls, Sitzungsh Header oder eigenständigen GET-Stream.
Die Autorisierungstests unterscheiden fehlende oder ungültige Zugangsdaten (401)
von Zugangsdaten ohne Berechtigung für den Vorgang (403). Außerdem
prüfen sie Signaturen, Ablaufzeit sowie Aussteller und vorgesehenen Empfänger des Tokens.
Die MRTR-Tests verwenden [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), einen ausschließlich für Tests bestimmten
Elicitation-Server anstelle der entfernten Sampling-Beispiele. Sie prüfen
echte stdio- und HTTP-Aufrufe, Genehmigung,/Ablehnung,/Abbruch, Manipulation, Ablauf,
geänderte Argumente, die Ablehnung der Fortsetzung über Tool- und Aufrufergrenzen hinweg sowie
identische Wiederholungen. Der Test des authentifizierten Subjekts verwendet weiterhin den echten JWT
Verifier aus der Authentifizierungslösung.

## Einschränkungen

Die Testsuite prüft weder einen echten Modell-Provider noch Anmeldung oder Bereitstellung.
Das Test-Fixture speichert Datensätze im Arbeitsspeicher; nach einem Neustart gehen die Daten verloren.
Ein versiegelter Zustand verhindert nicht, dass eine identische Wiederholung einen weiteren
Datensatz erzeugt. Änderungen in der Produktion benötigen dauerhafte, an den Aufrufer gebundene Idempotenz und
Autorisierung pro Vorgang. Das Fixture ist kein Bereitstellungsbeispiel.

Weiterführende Informationen: [offizielle SDK-Tests](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
und [Autorisierung](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Verständnis überprüfen

Welchen Pfad hat ein erfolgreicher Modell-Client-Test geprüft? Das simulierte Modell
kann ein Tool anfordern und dessen Ergebnis über einen echten MCP-Client und
-Server erhalten. Dein echtes Provider-Konto wurde dabei nicht getestet.

## Zusammenfassung und nächster Schritt

Mit den lokalen Prüfungen kannst du Tools, Transporte und Autorisierung testen,
ohne Daten an einen Provider zu senden. Kehre zurück zu
[Testen und Debuggen](../../08-testing/README.md) , um eine eigene Prüfung zu entwerfen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->