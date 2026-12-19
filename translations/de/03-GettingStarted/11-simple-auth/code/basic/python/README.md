# Einen MCP-Endpunkt schützen

Diese Lektion richtet sich nach [der MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verbinde einen lokalen MCP-Client mit einem Server, der durch ein vom Aussteller bereitgestelltes Token geschützt ist.

## Was du lernst

Konfiguriere die Token-Verifizierung und unterscheide zwischen Authentifizierung und Token-Ausstellung.

## Voraussetzungen

Verwende CPython **3.13.17**, **mcp==2.3.0**, und **PyJWT==2.15.1**.
Du benötigst einen vertrauenswürdigen Aussteller, der ein Zugriffstoken für diese lokale Ressource ausstellen kann.
Begriffe zu JWT, RS256 und JWKS findest du im [JWT-Lab](../../jwt-lab/python/README.md).

## Einrichten und Ausführen

Führe in diesem Verzeichnis Folgendes aus:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Verwende unter macOS oder Linux `source .venv/bin/activate` und
`[ -e .env ] || cp .env.example .env`. Beim Kopieren bleibt eine vorhandene
`.env` Datei erhalten.
Setze `OAUTH_ISSUER` und `OAUTH_JWKS_URL` auf deinen vertrauenswürdigen Aussteller und dessen öffentlichen
JWKS-URL und setze
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Beziehe von diesem Aussteller ein RS256-Zugriffstoken mit der Zielgruppe/resource gleich
auf `MCP_RESOURCE` und dem exakten Scope `mcp:read`. Lege es in `MCP_ACCESS_TOKEN`.
Verwende außerhalb der lokalen Entwicklung HTTPS für den Aussteller und JWKS.

```powershell
python server.py
```

Führe `python client.py` in einem zweiten Terminal mit derselben Umgebung aus.
Der Client ermittelt den modernen Server und ruft `get_time`auf, das einen
UTC-Zeitstempel mit Zeitzoneninformationen zurückgibt. Committe niemals `.env` oder verwende einen Provider-API-Schlüssel als
MCP-Zugriffstoken.

## Was du lernst

Das offizielle SDK `TokenVerifier` und `AuthSettings` erzwingen Authentifizierung,
exakte Scopes und Resource-Binding. Diese Stufe verwendet das gemeinsame
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), das RS256
Signaturen anhand von JWKS, Aussteller, Zielgruppe, erforderlichen Identitäts-Claims und
Ablaufzeit prüft. Die Lösungsstufe erfordert `Admin.Write` anstelle von `mcp:read`.
Es bleiben weder ein festes Token noch eine benutzerdefinierte Middleware zum Parsen von Headern zurück.

Das SDK veröffentlicht `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Nicht authentifizierte Aufrufe erhalten 401 mit `WWW-Authenticate` und einem Metadaten-
Verweis. Gültige Token ohne den erforderlichen Scope erhalten 403.
Das Anfordern eines Tokens für die exakte Ressource entspricht RFC 8707.
Dieses Beispiel verwendet ein vorhandenes Token; es veranschaulicht keine interaktive
Anmeldung, Einwilligung oder PKCE.

Führe die [gemeinsamen Python-Tests](../../../../tests/python/README.md) im
Stammverzeichnis des Repositorys aus. Sie verwenden einen lokalen, ausschließlich zu Testzwecken eingesetzten JWKS-Aussteller mit echten RSA
Signaturen und keinem Umgehungsprüfer. Für die Integration eines externen Ausstellers sind
Zugangsdaten und ein vertrauenswürdiger Aussteller erforderlich.

Quellcode-Muster: [Autorisierung mit dem offiziellen SDK](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Überprüfe dein Verständnis

Stellt dieses Beispiel Zugriffstoken aus? Nein. Es validiert Token von einem vertrauenswürdigen
Aussteller.

## Fehlerbehebung

Wenn der Client keine Verbindung herstellen kann, überprüfe, ob der Server auf Port 8000 läuft.
Bei einem 401- oder 403-Fehler überprüfe, ob Aussteller, Zielgruppe und Ablaufzeit des Tokens sowie der `mcp:read`
Scope mit den Einstellungen übereinstimmen. Gib das Token und Protokolleinträge, die es enthalten, nicht weiter.

## Zusammenfassung

Der Server validiert ein vom Aussteller bereitgestelltes Token, bevor er die Anfrage bearbeitet.

## Wie geht es weiter?

Fahre mit der [Authentifizierungslösung fort.](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->