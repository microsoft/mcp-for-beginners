# Microsoft Entra ID und MCP-Autorisierung

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Die lokalen Python-Übungen verwenden Python **3.13.17**, `mcp` **2.3.0** und
`azure-identity` **1.27.0**. Das geschützte
[Java-Beispiel](../mcp-oauth2-demo/README.md) verwendet Java **25.0.5.1+2**,
Spring AI **2.1.0** und MCP Java SDK **2.2.0**.

**Stufe 3 · Fortgeschrittene · Geschätzte Dauer: 60–120 Minuten**, ohne Einrichtung,
Downloads und Cloud-Bereitstellung. Absolviere zuerst [Modul 02 zu Sicherheit](../../02-Security/README.md),
[einfache Authentifizierung](../../03-GettingStarted/11-simple-auth/README.md)
und die [lokale OAuth-Lektion](../mcp-oauth2-demo/README.md).

Microsoft Entra ID ist ein Identitätsanbieter. Er stellt Token aus, die ein separat
konfigurierter MCP-Server validieren kann; die Registrierung einer Anwendung allein
schützt keinen Endpunkt.

Der folgende Ablauf verwendet diese Begriffe:

| Begriff | Bedeutung |
| --- | --- |
| Aussteller | Der Autorisierungsserver, der ein Token ausgestellt hat |
| Zielgruppe | Die Ressource, für die das Token bestimmt ist |
| Bereich oder Rolle | Eine für einen Vorgang angeforderte oder gewährte Berechtigung |
| JWT | Ein JSON Web Token mit signierten Ansprüchen wie Aussteller und Zielgruppe |
| OIDC | OpenID Connect, eine auf OAuth aufbauende Identitätsebene |
| SSRF | Server-Side Request Forgery, bei der ein Server dazu gebracht wird, ein unbeabsichtigtes Ziel abzurufen |
| PKCE | Proof Key for Code Exchange, durch den ein Autorisierungscode an den Client gebunden wird, der ihn angefordert hat |
| CIMD | Client-ID-Metadatendokumente, eine Möglichkeit, Informationen zur Clientregistrierung zu veröffentlichen |
| DCR | Dynamische Clientregistrierung, ein in der aktuellen MCP-Spezifikation veralteter Registrierungsmechanismus |

## Lernziele

- Öffentliche und vertrauliche OAuth-Clients von MCP-Servern unterscheiden.
- Entra-Registrierungen für eine Remote-MCP-Ressource planen.
- Zielgruppe, Aussteller, Bereiche und Anwendungsrollen bei jedem Vorgang validieren.
- MCP-Autorisierung von nachgelagerten Foundry-Anmeldedaten trennen.
- Autorisierungsgrenzen lokal testen, bevor eine von Anmeldedaten abhängige Bereitstellung erfolgt.

## Rollen und Ablauf

Der MCP-Server ist eine geschützte Ressource. Der MCP-Client ruft ein Zugriffstoken
für diese Ressource ab. Entra ID ist der externe Identitäts- und
Autorisierungsanbieter; das Modell ist keine dieser Komponenten.

Eine Desktop- oder Browseranwendung ist üblicherweise ein **öffentlicher Client**, unabhängig davon,
ob ihr MCP-Server lokal oder remote ist. Sie kann ein Clientgeheimnis nicht sicher speichern.
Ein Daemon mit geschützten Anmeldedaten ist ein **vertraulicher Client**. Der
Standort des Servers allein bestimmt nicht den Clienttyp.

Für einen interaktiven HTTP-Client:

1. Lies die 401-Challenge des Servers und die geschützten Ressourcenmetadaten nach RFC 9728.
2. Ermittle den ausgewählten Autorisierungsserver anhand validierter OAuth-/OIDC-Metadaten.
3. Verwende einen vorregistrierten Client oder CIMD, sofern der Anbieter dies unterstützt.
4. Fordere den Autorisierungscode mit PKCE S256 und Zustandsschutz sowie dem
   RFC-8707-Indikator `resource` für diese MCP-Ressource an.
5. Vergleiche vor dem Einlösen des Codes einen gegebenenfalls vorhandenen Aussteller der
   Autorisierungsantwort `iss` exakt mit dem aufgezeichneten Aussteller. Wenn Metadaten Unterstützung für den Aussteller
   ankündigen, lehne auch einen fehlenden `iss` ab.
6. Füge denselben Ressourcenindikator in die Tokenanforderung ein.
7. Sende das an die Zielgruppe gebundene Zugriffstoken bei jeder MCP-HTTP-Anfrage.

Normalisiere den Aussteller einer Autorisierungsantwort nicht vor dem Vergleich.
Speichere Anmeldedaten unter dem ausstellenden Autorisierungsserver, nicht nur unter
dem Anzeigenamen des Servers. DCR ist veraltet; falls du es aus Kompatibilitätsgründen beibehältst,
verwende das korrekte `application_type` und eine an den Aussteller gebundene Registrierung.

Entra-App-Registrierungen und unterstützte Tokenparameter hängen von deinem
Mandanten und dem ausgewählten Ablauf ab. Validiere die Integration anhand der aktuellen
Entra- und MCP-Anleitungen; behaupte nicht, dass das Protokoll konform ist, nur weil ein
generisches OAuth-Bearer-Token funktioniert.

## Eine Remote-Ressource bewusst konfigurieren

Registriere eine Ressourcenanwendung und stelle eng gefasste delegierte
Berechtigungen und/oder Anwendungsrollen bereit. Registriere den Client separat mit
dem geeigneten öffentlichen/vertraulichen Typ und exakten Umleitungs-URIs. Verwende einen
mandantenspezifischen vertrauenswürdigen Aussteller, sofern du nicht ausdrücklich eine mandantenübergreifende Vertrauensrichtlinie
implementiert und getestet hast.

Der Ressourcenserver muss die JWT-Signatur anhand der vertrauenswürdigen Schlüssel des
Ausstellers, den Aussteller, die erwartete Zielgruppe, Zeitangaben und die für jedes Tool
erforderlichen Bereiche oder Rollen validieren. Es reicht nicht aus, jedes Token eines
vertrauten Mandanten zu akzeptieren. Speichere Schlüssel sicher zwischen und unterstütze deren Rotation;
deaktiviere die Signatur- oder Gültigkeitsdauer-Validierung nicht, wenn der Abruf von Metadaten fehlschlägt.

Veröffentliche korrekte Metadaten für geschützte Ressourcen und eine aussagekräftige Challenge über
deine MCP-Anwendung oder dein Gateway. Eine Entra-Anwendungsregistrierung allein
veröffentlicht keine Metadaten nach RFC 9728 für deinen MCP-Endpunkt.

## Transport- und Anwendungskontrollen

Stelle Remote-Endpunkte über HTTPS bereit. Binde bei lokalem HTTP an `127.0.0.1` und
validiere Host und Origin anhand expliziter Zulassungslisten, um DNS-Rebinding
einzudämmen. Behandle den Abruf von OAuth-/CIMD-Metadaten als SSRF-Grenze, einschließlich
Prüfungen von Weiterleitungen und erneuter DNS-Auflösung.

Reiche ein eingehendes Foundry- oder Graph-Token nicht an MCP weiter und gib ein MCP-Token
nicht unverändert an eine nachgelagerte Ressource weiter. Beschaffe separat autorisierte
nachgelagerte Anmeldedaten. Wenn du als OAuth-Proxy fungierst, setze vor dem vorgelagerten Ablauf
die Zustimmung des Benutzers für jeden Client durch; ein vorhandenes vorgelagertes Zustimmungs-Cookie reicht nicht aus.

MCP ist zustandslos: Clientmetadaten sind keine Identität. Wenn eine Anwendung
den Zustand zwischen Anfragen speichert, binde den Zugriff an den validierten Aufrufer und prüfe
die Autorisierung bei jeder Verwendung erneut. Die [Sicherheitscheckliste](../mcp-security/README.md) in Stufe 5
behandelt Handles und Anfragen mit mehreren Roundtrips ausführlicher.

## Die Autorisierungsgrenze üben

Verwende die [OAuth-geschützte MCP-Begrüßung](../mcp-oauth2-demo/README.md), um Metadaten,
ressourcengebundene Token, die Durchsetzung von Aussteller/Zielgruppe und moderne Tool-Aufrufe kennenzulernen.
Der prozessinterne Autorisierungsserver ist eine lokale Maschine-zu-Maschine-Testumgebung,
**nicht Entra ID**, und implementiert weder Browser-PKCE noch CIMD.

Die [Foundry-Brücke](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
verwendet `DefaultAzureCredential` für die separate Cloud-Verbindung und einen
offiziellen modernen MCP-Client für einen lokalen Unterprozess. Die Tests simulieren Foundry
und prüfen die Grenzen für Genehmigung und Bereinigung ohne Anmeldedaten.

Die lokale Übung umfasst keine Live-Anmeldung bei Entra, keine Mandantenzustimmung, keine externe
Ermittlung von Autorisierungsservern und keine Azure-Bereitstellung. Dafür sind ein
konfigurierter Mandant und Ressourcen erforderlich. Schließe diese Tests ab, bevor du eine
Bereitstellung als durch Entra ID gesichert bezeichnest.

## Übung

Dokumentiere den vorgesehenen Aussteller, die MCP-Ressourcen-URI/Zielgruppe, delegierte Bereiche oder
Anwendungsrollen, die Umleitungs-URI und den Clienttyp. Teste falschen Aussteller, falsche
Zielgruppe, abgelaufenes Token, fehlenden Bereich, geänderte Metadaten und verweigerte Zustimmung.
Füge niemals echte Token in Quellcode, Notebooks, Test-Fixtures oder Fehlermeldungen ein.

Für eine lokale Prüfung rufe den Befehl `mvn clean verify` aus dem OAuth-Beispiel erneut auf.
Die Tests sollten mit `BUILD SUCCESS` enden und eine ressourcengebundene
Autorisierung ohne Entra-Mandanten demonstrieren. Falls eine lokale Prüfung fehlschlägt, verwende den Maven-
Fehler und die Schritte zur Fehlerbehebung aus der OAuth-Lektion, bevor du fortfährst.

## Verständnis überprüfen

Autorisiert ein gültiges Token aus deinem Mandanten automatisch jedes MCP-Tool?
Nein. Der Server muss außerdem die vorgesehene Zielgruppe validieren und die für jeden Vorgang erforderlichen Bereiche
oder Rollen prüfen. Die lokale Übung verifiziert keine
Live-Entra-Bereitstellung.

## Referenzen

- [MCP-Autorisierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP-Sicherheits-Best Practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Microsoft Identity Platform](https://learn.microsoft.com/entra/identity-platform/)
- [Foundry-Entra-Authentifizierung](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Wie es weitergeht

**Zurück:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Weiter:** [MCP-Implementierungen testen](../../03-GettingStarted/08-testing/README.md),
danach Bereitstellung.
Kehre in Stufe 5 zur [Foundry-Agent-Integration](../mcp-foundry-agent-integration/README.md)
zurück.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->