# TypeScript-Migrationskarte

> Diese Lektion zielt auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwende diese Karte, um einen TypeScript-MCP-Server und -Client vom v1
`@modelcontextprotocol/sdk` Paket (und älter) auf v2.4.0
modulare Pakete (2026-07-28). Jeder API-Name hier wurde anhand des
[v2.4.0-Tags](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
des SDK-Quellcodes überprüft.

> [!IMPORTANT]
> Schritt 5 wurde mit Node.js 26.14.0 und Python 3.13.14 ausgeführt (2026-12-04). Die
> anderen Snippets wurden nicht separat ausgeführt. Ihre API-Namen und das zitierte Verhalten
> stammen aus dem getaggten Quellcode und den in jedem Abschnitt verlinkten Docs.

Die beiden offiziellen Leitfäden sind:

- [Upgrade von v1.x auf v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  den Paketwechsel.
- [Unterstützung der Revision vom 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  den Protokollwechsel. Die Zeilennummern unten beziehen sich auf diese Datei, sofern nicht anders angegeben.

## Schritt 1: Das v1-Monolith-Paket verlassen

v1 lieferte alles in `@modelcontextprotocol/sdk`. v2 teilt es auf:

| Paket | Version | Was daraus importiert wird |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio befindet sich im `./stdio` Unterpfad: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio befindet sich im `./stdio` Unterpfad: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` Konstanten. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Der Node-Adapter hat eine eigene Versionsfolge. |

Führe das Codemod im Paketstammverzeichnis aus, nicht in `./src`, da es auch
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Das Codemod übernimmt die meisten Umbenennungen. Die auffälligsten:

- **Stdio-Importe wechseln in einen Unterpfad**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` wird zu
  `@modelcontextprotocol/client/stdio`.
- **Das variadische `server.tool()` wird entfernt**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Verwende `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` ist jetzt `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Lokale Fehler sind `SdkError`, und HTTP-Fehler sind
  `SdkHttpError` mit einem typisierten `.status`.

## Schritt 2: Allein durch das Upgrade wird weiterhin 2025-11-25 gesprochen

Der Paketwechsel ändert nichts an der Übertragung. Der Upgrade-Leitfaden sagt das in Schritt 7
(`SKILL.md` L38-44): Ein Server, der weiterhin
`server.connect(new StdioServerTransport())` aufruft, bedient nur Clients aus der 2025-Ära, und
„Ein auf 2026-07-28 festgelegter Client kann keine Verbindung zu ihm herstellen.“ Auf der Client-Seite
„Standardmäßig `Client.connect()` führt denselben 2025- `initialize` Handshake
wie v1.x aus, Byte für Byte.“ (L43-44).

Ein von Hand erstellter Standardclient ist also weiterhin ein Legacy-Client:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Schritt 3: Auf dem Client aktivieren

Füge `versionNegotiation` zu den Client-Optionen hinzu (L47-58;
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` ist bei `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
und `getNegotiatedProtocolVersion()` befinden sich bei `client.ts` L1397 und L1386.

| `mode` | Verhalten gegenüber einem Peer, der nur 2025 unterstützt |
| --- | --- |
| fehlt oder `'legacy'` (Standard) | Keine Prüfung. `initialize`, wie in v1. |
| `'auto'` | Prüft `server/discover`, fällt dann zurück auf `initialize`. `getProtocolEra()` gibt zurück `'legacy'`. |
| `{ pin: '2026-07-28' }` | Kein Fallback. `connect()` weist mit `SdkError(EraNegotiationFailed)` (L57-58; „kein Fallback im Pin-Modus“ bei `versionNegotiation.ts` L528-530). |

Die Pin-Zeile ist die Regel dieses Labs für „stiller Downgrade schlägt fehl“, die im SDK implementiert ist.

### Was `'auto'` als Indiz für die Ära behandelt

Die Prüfungsrichtlinie des Leitfadens (L68-89) entspricht den Regeln der Spezifikation für
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
und
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
zur Abwärtskompatibilität und ist bei der Authentifizierung strenger als Python SDK 2.3.0:

- **Authentifizierung legt niemals die Ära fest.** „Ein HTTP- `401` oder `403` das die Prüfung zurückweist, ist
  niemals ein Indiz für die Ära.“ `connect()` weist mit einem `SdkHttpError` zurück, dessen Code
  `ClientHttpAuthentication` oder `ClientHttpForbidden`lautet, und führt keinen Fallback aus
  (L75-82). Im Quellcode wird es durch die Prüfung als `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Auch ein 5xx ist kein Indiz für die Ära.** Es weist mit
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Timeouts hängen vom Transport ab.** Bei stdio bedeutet eine ausbleibende Antwort innerhalb von `timeoutMs`
  Legacy; der Client führt also einen Fallback aus. Bei HTTP weist er mit
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` befindet sich bei
  `versionNegotiation.ts` L53.
- **Die stdio-Prüfung läuft in einem Geschwisterprozess.** Bei `StdioClientTransport`führt das
  SDK die Prüfung in einem kurzlebigen zweiten Prozess aus. Der eigene Prozess deiner Sitzung
  sieht niemals `server/discover` (L91-98). Der Leitfaden begründet das damit, dass rmcp-Server beendet werden
  bei jeder Anfrage, die vor `initialize`. Eine TypeScript-Aufzeichnung der Übertragung
  eines Fallbacks zeigt die Prüfung daher nicht so, wie es der Python-Trace dieses Labs
  tut. Zeichne den Geschwisterprozess auf oder prüfe `getProtocolEra()`.

Der Leitfaden sagt außerdem, wer nicht standardmäßig `'auto'`verwenden sollte: CLIs, die bei jedem Aufruf einen Prozess starten,
und Debugging-Tools, da die Prüfung aufgezeichnete Transkripte verändert (L118-123).

## Schritt 4: Auf dem Server beide Ären bedienen

Ein Server, der auf `McpServer` basiert, ändert sich nicht. Sein Einstiegspunkt schon.

**Stdio.** Ersetze `await server.connect(new StdioServerTransport())` durch
`serveStdio(() => buildServer())` aus `@modelcontextprotocol/server/stdio`
(L197-213). Übergib `{ legacy: 'reject' }` , um Verbindungen aus der 2025-Ära abzulehnen. Die
Option ist deklariert als `legacy?: 'serve' | 'reject'` bei
`packages/server/src/server/serveStdio.ts` L98, und `serveStdio` befindet sich bei L375.

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**HTTP.** Verwende `createMcpHandler(factory)` aus `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). Standardmäßig `legacy: 'stateless'`
bedient es Anfragen aus der 2025-Ära ohne Sitzungen und `'reject'` weist sie zurück
(`createMcpHandler.ts` L168). Unter Node umschließt du es einmal mit `toNodeHandler(handler)`
aus `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Wenn du einen zustandsbehafteten v1-HTTP-Server hast, leite den 2025-Datenverkehr mit
`isLegacyRequest(request)` vor einen `{ legacy: 'reject' }` Handler
(L157-174).

Das SDK-eigene
[Beispiel für beide Ären](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
zeigt beides: `serveStdio(buildServer)` (`server.ts` L47) und
`createMcpHandler(buildServer)` (`server.ts` L50), mit einem Client, der sich
einmal mit `mode: 'legacy'` und einmal mit `mode: 'auto'` (`client.ts` L24-43).

## Schritt 5: Das gemeinsame Transkript ausführen

Die [TypeScript-Lösung der Lektion zum zustandslosen Kern](../../17-stateless-core/solution/typescript/README.md)
verwendet bereits `serveStdio(..., { legacy: 'reject' })` und
`createMcpHandler(..., { legacy: 'reject' })` mit auf 2.4.0 festgelegten Paketen
und dem Node-Adapter in Version 2.1.2. Verwende Node.js 26.14.0 und Python 3.13.17. Ausgehend von
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Erwarte `Ran 1 test` und `OK`. `npm test` führt dieses Transkript nach dem eigenen
der Lektion `test_protocol.py`aus; Beispiel-CI-Läufe `npm test`. Der Test
spielt das gemeinsame
[Übertragungstranskript](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)erneut ab, also dasselbe
Transkript, das alle anderen Sprachen erneut abspielen.

### Bekanntes Problem: stdio-Prüfungen in SDK 2.4.0 prüfen die Version nur beim Öffnen

Die Spezifikation besagt, dass ein Server, der die angeforderte Version nicht implementiert,
**MUSS** mit `UnsupportedProtocolVersionError`antworten und dass „der Server
jede Anfrage unabhängig akzeptiert oder ablehnt“
([Aushandlung der Protokollversion](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

In SDK 2.4.0 `serveStdio` werden nur die Eröffnungsnachrichten klassifiziert. Nach der
ersten modernen Anfrage, die nicht `server/discover`lautet, ist die Verbindung festgelegt
und spätere Anfragen werden ohne Versionsprüfung direkt an den Server weitergeleitet. Das
Transkript- `unsupported-version` Schritt hat dies aufgedeckt: Nach `tools/list` bei
`2026-07-28`gab ein `tools/list` mit der Behauptung `1900-01-01` ein Ergebnis zurück, anstatt
zurückzugeben `-32022`. Der HTTP-Handler ist nicht betroffen, da er jede Anfrage prüft.

Die Lektion umgeht das Problem auf dem Server mit einem kleinen `VersionCheckedStdio`
Transport, der über die `serveStdio`-Option von `transport` übergeben wird. Der Transport
beantwortet jede Anfrage, die eine nicht unterstützte Version angibt, mit `-32022` und den
`supported` und `requested` Werten und leitet alles andere weiter. Entferne
ihn, sobald eine SDK-Version jede stdio-Anfrage prüft. **NICHT VERIFIZIERT:** ob eine
spätere SDK-Version das behebt. Für diesen
Kurs wurde kein Upstream-Issue erstellt.

## Schritt 6: Die Übung mit dem alten Peer ausführen

Die [TypeScript-Lösung für den alten Peer](../solution/typescript/README.md) führt
`@modelcontextprotocol/client` 2.4.0 gegen dieselben eingefrorenen Python-Peers aus wie
die Python-Lösung und zeichnet jede Nachricht auf der Übertragung auf. Verwende Node.js
26.14.0 und Python 3.10 oder höher. Ausgehend von
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Erwarte `tests 30` und `pass 30`. Die Tests bestätigen die Modustabelle in Schritt 3:
`'auto'` bleibt gegenüber einem Peer vom 2026-07-28 modern, wechselt bei jeder Legacy-Prüfungsantwort zurück zu `initialize`
und `{ pin: '2026-07-28' }` weist mit
`EraNegotiationFailed` zurück, bevor `initialize`eintritt. Außerdem wurden folgende Details beobachtet,
die in den Aufzählungspunkten von Schritt 3 nicht ausdrücklich erwähnt werden:

- **Die Prüfung im Geschwisterprozess verbirgt die Ära vor deinem eigenen Trace.** Bei
  `StdioClientTransport`enthält der Trace der Sitzung kein `server/discover`, daher
  kann er weder das eine noch das andere belegen. Eine leere Unterklasse von `2026-07-28` prüft im eigenen Prozess der Sitzung, wo du
  `StdioClientTransport` aufzeichnen kannst.
  Eine 403-Antwort kann als
- **durchrutschen `InsufficientScopeError`.** Eine einfache 403-Antwort ergibt
  `SdkHttpError(ClientHttpForbidden)`, aber eine 403-Antwort mit
  `error="insufficient_scope"` und ohne OAuth-Anbieter ergibt
  `InsufficientScopeError`, was kein `SdkError`ist. Keiner von beiden sendet
  `initialize`.
- **Bei stdio legt ein Berechtigungsfehler bei der Probe tatsächlich eine Ära fest.** Wenn die
  Probe auf `-32010`, `'auto'` behandelt es als Legacy und sendet `initialize`.
  Verwenden Sie den Pin-Modus oder verweigern Sie den Fallback selbst, wie es die Lösung
  `refusePermissionFallback()` tut. Diese Schutzmaßnahme ist die Praxis dieses Labs, keine
  Spezifikationsregel.
- **Die Ausgabevalidierung braucht `listTools()` zuerst.** `callTool()` weist
  strukturierte Inhalte zurück, die die zum Tool gehörige `outputSchema`verletzen, und zwar in beiden Ären, aber
  nur, wenn zuvor ein `listTools()` das Schema zwischengespeichert hat.

Zurück zur [Lektionsübersicht](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->