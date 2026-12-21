# Überwachung und Beobachtbarkeit

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie CPython **3.13.17**, **mcp 2.3.0**, und den optionalen Inspector **2.18.0**.
Beginnen Sie mit der Telemetrie, die bereits ausgegeben wird von
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) und [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Planen Sie 45–90 Minuten ein, Setup und Bereitstellung ausgenommen. Schließen Sie
[die Tests](../08-Testing/README.md)ab; für die optionale Cloud-Übung benötigen Sie außerdem
eine genehmigte Azure Monitor-Ressource und einen separat konfigurierten Exporter.

## Lernziele

- Planen Sie die Integration von Application Insights.
- Entwerfen Sie strukturierte, datenschutzbewusste Protokolle.
- Erfassen Sie aussagekräftige Leistungsmetriken.
- Konfigurieren Sie umsetzbare Warnmeldungen.
- Erstellen Sie Betriebs-Dashboards.
- Erstellen Sie Runbooks zur Fehlerbehebung bei Vorfällen.

## Beobachten Sie den implementierten lokalen Ablauf

Der Wrapper für Werkzeugoperationen misst die verstrichene Zeit mithilfe einer monotonen Uhr und
protokolliert einen stabilen Werkzeugnamen sowie die Dauer in stderr. Erwartete Fehler protokollieren einen Fehlertyp; Datenbank
Provideradapter schwärzen private Antwortdetails in der an das Werkzeug übermittelten/Fehlermeldung. Der Prozess gibt niemals Diagnosen über den MCP-stdout-
Kanal aus.
bedeutet, dass die Operation beendet wurde,

`tool_finished` nicht **dass sie erfolgreich war. Korrelieren Sie** dies mit
dem Werkzeugergebnis; verwenden Sie die Anzahl abgeschlossener Ereignisse nicht `tool_failed` als Erfolgsmetrik. Ein produktiver Exporter sollte ein explizites, begrenztes
Ergebnislabel und die Anforderungskorrelation in einem Ereignis
Span/erfassen.

Das Berichtstool schreibt außerdem über denselben Operator-Logger eine bereinigte Zeilenanzahl (`sales_summary row_count=N`)
nach stderr. Es sendet keine Protokollbenachrichtigungen über das Protokoll,
da die MCP-Protokollierungsfunktion in 2026-07-28 als veraltet gilt.
Eine Anforderung, die den `io.modelcontextprotocol/logLevel` Metadatenschlüssel
angibt, erhält trotzdem keine Protokollbenachrichtigungen, und weder die Operatorprotokollierung noch ein dauerhafter Protokollierungszustand wird dadurch geändert oder eingerichtet.
Führen Sie den Wire-Test aus, um dieses Verhalten zu beobachten. Er erfasst stderr des Servers

und prüft, dass stdout ausschließlich JSON-RPC enthält:
Dies sind Betriebssignale, kein manipulationssicherer, dauerhafter Ereignisspeicher und

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

kein unabhängiger Nachweis einer Autorisierung. Nehmen Sie niemals SQL-Werte, rohe Prompts,
Vektoren, Token, DSNs, Kundendaten oder vertrauliche Werkzeugergebnisse in die Telemetrie auf.
Application Insights als explizite Übung hinzufügen

## Ein

Exporter **sendet Telemetrie von einer Anwendung an einen Beobachtbarkeitsdienst.** Application Insights ist der Azure-Dienst, der für diese optionale Übung verwendet wird.
Ein
Histogramm **fasst Messwerte in Wertebereichen zusammen und hilft dabei, ihre Verteilung darzustellen.** Folgen Sie für eine genehmigte Azure-Umgebung den aktuellen

Azure Monitor OpenTelemetry Python-Anleitungen
[Wählen Sie in einer separaten, geprüften Abhängigkeitsänderung eine kompatible Azure Monitor-Distribution aus und fixieren Sie deren Version.](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Konfigurieren Sie sie dann einmalig beim Prozessstart. Diese lokale Anwendung
installiert keinen Cloud-Exporter und gibt nicht vor, Telemetrie übertragen zu haben.
Ermitteln Sie die genehmigte Application Insights-Ressource und deren Aufbewahrungs-

1. und Zugriffsrichtlinie. Stellen Sie die Exporterkonfiguration über geschützte Prozesseinstellungen bereit./Instrumentieren Sie den Eintritt
   und Austritt aus Werkzeugen, die Pool-Zuweisung, SQL-Ausführung und Provider-
1. Aufrufe mit übergeordneten/und untergeordneten Spans. Protokollieren Sie weder Datenbankanweisungen noch Anforderungs-
   inhalte mit vertraulichen Werten./Ordnen Sie lokale Ergebnis-
   und Dauerereignisse Zählern und Histogrammen mit begrenzten
1. Werkzeug-/und Statuslabels zu. Nehmen Sie weder Filial-
   noch Kunden-/oder Produkt-IDs in Metriklabels auf./Überprüfen Sie die Kontextweitergabe bei gleichzeitigen Anforderungen und Abbrüchen; kein Benutzer-/oder Mandantenkontext sollte an einer wiederverwendeten Verbindungsaufgabe haften bleiben.
1. Erzeugen Sie einen synthetischen Erfolgsfall, eine verweigerte Filiale, einen Timeout und einen Providerfehler.
   Bestätigen Sie Empfang, Schwärzung, Stichprobenauswahl und das Verhalten beim/Herunterfahren und Leeren des Puffers.
1. Für diese Übung müssen Sie einen Exporter installieren und konfigurieren und bestätigen,
   dass Application Insights die Ereignisse empfängt. Orientieren Sie sich bei den installierten/SDK-

Exporter-APIs an der aktuellen Dokumentation, statt spekulative Instrumentierung zu kopieren.
Wählen Sie Metriken, die betriebliche Fragen beantworten
Frage/Signal

## Vor dem Auslösen eines Alarms prüfen

| Erhalten Benutzer Berichte? | Aufrufe nach Werkzeug | Ergebnis und Fehlerquote |
| --- | --- | --- |
| Mindestanzahl von Anforderungen und fehlende Telemetrie | Ist die Datenbank ausgelastet?/Pool-Wartezeit und Befehlsdauer | Anzahl der Replikate, maximales Pool-Limit und DB-Verbindungslimit |
| Wird die Suche langsamer? | Providerlatenz | 429-Fehler und Abfragedauer |
| Kontingent, Größe des Vektorkorpus und Indexplan | Wird eine Zugriffsschranke ausgelotet?/Ereignisse zu verweigerten Filial- | Token- |
| und Ursprungsereignissen | Korrelation und Fehlalarme, ohne Geheimnisse offenzulegen/Hat eine Version eine Regression verursacht?/Latenz- | und Fehlervergleich nach Revision |
| Ähnliche Anforderungszusammensetzung, Zeitfenster und Stichprobengröße | Ein Dashboard sollte Anforderungsvolumen, Fehler, Latenzperzentile, Datenbank-/wartezeit, Provider-Drosselung und Deployment-Revision anzeigen. Unterscheiden Sie null Aktivität | von fehlender Telemetrie. Verwenden Sie gemessene Basiswerte und Service-Level-Ziele, |

keine erfundenen Prozent-
oder Latenzschwellenwerte aus einem Beispiel.
Ein umsetzbares Runbook erstellen
Halten Sie für jeden Alarm den betroffenen Dienst, den Schweregrad, die zuständige Person, die Abfrage zur Erstprüfung,/eine sichere Gegenmaßnahme, den Eskalationsweg und die Überprüfung der Wiederherstellung fest.

## Vergleichen Sie bei erhöhten Werkzeugfehlern die Werkzeugergebnisse mit Pool-

und Providerfehlern.
Trennen Sie bei langsamen Antworten die Pool-Zuweisung, Datenbankzeit, Embedding-Zeit

und Host-/Gateway-Zeit. Schränken Sie bei einem möglichen Isolationsproblem den Zugriff über den
genehmigten Prozess ein und bewahren Sie bereinigte Belege auf; deaktivieren Sie niemals RLS, um die
Verfügbarkeit wiederherzustellen./Ein Exporter-Ausfall darf nicht unbemerkt wie gesunde Inaktivität aussehen. Überwachen Sie
Export-
und Fehler beim Leeren des Puffers unabhängig und legen Sie eine begrenzte Richtlinie für das

Verwerfen von Daten fest.
Zugangsdaten für Audit und Überwachung müssen nach dem Prinzip der geringsten Berechtigungen eingeschränkt und nur begrenzt lange aufbewahrt werden./Übung/Erfassen Sie einen lokal erfolgreichen Bericht, eine verweigerte Filiale und einen Abhängigkeitsfehler,
ohne private Argumente zu protokollieren. Entwerfen Sie anhand dieser Ereignisfelder ein Dashboard und eine Alarmregel. Beobachten Sie für die Cloud-Übung dieselben synthetischen Fälle

## in der vorgesehenen Ressource.

Überprüfen Sie Ihr Verständnis:
umfasst sowohl erfolgreiche als auch fehlgeschlagene
Operationen. Allein kann es nicht als Erfolgszähler dienen.
Das haben Sie gelernt

Telemetrie ist nützlich, wenn sie Anforderungsgrenzen, Datenschutz und die Bedeutung von Ergebnissen `tool_finished` wahrt.
Zurück: Bereitstellung

## Weiter: bewährte Vorgehensweisen

Was Sie gelernt haben
Telemetrie ist nützlich, wenn sie Anforderungsgrenzen, Datenschutz und die Bedeutung von Ergebnissen [Vorherige Seite: Bereitstellung](../10-Deployment/README.md) |
[Nächste Seite: bewährte Vorgehensweisen](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->