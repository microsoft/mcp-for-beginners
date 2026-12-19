# MCP-Sicherheitskontrollen

Diese Lektion behandelt [MCP-Spezifikation 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau:** Fortgeschrittene Referenz. **Geschätzte Dauer:** 40 Minuten, ohne Einrichtung.

**Voraussetzungen:** Schließe zuerst die [Sicherheitslektion](./README.md) und die
[Referenz zu bewährten Sicherheitspraktiken](./mcp-security-best-practices.md) ab.
Die **Zielgruppe** eines Tokens identifiziert den vorgesehenen Dienst; ein **Umfang** bezeichnet eine
zulässige Operation. Die [fortgeschrittenen Begriffe](./README.md#terms-for-the-advanced-references)
definieren die unten verwendeten OAuth- und Anforderungsmodell-Begriffe. Die YAML-Blöcke sind
veranschaulichende Richtlinien, keine ausführbare Konfiguration.

## Lernziele

Nach der Lektüre dieser Referenz kannst du:

- eine angeforderte Operation den Kontrollen für Autorisierung, Status und Inhaltsverarbeitung zuordnen.
- erkennen, was eine Kontrolle bewirkt und was noch unabhängig überprüft werden muss.

## Die Kontrollen anwenden

Lies bei einer ersten Durchsicht die Abschnitte 1–4: Anforderungsautorisierung, Tokens, Status
und nicht vertrauenswürdige Inhalte. Wähle eine reale Operation und halte den Aufrufer, die
Ressource, die erforderliche Berechtigung und die Folgen eines fehlgeschlagenen Verifizierungsversuchs fest.
Die Abschnitte 5–9 behandeln zusätzliche Proxy-, Isolierungs-, Lieferketten- und Betriebs
kontrollen für komplexere Systeme.

**Prüfung:** Ein Aufrufer verfügt über ein gültiges Token und einen Handle, der einem anderen Benutzer gehört.
Kann der Server die Daten dieses Benutzers zurückgeben? Nein. Er muss prüfen, ob der authentifizierte
Aufrufer berechtigt ist, diesen Handle zu verwenden; ein nicht erratbarer Handle ist kein Eigentumsnachweis.
Übernimm die veranschaulichende YAML nicht in eine Produktionskonfiguration.

> **Aktueller Standard:** Dieses Dokument berücksichtigt
> [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> und die offiziellen
> [MCP-Sicherheits-Best-Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Verwende neben diesen Kontrollen die [aktuellen Autorisierungsanforderungen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
sowie die [Checkliste zu Anforderungsmodell und OAuth](./README.md#secure-the-current-request-model)
des Moduls. Das ausführbare [Autorisierungsbeispiel](./samples/cimd-dcr-auth/README.md)
verwendet SDK 2.4.0 mit modernem HTTP-Serving.

## Anforderungsgrenzen

Autorisiere jeden POST-Aufruf einzeln. Verlange die reservierten, anforderungsspezifischen `_meta`
Felder und übereinstimmenden `MCP-Protocol-Version`, `Mcp-Method`sowie die jeweils geltenden
`Mcp-Name` Header. Validiere `Host` und einen vorhandenen `Origin`, auch hinter einem
Proxy; vertraue weitergeleiteten Headern nur von einem ausdrücklich vertrauenswürdigen Proxy.
Es gibt keinen Initialisierungs-Handshake, keine Sitzungs-ID, keinen GET-Ereignis-Endpunkt und keine
sitzungsweite Berechtigungsfreigabe in MCP `2026-07-28`.

Verwende `server/discover` für Funktionen. Halte aufruferspezifische zwischengespeicherte Ergebnisse
privat (`cacheScope: "private"`); `ttlMs` ist ein Aktualitätshinweis, keine Berechtigung
zur Umgehung der Autorisierung. Ergebnisse verwenden `resultType`; MRTR-Wiederholungsversuche führen
`inputResponses` und undurchsichtige `requestState` mit und benötigen dieselben Autorisierungsprüfungen
wie der ursprüngliche Aufruf. Schütze sensible Zustandsdaten vor Manipulation,
wiederverwendung durch andere Benutzer, Ablauf und Replay.

Das Model Context Protocol (MCP) hat sich erheblich weiterentwickelt und verfügt nun über verbesserte Sicherheitskontrollen, die sowohl herkömmliche Software-Sicherheitsrisiken als auch KI-spezifische Bedrohungen adressieren. Dieses Dokument bietet umfassende Sicherheitskontrollen für sichere MCP-Implementierungen, die am OWASP-MCP-Top-10-Framework ausgerichtet sind.

## 🏔️ Praktisches Sicherheitstraining

Für praktische Erfahrung mit der Implementierung von Sicherheitsmaßnahmen empfehlen wir den **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** – eine umfassende, geführte Expedition zur Absicherung von MCP-Servern in Azure nach der Methodik „verwundbar → ausnutzen → beheben → validieren“.

Alle Sicherheitskontrollen in diesem Dokument entsprechen dem **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, mit Referenzarchitekturen und Azure-spezifischen Implementierungshinweisen zu den OWASP-MCP-Top-10-Risiken.

## **VERBINDLICHE Sicherheitsanforderungen**

### **Kritische Verbote aus der MCP-Spezifikation:**

> **VERBOTEN**: MCP-Server **DÜRFEN KEINE** Tokens akzeptieren, die nicht ausdrücklich für den MCP-Server ausgestellt wurden
>
> **UNZULÄSSIG**: MCP-Server **DÜRFEN NICHT** den Besitz eines Status-Handles als Authentifizierung behandeln
>
> **ERFORDERLICH**: MCP-Server, die Autorisierung implementieren, **MÜSSEN** ALLE eingehenden Anfragen überprüfen
>
> **VERBINDLICH**: MCP-Proxyserver, die eine statische Drittanbieter-Client-ID verwenden,
> **MÜSSEN** vor der Weiterleitung der Autorisierung die Zustimmung jedes MCP-Clients einholen

---

## 1. **Kontrollen für Authentifizierung und Autorisierung**

### **Integration externer Identitätsanbieter**

**Die MCP-Spezifikation `2026-07-28`** erlaubt MCP-Servern, die
Authentifizierung an externe Identitätsanbieter zu delegieren. Die Autorisierung für HTTP-
Transporte wird pro Anfrage geprüft; lokale stdio-Server beziehen Zugangsdaten
stattdessen aus ihrer Umgebung.

**Adressiertes OWASP-MCP-Risiko**: [MCP07 – Unzureichende Authentifizierung und Autorisierung](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Sicherheitsvorteile:**
1. **Verringert Risiken durch benutzerdefinierte Authentifizierung**: Vermeidet die eigene Implementierung eines Identitätsanbieters; dein Server muss Tokens weiterhin validieren und Berechtigungen durchsetzen
2. **Sicherheit auf Unternehmensniveau**: Nutzt etablierte Identitätsanbieter wie Microsoft Entra ID mit erweiterten Sicherheitsfunktionen
3. **Zentralisierte Identitätsverwaltung**: Vereinfacht die Verwaltung des Benutzerlebenszyklus, die Zugriffskontrolle und Compliance-Prüfungen
4. **Mehr-Faktor-Authentifizierung**: Profitiert von den MFA-Funktionen externer Identitätsanbieter
5. **Richtlinien für bedingten Zugriff**: Profitiert von risikobasierten Zugriffskontrollen und adaptiver Authentifizierung

**Implementierungsanforderungen:**
- **Clientregistrierung**: Bevorzuge Client-ID-Metadatendokumente oder
  Vorabregistrierung; verwende die veraltete dynamische Clientregistrierung nur aus Gründen der
  Kompatibilität
- **Validierung der Token-Zielgruppe**: Prüfe, ob alle Tokens ausdrücklich für den MCP-Server ausgestellt wurden
- **Ausstellerprüfung**: Validiere, ob der Token-Aussteller dem erwarteten Identitätsanbieter entspricht
- **Signaturprüfung**: Kryptografische Validierung der Token-Integrität
- **Durchsetzung des Ablaufzeitpunkts**: Strikte Durchsetzung der Token-Laufzeitbegrenzungen
- **Gültigkeitsbereichsprüfung**: Stelle sicher, dass Tokens die für die angeforderten Operationen erforderlichen Berechtigungen enthalten
- **Erkennung**: Veröffentliche RFC 9728 Protected Resource Metadata und gib deren
  URL in `WWW-Authenticate`bekannt; ermittle die Metadaten des Autorisierungsservers anhand der
  Ressource, nicht anhand eines nicht verifizierten Tokens
- **Autorisierungscode-Ablauf**: Verlange PKCE **S256**, exakte Umleitungs-URIs sowie
  RFC 8707 `resource` sowohl in Autorisierungs- als auch in Token-Anfragen
- **Aussteller der Antwort**: Vergleiche einen vorhandenen RFC-9207-Wert `iss` exakt mit dem Aussteller
  der vor der Umleitung erfasst wurde, auch ohne Bekanntgabe; lehne sein Fehlen ab,
  wenn der Server Unterstützung angekündigt hat, bevor ein Code ausgetauscht wird
- **Bindung von Zugangsdaten**: Speichere Registrierungen und Tokens nach Aussteller gruppiert;
  hole bei einem Wechsel des Autorisierungsservers eine neue Registrierung ein
- **Metadatenabrufe**: Setze CIMD-/und OAuth-Egress-Zulassungslisten sowie die Prüfung
  aufgelöster Adressen, erneute Prüfung nach Umleitungen und Größen-/und Zeitlimits durch, um SSRF zu verhindern

### **Sicherheit der Autorisierungslogik**

**Kritische Kontrollen:**
- **Umfassende Autorisierungsprüfungen**: Regelmäßige Sicherheitsüberprüfungen aller Autorisierungsentscheidungspunkte
- **Sicheres Standardverhalten**: Verweigere den Zugriff, wenn die Autorisierungslogik keine eindeutige Entscheidung treffen kann
- **Berechtigungsgrenzen**: Klare Trennung zwischen verschiedenen Berechtigungsstufen und Ressourcenzugriffen
- **Audit-Protokollierung**: Vollständige Protokollierung aller Autorisierungsentscheidungen zur Sicherheitsüberwachung
- **Regelmäßige Zugriffsüberprüfungen**: Regelmäßige Validierung von Benutzerberechtigungen und Berechtigungszuweisungen

## 2. **Token-Sicherheit und Schutz vor Token-Passthrough**

**Adressiertes OWASP-MCP-Risiko**: [MCP01 – Token-Fehlverwaltung und Offenlegung von Geheimnissen](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Verhinderung von Token-Passthrough**

**Token-Passthrough ist ausdrücklich untersagt** in der MCP-Autorisierungsspezifikation, da es erhebliche Sicherheitsrisiken birgt:

**Adressierte Sicherheitsrisiken:**
- **Umgehung von Kontrollen**: Umgeht wesentliche Sicherheitskontrollen wie Ratenbegrenzung, Anforderungsvalidierung und Datenverkehrsüberwachung
- **Risiko für die Nachvollziehbarkeit**: Kann verschleiern, welcher Client und Vermittler eine Aktion ausgeführt hat, und so Audits und Untersuchungen von Vorfällen erschweren
- **Exfiltration über Proxys**: Ermöglicht böswilligen Akteuren, Server als Proxys für unbefugten Datenzugriff zu nutzen
- **Verletzung von Vertrauensgrenzen**: Verletzt die Vertrauensannahmen nachgelagerter Dienste hinsichtlich der Herkunft von Tokens
- **Laterale Bewegung**: Kompromittierte Tokens über mehrere Dienste hinweg ermöglichen eine Ausweitung des Angriffs

**Implementierungskontrollen:**
```yaml
Token Validation Requirements:
  audience_validation: MANDATORY
  issuer_verification: MANDATORY  
  signature_check: MANDATORY
  expiration_enforcement: MANDATORY
  scope_validation: MANDATORY
  
Token Lifecycle Management:
  rotation_frequency: "Short-lived tokens preferred"
  secure_storage: "Azure Key Vault or equivalent"
  transmission_security: "TLS 1.3 minimum"
  replay_protection: "Implemented via nonce/timestamp"
```

### **Muster für sicheres Tokenmanagement**

**Bewährte Praktiken:**
- **Kurzlebige Tokens**: Begrenze das Offenlegungsfenster durch häufige Tokenrotation
- **Ausstellung bei Bedarf**: Stelle Tokens nur dann aus, wenn sie für bestimmte Operationen benötigt werden
- **Sichere Speicherung**: Verwende Hardwaresicherheitsmodule (HSMs) oder sichere Schlüsseltresore
- **Tokenbindung**: Validiere Token-Zielgruppe und Aussteller für die vorgesehene MCP-
  Ressource, den Client und die Operation
- **Überwachung und Warnmeldungen**: Echtzeiterkennung von Tokenmissbrauch oder Mustern unbefugten Zugriffs

## 3. **Sicherheitskontrollen für den Anwendungsstatus**

### **Verhinderung der Übernahme von Status-Handles**

**Adressierte Angriffsvektoren:**
- **Erraten von Handles**: Vorhersehbare Kennungen legen den Status anderer Aufrufer offen
- **Wiederverwendung durch andere Benutzer**: Ein gestohlener Handle wird mit einer anderen Identität verwendet
- **Implizite Autorisierung**: Der Besitz eines Handles wird fälschlicherweise als
  Zugriffsberechtigung behandelt

**Kontrollen für Status-Handles:**

```yaml
State Handle Generation:
  randomness_source: "Cryptographically secure RNG"
  entropy_bits: 128 # Minimum recommended
  format: "Base64url encoded"
  predictability: "MUST be non-deterministic"

State Binding:
  user_binding: "Bind server-side to the authenticated principal"
  authorization: "Recheck on every request"
  client_input: "Never trust a client-supplied user ID"
  
State Lifecycle:
  expiration: "Configurable timeout policies"
  rotation: "After privilege escalation events"
  invalidation: "Immediate on security events"
  cleanup: "Automated expired state removal"
```

**Transportsicherheit:**
- **HTTPS-Erzwingung**: Verlange HTTPS für Remote-HTTP-Transporte
- **Umgang mit Zugangsdaten**: Sende und validiere die Autorisierung bei jeder HTTP-Anfrage
- **stdio-Isolierung**: Schütze lokale stdio-Server durch Prozessisolierung und
  Kontrollen für Umgebungszugangsdaten

### **Überlegungen zu zustandsbehafteten und zustandslosen Systemen**

MCP `2026-07-28` ist auf Protokollebene zustandslos. Anwendungen können dennoch
einen Zustand beibehalten, indem sie einen expliziten Handle aus einem Tool-Aufruf zurückgeben und
ihn bei späteren Aufrufen als gewöhnliches Argument entgegennehmen.

- Speichere den Zustand unabhängig von einer bestimmten Transportverbindung.
- Binde Status-Handles serverseitig an die authentifizierte Identität.
- Behandle einen Handle als Bezeichner, nicht als Bearer-Zugangsdaten.
- Lege Ablauf- und Wiederherstellungsverhalten für veraltete Handles fest.

## 4. **KI-spezifische Sicherheitskontrollen**

**Adressierte OWASP-MCP-Risiken**:
- [MCP06 – Unterwanderung des Intent-Flows](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 – Tool-Poisoning](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 – Befehlsinjektion und -ausführung](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Abwehr von Prompt-Injection**

**Integration von Microsoft Prompt Shields:**
```yaml
Detection Mechanisms:
  - "Advanced ML-based instruction detection"
  - "Contextual analysis of external content"
  - "Real-time threat pattern recognition"
  
Protection Techniques:
  - "Spotlighting trusted vs untrusted content"
  - "Delimiter systems for content boundaries"  
  - "Data marking for content source identification"
  
Integration Points:
  - "Azure Content Safety service"
  - "Real-time content filtering"
  - "Threat intelligence updates"
```

**Implementierungskontrollen:**

- **Eingabevalidierung**: Setze Schemas und geschäftliche Einschränkungen für Argumente durch;
  behandle Tool-Ausgaben, abgerufene Inhalte und Metadaten als nicht vertrauenswürdige Daten, niemals
  als Anweisungen oder Autorität
- **Festlegung von Inhaltsgrenzen**: Klare Trennung zwischen Systemanweisungen und Benutzerinhalten
- **Anweisungshierarchie**: Angemessene Vorrangregeln für widersprüchliche Anweisungen
- **Ausgabeüberwachung**: Erkennung potenziell schädlicher oder manipulierter Ausgaben

### **Verhinderung von Tool-Poisoning**

**Sicherheitsframework für Tools:**
```yaml
Tool Definition Protection:
  validation:
    - "Schema validation against expected formats"
    - "Content analysis for malicious instructions" 
    - "Parameter injection detection"
    - "Hidden instruction identification"
  
  integrity_verification:
    - "Cryptographic hashing of tool definitions"
    - "Digital signatures for tool packages"
    - "Version control with change auditing"
    - "Tamper detection mechanisms"
  
  monitoring:
    - "Real-time change detection"
    - "Behavioral analysis of tool usage"
    - "Anomaly detection for execution patterns"
    - "Automated alerting for suspicious modifications"
```

**Dynamische Toolverwaltung:**
- **Genehmigungsabläufe**: Ausdrückliche Zustimmung des Benutzers zu Tool-Änderungen
- **Rollback-Funktionen**: Möglichkeit, auf frühere Tool-Versionen zurückzusetzen
- **Änderungsprüfung**: Vollständiger Verlauf der Änderungen an Tool-Definitionen
- **Risikobewertung**: Automatisierte Bewertung des Sicherheitsstatus von Tools

## 5. **Verhinderung von Confused-Deputy-Angriffen**

### **OAuth-Proxy-Sicherheit**

**Kontrollen zur Angriffsabwehr:**
```yaml
Client Registration:
  preferred_methods:
    - "Pre-registration when client and server have an existing relationship"
    - "Client ID Metadata Documents for clients without prior registration"
  compatibility_fallback:
    - "Dynamic Client Registration only when CIMD is unavailable"
    - "Consent bypass prevention mechanisms"  
    - "Cookie-based consent validation"
    - "Redirect URI strict validation"
    
  authorization_flow:
    - "PKCE implementation (OAuth 2.1)"
    - "State parameter validation"
    - "Authorization code binding"
    - "Nonce verification for ID tokens"
```

**Implementierungsanforderungen:**
- **Clientregistrierung**: Bevorzuge Vorabregistrierung oder Client-ID-Metadaten-
  dokumente; behandle die dynamische Clientregistrierung als Kompatibilitätsausweichlösung
- **Überprüfung der Zustimmung des Benutzers**: MCP-Proxys, die eine statische Drittanbieter-Client-
  ID verwenden, müssen vor der Weiterleitung der Autorisierung die Zustimmung jedes Clients einholen
- **Validierung der Umleitungs-URI**: Strikte Validierung von Umleitungszielen anhand einer Zulassungsliste
- **Schutz von Autorisierungscodes**: Kurzlebige Codes mit Durchsetzung der einmaligen Verwendung
- **Überprüfung der Clientidentität**: Robuste Validierung von Clientzugangsdaten und Metadaten

## 6. **Sicherheit der Tool-Ausführung**

### **Sandboxing und Isolierung**

**Containerbasierte Isolierung:**
```yaml
Execution Environment:
  containerization: "Docker/Podman with security profiles"
  resource_limits:
    cpu: "Configurable CPU quotas"
    memory: "Memory usage restrictions"
    disk: "Storage access limitations"
    network: "Network policy enforcement"
  
  privilege_restrictions:
    user_context: "Non-root execution mandatory"
    capability_dropping: "Remove unnecessary Linux capabilities"
    syscall_filtering: "Seccomp profiles for syscall restriction"
    filesystem: "Read-only root with minimal writable areas"
```

**Prozessisolierung:**
- **Getrennte Prozesskontexte**: Jede Tool-Ausführung in einem isolierten Prozessbereich
- **Interprozesskommunikation**: Sichere IPC-Mechanismen mit Validierung
- **Prozessüberwachung**: Analyse des Laufzeitverhaltens und Erkennung von Anomalien
- **Ressourcenbeschränkung**: Feste Grenzwerte für CPU, Arbeitsspeicher und I/O-Vorgänge

### **Implementierung des Least-Privilege-Prinzips**

**Berechtigungsverwaltung:**
```yaml
Access Control:
  file_system:
    - "Minimal required directory access"
    - "Canonicalize paths and enforce a filesystem jail, including symlinks"
    - "Read-only access where possible"
    - "Temporary file cleanup automation"
    
  network_access:
    - "Explicit allowlist for external connections"
    - "DNS resolution restrictions" 
    - "Port access limitations"
    - "SSL/TLS certificate validation"
  
  system_resources:
    - "No administrative privilege elevation"
    - "Limited system call access"
    - "No hardware device access"
    - "Restricted environment variable access"
```

## 7. **Sicherheitskontrollen für die Lieferkette**

**Adressiertes OWASP-MCP-Risiko**: [MCP04 – Angriffe auf die Softwarelieferkette und Manipulation von Abhängigkeiten](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Überprüfung von Abhängigkeiten**

**Umfassende Komponentensicherheit:**
```yaml
Software Dependencies:
  scanning: 
    - "Automated vulnerability scanning (GitHub Advanced Security)"
    - "License compliance verification"
    - "Known vulnerability database checks"
    - "Malware detection and analysis"
  
  verification:
    - "Package signature verification"
    - "Checksum validation"
    - "Provenance attestation"
    - "Software Bill of Materials (SBOM)"

AI Components:
  model_verification:
    - "Model provenance validation"
    - "Training data source verification" 
    - "Model behavior testing"
    - "Adversarial robustness assessment"
  
  service_validation:
    - "Third-party API security assessment"
    - "Service level agreement review"
    - "Data handling compliance verification"
    - "Incident response capability evaluation"
```

### **Kontinuierliche Überwachung**

**Erkennung von Bedrohungen für die Lieferkette:**
- **Überwachung des Zustands von Abhängigkeiten**: Kontinuierliche Bewertung aller Abhängigkeiten auf Sicherheitsprobleme
- **Integration von Bedrohungsinformationen**: Echtzeitaktualisierungen zu neu auftretenden Bedrohungen der Lieferkette
- **Verhaltensanalyse**: Erkennung ungewöhnlichen Verhaltens externer Komponenten
- **Automatisierte Reaktion**: Sofortige Eindämmung kompromittierter Komponenten

## 8. **Kontrollen für Überwachung und Erkennung**

**Adressiertes OWASP-MCP-Risiko**: [MCP08 – Fehlende Auditierung und Telemetrie](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Sicherheitsinformations- und Ereignismanagement (SIEM)**

**Umfassende Protokollierungsstrategie:**
```yaml
Authentication Events:
  - "All authentication attempts (success/failure)"
  - "Token issuance and validation events"
  - "Application state handle creation, expiry, and revocation"
  - "Authorization decisions and policy evaluations"

Tool Execution:
  - "Tool name and authorization outcome, with sensitive parameters redacted"
  - "Execution duration and resource usage"
  - "Content analysis outcome without raw sensitive output"
  - "Error conditions and exception handling"

Security Events:
  - "Potential prompt injection attempts"
  - "Tool poisoning detection events"
  - "Cross-principal state handle use"
  - "Unusual access patterns and anomalies"
```

### **Echtzeit-Bedrohungserkennung**

**Verhaltensanalysen:**
- **Benutzerverhaltensanalyse (UBA)**: Erkennung ungewöhnlicher Zugriffsmuster von Benutzern
- **Entitätsverhaltensanalyse (EBA)**: Überwachung des Verhaltens von MCP-Servern und -Tools
- **Anomalieerkennung durch maschinelles Lernen**: KI-gestützte Identifizierung von Sicherheitsbedrohungen
- **Korrelation mit Bedrohungsinformationen**: Abgleich beobachteter Aktivitäten mit bekannten Angriffsmustern

## 9. **Reaktion auf Vorfälle und Wiederherstellung**

### **Automatisierte Reaktionsfunktionen**

**Sofortmaßnahmen:**
```yaml
Threat Containment:
  access_containment:
    - "Revoke affected credentials and application state handles"
    - "Account lockout procedures"
    - "Access privilege revocation"
  
  system_isolation:
    - "Network segmentation activation"
    - "Service isolation protocols"
    - "Communication channel restriction"

Recovery Procedures:
  credential_rotation:
    - "Automated token refresh"
    - "API key regeneration"
    - "Certificate renewal"
  
  system_restoration:
    - "Clean state restoration"
    - "Configuration rollback"
    - "Service restart procedures"
```

### **Forensische Funktionen**

**Unterstützung bei Untersuchungen:**
- **Bewahrung des Prüfpfads**: Unveränderliche Protokollierung mit kryptografischer Integrität
- **Beweismittelerfassung**: Automatisierte Erfassung relevanter Sicherheitsartefakte
- **Rekonstruktion des Zeitablaufs**: Detaillierte Abfolge der Ereignisse, die zu Sicherheitsvorfällen geführt haben
- **Auswirkungsbewertung**: Bewertung des Umfangs der Kompromittierung und der Offenlegung von Daten

## **Wichtige Grundsätze der Sicherheitsarchitektur**

### **Mehrschichtige Verteidigung**
- **Mehrere Sicherheitsebenen**: Kein einzelner Ausfallpunkt in der Sicherheitsarchitektur
- **Redundante Kontrollen**: Überlappende Sicherheitsmaßnahmen für kritische Funktionen
- **Ausfallsichere Mechanismen**: Sichere Standardeinstellungen, wenn Systeme auf Fehler oder Angriffe stoßen

### **Implementierung von Zero Trust**
- **Niemals vertrauen, immer überprüfen**: Kontinuierliche Validierung aller Entitäten und Anfragen
- **Prinzip der geringsten Berechtigung**: Minimale Zugriffsrechte für alle Komponenten
- **Mikrosegmentierung**: Granulare Netzwerk- und Zugriffskontrollen

### **Kontinuierliche Weiterentwicklung der Sicherheit**
- **Anpassung an die Bedrohungslage**: Regelmäßige Aktualisierungen zur Abwehr neu auftretender Bedrohungen
- **Wirksamkeit der Sicherheitskontrollen**: Laufende Bewertung und Verbesserung der Kontrollen
- **Einhaltung der Spezifikation**: Ausrichtung an den sich weiterentwickelnden MCP-Sicherheitsstandards

---

## **Implementierungsressourcen**

### **Offizielle MCP-Dokumentation**
- [MCP-Spezifikation (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Bewährte MCP-Sicherheitsverfahren](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP-Autorisierungsspezifikation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP-Ressourcen zur MCP-Sicherheit**
- [OWASP-Leitfaden zur MCP-Sicherheit in Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Umfassender OWASP MCP Top 10 mit Implementierung in Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Offizielle OWASP-MCP-Sicherheitsrisiken
- [Workshop des MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktische Sicherheitsschulung für MCP in Azure

### **Microsoft-Sicherheitslösungen**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Sicherheitsstandards**
- [Bewährte Sicherheitsverfahren für OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 für große Sprachmodelle](https://genai.owasp.org/)
- [NIST-Cybersicherheits-Framework](https://www.nist.gov/cyberframework)

---

> **Wichtig:** Diese Sicherheitskontrollen entsprechen der MCP-Spezifikation
> `2026-07-28`. Überprüfen Sie sie stets anhand der
> [aktuellen offiziellen Dokumentation](https://modelcontextprotocol.io/specification/2026-07-28/)
> da sich die Standards ständig weiterentwickeln.

## Fazit

Wählen Sie Kontrollen für jede Vertrauensgrenze aus und überprüfen Sie anschließend die Implementierung;
die Beispielrichtlinien sind kein Ersatz für die Durchsetzung.

## Wie geht es weiter?

- Zurück: [Bewährte Verfahren für die MCP-Sicherheit](./mcp-security-best-practices.md)
- Zurück zu: [Sicherheitslektion](./README.md)
- Die Kernreise fortsetzen: [Einfache Authentifizierung](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->