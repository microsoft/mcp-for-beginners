# Umgebung einrichten

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie CPython **3.13.17**, **mcp 2.3.0**, und den optionalen Inspector **2.18.0**.
Die [Einrichtung der Lösung](../solution/README.md) ist das maßgebliche Runbook.
Planen Sie für das Lab 45–90 Minuten ein, Downloads und Cloud-Bereitstellung nicht eingerechnet.
Lesen Sie [die Sicherheitshinweise](../02-Security/README.md) zuerst und halten Sie Python, Git und einen
Editor bereit. Eine Datenbank und Azure sind für die Offline-Übung optional.

## Lernziele

- Entwicklungswerkzeuge installieren und konfigurieren.
- Die Azure-Ressourcen bereitstellen, die für optionale Provider-Übungen benötigt werden.
- PostgreSQL und optionale Container einrichten.
- Die Konnektivität überprüfen, bevor MCP verwendet wird.
- Konfigurations- und Abhängigkeitsfehler beheben.
- Die Dateistruktur und den Entwicklungsworkflow verstehen.

## Offline starten

Installieren Sie die unterstützte CPython-Version von
[Python-Downloads](https://www.python.org/downloads/release/python-31317/).
Verwenden Sie Git und einen Editor. Führen Sie im PowerShell-Terminal im Stammverzeichnis des Repositorys Folgendes aus:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Vergewissern Sie sich, dass der Interpreter Folgendes ausgibt: `3.13.17`. Die Offline-Testsuite verwendet ausschließlich testbezogene
externe Abhängigkeiten mit dem tatsächlichen MCP-SDK. Sie benötigt keine Datenbank-/oder Cloud-
Anmeldedaten. Ohne
`TEST_DATABASE_URL`wird ein ausdrücklich übersprungener Live-RLS-Test erwartet; das ist kein Nachweis, dass RLS funktioniert.

Unter macOS/und Linux verwenden Sie dieselben Befehle mit `.venv/bin/python` anstelle des
Windows-Programmpfads und der Verzeichnissyntax Ihrer Shell/.
Deaktivieren Sie nicht die Zertifikatsüberprüfung, um einen Paketdownload zu reparieren.

## Eine echte Datenbank konfigurieren

Verwenden Sie eine **dedizierte, temporäre** PostgreSQL-Datenbank mit installiertem pgvector.
Die Verfügbarkeit von PostgreSQL- und pgvector-Versionen variiert je nach Anbieter und
Installation. Verwenden Sie das
[Datenbank-Lab](../04-Database/README.md) , um das Schema zu erstellen, Daten einzuspielen und
einen eingeschränkten Login anzulegen. Transport Layer Security ((TLS)) schützt den Netzwerk-
verkehr zwischen der Anwendung und einem Datenbankdienst.

Kopieren Sie `.env.example` nach `.env` als Referenz für Ihre eigene Konfiguration. Python
lädt diese Datei nicht automatisch. Übergeben Sie Werte über die Shell oder über den
Umgebungs-/Geheimnisverwaltungsmechanismus Ihres Hosts. `.env` wird von Git ignoriert und aus dem
Container-Build-Kontext ausgeschlossen. Eine Umgebungsvariable ist ein benannter Wert, der einem Prozess bereitgestellt wird; ein Datenquellenname
(Data Source Name, (DSN)) ist eine Verbindungszeichenfolge, die die
Datenbank und den Login identifiziert.

Legen Sie `DATABASE_URL` auf den DSN des eingeschränkten Laufzeit-Logins fest und setzen Sie
`ALLOWED_STORES=seattle` in der vertrauenswürdigen Prozesskonfiguration. Speichern Sie Passwörter nicht
im Befehlsverlauf oder in einer versionierten Datei. Verwenden Sie in VS Code die abfragebasierte
Konfiguration in [Lab 09](../09-VS-Code/README.md).

## Microsoft Foundry nur bei Bedarf hinzufügen

Die Vertriebs-/Schema-/Gesundheits-Tools benötigen keine Embedding-Bereitstellung. Suche und
Datenaufnahme hingegen schon. Verwenden Sie den genehmigten Bereitstellungsprozess Ihrer Organisation:

1. Wählen Sie das vorgesehene Azure-Abonnement, die Region, die Ressourcengruppe und das Budget aus.
1. Stellen Sie in Microsoft Foundry eine Azure OpenAI-Ressource bereit und implementieren Sie ein
   Embedding-Modell, das die im Beispiel angeforderten 1536 Dimensionen unterstützt.
1. Gewähren Sie der Laufzeit-/Datenaufnahme-Identität die geringsten erforderlichen Berechtigungen, z. B.
   `Cognitive Services OpenAI User`, beschränkt auf diese Ressource.
1. Legen Sie `AZURE_OPENAI_ENDPOINT` auf den Ressourcenendpunkt und
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` auf **den Namen Ihrer Bereitstellung fest.**.
1. Melden Sie sich lokal mit Ihrer genehmigten Azure-CLI-Identität an oder verwenden Sie eine verwaltete
   Identität in einer genehmigten Azure-Umgebung.

Der Ressourcenendpunkt ist keine Foundry-Projekt-URL. Raten Sie weder den Namen einer Modell-
bereitstellung noch deren Verfügbarkeit, Tokenlimits oder Kosten anhand eines Beispiels.
Befolgen Sie [die aktuelle Embeddings-Anleitung](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Die Cloud-Bereitstellung und kostenpflichtige Aufrufe sind optionale Übungen und nicht Teil
des standardmäßigen Testbefehls.

## Optionaler Container-Workflow

Verwenden Sie [die bereitgestellte Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) als lokale Übung zur Paketierung mit stdio. Lesen Sie die
Bereitstellungseinschränkungen [durch, bevor Sie sie ausführen. Docker zu installieren, Virtualisierung zu aktivieren oder](../10-Deployment/README.md)
Cloud-Infrastruktur bereitzustellen, ist für den Offline-Pfad nicht erforderlich.
Beheben Sie Probleme schichtweise

## Symptom

| Prüfen | SDK-Importfehler |
| --- | --- |
| Bestätigen Sie den ausgewählten Interpreter und | in dieser Umgebung. `mcp==2.3.0` Umgebungsvariable fehlt |
| Stellen Sie vertrauenswürdige Werte für | und `DATABASE_URL` bereit; fügen Sie keine freizügigen Standardwerte hinzu. `ALLOWED_STORES`Datenbankzugriff schlägt fehl |
| Überprüfen Sie Passwort, TLS, Netzwerkroute, Rollenmitgliedschaft, Schema und pgvector-Installation jeweils unabhängig voneinander. | Leerer Bericht |
| Überprüfen Sie synthetische Seed-Daten, Datumsangaben und den autorisierten Store. Deaktivieren Sie RLS nicht. | Provider 401 |
| Prüfen Sie die separate Token-Audience des Providers und die ressourcengebundene Rolle der Identität./403 | Provider 404 |
| Prüfen Sie den Ressourcenendpunkt und den tatsächlichen Bereitstellungsnamen. | Vektordimensionsfehler |
| Stimmen Sie Schema, Datenaufnahme, Abfragevektoren und Bereitstellungskonfiguration aufeinander ab. Spielen Sie die Daten nach einem Modellwechsel erneut ein. | Host verwendet ein altes Protokoll |
| Aktualisieren Sie den Host oder verwenden Sie den offiziellen Client; stellen Sie dieses Beispiel nicht wieder auf einen Handshake um. | Übung |

## Führen Sie den Offline-Pfad in einer frischen virtuellen Umgebung aus. Notieren Sie Interpreter,

SDK-Version, Befehlsausgabe und ausdrücklich übersprungene Tests. Entscheiden Sie dann, ob Sie
externe Dienste bereitstellen möchten; halten Sie diese Ergebnisse getrennt von den Offline-Nachweisen.
Überprüfen Sie Ihr Ergebnis: pytest sollte ohne Fehler beendet werden. Ohne

wird der Live-Datenbanktest übersprungen; dieser Skip beweist nicht,
`TEST_DATABASE_URL`dass die PostgreSQL-Isolierung funktioniert.
Das haben Sie gelernt

## Eine gute Einrichtung beginnt mit einer reproduzierbaren lokalen Prüfung, nicht mit einer Cloud-Bereitstellung.

Zurück: Sicherheit
[Weiter: Datenbankdesign](../02-Security/README.md) |
[Weiter: Datenbankdesign](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->