# OAuth-geschützte MCP-Begrüßung

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Verwende Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
und MCP Java SDK 2.2.0. Die Spring-Boot-Version findest du in [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Stufe 3 · Mittelstufe · Geschätzte Dauer: 60–120 Minuten**, ohne Setup,
Downloads und Cloud-Bereitstellung. Schließe zuerst [Modul 02: Sicherheit](../../02-Security/README.md)
und [einfache Authentifizierung](../../03-GettingStarted/11-simple-auth/README.md).

OAuth ermöglicht einem Client, ein Zugriffstoken für eine geschützte Ressource abzurufen. Hier ist die
Ressource der MCP-Endpunkt, und die Zielgruppe des Tokens identifiziert diesen
Endpunkt. Dieses Beispiel verwendet den Client-Credentials-Grant für ein Programm, das
im eigenen Namen handelt; es demonstriert keine Benutzeranmeldung.
Das Zugriffstoken ist ein JSON Web Token (JWT): eine signierte Sammlung von Claims, darunter
Aussteller, vorgesehene Zielgruppe und Berechtigungen. Ein Scope bezeichnet eine vom Client
angeforderte Berechtigung.

Der **Aussteller** ist der Autorisierungsserver, der das Token ausstellt. Ein
**Bearer-Token** wird von einem Client vorgelegt, um auf die vorgesehene Ressource zuzugreifen,
also halte es geheim. Metadaten geschützter Ressourcen teilen dem Client mit, welche
Ressource geschützt ist und wo sich ihr Autorisierungsserver befindet.

> [!WARNING]
> Dies ist ein lokales Lernbeispiel für die Maschinenkommunikation, kein produktiver Identitätsanbieter.
> Clients und Tokens werden im Arbeitsspeicher gespeichert, und die Signaturschlüssel ändern sich
> beim Start. Stelle niemals ein gemeinsam genutztes oder im Quellcode verwaltetes Clientgeheimnis bereit.

## Das lernst du

- Ein Zugriffstoken mit dem OAuth-Client-Credentials-Grant ausstellen.
- Metadaten geschützter Ressourcen gemäß RFC 9728 ermitteln.
- Ein Token für die MCP-Ressource mithilfe des RFC-8707- `resource` Parameters anfordern.
- Aussteller, Zielgruppe und `mcp.access` Scope des JWT bei MCP-Anfragen validieren.
- Mit dem offiziellen SDK und Bearer-Authentifizierung ein echtes MCP-Tool aufrufen.

Das `hello` MCP-Tool ist verfügbar unter `/mcp`. Es gibt keinen Sitzungs- oder Start-
Handshake. Das SDK stellt Metadaten und HTTP-Header für jede Anfrage bereit.

## Einrichtung

Öffne PowerShell in `05-AdvancedTopics\mcp-oauth2-demo`. Lege
`OAUTH_CLIENT_SECRET` auf einen eindeutigen lokalen Wert fest und nimm ihn nicht in den Quellcode
oder den Shell-Verlauf auf. Gib den Wert an der Eingabeaufforderung ein:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` listet die Einstellungen auf;
Spring Boot lädt `.env` Dateien nicht automatisch.

```powershell
mvn clean verify
```

Die Tests verwenden ein temporäres lokales Geheimnis, starten einen zufälligen lokalen Port, rufen
ein Token ab und verwenden das offizielle SDK, um das Begrüßungstool zu ermitteln und aufzurufen.
Es werden keine Azure-Anmeldedaten oder externen Autorisierungsanbieter verwendet.
Der Build sollte mit `BUILD SUCCESS`enden. Wenn Maven oder Java nicht gefunden wird,
installiere die oben aufgeführten Versionen und öffne das Terminal erneut. Schlägt der Build fehl,
lies den ersten Maven-Fehler, bevor du mit dem Serverbefehl fortfährst.

## Lokal ausführen

Führe in diesem Verzeichnis den Befehl aus, während `OAUTH_CLIENT_SECRET` gesetzt ist:

```powershell
mvn spring-boot:run
```

Der Dienst wird an `127.0.0.1:8081`gebunden. Der MCP-Transport lässt nur Loopback-
Host- und Origin-Header zu. Fehlt ein Bearer-Token, wird 401 mit einer
`WWW-Authenticate` Challenge zurückgegeben, die auf die Metadaten der geschützten Ressource verweist:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

Lege in einem weiteren PowerShell-Terminal denselben lokalen Wert fest `OAUTH_CLIENT_SECRET`,
und fordere dann ein Token an, ohne es in eine Datei zu schreiben:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Der Autorisierungsserver lehnt fehlende oder abweichende Ressourcenindikatoren ab.
Der Ressourcenserver akzeptiert nur JWTs, die mit dem Schlüssel dieser Demo signiert wurden und den
konfigurierten Aussteller, die MCP-Ressource als Zielgruppe und den erforderlichen Scope enthalten.

`OAuthMcpProtocolTest.java` zeigt, wie das Token an jede Anfrage des offiziellen
SDKs angehängt wird:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Rufe `client.discover()`, `client.tools().list()`und dann
`client.tool("hello").arguments(Map.of()).call()`auf. Die Begrüßung lautet
`Hello from MCP OAuth2 Demo!`; das Tool-Ergebnis enthält `resultType: "complete"`.
Ressourcen und Prompts sind leer.

Prüfe mit demselben im Arbeitsspeicher gespeicherten `$token`die Begrüßung über Inspector:
Für diesen optionalen Schritt ist Node.js **26.14.0** und Netzwerkzugriff erforderlich, um
das angegebene Inspector-Paket abzurufen.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Gib die Protokollära explizit an und halte das Token aus Dateien und der Versionsverwaltung
heraus. `--stored-auth-only` verhindert eine unerwartete interaktive Anmeldung; dieser
Befehl übergibt sein Bearer-Token direkt, statt Browser-OAuth zu verwenden.
Erwarte `Hello from MCP OAuth2 Demo!` in einem abgeschlossenen Tool-Ergebnis. Wenn du einen
401-Fehler erhältst, überprüfe, ob der Server läuft, beide Terminals dasselbe Geheimnis verwenden
und das Token angefordert wurde für `http://127.0.0.1:8081/mcp`. Beende den Server
mit Strg+C, wenn du fertig bist.

## Überprüfe dein Verständnis

Warum reicht ein Zugriffstoken für eine andere API hier nicht aus? Der Server
prüft die Zielgruppe des Tokens anhand seiner eigenen MCP-Ressource. Das lokale Beispiel
validiert diese Abgrenzung, richtet aber keinen produktiven Identitätsdienst ein.

## Container

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Der Container verwendet Java 25. Der veröffentlichte Host-Port bleibt nur über Loopback erreichbar.
Die Ausführung im Container ist unabhängig von den Maven-Tests. Starte sie in dem Terminal,
in dem `OAUTH_CLIENT_SECRET` noch gesetzt ist, und beende sie mit Strg+C.

Lösche nach der lokalen oder optionalen Container-Übung die Variablen und die
Umgebungsvariable in jedem PowerShell-Terminal:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Produktion und interaktive Anmeldung

Verwende für interaktive Clients einen externen OAuth-2.1-Autorisierungsserver mit
Authorization Code plus PKCE, Ausstellerprüfungen, persistenten Schlüsseln, kurzlebigen
ressourcengebundenen Tokens und verwalteten Anmeldedaten. Der Client-Credentials-Grant dieses Beispiels
implementiert keine Browseranmeldung, PKCE, CIMD oder DCR.
Die dynamische Clientregistrierung (DCR) registriert einen Client bei einem
Autorisierungsserver. Diese Demo leitet keine Tokens eines Modellanbieters an den MCP-Server weiter.
PKCE bindet einen Autorisierungscode an den Client, der ihn angefordert hat; seine S256-
Methode leitet eine Challenge mithilfe der Hashfunktion SHA-256 ab. CIMD
(Client-ID-Metadatendokumente) beschreiben einen Client anhand veröffentlichter Metadaten.
Die [Entra-Lektion](../mcp-security-entra/README.md) erläutert den interaktiven
Ablauf ausführlicher.

Wenn du die lokale Adresse änderst, konfiguriere `DEMO_OAUTH_ISSUER` und
`DEMO_OAUTH_RESOURCE` entsprechend der Token-Anforderung und den Metadaten, und
überprüfe die HTTP-Zulassungslisten. Stelle diesen Autorisierungsserver im selben Prozess nicht
als produktiven Dienst bereit. Live-Abläufe mit Entra ID und externen Anbietern sowie die Bereitstellung auf Azure
und in Containern erfordern weiterhin eine separate Validierung mit entsprechenden Anmeldedaten.

Siehe die [aktuellen Autorisierungsanforderungen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Wie geht es weiter?

**Zurück:** [einfache Authentifizierung](../../03-GettingStarted/11-simple-auth/README.md) ·
**Weiter:** [Microsoft Entra ID und MCP-Autorisierung](../mcp-security-entra/README.md).
Der [Entwurf für die Azure-Bereitstellung](./apimoauth.md) ist eine optionale vertiefende Wiederholung.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->