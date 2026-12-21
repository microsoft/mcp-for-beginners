# Bewährte Verfahren und Optimierung

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie CPython **3.13.17**, **mcp 2.3.0**, und den optionalen Inspector **2.18.0**.
Schließen Sie die [gemeinsame Lösung](../solution/README.md) vor dem Capstone ab.
Planen Sie 45–90 Minuten ein, Einrichtung und Bereitstellung nicht eingerechnet. Sehen Sie sich zunächst die vorherigen
Labs an. Für die Live-Aufgaben zu Abruf, Datenbank, Packaging und Cloud sind
die jeweiligen optionalen Abhängigkeiten erforderlich.

## Lernziele

- Wenden Sie anhand von Messungen ermittelte Leistungsoptimierungen an.
- Sichern Sie die Grenzen von Anwendung, Identität, Netzwerk und Datenbank ab.
- Entwerfen Sie skalierbare Bereitstellungsmuster.
- Richten Sie Überwachungs-, Wartungs- und Wiederherstellungsverfahren ein.
- Kontrollieren Sie die Kosten, ohne Fehler zu verschleiern.
- Tragen Sie reproduzierbare Verbesserungen zur MCP-Community bei.

## Optimieren Sie auf Grundlage von Fakten

Bewahren Sie beim Optimieren die Grenzen für benannte Abfragen und Mandanten. Beginnen Sie mit
Abfrageplänen, Pool-Wartezeiten und Anbieter-Latenz bei einem bekannten Datensatz. Bewahren Sie bei Vergleichen von Index-, Cache- oder Rankingänderungen
exakte Ergebnisse und die Mandantentrennung.

Deaktivieren Sie sequenzielle Scans nicht global, setzen Sie keine privilegierten Servereinstellungen bei
gewöhnlichen Pool-Ausleihen und erhöhen Sie Pool-Limits nicht allein aufgrund der CPU-Anzahl. Berücksichtigen Sie
alle Replikate, Ingestion-Prozesse, Wartungsaufgaben und nachgelagerten Kontingente.
Bei Timeouts und Abbrüchen müssen Transaktionen zurückgesetzt und Verbindungen freigegeben werden.

Caching schafft eine neue Datengrenze. Schlüssel für Ergebnisse sollten nach Mandant, autorisierungsrelevanter
Identität/Richtlinienversion, Abfrageargumenten und Modell/sowie gegebenenfalls Korpusversion gebildet werden.
Begrenzen Sie Cache-Größe und -Lebensdauer. Widerrufe und Datenaktualisierungen erfordern eine Invalidierung.
Die Beispielanwendung verzichtet bewusst auf einen prozessglobalen Ergebnis-/Embedding-Cache,
sodass kein verborgener Cache die Ergebnisse eines Stores an einen anderen weitergeben kann.

## Bewahren Sie das Sicherheitsmodell

Sehen Sie sich das [Sicherheits-Lab](../02-Security/README.md) an, bevor Sie einen Netzwerk-
Endpunkt bereitstellen. Eine Produktions-Checkliste umfasst aktuelle OAuth-Metadaten,/PKCE,/Ressourcen-
Indikatoren, eine exakte Validierung der Issuer-Antwort, Audience-Prüfungen, keine Token-
Weitergabe, Host-/Origin-/DNS-Schutz, Prinzip der geringsten Berechtigungen, parametrisierte SQL-Abfragen,
mandantensichere Schlüssel und echte negative RLS-Tests.

Kein Modell-/Tool-Argument gewährt Zugriff auf einen Store. Ein Fortsetzungs-Handle muss
explizit, an den Aufrufer gebunden, eingeschränkt, zeitlich begrenzt und widerrufbar sein; außerdem muss die Autorisierung
bei jeder Verwendung erneut geprüft werden. Machen Sie requestState, Discovery, eine Datenbankeinstellung
oder eine persistente Verbindung niemals zu einem Identitätsnachweis.

Trennen Sie die Identitäten für Laufzeit, Ingestion, Migration, Backup und Bereitstellung voneinander.
Rotieren Sie Zugangsdaten nach dem genehmigten Betreiberverfahren und überprüfen Sie, dass alte
Zugangsdaten-/Handles nicht mehr funktionieren. Rotieren Sie keine echten Zugangsdaten und schwächen Sie
Sicherheitseinstellungen nicht im Rahmen des standardmäßigen Testbefehls eines Tutorials ab.

## Planen Sie einen zuverlässigen Betrieb

Stellen Sie unveränderliche Artefakte zusammen mit ihrer Quellrevision, der aufgelösten Abhängigkeitsversionen,
den ausgeführten Testergebnissen und bekannten Lücken bereit. Überprüfen Sie das Protokollverhalten nach SDK-
Upgrades erneut: Discovery, erforderliche Ergebnistypen, Versionsfehler, MRTR und Request-
Metadaten sind beobachtbares Verhalten und keine bloße Prüfung der Paketversion.

Pflegen Sie ein getestetes Backup- und/Wiederherstellungs-Runbook, einen Failover-Plan, ein Rollback-Artefakt,
eine Rufbereitschaftsverantwortung, eine Aufbewahrungsrichtlinie und eine begrenzte Wiederholungsrichtlinie. Planen Sie Kosten für Logs,
Datenbankspeicher,/Indizes, Embeddings, Netzwerk und ungenutzte Kapazität ein. Ein Anbieter-
fehler berechtigt nicht dazu, erfundene Embeddings zurückzugeben oder ein leeres
Ergebnis als erfolgreich auszugeben.

Cloud-Bereitstellung, Host-Interoperabilität und Service-Level-Ziele erfordern
Prüfungen in der jeweiligen Umgebung.

## Capstone-Bewertung

| Aufgabe | Abnahmenachweis |
| --- | --- |
| Offiziellen Client starten | Aktuelle Discovery sowie ein strukturierter Bericht mit den erwarteten Seed-Gesamtzahlen |
| MRTR demonstrieren | Fragerunde ohne Datenbankzugriff; Ergebnisse für Annahme und Abbruch akzeptieren |
| Nicht autorisierten Store zurückweisen | Kein Aufruf des Repository-/Anbieters und eine explizite Fehlermeldung |
| SQL-Bindung und/Kontext überprüfen | Offline-Vertragstests sowie ein echter RLS-Test mit einem Pool aus einer Verbindung |
| Abruf vergleichen | Autorisierte semantische/hybride Ergebnisse und ein gemessener Relevanzdatensatz mit echten Embeddings |
| Eine Abfrage optimieren | Vorher- und/Nachher-Pläne, gleiche Korrektheit, realistische Latenzdaten |
| Anwendung paketieren | Geprüfter Image-Inhalt, Laufzeit ohne Root-Rechte, keine eingebetteten Zugangsdaten |
| Remote-Bereitstellung entwerfen | Getestete Token-,/Origin- und/Mandantengrenze vor Freigabe des Ingress |
| Betrieb üben | Wiederherstellungsergebnis, Rollback-Kriterien, Alarmverantwortliche und bereinigte Telemetrie |

Schließen Sie alle zutreffenden Prüfungen ab, bevor Sie den Capstone als abgeschlossen betrachten.
Eine bestandene Offline-Testsuite belegt allein weder das Verhalten einer Live-Datenbank noch das/Cloud-Verhalten
oder die Produktionsreife.

## Verantwortungsvoll beitragen

Reichen Sie Änderungen mit einer minimalen Reproduktion, der aktuellen SDK-/Spezifikationsrevision, expliziten
Testbefehlen und der Quelle jedes Beispiels ein. Nutzen Sie die
[Beitragsrichtlinien](../../CONTRIBUTING.md) des Repositorys und die
[Sicherheitsrichtlinie](../../SECURITY.md) für den passenden Meldeweg.

Ergänzen Sie für weitere Arbeiten einen klar begrenzten Geschäftsbericht oder bewerten Sie eine andere
Abrufstrategie. Erweitern Sie den Server nicht auf beliebige SQL-Abfragen, nur um
die Demo flexibler zu gestalten.

## Was Sie gelernt haben

Der gesamte Ablauf verbindet aktuelle MCP-Mechanismen, explizite Berechtigungen, ein kohärentes
Datenbankmodell, echte Abrufadapter und faktenbasierte Betriebsabläufe.
[Zurück: Überwachung](../11-Monitoring/README.md) |
[Weiter: Modul 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->