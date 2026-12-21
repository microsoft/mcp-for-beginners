# Bewährte Sicherheitspraktiken für MCP

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau:** Referenz für Fortgeschrittene bis Experten. **Geschätzte Dauer:** 30 Minuten,
ohne Einrichtungszeit.

**Voraussetzungen:** Schließen Sie zuerst die [Sicherheitseinheit](./README.md) ab. Ein
**JWT** ist ein Tokenformat, das Claims enthält; seine Zielgruppe bezeichnet den vorgesehenen
Dienst und sein Scope bezeichnet zulässige Vorgänge. Die
[Begriffe für Fortgeschrittene](./README.md#terms-for-the-advanced-references) erläutern MRTR,
PKCE und Clientregistrierung.

## Lernziele

Nach der Lektüre dieser Referenz können Sie:

- Tokenvalidierung, Zuständigkeit für Status und Prüfungen von Tool-Inhalten unterscheiden.
- Auswählen, welche Abschnitte der Sicherheitscheckliste für eine Serverprüfung relevant sind.

## Einen Prüfpfad auswählen

Beginnen Sie mit Tokensicherheit, Status-Handles, KI-spezifischen Bedrohungen und Berechtigungen
(in den Abschnitten 1–4). Die Abschnitte 5–12 behandeln optionale Betriebs- und Unternehmens-
praktiken. Bestimmen Sie für jede Maßnahme die Komponente, die sie durchsetzt, und die
Nachweise, die Sie prüfen würden; eine Checkliste allein schützt keinen Server.

**Prüfung:** Wenn ein Aufrufer ein gültiges Token für einen anderen Server vorlegt, sollte
dieser Server es akzeptieren? Nein. Ein Token muss für diesen Server ausgestellt sein und dessen
Autorisierungsanforderungen erfüllen, einschließlich aller erforderlichen Scopes.

> **Wichtig:** Dieses Dokument entspricht der
> [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> und den offiziellen
> [Bewährten Sicherheitspraktiken für MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Befolgen Sie die [Autorisierungsspezifikation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
und die [aktuelle Checkliste zum Anforderungsmodell](./README.md#secure-the-current-request-model).
Verwenden Sie das [ausführbare Autorisierungsbeispiel](./samples/cimd-dcr-auth/README.md) um
die JWT-Validierung bei jeder Anfrage und vorgangsspezifische Scopes zu üben.

## Aktuelle Protokollgrenzen

MCP `2026-07-28` ist zustandslos: keine `initialize`, keine Protokollsitzungsheader und kein
eigenständiger GET-Datenstrom. Ermitteln Sie die Funktionen mit `server/discover` und senden Sie
die reservierten `_meta` Felder mit jeder Anfrage. Spiegeln Sie bei HTTP Version,
Methode und benannte Operation in `MCP-Protocol-Version`, `Mcp-Method`und
`Mcp-Name`wider. Validieren Sie `Host` und ein vorhandenes `Origin`.

Ergebnisse enthalten `resultType`; halten Sie aufruferspezifische Cache-Hinweise privat und
autorisieren Sie zwischengespeicherte Lesevorgänge erneut. Zusätzliche Eingaben verwenden MRTR, keine unabhängigen
serverinitiierten Anfragen. Binden Sie integritätsgeschützte `requestState` an den
Aufrufer, den ursprünglichen Vorgang und den Ablaufzeitpunkt; autorisieren Sie Wiederholungen erneut und erzwingen Sie
bei Bedarf die einmalige Verwendung.

## 🏔️ Praktische Sicherheitsschulung

Für praktische Implementierungserfahrung empfehlen wir den **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** – eine umfassende, angeleitete Expedition zur Absicherung von MCP-Servern in Azure. Der Workshop behandelt alle Risiken der OWASP MCP Top 10 anhand einer Methodik nach dem Muster „verwundbar → ausnutzen → beheben → überprüfen“.

Alle Praktiken in diesem Dokument entsprechen dem **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** mit Implementierungsleitlinien speziell für Azure.

## Grundlegende Sicherheitspraktiken für MCP-Implementierungen

Das Model Context Protocol bringt besondere Sicherheitsherausforderungen mit sich, die
über die traditionelle Softwaresicherheit hinausgehen. Diese Praktiken behandeln grundlegende
Anforderungen und MCP-spezifische Bedrohungen wie Prompt-Injection, Tool-
Poisoning, Hijacking von Status-Handles, Confused-Deputy-Probleme und Token-
Passthrough-Schwachstellen.

### **VERBINDLICHE Sicherheitsanforderungen** 

**Kritische Anforderungen der MCP-Spezifikation:**

> **DARF NICHT**: MCP-Server **DÜRFEN NICHT** Tokens akzeptieren, die nicht ausdrücklich für den MCP-Server ausgestellt wurden
> 
> **MÜSSEN**: MCP-Server, die Autorisierung implementieren, **MÜSSEN** ALLE eingehenden Anfragen überprüfen
>  
> **DARF NICHT**: MCP-Server **DÜRFEN NICHT** den Besitz eines Status-Handles als Authentifizierung behandeln
>
> **MÜSSEN**: MCP-Proxyserver, die eine statische Drittanbieter-Client-ID verwenden, **MÜSSEN**
> für jeden MCP-Client eine Zustimmung einholen, bevor sie die Autorisierung weiterleiten

---

## 1. **Tokensicherheit und Authentifizierung**

**Authentifizierungs- und Autorisierungskontrollen:**
   - **Sorgfältige Autorisierungsprüfung**: Führen Sie umfassende Prüfungen der Autorisierungslogik von MCP-Servern durch, um sicherzustellen, dass nur die vorgesehenen Benutzer und Clients auf Ressourcen zugreifen können
   - **Integration externer Identitätsanbieter**: Verwenden Sie etablierte Identitätsanbieter wie Microsoft Entra ID, statt eine eigene Authentifizierung zu implementieren
   - **Validierung der Token-Zielgruppe**: Prüfen Sie immer, ob Tokens ausdrücklich für Ihren MCP-Server ausgestellt wurden – akzeptieren Sie niemals Upstream-Tokens
   - **Ordnungsgemäßer Token-Lebenszyklus**: Implementieren Sie eine sichere Token-Rotation und Ablaufregeln und verhindern Sie Token-Wiederholungsangriffe
   - **Ressourcenermittlung**: Veröffentlichen Sie RFC-9728-Metadaten und eine `resource_metadata`
     Challenge; beziehen Sie RFC 8707 `resource` in Autorisierungs- und Tokenanfragen ein
   - **Bindung an den Aussteller**: Speichern Sie Registrierungen und Tokens nach Aussteller indiziert und
     registrieren Sie sie bei einem neu ausgewählten Autorisierungsserver erneut

**Sichere Speicherung von Tokens:**
   - Verwenden Sie für alle Geheimnisse Azure Key Vault oder vergleichbare sichere Anmeldedatenspeicher
   - Verschlüsseln Sie Tokens sowohl im Ruhezustand als auch bei der Übertragung
   - Rotieren Sie Anmeldedaten regelmäßig und überwachen Sie unbefugte Zugriffe

## 2. **Sicherheit von Status-Handles und Transport**

**Sichere Praktiken für den Anwendungsstatus:**

- **Opake Status-Handles**: Verwenden Sie sichere, nicht deterministische Handles für den
   Anwendungsstatus, der über mehrere Anfragen hinweg bestehen bleibt
- **Bindung an den jeweiligen Benutzer**: Binden Sie Handles serverseitig an den authentifizierten
   Prinzipal und weisen Sie eine Wiederverwendung durch andere Benutzer zurück
- **Lebenszyklusverwaltung**: Lassen Sie Handles ablaufen und widerrufen Sie sie, um das Schwachstellen-
   zeitfenster zu begrenzen
- **Autorisierung bei jeder Anfrage**: Behandeln Sie ein Status-Handle niemals als Authentifizierung;
   autorisieren Sie jede Anfrage, die ein solches Handle enthält

**Sicherheit der Transportschicht:**

- Schreiben Sie HTTPS für Remote-HTTP-Transporte in Produktionsumgebungen vor
- Verwenden Sie Prozessisolation und Umgebungsanmeldedaten für lokale stdio-Server
- Konfigurieren Sie aktuelles TLS mit ordnungsgemäßer Zertifikatsrotation und -validierung

## 3. **Schutz vor KI-spezifischen Bedrohungen** 🤖

**Abwehr von Prompt-Injection:**
   - **Microsoft Prompt Shields**: Setzen Sie AI Prompt Shields zur erweiterten Erkennung und Filterung bösartiger Anweisungen ein
   - **Eingabevalidierung**: Validieren Sie Argumente und setzen Sie die Autorisierung durch; Eingabevalidierung allein verhindert nicht jede Prompt-Injection- oder Confused-Deputy-Attacke
   - **Inhaltsgrenzen**: Behandeln Sie Tool-Ausgaben, Ressourcentexte und Metadaten als
     nicht vertrauenswürdige Daten. Trennzeichen und Klassifikatoren sind keine Autorisierungskontrollen

**Schutz vor Tool-Poisoning:**
   - **Validierung von Tool-Metadaten**: Implementieren Sie Integritätsprüfungen für Tool-Definitionen und überwachen Sie unerwartete Änderungen
   - **Überwachung dynamischer Tools**: Überwachen Sie das Laufzeitverhalten und richten Sie Warnmeldungen für unerwartete Ausführungsmuster ein
   - **Genehmigungsabläufe**: Verlangen Sie die ausdrückliche Zustimmung des Benutzers zu Änderungen an Tools und Funktionen

## 4. **Zugriffskontrolle und Berechtigungen**

**Prinzip der geringsten Berechtigung:**
   - Erteilen Sie MCP-Servern nur die Mindestberechtigungen, die für die vorgesehenen Funktionen erforderlich sind
   - Implementieren Sie eine rollenbasierte Zugriffskontrolle (RBAC) mit fein abgestuften Berechtigungen
   - Überprüfen Sie Berechtigungen regelmäßig und überwachen Sie kontinuierlich eine mögliche Rechteausweitung

**Laufzeit-Berechtigungskontrollen:**
   - Legen Sie Ressourcengrenzen fest, um Angriffe durch Ressourcenerschöpfung zu verhindern
   - Verwenden Sie Containerisolation für Tool-Ausführungsumgebungen  
   - Beschränken Sie den Dateisystemzugriff nach der Kanonisierung und der Auflösung symbolischer Links;
     explizite Pfadargumente und Ressourcen-URIs gewähren keine Berechtigung
   - Implementieren Sie zeitlich begrenzten Just-in-Time-Zugriff für Verwaltungsfunktionen

## 5. **Inhaltssicherheit und Überwachung**

**Implementierung der Inhaltssicherheit:**
   - **Integration von Azure Content Safety**: Verwenden Sie Azure Content Safety, um schädliche Inhalte, Jailbreak-Versuche und Richtlinienverstöße zu erkennen
   - **Verhaltensanalyse**: Implementieren Sie eine Laufzeitüberwachung des Verhaltens, um Anomalien bei der Ausführung von MCP-Servern und Tools zu erkennen
   - **Umfassende Protokollierung**: Protokollieren Sie alle Authentifizierungsversuche, Tool-Aufrufe und Sicherheitsereignisse in einer sicheren, manipulationssicheren Speicherung

**Kontinuierliche Überwachung:**
   - Richten Sie Echtzeitwarnungen für verdächtige Muster und unbefugte Zugriffsversuche ein  
   - Integrieren Sie SIEM-Systeme für eine zentrale Verwaltung von Sicherheitsereignissen
   - Führen Sie regelmäßig Sicherheitsaudits und Penetrationstests von MCP-Implementierungen durch

## 6. **Sicherheit der Softwarelieferkette**

**Komponentenüberprüfung:**
   - **Scannen von Abhängigkeiten**: Verwenden Sie automatisierte Schwachstellenscans für alle Softwareabhängigkeiten und KI-Komponenten
   - **Überprüfung der Herkunft**: Überprüfen Sie Herkunft, Lizenzierung und Integrität von Modellen, Datenquellen und externen Diensten
   - **Signierte Pakete**: Verwenden Sie kryptografisch signierte Pakete und überprüfen Sie Signaturen vor der Bereitstellung

**Sichere Entwicklungspipeline:**
   - **GitHub Advanced Security**: Implementieren Sie das Scannen nach Geheimnissen, die Abhängigkeitsanalyse und die statische CodeQL-Analyse
   - **CI/CD-Sicherheit**: Integrieren Sie Sicherheitsvalidierungen in automatisierte Bereitstellungspipelines
   - **Artefaktintegrität**: Implementieren Sie die kryptografische Überprüfung bereitgestellter Artefakte und Konfigurationen

## 7. **OAuth-Sicherheit und Vermeidung des Confused-Deputy-Problems**

**Implementierung von OAuth 2.1:**

- **PKCE**: Verwenden Sie den Autorisierungscode-Ablauf mit **S256**
- **Clientregistrierung**: Bevorzugen Sie Client-ID-Metadatendokumente oder
  eine Vorabregistrierung; verwenden Sie die veraltete dynamische Clientregistrierung nur als
  Fallback aus Kompatibilitätsgründen
- **Ausdrückliche Zustimmung**: MCP-Proxys, die eine statische Drittanbieter-Client-ID verwenden, müssen
  für jeden MCP-Client eine Zustimmung einholen, bevor sie die Autorisierung weiterleiten
- **Validierung der Redirect-URI**: Verlangen Sie eine exakte Prüfung der Redirect-URI und der Client-ID
- **Aussteller der Antwort**: Vergleichen Sie einen vorhandenen RFC-9207- `iss` exakt mit dem
  validierten Aussteller, der vor der Weiterleitung erfasst wurde, auch wenn er nicht angekündigt wurde.
  Weisen Sie einen fehlenden `iss` zurück, wenn die Unterstützung angekündigt wurde, und zwar vor dem Codeaustausch
- **SSRF bei CIMD und Ermittlung**: Validieren Sie die Metadatenidentität und Redirect-URIs.
  Beschränken Sie ausgehende Verbindungen, aufgelöste IP-Adressen, Weiterleitungen, DNS-Änderungen, Antwortgrößen und
  Zeitüberschreitungen; gehen Sie nicht davon aus, dass eine HTTPS-URL sicher abgerufen werden kann

### Hinweise zu älteren Funktionen

[Roots, Sampling, Logging und DCR sind veraltet](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
wurden in dieser Revision jedoch nicht entfernt. Bevorzugen Sie explizite Pfadargumente mit Beschränkung,
direkte Provider-APIs, stderr,/OpenTelemetry sowie CIMD oder Vorabregistrierung.
Wenn Protokoll-Logging beibehalten wird, setzen Sie `io.modelcontextprotocol/logLevel` in
jeder Anfrage das `_meta`; verwenden Sie keine dauerhafte Einstellung für die Protokollierungsebene.

**Proxy-Sicherheit:**

- Verhindern Sie die Umgehung der Autorisierung durch Ausnutzung einer statischen Client-ID
- Implementieren Sie ordnungsgemäße Zustimmungsabläufe für den Zugriff auf APIs von Drittanbietern
- Überwachen Sie den Diebstahl von Autorisierungscodes und unbefugten API-Zugriff

## 8. **Reaktion auf Vorfälle und Wiederherstellung**

**Fähigkeit zur schnellen Reaktion:**
   - **Automatisierte Reaktion**: Implementieren Sie automatisierte Systeme für die Rotation von Anmeldedaten und die Eindämmung von Bedrohungen
   - **Rollback-Verfahren**: Möglichkeit, schnell zu als zuverlässig bekannten Konfigurationen und Komponenten zurückzukehren
   - **Forensische Fähigkeiten**: Detaillierte Prüfprotokolle und Protokollierung zur Untersuchung von Vorfällen

**Kommunikation und Koordination:**
   - Klare Eskalationsverfahren für Sicherheitsvorfälle
   - Integration mit den Teams für die Reaktion auf Vorfälle der Organisation
   - Führen Sie regelmäßig Simulationen von Sicherheitsvorfällen und Planspiele durch

## 9. **Compliance und Governance**

**Einhaltung regulatorischer Vorgaben:**
   - Stellen Sie sicher, dass MCP-Implementierungen branchenspezifische Anforderungen erfüllen (DSGVO, HIPAA, SOC 2)
   - Implementieren Sie Datenklassifizierung und Datenschutzkontrollen für die KI-Datenverarbeitung
   - Führen Sie eine umfassende Dokumentation für Compliance-Prüfungen

**Änderungsmanagement:**
   - Formelle Sicherheitsprüfungen für alle Änderungen an MCP-Systemen
   - Versionskontrolle und Genehmigungsabläufe für Konfigurationsänderungen
   - Regelmäßige Compliance-Bewertungen und Lückenanalysen

## 10. **Erweiterte Sicherheitskontrollen**

**Zero-Trust-Architektur:**
   - **Vertrauen Sie niemals, überprüfen Sie immer**: Kontinuierliche Überprüfung von Benutzern, Geräten und Verbindungen
   - **Mikrosegmentierung**: Granulare Netzwerkkontrollen zur Isolierung einzelner MCP-Komponenten
   - **Bedingter Zugriff**: Risikobasierte Zugriffskontrollen, die sich an den aktuellen Kontext und das Verhalten anpassen

**Laufzeitschutz für Anwendungen:**
   - **Selbstschutz von Anwendungen zur Laufzeit (RASP)**: Setzen Sie RASP-Techniken zur Bedrohungserkennung in Echtzeit ein
   - **Überwachung der Anwendungsleistung**: Überwachen Sie Leistungsanomalien, die auf Angriffe hindeuten können
   - **Dynamische Sicherheitsrichtlinien**: Implementieren Sie Sicherheitsrichtlinien, die sich an die aktuelle Bedrohungslage anpassen

## 11. **Integration in das Microsoft-Sicherheitsökosystem**

**Umfassende Microsoft-Sicherheit:**
   - **Microsoft Defender for Cloud**: Verwaltung der Cloud-Sicherheitslage für MCP-Workloads
   - **Azure Sentinel**: Cloudnative SIEM- und SOAR-Funktionen für die erweiterte Bedrohungserkennung
   - **Microsoft Purview**: Data Governance und Compliance für KI-Workflows und Datenquellen

**Identitäts- und Zugriffsverwaltung:**
   - **Microsoft Entra ID**: Unternehmensweite Identitätsverwaltung mit Richtlinien für bedingten Zugriff
   - **Privileged Identity Management (PIM)**: Just-in-Time-Zugriff und Genehmigungsabläufe für Verwaltungsfunktionen
   - **Identitätsschutz**: Risikobasierter bedingter Zugriff und automatisierte Reaktion auf Bedrohungen

## 12. **Kontinuierliche Weiterentwicklung der Sicherheit**

**Auf dem neuesten Stand bleiben:**
   - **Überwachung der Spezifikation**: Überprüfen Sie regelmäßig Aktualisierungen der MCP-Spezifikation und Änderungen an Sicherheitshinweisen
   - **Bedrohungsanalysen**: Integration KI-spezifischer Bedrohungsdaten und Kompromittierungsindikatoren
   - **Engagement in der Sicherheitsgemeinschaft**: Aktive Beteiligung an der MCP-Sicherheitsgemeinschaft und an Programmen zur Offenlegung von Schwachstellen

**Adaptive Sicherheit:**
   - **Sicherheit durch maschinelles Lernen**: Verwenden Sie ML-basierte Anomalieerkennung, um neuartige Angriffsmuster zu identifizieren
   - **Prädiktive Sicherheitsanalysen**: Implementieren Sie Vorhersagemodelle zur proaktiven Erkennung von Bedrohungen
   - **Sicherheitsautomatisierung**: Automatisierte Aktualisierung von Sicherheitsrichtlinien auf Grundlage von Bedrohungsdaten und Änderungen der Spezifikation

---

## **Wichtige Sicherheitsressourcen**

### **Offizielle MCP-Dokumentation**
- [MCP-Spezifikation (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Bewährte Sicherheitspraktiken für MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP-Autorisierungsspezifikation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP-Ressourcen zur MCP-Sicherheit**
- [OWASP-Leitfaden zur MCP-Sicherheit in Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Umfassende OWASP Top 10 für MCP mit Implementierung in Azure
- [OWASP Top 10 für MCP](https://owasp.org/www-project-mcp-top-10/) - Offizielle Sicherheitsrisiken für MCP
- [Workshop des MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktische Sicherheitsschulung für MCP in Azure

### **Microsoft-Sicherheitslösungen**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra ID Security](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Sicherheitsstandards**
- [Bewährte Sicherheitspraktiken für OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 für große Sprachmodelle](https://genai.owasp.org/)
- [NIST-Rahmenwerk für KI-Risikomanagement](https://www.nist.gov/itl/ai-risk-management-framework)

### **Implementierungsleitfäden**
- [MCP-Authentifizierungs-Gateway für Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID mit MCP-Servern](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Sicherheitshinweis:** Die Sicherheitspraktiken für MCP entwickeln sich rasant. Prüfen Sie stets
> anhand der aktuellen [MCP-Spezifikation](https://modelcontextprotocol.io/specification/2026-07-28/)
> sowie der [offiziellen Sicherheitsdokumentation](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> vor der Implementierung.

## Fazit

Tokenvalidierung, Zugriffsentscheidungen, Prüfungen der Statusinhaberschaft und Inhaltsprüfung
schützen unterschiedliche Grenzen. Keine dieser Maßnahmen ersetzt die anderen.

## Wie geht es weiter?

- Vorherige: [Sicherheitskurzübersicht](./mcp-best-practices.md)
- Optional als Nächstes: [MCP-Sicherheitskontrollen](./mcp-security-controls.md)
- Zurück zu: [Übersicht über das Sicherheitsmodul](./README.md)
- Setzen Sie den Kernpfad fort: [Einfache Authentifizierung](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->