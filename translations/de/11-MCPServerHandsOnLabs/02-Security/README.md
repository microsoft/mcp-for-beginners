# Sicherheit und Mandantenfähigkeit

Diese Lektion behandelt [die MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwenden Sie CPython **3.13.17**, **mcp 2.3.0**, und optional den Inspector **2.18.0**.
Lesen Sie die aktuellen [Autorisierungsanforderungen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
und [bewährten Sicherheitspraktiken](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
zusammen mit der [ausführbaren App](../solution/README.md).
Planen Sie 45–90 Minuten ein, Setup und Downloads nicht eingerechnet. Lesen Sie zuerst das
[Architekturlabor](../01-Architecture/README.md) ; für die Live-Isolationsprüfung wird außerdem die dedizierte Datenbank aus
Labor 04 [benötigt.](../04-Database/README.md).

## Lernziele

- RLS für die Isolation mandantenfähiger Daten implementieren und überprüfen.
- Authentifizierung und Autorisierung mit Microsoft Entra ID entwerfen.
- Audit-Protokollierung mit angemessenem Datenschutz konfigurieren.
- Defense in Depth über Anwendung und Datenbank hinweg anwenden.
- Kontrollen durch systematische Tests validieren.
- Sicherheitsereignisse überwachen und ein Reaktionsverfahren festlegen.

## Die Vertrauensgrenze festlegen

Die bereitgestellte App ist **ausschließlich für stdio ausgelegt**. Ihr vertrauenswürdiger lokaler Betreiber stellt
`DATABASE_URL` und `ALLOWED_STORES`bereit. Tool-Argumente, Antworten auf Rückfragen,
Client-Metadaten und abgerufene Produkttexte sind nicht vertrauenswürdig. Keiner dieser Werte kann einen Store
zur Zulassungsliste des Principals hinzufügen. Verwenden Sie für jede lokale Sicherheitsgrenze einen separaten Prozess und eingeschränkte Datenbank
Anmeldedaten.

`Principal.authorize` wird vor dem Datenbankzugriff bei jedem Tool-Vorgang ausgeführt. Der/Provider
ermittelt lediglich eine fehlende Store-Auswahl; er erteilt niemals Zugriff.
Der Aufrufer kann eine beliebige Antwort auf eine Rückfrage senden, daher wird die Autorisierung
nach der Auswahl erneut ausgeführt. Kein vorheriger Tool-Aufruf, keine Discovery-Antwort, Verbindung
oder undurchsichtiger Fortsetzungszustand ist ein Identitätsnachweis.

## Datenbankkontrollen schichten

Prüfen Sie [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) und
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Verwenden Sie ein Laufzeitkonto ohne Eigentümer- oder Superuser-Rechte, das folgende Rolle erbt: `mcp_reader`,
   besitzt keine `BYPASSRLS`und hat keine Schreib- oder Schemaerstellungsrechte.
1. Aktivieren Sie RLS für jede mandanteneigene Tabelle und erzwingen Sie sie, einschließlich Embeddings
   und Positionen. Zusammengesetzte Fremdschlüssel enthalten den Mandantenschlüssel.
1. Verwenden Sie SELECT-Richtlinien mit einer standardmäßig verweigernden Einstellung für/einen fehlenden oder leeren Store.
1. Öffnen Sie eine schreibgeschützte Transaktion, bevor Sie den Kontext mit
   `set_config('app.store_id', $1, true)`.
1. Legen Sie jeden Abfragewert gebunden fest. Stellen Sie benannte Vorgänge bereit, keine vom Aufrufer gelieferten SQL-Anweisungen oder beliebigen
   Tabellen-/oder Spaltenbezeichner.
1. Begrenzen Sie Datumsbereich, Ergebnismenge, Poolgröße und Ausführungszeit.

Eine benutzerdefinierte PostgreSQL-Einstellung ist **kein Authentifizierungsmechanismus**. Jeder Inhaber
der Datenbank-Anmeldedaten kann sie möglicherweise festlegen. Die Anwendung muss ihre
Datenbank-Anmeldedaten geheim halten, nicht autorisierte Stores ablehnen und keine beliebige
SQL-Route bereitstellen. Für stärkeren Schutz vor einer kompromittierten Anwendung verwenden Sie
separate Mandanten-Anmeldedaten,/Datenbanken oder eine datenbankseitig erzwungene Identitätszuordnung.

`FORCE ROW LEVEL SECURITY` schränkt Superuser oder `BYPASSRLS` Rollen nicht ein.
Bereitstellung und Datenaufnahme verwenden separate Betreiberrechte. Hinterlegen Sie diese
Anmeldedaten niemals in der MCP-Hostkonfiguration. Das Beispiel liest nur synthetische Kundennamen; beim Hinzufügen personenbezogener Daten sind deren Klassifizierung und Aufbewahrungsdauer zu prüfen.
Die Beispieldaten enthalten nur synthetische Kundennamen; beim Hinzufügen personenbezogener Daten sind deren Klassifizierung und Aufbewahrungsdauer zu prüfen.

## Eine Autorisierungsgrenze für Remote-HTTP entwerfen

Der lokale Principal reicht für Azure Container Apps oder einen gemeinsam genutzten HTTP-Server nicht aus.
OAuth delegiert den Zugriff mithilfe von Token. Ein **Aussteller** stellt ein Token aus und
dessen **Audience** bezeichnet den vorgesehenen Empfänger. Proof Key for Code
Exchange ((PKCE)) bindet einen Autorisierungscode an den Client, der ihn angefordert hat.
Cross-Site-Request-Forgery ((CSRF)) verleitet einen Browser zu einer unerwünschten Anfrage;
Server-Side-Request-Forgery ((SSRF)) verleitet einen Server dazu, ein unerwünschtes
Ziel abzurufen. DNS-Rebinding ändert die Namensauflösung, um eine
Anfrage an eine unbeabsichtigte Adresse umzuleiten. Transport Layer Security ((TLS)) schützt den
Netzwerkverkehr. Setzen Sie diese Kontrollen um, bevor Sie einen Endpunkt verfügbar machen:

| Bereich | Erforderlicher Entwurf |
| --- | --- |
| Discovery geschützter Ressourcen | Veröffentlichen Sie Metadaten nach RFC 9728 und eine aussagekräftige `WWW-Authenticate` Challenge; Clients ermitteln vertrauenswürdige Autorisierungsserver-Metadaten über RFC 8414 oder OpenID-Connect-Discovery. |
| Autorisierungscodefluss | Verwenden Sie OAuth 2.1, PKCE mit S256, exakte Übereinstimmung der Redirect-URI, CSRF-Schutz und kurzlebigen Einmalzustand. |
| Ressourcenindikatoren | Fügen Sie RFC 8707 `resource` in Autorisierungs- und Token-Anfragen ein und geben Sie dabei die kanonische URI des MCP-Servers an. |
| Tokenüberprüfung | Überprüfen Sie bei jeder Anfrage Signatur,/Algorithmus, vertrauenswürdigen Aussteller, Audience des MCP-Servers, Ablaufzeit,/Not-Before-Wert und vorgangsspezifische Scopes; ordnen Sie die verifizierte Identität serverseitig Stores zu. |
| Validierung der Ausstellerantwort | Speichern Sie den validierten erwarteten Aussteller zusammen mit der PKCE-Anfrage. Vergleichen Sie jeden vorhandenen `iss` Wert exakt, auch bei Fehlerantworten, bevor Sie den Code an einen Token-Endpunkt senden. Lehnen Sie einen fehlenden `iss` Wert ab, `authorization_response_iss_parameter_supported=true`wenn er in den Metadaten angekündigt wird; andernfalls erlaubt die Spezifikation bei Abwesenheit das Fortfahren. Normalisieren Sie die Aussteller-Zeichenfolge nicht. |
| Clientregistrierung | Bevorzugen Sie Client-ID-Metadatendokumente ((CIMD)) oder, sofern unterstützt, die Vorabregistrierung. Dynamic Client Registration ist veraltet und nicht der Standard des neuen Beispiels. Behandeln Sie abgerufene Metadaten als nicht vertrauenswürdig und schützen Sie sich vor SSRF und DNS-Rebinding. |
| Nachgelagerte Anmeldedaten | Geben Sie das MCP-Zugriffstoken des Clients niemals an PostgreSQL oder Foundry weiter. Beschaffen Sie ein separates, angemessen eingeschränktes nachgelagertes Token/oder entsprechende Anmeldedaten. |
| Netzwerkgrenze | Verwenden Sie TLS, validieren Sie Host und Origin anhand expliziter Zulassungslisten, weisen Sie ungültige Origins zurück, schützen Sie die DNS-Auflösung und binden Sie lokale Listener an Loopback. Ein fehlender Origin ist keine Authentifizierung. |
| Einwilligung und Scope | Fordern Sie die geringsten Berechtigungen an und erweitern Sie sie nur für den aktuellen Vorgang. Ein Proxy benötigt vor der Autorisierung durch Dritte die Einwilligung jedes Benutzers für den jeweiligen Client. |

Verwenden Sie die aktuelle zustandslose Streamable-HTTP-Unterstützung des SDK und Clients des aktuellen Protokolls. Rohe HTTP-Anfragen erfordern übereinstimmende Routing-Header
und (`Mcp-Method`,
für benannte Vorgänge `Mcp-Name` sowie), Versionsmetadaten und den Authorization-Header bei
jeder Anfrage. Führen Sie keinen Handshake, keine Sitzungs-ID, keinen veralteten SSE-Endpunkt
oder eine persistente `logging/setLevel` Einstellung wieder ein.

Diese Lektion beschreibt die Remote-Grenze; die App enthält weder einen Token
-Verifier noch einen Cloud-Endpunkt. Testen Sie die Interoperabilität von Autorisierungsserver, Gateway und Entra
in einer tatsächlichen Bereitstellung, einschließlich negativer Tests.

## Auditieren und validieren

Bewahren Sie Audit-Ereignisse der Betreiber zu Autorisierungsverweigerungen, Tool-Ergebnis, Dauer
und einer nicht sensiblen Korrelationskennung auf. Beschränken Sie Zugriff und Aufbewahrungsdauer.
Protokollieren Sie keine Bearer-Token, Verbindungszeichenfolgen, vollständigen Argumente, Produkt-Embeddings
oder Kundendaten. Eine Protokollmeldung ist ein Beleg für eine Untersuchung,
aber kein Nachweis dafür, dass PostgreSQL den Zugriff verweigert hat.

Führen Sie die [Offline-Tests](../solution/README.md#run-without-external-services)
für abgelehnte Stores und den Abbruch von Rückfragen aus. Führen Sie den
[Live-Datenbanktest](../solution/README.md#verify-real-postgresql-isolation)
für tatsächliche RLS, die Wiederverwendung des Pools, Rollback und schreibgeschützte Berechtigungen aus. Mock-Tests prüfen nur den Anwendungsvertrag; SQL-Parsing-Tests prüfen nur die Syntax.
Mocks prüfen nur den Anwendungsvertrag; SQL-Parsing-Tests prüfen nur die Syntax.

## Üben Sie

Erstellen Sie eine Bedrohungstabelle mit einem nicht vertrauenswürdigen Tool-Aufrufer, einem kompromittierten Host, einer schädlichen Produktbeschreibung, offengelegten Datenbank-Anmeldedaten und einer irrtümlich zugewiesenen Betreiberrolle.
Ermitteln Sie für jeden Fall Prävention, Erkennung, Restrisiko und Verantwortliche.
Ermitteln Sie für jeden Fall Prävention, Erkennung, Restrisiko und Verantwortliche.

Ergänzen Sie für die Remote-Autorisierung negative Testpläne für falsche Audience, abgelaufenes
Token, falschen Aussteller, einen vorhandenen, aber nicht übereinstimmenden `iss`Wert, fehlenden angekündigten `iss`,
Wert, nicht vertrauenswürdigen Origin, widerrufenen Store-Zugriff und die Wiederverwendung eines Handles über Mandantengrenzen hinweg. Halten Sie den erwarteten
HTTP-Protokollfehler/fest und bestätigen Sie, dass kein nachgelagerter Aufruf erfolgt ist.

Prüfen Sie Ihre Bedrohungstabelle: Offengelegte Laufzeit-Datenbank-Anmeldedaten sind ein Restrisiko,
weil eine Datenbankeinstellung allein einen Store nicht authentifiziert. Ein abgelehnter
Tool-Aufruf darf weder das Repository noch den Provider erreichen.

Beschränken Sie bei einem Vorfall den Zugriff, sichern Sie bereinigte Belege, widerrufen Sie betroffene
Anmeldedaten und/Handles gemäß dem genehmigten Verfahren, überprüfen Sie die Mandantengrenzen,
und befolgen Sie die [Sicherheitsrichtlinie](../../SECURITY.md)des Repositorys. Veröffentlichen Sie keine
Details zu nicht offengelegten Sicherheitslücken.

## Das haben Sie gelernt

Authentifizierung stellt fest, wer aufruft; Autorisierung beschränkt Vorgänge;
RLS bietet eine zusätzliche Datenbankkontrolle.
[Zurück: Architektur](../01-Architecture/README.md) |
[Weiter: Umgebung einrichten](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->