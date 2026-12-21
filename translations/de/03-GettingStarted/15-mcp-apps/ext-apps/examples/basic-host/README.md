# Beispiel: Basis-Host

Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ein lokaler Referenz-Host, der eine Verbindung zu aktuellen MCP-Servern herstellt und
Tool-Oberflächen in einer iframe-Sandbox mit separater Origin darstellt. Er ist keine produktionsreife
Sicherheitsgrenze für beliebige nicht vertrauenswürdige Anwendungen.

Dieser Basis-Host kann auch verwendet werden, um MCP-Apps während der lokalen Entwicklung zu testen.

## Was Sie lernen werden

Verbinden Sie den Host mit einem lokalen App-Server und untersuchen Sie, wie er eine Tool-Benutzeroberfläche darstellt.

## Voraussetzungen

Verwenden Sie Node.js 26.14.0 LTS und einen Browser. Beginnen Sie mit einem vollständigen Klon des Repositorys und
prüfen Sie die [MCP-Apps-Lektion](../../../README.md).

## Wichtige Dateien

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - React-Host
  für die Toolauswahl, Parameter und iFrame-Verwaltung.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Äußerer
  iFrame-Proxy mit Validierung und bidirektionaler Nachrichtenweiterleitung.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Serververbindung,
  Tool-Aufrufe und AppBridge-Einrichtung.

## Erste Schritte

Führen Sie `npm test` für den Theme-Regressionstest mit Vitest 4 und
`npm run build` aus, um beide Hostseiten einer Typprüfung zu unterziehen und zu bündeln.
Erstellen und starten Sie zunächst den [App-Server](../../../code/typescript/README.md).
Starten Sie dann von diesem Verzeichnis aus den Host:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Standardmäßig verbindet sich der Host mit `http://127.0.0.1:3001/mcp` unter Verwendung von gepinnter
`2026-07-28` Discovery, ohne SSE oder Legacy-Fallback. Beide Host-Ports
8080 und 8081 müssen frei sein. Die Server binden ausschließlich an `127.0.0.1` und weisen
nicht aufgeführte Hosts und Origins zurück. Konfigurieren Sie andere MCP-Endpunkte mit einem JSON
Array in `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

Wählen Sie im Browser den Server und `get-time` Tool aus und wählen Sie dann **Aufrufen
Tool**. Überprüfen Sie den zurückgegebenen Zeitstempel und die gerenderte Benutzeroberfläche; der Zeitstempel
variiert.

## Architektur

Dieses Beispiel verwendet ein Sandbox-Muster mit zwei iFrames, um die Benutzeroberfläche zu isolieren:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Warum zwei Iframes?**

- Das äußere iframe läuft unter einem separaten Ursprung (port 8081), wodurch direkter
  Zugriff auf den Host.
- Das innere iframe erhält HTML über `srcdoc` und wird durch sandbox-
  Attribute eingeschränkt.
- Die Nachrichten laufen durch das äußere iframe, das sie validiert und weiterleitet.

Origin-Trennung und Sandbox-Beschränkungen verringern den Zugriff auf das Host-DOM.
Überprüfen Sie die Nachrichtenvalidierung, CSP, zulässige Ressourcendomänen und Autorisierung,
und die Bereitstellungskonfiguration, bevor Sie externen App-Inhalten vertrauen.

## Fehlerbehebung

Wenn der Host keine Verbindung herstellen kann, überprüfen Sie, ob der App-Server unter
`http://127.0.0.1:3001/mcp` und dass die Ports 8080 und 8081 frei sind.
Wenn die Benutzeroberfläche nicht angezeigt wird, prüfen Sie das Tool-Ergebnis und erstellen Sie die Benutzeroberfläche des App-
Servers neu.

## Überprüfe dein Verständnis

Ersetzen iframe-Einschränkungen die Überprüfung der Sicherheitskontrollen einer App? Nein.
Prüfen Sie auch die Nachrichtenvalidierung, Berechtigungen und Bereitstellungseinstellungen.

## Zusammenfassung

Der Host stellt eine Verbindung zu einem MCP-Server her und rendert dessen verknüpfte App-Ressource.

## Wie geht es weiter?

Zurück zur [MCP-Apps-Lektion](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->