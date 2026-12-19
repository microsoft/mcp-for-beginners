# C# Rechner über HTTP

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) mit dem offiziellen C# SDK 2.4.1.

Verwenden Sie das [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(Runtime 10.0.15) und einen vollständigen Klon des Repositorys. Ein SDK ist eine Sammlung von Tools und
Bibliotheken zum Erstellen von Software. Der automatisierte Test verwendet gemeinsam mit
Modul 03 einen Hilfsbaustein. Daher reicht es nicht aus, nur dieses Verzeichnis zu kopieren.

Dies ist eine Möglichkeit in der [praktischen Implementierungslektion](../../README.md),
mit einer geschätzten Dauer von 60–120 Minuten, Einrichtung und Downloads nicht eingerechnet. Schließen Sie zunächst die
[erste Server](../../../03-GettingStarted/01-first-server/README.md) lektion
ab und lernen Sie, wie Sie ein .NET-Projekt ausführen.
Sie führen den Rechner über HTTP aus, rufen seine Tools auf und ermitteln die
zusätzlichen Schutzmaßnahmen, die für den Fernzugriff erforderlich sind.

Anders als ein Server, der über Standardeingabe/und -ausgabe (`stdio`)gestartet wird, lauscht dieses Beispiel
lokal über HTTP. Ein Netzwerktransport macht einen Server nicht automatisch
sicher für den Fernzugriff.

Das `src/Calculator` Projekt verwendet die Rechentools des früheren Beispiels erneut
und ergänzt `next_five_prime_numbers`. Es verwendet `ModelContextProtocol.AspNetCore`
zur Verarbeitung von HTTP-Anfragen. Der Hilfsbaustein zur Primzahlprüfung ist privat, statt
als Tool verfügbar zu sein. Das Primzahl-Tool akzeptiert Startzahlen bis zu 1.000.000;
größere Werte führen zu einem Toolfehler. Bei negativen Eingaben beginnt die Suche bei 2.
Jede Anfrage prüft höchstens 1.000 Kandidaten und unterstützt den Abbruch, sodass
extreme Eingaben keine unbegrenzte Suche auslösen können.

Die [Aspire](https://aspire.dev/get-started/what-is-aspire/) Projekte
orchestrieren den lokalen Server und stellen ein Dashboard bereit. Aspire ist nicht erforderlich,
um den Rechner direkt auszuführen.

Über die Ermittlung kann ein Client erfahren, welche Funktionen der Server unterstützt. Das SDK übernimmt
die Ermittlung und einzelne Anfragen: Jede Anfrage enthält Protokolldetails und
die erforderlichen HTTP `Mcp-Method`/`Mcp-Name` Header. Ein Header ist eine Information,
die einer HTTP-Anfrage beigefügt wird. Das aktuelle Protokoll stellt keine
sitzungsbasierte Verbindung her.

## Erstellen und testen ohne Azure

Führen Sie im Stammverzeichnis des Repositorys Folgendes aus:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Die Tests prüfen die Arithmetik und verwenden einen offiziellen SDK-Client über Loopback-HTTP,
das auf Ihrem Rechner bleibt. Sie ermitteln den Server, listen alle Tools auf und rufen sie auf; außerdem prüfen sie Fehler und HTTP-Header. Sie überprüfen auch Cache-Felder, die
beschreiben, ob ein Client ein Ergebnis wiederverwenden darf. Der Server stellt keine
Ressourcen oder Prompts bereit.
Die Tests starten

direkt und starten dann den Aspire AppHost und `Calculator` wiederholen die Prüfungen über seine zugewiesene HTTP-Adresse.
Wenn Sie ein portables SDK verwenden, setzen Sie

auf dessen ausführbare Datei, `DOTNET_HOST_PATH` auf dessen Installationsverzeichnis und fügen Sie dieses Verzeichnis dem `DOTNET_ROOT` des aktuellen Prozesses hinzu: `PATH`Die untergeordneten Aspire-Prozesse rufen `dotnet`; `DOTNET_ROOT` allein wählt nicht die SDK-ausführbare Datei aus. Ändern Sie nicht den systemweiten `PATH`.

Erwartete Zusammenfassung:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Um nur den Rechner ohne Aspire auszuführen, verwenden Sie in diesem Verzeichnis folgenden Befehl:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Die Standardadresse lautet `http://127.0.0.1:5058/mcp`. Der Server akzeptiert nur
konfigurierte lokale Hostnamen und -adressen. Ein `Origin` Header identifiziert das
Schema, den Host und den Port der Seite, von der eine Browseranfrage ausgeht. Eine Anfrage
kann `Origin`auslassen; falls sie einen enthält, muss er zum Schema und zur
Adresse der Anfrage passen. Dies ist eine nicht authentifizierte lokale Demo. Fügen Sie vor einer Bereitstellung für den Fernzugriff
Autorisierung und
eine geeignete Origin-Richtlinie hinzu. Setzen Sie `AllowedHosts` auf den Hostnamen Ihrer Bereitstellung
statt auf `*`.

Lassen Sie das Terminal während des Tests geöffnet und drücken Sie Strg+C, um den Server zu stoppen. Wenn
der Port belegt ist, stoppen Sie den anderen Prozess oder konfigurieren Sie einen anderen
Loopback-Port und verwenden Sie denselben Port in Ihrem Client. Wenn beim Build ein SDK-Fehler gemeldet wird, prüfen Sie
auf das erforderliche SDK. `dotnet --list-sdks` Server lokal starten

## Navigieren Sie in einem Terminal zum

1. Verzeichnis. `04-PracticalImplementation/samples/csharp` Führen Sie den folgenden Befehl aus, um den Server zu starten:
1. Das

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Profil benötigt kein HTTPS-Zertifikat. Um stattdessen das Standard- `http` Profil zu verwenden, vertrauen Sie zunächst dem .NET-Entwicklungszertifikat mit `https` Öffnen Sie das Aspire-Dashboard über den im Terminal ausgegebenen Anmeldelink. `dotnet dev-certs https --trust`.

1. Notieren Sie sich in der
   Resources **Liste die Endpunkt-URL von** . Der Port `calc-mcp`kann sich vom Port des eigenständigen Servers unterscheiden.
   Screenshot des Aspire-Dashboards mit dem laufenden Rechner und seinem Endpunkt.

   ![Streamable HTTP mit dem MCP Inspector testen](../../../../../translated_images/de/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Verwenden Sie

Node.js 26.14.0 [und die](https://nodejs.org/) aus dem Quellcode erstellte Inspector-CLI
[. Während der](../../README.md#inspector-cli-setup)eigenständige Rechner läuft, öffnen Sie ein zweites PowerShell-Terminal, setzen Sie
wie in dieser Einrichtung beschrieben und führen Sie Folgendes aus:
`INSPECTOR_CLI` Die Auflistung enthält fünf Tools; der Primzahlaufruf gibt

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Verwenden Sie den tatsächlichen Dashboard-Endpunkt und fügen Sie `[11,13,17,19,23]`.
hinzu, wenn Sie stattdessen Aspire `/mcp` testen. Wenn die Verbindung fehlschlägt, überprüfen Sie, ob der Server läuft und der
Port übereinstimmt.
Mit GitHub Copilot Chat in VS Code testen

## Wenn der eigenständige Server läuft, wählen Sie in VS Code den Copilot-Harness aus.

Führen Sie
Chat: Open Customizations **aus, wählen Sie**, MCP Servers **und dann**, Add Server **aus. Wählen Sie einen HTTP-Server und geben Sie**.
ein. Wählen Sie als `http://127.0.0.1:5058/mcp`workspace-root
Ziel den Arbeitsbereichsstamm aus, sofern angeboten, oder `.mcp.json` Global **Copilot Global** >
**für Ihre persönliche Konfiguration.** Alternativ können Sie diesen Eintrag zum

Objekt im Arbeitsbereichsstamm- `mcpServers` oder in Ihrer Copilot-Benutzerkonfiguration hinzufügen. Behalten Sie vorhandene Einträge bei;
`.mcp.json` siehe
Konfigurationsreferenz [für Dateispeicherorte und Einrichtung:](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
Das ältere

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

verwendet das vom Editor verwaltete `.vscode/mcp.json` Format für `servers` lokale Kompatibilität. Geeignete Definitionen können an Copilot weitergeleitet werden, aber
der Copilot-Harness liest diese Datei nicht direkt.
Bitten Sie im Chat um „3 Primzahlen nach 6780“ und genehmigen Sie den Toolaufruf, falls Sie dazu aufgefordert werden.

Prüfen Sie die zurückgegebenen Werte: Das Tool gibt fünf Primzahlen zurück, daher
muss der Assistent die ersten drei auswählen. Wenn das Tool nicht verfügbar ist, überprüfen Sie,
ob der Server läuft, und prüfen Sie den Serverstatus unter
MCP Servers **Das Hinzufügen einer Konfiguration allein bestätigt nicht, dass ein Toolaufruf funktioniert.**.
Sie können auch nach sieben Primzahlen nach 111 fragen oder fragen, wie 24 Lollis
gleichmäßig auf drei Kinder verteilt werden können, und prüfen, welche Tools der Assistent verwendet.
Azure-Bereitstellung in Betracht ziehen

## Die lokalen Tests stellen nichts in Azure bereit und führen keine Live-Cloud-Aufrufe aus. Eine Bereitstellung

kann Kosten verursachen. Konfigurieren Sie eine Authentifizierung, bevor Sie diese Demo öffentlich
zugänglich machen, und überprüfen Sie das Cloud-Verhalten separat.
Die enthaltene

beschreibt eine Bereitstellung in Azure Container Apps, aber `azure.yaml` das lokale Beispiel bietet keine Remote-Authentifizierung oder -Autorisierung.
Veröffentlichen Sie es nicht unverändert und verwenden Sie keine Beispiel-Bereitstellungs-URL als Ihre eigene. Folgen Sie
der
Checkliste für die Remote-Bereitstellung [, konfigurieren und überprüfen Sie Zugriffskontrollen und planen Sie die Bereinigung der Ressourcen, bevor Sie](../../README.md#secure-a-remote-deployment),
diese bereitstellen.
Wie geht es weiter?

## Prüfen Sie:

**Berechtigt eine HTTP-Adresse einen Aufrufer, diese Tools zu verwenden? Nein.:** HTTP überträgt die Anfragen; ein Server, der remote erreichbar ist, muss Aufrufer außerdem
authentifizieren und ihre Operationen autorisieren.
Der HTTP-Server stellt lokal Rechentools bereit; HTTP allein sichert

sie nicht für Remote-Benutzer ab. Kehren Sie zur
Übung der Lektion [zurück oder fahren Sie mit](../../README.md#exercise)
Best Practices fort. [Best Practices](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->