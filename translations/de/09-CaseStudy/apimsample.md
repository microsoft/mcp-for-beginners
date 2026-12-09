# Fallstudie: REST-API in API Management als MCP-Server bereitstellen

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mittelstufe. **Dauer:** 20–40 Minuten, ohne Kontoeinrichtung und
Cloud-Bereitstellung. Bearbeiten Sie zuerst den [Dokumentationsfall](./docs-mcp/README.md)
und lesen Sie die [Sicherheitshinweise](../02-Security/README.md). Für die kostenlose Übung
unten ist nur das Beispielszenario erforderlich; für den optionalen Portalrundgang
benötigen Sie ein Azure-Abonnement, eine API Management-Instanz, eine importierte REST-
API, VS Code und Copilot-Zugriff. Für Azure-Ressourcen können Kosten anfallen.

Ein API-Endpunkt ist eine Adresse für einen Vorgang. Ein Gateway befindet sich vor einer
API und wendet konfigurierte Regeln auf Anforderungen an. Ein JSON Web Token (JWT) kann
für die Autorisierung verwendete Ansprüche enthalten; eine Ratenbegrenzung beschränkt Anforderungen innerhalb eines Zeitfensters.

## Lernziele

- Erläutern, wie ein API-Vorgang über ein Gateway zu einem MCP-Tool wird.
- Einen schreibgeschützten Vorgang auswählen und dessen Zugriffs- und Ratenbegrenzungsanforderungen ermitteln.

Azure API Management platziert ein Gateway vor APIs. Je nach Ihrer
Konfiguration kann es Anmeldeinformationen prüfen, Anforderungsraten begrenzen und
Anforderungen an Backend-Endpunkte weiterleiten. Außerdem bietet es
[KI-Gatewayfunktionen](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Warum MCP + Azure API Management?

Ein MCP-Tool kann einen vorhandenen API-Vorgang verwenden. API Management stellt ausgewählte
Vorgänge über einen MCP-Server bereit und wendet dabei die von Ihnen konfigurierten Gatewayrichtlinien an.

## Übersicht

In dieser Fallstudie wird untersucht, wie ausgewählte API-Vorgänge als MCP-Tools bereitgestellt werden.

Der optionale Portalworkflow folgt den
[Anweisungen für API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Die Unterstützung Ihrer Bereitstellung für die Zielrevision muss separat getestet werden.
Um die Unterstützung für MCP 2026-07-28 beim Streamable-HTTP-Endpunkt zu überprüfen,
verwenden Sie einen strikten modernen SDK-Client,
um `server/discover` zu übertragen, `supportedVersions` zu prüfen und
`tools/list` sowie ein schreibgeschütztes `tools/call` zu testen. Der
[Dokumentationsclient](./docs-mcp/solution/python/README.md) veranschaulicht diese
Erkennungsgrenze; für eine APIM-Bereitstellung ist außerdem eine eigene Authentifizierungseinrichtung erforderlich.

## Hauptfunktionen

- Auswählen, welche Vorgänge als Tools bereitgestellt werden.
- Richtlinien, etwa eine Ratenbegrenzung, für diese Vorgänge konfigurieren.

## Üben ohne Bereitstellung

Stellen Sie sich eine API mit `GET /orders/{id}` und `DELETE /orders/{id}` vor. Wählen Sie den
schreibgeschützten Vorgang `GET` als erstes Tool aus. Notieren Sie die erforderliche Auftrags-ID,
die erforderliche Berechtigung des Aufrufenden und das erwartete Verhalten, wenn der Auftrag
fehlt. Eine Ratenbegrenzung schützt Kapazitäten, autorisiert aber keinen Zugriff. Stellen Sie den Löschvorgang nicht
ohne ausdrücklichen geschäftlichen Bedarf und Genehmigung bereit.

## Optional: API importieren

Wenn Ihre API Management-Instanz keine API enthält, folgen Sie den Anweisungen unter
[Importieren und Veröffentlichen einer Backend-API](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Optional: API als MCP-Server bereitstellen

Führen Sie die folgenden Schritte aus, um die API-Endpunkte bereitzustellen:

1. Navigieren Sie zum Azure-Portal und zur folgenden Adresse <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Navigieren Sie zu Ihrer API Management-Instanz.

1. Wählen Sie im linken Menü APIs > MCP-Server > + Neuen MCP-Server erstellen aus.

1. Wählen Sie unter API eine REST-API aus, die als MCP-Server bereitgestellt werden soll.

1. Wählen Sie einen oder mehrere API-Vorgänge aus, die als Tools bereitgestellt werden sollen. Sie können alle Vorgänge oder nur bestimmte Vorgänge auswählen.

    ![Zu veröffentlichende Methoden auswählen](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Wählen Sie **Erstellen** aus.

1. Navigieren Sie zu den Menüoptionen **APIs** und **MCP-Server**. Dort sollte Folgendes angezeigt werden:

    ![MCP-Server im Hauptbereich anzeigen](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    Der MCP-Server wird erstellt und die API-Vorgänge werden als Tools bereitgestellt. Der MCP-Server wird im Bereich „MCP-Server“ aufgeführt. In der Spalte „URL“ wird der Endpunkt des MCP-Servers angezeigt, den Sie zum Testen oder in einer Clientanwendung aufrufen können.

## Optional: Richtlinien konfigurieren

Richtlinien sind XML-Regeln, die auf Anforderungen angewendet werden. Das folgende Beispiel begrenzt Aufrufe
anhand der Client-IP-Adresse. Eine Ratenbegrenzung ersetzt keine Authentifizierung oder Autorisierung.

So richten Sie eine Ratenbegrenzungsrichtlinie für Ihren MCP-Server ein:

1. Wählen Sie im Portal unter „APIs“ die Option **MCP-Server** aus.

1. Wählen Sie den erstellten MCP-Server aus.

1. Wählen Sie im linken Menü unter „MCP“ die Option **Richtlinien** aus.

1. Fügen Sie im Richtlinien-Editor die Richtlinien hinzu, die auf die Tools des MCP-Servers angewendet werden sollen, oder bearbeiten Sie sie. Die Richtlinien werden im XML-Format definiert. Sie können beispielsweise eine Richtlinie hinzufügen, um Aufrufe der Tools des MCP-Servers zu begrenzen (in diesem Beispiel 5 Aufrufe pro 30 Sekunden und Client-IP-Adresse). Mit folgendem XML-Code wird die Ratenbegrenzung eingerichtet:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Hier sehen Sie ein Bild des Richtlinien-Editors:

    ![Richtlinien-Editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Ausprobieren

Stellen wir sicher, dass unser MCP-Server wie vorgesehen funktioniert.

> [!NOTE]
> Azure API Management stellt diesen Server derzeit über den Streamable-
> HTTP-Endpunkt `/mcp` bereit. Der ältere HTTP+SSE-Transport `/sse` ist veraltet und
> sollte nur mit älteren Clients verwendet werden.

VS Code mit GitHub Copilot ist die Hostanwendung; für jeden konfigurierten Server wird ein MCP-Client
erstellt. Verwenden Sie für die native Einrichtung **MCP: Add Server** und speichern
Sie den Server unter **Copilot Global** oder, sofern angeboten, in einer `.mcp.json` im Stammverzeichnis des Arbeitsbereichs.
Diese nativen Speicherorte verwenden das Schema `mcpServers`:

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
verwendet das Schema `servers` für den veralteten lokalen Harness. Siehe
[MCP-Konfigurationsanleitung von VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
für aktuelle Speicherorte und Informationen zur Kompatibilität.

Wenn Ihr APIM-Produkt einen Abonnementschlüssel erfordert, konfigurieren Sie
**Ocp-Apim-Subscription-Key**. Dieser APIM-spezifische Zugriffsmechanismus ist kein
OAuth-Bearer-Token. Geben Sie den Schlüssel ohne das Präfix `Bearer` an und speichern
Sie ihn nicht in einer gemeinsam genutzten Konfigurationsdatei. In der nativen Konfiguration kann auf eine
Umgebungsvariable verwiesen werden:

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

Legen Sie `APIM_KEY` in der Umgebung fest, die dem Copilot-Host zur Verfügung steht. Für eine
OAuth-geschützte MCP-Bereitstellung folgen Sie den Anweisungen unter
[Sicherheitsleitfaden für MCP in APIM](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
und der [aktuellen MCP-Autorisierungsspezifikation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
ein Abonnementschlüssel ersetzt keine Benutzerautorisierung.

Die verlinkten APIM-Screenshots zeigen eine frühere, vom Editor verwaltete Einrichtung und stimmen möglicherweise nicht
mit der aktuellen Copilot-Benutzeroberfläche überein. Die Schritte in der VS Code-Benutzeroberfläche und der Remote-Endpunkt wurden
in dieser Lektion nicht getestet.

### Agent-Modus verwenden

Nachdem Sie den Server über ein natives Copilot-Ziel hinzugefügt haben, öffnen Sie den Agent-Modus
und prüfen Sie, ob die Tools aufgeführt sind. Die aktuelle Benutzeroberfläche kann sich von den
verlinkten Screenshots unterscheiden, die einen früheren Einrichtungsablauf zeigen.

Es sollte ein Tools-Symbol wie hier angezeigt werden, unter dem die bereitgestellten Tools Ihres Servers aufgeführt sind:

![Tools des Servers](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Klicken Sie auf das Tools-Symbol. Daraufhin sollte eine Liste mit Tools wie hier angezeigt werden:

    ![Tools](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Geben Sie im Chat eine Eingabe ein, um das Tool aufzurufen. Wenn Sie beispielsweise ein Tool ausgewählt haben, das Informationen zu einem Auftrag abruft, können Sie den Agenten nach einem Auftrag fragen. Hier ist eine beispielhafte Eingabe:

    ```text
    get information from order 2
    ```

    Jetzt wird Ihnen ein Tools-Symbol angezeigt, das Sie auffordert, einen Toolaufruf zu starten. Wählen Sie „Weiter“, um das Tool auszuführen. Anschließend sollte eine Ausgabe wie diese angezeigt werden:

    ![Ergebnis der Eingabe](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **Was oben angezeigt wird, hängt von den eingerichteten Tools ab. Die Idee ist jedoch, dass Sie eine Textantwort wie die obige erhalten.**

## Überprüfen und Fehler beheben

Bei einem schreibgeschützten Auftragstool ist eine Antwort für einen Auftrag zu erwarten, den der Aufrufende
lesen darf, oder eine ausdrückliche Fehlermeldung, falls er nicht existiert. Die genaue Antwort
hängt vom Backend ab; es ist nicht garantiert, dass die Beispielauftrags-ID existiert.
Wenn der Server in VS Code nicht aufgeführt ist, überprüfen Sie die URL und Konfiguration anhand der
[MCP-Konfigurationsanleitung von VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Überprüfen Sie bei einer abgelehnten Anforderung das APIM-Abonnement und die Autorisierungsrichtlinie;
fügen Sie Schlüssel niemals in Dateien ein, die der Quellcodeverwaltung unterliegen. Wenn die Erkennung fehlschlägt, überprüfen Sie die
unterstützte Protokollversion des bereitgestellten Gateways, statt anzunehmen, dass ein HTTP-
Endpunkt aktuell ist.

## Zusammenfassung

Das Gateway stellt ausgewählte API-Vorgänge als Tools bereit und wendet konfigurierte
Richtlinien an. Auswahl, Autorisierung und Ratenbegrenzung sind getrennte Entscheidungen.
Entfernen Sie alle für diese Übung erstellten Ressourcen, sobald sie nicht mehr benötigt werden, und beachten Sie dabei
die Bereinigungs- und Aufbewahrungsrichtlinien Ihrer Organisation.


## Verweise

Weitere Informationen finden Sie hier:

- [Tutorial zu Azure API Management und MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python-Beispiel: Sichere Remote-MCP-Server mit Azure API Management (experimentell)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Übung zur MCP-Clientautorisierung](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Die Azure API Management-Erweiterung für VS Code zum Importieren und Verwalten von APIs verwenden](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Remote-MCP-Server in Azure API Center registrieren und erkennen](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [KI-Gateway](https://github.com/Azure-Samples/AI-Gateway) Ein großartiges Repository mit vielen KI-Funktionen von Azure API Management
- [KI-Gateway-Workshops](https://azure-samples.github.io/AI-Gateway/)  Enthält Workshops zur Verwendung des Azure-Portals – eine großartige Möglichkeit, KI-Funktionen auszuprobieren.

## Wie geht es weiter?

- Vorheriger optionaler Fall: [Azure DevOps und YouTube](./UpdateADOItemsFromYT.md)
- Nächster optionaler Fall: [Veröffentlichung in sozialen Medien](./publora-social-publishing.md)
- Zurück zu: [Übersicht über Fallstudien](./README.md)


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->