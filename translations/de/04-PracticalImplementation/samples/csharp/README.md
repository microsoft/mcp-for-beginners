# C# Rechner über HTTP

Diese Lektion richtet sich nach der [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) mit dem offiziellen C# SDK 2.4.1.

Verwenden Sie das [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(Laufzeit 10.0.15) und einen vollständigen Klon des Repositorys. Ein SDK ist eine Sammlung von Tools und
Bibliotheken zum Erstellen von Software. Der automatisierte Test verwendet einen Hilfsmechanismus gemeinsam mit
Modul 03. Es reicht also nicht aus, nur dieses Verzeichnis zu kopieren.

Dies ist eine Option aus der [praktischen Implementierungslektion](../../README.md),
mit einer geschätzten Dauer von 60–120 Minuten, ohne Einrichtung und Downloads. Schließen Sie zunächst die
[erste Serverlektion](../../../03-GettingStarted/01-first-server/README.md) ab
und lernen Sie, ein .NET-Projekt auszuführen.
Sie führen den Rechner über HTTP aus, rufen seine Tools auf und ermitteln die
zusätzlichen Kontrollen, die für den Fernzugriff erforderlich sind.

Im Gegensatz zu einem Server, der über die Standardein-/und -ausgabe (`stdio`)gestartet wird, lauscht dieses Beispiel lokal über HTTP. Ein Netzwerktransport macht einen Server nicht automatisch
sicher für die Freigabe im Netzwerk. Ein Netzwerktransport allein macht einen Server nicht
sicher für die Freigabe im Netzwerk.

Das `src/Calculator` Projekt verwendet die Rechentools aus dem vorherigen Beispiel erneut
und ergänzt `next_five_prime_numbers`. Es verwendet `ModelContextProtocol.AspNetCore`
zur Verarbeitung von HTTP-Anfragen. Der Hilfsmechanismus zur Primzahlprüfung ist privat und wird nicht
als Tool bereitgestellt.

Die [Aspire](https://aspire.dev/get-started/what-is-aspire/) Projekte
orchestrieren den lokalen Server und stellen ein Dashboard bereit. Aspire ist nicht erforderlich,
um den Rechner direkt auszuführen.

Mithilfe der Erkennung kann ein Client feststellen, welche Funktionen der Server unterstützt. Das SDK übernimmt
die Erkennung und unabhängige Anfragen: Jede Anfrage enthält Protokolldetails und
die erforderlichen HTTP- `Mcp-Method`/`Mcp-Name` Header. Ein Header ist eine Information,
die einer HTTP-Anfrage beigefügt ist. Das aktuelle Protokoll stellt keine sitzungsbasierte Verbindung her.
Die aktuelle Protokollversion stellt keine sitzungsbasierte Verbindung her.

## Erstellen und testen ohne Azure

Führen Sie im Stammverzeichnis des Repositorys Folgendes aus:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Die Tests prüfen die Rechenfunktionen und verwenden einen offiziellen SDK-Client über Loopback-HTTP,
das auf Ihrem Rechner bleibt. Sie erkennen den Server, listen alle Tools auf und rufen sie auf
und prüfen Fehler sowie HTTP-Header. Außerdem prüfen sie Cache-Felder, die
angeben, ob ein Client ein Ergebnis wiederverwenden darf. Der Server stellt keine
Ressourcen oder Prompts bereit.

Die Testsuite startet `Calculator` direkt und startet dann den Aspire AppHost und
wiederholt die Prüfungen über seine zugewiesene HTTP-Adresse.

Wenn Sie ein portables SDK verwenden, legen Sie `DOTNET_HOST_PATH` auf dessen ausführbare Datei fest, `DOTNET_ROOT` auf dessen Installationsverzeichnis und fügen Sie dieses Verzeichnis am Anfang des aktuellen Prozesses `PATH`hinzu. Die untergeordneten Aspire-Prozesse rufen `dotnet`; `DOTNET_ROOT` allein wählt nicht die ausführbare SDK-Datei aus. Ändern Sie nicht die systemweiten `PATH`.

Erwartete Zusammenfassung:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Um den Rechner ohne Aspire auszuführen, verwenden Sie in diesem Verzeichnis folgenden Befehl:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Die Standardadresse lautet `http://127.0.0.1:5058/mcp`. Der Server akzeptiert nur
konfigurierte lokale Hostnamen und Adressen. Ein `Origin` Header identifiziert das
Schema, den Host und den Port der Seite, von der eine Browseranfrage ausgegangen ist. Eine Anfrage
kann `Origin`weglassen; falls sie ihn enthält, muss er mit dem Schema und der
Adresse der Anfrage übereinstimmen. Dies ist eine nicht authentifizierte lokale Demo. Ergänzen Sie vor einer Bereitstellung im Netzwerk
eine Autorisierung und
eine geeignete Origin-Richtlinie. Setzen Sie `AllowedHosts` auf den Hostnamen Ihrer Bereitstellung
anstatt auf `*`.

Lassen Sie das Terminal während des Tests geöffnet und drücken Sie Strg+C, um den Server zu stoppen. Falls
der Port belegt ist, stoppen Sie den anderen Prozess oder konfigurieren Sie einen anderen
Loopback-Port und verwenden Sie denselben Port in Ihrem Client. Falls beim Erstellen
ein SDK-Fehler gemeldet wird, prüfen Sie `dotnet --list-sdks` auf das erforderliche SDK.

## Server lokal starten

1. Navigieren Sie in einem Terminal zum `04-PracticalImplementation/samples/csharp` Verzeichnis.
1. Führen Sie den folgenden Befehl aus, um den Server zu starten:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Das `http` Profil benötigt kein HTTPS-Zertifikat. Wenn Sie stattdessen das Standard- `https` Profil verwenden möchten, vertrauen Sie zunächst mit folgendem Befehl dem .NET-Entwicklungszertifikat: `dotnet dev-certs https --trust`.

1. Öffnen Sie das Aspire-Dashboard über den im Terminal ausgegebenen Anmeldelink.
   Notieren Sie sich in der Liste **Ressourcen** die Endpunkt-URL von `calc-mcp`. Der Port
   kann sich von dem des eigenständigen Servers unterscheiden.

   ![Screenshot des Aspire-Dashboards mit dem laufenden Rechner und seinem Endpunkt.](../../../../../translated_images/de/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Streamable HTTP mit dem MCP Inspector testen

Verwenden Sie [Node.js 26.14.0](https://nodejs.org/) und die
[aus dem Quellcode erstellte Inspector-CLI](../../README.md#inspector-cli-setup). Während der
eigenständige Rechner läuft, öffnen Sie ein zweites PowerShell-Terminal, setzen
`INSPECTOR_CLI` wie in der Einrichtungsanleitung beschrieben und führen Folgendes aus:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Die Auflistung enthält fünf Tools; der Primzahlaufruf gibt `[11,13,17,19,23]`.
Verwenden Sie den tatsächlichen Dashboard-Endpunkt und hängen Sie `/mcp` an, wenn Sie Aspire testen
. Falls die Verbindung fehlschlägt, vergewissern Sie sich, dass der Server läuft und der
Port übereinstimmt.

## Mit GitHub Copilot Chat in VS Code testen

Wählen Sie bei laufendem eigenständigem Server in VS Code das Copilot-Harness aus.
Führen Sie **Chat: Benutzerdefinierte Anpassungen öffnen**, aus, wählen Sie **MCP-Server**, und dann **Server hinzufügen**.
Wählen Sie einen HTTP-Server aus und geben Sie `http://127.0.0.1:5058/mcp`ein. Wählen Sie als
Arbeitsbereichsstamm `.mcp.json` das Ziel aus, falls diese Option angeboten wird, oder **Global** >
**Copilot Global** für Ihre persönliche Konfiguration.

Alternativ können Sie diesen Eintrag zum Objekt `mcpServers` im Arbeitsbereichsstammverzeichnis
`.mcp.json` oder in Ihrer Copilot-Benutzerkonfiguration hinzufügen. Behalten Sie vorhandene Einträge bei;
siehe [Konfigurationsreferenz](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
für Dateipfade und Einrichtung:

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

Das ältere `.vscode/mcp.json` verwendet das vom Editor verwaltete `servers` Format für
lokale Kompatibilität. Geeignete Definitionen können an Copilot weitergeleitet werden, aber
das Copilot-Harness liest diese Datei nicht direkt.

Bitten Sie im Chat um „3 Primzahlen nach 6780“ und genehmigen Sie den Tool-Aufruf, falls
Sie dazu aufgefordert werden. Prüfen Sie die zurückgegebenen Werte: Das Tool gibt fünf Primzahlen zurück, daher muss der
Assistent die ersten drei auswählen. Falls das Tool nicht verfügbar ist, vergewissern Sie sich,
dass der Server läuft, und prüfen Sie den Status des Servers unter **MCP-Server**.
Allein das Hinzufügen einer Konfiguration bestätigt nicht, dass ein Tool-Aufruf funktioniert.
Sie können auch nach sieben Primzahlen nach 111 fragen oder danach, wie 24 Lollis
gleichmäßig auf drei Kinder verteilt werden können, und prüfen, welche Tools der Assistent verwendet.

## Azure-Bereitstellung erwägen

Die lokalen Tests führen keine Bereitstellung in Azure durch und testen keine Live-Aufrufe an die Cloud. Bei einer Bereitstellung
können Kosten anfallen. Konfigurieren Sie die Autorisierung, bevor Sie diese Demo öffentlich
zugänglich machen, und überprüfen Sie das Verhalten in der Cloud gesondert.

Die enthaltene `azure.yaml` beschreibt eine Bereitstellung in Azure Container Apps, aber
das lokale Beispiel bietet keine Remote-Authentifizierung oder -Autorisierung.
Veröffentlichen Sie es nicht unverändert und verwenden Sie keine Beispiel-URL einer Bereitstellung als Ihre eigene. Befolgen Sie
die [Checkliste für die Remote-Bereitstellung](../../README.md#secure-a-remote-deployment),
und konfigurieren sowie überprüfen Sie Zugriffskontrollen. Regeln Sie außerdem die Bereinigung der Ressourcen, bevor Sie sie
bereitstellen.

## Wie geht es weiter?

**Prüfen Sie::** Berechtigt eine HTTP-Adresse einen Aufrufer dazu, diese Tools zu verwenden? Nein.
HTTP überträgt die Anfragen; ein über das Netzwerk erreichbarer Server muss Aufrufer außerdem
authentifizieren und ihre Vorgänge autorisieren.

Der HTTP-Server stellt lokal Rechentools bereit; HTTP allein sichert
sie nicht für externe Benutzer ab. Kehren Sie zur [Übung der Lektion](../../README.md#exercise)
zurück oder fahren Sie mit den [Best Practices fort.](../../../08-BestPractices/README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->