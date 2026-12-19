# Content-Safety-Rechner

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Verwenden Sie Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 und
LangChain4j 1.24.1. Der MCP-Client wählt ausdrücklich `2026-07-28`, ohne
auf ein Legacy-Fallback zurückzugreifen.

Dies ist ein fortgeschrittener optionaler Zweig der
[praktischen Implementierungslektion](../../../README.md), für den ohne Einrichtung, Downloads und Cloud-Bereitstellung schätzungsweise 60–120
Minuten benötigt werden. Sie sollten mit Java, dem Ausführen eines HTTP-MCP-Servers und Umgebungsvariablen
vertraut sein.
Für die Offline-Tests werden keine Azure-Ressourcen benötigt; für die Webübung benötigen Sie ein Microsoft
Foundry-Modell-Deployment, eine Azure-Content-Safety-Ressource und einen laufenden
Rechner-Server. Für Cloud-Dienste können Gebühren anfallen.

Sie verfolgen eine Eingabe durch Prüfung, Modell und Rechner-Tool und
ermitteln, welche Prüfungen Authentifizierung oder Autorisierung nicht ersetzen.
LangChain4j ist eine Java-Bibliothek, die das Modell mit dem MCP-Client verbindet. Ein
Endpunkt ist die Adresse, über die die Anwendung einen Dienst erreicht. Ein Modell-
Deployment ist ein Modell, das an einem Dienstendpunkt verfügbar gemacht wurde.

## Systemarchitektur

Dieses Projekt veranschaulicht eine Webanwendung, die Eingabeaufforderungen von Benutzern auf Sicherheit prüft, bevor sie über das Model Context Protocol an einen Rechnerdienst weitergeleitet werden (MCP).

![Sequenzdiagramm mit der Prüfung von Eingabeaufforderungen, Rechneraufrufen und der Prüfung von Antworten.](../../../../../../translated_images/de/plant.b079fed84e945b7c.webp)

Der Schritt „Warnung anzeigen“ im Diagramm ist bei einer unsicheren Antwort unvollständig:
Die angezeigte Sicherheitsanalyse enthält auch den markierten Antworttext.

### Funktionsweise

1. **Benutzereingabe**: Der Benutzer gibt in der Weboberfläche eine Berechnungsaufforderung ein
2. **Content-Safety-Prüfung (der Eingabe)**: Die Eingabeaufforderung wird von der Azure-Content-Safety-API analysiert
3. **Sicherheitsentscheidung (zur Eingabe)**:
   - Wenn der Inhalt sicher ist (der Schweregrad < in allen Kategorien unter 2 liegt), wird er an den Rechner weitergeleitet
   - Wenn die Eingabe als potenziell schädlich eingestuft wird, wird der Vorgang abgebrochen und eine Warnung zurückgegeben
4. **Rechnerintegration**: Sichere Inhalte werden von LangChain4j verarbeitet, das mit dem MCP-Rechner-Server kommuniziert
5. **Content-Safety-Prüfung (der Ausgabe)**: Die Antwort des Bots wird von der Azure-Content-Safety-API analysiert
6. **Sicherheitsentscheidung (zur Ausgabe)**:
   - Wenn die Antwort des Bots sicher ist, wird sie dem Benutzer angezeigt
   - Wenn die Antwort des Bots als potenziell schädlich eingestuft wird, zeigt das Antwortfeld
     eine Warnung an, aber die angezeigte Sicherheitsanalyse enthält weiterhin den
     markierten Antworttext
7. **Antwort**: Ergebnisse (wenn sicher) werden dem Benutzer zusammen mit beiden Sicherheitsanalysen angezeigt

## Model Context Protocol mit Rechnerdiensten verwenden

Dieses Projekt veranschaulicht, wie Model Context Protocol (MCP) verwendet wird, um Rechnerdienste über LangChain4j aufzurufen. Die Implementierung verwendet einen lokalen MCP-Server, der auf Port 8080 läuft und Rechneroperationen bereitstellt.

### Azure Content Safety einrichten

Bevor Sie die Content-Safety-Funktionen verwenden, müssen Sie eine Azure-Content-Safety-Dienstressource erstellen:

1. Melden Sie sich beim [Azure-Portal](https://portal.azure.com)
2. an, klicken Sie auf „Ressource erstellen“ und suchen Sie nach „Content Safety“
3. Wählen Sie „Content Safety“ aus und klicken Sie auf „Erstellen“
4. Geben Sie einen eindeutigen Namen für Ihre Ressource ein
5. Wählen Sie Ihr Abonnement und Ihre Ressourcengruppe aus (oder erstellen Sie eine neue)
6. Wählen Sie eine unterstützte Region aus (Weitere Informationen finden Sie unter [Regionsverfügbarkeit](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) .)
7. Wählen Sie einen passenden Tarif aus
8. Klicken Sie auf „Erstellen“, um die Ressource bereitzustellen
9. Klicken Sie nach Abschluss der Bereitstellung auf „Zu Ressource wechseln“
10. Wählen Sie im linken Bereich unter „Ressourcenverwaltung“ die Option „Schlüssel und Endpunkt“ aus
11. Kopieren Sie einen der Schlüssel und die Endpunkt-URL für den nächsten Schritt

### Umgebungsvariablen konfigurieren

Legen Sie den Microsoft-Foundry-Modellendpunkt, den API-Schlüssel und den Namen Ihrer vorhandenen
Bereitstellung im Terminal fest, in dem die App gestartet wird. Das folgende
Beispiel gilt für PowerShell. Ersetzen Sie Platzhalter lokal und übertragen Sie niemals Schlüssel in ein Repository:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

Verwenden Sie in einer POSIX-Shell `export` stattdessen:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Legen Sie für die Content-Safety-Funktionen Folgendes fest:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Die Anwendung benötigt gültige Anmeldeinformationen. Fehlen Content-Safety-Einstellungen,
werden Platzhalterwerte verwendet, mit denen keine Authentifizierung möglich ist; fehlt ein
Modellendpunkt, kann die Anwendung ebenfalls nicht gestartet werden. Fügen Sie keine Geheimnisse in Eingabeaufforderungen ein und
geben Sie keine Terminalausgaben weiter, die solche Geheimnisse enthalten.

### MCP-Rechner-Server starten

Folgen Sie in einem separaten Terminal den Anweisungen für den
[Java-Rechner-Server](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
zum Erstellen und Ausführen des Servers auf localhost:8080. Lassen Sie ihn während der App-Nutzung laufen.
Der Client stellt eine Verbindung zu `http://127.0.0.1:8080/mcp` über Streamable
HTTP her.

## Projektbeschreibung

Dieses Projekt veranschaulicht die Integration von Model Context Protocol (MCP) mit LangChain4j zum Aufrufen von Rechnerdiensten. Zu den wichtigsten Funktionen gehören:

- Verwendung von MCP, um eine Verbindung zu einem Rechnerdienst für grundlegende mathematische Operationen herzustellen
- Mehrstufige Content-Safety-Prüfung sowohl der Eingabeaufforderungen von Benutzern als auch der Antworten des Bots
- Integration mit einem bereitgestellten Microsoft-Foundry-Modell über LangChain4j
- Verwendung des Streamable-HTTP-Transports für MCP (LangChain4j `StreamableHttpMcpTransport`)
- Erstellt mit Java 25 LTS, Spring Boot 4.1.2 und LangChain4j 1.24.1

## Erstellen und testen

```powershell
mvn clean verify
```

Führen Sie dies ausgehend von `04-PracticalImplementation/samples/java/containerapp` aus und
erwarten Sie Mavens `BUILD SUCCESS`. Wenn Maven oder Java nicht gefunden wird, überprüfen Sie die
installierten Versionen und das Terminal `PATH`; schlagen Abhängigkeitsdownloads fehl, überprüfen Sie
die Verbindung zur Registry und versuchen Sie es erneut, nachdem Sie den Fehler untersucht haben.

Die Offline-Tests starten einen lokalen Testserver und prüfen, ob der MCP-Client
Tools mit der erforderlichen Version und den erforderlichen HTTP-Headern erkennen, auflisten und aufrufen kann.
Bei anderen Tests werden das Modell und die Content-Safety-Dienste durch Test-Doubles ersetzt,
sodass die Eingabe- und Ausgabeprüfung ohne Azure getestet werden kann. Die Liste der Rechner-Tools
ist fest vorgegeben; der Client abonniert keine Änderungen an der Tool-Liste.

Microsoft Entra ID ist der Identitäts- und Zugriffsverwaltungsdienst von Microsoft.
Live-Aufrufe von Content Safety und Microsoft-Foundry-Modellen sowie Entra ID und Azure-
Bereitstellungen erfordern separate Anmeldeinformationen und müssen getrennt überprüft werden.
Die Webanwendung bindet standardmäßig an `127.0.0.1` ; überprüfen Sie Authentifizierung und
HTTP-Schutzmaßnahmen, bevor Sie sie außerhalb Ihres Rechners verfügbar machen.

## Content-Safety-Integration

Das Projekt prüft sowohl Benutzereingaben als auch Systemantworten:

1. **Eingabeprüfung**: Alle Eingabeaufforderungen von Benutzern werden vor der Verarbeitung auf schädliche Inhaltskategorien wie Hassrede, Gewalt, Selbstverletzung und sexuelle Inhalte analysiert.

2. **Ausgabeprüfung**: Das System überprüft generierte Antworten mithilfe derselben
   Content-Safety-Filter. Die Analyse zeigt den geprüften Text an,
   einschließlich markierter Antworten.

Die Prüfung verringert das Risiko, garantiert jedoch nicht, dass alle schädlichen Inhalte
erkannt werden. Überprüfen Sie die Kategorien und Schwellenwerte des Dienstes für Ihren Anwendungsfall.

## Webclient

Die Anwendung umfasst eine benutzerfreundliche Weboberfläche, über die Benutzer mit dem Content-Safety-Rechnersystem interagieren können:

### Funktionen der Weboberfläche

- Einfaches, intuitives Formular zur Eingabe von Berechnungsaufforderungen
- Mehrstufige Content-Safety-Validierung (der Eingabe und Ausgabe)
- Echtzeit-Feedback zur Sicherheit von Eingabeaufforderungen und Antworten
- Farbcodierte Sicherheitsindikatoren zur einfachen Interpretation
- Übersichtliches, responsives Design für verschiedene Geräte
- Beispiele für sichere Eingabeaufforderungen als Orientierung für Benutzer

### Webclient verwenden

1. Starten Sie die Anwendung:
   ```sh
   mvn spring-boot:run
   ```

2. Öffnen Sie Ihren Browser und rufen Sie `http://localhost:8087`

3. auf (Geben Sie eine Berechnungsaufforderung in den dafür vorgesehenen Textbereich ein)

4. Klicken Sie auf „Absenden“, um Ihre Anfrage zu verarbeiten

5. Zeigen Sie die Ergebnisse an. Sie umfassen:
   - die Content-Safety-Analyse Ihrer Eingabeaufforderung
   - das berechnete Ergebnis (wenn die Eingabeaufforderung sicher war)
   - die Content-Safety-Analyse der Antwort des Bots
   - alle Sicherheitswarnungen, falls die Eingabe oder Ausgabe markiert wurde

Für das obige Beispiel sollte bei erfolgreicher Ausführung ein Ergebnis von `41.8`
und beide Sicherheitsanalysen angezeigt werden. Die Formulierung des Modells kann variieren. Wenn der Start fehlschlägt,
überprüfen Sie die Umgebungsvariablen und vergewissern Sie sich, dass der Rechner auf
Port 8080 lauscht. Schlagen Prüfungen oder Modellaufrufe fehl, überprüfen Sie den jeweiligen Endpunkt,
das Deployment, die Anmeldeinformationen und den Dienstzugriff. Veröffentlichen Sie keine Anmeldeinformationen, wenn Sie
Fehler weitergeben. Drücken Sie in jedem Terminal Strg+C, um beide lokalen Prozesse zu beenden.
Löschen Sie nach Abschluss alle Cloud-Ressourcen, die ausschließlich für diese Übung erstellt wurden.

## Überprüfen und fortfahren

**Überprüfen:** Bedeutet eine bestandene Eingabeprüfung, dass die generierte Antwort sicher ist
oder dass der Benutzer zum Aufrufen eines Tools berechtigt ist? Nein. Die App prüft die
Antwort separat, und die Prüfung erteilt keine Berechtigung und garantiert keine
Sicherheit.

Die App prüft die Eingabeaufforderung, ruft bei akzeptierten Eingaben das Modell und den Rechner auf
und prüft die Antwort. Das Beispiel ist eine lokale Demonstration und keine
Sicherheitsgrenze für den Produktivbetrieb.
Zurück zur [Lektionsübung](../../../README.md#exercise) oder weiter zu
[bewährten Methoden](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->