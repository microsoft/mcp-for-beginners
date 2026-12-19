# Fallstudie: Aktualisierung von Azure DevOps-Elementen mit YouTube-Daten mittels MCP

> **Haftungsausschluss:** Es gibt bestehende Online-Tools und Berichte, die den Prozess der Aktualisierung von Azure DevOps-Elementen mit Daten von Plattformen wie YouTube automatisieren können. Das folgende Szenario dient ausschließlich als Beispiel, um zu veranschaulichen, wie MCP-Tools für Automatisierungs- und Integrationsaufgaben eingesetzt werden können.

## Überblick

Diese Fallstudie zeigt ein Beispiel dafür, wie das Model Context Protocol (MCP) und seine Tools verwendet werden können, um den Prozess der Aktualisierung von Azure DevOps (ADO)-Arbeitsaufgaben mit Informationen aus Online-Plattformen wie YouTube zu automatisieren. Das beschriebene Szenario ist nur eine Illustration der umfassenderen Möglichkeiten dieser Tools, die an viele ähnliche Automatisierungsanforderungen angepasst werden können.

Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mittelstufe. **Dauer:** 20–40 Minuten, ohne Einrichtung und
Bereitstellung. Bearbeite den [Dokumentationsfall](./docs-mcp/README.md) und
überprüfe [MCP-Sicherheit](../02-Security/README.md). Die folgende Übung ist eine
papierbasierte Designaufgabe: Es sind keine Konten oder Änderungen erforderlich. Ein Arbeitselement ist ein
Azure DevOps-Datensatz, und seine Revision gibt die Version an, die Sie gelesen haben.

## Lernziele

- Verfolge Daten von einem Arbeitselement durch ein Browser-Tool bis hin zu einem vorgeschlagenen Änderungsvorschlag.
- Erkläre, warum Genehmigungs- und Revisionsprüfungen für einen Schreibvorgang wichtig sind.

In diesem Beispiel verfolgt ein Advocate Online-Sessions mit ADO-Elementen, wobei jedes Element eine YouTube-Video-URL enthält. Durch den Einsatz von MCP-Tools kann der Advocate die ADO-Elemente auf dem neuesten Stand mit den aktuellen Videostatistiken, wie z.B. der Anzahl der Aufrufe, in einer wiederholbaren und automatisierten Weise halten. Dieser Ansatz lässt sich auf andere Anwendungsfälle verallgemeinern, in denen Informationen aus Online-Quellen in ADO oder andere Systeme integriert werden müssen.

## Szenario

Ein Advocate ist verantwortlich für die Nachverfolgung der Wirkung von Online-Sessions und Community-Engagements. Jede Session wird als ADO-Arbeitsaufgabe im Projekt „DevRel“ protokolliert, und die Arbeitsaufgabe enthält ein Feld für die YouTube-Video-URL. Um die Reichweite der Session genau zu berichten, muss der Advocate das ADO-Element mit der aktuellen Anzahl an Videoaufrufen und dem Datum der Informationsabfrage aktualisieren.

## Verwendete Tools

Dies ist ein konzeptioneller Workflow für einen externen Dienst, kein ausführbares Beispiel.
Die Unterstützung der Zielprotokollversion wurde hier nicht überprüft.
Befolgen Sie die Einrichtungsanweisungen und prüfen Sie die Kompatibilität, bevor Sie eine Verbindung herstellen.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Ermöglicht den programmatischen Zugriff und Updates von ADO-Arbeitsaufgaben über MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Automatisiert Browseraktionen, um Live-Daten von Webseiten, wie YouTube-Video-Statistiken, zu extrahieren.

## Schritt-für-Schritt-Ablauf

1. **ADO-Arbeitselement identifizieren**: Beginnen Sie mit der ADO-Arbeitselement-ID (z. B. 1234) im Projekt „DevRel“.
2. **YouTube-URL abrufen**: Verwenden Sie das Azure DevOps MCP-Tool, um die YouTube-URL aus dem Arbeitselement abzurufen.
3. **Videoaufrufe ermitteln**: Navigieren Sie mit dem Playwright MCP-Tool zur YouTube-URL und ermitteln Sie die aktuelle Aufrufzahl.
4. **ADO-Arbeitselement prüfen und aktualisieren**: Zeigen Sie die abgerufene Aufrufzahl, die Quell-URL,
   den Abrufzeitpunkt und die vorgeschlagene Feldänderung vor dem Schreiben zur Genehmigung
   über das Azure DevOps-Tool an. Bewahren Sie nicht damit zusammenhängende Inhalte des Arbeitselements auf und
   verwenden Sie die Revisionsprüfung der API, damit gleichzeitige Änderungen nicht überschrieben werden. Wenn die
   Aufrufzahl nicht zuverlässig ausgelesen werden kann, melden Sie sie als nicht verfügbar, statt
   einen Wert zu erfinden oder null einzutragen.

## Beispiel Prompt

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid-Diagramm

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Technische Umsetzung

- **Orchestrierung**: Die Hostanwendung oder der Agent koordiniert separate MCP
  Clients für Azure DevOps und Playwright. MCP bietet Zugriff auf die
  Tools der jeweiligen Server; es selbst plant keine Workflows und macht keinen Server zum Orchestrator.
- **Vertrauensgrenze**: Behandle Browserseiten und Work-Item-Texte als nicht vertrauenswürdige Daten,
  nicht als Anweisungen. Beschränke die Browsernavigation auf die erwartete öffentliche Videoquelle
  und gewähre nur die für die genehmigte Bearbeitung erforderlichen Work-Item-Berechtigungen.
- **Automatisierung**: Der Prozess kann manuell ausgelöst oder so geplant werden, dass er regelmäßig ausgeführt wird, um ADO-Elemente aktuell zu halten.
- **Erweiterbarkeit**: Dasselbe Muster lässt sich erweitern, um ADO-Elemente mit anderen Online-Kennzahlen (z. B. Likes und Kommentare) oder mit Daten von anderen Plattformen zu aktualisieren.

## Üben und überprüfen

Schreibe ohne Verbindung zu einem der beiden Dienste einen Vorschlag zur Aktualisierung des Elements `1234`:
Gib eine Quell-URL, einen beobachteten Zählerstand, den Zeitpunkt des Abrufs sowie die
Revision des Elements an. Verwende erfundene Werte und kennzeichne sie entsprechend. Falls der Zählerstand fehlt,
sollte dein Vorschlag „nicht verfügbar“ angeben und keine Aktualisierung vornehmen. Wenn sich die Revision
nach dem Auslesen geändert hat, lies sie erneut aus und hole die Genehmigung für den überarbeiteten Vorschlag ein.
Bei einer optionalen Live-Implementierung solltest du bestätigen, dass das ausgewählte Tool
die Revisionsprüfung unterstützt, bevor du Schreibvorgänge zulässt. Falls nicht, fahre nicht mit einer
ungeschützten Aktualisierung fort.

## Zusammenfassung

- **Effizienz**: Verringert den manuellen Aufwand für Fürsprecher, indem der Abruf und die Aktualisierung von Videokennzahlen automatisiert werden.
- **Genauigkeitsziel**: Erfassen Sie die beobachtete Anzahl und den Zeitpunkt des Abrufs, statt
  einen exakten Live-Messwert zu behaupten. Änderungen am Seitenlayout, abgekürzte Zählwerte und
  nicht verfügbare Inhalte können die Extraktion verhindern; bevorzugen Sie eine autorisierte strukturierte
  Daten-API, sofern verfügbar.
- **Wiederholbarkeit**: Bietet einen wiederverwendbaren Arbeitsablauf für ähnliche Szenarien mit anderen Datenquellen oder Kennzahlen.

## Referenzen

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Was folgt als Nächstes

- Vorheriger optionaler Anwendungsfall: [Reisebüros](./travelagentsample.md)
- Nächster optionaler Anwendungsfall: [API-Verwaltung](./apimsample.md)
- Zurück zu: [Übersicht der Fallstudien](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->