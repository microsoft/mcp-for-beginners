# Das MCP-App-Beispiel ausführen

Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Führe einen lokalen MCP-Server aus, der interaktive App-Oberflächen für einen
kompatiblen Host bereitstellt.

## Das lernst du

Starte den Server, verbinde einen Host und untersuche ein Tool-Ergebnis und seine Oberfläche.

## Voraussetzungen

Schließe die [Lektion zu MCP Apps](../../README.md) ab, verwende Node.js 26.14.0 LTS und
beginne mit einem vollständigen Repository-Klon. Du benötigst VS Code mit Copilot oder den
enthaltenen Basic Host sowie einen Browser.

## Installation

1. Wechsle zum Ordner *my-app*
1. Führe `npm ci` aus, um die fixierten Frontend- und Backend-Abhängigkeiten zu installieren.

Erstelle die Backend-Deklarationen und die Frontend-Benutzeroberfläche, bevor du den Server startest:

```sh
npm run build
```

Beim Build wird das Backend typgeprüft und das UI-Bundle nach `dist/mcp-app.html` geschrieben.
Generierte Ausgaben werden nicht committet. Führe `npm test` aus, um den
Server ohne einen UI-fähigen Host neu zu erstellen und zu testen.

## Backend ausführen

`npm start` führt zwei Prozesse aus: Vite erstellt die App-Benutzeroberfläche (`mcp-app.html`)
bei Änderungen neu, und `tsx` führt den Server aus (`main.ts`). Das Skript funktioniert auch unter
Windows.

Diese App besteht aus zwei Teilen: einem Backend-Teil und einem Host-Teil.

Starte das Backend mit folgendem Aufruf:

```sh
npm start
```

Dadurch wird das Backend auf `http://127.0.0.1:3001/mcp` gestartet. Es stellt `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click` und das Anwendungs-
Tool namens `ping` bereit (nicht die entfernte Protokoll-Ping-Methode). Alle außer `ping`
verweisen auf eine UI-Ressource (`ui://...`), die ein Host rendert.

Das Beispiel ist nur an Loopback gebunden und erlaubt Browser-Ursprünge `http://127.0.0.1:8080`
und `http://localhost:8080`. Mache keinen weitergeleiteten Port öffentlich. Eine Remote-
Bereitstellung benötigt explizite vertrauenswürdige Host-/Origin-Einstellungen, HTTPS und
Authentifizierung; die Bereitstellung ist nicht Teil dieser lokalen Übung.

## Option 1: Die App in Visual Studio Code testen

Wähle bei laufendem Backend **Copilot** als VS-Code-Sitzungsziel aus.
Führe **MCP: Add Server** aus, wähle **HTTP** und gib
`http://127.0.0.1:3001/mcp` ein. Vergib einen Namen für den Server, wähle **Global** >
**Copilot Global** und bestätige alle Vertrauensabfragen.

Bitte Copilot, das Tool `get-faq` des Servers zu verwenden, und untersuche das Tool-Ergebnis.
Ein Host mit MCP-Apps-Unterstützung kann die zugehörige Oberfläche rendern, wie in diesem
früheren VS-Code-Beispiel:

![FAQ-Oberfläche mit einer Garantieantwort und einem Abfragefeld.](../../../../../../translated_images/de/vscode-ui.f2771dcfce25ca0f.webp)

## Option 2: Die App mit einem Host testen

Diese Lektion enthält eine Kopie des Basic Host aus
<https://github.com/modelcontextprotocol/ext-apps> in
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Er lässt sich eigenständig installieren und erstellen, du musst also das Upstream-
Repository nicht klonen. Dieses Repository enthält weitere Hosts, falls du andere ausprobieren möchtest.

Lasse das Backend aus dem vorherigen Schritt weiterlaufen und öffne dann ein separates Terminal:

1. Wechsle zu *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Installiere die Abhängigkeiten:

    ```sh
    npm ci
    ```

1. Erstelle und starte den Host:

    ```sh
    npm start
    ```

    Dadurch wird der Host unter `http://localhost:8080` bereitgestellt (und seine Sandbox auf Port
    8081). Öffne ihn in deinem Browser; er verbindet sich mit dem Backend unter
    `http://127.0.0.1:3001/mcp`. Der Host zeigt eine Server- und Tool-Auswahl an:

    ![Basic Host mit ausgewähltem get-time und einer Schaltfläche „Call Tool“.](../../../../../../translated_images/de/mcp-app.50dd20a779bea32f.webp)

Der enthaltene Host fixiert `2026-07-28` und versucht es nicht erneut mit einem älteren SSE-
Transport. Verwende Node.js 26.14.0 LTS und einen MCP-Apps-Host, der diese
Protokollversion unterstützt.

## Die App ausprobieren

Probiere die App folgendermaßen aus:

- Wähle die Schaltfläche **Call Tool**, wenn `get-time` ausgewählt ist. Der zurückgegebene
  Zeitstempel variiert:

    ![Tool-Ergebnis mit einem Zeitstempel und einer Ladeanzeige für die Oberfläche.](../../../../../../translated_images/de/tool-result.cfec4814ce8e0146.webp)

Überprüfe das Tool-Ergebnis und die gerenderte Oberfläche, bevor du fortfährst.

## Fehlerbehebung

Wenn der Host keine Verbindung herstellen kann, überprüfe, ob das Backend noch unter
`http://127.0.0.1:3001/mcp` läuft. Wenn die Oberfläche nicht angezeigt wird, bestätige,
dass dein Host MCP Apps unterstützt, und untersuche das Tool-Ergebnis.

## Überprüfe dein Verständnis

Bietet das lokale App-Beispiel eine Authentifizierung für den Produktionseinsatz? Nein. Es ist an
Loopback gebunden und benötigt zusätzliche Schutzmaßnahmen vor einer Remote-Bereitstellung.

## Zusammenfassung

Ein MCP-Apps-Host kann die UI-Ressource rendern, die einem Tool zugeordnet ist.

## Wie es weitergeht

Sieh dir den [Basic Host](../../ext-apps/examples/basic-host/README.md) an, um zu erfahren,
wie er App-Oberflächen rendert.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->