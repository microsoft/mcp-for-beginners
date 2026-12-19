# Skills, Server Cards und Events im Vergleich

> Diese Lektion bezieht sich auf [die MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards und Events sind offizielle MCP-Erweiterungen. Alle drei befinden sich
im **Beta-Status**: "Die Nutzung in der Praxis ist willkommen. Änderungen, die inkompatibel sind, werden dokumentiert.“ Jede Erweiterung
kann leicht mit etwas verwechselt werden, das sie nicht ist, und keine von ihnen ist eine Erlaubnis,
etwas zu tun. Auf dieser Seite erfährst du, was jede Erweiterung standardisiert, wie ihr Ablauf
funktioniert und was sie nicht belegt.

Stell dir ein Hotel vor. Ein Skill ist eine gedruckte Anleitung, die dir die Rezeption
aushändigt und mit dem Stempel der Rezeption versehen ist. Eine Server Card ist das Schild
vor dem Hotel. Ein Event ist ein Anruf der Rezeption auf deinem Zimmer, wenn ein Paket eintrifft. Du würdest
die Anleitung lesen, bevor du ihr folgst, das Schild mit der Person an der Rezeption abgleichen
und trotzdem selbst entscheiden, ob du wegen des Pakets hinuntergehst.

Erweiterungen sind standardmäßig deaktiviert. Ein Server kündigt eine Erweiterung in
`server/discover`an, und ein Client verwendet sie erst, nachdem er sie aktiviert und diese
Ankündigung gesehen hat. Das Python-SDK, auf das dieses Lab festgelegt ist, `mcp==2.3.0`unterstützt keine
der drei Erweiterungen integriert: Eine Suche im Quellcode findet weder `skills/list`,
`skills/get`, `events/list`, `events/poll`noch `server-card`. Deshalb ist der
einzige ausführbare Teil dieser Seite das optionale Server-Card-Beispiel, das das Lab
manuell implementiert.

## Auf einen Blick

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Erweiterung** | `io.modelcontextprotocol/skills` | MCP Server Card, Medientyp `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Status** | Beta, Ziel noch nicht angegeben | Beta, Ziel noch nicht angegeben | Beta, Ziel noch nicht angegeben |
| **Beta-Kennzeichnung in der Erweiterungsübersicht seit** | 2026-10-29 (die Spezifikation ebenfalls auf `specification/beta/` dieses Datum gesetzt wurde) | 2026-10-29 | 2026-11-20 (die Spezifikation am 2026-11-19 in den Beta-Status aufgenommen wurde) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), abgeschlossen. Eingereicht am 2026-04-23, zusammengeführt am 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), abgeschlossen. Eingereicht am 2026-01-21, zusammengeführt am 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), abgeschlossen. Eingereicht am 2026-10-05, zusammengeführt am 2026-11-19. |
| **Was standardisiert wird** | Bereitstellung von Agent Skills über MCP: `skills/list`, `skills/get`, optional `resources/directory/read`und ein Skill-Eintrag mit Frontmatter sowie einem Manifest mit Datei-Prüfsummen. Dateien werden gelesen mit `resources/read`. | Ein JSON-Dokument, das Identität und Verbindungsdetails eines Servers vor dem Verbindungsaufbau beschreibt; auffindbar über einen AI Catalog unter `/.well-known/ai-catalog.json` | Abonnieren vorgelagerter Events mit Argumenten: `events/list`, dann Abruf per Polling (`events/poll`), Push (`events/stream`)oder Webhook (`events/subscribe`) Zustellung mit einem fortsetzbaren Cursor |
| **Wer stellt es bereit** | Ein verbundener MCP-Server über deine MCP-Verbindung | Der Serverbetreiber unter einem HTTP-Ursprung. Ein Katalog kann auf Cards anderer Domains verweisen. | Ein verbundener MCP-Server, der ein vorgelagertes System wie E-Mail oder Vorfälle anbindet |
| **Wann du es liest** | Nachdem `server/discover` die Erweiterung ankündigt, wenn der Host seine Skill-Liste erstellt oder das Modell bzw. der Nutzer einen Skill auswählt | Vor der Verbindung zu einem entfernten HTTP-Server, zum Beispiel beim Konfigurieren der Verbindung | Nachdem `server/discover` die Erweiterung ankündigt, wenn du ein Abonnement abschließt und jedes Mal, wenn ein Event eintrifft |
| **Was dadurch nicht belegt wird** | Dass der Skill sicher ist oder von der Person stammt, die du annimmst. Prüfsummen belegen, dass die Datei mit dem Eintrag übereinstimmt, nicht aber, dass eines von beiden vertrauenswürdig ist. Ein Skill-Name belegt weder Urheberschaft noch Empfehlung. | Irgendetwas Verbindliches. Clients DÜRFEN Card-Inhalte NICHT als maßgeblich für Sicherheits- oder Zugriffskontrollentscheidungen behandeln. Die Unterstützung der Erweiterung kann je nach Nutzer variieren. Eine Card führt keine Tools auf. | Dass die Nutzdaten wahr oder sicher sind. Nutzdaten sind nicht vertrauenswürdig, ebenso wie Tool-Ergebnisse. Der Empfang eines Events berechtigt den Agenten niemals zum Handeln. |
| **Nicht dasselbe wie** | Anbieterspezifische Skills, etwa [Skills in Microsoft Foundry agents (Vorschau)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), die du innerhalb dieses Produkts erstellst und versionierst. Skills im lokalen Dateisystem, die Hosts NICHT so nachahmen lassen DÜRFEN, als würden sie von einem MCP-Server bereitgestellt. Ein Tool, das auf dem Server ausgeführt wird, statt das Modell anzuleiten. | Ein Registry-Eintrag `server.json`, den ein Herausgeber unter einem authentifizierten Namespace bei der MCP Registry einreicht. `server/discover`, die live und verbindungsbezogen ist. Ein benutzerspezifischer Katalog von Tools, die du aufrufen darfst. | `notifications/tools/list_changed` und der Rest der `list_changed` Familie, die lediglich angibt, dass sich eine Liste geändert hat, und weder Argumente noch Nutzdaten oder einen Cursor enthält. `notifications/resources/updated`. Tasks, die einen Vorgang verfolgen, den der Client selbst gestartet hat. |
| **Unterstützung in `mcp==2.3.0`** | Keine | Keine. Dieses Lab ruft Cards mit eigenem Code ab und validiert sie. | Keine |
| **In diesem Lab** | Hier verglichen, nicht ausgeführt | Das [Beta-Beispiel](README.md#elective-check-a-server-card-against-serverdiscover) | Hier verglichen, nicht ausgeführt |

Einen direkten Vergleich des Registry-Eintrags, der Server Card, `server/discover`und `tools/list`
nebeneinander findest du unter
[Vier Möglichkeiten, etwas über einen Server zu erfahren](README.md#four-ways-to-learn-about-a-server).

## Ursprungsgebundene Skills-Erkennung

Die Identität eines Skills ist das Paar aus der Bezeichnung, die der Host dem Server zuweist, der ihn bereitgestellt hat,
und der URI des Skills. Zwei Server können beide
`skill://refunds/SKILL.md`bereitstellen; es handelt sich dann um zwei voneinander unabhängige Skills.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. Der Server deklariert `resources` und `io.modelcontextprotocol/skills` in
   `server/discover`. Clients rufen `skills/list` und `skills/get` erst auf, nachdem
   sie diese Deklaration gesehen haben.
2. `skills/list` liefert für jeden Skill dessen Frontmatter und ein vollständiges Manifest
   seiner Dateien mit SHA-256-Prüfsummen und Größen. Wenn dem Host nur eine URI vorliegt,
   `skills/get` liefert es diesen einen Eintrag. Eine unbekannte URI ergibt `-32602`.
3. Wenn der Host eine aufgeführte Datei liest, MUSS er Größe und Prüfsumme überprüfen und
   DARF Inhalte, die nicht übereinstimmen, NICHT verwenden. Außerdem MUSS er das
   `SKILL.md` Frontmatter mit dem Eintrag abgleichen.
4. Hosts MÜSSEN Skill-Inhalte an der Stelle, an der sie in den Modellkontext
   gelangen, mit ihrem Ursprungsserver kennzeichnen und Server anhand einer vom Host vergebenen Bezeichnung identifizieren,
   nicht anhand von `serverInfo.name`.
5. Wenn ein Host eine Genehmigung speichert, MUSS er sie an alle `uri` und
   `digest` im Eintrag binden. Eine abweichende Zusammenstellung bedeutet, dass die Genehmigung widerrufen ist, und
   der Host MUSS vor dem Laden oder Ausführen erneut nachfragen.

Erkennung ist keine Genehmigung. Hosts MÜSSEN Skill-Inhalte als nicht vertrauenswürdige Eingaben behandeln
und DÜRFEN sie NICHT als höherrangig als anderen Kontext einstufen. Die Codeausführung auf Host-Seite
und das Feld `allowed-tools` erfordern eine ausdrückliche Genehmigung für jeden Skill. Die
Spezifikation erlaubt es Hosts, bereits das Laden von einer Genehmigung abhängig zu machen; im Lab wird dies
praktiziert, und bei jeder Änderung des Manifests wird erneut nachgefragt.

Das [Skills-Beispiel](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
prüft jeden nummerierten Schritt anhand aufgezeichneter Snapshots in
`SkillsElectiveTests` in
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
In diesem Lab gibt es keinen Live- `skills/list` Server.

## Öffentlicher Abruf von Server Cards

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. Clients, die eine Suche auf Domain-Ebene durchführen, SOLLTEN Folgendes versuchen:
   `/.well-known/ai-catalog.json`.
2. Ein Server-Card-Eintrag enthält ein `identifier`, ein `type` von
   `application/mcp-server-card+json`und genau eines von `url` oder `data`.
3. Ein Client SOLLTE Folgendes senden: `Accept: application/mcp-server-card+json` wenn er
   die Card abruft. Ein Server KANN seine Card unter
   `<streamable-http-url>/server-card`.
4. hosten. In der Produktion MÜSSEN gehostete Cards HTTPS verwenden. HTTP ist nur für die lokale Entwicklung vorgesehen;
   deshalb läuft das Beispiel weiterhin über `127.0.0.1`.
5. Clients SOLLTEN die Angaben einer Card anhand der Live-Verbindung überprüfen und
   bei Abweichungen die Laufzeitwerte bevorzugen. Clients DÜRFEN Card-Inhalte NICHT
   als maßgeblich für Sicherheits- oder Zugriffskontrollentscheidungen behandeln.

Erkennung ist keine Genehmigung. Eine Card ist eine öffentliche Beschreibung im Voraus. Sie
führt keine Tools auf, gilt nicht pro Nutzer, und die Unterstützung der Erweiterung wird
in `server/discover`.

## Zustellung vorgelagerter Events

Diese Abfolge zeigt die Zustellung per Polling. Push und Webhook liefern dieselbe
Ereignisstruktur.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. Ein Client DARF KEINE `events/*` Anfragen an einen Server senden, der die Erweiterung nicht
   angekündigt hat.
2. `events/list` beschreibt jeden Ereignistyp. Der Client abonniert ihn mit einem Namen
   und Argumenten, und ein `null` Cursor bedeutet „ab jetzt beginnen“.
3. Jedes Ereignis ist `{eventId, name, timestamp, data, cursor}`. Der Client
   speichert den Cursor und setzt den Abruf von dort aus fort.
4. `truncated: true` bedeutet, dass Ereignisse übersprungen worden sein können. Clients SOLLTEN
   dies als Lücke behandeln und den aktuellen Cursor speichern.
5. Nutzdaten MÜSSEN mit derselben Vorsicht behandelt werden wie Tool-Ergebnisse, und
   Clients SOLLTEN sie bereinigen oder in einer Sandbox ausführen, bevor sie ein Modell erreichen.

Erkennung ist keine Genehmigung. Der Empfang eines Events berechtigt den Agenten nicht zum
Handeln. Nachfolgende Tool-Aufrufe unterliegen der normalen MCP-Autorisierung und bei einem
Host wie dem dieses Labs zusätzlich derselben Genehmigungsprüfung für Tools.

> [!NOTE]
> Diese drei Abläufe befinden sich im Beta-Status und sind optional. Du brauchst sie nicht, um das
> Lab abzuschließen. Sieh in der [Erweiterungsübersicht](https://modelcontextprotocol.io/extensions/overview)
> nach, welchen Status die Erweiterungen aktuell haben, bevor du darauf aufbaust.

## Quellen und Herkunft

Statusangaben und Datumsangaben:

- [Erweiterungsübersicht](https://modelcontextprotocol.io/extensions/overview),
  Quelle für die jeweilige Statusbezeichnung und die Beta-Beschreibung. Der Versionsverlauf unter
  `modelcontextprotocol/modelcontextprotocol` datiert die Kennzeichnungen:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills und Server
  Cards) sowie `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  „Die Skills-Spezifikation in den Spezifikations-/Beta-Status/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  „Events-Erweiterungsspezifikation zum Beta-Status hinzufügen“, 2026-11-19.
- Die Daten der SEP-Pull-Requests stammen von GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  und [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Abläufe und Regeln:

- Skills:
  [Übersicht](https://modelcontextprotocol.io/extensions/skills/overview) und
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (Aushandlung der Funktionen L35-67, Skill-URIs L196-205, Integrität L476-512,
  Sicherheitsaspekte L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) und
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (Well-known-URI L20-31, Katalogeinträge L33-43, Client-Ablauf L102-126,
  Konsistenz L146-179, gehosteter Speicherort L181-200, Transportsicherheit
  L287-290).
- Events:
  [Übersicht](https://modelcontextprotocol.io/extensions/events/overview) und
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (Einführung L11-17, Ausweichlösung L78, Polling-Cursor L281, Lücken L689,
  nicht vertrauenswürdige Nutzdaten L823-831, Autorisierung L837-843).
- Anbieterspezifische Skills:
  [Skills mit Microsoft Foundry agents verwenden (Vorschau)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Ob diese Funktion MCP-Server-bereitgestellte Skills verwenden kann, ist NICHT VERIFIZIERT.
- SDK-Unterstützung: Eine Suche im installierten `mcp==2.3.0` Paket nach den Methodennamen
  und Erweiterungskennungen oben ergab keine Treffer.

Zurück zum [Lab](README.md) oder zu [Community-Beiträgen](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->