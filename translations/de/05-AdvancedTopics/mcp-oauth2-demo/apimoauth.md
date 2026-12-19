# Eine OAuth-geschützte MCP-Bereitstellung mit Azure planen

Diese Lektion orientiert sich an [der MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps hostet den Container; Azure API Management (APIM) ist das
Gateway vor dessen MCP-Endpunkt.

**Stufe 5 · Fortgeschritten · Geschätzte Dauer: 60–120 Minuten**, ohne Einrichtung, Downloads
und Cloud-Bereitstellung. Schließen Sie zuerst [Modul 02 zu Sicherheit](../../02-Security/README.md),
die [lokale OAuth-Lektion](README.md), und [Modul 09](../../09-CaseStudy/README.md).
APIM ist ein Gateway, das Anfragen authentifizieren und weiterleiten kann, bevor sie
Ihr Backend erreichen; es ersetzt nicht die Autorisierungsprüfungen des Backends.
Ressourcenfreigabe über verschiedene Ursprünge (CORS) legt fest, welche Browser-Ursprünge
Antworten lesen dürfen; es ist kein Ersatz für Autorisierung.
OpenID Connect (OIDC) ist eine auf OAuth aufbauende Identitätsschicht.

> [!IMPORTANT]
> Dieser Anhang ist eine Checkliste für den Bereitstellungsentwurf, keine getestete Azure-
> Bereitstellungsanleitung. Die unveränderte lokale Demo ist
> nicht für öffentliches Ingress bereit. Bei den lokalen Tests wurden weder Container App noch APIM-Richtlinie, externer Identitäts-
> anbieter oder Cloud-Anmeldedaten verwendet.

## Das lernen Sie

- Die öffentliche MCP-Ressource und den Aussteller des Autorisierungsservers ermitteln.
- Die erforderlichen Prüfungen am Gateway und Backend beschreiben.
- Abnahmetests planen, bevor Sie eine Bereitstellung als produktionsbereit bezeichnen.

## Zielversionen und getesteter Quellcode

| Komponente | Ziel |
|---|---|
| MCP-Spezifikation | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Siehe [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js für Inspector | 26.14.0 |

Beginnen Sie mit den [Anweisungen zur lokalen Einrichtung und zu Inspector](README.md). Die tatsächliche
Implementierung ist die Referenz, nicht ein zweites Konfigurationsbeispiel:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) registriert
  das Begrüßungstool und die Loopback-Host-/und Origin-Zulassungslisten.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  trennt die Filter für Autorisierungsserver und Ressourcenserver, veröffentlicht
  Metadaten geschützter Ressourcen und validiert Aussteller, Ressourcen-Audience und Berechtigungsumfang.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) definiert
  den lokalen Aussteller, die Ressource und den Port.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  prüft die lokale Token-Ausstellung, Metadaten, authentifizierte MCP-Aufrufe und
  Fälle, in denen der Transport abgelehnt wird.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  prüft die Clientkonfiguration und weist JWTs mit falschen Ausstellern oder Audiences zurück.

Diese Tests belegen nicht, dass ein Gateway dasselbe Verhalten beibehält.
Diese Übung enthält keine einsatzbereite APIM-Richtlinie.

## Öffentliche Ressource und Aussteller festlegen

Der **Aussteller** bezeichnet den Autorisierungsserver, der die Tokens signiert.
Die **Ressourcen-Audience** bezeichnet die API, auf die ein Token zugreifen darf. Eine Client-ID
bezeichnet die aufrufende Anwendung; sie ist nicht die MCP-Ressourcen-Audience.

Die folgenden Angaben sind beispielsweise Platzhalter für den Entwurf, keine bereitgestellten Endpunkte:

| Einstellung | Beispiel | Erforderliche Übereinstimmung |
|---|---|---|
| Öffentliche MCP-Ressource | `https://mcp.example.com/mcp` | Parameter des `resource` Clients, JWT-Audience, APIM-Audience-Prüfung und Audience-Prüfung des Backends |
| Aussteller des Autorisierungsservers | `https://login.example.com/tenant` | Anbietermetadaten, JWT-Aussteller, APIM-Vertrauensstellung und Vertrauensstellung des Backends |
| Erforderliche Berechtigung | `mcp.access` | Token-Berechtigungen und Autorisierungsregeln sowohl des Gateways als auch des/Backends |
| Metadaten geschützter Ressourcen | Eine öffentliche HTTPS-URL, die in der MCP-Challenge angegeben wird | Der `resource` Metadatenwert ist die öffentliche MCP-Ressource; `authorization_servers` benennt den vertrauenswürdigen Aussteller |

Verwenden Sie die URI der öffentlichen MCP-Ressource als Audience, auch wenn APIM einen
anderen privaten Backend-Hostnamen verwendet. Stimmen Sie diese Werte aufeinander ab, anstatt
die Validierung so abzuschwächen, dass eine Client-ID oder ein Token einer nicht zugehörigen API akzeptiert wird.

Das Beispiel verwendet einen lokalen Client-Credentials-Grant, eine In-Memory-Clientregistrierung
und beim Start generierte Signaturschlüssel. Eine Änderung von `DEMO_OAUTH_ISSUER` oder
`DEMO_OAUTH_RESOURCE` ändert Demo-Adressen; sie bindet keinen externen
Identitätsanbieter ein, speichert keine Schlüssel dauerhaft und richtet keine Vertrauensstellung für den Produktivbetrieb ein.

Implementieren und validieren Sie vor der Bereitstellung eine dedizierte Integration
mit dem Autorisierungsserver einschließlich dauerhafter Schlüsselrotation und Anmeldedatenverwaltung. Interaktive Clients erfordern den OAuth-2.1-Autorisierungscodefluss mit
PKCE, die Validierung des Ausstellers in der Autorisierungsantwort sowie aktuelle Anforderungen an die Clientregistrierung; CIMD ist dem veralteten DCR vorzuziehen. Die lokale Machine-to-Machine-
Demo implementiert diese interaktiven Abläufe nicht. Befolgen Sie die
aktuellen Anforderungen an die MCP-Autorisierung
Bereiten Sie die Container-App-Grenze vor
[Verwenden Sie für diesen benutzerdefinierten Java-Server eine eigenständige Container App. Das Hosten eines Containers](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## fügt nicht automatisch MCP-Autorisierung hinzu und aktualisiert sie auch nicht.

Erstellen und überprüfen Sie das Projekt lokal gemäß der
README

1. und [erstellen Sie dann das](README.md)Dockerfile
   in einer Umgebung mit Docker. Die Container- [ausführung wird durch die lokalen Maven-Tests nicht abgedeckt.](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) Planen Sie für das Ingress einen Zielport von
   entsprechend diesem Beispiel. Der Standardwert
2. ist über die Container-Portweiterleitung nicht erreichbar. **8081**, Das Binden innerhalb des Containers mit
   `SERVER_ADDRESS=127.0.0.1` ist für das Ingress erforderlich,
   macht die Anwendung aber nicht für die öffentliche Nutzung bereit. `SERVER_ADDRESS=0.0.0.0` Behalten Sie den SDK-Header-Validator bei. Ersetzen Sie die Nur-lokal-Zulassungslisten durch
   überprüfte, explizite Host-Werte für Backend
3. und Gateway sowie genehmigte Browser-Origin-Werte
   für die gewählte Topologie. Entfernen Sie die Validierung nicht und verwenden Sie keine uneingeschränkten/Platzhalter, damit das Routing funktioniert. Vertrauen Sie weitergeleiteten Headern nur von dem
   Gateway, das Sie kontrollieren.
   Bevorzugen Sie ein privates Backend, das APIM erreichen kann, oder beschränken Sie das Backend-Ingress auf
   das vorgesehene Gateway-Netzwerk. Machen Sie die Container App nicht allein deshalb öffentlich
4. erreichbar, um die Gateway-Konfiguration zu vereinfachen.
   Verlangen Sie HTTPS an der öffentlichen Grenze und validieren Sie Backend-TLS-Zertifikate.
   Speichern Sie Anmeldedaten in verwalteten Geheimnissen oder Key Vault, nicht in Image-Layern,
5. Befehlen oder Quelldateien.
   Klären Sie die dauerhafte Speicherung von Schlüsseln und die Integration des Anbieters, bevor Sie Replikate hinzufügen.
   Die Signaturschlüssel des unveränderten Demosystems sind pro Prozess gültig, bilden keinen gemeinsamen Identitätsdienst
6. und ändern sich beim Neustart.
   Informationen zu unterstützten Hosting- und Ingress-Optionen finden Sie unter
   MCP auf Container Apps

und
[Ingress für Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
APIM-Grenze konfigurieren [Verwenden Sie APIM, um den vorhandenen MCP-HTTP-Endpunkt zu schützen und weiterzuleiten. Gehen Sie nicht davon aus,](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## dass die Aktivierung einer verwalteten MCP-Funktion das Backend-Protokoll aktualisiert.

An beiden Grenzen validieren
Konfigurieren Sie eine geeignete Tokenvalidierungs-

**richtlinie, die vertrauenswürdige Signatur, Aussteller, Ablaufzeit, öffentliche MCP-Audience.** und erforderliche Berechtigung prüft, bevor Tool-Anfragen weitergeleitet werden. Berücksichtigen Sie das tatsächliche Format der Scope- oder Anwendungsberechtigungs-Claims des Anbieters. Lassen Sie die JWT- und
Berechtigungsvalidierung im Backend aktiviert, auch wenn APIM dieselbe Anfrage validiert.
Die
Richtlinie von APIM kann das OpenID-Connect-Ermittlungsdokument eines Anbieters verwenden,
um Signaturschlüssel zu finden. Verwenden Sie die unterstützten Metadaten und die Schlüsselrotationskonfiguration des tatsächlichen Anbieters. Diese Demo aktiviert keine OIDC-Ermittlung:

Gehen Sie nicht davon aus, dass `validate-jwt` vorhanden ist, und verwechseln Sie die Ermittlung des Autorisierungsservers nicht mit den Metadaten geschützter MCP-Ressourcen.
Ermittlung erreichbar halten
Leiten Sie Metadaten geschützter Ressourcen weiter, ohne
das Zugriffstoken zu verlangen, das Clients gerade abrufen möchten. Bewahren Sie die 401- `/.well-known/openid-configuration` Challenge und deren
URL. Die Challenge

**und die Metadaten müssen erreichbare öffentliche HTTPS-URLs enthalten, keine Loopback- oder.** privaten Container-Adressen. Wenn APIM eine Anfrage zurückweist, bevor sie
das Backend erreicht, muss die 401-Antwort von APIM selbst die geeignete Metadaten-Challenge enthalten.
`WWW-Authenticate` Halten Sie die Ermittlung des Autorisierungsservers und die Token-Endpunkte außerhalb der MCP-Tool- `resource_metadata` Route, für die ein Zugriffstoken erforderlich ist; für den Token-Endpunkt ist weiterhin die
Clientauthentifizierung des jeweiligen Anbieters erforderlich.
Die kombinierte lokale Demo erstellt ihre Metadaten-Challenge anhand ihres lokalen Ausstellers,
weil beide Rollen denselben Ursprung nutzen. Um den Autorisierungsserver
von der MCP-Ressource zu trennen, muss diese Logik angepasst und über
das Gateway getestet werden; allein die Änderung von Adress-Properties reicht nicht aus.
Protokoll beibehalten

POST
weiterleiten, einschließlich des JSON-Texts mit
pro Anfrage
sowie der

**erforderlichen Header für die Inhaltsaushandlung. Bewahren Sie JSON-RPC-Fehler und gestreamte.** POST-Antworten, ohne sie durch HTML-Anmeldeseiten zu ersetzen, Fortschrittsmeldungen bis zum `/mcp`Abschluss zwischenzuspeichern oder ungeeignete Timeouts festzulegen. Fügen Sie keinen Handshake beim Start,
Session-Header oder resumierbaren GET-Transport hinzu. Legen Sie keine authentifizierten `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`MCP-Ergebnisse für verschiedene Aufrufer in einem gemeinsamen Cache ab.
Keine nicht zugehörigen Tokens weiterreichen
Dasselbe an die MCP-Ressource gebundene Bearer-
Token darf APIM zum eigenen MCP-Backend durchlaufen, wo es erneut validiert wird.
Das ist die Weiterleitung durch ein Gateway für eine logische Ressource, keine Erlaubnis,
ein für eine andere API ausgestelltes Token zu akzeptieren oder es an einen nachgelagerten Dienst weiterzugeben. Beschaffen Sie

**separat autorisierte, korrekt adressierte Anmeldedaten für nachgelagerte Aufrufe..** Deaktivieren Sie niemals die Backend-Validierung und ersetzen Sie keine Audience-Prüfungen, nur damit ein Token
akzeptiert wird.
Siehe
MCP-Zugriff in APIM absichern
und die
Referenz zur validate-jwt-Richtlinie
Checkliste zur Abnahme der Bereitstellung

Führen Sie diese Prüfungen am öffentlichen Gateway aus und protokollieren Sie die tatsächlichen Befehle [und Ausgaben, bevor Sie die Bereitstellung als funktionierend bezeichnen:](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
Bei fehlendem Token wird 401 mit einer erreichbaren Metadaten-Challenge für geschützte Ressourcen zurückgegeben; die Metadaten benennen die öffentliche Ressource und den vertrauenswürdigen Aussteller. [Tokens mit falschem Aussteller, falscher Audience oder falschen Berechtigungen, abgelaufene Tokens und ungültige Signaturen](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## werden sowohl von APIM als auch vom Backend zurückgewiesen. Keine alternative Route umgeht die Prüfungen.

Ein autorisierter Client mit aktuellem Protokoll erkennt den Server, listet Tools auf und ruft
auf; über APIM wird die erwartete Begrüßung ausgegeben.

- Rohe Antworten behalten
  bei; nicht unterstützte Versionen werden zurückgewiesen;
- Origin-
  und Host-Schutz sowie das Verhalten, das nur POST zulässt, bleiben wirksam.
- Beim Streaming bleiben Fortschritt und Abschluss erhalten. Gateway-Caching,
  `hello`CORS, Fehlerrichtlinien und Timeouts verändern den MCP-Vertrag nicht.
- Neustarts, Signaturschlüsselrotation und Replikattests bewahren das vorgesehene `resultType`Autorisierungsverhalten, ohne Tokens in Protokollen offenzulegen.
  Die lokalen Ergebnisse mit Java und Inspector gelten nur für das lokale Beispiel; sie/belegen kein Verhalten bei einer Azure-Bereitstellung. Überprüfen Sie Azure-Ressourcen, Routing, Richtlinien,
- Vertrauensstellung des Anbieters und Bereitstellungskosten anhand Ihrer eigenen konfigurierten Bereitstellung.
  Prüfen und nächste Schritte
- Wenn ein Gateway ein Token validiert, darf das Backend dann auf seine eigenen Prüfungen von Audience und
  Berechtigungen verzichten? Nein. Wenden Sie Autorisierung an beiden Grenzen an und überprüfen Sie sie.

Dieser Anhang ist eine Entwurfsübung, keine Bereitstellungsanleitung. Kehren Sie zum
Index der fortgeschrittenen Themen
zurück, um ein anderes Thema der Stufe 5 auszuwählen.

## Prüfen und nächste Schritte

Wenn ein Gateway ein Token validiert, darf das Backend dann auf seine eigenen Prüfungen von Audience und
Berechtigungen verzichten? Nein. Wenden Sie Autorisierung an beiden Grenzen an und überprüfen Sie sie.
Dieser Anhang ist eine Entwurfsübung, keine Bereitstellungsanleitung. Kehren Sie zum
[Index der fortgeschrittenen Themen](../README.md) zurück, um ein anderes Thema der Stufe 5 auszuwählen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->