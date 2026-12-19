# Enterprise-Authentifizierungslabor: TypeScript-Lösung

> Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dieser Port führt den Kernvertrag des Labs im selben Prozess aus, mit denselben lokalen Ausstellern,
Zielgruppen und Client-IDs wie in der [Python-Lösung](../python/README.md). Er
benötigt kein MCP-SDK, da er die Token-Ausstellung und -Prüfung statt eines
MCP-Transports abdeckt. Bei jedem Durchlauf werden die Signaturschlüssel generiert, sodass das Repository keine
Schlüssel enthält.

## Voraussetzungen

- Node.js 26.14.0
- Keine Cloud-Ressourcen, Konten oder Netzwerkzugriff

## Ausführen

Führen Sie in diesem Ordner Folgendes aus:

```powershell
npm ci
npm run build
npm test
```

Erwartet werden `tests 13`, `pass 13`, und `fail 0`. Um für jedes Szenario eine Zusammenfassung ohne Token auszugeben, führen Sie
Folgendes aus `npm start`.

## Was die Tests belegen

Jeder Test endet mit einem Audit in `src/audit.ts`, das jedes Token überprüft,
das ausgestellt oder akzeptiert wurde, und einen Fehler auslöst, wenn ein Ablauf den Zugriff erweitert. Ein Ablauf, der
angehalten werden muss, liefert außerdem weder eine Tokenantwort noch ein Tool-Ergebnis.

| Kriterium | Test |
| --- | --- |
| Drei unterschiedliche Audiences beim ID-JAG-Austausch; der MCP-Server weist ein ID-JAG-Token zurück | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Ein Client-Credentials-Token hat keinen Benutzer-Subject und kann kein benutzerdelegiertes Tool aufrufen | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Ein Token mit falscher Audience wird zurückgewiesen; ein Token mit korrekter Audience dient als Kontrolle | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Fallback auf Benutzerdelegierung, wenn EMA nicht angekündigt wird | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Ein sauberer Fehler, wenn EMA erforderlich ist oder kein Fallback verfügbar ist | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Ein RFC-9207- `iss` Mismatch stoppt den Client, bevor ein Token angefordert wird | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Ein abgelehnter Refresh-Token führt zur erneuten Autorisierung mit denselben Scopes | `handles a declined refresh token by re-authorizing with the same scopes` |
| Keine `offline_access` Anforderung, wenn der AS es nicht aufführt | `doesn't ask for offline_access when the AS doesn't list it` |
| Eine Aktualisierung fügt niemals Scopes hinzu | `never lets a refresh add scopes` |
| Metadaten-URLs mit Pfad in der SEP-2351-Reihenfolge | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Anmeldedaten sind nach Aussteller indiziert | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Benutzerdelegierung mit PKCE, `resource`und Step-up | `user delegation steps up to notes:write and acts for Alice` |

Wenn du den `iss` Vergleich aus `checkAuthorizationResponse` in
`src/client.ts`, schlagen die beiden RFC-9207-Tests fehl.

## Was dieser Port nicht abdeckt

Das Python-Lab behandelt außerdem Folgendes, was dieser Port nicht abdeckt:

- Die Authentifizierungsanbieter des MCP-Python-SDK anhand der Fixtures
- CIMD- und DCR-Registrierung nach dem Umzug des Servers sowie DCR `application_type`
- Die Tabellen zu ID-JAG-Claim-Verstößen und IdP-Gruppenrichtlinien
- Ein Test, der nicht übereinstimmende `Mcp-Method` oder `Mcp-Name` Header sendet. Der
  Ressourcenserver prüft sie, aber kein Test in diesem Port sendet eine Abweichung.
- Die Konsistenzprüfungen von Transcript und README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->