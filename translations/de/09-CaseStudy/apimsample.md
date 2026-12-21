# Fallstudie: REST-API in API Management als MCP-Server bereitstellen

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mittelstufe. **Zeit:** 20–40 Minuten, ohne Kontoeinrichtung und
Bereitstellung in der Cloud. Bearbeiten Sie zunächst die [Dokumentationsfallstudie](./docs-mcp/README.md)
und lesen Sie den Abschnitt [Sicherheit](../02-Security/README.md) . Für die folgende kostenlose Übung
ist nur das Beispielszenario erforderlich; für die optionale Anleitung im Portal
benötigen Sie ein Azure-Abonnement, eine API Management-Instanz, eine importierte REST-
API, VS Code und Zugriff auf Copilot. Azure-Ressourcen können Kosten verursachen.

Ein API-Endpunkt ist eine Adresse für eine Operation. Ein Gateway ist einer
API vorgeschaltet und wendet konfigurierte Regeln auf Anfragen an. Ein JSON Web Token (JWT) kann
Claims für die Autorisierung enthalten; ein Ratenlimit begrenzt Anfragen innerhalb eines Zeitfensters.

## Lernziele

- Erklären, wie eine API-Operation über ein Gateway zu einem MCP-Tool wird.
- Eine schreibgeschützte Operation auswählen und ihre Anforderungen an Zugriff und Ratenbegrenzung ermitteln.

Azure API Management schaltet APIs ein Gateway vor. Abhängig von Ihrer
Konfiguration kann es Anmeldeinformationen prüfen, Anfrageraten begrenzen und
Anfragen an Backend-Endpunkte weiterleiten. Es bietet auch
[KI-Gateway-Funktionen](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Warum MCP und Azure API Management?

Ein MCP-Tool kann eine vorhandene API-Operation verwenden. API Management stellt ausgewählte
Operationen über einen MCP-Server bereit und wendet dabei die von Ihnen konfigurierten Gateway-Richtlinien an.

## Überblick

Diese Fallstudie untersucht, wie ausgewählte API-Operationen als MCP-Tools bereitgestellt werden.

Der optionale Ablauf im Portal folgt der
[Anleitung für API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Ob Ihre Bereitstellung die angestrebte Revision unterstützt, muss separat getestet werden.
Um die Unterstützung für MCP 2026-07-28 am Streamable HTTP-Endpunkt zu prüfen,
verwenden Sie einen strikten modernen SDK-Client,
um Folgendes zu senden: `server/discover`, prüfen Sie `supportedVersions`und testen Sie
`tools/list` sowie ein schreibgeschütztes `tools/call`. Der
[Dokumentationsclient](./docs-mcp/solution/python/README.md) veranschaulicht diese
Grenze bei der Erkennung; eine APIM-Bereitstellung benötigt außerdem eine eigene Authentifizierungskonfiguration.

## Hauptfunktionen

- Auswählen, welche Operationen als Tools bereitgestellt werden.
- Richtlinien wie ein Ratenlimit für diese Operationen konfigurieren.

## Üben ohne Bereitstellung

Stellen Sie sich eine API mit `GET /orders/{id}` und `DELETE /orders/{id}`vor. Wählen Sie die
schreibgeschützte `GET` Operation für ein erstes Tool. Notieren Sie die erforderliche Bestell-ID,
die erforderliche Berechtigung des Aufrufers und was geschehen soll, wenn die Bestellung
nicht vorhanden ist. Ein Ratenlimit schützt die Kapazität, autorisiert aber keinen Zugriff; stellen Sie
die Löschoperation nicht ohne ausdrücklichen geschäftlichen Bedarf und Genehmigung bereit.

## Optional: Eine API importieren

Wenn Ihre API Management-Instanz keine API enthält, folgen Sie
[Backend-API importieren und veröffentlichen](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Optional: Eine API als MCP-Server bereitstellen

Gehen Sie wie folgt vor, um die API-Endpunkte bereitzustellen:

1. Navigieren Sie im Azure-Portal zu folgender Adresse: <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Navigieren Sie zu Ihrer API Management-Instanz.

1. Wählen Sie im linken Menü APIs > MCP Servers > + Create new MCP Server.

1. Wählen Sie unter API eine REST-API aus, die als MCP-Server bereitgestellt werden soll.

1. Wählen Sie eine oder mehrere API-Operationen aus, die als Tools bereitgestellt werden sollen. Sie können alle oder nur bestimmte Operationen auswählen.

    ![Bereitzustellende Methoden auswählen](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Wählen Sie **Create**.

1. Navigieren Sie zu den Menüpunkten **APIs** und **MCP Servers**, Sie sollten Folgendes sehen:

    ![MCP-Server im Hauptbereich anzeigen](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    Der MCP-Server wird erstellt und die API-Operationen werden als Tools bereitgestellt. Der MCP-Server wird im Bereich MCP Servers aufgeführt. Die Spalte URL zeigt den Endpunkt des MCP-Servers, den Sie zu Testzwecken oder in einer Clientanwendung aufrufen können.

## Optional: Richtlinien konfigurieren

Richtlinien sind XML-Regeln, die auf Anfragen angewendet werden. Das folgende Beispiel begrenzt Aufrufe
anhand der Client-IP-Adresse. Ein Ratenlimit ersetzt weder Authentifizierung noch Autorisierung.

So können Sie eine Richtlinie zur Ratenbegrenzung für Ihren MCP-Server einrichten:

1. Wählen Sie im Portal unter APIs die Option **MCP Servers**.

1. Wählen Sie den erstellten MCP-Server aus.

1. Wählen Sie im linken Menü unter MCP die Option **Policies**.

1. Fügen Sie im Richtlinien-Editor die Richtlinien hinzu oder bearbeiten Sie diejenigen, die Sie auf die Tools des MCP-Servers anwenden möchten. Die Richtlinien werden im XML-Format definiert. Sie können beispielsweise eine Richtlinie hinzufügen, um Aufrufe der Tools des MCP-Servers zu begrenzen (in diesem Beispiel auf 5 Aufrufe pro 30 Sekunden und Client-IP-Adresse). Das folgende XML bewirkt diese Ratenbegrenzung:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Hier sehen Sie ein Bild des Richtlinien-Editors:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Ausprobieren

Prüfen Sie, ob Ihr MCP-Server wie vorgesehen funktioniert.

> [!NOTE]
> Azure API Management stellt diesen Server derzeit über den Streamable
> HTTP-Endpunkt `/mcp` bereit. Der ältere HTTP+SSE- `/sse` Transport ist veraltet und
> sollte nur mit älteren Clients verwendet werden.

VS Code mit GitHub Copilot ist die Hostanwendung; sie erstellt einen MCP-Client
für jeden konfigurierten Server. Verwenden Sie für die native Einrichtung **MCP: Add Server** und speichern Sie
den Server unter **Copilot Global** oder, sofern angeboten, in einer Datei im Stammverzeichnis des Arbeitsbereichs: `.mcp.json`.
Diese nativen Speicherorte verwenden das Schema `mcpServers` :

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

Verwenden Sie `.vscode/mcp.json` nicht für eine neue Copilot-Einrichtung. Diese vom Editor verwaltete Datei
verwendet das Schema `servers` für das veraltete Local-Harness. Informationen zu aktuellen Speicherorten und zur Kompatibilität finden Sie in
[der MCP-Konfigurationsanleitung für VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
.

Wenn Ihr APIM-Produkt einen Abonnementschlüssel erfordert, konfigurieren Sie
**Ocp-Apim-Subscription-Key**. Dieser APIM-spezifische Zugriffsmechanismus ist kein
OAuth-Bearer-Token. Geben Sie den Schlüssel ohne das Präfix `Bearer` an und speichern Sie
ihn nicht in einer gemeinsam genutzten Konfigurationsdatei. Die native Konfiguration kann auf eine
Umgebungsvariable verweisen:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

Setzen Sie `APIM_KEY` in der für den Copilot-Host verfügbaren Umgebung. Folgen Sie für eine
OAuth-geschützte MCP-Bereitstellung
[den APIM-Sicherheitshinweisen für MCP](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
und der [aktuellen MCP-Autorisierungsspezifikation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
Ein Abonnementschlüssel ersetzt keine Benutzerautorisierung.

Die verlinkten APIM-Screenshots zeigen eine frühere, vom Editor verwaltete Einrichtung und stimmen möglicherweise nicht
mit der aktuellen Copilot-Oberfläche überein. Die Schritte in der VS Code-Oberfläche und der Remote-Endpunkt wurden
in dieser Lektion nicht getestet.

### Agent-Modus verwenden

Öffnen Sie nach dem Hinzufügen des Servers über einen nativen Copilot-Speicherort den Agent-Modus
und prüfen Sie, ob seine Tools aufgeführt sind. Die aktuelle Oberfläche kann von den
verlinkten Screenshots abweichen, die einen früheren Einrichtungsablauf zeigen.

Es sollte ein Tools-Symbol wie das folgende angezeigt werden, unter dem die bereitgestellten Tools Ihres Servers aufgeführt sind:

![Tools des Servers](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Klicken Sie auf das Tools-Symbol. Daraufhin sollte eine Liste von Tools wie diese angezeigt werden:

    ![Tools](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Geben Sie eine Eingabeaufforderung im Chat ein, um das Tool aufzurufen. Wenn Sie beispielsweise ein Tool zum Abrufen von Informationen über eine Bestellung ausgewählt haben, können Sie den Agenten nach einer Bestellung fragen. Hier ist eine Beispieleingabe:

    ```text
    get information from order 2
    ```

    Nun wird ein Tools-Symbol angezeigt, mit dem Sie aufgefordert werden, den Toolaufruf fortzusetzen. Bestätigen Sie die Ausführung des Tools. Danach sollte eine Ausgabe wie diese angezeigt werden:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Überprüfen und Fehler beheben

Bei einem schreibgeschützten Bestellungstool ist eine Antwort für eine Bestellung zu erwarten, die der Aufrufer
lesen darf, oder eine ausdrückliche Fehlermeldung, falls sie nicht existiert. Die genaue Antwort
hängt vom Backend ab; es ist nicht garantiert, dass die Beispiel-Bestell-ID existiert.
Wenn der Server in VS Code nicht aufgeführt wird, prüfen Sie die URL und die Konfiguration anhand
[der MCP-Konfigurationsanleitung für VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Prüfen Sie bei einer abgelehnten Anfrage das APIM-Abonnement und die Autorisierungsrichtlinie;
fügen Sie niemals Schlüssel in versionskontrollierte Dateien ein. Wenn die Erkennung fehlschlägt, prüfen Sie die
vom bereitgestellten Gateway unterstützte Protokollversion, statt anzunehmen, dass ein HTTP-
Endpunkt dem aktuellen Stand entspricht.

## Zusammenfassung

Das Gateway stellt ausgewählte API-Operationen als Tools bereit und wendet konfigurierte
Richtlinien an. Auswahl, Autorisierung und Ratenbegrenzung sind voneinander unabhängige Entscheidungen.
Entfernen Sie für diese Übung erstellte Ressourcen, sobald sie nicht mehr benötigt werden, gemäß
den Bereinigungs- und Aufbewahrungsrichtlinien Ihrer Organisation.


## Referenzen

Hier erfahren Sie mehr:

- [Tutorial zu Azure API Management und MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python-Beispiel: Remote-MCP-Server mit Azure API Management absichern (experimentell)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCP-Client-Autorisierungslabor](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [APIs mit der Azure API Management-Erweiterung für VS Code importieren und verwalten](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Remote-MCP-Server in Azure API Center registrieren und ermitteln](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI Gateway](https://github.com/Azure-Samples/AI-Gateway) Ein umfangreiches Repository, das viele KI-Funktionen mit Azure API Management zeigt
- [AI Gateway-Workshops](https://azure-samples.github.io/AI-Gateway/)  Enthält Workshops mit dem Azure-Portal, die einen guten Einstieg in die Bewertung von KI-Funktionen bieten.

## Wie geht es weiter?

- Vorherige optionale Fallstudie: [Azure DevOps und YouTube](./UpdateADOItemsFromYT.md)
- Nächste optionale Fallstudie: [Veröffentlichung in sozialen Medien](./publora-social-publishing.md)
- Zurück zu: [Fallstudienübersicht](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->