# CIMD-Autorisierungsbeispiel

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Optionales fortgeschrittenes Lab. Geschätzte Dauer:** 60–120 Minuten, ohne Setup,
Downloads, Provider-Konfiguration und Cloud-Bereitstellung. Bearbeiten Sie zuerst die
[Sicherheitslektion](../../README.md), [einfache Authentifizierung](../../../03-GettingStarted/11-simple-auth/README.md),
und [OAuth-Lektion](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
Für dieses Lab sind ein kompatibler externer Autorisierungsanbieter und ein öffentlicher
HTTPS-Endpunkt erforderlich; die lokalen Tests benötigen diese nicht.
Die [fortgeschrittenen Begriffe](../../README.md#terms-for-the-advanced-references)
definieren JWT, PKCE und verwandte Autorisierungskonzepte.

Dieses TypeScript-Beispiel vergleicht zwei Möglichkeiten, wie ein OAuth-Client eine Identität erhalten kann,
bevor er auf einen geschützten MCP-Server zugreift:

- **Client-ID-Metadatendokumente (CIMD)** verwenden eine stabile HTTPS-URL als
  `client_id`. Dies ist der bevorzugte Mechanismus für Clients und Autorisierungsserver,
  zwischen denen noch keine Beziehung besteht.
- **Dynamische Clientregistrierung (DCR)** fordert den Autorisierungsserver auf, zur Laufzeit
  eine opake Client-ID auszustellen. MCP `2026-07-28` behält DCR nur aus Gründen der Abwärtskompatibilität bei.


Das Beispiel verwendet das stabile MCP-TypeScript-SDK v2 und das zustandslose
MCP-Anforderungsmodell `2026-07-28`. Es ist für einen externen OAuth-2.1-/OpenID-
Connect-Autorisierungsserver wie Auth0 konzipiert. Der MCP-Server ist ein Ressourcenserver:
Er validiert Zugriffstoken, authentifiziert jedoch keine Benutzer und stellt keine
Token aus.

**Ziel:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript-Server/Client/Core **2.4.0**, Node-Adapter **2.1.2** und Express-
Adapter **2.0.2**. Der Server lehnt veralteten Datenverkehr ab; Testclients fixieren die
Revision, anstatt einen automatischen Fallback auf veraltete Versionen zu aktivieren. Befolgen Sie die
[Autorisierungsanforderungen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
und [bewährten Sicherheitspraktiken](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Lernziele

Nach Abschluss dieses Beispiels können Sie:

- Erklären, warum CIMD für neue MCP-Clients DCR vorzuziehen ist.
- Ein gültiges CIMD-Dokument für einen öffentlichen nativen Client veröffentlichen.
- Einen MCP-Ressourcenserver für OAuth-Erkennung und JWT-Validierung konfigurieren.
- CIMD und DCR mit demselben MCP-Server und Autorisierungsserver erproben.
- Einen OAuth-Bereich innerhalb eines MCP-Tools durchsetzen.
- Erkennen, welche Aufgaben dem Client, dem Ressourcenserver und dem
  Autorisierungsserver obliegen.

## Architektur

```mermaid
flowchart LR
    Client[MCP Inspector or client]
    CIMD[HTTPS client metadata document]
    AS[OAuth authorization server]
    MCP[MCP resource server]

    Client -->|CIMD: URL client_id| AS
    AS -->|fetch and validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token and MCP request| MCP
    MCP -->|discover keys and validate token| AS
```

Der Autorisierungsserver wählt den Registrierungsmechanismus aus und validiert ihn.
Der MCP-Server sieht nur den resultierenden verifizierten Anspruch `client_id`. Eine HTTPS-URL
mit einem Pfad hat die Form einer CIMD-Kennung; sie beweist nicht, dass der Anbieter
ein Metadatendokument validiert hat. Eine opake ID reicht nicht aus, um DCR nachzuweisen, da auch ein
vorregistrierter Client eine opake ID verwenden kann; die optionale Einstellung
`DCR_CLIENT_ID_PREFIX` liefert einen anbieterspezifischen Demo-Hinweis.

## Registrierungspriorität

MCP-Clients, die alle Mechanismen unterstützen, sollten diese Reihenfolge verwenden:

1. Verwenden Sie vorregistrierte Clientinformationen, wenn diese bereits verfügbar sind.
2. Verwenden Sie CIMD, wenn der Autorisierungsserver
   `client_id_metadata_document_supported: true` bekannt gibt.
3. Verwenden Sie DCR nur als Fallback, wenn der Server ein
   `registration_endpoint` bekannt gibt.
4. Bitten Sie den Benutzer um vorregistrierte Clientinformationen, wenn nichts davon
   verfügbar ist.

## Projektstruktur

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## Voraussetzungen

- Node.js **26.14.0 LTS** oder neuer. Die Skripte verwenden `--env-file` und `--import`.
- Einen OAuth-2.1-/OpenID-Connect-Autorisierungsserver, der Folgendes unterstützt:
  - Autorisierungscode-Flow mit S256-PKCE.
  - OAuth Protected Resource Metadata und Resource Indicators.
  - JWT-Zugriffstoken und einen JWKS-Endpunkt.
  - CIMD sowie DCR, wenn Sie den veralteten Fallback vergleichen möchten.
- MCP Inspector **2.17.0** oder einen anderen ausdrücklich modernen MCP-`2026-07-28`-Client.
- Eine öffentliche HTTPS-URL für das CIMD-Dokument. Ein Entwicklungstunnel eignet sich
  für das Lab; verwenden Sie in der Produktion eine stabile Domain.

## Installation und Tests

Wechseln Sie im Stammverzeichnis des Repositorys in das Beispielverzeichnis:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

Verwenden Sie in PowerShell stattdessen `cd 02-Security\samples\cimd-dcr-auth`. Führen Sie dann Folgendes aus:

```bash
npm ci
npm run build
npm test
```

Die Tests verwenden kurzlebige lokale Signaturschlüssel, einen Loopback-Test-Issuer und dieselbe
HTTP-Anwendung und denselben JWT-Verifizierer wie `npm start`. Dafür ist kein Konto bei einem
Autorisierungsserver erforderlich. Bei erfolgreicher Ausführung gibt es keine fehlgeschlagenen Tests.
Die Tests decken Folgendes ab:

- CIMD-Dokumentstruktur und URL-Beschränkungen.
- Korrekte Klassifizierung von URL- und opaken Client-IDs.
- Verarbeitung von DCR-Anfragen und -Antworten.
- Zurückweisung unsicherer DCR-Endpunkte außerhalb des Loopback-Bereichs.
- Validierung von JWT-Signatur, Issuer, Zielgruppe, Ablaufzeit, Client-ID und Scope.
- Erkennung und beide Tools über echtes HTTP, ohne Handshake- oder Sitzungsheader.
- `resultType`, private Cache-Hinweise, erforderliche HTTP-Header und `-32022`-Fehler.
- Host-/Origin-Prüfungen, Bearer-Parsing, Token-Zurückweisung und HTTP-`403`-Scope-Step-up.
- S256-Autorisierungscode-Austausch mit RFC-8707-`resource` und nach Issuer-Schlüssel
  verwalteten Anmeldedaten über den offiziellen SDK-Client. Das Fixture simuliert die Zustimmung des Benutzers;
  dies ist kein interaktiver Browser- oder Echtanbieter-Anmeldetest.
- RFC-9207-Prüfungen vor dem Code-Austausch, einschließlich eines vorhandenen `iss` ohne
  Bekanntgabe und eines fehlenden `iss`, wenn Unterstützung bekannt gegeben wird.
- Neue Registrierung nach Auswahl eines anderen Autorisierungsservers.

Das Fixture ruft keine öffentliche CIMD-URL ab und implementiert keinen produktiven
Autorisierungsserver. Das öffentliche Hosting des HTTPS-Dokuments sowie die Einwilligung, die CIMD-Validierung,
die Richtlinie für Aktualisierungstoken und die Dashboard-Konfiguration Ihres Anbieters müssen weiterhin
manuell überprüft werden.

### Inspector-Integration

Setzen Sie `INSPECTOR_CLI` auf den absoluten Pfad zu einem installierten oder aus dem Quellcode erstellten Inspector-
CLI-Einstiegspunkt 2.17.0 und führen Sie dann Folgendes aus:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Dadurch werden isolierte Loopback-Dienste gestartet, der echte Inspector mit
`--transport http --protocol-era modern --connect-timeout 15000` ausgeführt, die
Tools aufgelistet, beide Tools mit einem verifizierten Test-JWT aufgerufen und alle Dienste heruntergefahren.
Der gespeicherte OAuth-Status wird dabei nicht verwendet.

## Autorisierungsserver konfigurieren

Die genauen Bezeichnungen der Steuerelemente unterscheiden sich je nach Anbieter. Konfigurieren Sie diese Funktionen:

1. Erstellen Sie eine API oder einen Ressourcenserver, dessen Kennung genau Ihrer MCP-
   URL entspricht, einschließlich `/mcp`, zum Beispiel `http://127.0.0.1:3001/mcp`.
2. Verwenden Sie RS256-Zugriffstoken und fügen Sie einen Anspruch `client_id` oder `azp` hinzu.
3. Fügen Sie die Berechtigung oder den Scope `tool:greet` hinzu.
4. Aktivieren Sie den Autorisierungscode-Flow mit S256-PKCE für öffentliche native Clients.
5. Aktivieren Sie Client-ID-Metadatendokumente.
6. Aktivieren Sie für den Vergleich Dynamic Client Registration.
7. Stellen Sie sicher, dass die Metadaten des Autorisierungsservers Folgendes bekannt geben:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint`, wenn DCR aktiviert ist
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true`, wenn Antworten
     RFC-9207-`iss` enthalten

### Auth0-Beispiel

Aktivieren Sie in Auth0 Client ID Metadata Document Registration, OIDC Dynamic
Application Registration und Resource Parameter compatibility. Erstellen Sie eine API,
deren Kennung genau der MCP-URL entspricht, und fügen Sie die Berechtigung `tool:greet` hinzu.
Erlauben Sie dem Testbenutzer und Drittanbieter-Clients, diese Berechtigung anzufordern.

Anbieter-Dashboards und die Verfügbarkeit von Funktionen ändern sich mit der Zeit. Lesen Sie die
Dokumentation des Anbieters, bevor Sie diese Einstellungen außerhalb dieses Labs verwenden.

## Beispiel konfigurieren

Erstellen Sie `.env` anhand des Beispiels:

```powershell
Copy-Item .env.example .env
```

In Bash-kompatiblen Shells:

```bash
cp .env.example .env
```

Legen Sie diese Werte fest:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Wichtige Details:

- `AUTHORIZATION_SERVER_ISSUER` muss genau mit `issuer` in den ermittelten
  Metadaten des Autorisierungsservers übereinstimmen, einschließlich eines abschließenden Schrägstrichs.
- `MCP_SERVER_URL` muss der Zielgruppe des Zugriffstokens entsprechen.
- `CLIENT_METADATA_URL` muss HTTPS verwenden, einen Nicht-Root-Pfad enthalten und die
  öffentliche URL sein, unter der die Metadatenroute erreichbar ist. Abfragezeichenfolgen und Fragmente werden
  zurückgewiesen, damit die Route und `client_id` identisch bleiben.
- `OAUTH_REDIRECT_URIS` ist eine durch Kommas getrennte Zulassungsliste. Standardmäßig ist die Loopback-Callback-URL von MCP
  Inspector eingetragen.
- `DCR_CLIENT_ID_PREFIX` ist optional und anbieterspezifisch. Lassen Sie das Feld leer, wenn
  Ihr Anbieter kein zuverlässiges DCR-Präfix hat.

## CIMD-Dokument veröffentlichen

Starten Sie einen Tunnel, der seinen öffentlichen HTTPS-Ursprung an `127.0.0.1:3001` weiterleitet.
Setzen Sie `CLIENT_METADATA_URL` auf diesen Ursprung plus `/client-metadata.json` und führen Sie dann Folgendes aus:

```bash
npm run build
npm start
```

Überprüfen Sie beide Erkennungsdokumente:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Der Health-Endpunkt gibt `{"status":"ok"}` zurück; die Metadaten-Endpunkte geben
JSON zurück. Vergleichen Sie `client_id` in den Clientmetadaten und die Ressourcenkennung
in den geschützten Ressourcenmetadaten mit Ihren konfigurierten URLs.

`client_id`, das von der öffentlichen HTTPS-Metadaten-URL zurückgegeben wird, muss bytegenau
mit dieser URL übereinstimmen. Der Autorisierungsserver muss das Dokument und
dessen Weiterleitungs-URI validieren, bevor er ein Token ausstellt.

> [!NOTE]
> Das Beispiel hostet das Clientdokument und den MCP-Ressourcenserver in einem Prozess,
> um das Lab klein zu halten. In der Produktion besitzt und hostet der MCP-Client sein CIMD-
> Dokument unabhängig vom Ressourcenserver.

## CIMD und DCR vergleichen

Starten Sie MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.17.0
```

Verwenden Sie Streamable HTTP und verbinden Sie sich mit `http://127.0.0.1:3001/mcp`.
Verwenden Sie Inspector 2.17.0 im **modernen** Protokollmodus; wählen Sie keinen automatischen
Fallback auf veraltete Versionen. Wenn die Registry 2.17.0 noch nicht veröffentlicht hat, verwenden Sie stattdessen die
[offizielle Release-Quelle](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0),
statt einen älteren Inspector einzusetzen.

### CIMD (bevorzugt)

1. Geben Sie die öffentliche `CLIENT_METADATA_URL` als OAuth-Client-ID ein.
2. Fordern Sie `tool:greet` sowie alle vom Anbieter benötigten Identitäts-Scopes an.
3. Schließen Sie die Anmeldung und Zustimmung ab.
4. Rufen Sie `registration-info` auf. Das Tool meldet `mechanism: "cimd"`.
5. Rufen Sie `greet` mit `{"name":"Ada"}` auf. Mit `tool:greet` lautet das Textergebnis
   `Hello, Ada.`. Ohne diesen Scope fordert der Server stattdessen die Autorisierung der Anfrage an.

### DCR (Kompatibilitäts-Fallback)

1. Löschen Sie den gespeicherten OAuth-Status von Inspector.
2. Lassen Sie die OAuth-Client-ID leer, damit Inspector das bekannt gegebene
   `registration_endpoint` verwenden kann.
3. Schließen Sie die Anmeldung und Zustimmung ab.
4. Rufen Sie `registration-info` auf.
5. Wenn `DCR_CLIENT_ID_PREFIX` den vom Anbieter generierten IDs entspricht, meldet das Tool
   `mechanism: "dcr"`; andernfalls meldet es korrekterweise
   `opaque-client-id`.

Sie können die Registrierungsanfrage auch direkt vorführen:

```bash
npm run build
npm run register:dcr
```

Der Helfer gibt die zurückgegebene Client-ID aus, aber niemals ein Client-Secret.
Behandeln Sie jedes zurückgegebene Secret als vertraulich und speichern Sie es in einem geeigneten Secret Store.

## Fehlerbehebung

- **Umgebungsvariable fehlt:** Vergleichen Sie `.env` mit `.env.example` und
  starten Sie den Server neu. Teilen Sie bei Hilfsanfragen keine Token oder Secrets.
- **Issuer- oder Zielgruppenabweichung:** Vergleichen Sie den konfigurierten Issuer genau,
  einschließlich des abschließenden Schrägstrichs, mit den Anbietermetadaten. Die Zielgruppe des Tokens
  muss `MCP_SERVER_URL` entsprechen, einschließlich `/mcp`.
- **Unzureichender Scope:** Fordern Sie `tool:greet` beim Anbieter an und beziehen Sie ein
  neues Token, bevor Sie `greet` aufrufen.
- **CIMD wird nicht abgerufen:** Stellen Sie sicher, dass die öffentliche HTTPS-Metadaten-URL
  für den Anbieter erreichbar ist und genau mit dem zurückgegebenen `client_id` übereinstimmt.
  Unterstützung und Einwilligungseinstellungen unterscheiden sich je nach Anbieter.
- **Inspector-Paket nicht verfügbar:** Verwenden Sie die oben verlinkte offizielle Quellcode-
  Veröffentlichung; für die lokale Testsuite ist Inspector nicht erforderlich.

Beenden Sie den Server mit Strg+C und stoppen Sie den Entwicklungstunnel, wenn Sie fertig sind.

## Tools

| Tool | Erforderlicher Scope | Zweck |
| --- | --- | --- |
| `registration-info` | Verifizierter Client | Client-ID-Typ melden |
| `greet` | `tool:greet` | Autorisierung pro Tool demonstrieren |

## Sicherheitshinweise

- Validieren Sie JWT-Signaturen über den JWKS-Endpunkt des Autorisierungsservers.
- Verlangen Sie eine exakte Übereinstimmung von Issuer und Zielgruppe.
- Verlangen Sie Ansprüche für Ablaufzeit und Client-ID.
- Akzeptieren Sie niemals ein Token, das für eine andere Ressource ausgestellt wurde.
- Leiten Sie das MCP-Token niemals an eine nachgelagerte API weiter.
- Binden Sie DCR-Anmeldedaten an den Issuer, der sie erstellt hat.
- Ordnen Sie Token und Registrierungen dem Issuer zu; registrieren Sie sich bei einem Wechsel des
  Autorisierungsservers erneut. Vergleichen Sie vor dem Austausch eines Codes jedes vorhandene
  `iss` genau mit dem Issuer, der vor der Weiterleitung aufgezeichnet wurde, selbst wenn es nicht
  bekannt gegeben wurde. Lehnen Sie ein fehlendes `iss` ab, wenn die Metadaten Unterstützung bekannt geben.
- CIMD-Weiterleitungs-URIs durch exakte Übereinstimmung validieren.
- SSRF-Schutzmaßnahmen anwenden, wenn ein Autorisierungsserver CIMD-URLs abruft.
- Aufgelöste Adressen und Weiterleitungsrichtlinien für OAuth/CIMD-Abrufe erzwingen,
  Antwortgrößen/Zeitlimits und eingeschränkten ausgehenden Netzwerkverkehr festlegen. Dieses lokale Lab prüft
  konfigurierte Endpunktschemata und die Issuer-Identität, nicht eine allgemeine SSRF-
  Richtlinie für beliebige öffentliche Metadaten.
- HTTPS für Autorisierungs- und Metadatenendpunkte außerhalb von Loopback-
  Entwicklungsumgebungen verwenden.
- DCR nicht aus einer undurchsichtigen Client-ID ableiten, es sei denn, der Anbieter dokumentiert eine
  zuverlässige Konvention für Identifikatoren.

## Aktuelles Verhalten auf Protokollebene

Jede Anfrage enthält die reservierte Protokollversion, Clientinformationen und Fähigkeiten
in `_meta`und `MCP-Protocol-Version`, `Mcp-Method`,
und `Mcp-Name` für `tools/call`. Das SDK stellt diese Felder bereit und validiert sie.
Verwenden Sie `server/discover`statt `initialize`; GET und DELETE geben `405`.
Der Server validiert `Host` und ein vorhandenes `Origin`, überprüft jedes JWT und
fordert `greet` mit `403 insufficient_scope` heraus, bevor der Aufruf bei Bedarf ausgeführt wird.
`registration-info` funktioniert weiterhin mit einem verifizierten Token, dem `tool:greet`.

Das SDK gibt `resultType: "complete"` aus und setzt für zwischenspeicherbare Discovery-/Listen
standardmäßig `ttlMs: 0`, `cacheScope: "private"`fest. Dieses Beispiel kündigt ausschließlich Tools an
– Ressourcen, Prompts, Abonnements oder MRTR-Interaktionen sind nicht implementiert.
Hinweise zu MRTR, expliziten Zustands-Handles, Dateisystemisolierung und protokollierung pro Anfrage finden Sie in der
Checkliste des Moduls [Checkliste des Moduls](../../README.md#secure-the-current-request-model).

### Hinweise zu Legacy-Funktionen

[Roots, Sampling, Logging und DCR sind veraltet, wurden aber nicht entfernt](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Der optionale DCR-Helfer vergleicht Registrierungsmethoden; er aktiviert jedoch nicht
das Bereitstellen des veralteten MCP-Protokolls. Für neue Clients sollten Sie CIMD oder eine Vorregistrierung bevorzugen.

## Referenzen

- [MCP-Autorisierungsspezifikation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP-Clientregistrierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP-Sicherheits-Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Autorisierungsleitfaden für MCP TypeScript SDK v2](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [Dynamische OAuth-Clientregistrierung (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [Entwurf zum OAuth Client ID Metadata Document](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Danksagung

Der vergleichende Lehransatz wurde inspiriert von
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Dieses
Beispiel ist eine originäre, anbieterneutrale Implementierung, die für diesen Lehrplan mit dem offiziellen
MCP TypeScript SDK v2 erstellt wurde.

## Was Sie gelernt haben

Der lokale Server validiert Tokens bei jeder Anfrage und verlangt `tool:greet`
für `greet`. CIMD und DCR sind Möglichkeiten, einen Client zu identifizieren oder zu registrieren; keines von beiden
ersetzt die Tokenvalidierung oder Autorisierung durch den Ressourcenserver.

## Setzen Sie Ihre Lernreise fort

**Zurück:** [Lektion zu Sicherheit](../../README.md) und
[OAuth-Lektion](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Weiter:** [Microsoft Entra-Sicherheit](../../../05-AdvancedTopics/mcp-security-entra/README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->