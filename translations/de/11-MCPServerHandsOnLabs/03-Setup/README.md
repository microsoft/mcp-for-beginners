# Umgebung einrichten

Diese Lektion richtet sich nach [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie CPython **3.13.17**, **mcp 2.3.0**, und den optionalen Inspector **2.17.0**.
Die [Anleitung zur Einrichtung der Lösung](../solution/README.md) ist das maßgebliche Runbook.
Planen Sie für das Labor 45–90 Minuten ein, Downloads und Cloud-Bereitstellung nicht eingerechnet.
Lesen Sie zuerst [die Sicherheitshinweise](../02-Security/README.md) und halten Sie Python, Git sowie einen
Editor bereit. Eine Datenbank und Azure sind für die Offline-Übung optional.

## Lernziele

- Entwicklungswerkzeuge installieren und konfigurieren.
- Die für optionale Anbieterübungen erforderlichen Azure-Ressourcen bereitstellen.
- PostgreSQL und optionale Container einrichten.
- Die Konnektivität überprüfen, bevor MCP verwendet wird.
- Konfigurations- und Abhängigkeitsfehler beheben.
- Die Dateistruktur und den Entwicklungsablauf verstehen.

## Offline starten

Installieren Sie die unterstützte CPython-Version von
[Python-Downloads](https://www.python.org/downloads/release/python-31317/).
Verwenden Sie Git und einen Editor. Führen Sie im Stammverzeichnis des Repositorys in PowerShell Folgendes aus:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Stellen Sie sicher, dass der Interpreter `3.13.17`meldet. Die Offline-Testsuite verwendet ausschließlich zu Testzwecken
externe Abhängigkeiten mit dem tatsächlichen MCP-SDK. Sie benötigt keine Datenbank-/oder Cloud-
Anmeldedaten. Ohne
`TEST_DATABASE_URL`wird ein explizit übersprungener Live-RLS-Test erwartet; das ist kein erfolgreicher RLS-Test.

Unter macOS/Linux verwenden Sie dieselben Befehle mit `.venv/bin/python` anstelle des
Windows-Pfads zur ausführbaren Datei und der Verzeichnissyntax Ihrer Shell./Umgebungsvariablensyntax.
Deaktivieren Sie nicht die Zertifikatsprüfung, um einen Paketdownload zu reparieren.

## Eine echte Datenbank konfigurieren

Verwenden Sie eine **dedizierte, wegwerfbare** PostgreSQL-Datenbank mit installiertem pgvector.
Die Verfügbarkeit der PostgreSQL- und pgvector-Versionen variiert je nach Anbieter und
Installation. Verwenden Sie das
[Datenbanklabor](../04-Database/README.md) , um das Schema zu erstellen, es mit Daten zu füllen und
einen eingeschränkten Login zu erstellen. Transport Layer Security (TLS) schützt den Netzwerk-
verkehr zwischen der App und einem Datenbankdienst.

Kopieren Sie `.env.example` nach `.env` als Referenz für Ihre eigene Konfiguration. Python
lädt diese Datei nicht automatisch. Geben Sie Werte über die Shell oder den
Umgebungs- bzw./Geheimnisverwaltungsmechanismus Ihres Hosts an. `.env` wird von Git ignoriert und aus
dem Build-Kontext des Containers ausgeschlossen. Eine Umgebungsvariable ist ein benannter Wert, der
einem Prozess bereitgestellt wird; ein Data Source Name (DSN) ist eine Verbindungszeichenfolge, die die
Datenbank und den Login identifiziert.

Setzen Sie `DATABASE_URL` auf den DSN des eingeschränkten Laufzeit-Logins und konfigurieren Sie
`ALLOWED_STORES=seattle` in einer vertrauenswürdigen Prozesskonfiguration. Hinterlegen Sie Passwörter nicht
im Befehlsverlauf oder in einer versionierten Datei. Verwenden Sie in VS Code die promptbasierte
Konfiguration in [Labor 09](../09-VS-Code/README.md).

## Microsoft Foundry nur bei Bedarf hinzufügen

Der Vertrieb/das Schema/und die Health-Tools benötigen keine Embedding-Bereitstellung. Suche und
Datenaufnahme hingegen schon. Verwenden Sie den von Ihrer Organisation genehmigten Bereitstellungsprozess:

1. Wählen Sie das vorgesehene Azure-Abonnement, die Region, die Ressourcengruppe und das Budget aus.
1. Stellen Sie in Microsoft Foundry eine Azure OpenAI-Ressource bereit und deployen Sie ein
   Embedding-Modell, das die angeforderten 1536 Dimensionen des Beispiels unterstützt.
1. Gewähren Sie der Laufzeit-/und Datenaufnahme-Identität die erforderlichen minimalen Berechtigungen, zum Beispiel
   `Cognitive Services OpenAI User`, beschränkt auf diese Ressource.
1. Setzen Sie `AZURE_OPENAI_ENDPOINT` auf den Endpunkt der Ressource und
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` auf **den Namen Ihrer Bereitstellung**.
1. Melden Sie sich lokal mit Ihrer genehmigten Azure-CLI-Identität an oder verwenden Sie eine verwaltete
   Identität in einer genehmigten Azure-Umgebung.

Der Ressourcenendpunkt ist keine Foundry-Projekt-URL. Raten Sie nicht den Namen einer Modell-
Bereitstellung, deren Verfügbarkeit, Tokenlimits oder Kosten anhand eines Beispiels.
Folgen Sie [der aktuellen Anleitung zu Embeddings](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Die Cloud-Bereitstellung und kostenpflichtige Aufrufe sind optionale Übungen und nicht Teil
des standardmäßigen Testbefehls.

## Optionaler Container-Workflow

Verwenden Sie [die bereitgestellte Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) als lokale Übung zur stdio-
Paketierung. Lesen Sie vor der Ausführung die [Bereitstellungsbeschränkungen](../10-Deployment/README.md)
. Die Installation von Docker, die Aktivierung der Virtualisierung oder die Bereitstellung
einer Cloud-Infrastruktur ist für den Offline-Pfad nicht erforderlich.

## Fehler schrittweise beheben

| Symptom | Überprüfen |
| --- | --- |
| SDK-Importfehler | Prüfen Sie den ausgewählten Interpreter und `mcp==2.3.0` in dieser Umgebung. |
| Fehlende Umgebungsvariable | Stellen Sie vertrauenswürdige Werte für `DATABASE_URL` und `ALLOWED_STORES`bereit; fügen Sie keine freizügigen Standardwerte hinzu. |
| Datenbankzugriff schlägt fehl | Überprüfen Sie Passwort, TLS, Netzwerkroute, Rollenmitgliedschaft, Schema und pgvector-Installation jeweils unabhängig voneinander. |
| Leerer Bericht | Überprüfen Sie synthetische Seed-Daten, Datumsangaben und den autorisierten Store. Deaktivieren Sie RLS nicht. |
| Anbieter-401/403 | Prüfen Sie die separate Token-Audience des Anbieters und die ressourcenbezogene Rolle der Identität. |
| Anbieter-404 | Prüfen Sie den Ressourcenendpunkt und den tatsächlichen Bereitstellungsnamen. |
| Fehler bei Vektordimension | Stimmen Sie Schema, Datenaufnahme, Abfragevektoren und Bereitstellungskonfiguration aufeinander ab. Führen Sie nach einer Modelländerung die Datenaufnahme erneut aus. |
| Host verwendet ein altes Protokoll | Aktualisieren Sie den Host oder verwenden Sie den offiziellen Client; stellen Sie dieses Beispiel nicht wieder auf einen Handshake um. |

## Übung

Führen Sie den Offline-Pfad in einer frischen virtuellen Umgebung aus. Notieren Sie Interpreter,
SDK-Version, Befehlsausgabe und explizite Überspringungen. Entscheiden Sie dann, ob Sie
externe Dienste bereitstellen; halten Sie diese Ergebnisse getrennt von den Offline-Nachweisen.

Überprüfen Sie Ihr Ergebnis: pytest sollte ohne Fehler durchlaufen. Ohne
`TEST_DATABASE_URL`wird der Live-Datenbanktest übersprungen; diese Überspringung ist kein Beweis
dafür, dass die PostgreSQL-Isolierung funktioniert.

## Was Sie gelernt haben

Eine sinnvolle Einrichtung beginnt mit einer reproduzierbaren lokalen Prüfung, nicht mit einer Cloud-Bereitstellung.
[Zurück: Sicherheit](../02-Security/README.md) |
[Weiter: Datenbankdesign](../04-Database/README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->