# Microsoft Entra ID und MCP-Autorisierung

Diese Lektion richtet sich nach [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Die lokalen Python-Übungen verwenden Python **3.13.17**, `mcp` **2.3.0**, und
`azure-identity` **1.27.0**. Das geschützte
[Java-Beispiel](../mcp-oauth2-demo/README.md) verwendet Java **25.0.5.1+2**,
Spring AI **2.1.0**, und MCP Java SDK **2.2.0**.

**Stufe 3 · Mittelstufe · Geschätzte Dauer: 60–120 Minuten**, ohne Einrichtungszeit,
Downloads und Cloud-Bereitstellung. Schließe zuerst [Modul 02: Sicherheit](../../02-Security/README.md),
[einfache Authentifizierung](../../03-GettingStarted/11-simple-auth/README.md),
und die [lokale OAuth-Lektion](../mcp-oauth2-demo/README.md).

Microsoft Entra ID ist ein Identitätsanbieter. Es stellt Tokens aus, die ein separat
konfigurierter MCP-Server überprüfen kann; die Registrierung einer Anwendung allein
schützt keinen Endpunkt.

Der folgende Ablauf verwendet diese Begriffe:

| Begriff | Bedeutung |
| --- | --- |
| Aussteller | Der Autorisierungsserver, der ein Token ausgestellt hat |
| Zielgruppe | Die Ressource, für die das Token bestimmt ist |
| Berechtigungsbereich oder Rolle | Eine für einen Vorgang angeforderte oder gewährte Berechtigung |
| JWT | Ein JSON Web Token mit signierten Angaben wie Aussteller und Zielgruppe |
| OIDC | OpenID Connect, eine auf OAuth aufbauende Identitätsschicht |
| SSRF | Server-Side Request Forgery: Ein Server wird dazu gebracht, ein unbeabsichtigtes Ziel abzurufen |
| PKCE | Proof Key for Code Exchange, der einen Autorisierungscode an den Client bindet, der ihn angefordert hat |
| CIMD | Client-ID-Metadatendokumente, eine Möglichkeit zur Veröffentlichung von Client-Registrierungsinformationen |
| DCR | Dynamische Clientregistrierung, ein veralteter Registrierungsmechanismus in der aktuellen MCP-Spezifikation |

## Lernziele

- Unterscheide öffentliche und vertrauliche OAuth-Clients von MCP-Servern.
- Plane Entra-Registrierungen für eine Remote-MCP-Ressource.
- Überprüfe bei jedem Vorgang Zielgruppe, Aussteller, Berechtigungsbereiche und Anwendungsrollen.
- Trenne die MCP-Autorisierung von nachgelagerten Foundry-Anmeldedaten.
- Teste lokale Autorisierungsgrenzen vor einer von Anmeldedaten abhängigen Bereitstellung.

## Rollen und Ablauf

Der MCP-Server ist eine geschützte Ressource. Der MCP-Client erhält ein Zugriffstoken
für diese Ressource. Entra ID ist der externe Identitäts- und
Autorisierungsanbieter; das Modell ist keine dieser Komponenten.

Eine Desktop- oder Browseranwendung ist in der Regel ein **öffentlicher Client**, unabhängig davon, ob ihr
MCP-Server lokal oder remote ist. Sie kann ein Clientgeheimnis nicht sicher speichern.
Ein Daemon mit geschützten Anmeldedaten ist ein **vertraulicher Client**. Der
Standort des Servers allein bestimmt nicht den Clienttyp.

Für einen interaktiven HTTP-Client:

1. Lies die 401-Challenge des Servers und die Protected Resource Metadata nach RFC 9728.
2. Ermittle den ausgewählten Autorisierungsserver mithilfe validierter OAuth-/OIDC-Metadaten.
3. Verwende einen vorregistrierten Client oder CIMD, sofern der Anbieter dies unterstützt.
4. Fordere den Authorization Code Flow mit PKCE S256, State-Schutz und dem
   RFC 8707 `resource` Indikator für diese MCP-Ressource an.
5. Vergleiche vor dem Einlösen des Codes jede vorhandene Autorisierungsantwort
   `iss` genau mit dem gespeicherten Aussteller. Wenn die Metadaten die Unterstützung des Ausstellers
   angeben, lehne auch einen fehlenden `iss` ab.
6. Füge dieselbe Ressourcenkennung in die Tokenanfrage ein.
7. Sende das an die Zielgruppe gebundene Zugriffstoken mit jeder MCP-HTTP-Anfrage.

Normalisiere den Aussteller einer Autorisierungsantwort nicht vor dem Vergleich.
Speichere Anmeldedaten unter dem ausstellenden Autorisierungsserver und nicht nur unter dem
Anzeigenamen des Servers. DCR ist veraltet. Wenn du es aus Kompatibilitätsgründen beibehältst,
verwende die korrekte `application_type` und an den Aussteller gebundene Registrierung.

Entra-App-Registrierungen und unterstützte Tokenparameter hängen von deinem
Mandanten und dem ausgewählten Ablauf ab. Überprüfe die Integration anhand der aktuellen
Entra- und MCP-Anleitungen. Behaupte nicht, das Protokoll einzuhalten, nur weil ein
generisches OAuth-Bearer-Token funktioniert.

## Konfiguriere eine Remote-Ressource gezielt

Registriere eine Ressourcenanwendung und stelle eng begrenzte delegierte
Berechtigungen und/oder Anwendungsrollen bereit. Registriere den Client separat mit dem
passenden Typ für öffentliche oder/vertrauliche Clients sowie exakt festgelegten Umleitungs-URIs. Verwende einen
mandantenspezifischen vertrauenswürdigen Aussteller, sofern du nicht ausdrücklich eine mandantenübergreifende Vertrauensrichtlinie implementiert und
getestet hast.

Der Ressourcenserver muss die JWT-Signatur anhand der vertrauenswürdigen Schlüssel des Ausstellers, den
Aussteller, die erwartete Zielgruppe, Zeitangaben sowie die für jedes Tool erforderlichen Berechtigungsbereiche oder Rollen überprüfen.
Jedes Token eines vertrauten Mandanten zu akzeptieren, reicht
nicht aus. Speichere Schlüssel sicher zwischen und unterstütze deren Rotation. Deaktiviere die Signatur-
oder Gültigkeitsprüfung nicht, wenn der Abruf von Metadaten fehlschlägt.

Veröffentliche über deine MCP-Anwendung oder dein Gateway korrekte Metadaten für geschützte Ressourcen und eine aussagekräftige Challenge.
Eine Entra-App-Registrierung allein veröffentlicht keine RFC-9728-Metadaten für deinen MCP-Endpunkt.
Eine Entra-App-Registrierung allein veröffentlicht keine RFC-9728-Metadaten für deinen MCP-Endpunkt.

## Transport- und Anwendungskontrollen

Stelle Remote-Endpunkte über HTTPS bereit. Binde lokale HTTP-Endpunkte an `127.0.0.1` und
überprüfe Host und Origin anhand expliziter Zulassungslisten, um DNS-Rebinding zu verhindern. Behandle das Abrufen von OAuth-
oder/CIMD-Metadaten als SSRF-Angriffsfläche, einschließlich
Prüfungen auf Umleitungen und erneute DNS-Auflösung.

Leite ein eingehendes Foundry- oder Graph-Token nicht an MCP weiter und gib ein MCP-Token auch nicht
unverändert an eine nachgelagerte Ressource weiter. Beschaffe ein separates, autorisiertes
Anmeldetoken. Wenn du als OAuth-Proxy fungierst, setze vor dem vorgelagerten Ablauf die Zustimmung des Benutzers für jeden Client durch; ein vorhandenes vorgelagertes Zustimmungs-Cookie reicht nicht aus.
Anmeldetoken. Wenn du als OAuth-Proxy fungierst, setze vor dem vorgelagerten Ablauf die Zustimmung des Benutzers für jeden Client durch; ein vorhandenes vorgelagertes Zustimmungs-Cookie reicht nicht aus.

MCP ist zustandslos: Clientmetadaten sind keine Identität. Wenn eine Anwendung
Zustand zwischen Anfragen speichert, binde den Zugriff an den validierten Aufrufer und überprüfe
die Autorisierung bei jeder Nutzung erneut. Die Sicherheits- [Checkliste](../mcp-security/README.md)
in Stufe 5 behandelt Handles und Anfragen mit mehreren Roundtrips ausführlicher.

## Übe das Einhalten der Autorisierungsgrenze

Verwende die [OAuth-geschützte MCP-Begrüßung](../mcp-oauth2-demo/README.md) um Metadaten,
ressourcengebundene Tokens, Aussteller-/und Zielgruppenprüfung sowie moderne Tool-Aufrufe kennenzulernen.
Der prozessinterne Autorisierungsserver ist eine lokale Testumgebung für die Kommunikation zwischen Maschinen,
**nicht Entra ID**, und implementiert weder PKCE für Browser noch CIMD.

Die [Foundry-Brücke](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
verwendet `DefaultAzureCredential` für die separate Cloudverbindung und einen
offiziellen modernen MCP-Client für einen lokalen Unterprozess. Die Tests simulieren Foundry
und prüfen die Grenzen für Genehmigung und Bereinigung ohne Anmeldedaten.

Die lokale Übung deckt keine Live-Anmeldung bei Entra, keine Mandantenzustimmung, keine externe
Ermittlung von Autorisierungsservern und keine Azure-Bereitstellung ab. Dafür sind ein
konfigurierter Mandant und entsprechende Ressourcen erforderlich. Führe diese Tests durch, bevor du eine
Bereitstellung als durch Entra ID geschützt bezeichnest.

## Übung

Dokumentiere den vorgesehenen Aussteller, den URI der MCP-Ressource, die/Zielgruppe, delegierte Berechtigungsbereiche oder
Anwendungsrollen, den Umleitungs-URI und den Clienttyp. Teste einen falschen Aussteller, eine falsche
Zielgruppe, ein abgelaufenes Token, einen fehlenden Berechtigungsbereich, geänderte Metadaten und verweigerte Zustimmung.
Füge echte Tokens niemals in Quellcode, Notebooks, Test-Fixtures oder Fehlerberichte ein.

Sieh dir für eine lokale Prüfung den `mvn clean verify` Befehl
Die Tests sollten mit `BUILD SUCCESS` enden und eine ressourcengebundene Autorisierung ohne Entra-Mandanten veranschaulichen. Wenn eine lokale Prüfung fehlschlägt, verwende den Maven-
Fehler und die Schritte zur Fehlerbehebung aus der OAuth-Lektion, bevor du fortfährst.
Fehler und die Schritte zur Fehlerbehebung aus der OAuth-Lektion, bevor du fortfährst.

## Überprüfe dein Verständnis

Berechtigt ein gültiges Token aus deinem Mandanten automatisch zur Verwendung jedes MCP-Tools?
Nein. Der Server muss außerdem die vorgesehene Zielgruppe überprüfen und die für jeden Vorgang erforderlichen Berechtigungsbereiche
oder Rollen kontrollieren. Die lokale Übung überprüft keine
Live-Bereitstellung mit Entra.

## Referenzen

- [MCP-Autorisierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Bewährte Sicherheitspraktiken für MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Microsoft Identity Platform](https://learn.microsoft.com/entra/identity-platform/)
- [Entra-Authentifizierung in Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Wie geht es weiter?

**Zurück:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Weiter:** [Testen von MCP-Implementierungen](../../03-GettingStarted/08-testing/README.md),
dann die Bereitstellung.
Sieh dir die [Foundry-Agent-Integration](../mcp-foundry-agent-integration/README.md)
in Stufe 5 erneut an.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->