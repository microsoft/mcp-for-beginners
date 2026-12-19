# Bereitstellung von MCP-Servern

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mittel. **Geschätzter Zeitaufwand:** 60–120 Minuten, ohne Einrichtung
und Bereitstellung. **Voraussetzung:** [Tests](../08-testing/README.md) und der
in [dem Lernpfad beschriebenen Sicherheitsphase.](../README.md#your-learning-path).

**Lernpfad:** [Zurück: Tests](../08-testing/README.md) |
[Weiter: Praktische Implementierung](../../04-PracticalImplementation/README.md).

Paket
upgrades allein genügt nicht: Bereitgestellte Clients müssen moderne Erkennung verwenden und
bei jedem Aufruf Request-Metadaten und HTTP-Routing-Header senden.

## Lernziele

- Zwischen einem lokalen Unterprozess und einem Netzwerkdienst wählen.
- Einen eingecheckten aktuellen Server in einem Container paketieren.
- Die vor einer Cloud-Bereitstellung erforderlichen Autorisierungs- und Netzwerkkontrollen identifizieren.

## Lokale Unterprozesse

Ein stdio-Host startet den Server selbst. Erstellen Sie den
[ersten TypeScript-Server](../01-first-server/solution/typescript/README.md)
mit Node.js 26.14.0 LTS:
Führen Sie diese Befehle aus `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Konfigurieren Sie den Host so, dass er den Server startet `node` mit dem absoluten Pfad zu `build/index.js`.
Verwenden Sie einen Host, der `2026-07-28`unterstützt; benutzerdefinierte Clients müssen diese Revision festschreiben.
Geben Sie Startdiagnosen nicht auf stdout aus.

## Lokale HTTP-Container

Verwenden Sie den eingecheckten [Java-Rechner](../samples/java/calculator/README.md),
der modernes MCP implementiert und nicht einen sachfremden älteren Wetterserver.
Seine Dockerfile basiert auf Java 25 mit Maven 3.9.16.

Führen Sie `03-GettingStarted/samples/java/calculator`aus:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Die Adressüberschreibung ermöglicht es dem Dienst, Datenverkehr **innerhalb des Containers zu empfangen**.
Der Host-Port bleibt nur an Loopback gebunden. Ändern Sie die Host-Portbindung nicht zu
`0.0.0.0` und veröffentlichen Sie ihn nicht im Internet: Dieser lokale Rechner ist kein
authentifizierter Remotedienst.

Verbinden Sie Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Modernes Streamable HTTP verwendet eigenständige POST-Anfragen, keine `/sse`,
`initialize`, Sitzungs-IDs oder einen eigenständigen GET-Benachrichtigungsstream. Das SDK
setzt `MCP-Protocol-Version`, `Mcp-Method`und bei benannten Vorgängen
`Mcp-Name`, konsistent mit dem JSON-RPC-Body.

## Cloud-Bereitstellung

Containerdienste, Kubernetes und geeignete serverlose Plattformen können
dasselbe Protokoll hosten. Bevor Sie dieses lokale Beispiel öffentlich zugänglich machen, implementieren und überprüfen Sie:

1. HTTPS und Autorisierung gemäß den
   [aktuellen Autorisierungsanforderungen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Exakte Richtlinien für vertrauenswürdige Host- und Origin-Werte für den bereitgestellten Endpunkt.
1. Geheimnisspeicherung, Validierung der Token-Zielgruppe und Autorisierung für jeden Vorgang.
1. Anfragelimits, Abbruch, Zeitlimits, Zustandsprüfungen sowie Protokollierung über stderr oder Telemetrie.
1. Gemeinsamer dauerhafter Speicher für explizite Anwendungs-Handles, falls erforderlich, mit
   Bindung an den Aufrufer, Ablaufzeit und Autorisierung pro Vorgang.

Verwenden Sie Protokollsitzungen nicht als Identität oder Autorisierung. Konfigurieren Sie den
Client für den bereitgestellten `/mcp` Endpunkt und überprüfen Sie Discovery, jedes bereitgestellte
Tool, Zurückweisung von Routing-Headern und Fehler bei nicht unterstützten Versionen `-32022`.

**Validierungsgrenzen:** Lokale Java-Protokolltests laufen ohne Cloud-Ressourcen.
Das Erstellen des Docker-Images, die Plattformbereitstellung, der öffentliche Ingress und die Live-Cloud-
Autorisierung müssen weiterhin in Ihrer Umgebung geprüft werden.
Diese Übung umfasst keine Cloud-Bereitstellung und keine Erstellung kostenpflichtiger Ressourcen.

## Fehlerbehebung

Wenn der lokale Container nicht startet, prüfen Sie die Docker-Ausgabe und ob Port
8080 bereits belegt ist. Wenn Inspector keine Verbindung herstellen kann, überprüfen Sie, ob der Container
läuft und der Host-Port an Loopback gebunden ist.

## Verständnis überprüfen

1. Warum bindet das Containerbeispiel den Host-Port an `127.0.0.1`?
2. Ist eine MCP-Protokollsitzung ein Authentifizierungsmechanismus?

Die Loopback-Bindung beschränkt den Zugriff von anderen Hosts. Protokollsitzungen sind kein
Authentifizierungsmechanismus; wenden Sie stattdessen auf jeden Vorgang Autorisierung an.

## Zusammenfassung

Führen Sie lokale Server mit begrenzter Exposition aus und überprüfen Sie Transport- und Autorisierungs-
kontrollen, bevor Sie einen Server für den Fernzugriff bereitstellen.

## Zusätzliche Ressourcen

- [Übersicht zu Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [MCP-Transportanforderungen](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Best Practices für MCP-Sicherheit](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Wie geht es weiter?

Fahren Sie fort mit [praktischer Implementierung](../../04-PracticalImplementation/README.md).
Für einen optionalen tieferen Einblick können Sie [fortgeschrittene Serverthemen erkunden](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->