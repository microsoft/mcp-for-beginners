# Überprüfen von OAuth-Zugriffstokens mit eingeschränkten Berechtigungen

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Führen Sie einen lokalen MCP-Server aus, der Tokens mit eingeschränkten Berechtigungen von einem vertrauenswürdigen Aussteller akzeptiert.

## Das lernen Sie

Überprüfen Sie die Signatur und Claims eines Tokens und verlangen Sie einen bestimmten Scope.

## Voraussetzungen

Verwenden Sie CPython **3.13.17**, **mcp==2.3.0**, und **PyJWT==2.15.1**.
Sie benötigen einen vertrauenswürdigen Aussteller, der ein Zugriffstoken für diese lokale Ressource ausstellen kann.
Begriffe wie JWT, RS256 und JWKS werden im
[JWT-Lab](../../code/jwt-lab/python/README.md).

## Einrichten und Ausführen

Führen Sie in diesem Verzeichnis Folgendes aus:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Verwenden Sie unter macOS oder Linux `source .venv/bin/activate` und
`[ -e .env ] || cp .env.example .env`. Beim Kopieren bleibt eine vorhandene
`.env` Datei erhalten.
Legen Sie `OAUTH_ISSUER`, `OAUTH_JWKS_URL`und `MCP_RESOURCE` Ihren vertrauenswürdigen
Autorisierungsserver und lokalen Endpunkt fest. Die Ressource muss
`http://127.0.0.1:8000/mcp` für diesen Startbefehl konfiguriert sein.
Rufen Sie ein Zugriffstoken mit dieser Ressource/als Audience und genau diesem Scope ab
`Admin.Write`; setzen Sie `MCP_ACCESS_TOKEN`. Der Verifizierer verlangt `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`und einen durch Leerzeichen getrennten `scope` String.
Die Ausstellerkonfiguration muss mit der genauen Aussteller-URL des Tokens übereinstimmen.
Verwenden Sie für den Aussteller und JWKS außerhalb der lokalen Entwicklung HTTPS.

```powershell
python server.py
```

Führen Sie den Befehl in einem anderen Terminal mit derselben Umgebung aus: `python client.py`.
Das Ergebnis enthält die aktuelle Zeit mit einem `+00:00` UTC-Offset.
Committen Sie niemals `.env`. `util.py` überprüft Tokens; es generiert keine
Tokens mehr und schreibt keine Zugangsdaten in `.env`.

## Was Sie lernen und überprüfen

Der Server validiert RS256-Signaturen über die konfigurierte JWKS-URL,
Aussteller, Audience, Ablaufzeit, Identitäts-Claims und die exakte Zugehörigkeit zum Scope.
Das SDK `AuthSettings(validate_token_resource=True)` fügt die Ressourcenbindung hinzu.
Das SDK stellt Metadaten für geschützte Ressourcen gemäß RFC 9728 und 401-Challenges bereit;
RFC 8707 bindet ausgestellte Tokens an diese Ressource.
Der Server leitet Zugriffstokens nicht an einen anderen Dienst weiter.

Die [Basisstufe](../../code/basic/python/README.md) verwendet denselben Verifizierer,
verlangt `mcp:read`; in dieser Stufe wird eine andere Autorisierungsrichtlinie veranschaulicht.
Das [JWT-Lab](../../code/jwt-lab/python/README.md) erklärt Signaturen, nicht
die OAuth-Ausstellung. Keine der beiden Stufen ersetzt einen echten Autorisierungsserver.

Führen Sie die [gemeinsam genutzten Python-Tests](../../../tests/python/README.md) im
Stammverzeichnis des Repositorys aus. Sie testen einen echten HTTP-Listener und einen nur für Tests verwendeten JWKS-Aussteller,
fehlerhafte Bearer-Header, ungültige Signaturen sowie Fehler bei/Aussteller,/Audience und Ablaufzeit
sowie Prüfungen auf exakte Scopes, Metadaten, UTC-Zeitstempel und Host-/Origin-Prüfungen.
Diese Offline-Tests belegen weder die Integration mit externen Ausstellern noch eine interaktive
Anmeldung/mit PKCE; dafür ist ein separat konfigurierter Autorisierungsserver erforderlich.

Quellmuster: [Autorisierung des offiziellen SDK](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Testen Sie Ihr Verständnis

Stellt dieser Server Tokens aus? Nein. Er validiert Zugriffstokens von einem konfigurierten
Autorisierungsserver.

## Fehlerbehebung

Wenn der Client keine Verbindung herstellen kann, überprüfen Sie, ob der Server auf Port 8000 läuft.
Überprüfen Sie bei einem 401- oder 403-Fehler, ob Aussteller, Audience, Ablaufzeit und
`Admin.Write` Scope mit den Einstellungen übereinstimmen. Geben Sie weder das Token noch Logs, die es enthalten,
weiter.

## Zusammenfassung

Der Server validiert vom Aussteller bereitgestellte Tokens und erzwingt den erforderlichen Scope.

## Wie geht es weiter?

Fahren Sie mit [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->