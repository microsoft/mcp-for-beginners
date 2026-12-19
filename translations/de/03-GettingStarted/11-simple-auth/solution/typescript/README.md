# Lokale JWT-Autorisierung

Diese Lektion richtet sich nach [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Führen Sie einen lokalen Server aus, der ein signiertes Lehrtoken und dessen Geltungsbereich überprüft.

## Was Sie lernen werden

Erzeugen Sie ein Token, rufen Sie ein geschütztes Tool auf und untersuchen Sie einen abgelehnten Geltungsbereich.

## Voraussetzungen

Verwenden Sie Node.js 26.14.0 LTS. Diese lokale HS256-Übung vermittelt Tokenvalidierung und
die Prüfung des Geltungsbereichs, nicht OAuth für den Produktiveinsatz. Machen Sie sie nicht öffentlich zugänglich und verwenden Sie ihre
Lehrtokens nicht erneut.
Sehen Sie sich zuerst die [Authentifizierungslektion](../../README.md) an.

## Einrichten und ausführen

Installieren Sie in diesem Verzeichnis die Abhängigkeiten und erstellen Sie den Build:

```sh
npm ci
npm run build
```

Erzeugen Sie in PowerShell ein Signaturgeheimnis und anschließend ein kurzlebiges Token:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Der Generator speichert das Token in der ignorierten `.env.token` Datei, ohne es
auszugeben oder zu ändern `.env`. Wenn Sie ein weiteres Token erzeugen, wird `.env.token`.
Teilen Sie das Token nicht und committen Sie die Datei nicht. Beschränken Sie den Zugriff auf die Datei mithilfe der Berechtigungen
Ihres Betriebssystems. Das Token läuft nach einer Stunde ab.
Auf POSIX-Systemen legt der Generator vor dem Schreiben Besitzerberechtigungen fest,
auch wenn eine vorhandene Datei ersetzt wird. Unter Windows müssen Sie die ACL der Datei
selbst konfigurieren; POSIX-Modusbits bieten keinen Schutz durch Windows-ACLs.
Führen Sie in einem zweiten Terminal in diesem Verzeichnis `npm run client`aus. Der Client liest
dieses Token ein und fixiert `2026-07-28`;
überprüft bei jeder Anfrage HS256, Ablaufzeit, Aussteller, Zielgruppe, Benutzer und `User.Read` den Geltungsbereich
. Legen Sie beim Neustart des Servers denselben `JWT_SECRET` fest.

Der Server bindet sich an `127.0.0.1:8000/mcp`und weist nicht vertrauenswürdige Host/Origin-Werte zurück
und verwaltet keine sitzungsbasierten Transports. `process-files` erhält seine Dateiliste
explizit, statt verborgenen sitzungsbezogenen Zustand zu speichern. Der Client
meldet `Files processed: 3`: Das Beispiel zählt die angegebenen Namen; es
liest diese Dateien nicht. Ändern Sie in `src/server.ts`den erforderlichen Geltungsbereich von `User.Read`
zu `User.Write`, erstellen Sie den Build neu und starten Sie den Server neu, um einen `403`zu beobachten. Stellen Sie den ursprünglichen
Geltungsbereich wieder her und erstellen Sie den Build erneut, wenn Sie fertig sind.

## Konzepte

Ein JSON Web Token (JWT) enthält Claims wie Aussteller und Zielgruppe.
HS256 signiert das Token mit einem gemeinsamen Geheimnis; ein Geltungsbereich bezeichnet eine Berechtigung.
Diese lokale Übung ist kein OAuth-Autorisierungsserver.

## Fehlerbehebung

Wenn der Client oder das Token-Prüfskript `Run npm run generate first`,
meldet, führen Sie `npm run generate` in diesem Verzeichnis aus, um `.env.token`zu erstellen, und versuchen Sie es erneut.

Wenn der Client `401`erhält, erzeugen Sie ein neues Token mit demselben `JWT_SECRET`
, das der laufende Server verwendet. Prüfen Sie, ob der Server läuft, falls die Verbindung
abgelehnt wird.

## Regressionstests ausführen

Führen Sie `npm test` in diesem Verzeichnis aus, um die Regressionen bei der Token-Erzeugung und der Token-Datei
auszuführen. Die gemeinsame JavaScript-Validierungssuite führt diese Tests ebenfalls aus.
Der POSIX-Berechtigungstest wird unter Windows übersprungen und überprüft keine Windows-ACLs.

## Überprüfen Sie Ihr Verständnis

Gewährt eine gültige Signatur allein Zugriff? Nein. Dieser Server prüft außerdem
die Claims des Tokens und den erforderlichen Geltungsbereich.

## Zusammenfassung

Der Server prüft die Signatur, die Claims und den erforderlichen Geltungsbereich eines Tokens.

## Wie geht es weiter?

Fahren Sie fort mit [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->