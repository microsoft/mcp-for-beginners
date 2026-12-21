# Das MCP-App-Beispiel ausführen

Diese Lektion richtet sich nach der [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Starte einen lokalen MCP-Server, der interaktive App-Oberflächen für einen kompatiblen
Host bereitstellt.

## Was du lernen wirst

Starte den Server, verbinde einen Host und untersuche ein Tool-Ergebnis und seine Oberfläche.

## Voraussetzungen

Schließe die [MCP Apps-Lektion](../../README.md)ab, verwende Node.js 26.14.0 LTS und
beginne mit einem vollständigen Repository-Klon. Du benötigst VS Code mit Copilot oder den
enthaltenen Basic Host und einen Browser.

## Installation

1. Wechsle in den *my-app* Ordner
1. Führe `npm ci` aus, um die festgelegten Frontend- und Backend-Abhängigkeiten zu installieren.

Baue die Backend-Deklarationen und die Frontend-Oberfläche, bevor du den Server startest:

```sh
npm run build
```

Beim Build wird das Backend einer Typprüfung unterzogen und das UI-Bundle nach `dist/mcp-app.html`.
geschrieben. Generierte Ausgabedateien werden nicht eingecheckt. Führe `npm test` erneut aus, um den Server neu zu bauen und ohne einen Host mit UI-Unterstützung zu testen.
Server ohne UI-Unterstützung.

## Backend ausführen

`npm start` startet zwei Prozesse: Vite baut die App-Oberfläche bei Änderungen neu (`mcp-app.html`)
und `tsx` startet den Server (`main.ts`). Das Skript funktioniert auch unter
Windows.

Diese App besteht aus zwei Teilen: einem Backend und einem Host.

Starte das Backend mit folgendem Aufruf:

```sh
npm start
```

Dadurch wird das Backend gestartet unter `http://127.0.0.1:3001/mcp`. Es stellt `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`bereit, und die Anwendung
mit dem Namen `ping` (nicht die entfernte Protokoll-Ping-Methode). Alle außer `ping`
verweisen auf eine UI-Ressource (`ui://...`) die ein Host rendert.

Das Beispiel ist nur an Loopback gebunden und erlaubt Browser-Origin-Anfragen von `http://127.0.0.1:8080`
und `http://localhost:8080`. Mache einen weitergeleiteten Port nicht öffentlich. Eine Remote-
Bereitstellung erfordert explizite vertrauenswürdige Host/Origin-Einstellungen, HTTPS und
Authentifizierung; die Bereitstellung ist nicht Teil dieser lokalen Übung.

## Option 1: App in Visual Studio Code testen

Wähle bei laufendem Backend **Copilot** als VS-Code-Sitzungsziel aus.
Führe **MCP: Add Server**, aus, wähle **HTTP**, und gib
`http://127.0.0.1:3001/mcp`ein. Benenne den Server und wähle **Global** >
**Copilot Global**, aus. Prüfe anschließend etwaige Vertrauensabfragen.

Bitte Copilot, das `get-faq` Tool des Servers zu verwenden und das Tool-Ergebnis zu untersuchen.
Ein MCP-Apps-fähiger Host kann die zugehörige Oberfläche rendern, wie in diesem
früheren VS-Code-Beispiel:

![FAQ-Oberfläche mit einer Garantieantwort und einem Abfragefeld.](../../../../../../translated_images/de/vscode-ui.f2771dcfce25ca0f.webp)

## Option 2: App mit einem Host testen

Diese Lektion enthält eine Kopie des Basic Host aus
<https://github.com/modelcontextprotocol/ext-apps> im
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Er lässt sich eigenständig installieren und bauen, sodass du das Upstream-
Repository nicht klonen musst. Dieses Repository enthält weitere Hosts, falls du andere ausprobieren möchtest.

Lass das Backend aus dem vorherigen Schritt weiterlaufen und öffne dann ein separates Terminal:

1. Wechsle zu *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Installiere die Abhängigkeiten:

    ```sh
    npm ci
    ```

1. Baue und starte den Host:

    ```sh
    npm start
    ```

    Dadurch wird der Host bereitgestellt unter `http://localhost:8080` (und seine Sandbox auf Port
    8081). Öffne ihn in deinem Browser; er verbindet sich mit dem Backend unter
    `http://127.0.0.1:3001/mcp`. Der Host zeigt eine Server- und Tool-Auswahl:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/de/mcp-app.50dd20a779bea32f.webp)

Der enthaltene Host fixiert `2026-07-28` und versucht es nicht erneut mit einem älteren SSE-
Transport. Verwende Node.js 26.14.0 LTS und einen MCP-Apps-Host, der diese
Protokollrevision unterstützt.

## Die App ausprobieren

Probiere die App folgendermaßen aus:

- Wähle die **Tool aufrufen** Schaltfläche aus, während `get-time` ausgewählt ist. Der zurückgegebene
  Zeitstempel variiert:

    ![Tool-Ergebnis mit einem Zeitstempel und einem Ladeindikator für die Oberfläche.](../../../../../../translated_images/de/tool-result.cfec4814ce8e0146.webp)

Überprüfe das Tool-Ergebnis und die gerenderte Oberfläche, bevor du fortfährst.

## Fehlerbehebung

Wenn der Host keine Verbindung herstellen kann, überprüfe, ob das Backend noch unter
`http://127.0.0.1:3001/mcp`läuft. Wenn die Oberfläche nicht angezeigt wird, vergewissere dich, dass
dein Host MCP Apps unterstützt, und untersuche das Tool-Ergebnis.

## Überprüfe dein Verständnis

Bietet das lokale App-Beispiel Produktionsauthentifizierung? Nein. Es bindet an
Loopback und benötigt zusätzliche Kontrollen vor einer Remote-Bereitstellung.

## Zusammenfassung

Ein MCP-Apps-Host kann die einem Tool zugeordnete UI-Ressource rendern.

## Wie geht es weiter?

Sieh dir den [Basic Host](../../ext-apps/examples/basic-host/README.md) an, um zu erfahren,
wie er App-Oberflächen rendert.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->