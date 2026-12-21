# Migrationsnachweise für Modul 02

Beobachtet am **3. Dezember 2026 (UTC)**. Dieser Bericht behandelt die englischsprachigen
Lektionen in Modul 02 und `samples/cimd-dcr-auth`, nicht den gesamten Lehrplan.
Die Migration baut auf dem separaten Abhängigkeitsupdate in
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Dieser Pull Request wird dadurch weder zusammengeführt noch geändert oder ersetzt.

## Ziel und Herkunft

- Protokoll: [MCP `2026-07-28`][spec], der zum Beobachtungsdatum aktuellsten offiziellen stabilen Revision
  beobachtet am Validierungsdatum.
- Runtime: Node.js **26.14.0**, npm **11.21.3**.
- Offizielles TypeScript-SDK: Server/Client/Core **2.4.0**, Node-Adapter
  **2.1.2**, Express-Adapter **2.0.2**.
- Inspector: **2.17.0**, erstellt aus dem offiziellen Release-Quellcode bei Commit
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  Die erstellte CLI `--version` gibt zurück `2.17.0`.

Das Beispiel folgt verifizierten SDK-Deklarationen und diesen Upstream-Quellen:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([moderne Factory für die Bereitstellung][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([Registrierung von Primitiven und Scope-Challenges][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth-Orchestrierung und Bindung an den Issuer][oauth]).

Dies sind Quellenverweise und keine Behauptung, dass das Kursbeispiel kopiert wurde
aus einem Upstream-Beispiel. Die Kurstests sind eigener Integrationscode.

## Native Befehlsausgaben

Ausführen aus `02-Security/samples/cimd-dcr-auth` mit der oben genannten Runtime:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Prüfung | Beobachtetes Ergebnis |
| --- | --- |
| Installation mit sauberer Lockdatei | Bestanden |
| Strikter TypeScript-Build | Bestanden |
| Native Tests | 21 bestanden, darunter die ursprünglichen 12 Tests |
| Integration mit der echten Inspector-CLI | 1 bestanden: Tools auflisten, beide Tools aufrufen |
| Früheres natives npm audit | Exit 0; keine Findings zurückgegeben |
| Abschließende Aktualisierung des Audits | NICHT VERIFIZIERT: HTTP 429; direkter TLS-Fehler der Registry |

`test:inspector` erfordert `INSPECTOR_CLI` um den installierten oder
aus dem Quellcode erstellten CLI-Einstiegspunkt von Version 2.17.0 zu benennen. Es führt diese Datei mit derselben Node
ausführbaren Datei wie der Test-Runner aus. Inspector wird nicht global installiert und es werden keine
gespeicherten OAuth-Anmeldedaten einer Person verwendet.

Das npm-Artefakt von Inspector wurde nicht validiert: Die konfigurierte Registry
stellte das Artefakt von Version 2.17.0 während der Audit-Vorbereitung nicht bereit. Die erfolgreiche
Ausführung hier ist ein Nachweis für den offiziellen **Quellcode-Build**, und kein Beweis
dafür, dass `npx` diese Version in jeder Registry aufgelöst wird.

Die abschließende Aktualisierung der Sicherheitshinweise über die konfigurierte Registry lieferte HTTP
`429 Too Many Requests`. Eine separate Anfrage an `registry.npmjs.org` scheiterte
beim TLS-Handshake; die TLS-Verifizierung wurde nicht deaktiviert. Ein früheres erfolgreiches
Audit ergab keine Findings, aber keine der beiden fehlgeschlagenen Aktualisierungen ist ein sauberes Audit.

## Was die Tests abdecken

Der Ressourcenserver verwendet dieselbe Anwendungsfactory und denselben JWT-Verifizierer in
Tests und beim normalen Start. Es gibt keine Authentifizierungsumgehung in der Produktion.
Der isolierte Issuer existiert ausschließlich unter `test/` und erzeugt für jedes Fixture neue Signatur-
schlüssel.

- Echte HTTP- `server/discover`, `tools/list`, sowie beide `tools/call`
  Operationen; moderne Request-Metadaten und gespiegelte Header.
- `resultType: "complete"`, private Discovery,/Hinweise zum Listen-Cache, nicht unterstützte
  Version `-32022`, Ablehnung der Legacy-Initialisierung und `405` für
  GET-Operationen im Sitzungsstil sowie/DELETE-Operationen.
- JWT-Verifizierung, fehlende und fehlerhafte Autorisierung, Ablauf, Issuer,
  Audience, Client-Identität, Scopes sowie Host- und Origin-Verhalten.
- `403 insufficient_scope` mit einer auffindbaren Scope-Challenge, bevor
  `greet` ausgeführt wird; `registration-info` bleibt für verifizierte Aufrufer verfügbar.
- Autorisierungscode-Austausch mit S256 gemäß offiziellem SDK und Resource Indicators.
  Der Test-Issuer bindet den Code an seine Challenge, Client-ID, Redirect-URI
  und Ressource und stellt dann ein echtes JWT aus, das vom Ressourcenserver akzeptiert wird.
- Issuer-Prüfungen gemäß RFC 9207 vor dem Austausch, exakter Issuer-Abgleich und
  registrierungsgebundener Issuer bei der Auswahl eines anderen Autorisierungsservers.
- Kompatibilität von DCR-Anfrage/und -Antwort, CIMD-Identifier/Dokumentstruktur und
  Beibehaltung von Dienstausfällen als Fehler statt als erfolgreiche
  Authentifizierung oder Rückfall auf ein ungültiges Benutzertoken.

Dieses Beispiel bewirbt keine Ressourcen, Prompts, Abonnements, Handles für den Anwendungsstatus oder MRTR-
Interaktionen. Ihre Sicherheitsanforderungen
werden in den Lektionen erläutert und nicht als implementierte Testabdeckung dargestellt.

## Dokumentation und Abdeckungsgrenzen

Alle sechs englischsprachigen Sicherheitslektionen und die README des Beispiels nennen die Ziel-
revision und aktuelle Quellen zur Autorisierungs-/sicherheit. Die bereitgestellten Korrekturen von Referenz-
Links sind enthalten. Übersetzungen und übersetzte Bilder bleiben unverändert;
der Übersetzungsworkflow muss sie anhand dieser englischen Quellen neu generieren.

Übersetzungsquellen relativ zu `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Der Standard-Markdown-Lint für den abgegrenzten Bereich bleibt **fehlerhaft** hinsichtlich bereits bestehender Formatierung:
659 Findings gegenüber 666 in der unveränderten Sicherheits-Baseline, verteilt auf die
ursprünglichen sieben Dokumente. Ein separater Vergleich ohne Berücksichtigung der Zeilenlänge
ergibt 272 gegenüber 278 Findings. Die Migration beansprucht weder ein fehlerfreies Lint-Ergebnis
noch eine Unterdrückung repositoryweiter Lint-Regeln.

Die abgegrenzte Markdown-Linkprüfung löste alle 37 lokalen Dateilinks auf und überprüfte
die neuen Anker des Request-Modells. Von 77 unterschiedlichen externen URLs antworteten 75
erfolgreich. Die ISO-27001-Seite lieferte HTTP 403, und der verlinkte Artikel der Microsoft
Tech Community zu API Management lieferte HTTP 400; beide sind
**nicht verifiziert**, und wurden weder als defekt bestätigt noch stillschweigend als erfolgreich gewertet.
Raw-HTML-Links, URLs in Codeblöcken und nicht zugehörige Anker waren
nicht Teil dieser Prüfung.

Die OAuth-Tests simulieren Zustimmung und Weiterleitungen mit einem Loopback-Issuer.
Sie sind kein Test eines echten Identitätsanbieter-/Browsers. Öffentliches HTTPS-CIMD-
Hosting und Abruf, echte Benutzerzustimmung, Einstellungen im Anbieter-Dashboard,
Richtlinien für Refresh-Tokens, Cloud-Bereitstellung und die Durchsetzung des SSRF-/Egress
bleiben **nicht verifiziert**. Verwenden Sie einen gepflegten Autorisierungsanbieter
und befolgen Sie die [aktuellen Autorisierungs-][auth] und [Sicherheitsempfehlungen][security]
vor der Bereitstellung.

Das Abhängigkeitsaudit ist ein punktuelles Ergebnis des Paketmanagers und keine
Sicherheitsfreigabe, keine Behebung von GitHub-Warnmeldungen und kein Audit des Verhaltens aller
Tools. Rohdaten zu Warnmeldungen und private Auditdaten sind nicht in diesem öffentlichen Bericht enthalten.
.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->