# MCP-Sicherheitskurzübersicht

Diese Lektion behandelt [MCP-Spezifikation 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau:** Referenz für Fortgeschrittene. **Geschätzte Dauer:** 30 Minuten, ohne
Einrichtung.

**Voraussetzungen:** Schließe zuerst die [Sicherheitslektion](./README.md) ab. Die
des Tokens **Zielgruppe** identifiziert den Dienst, für den es bestimmt ist; sein **Umfang**
benennt einen zulässigen Vorgang. Weitere Informationen zu OAuth- und Anfragebegriffen findest du unter [Begriffe für Fortgeschrittene](./README.md#terms-for-the-advanced-references)
.

## Lernziele

Nach der Lektüre dieser Referenz kannst du:

- Authentifizierungs-, Autorisierungs- und Eingabeprüfungen für ein Tool identifizieren.
- Erklären, warum ein Status-Handle oder Inhaltsfilter keine Berechtigung erteilt.

## Verwendung dieser Referenz

Konzentriere dich bei einer ersten Prüfung auf die obligatorischen Kontrollen, die Eingabevalidierung,
die Authentifizierung und den Anwendungsstatus. Die übrigen Abschnitte enthalten optionale
Ideen für komplexere Bereitstellungen und keine Liste von Produkten, die du installieren musst.
Wenn ein Tool beispielsweise eine Datei liest, prüfe, ob der Aufrufer diese Datei lesen darf
und ob der aufgelöste Pfad innerhalb des zulässigen Verzeichnisses bleibt.

**Prüfung:** Reicht ein nicht vorhersagbares Datei-Handle aus, um den Lesezugriff zu autorisieren?
Nein. Überprüfe den Aufrufer und dessen Zugriff auf genau diese Datei bei jeder Anfrage.
Nutze die [Kontrollreferenz](./mcp-security-controls.md) für eine ausführlichere Prüfung.

Dieser umfassende Leitfaden beschreibt bewährte grundlegende Sicherheitspraktiken für die
Implementierung von Model Context Protocol (MCP) -Systemen auf Grundlage der
**MCP-Spezifikation 2026-07-28** und aktueller Industriestandards. Diese
Praktiken befassen sich sowohl mit herkömmlichen Sicherheitsproblemen als auch mit KI-spezifischen Bedrohungen, die
für MCP-Bereitstellungen typisch sind.

Verwende die [MCP- `2026-07-28` Spezifikation](https://modelcontextprotocol.io/specification/2026-07-28/),
[Autorisierungsanforderungen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
und die [offiziellen Sicherheitshinweise](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
als Quelle für Protokollanforderungen.

## Aktuelles Anfragemodell

Sende bei jeder Anfrage die reservierte Protokollversion, die Clientidentität und die Funktionen in
`_meta` bei jeder Anfrage. Für HTTP ist außerdem `MCP-Protocol-Version`,
`Mcp-Method`erforderlich, und `Mcp-Name` für benannte Vorgänge. Verwende `server/discover`;
es gibt keinen Handshake und keine Protokollsitzung. Validiere Host und Origin vor dem
Dispatch. Verwende `resultType` sowie private Cache-Hinweise für aufruferabhängige Daten.

Verwende MRTR für zusätzliche Eingaben, autorisiere jeden Wiederholungsversuch erneut und binde geschützte
`requestState` an den Prinzipal, den Vorgang und den Ablaufzeitpunkt. Behandle Toolausgaben und
Ressourcentext als nicht vertrauenswürdige Daten. Verwende explizite Argumente und an den Prinzipal gebundene
Handles statt einer Verbindung für den Anwendungsstatus. Siehe die
[vollständige Checkliste zum Anfragemodell](./README.md#secure-the-current-request-model)
und das [Autorisierungsbeispiel](./samples/cimd-dcr-auth/README.md).

## Kritische Sicherheitsanforderungen

### Obligatorische Sicherheitskontrollen (MUSS-Anforderungen)

1. **Tokenvalidierung**: MCP-Server **DÜRFEN NICHT** Tokens akzeptieren, die nicht ausdrücklich für den MCP-Server selbst ausgestellt wurden
2. **Autorisierungsprüfung**: MCP-Server, die Autorisierung implementieren, **MÜSSEN** ALLE eingehenden Anfragen überprüfen
3. **Einwilligung des Benutzers**: MCP-Proxyserver, die statische Client-IDs von Drittanbietern verwenden, **MÜSSEN** vor der Weiterleitung eines Autorisierungsablaufs für jeden MCP-Client eine ausdrückliche Einwilligung einholen
4. **Sicherheit von Status-Handles**: MCP-Server **DÜRFEN NICHT** den Besitz eines
	Anwendungsstatus-Handles als Authentifizierung betrachten und **MÜSSEN** jede
	Anfrage autorisieren, bei der ein solches Handle verwendet wird

## Zentrale Sicherheitspraktiken

### 1. Eingabevalidierung und Bereinigung
- **Eingabevalidierung**: Validiere Toolargumente anhand von Schemas und Geschäftsregeln. Behandle abgerufene Inhalte als nicht vertrauenswürdig; allein durch Validierung lässt sich nicht jede Prompt-Injection verhindern.
- **Durchsetzung von Parameterschemas**: Implementiere eine strikte JSON-Schemavalidierung für alle Toolparameter und API-Eingaben
- **Inhaltsfilterung**: Verwende gegebenenfalls Erkennungstools wie Microsoft Prompt Shields und Azure Content Safety; ein positives Ergebnis garantiert nicht, dass Inhalte sicher sind
- **Bereinigung von Ausgaben**: Validiere und bereinige alle Modellausgaben, bevor sie Benutzern oder nachgelagerten Systemen angezeigt werden

### 2. Hervorragende Authentifizierung und Autorisierung  
- **Externe Identitätsanbieter**: Übertrage die Authentifizierung an etablierte Identitätsanbieter, (etwa Microsoft Entra ID oder OAuth-2.1-Anbieter,) anstatt eine benutzerdefinierte Authentifizierung zu implementieren
- **Clientregistrierung**: Bevorzuge Client-ID-Metadatendokumente oder eine Vorabregistrierung; verwende die veraltete dynamische Clientregistrierung nur aus Kompatibilitätsgründen
- **OAuth-Erkennung**: Veröffentliche Ressourcenmetadaten gemäß RFC 9728 und eine
  `resource_metadata` Challenge. Nimm RFC 8707 `resource` sowohl in Autorisierungs-
  als auch in Tokenanfragen auf
- **PKCE und Antwortvalidierung**: Verwende S256. Validiere einen vorhandenen `iss`
  gemäß RFC 9207 durch exakten Vergleich vor dem Tokenaustausch, auch wenn er nicht angekündigt wurde;
  lehne einen fehlenden `iss` Wert ab, wenn die Unterstützung angekündigt wurde
- **Ausstellergebundene Anmeldedaten**: Binde Registrierungen und Tokens an den Aussteller;
  registriere dich bei einem Wechsel des Autorisierungsservers erneut
- **Metadatenabruf**: Wende die CIMD-Identitäts-/umleitungsvalidierung und SSRF-
  Kontrollen für aufgelöste Adressen, Umleitungen, DNS-Änderungen, Größen und Zeitüberschreitungen an
- **Granulare Berechtigungen**: Implementiere granulare, auf einzelne Tools zugeschnittene Berechtigungen nach dem Prinzip der geringsten Privilegien
- **Verwaltung des Tokenlebenszyklus**: Verwende kurzlebige Zugriffstokens mit sicherer Rotation und ordnungsgemäßer Zielgruppenvalidierung
- **Mehr-Faktor-Authentifizierung**: Verlange MFA für den administrativen Zugriff durch Menschen; verwende geeignete nicht interaktive Anmeldedaten für Dienst-Workloads

### 3. Sichere Kommunikationsprotokolle
- **Transportschichtsicherheit**: Verwende HTTPS mit ordnungsgemäßer Zertifikatsvalidierung
	für MCP-Kommunikation über HTTP aus der Ferne; verwende Prozessisolation und Umgebungs-
	anmeldedaten für lokale stdio-Server
- **Ende-zu-Ende-Verschlüsselung**: Implementiere zusätzliche Verschlüsselungsebenen für besonders sensible Daten bei der Übertragung und im Ruhezustand
- **Zertifikatsverwaltung**: Sorge für ein ordnungsgemäßes Zertifikatslebenszyklusmanagement mit automatisierten Erneuerungsprozessen
- **Durchsetzung der Protokollversion**: Verwende MCP `2026-07-28`, füge die erforderlichen
	Versionsmetadaten in jede Anfrage ein und lehne nicht unterstützte Versionen ab

### 4. Erweiterte Ratenbegrenzung und Ressourcenschutz
- **Mehrschichtige Ratenbegrenzung**: Implementiere Ratenbegrenzungen nach Benutzer, Anmeldedaten,
  Vorgang, Tool und Ressource, um Missbrauch zu verhindern
- **Adaptive Ratenbegrenzung**: Verwende maschinelles Lernen für Ratenbegrenzungen, die sich an Nutzungsmuster und Bedrohungsindikatoren anpassen
- **Verwaltung von Ressourcenkontingenten**: Lege geeignete Grenzwerte für Rechenressourcen, Speichernutzung und Ausführungszeit fest
- **DDoS-Schutz**: Setze umfassende DDoS-Schutz- und Datenverkehrsanalysesysteme ein

### 5. Umfassende Protokollierung und Überwachung
- **Strukturierte Überwachungsprotokollierung**: Implementiere detaillierte, durchsuchbare Protokolle für alle MCP-Vorgänge, Toolausführungen und Sicherheitsereignisse
- **Sicherheitsüberwachung in Echtzeit**: Setze SIEM-Systeme mit KI-gestützter Anomalieerkennung für MCP-Workloads ein
- **Datenschutzkonforme Protokollierung**: Protokolliere Sicherheitsereignisse unter Einhaltung der Datenschutzanforderungen und -vorschriften
- **Integration in die Reaktion auf Sicherheitsvorfälle**: Verbinde Protokollierungssysteme mit automatisierten Workflows zur Reaktion auf Sicherheitsvorfälle

### 6. Verbesserte sichere Speicherpraktiken
- **Hardwaresicherheitsmodule**: Verwende HSM-gestützte Schlüsselspeicherung (Azure Key Vault, AWS CloudHSM) für kritische kryptografische Vorgänge
- **Verwaltung von Verschlüsselungsschlüsseln**: Implementiere eine ordnungsgemäße Rotation, Trennung und Zugriffskontrollen für Verschlüsselungsschlüssel
- **Verwaltung geheimer Schlüssel**: Speichere alle API-Schlüssel, Tokens und Anmeldedaten in spezialisierten Systemen zur Verwaltung geheimer Schlüssel
- **Datenklassifizierung**: Klassifiziere Daten nach Sensibilitätsstufen und wende geeignete Schutzmaßnahmen an

### 7. Erweiterte Tokenverwaltung
- **Verhinderung der Tokenweitergabe**: Untersage ausdrücklich Muster der Tokenweitergabe, die Sicherheitskontrollen umgehen
- **Zielgruppenvalidierung**: Überprüfe stets, ob die Zielgruppenangaben eines Tokens mit der vorgesehenen MCP-Serveridentität übereinstimmen
- **Anspruchsbasierte Autorisierung**: Implementiere eine granulare Autorisierung auf Grundlage von Tokenansprüchen und Benutzerattributen
- **Tokenbindung**: Validiere, dass Tokens für die vorgesehene MCP-Ressource bestimmt sind, und
	binde Anwendungsstatus-Handles serverseitig an den authentifizierten Prinzipal

### 8. Sicherer Anwendungsstatus

- **Kryptografische Status-Handles**: Erzeuge opake, nicht deterministische Handles
	für Status, der mehrere Anfragen umfasst
- **Bindung an den jeweiligen Benutzer**: Binde jedes Handle serverseitig an den authentifizierten
	Prinzipal; vertraue keiner vom Client übermittelten Benutzer-ID
- **Lebenszykluskontrollen**: Lasse Handles ablaufen und widerrufe sie; lege fest, wie Aufrufer
	mit veraltetem Status umgehen
- **Autorisierung bei jeder Anfrage**: Überprüfe die Autorisierung erneut, wenn ein Handle
	vorgelegt wird; ein Handle ist ein Bezeichner, keine Berechtigung

### 9. KI-spezifische Sicherheitskontrollen
- **Abwehr von Prompt-Injection**: Setze Microsoft Prompt Shields mit Spotlighting-, Abgrenzungs- und Data-Marking-Techniken ein
- **Verhinderung von Tool-Poisoning**: Validiere Toolmetadaten, überwache dynamische Änderungen und überprüfe die Integrität von Tools
- **Validierung von Modellausgaben**: Prüfe Modellausgaben auf potenzielle Datenlecks, schädliche Inhalte oder Verstöße gegen Sicherheitsrichtlinien
- **Schutz des Kontextfensters**: Implementiere Kontrollen, um Poisoning- und Manipulationsangriffe auf das Kontextfenster zu verhindern

### 10. Sicherheit der Toolausführung
- **Ausführungs-Sandboxing**: Führe Tools in containerisierten, isolierten Umgebungen mit Ressourcenbegrenzungen aus
- **Dateisystem-Sandbox**: Kanonisiere Pfade und löse symbolische Links auf, bevor du
  das zulässige Verzeichnis durchsetzt; ein Pfadparameter oder eine Ressourcen-URI ist keine Autorisierung
- **Trennung von Berechtigungen**: Führe Tools mit den minimal erforderlichen Berechtigungen und separaten Dienstkonten aus
- **Netzwerkisolation**: Implementiere die Netzwerksegmentierung für Umgebungen zur Toolausführung
- **Überwachung der Ausführung**: Überwache die Toolausführung auf anomales Verhalten, Ressourcennutzung und Sicherheitsverstöße

### 11. Kontinuierliche Sicherheitsvalidierung
- **Automatisierte Sicherheitstests**: Integriere Sicherheitstests in CI-/CD-Pipelines mit Tools wie GitHub Advanced Security
- **Schwachstellenmanagement**: Überprüfe regelmäßig alle Abhängigkeiten, einschließlich KI-Modellen und externen Diensten, auf Schwachstellen
- **Penetrationstests**: Führe regelmäßig Sicherheitsbewertungen durch, die gezielt MCP-Implementierungen prüfen
- **Sicherheitsüberprüfungen des Codes**: Führe verpflichtende Sicherheitsprüfungen für alle Änderungen an MCP-bezogenem Code ein

### 12. Lieferkettensicherheit für KI
- **Komponentenüberprüfung**: Überprüfe Herkunft, Integrität und Sicherheit aller KI-Komponenten (Modelle, Einbettungen, APIs)
- **Abhängigkeitsverwaltung**: Führe aktuelle Verzeichnisse aller Software- und KI-Abhängigkeiten mit Schwachstellenverfolgung
- **Vertrauenswürdige Repositorys**: Verwende für alle KI-Modelle, Bibliotheken und Tools verifizierte, vertrauenswürdige Quellen
- **Überwachung der Lieferkette**: Überwache KI-Dienstanbieter und Modellrepositorys kontinuierlich auf Kompromittierungen

## Erweiterte Sicherheitsmuster

### Hinweise zu älteren Funktionen

[Roots, Sampling, Logging und DCR sind veraltet, aber nicht entfernt](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Bevorzuge explizite Argumente, direkte APIs von LLM-Anbietern, stderr,/OpenTelemetry
sowie CIMD oder Vorabregistrierung. Für die beibehaltene Protokollprotokollierung gilt pro Anfrage
`_meta["io.modelcontextprotocol/logLevel"]`und nicht `logging/setLevel`.

### Zero-Trust-Architektur für MCP
- **Niemals vertrauen, immer überprüfen**: Implementiere eine kontinuierliche Überprüfung aller MCP-Teilnehmer
- **Mikrosegmentierung**: Isoliere MCP-Komponenten mit granularen Netzwerk- und Identitätskontrollen
- **Bedingter Zugriff**: Implementiere risikobasierte Zugriffskontrollen, die sich an Kontext und Verhalten anpassen
- **Kontinuierliche Risikobewertung**: Bewerte die Sicherheitslage dynamisch anhand aktueller Bedrohungsindikatoren

### Datenschutzwahrende KI-Implementierung
- **Datenminimierung**: Gib für jeden MCP-Vorgang nur die mindestens erforderlichen Daten frei
- **Differenzieller Datenschutz**: Implementiere datenschutzwahrende Techniken für die Verarbeitung sensibler Daten
- **Homomorphe Verschlüsselung**: Verwende fortgeschrittene Verschlüsselungstechniken für sichere Berechnungen mit verschlüsselten Daten
- **Föderiertes Lernen**: Implementiere verteilte Lernverfahren, die Datenlokalität und Datenschutz wahren

### Reaktion auf Sicherheitsvorfälle bei KI-Systemen
- **KI-spezifische Verfahren bei Sicherheitsvorfällen**: Entwickle Verfahren zur Reaktion auf Sicherheitsvorfälle, die auf KI- und MCP-spezifische Bedrohungen zugeschnitten sind
- **Automatisierte Reaktion**: Implementiere für häufige KI-Sicherheitsvorfälle automatisierte Eindämmungs- und Behebungsmaßnahmen  
- **Forensische Fähigkeiten**: Sorge für forensische Bereitschaft bei Kompromittierungen von KI-Systemen und Datenschutzverletzungen
- **Wiederherstellungsverfahren**: Lege Verfahren zur Wiederherstellung nach KI-Modell-Poisoning, Prompt-Injection-Angriffen und Dienstkompromittierungen fest

## Implementierungsressourcen und Standards

### 🏔️ Praktische Sicherheitsschulungen
- **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** – Umfassender praktischer Workshop zur Absicherung von MCP-Servern in Azure
- **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** – Referenzarchitektur und Implementierungshinweise zu den OWASP MCP Top 10

### Offizielle MCP-Dokumentation
- [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) – Aktuelle MCP-Protokollspezifikation
- [Bewährte MCP-Sicherheitspraktiken](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) – Offizielle Sicherheitshinweise
- [MCP-Autorisierungsspezifikation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) – HTTP-Autorisierungsmuster
- [MCP-Transporte](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) – Transportanforderungen

### Microsoft-Sicherheitslösungen
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) – Erweiterter Schutz vor Prompt-Injection
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) – Umfassende Filterung von KI-Inhalten
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) – Identitäts- und Zugriffsverwaltung für Unternehmen
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) – Sichere Verwaltung geheimer Schlüssel und Anmeldedaten
- [GitHub Advanced Security](https://github.com/security/advanced-security) – Sicherheitsüberprüfung von Lieferketten und Code

### Sicherheitsstandards und Frameworks
- [OAuth 2.1 Security Best Practices](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) – Aktuelle OAuth-Sicherheitshinweise
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) – Sicherheitsrisiken für Webanwendungen
- [OWASP Top 10 for LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) – KI-spezifische Sicherheitsrisiken
- [NIST-Rahmenwerk für das KI-Risikomanagement](https://www.nist.gov/itl/ai-risk-management-framework) - Umfassendes KI-Risikomanagement
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Informationssicherheits-Managementsysteme

### Implementierungsleitfäden und Tutorials
- [Azure API Management als MCP-Authentifizierungs-Gateway](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Authentifizierungsmuster für Unternehmen
- [Microsoft Entra ID mit MCP-Servern](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integration von Identitätsanbietern
- [Implementierung einer sicheren Token-Speicherung](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Best Practices für die Token-Verwaltung
- [Vertrauliche KI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Daten und Modelle während der Nutzung mit vertraulichem Computing schützen

### Weiterführende Sicherheitsressourcen
- [Microsoft Security Development Lifecycle](https://www.microsoft.com/sdl) - Sichere Entwicklungspraktiken
- [Leitfaden für Red Teams im KI-Bereich](https://learn.microsoft.com/security/ai-red-team/) - KI-spezifische Sicherheitstests
- [Bedrohungsmodellierung für KI-Systeme](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Methodik zur Bedrohungsmodellierung für KI
- [Datenschutztechnik für KI](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Datenschutzwahrende KI-Techniken

### Compliance und Governance
- [DSGVO-Compliance für KI](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Datenschutz-Compliance in KI-Systemen
- [Governance-Rahmenwerk für KI](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Implementierung verantwortungsvoller KI
- [SOC 2 für KI-Dienste](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Sicherheitskontrollen für KI-Dienstanbieter
- [HIPAA-Compliance für KI](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Compliance-Anforderungen für KI im Gesundheitswesen

### DevSecOps und Automatisierung
- [DevSecOps-Pipeline für KI](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Sichere KI-Entwicklungspipelines
- [Automatisierte Sicherheitstests](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Kontinuierliche Sicherheitsvalidierung
- [Sicherheit von Infrastructure as Code](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Sichere Bereitstellung von Infrastruktur
- [Containersicherheit für KI](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Sicherheit der Containerisierung von KI-Workloads

### Überwachung und Reaktion auf Sicherheitsvorfälle  
- [Azure Monitor für KI-Workloads](https://learn.microsoft.com/azure/azure-monitor/overview) - Umfassende Überwachungslösungen
- [Reaktion auf KI-Sicherheitsvorfälle](https://learn.microsoft.com/security/compass/incident-response-playbooks) - KI-spezifische Verfahren für Sicherheitsvorfälle
- [SIEM für KI-Systeme](https://learn.microsoft.com/azure/sentinel/overview) - Sicherheitsinformations- und Ereignismanagement
- [Microsoft Sentinel Threat Intelligence](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Integration von Threat-Intelligence-Feeds in die Sicherheitsüberwachung

## 🔄 Kontinuierliche Verbesserung

### Mit sich weiterentwickelnden Standards Schritt halten
- **Aktualisierungen der MCP-Spezifikation**: Offizielle Änderungen an der MCP-Spezifikation und Sicherheitshinweise verfolgen
- **Threat Intelligence**: Threat-Intelligence-Feeds und Schwachstellendatenbanken für KI abonnieren  
- **Engagement in der Community**: An Diskussionen und Arbeitsgruppen zur MCP-Sicherheit in der Community teilnehmen
- **Regelmäßige Bewertung**: Vierteljährliche Bewertungen der Sicherheitslage durchführen und die Praktiken entsprechend aktualisieren

### Mitwirkung an der MCP-Sicherheit
- **Sicherheitsforschung**: Zur MCP-Sicherheitsforschung und zu Programmen zur Offenlegung von Schwachstellen beitragen
- **Austausch bewährter Praktiken**: Sicherheitsimplementierungen und gewonnene Erkenntnisse mit der Community teilen
- **Standardentwicklung**: An der Entwicklung der MCP-Spezifikation und der Erstellung von Sicherheitsstandards mitwirken
- **Werkzeugentwicklung**: Sicherheitswerkzeuge und Bibliotheken für das MCP-Ökosystem entwickeln und teilen

---

*Dieses Dokument gibt die Best Practices für MCP-Sicherheit mit Stand vom 9. September 2026 wieder,
basierend auf der MCP-Spezifikation `2026-07-28`Sicherheitspraktiken sollten regelmäßig
überprüft werden, während sich das Protokoll und die Bedrohungslandschaft weiterentwickeln.*

## Fazit

Jeden Vorgang einzeln autorisieren, externe Inhalte als nicht vertrauenswürdig behandeln
und den Status schützen, ohne sich auf den Besitz eines Handles zu verlassen.

## Wie geht es weiter?

- Zurück: [Sicherheitslektion](./README.md)
- Optional als Nächstes: [Best Practices für MCP-Sicherheit](./mcp-security-best-practices.md)
- Zurück zu: [Übersicht über das Sicherheitsmodul](./README.md)
- Die Kernreise fortsetzen: [Einfache Authentifizierung](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->