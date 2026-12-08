# MCP-Sicherheitskurzreferenz

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau:** Referenz für Fortgeschrittene. **Geschätzte Dauer:** 30 Minuten, ohne
Einrichtung.

**Voraussetzungen:** Schließen Sie zuerst die [Sicherheitslektion](./README.md) ab. Die
für ein Token angegebene **Audience** bezeichnet den Dienst, für den es bestimmt ist; sein **Scope**
benennt eine zulässige Operation. Erläuterungen zu [weiterführenden Begriffen](./README.md#terms-for-the-advanced-references)
aus OAuth und zu Anfragen finden Sie dort.

## Lernziele

Nach der Lektüre dieser Referenz können Sie:

- Prüfungen für Authentifizierung, Autorisierung und Eingabeverarbeitung eines Tools identifizieren.
- Erklären, warum ein Zustands-Handle oder Inhaltsfilter keine Berechtigung erteilt.

## Verwendung dieser Referenz

Konzentrieren Sie sich bei einer ersten Prüfung auf die verpflichtenden Kontrollen, die Eingabevalidierung,
die Authentifizierung und den Anwendungszustand. Die übrigen Abschnitte enthalten optionale
Ideen für komplexere Bereitstellungen, keine Liste zwingend zu installierender Produkte.
Wenn ein Tool beispielsweise eine Datei liest, prüfen Sie, ob der Aufrufende sie lesen darf
und ob der aufgelöste Pfad innerhalb des zulässigen Verzeichnisses bleibt.

**Kontrollfrage:** Reicht ein nicht vorhersagbares Datei-Handle aus, um den Lesezugriff zu autorisieren?
Nein. Prüfen Sie bei jeder Anfrage den Aufrufenden und dessen Zugriff auf genau diese Datei.
Für eine vertiefte Prüfung nutzen Sie die [Kontrollreferenz](./mcp-security-controls.md) als Leitfaden.

Dieser umfassende Leitfaden beschreibt wesentliche bewährte Sicherheitspraktiken für die
Implementierung von Model Context Protocol (MCP) Systemen auf Grundlage der
**MCP-Spezifikation 2026-07-28** und aktueller Branchenstandards. Diese
Praktiken behandeln sowohl herkömmliche Sicherheitsfragen als auch KI-spezifische Bedrohungen,
die für MCP-Bereitstellungen charakteristisch sind.

Nutzen Sie die [MCP- `2026-07-28` Spezifikation](https://modelcontextprotocol.io/specification/2026-07-28/),
[Autorisierungsanforderungen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
und die [offiziellen Sicherheitshinweise](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
als Quellen für die Protokollanforderungen.

## Aktuelles Anfragemodell

Senden Sie die reservierte Protokollversion, Client-Identität und Fähigkeiten in
`_meta` bei jeder Anfrage. HTTP erfordert außerdem `MCP-Protocol-Version`,
`Mcp-Method`, und `Mcp-Name` für benannte Operationen. Verwenden Sie `server/discover`;
es gibt keinen Handshake und keine Protokollsitzung. Validieren Sie Host und Origin vor der
Weiterleitung. Verwenden Sie `resultType` und private Cache-Hinweise für aufruferspezifische Daten.

Verwenden Sie MRTR für zusätzliche Eingaben, autorisieren Sie jeden erneuten Versuch und binden Sie geschützte
`requestState` an ihren Principal, ihre Operation und ihre Ablaufzeit. Behandeln Sie Tool-Ausgaben und
Ressourcentexte als nicht vertrauenswürdige Daten. Verwenden Sie für den Anwendungszustand explizite Argumente und an den Principal gebundene
Handles statt einer Verbindung. Siehe die
[vollständige Checkliste zum Anfragemodell](./README.md#secure-the-current-request-model)
und das [Autorisierungsbeispiel](./samples/cimd-dcr-auth/README.md).

## Kritische Sicherheitsanforderungen

### Verpflichtende Sicherheitskontrollen (MUSS-Anforderungen)

1. **Tokenvalidierung**: MCP-Server **DÜRFEN NICHT** Tokens akzeptieren, die nicht ausdrücklich für den MCP-Server selbst ausgestellt wurden
2. **Autorisierungsprüfung**: MCP-Server, die Autorisierung implementieren, **MÜSSEN** ALLE eingehenden Anfragen prüfen
3. **Zustimmung der Benutzer**: MCP-Proxyserver, die statische Client-IDs von Drittanbietern verwenden, **MÜSSEN** die ausdrückliche Zustimmung für jeden MCP-Client einholen, bevor sie einen Autorisierungsablauf weiterleiten
4. **Sicherheit von Zustands-Handles**: MCP-Server **DÜRFEN NICHT** den Besitz eines
	Anwendungszustands-Handles als Authentifizierung behandeln und **MÜSSEN** jede
	Anfrage autorisieren, die ein solches Handle verwendet

## Grundlegende Sicherheitspraktiken

### 1. Eingabevalidierung und -bereinigung
- **Eingabevalidierung**: Validieren Sie Tool-Argumente anhand von Schemata und Geschäftsregeln. Behandeln Sie abgerufene Inhalte als nicht vertrauenswürdig; Validierung allein kann nicht jede Prompt-Injection verhindern.
- **Durchsetzung von Parameterschemata**: Implementieren Sie eine strenge JSON-Schema-Validierung für alle Tool-Parameter und API-Eingaben
- **Inhaltsfilterung**: Verwenden Sie gegebenenfalls Erkennungstools wie Microsoft Prompt Shields und Azure Content Safety; ein unauffälliges Ergebnis garantiert nicht, dass Inhalte sicher sind
- **Ausgabebereinigung**: Validieren und bereinigen Sie alle Modellausgaben, bevor Sie sie Benutzern oder nachgelagerten Systemen bereitstellen

### 2. Optimale Authentifizierung und Autorisierung  
- **Externe Identitätsanbieter**: Delegieren Sie die Authentifizierung an etablierte Identitätsanbieter (Microsoft Entra ID, OAuth 2.1-Anbieter) anstatt eine eigene Authentifizierung zu implementieren
- **Client-Registrierung**: Bevorzugen Sie Client ID Metadata Documents oder Vorabregistrierung; verwenden Sie die veraltete Dynamic Client Registration nur aus Kompatibilitätsgründen
- **OAuth-Ermittlung**: Veröffentlichen Sie Ressourcenmetadaten gemäß RFC 9728 und eine
  `resource_metadata` Challenge. Nehmen Sie RFC 8707 `resource` sowohl in
  Autorisierungs- als auch in Tokenanfragen auf
- **PKCE und Antwortvalidierung**: Verwenden Sie S256. Validieren Sie ein vorhandenes RFC 9207 `iss`
  vor dem Tokenaustausch durch exakten Vergleich, auch wenn die Unterstützung nicht angekündigt wurde;
  weisen Sie eine fehlende `iss` zurück, wenn die Unterstützung angekündigt wurde
- **Ausstellergebundene Zugangsdaten**: Binden Sie Registrierungen und Tokens an den Aussteller;
  registrieren Sie sich beim Wechsel des Autorisierungsservers erneut
- **Abruf von Metadaten**: Wenden Sie CIMD-Identitäts/Weiterleitungsvalidierung und SSRF
  Kontrollen für aufgelöste Adressen, Weiterleitungen, DNS-Änderungen, Größen und Zeitüberschreitungen an
- **Feingranulare Berechtigungen**: Implementieren Sie granulare, toolspezifische Berechtigungen nach dem Prinzip der geringsten Rechte
- **Token-Lebenszyklusverwaltung**: Verwenden Sie kurzlebige Zugriffstokens mit sicherer Rotation und korrekter Audience-Validierung
- **Multi-Faktor-Authentifizierung**: Verlangen Sie MFA für administrative Zugriffe durch Menschen; verwenden Sie geeignete nicht interaktive Zugangsdaten für Dienst-Workloads

### 3. Sichere Kommunikationsprotokolle
- **Transportschichtsicherheit**: Verwenden Sie HTTPS mit korrekter Zertifikatsvalidierung
	für die entfernte HTTP-MCP-Kommunikation; verwenden Sie Prozessisolierung und Umgebungs-
	Zugangsdaten für lokale stdio-Server
- **Ende-zu-Ende-Verschlüsselung**: Implementieren Sie zusätzliche Verschlüsselungsschichten für hochsensible Daten bei der Übertragung und Speicherung
- **Zertifikatsverwaltung**: Sorgen Sie für eine ordnungsgemäße Verwaltung des Zertifikatslebenszyklus mit automatisierten Erneuerungsprozessen
- **Durchsetzung der Protokollversion**: Verwenden Sie MCP `2026-07-28`, fügen Sie die erforderlichen
	Versionsmetadaten jeder Anfrage hinzu und weisen Sie nicht unterstützte Versionen zurück

### 4. Erweiterte Ratenbegrenzung und Ressourcenschutz
- **Mehrschichtige Ratenbegrenzung**: Implementieren Sie Ratenbegrenzungen nach Benutzer, Zugangsdaten,
  Operation, Tool und Ressource, um Missbrauch zu verhindern
- **Adaptive Ratenbegrenzung**: Verwenden Sie eine auf maschinellem Lernen basierende Ratenbegrenzung, die sich an Nutzungsmuster und Bedrohungsindikatoren anpasst
- **Ressourcenquotenverwaltung**: Legen Sie geeignete Grenzwerte für Rechenressourcen, Speichernutzung und Ausführungszeit fest
- **DDoS-Schutz**: Setzen Sie umfassende DDoS-Schutz- und Datenverkehrsanalysesysteme ein

### 5. Umfassende Protokollierung und Überwachung
- **Strukturierte Audit-Protokollierung**: Implementieren Sie detaillierte, durchsuchbare Protokolle für alle MCP-Operationen, Tool-Ausführungen und Sicherheitsereignisse
- **Sicherheitsüberwachung in Echtzeit**: Setzen Sie SIEM-Systeme mit KI-gestützter Anomalieerkennung für MCP-Workloads ein
- **Datenschutzkonforme Protokollierung**: Protokollieren Sie Sicherheitsereignisse unter Beachtung der Datenschutzanforderungen und -vorschriften
- **Integration der Vorfallreaktion**: Verbinden Sie Protokollierungssysteme mit automatisierten Workflows zur Vorfallreaktion

### 6. Verbesserte Verfahren für sichere Speicherung
- **Hardware-Sicherheitsmodule**: Verwenden Sie HSM-gestützte Schlüsselspeicherung (Azure Key Vault, AWS CloudHSM) für kritische kryptografische Operationen
- **Verwaltung von Verschlüsselungsschlüsseln**: Implementieren Sie angemessene Schlüsselrotation, Trennung und Zugriffskontrollen für Verschlüsselungsschlüssel
- **Verwaltung von Geheimnissen**: Speichern Sie alle API-Schlüssel, Tokens und Zugangsdaten in dedizierten Systemen zur Verwaltung von Geheimnissen
- **Datenklassifizierung**: Klassifizieren Sie Daten nach ihrer Sensibilität und wenden Sie geeignete Schutzmaßnahmen an

### 7. Erweiterte Tokenverwaltung
- **Verhinderung der Tokenweitergabe**: Verbieten Sie ausdrücklich Tokenweitergabemuster, die Sicherheitskontrollen umgehen
- **Audience-Validierung**: Prüfen Sie stets, ob die Audience-Claims des Tokens der Identität des vorgesehenen MCP-Servers entsprechen
- **Claims-basierte Autorisierung**: Implementieren Sie eine feingranulare Autorisierung anhand von Token-Claims und Benutzerattributen
- **Tokenbindung**: Prüfen Sie, ob Tokens für die vorgesehene MCP-Ressource bestimmt sind, und
	binden Sie Anwendungszustands-Handles serverseitig an den authentifizierten Principal

### 8. Sicherer Anwendungszustand

- **Kryptografische Zustands-Handles**: Erzeugen Sie undurchsichtige, nicht deterministische Handles
	für anfrageübergreifenden Zustand
- **Benutzerspezifische Bindung**: Binden Sie jedes Handle serverseitig an den authentifizierten
	Principal; vertrauen Sie keiner vom Client übermittelten Benutzer-ID
- **Lebenszykluskontrollen**: Lassen Sie Handles ablaufen und widerrufen Sie sie; legen Sie fest, wie Aufrufende
	sich von veraltetem Zustand erholen
- **Autorisierung pro Anfrage**: Prüfen Sie die Autorisierung erneut, sobald ein Handle
	vorgelegt wird; ein Handle ist ein Name, kein Berechtigungsnachweis

### 9. KI-spezifische Sicherheitskontrollen
- **Abwehr von Prompt-Injection**: Setzen Sie Microsoft Prompt Shields mit Spotlighting, Trennzeichen und Datenmarkierungstechniken ein
- **Verhinderung von Tool-Poisoning**: Validieren Sie Tool-Metadaten, überwachen Sie dynamische Änderungen und prüfen Sie die Integrität von Tools
- **Validierung von Modellausgaben**: Prüfen Sie Modellausgaben auf möglichen Datenabfluss, schädliche Inhalte oder Verstöße gegen Sicherheitsrichtlinien
- **Schutz des Kontextfensters**: Implementieren Sie Kontrollen gegen Kontextfenstervergiftung und Manipulationsangriffe

### 10. Sicherheit der Tool-Ausführung
- **Sandboxing der Ausführung**: Führen Sie Tools in containerisierten, isolierten Umgebungen mit Ressourcenbegrenzungen aus
- **Dateisystem-Jail**: Kanonisieren Sie Pfade und lösen Sie symbolische Links auf, bevor Sie
  das zulässige Verzeichnis durchsetzen; ein Pfadparameter oder eine Ressourcen-URI ist keine Autorisierung
- **Rechtetrennung**: Führen Sie Tools mit den minimal erforderlichen Rechten und getrennten Dienstkonten aus
- **Netzwerkisolierung**: Implementieren Sie Netzwerksegmentierung für Tool-Ausführungsumgebungen
- **Ausführungsüberwachung**: Überwachen Sie die Tool-Ausführung auf abweichendes Verhalten, Ressourcennutzung und Sicherheitsverstöße

### 11. Kontinuierliche Sicherheitsvalidierung
- **Automatisierte Sicherheitstests**: Integrieren Sie Sicherheitstests in CI/CD-Pipelines mit Tools wie GitHub Advanced Security
- **Schwachstellenmanagement**: Scannen Sie regelmäßig alle Abhängigkeiten, einschließlich KI-Modellen und externen Diensten
- **Penetrationstests**: Führen Sie regelmäßig Sicherheitsprüfungen durch, die gezielt MCP-Implementierungen untersuchen
- **Sicherheitscodeprüfungen**: Führen Sie verpflichtende Sicherheitsprüfungen für alle MCP-bezogenen Codeänderungen ein

### 12. Lieferkettensicherheit für KI
- **Komponentenprüfung**: Prüfen Sie Herkunft, Integrität und Sicherheit aller KI-Komponenten (Modelle, Embeddings, APIs)
- **Abhängigkeitsverwaltung**: Führen Sie aktuelle Verzeichnisse aller Software- und KI-Abhängigkeiten mit Schwachstellenverfolgung
- **Vertrauenswürdige Repositories**: Verwenden Sie für alle KI-Modelle, Bibliotheken und Tools geprüfte, vertrauenswürdige Quellen
- **Überwachung der Lieferkette**: Überwachen Sie Anbieter von KI-Diensten und Modell-Repositories kontinuierlich auf Kompromittierungen

## Erweiterte Sicherheitsmuster

### Hinweise zu veralteten Funktionen

[Roots, Sampling, Logging und DCR sind veraltet, aber nicht entfernt](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Bevorzugen Sie explizite Argumente, direkte APIs von LLM-Anbietern, stderr/OpenTelemetry
und CIMD oder Vorabregistrierung. Beibehaltenes Protokoll-Logging verwendet pro Anfrage
`_meta["io.modelcontextprotocol/logLevel"]`, nicht `logging/setLevel`.

### Zero-Trust-Architektur für MCP
- **Niemals vertrauen, immer verifizieren**: Implementieren Sie eine kontinuierliche Überprüfung aller MCP-Teilnehmer
- **Mikrosegmentierung**: Isolieren Sie MCP-Komponenten durch granulare Netzwerk- und Identitätskontrollen
- **Bedingter Zugriff**: Implementieren Sie risikobasierte Zugriffskontrollen, die sich an Kontext und Verhalten anpassen
- **Kontinuierliche Risikobewertung**: Bewerten Sie die Sicherheitslage dynamisch anhand aktueller Bedrohungsindikatoren

### Datenschutzwahrende KI-Implementierung
- **Datenminimierung**: Geben Sie für jede MCP-Operation nur die minimal erforderlichen Daten frei
- **Differenzielle Privatsphäre**: Implementieren Sie datenschutzwahrende Techniken für die Verarbeitung sensibler Daten
- **Homomorphe Verschlüsselung**: Verwenden Sie fortgeschrittene Verschlüsselungstechniken für sichere Berechnungen auf verschlüsselten Daten
- **Föderiertes Lernen**: Implementieren Sie verteilte Lernansätze, die den Verbleib der Daten vor Ort und den Datenschutz gewährleisten

### Vorfallreaktion für KI-Systeme
- **KI-spezifische Vorfallverfahren**: Entwickeln Sie Verfahren zur Vorfallreaktion, die auf KI- und MCP-spezifische Bedrohungen zugeschnitten sind
- **Automatisierte Reaktion**: Implementieren Sie automatisierte Eindämmung und Behebung für häufige KI-Sicherheitsvorfälle  
- **Forensische Fähigkeiten**: Halten Sie die forensische Einsatzbereitschaft für Kompromittierungen von KI-Systemen und Datenschutzverletzungen aufrecht
- **Wiederherstellungsverfahren**: Legen Sie Verfahren zur Wiederherstellung nach KI-Modellvergiftung, Prompt-Injection-Angriffen und Dienstkompromittierungen fest

## Implementierungsressourcen und Standards

### 🏔️ Praxisnahe Sicherheitsschulung
- **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** - Umfassender Praxisworkshop zur Absicherung von MCP-Servern in Azure
- **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** - Referenzarchitektur und Implementierungsleitfaden für die OWASP MCP Top 10

### Offizielle MCP-Dokumentation
- [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Aktuelle MCP-Protokollspezifikation
- [Bewährte MCP-Sicherheitspraktiken](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Offizielle Sicherheitshinweise
- [MCP-Autorisierungsspezifikation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - HTTP-Autorisierungsmuster
- [MCP-Transporte](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Transportanforderungen

### Microsoft-Sicherheitslösungen
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Erweiterter Schutz vor Prompt-Injection
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Umfassende Filterung von KI-Inhalten
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Identitäts- und Zugriffsverwaltung für Unternehmen
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Sichere Verwaltung von Geheimnissen und Zugangsdaten
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Sicherheitsprüfungen für Lieferkette und Code

### Sicherheitsstandards und Frameworks
- [Bewährte OAuth 2.1-Sicherheitspraktiken](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Aktuelle OAuth-Sicherheitshinweise
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Sicherheitsrisiken für Webanwendungen
- [OWASP Top 10 for LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) - KI-spezifische Sicherheitsrisiken
- [NIST-Risikomanagement-Framework für KI](https://www.nist.gov/itl/ai-risk-management-framework) - Umfassendes KI-Risikomanagement
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Informationssicherheitsmanagementsysteme

### Implementierungsleitfäden & Tutorials
- [Azure API Management als MCP-Authentifizierungs-Gateway](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Authentifizierungsmuster für Unternehmen
- [Microsoft Entra ID mit MCP-Servern](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integration von Identitätsanbietern
- [Implementierung sicherer Token-Speicherung](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Best Practices für die Tokenverwaltung
- [Vertrauliche KI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Daten und Modelle während der Nutzung durch Confidential Computing schützen

### Erweiterte Sicherheitsressourcen
- [Microsoft Security Development Lifecycle](https://www.microsoft.com/sdl) - Sichere Entwicklungspraktiken
- [Leitlinien für KI-Red-Teams](https://learn.microsoft.com/security/ai-red-team/) - KI-spezifische Sicherheitstests
- [Bedrohungsmodellierung für KI-Systeme](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Methodik zur KI-Bedrohungsmodellierung
- [Datenschutztechnik für KI](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Datenschutzfreundliche KI-Techniken

### Compliance & Governance
- [DSGVO-Compliance für KI](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Datenschutz-Compliance in KI-Systemen
- [KI-Governance-Framework](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Verantwortungsvolle KI-Implementierung
- [SOC 2 für KI-Dienste](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Sicherheitskontrollen für KI-Dienstanbieter
- [HIPAA-Compliance für KI](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Compliance-Anforderungen für KI im Gesundheitswesen

### DevSecOps & Automatisierung
- [DevSecOps-Pipeline für KI](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Sichere KI-Entwicklungspipelines
- [Automatisierte Sicherheitstests](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Kontinuierliche Sicherheitsvalidierung
- [Sicherheit von Infrastructure as Code](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Sichere Bereitstellung der Infrastruktur
- [Containersicherheit für KI](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Containersicherheit für KI-Workloads

### Überwachung & Reaktion auf Vorfälle  
- [Azure Monitor für KI-Workloads](https://learn.microsoft.com/azure/azure-monitor/overview) - Umfassende Überwachungslösungen
- [Reaktion auf KI-Sicherheitsvorfälle](https://learn.microsoft.com/security/compass/incident-response-playbooks) - KI-spezifische Verfahren für Sicherheitsvorfälle
- [SIEM für KI-Systeme](https://learn.microsoft.com/azure/sentinel/overview) - Sicherheitsinformations- und Ereignismanagement
- [Microsoft Sentinel Threat Intelligence](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Threat-Intelligence-Feeds in die Sicherheitsüberwachung integrieren

## 🔄 Kontinuierliche Verbesserung

### Mit sich weiterentwickelnden Standards Schritt halten
- **Aktualisierungen der MCP-Spezifikation**: Offizielle Änderungen der MCP-Spezifikation und Sicherheitshinweise verfolgen
- **Threat Intelligence**: Threat-Intelligence-Feeds zur KI-Sicherheit und Schwachstellendatenbanken abonnieren  
- **Community-Engagement**: An Diskussionen und Arbeitsgruppen der MCP-Sicherheitscommunity teilnehmen
- **Regelmäßige Bewertung**: Vierteljährliche Bewertungen der Sicherheitslage durchführen und Praktiken entsprechend aktualisieren

### Zur MCP-Sicherheit beitragen
- **Sicherheitsforschung**: Zur MCP-Sicherheitsforschung und zu Programmen zur Offenlegung von Schwachstellen beitragen
- **Austausch bewährter Praktiken**: Sicherheitsimplementierungen und gewonnene Erkenntnisse mit der Community teilen
- **Standardentwicklung**: An der Entwicklung der MCP-Spezifikation und der Erstellung von Sicherheitsstandards mitwirken
- **Werkzeugentwicklung**: Sicherheitstools und -bibliotheken für das MCP-Ökosystem entwickeln und teilen

---

*Dieses Dokument gibt die Best Practices für MCP-Sicherheit mit Stand vom 9. September 2026 wieder,
basierend auf der MCP-Spezifikation `2026-07-28`. Sicherheitspraktiken sollten regelmäßig
überprüft werden, wenn sich das Protokoll und die Bedrohungslandschaft weiterentwickeln.*

## Fazit

Autorisieren Sie jeden Vorgang unabhängig, behandeln Sie externe Inhalte als nicht vertrauenswürdig
und schützen Sie den Zustand, ohne sich auf den Besitz eines Handles zu verlassen.

## Wie geht es weiter?

- Zurück: [Sicherheitslektion](./README.md)
- Optional als Nächstes: [Best Practices für MCP-Sicherheit](./mcp-security-best-practices.md)
- Zurück zu: [Übersicht des Sicherheitsmoduls](./README.md)
- Die Kernreise fortsetzen: [Einfache Authentifizierung](../03-GettingStarted/11-simple-auth/README.md)


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->