# Bereitstellungsstrategien

Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie CPython **3.13.17**, **mcp 2.3.0**, und optional Inspector **2.18.0**.
In diesem Schritt wird die [gemeinsame lokale App](../solution/README.md), anschließend
wird eine separate Abnahmeübung für die Remote-Bereitstellung definiert.
Planen Sie 45–90 Minuten ein, ohne Einrichtung und Bereitstellung. Lesen Sie
[Tests](../08-Testing/README.md) zuerst. Zum Erstellen des optionalen Images benötigen Sie
Docker; für den echten Datenbankzugriff ist Übung 04 erforderlich. Die Remote-Bereitstellung ist eine Design-
Übung, die zusätzliche Implementierung und genehmigte Azure-Ressourcen erfordert.

## Lernziele

- Packen Sie den Server mit einem mehrstufigen Container-Build.
- Planen Sie die Bereitstellung auf Azure Container Apps mit sicherer Netzwerkkonfiguration.
- Konfigurieren Sie die Verfügbarkeit und Wiederherstellung von PostgreSQL.
- Entwerfen Sie Bereitstellungspipelines und Freigabegates.
- Skalieren Sie anhand gemessener Ressourcengrenzen.
- Überwachen Sie Bereitstellungen und üben Sie ein Rollback.

## Die stdio-App paketieren

Lesen Sie [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) und
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Der Build verwendet CPython 3.13.17,
installiert festgelegte direkte Abhängigkeiten in einer virtuellen Umgebung der Build-Stage
und kopiert nur den Laufzeitquellcode in ein finales Image, das nicht als Root ausgeführt wird. Es schließt `.env`,
Testdateien, Caches und die lokale virtuelle Umgebung aus.

Führen Sie `solution`auf einem Rechner aus, auf dem Sie Docker installiert haben:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Der zweite Befehl ist ein stdio-Prozess, der auf einen MCP-Client wartet. Er
veröffentlicht keinen Port und erstellt keinen HTTP-Dienst. Lassen Sie ihn von einem kompatiblen Host starten
`docker run --rm --interactive` mit weitergereichten Umgebungsvariablen oder übermitteln Sie ihm Anfragen
über einen Testclient. Verwenden Sie kein Pseudo-TTY, da dies die stdio-Frame-Struktur beschädigen kann.

Die Datenbankverbindung muss **vom Container aus**; Der Container
`localhost` erreichbar sein, nicht der PostgreSQL-Listener des Hosts. Verwenden Sie eine genehmigte private
Verbindung und eine ordnungsgemäße TLS-Konfiguration. Legen Sie eine gemeinsam genutzte Datenbank nicht auf
allen Schnittstellen offen, nur damit das Beispiel eine Verbindung herstellen kann.

Das sales/Schema/benötigt für die Health-Tools keine Anbieteranmeldedaten. Die Containersuche
benötigt zusätzlich eine genehmigte nicht interaktive Entra-Anmeldeinformation oder eine
verwaltete Identität auf einem geeigneten Host. Die Azure-CLI-Anmeldung auf dem Entwicklerrechner
ist nicht automatisch im Image verfügbar. Hinterlegen Sie niemals Anmeldedaten in Image-Layern.

Erstellen, starten und scannen Sie den Container in Ihrer Umgebung. Eine syntaktisch gültige
Dockerfile beweist nicht, dass das Basis-Image, die Binär-Wheels oder das Containernetzwerk
auf jeder Plattform funktionieren.

## Eine Remote-Bereitstellung auf Container Apps entwerfen

Azure Container Apps erwartet einen Ingress-/Listener-Workload; ein stdio-Prozess
ist kein Netzwerkserver. Stellen Sie dieses Image nicht hinter einem öffentlichen Ingress bereit und
bezeichnen Sie es als funktionierenden MCP-Endpunkt. **Ingress** ist die Route, über die Netzwerkanfragen
in einen Dienst gelangen; ein **Listener** nimmt diese Anfragen an einem Port entgegen.

Implementieren und testen Sie für die Übung zur Remote-Erweiterung zuerst die
[HTTP-Autorisierungsgrenze](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Verwenden Sie die aktuelle zustandslose Streamable-HTTP-App des offiziellen SDK mit anfragebezogener
Identität. Lassen Sie Autorisierungsmetadaten wie erforderlich öffentlich, schützen Sie Tool-Routen
und validieren Sie Host/und Origin auf der geeigneten Ebene. Verwenden Sie keine Verbindungs-
Affinität, kein Sitzungscookie und keinen instanzglobalen Mandanten zur Übertragung von Berechtigungen.

Mit genehmigten Azure-Tools und einer geprüften Infrastrukturvorlage:

1. Wählen Sie das vorgesehene Abonnement,/die Ressourcengruppe, Region und das private Netzwerk,
   die Registry und das Budget aus. Prüfen Sie die vorgeschlagenen Änderungen, bevor Sie Ressourcen erstellen.
1. Erstellen Sie/und scannen Sie ein Image für die authentifizierte HTTP-Erweiterung; erfassen Sie dessen unveränderlichen
   Digest, die Abhängigkeitsauflösung, die Quellrevision und Protokollnachweise.
1. Stellen Sie PostgreSQL Flexible Server mit privater Konnektivität und TLS bereit,
   aktivieren Sie eine genehmigte Version der pgvector-Erweiterung und trennen Sie Bereitstellungs-,
   Ingestion- und schreibgeschützte Laufzeitidentitäten.
1. Konfigurieren Sie eine verwaltete Identität für den Zugriff auf Azure OpenAI und Secret-Referenzen für
   alle verbleibenden Anmeldedaten. Speichern Sie keine Verbindungszeichenfolgen in der Quellcodeverwaltung.
1. Konfigurieren Sie den Container-Apps-Listener,/den Zielport und die explizite Ingress-Richtlinie,
   Anforderungs-Timeouts, Ressourcengrenzen und Metadaten des Autorisierungsservers.
1. Stellen Sie in einer eingeschränkten Staging-Umgebung bereit und führen Sie Protokoll-, Token-,
   Origin- und/Host-, Mandantenisolations-, Abbruch- und Abhängigkeitsfehlertests aus.
1. Befördern Sie die Bereitstellung erst nach erfolgreichem Bestehen dieser Prüfungen; behalten Sie das vorherige Image/und die Konfiguration
   für ein Rollback bei. Entfernen Sie nicht verwendete Übungsressourcen gemäß dem genehmigten Verfahren.

Dies sind betreibergeführte Aufgaben, keine ausgeführten Bereitstellungsbefehle und keine
produktionsreife Infrastrukturvorlage. Durch die standardmäßigen Labortests werden keine Azure-Ressourcen und keine kostenpflichtige
Bereitstellung erstellt.

## Skalierung und Verfügbarkeit begrenzen

Bemessen Sie die potenzielle Gesamtzahl der Verbindungen als **Anzahl der Replikate mal maximale Poolgröße,**,
und lassen Sie Spielraum für Administration, Migrationen und Ingestion. Skalieren Sie anhand
gemessener gleichzeitiger Workloads, Pool-Wartezeiten, Latenz und Anbieterquoten, nicht
allein anhand der CPU-Auslastung. Vermeiden Sie Retry-Stürme nach Drosselung durch Anbieter oder Datenbank-Failover.

Aktivieren Sie die von der Organisation vorgeschriebene PostgreSQL-Hochverfügbarkeit (HA),
Point-in-Time-Wiederherstellung,
Wartungsfenster und Backup-Aufbewahrung. Testen Sie Wiederherstellung und Failover anhand
der tatsächlichen Serviceebene; HA-Verfügbarkeit garantiert nicht die Korrektheit der Anwendung.
Auch schreibgeschützte Anwendungstransaktionen benötigen sichere Wiederholungs- und
Abbruchrichtlinien.

## Eine Bereitstellungspipeline definieren

Verwenden Sie CI, um die App zu installieren,/zu testen, SQL/zu parsen, die Konfiguration zu prüfen, das
Image zu erstellen und zu scannen sowie ein unveränderliches Artefakt zu veröffentlichen. Halten Sie die Bereitstellung in einer geschützten Stage
mit expliziter Umgebungsfreigabe, eingeschränkter Identität und Rollback-Kriterien.
Übergeben Sie keine geschützten Geheimnisse an Jobs, die nicht vertrauenswürdigen Code ausführen.

Überwachen Sie nach der Bereitstellung die Tool-Fehlerrate, p95-Latenz, Wartezeit im Datenbankpool,
Drosselung durch Anbieter und Ablehnungen aufgrund von Store-Isolation. Prüfen Sie die Protokollrevision
erneut am tatsächlichen Ingress; ein lokaler SDK-Test belegt nicht das Verhalten des Gateways.

## Übung

Erstellen Sie einen Abnahmenachweis für eine Staging-Bereitstellung: Quellrevision, Image-
Digest, Diensteinstellungen, Authentifizierungs-Aussteller,/Zielgruppe,/Scopes, Datenbankrolle, Replikat-
und Verbindungslimits, ausgeführte Negativtests, Wiederherstellungsnachweis und
Rollback-Verantwortlicher. Bezeichnen Sie die Bereitstellung nicht als produktionsreif, bevor die erforderlichen
Prüfungen abgeschlossen sind.

Verständnisfrage: Das bereitgestellte Image spricht stdio und hat keinen HTTP-
Listener. Ein öffentlicher Ingress allein kann es nicht in einen authentifizierten MCP-Server verwandeln.

## Wahlfach: denselben Aufruf auf zwei echten Replikaten ausführen

[Führen Sie denselben Aufruf auf zwei echten Replikaten aus](two-replicas/README.md) (45–60 Min.)
startet zwei separate Serverprozesse hinter einem Round-Robin-Proxy mit einem
gemeinsamen Store. Sie starten während der Sequenz ein Replikat neu und wiederholen sicher mit einem
Operationsschlüssel, verfolgen einen W3C-Trace über beide Replikate hinweg und wandeln gemessene
Werte in Kosteneingaben um. Die Azure Container Apps-Vorlage ist optional und
budgetbegrenzt; die bewerteten Prüfungen werden lokal ausgeführt.

## Was Sie gelernt haben

Paketierung, Netzwerkbetrieb, Authentifizierung und Cloud-Betrieb sind unterschiedliche
Aufgaben. [Zurück: VS Code-Integration](../09-VS-Code/README.md) |
[Weiter: Überwachung](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->