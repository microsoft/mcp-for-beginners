# Gateway-Richtlinie: Autorisieren Sie die Anfrage, die ein Gateway tatsächlich weiterleitet

> Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Viele MCP-Bereitstellungen stellen dem Server ein Gateway voran. Das Gateway leitet den Datenverkehr weiter,
begrenzt die Anfragerate und autorisiert den Datenverkehr, oft ohne JSON zu parsen. Seit
dem 28.07.2026 kopieren HTTP-Clients die JSON-RPC-Methode, den Tool- oder Ressourcennamen
und ausgewählte Toolargumente in HTTP-Header, damit Gateways dies
mit geringem Aufwand erledigen können. Diese Header enthalten Behauptungen des Clients, keine Fakten. In diesem Lab
bauen Sie ein Gateway, das nachweist, dass die Header mit dem Body übereinstimmen, das
Token authentifiziert und anschließend anhand des Tokens und des Bodys, den es weiterleitet, autorisiert – niemals allein anhand
eines Headers.

Stellen Sie sich den Empfang eines Bürogebäudes vor. Auf Ihrem Besucherausweis steht „Etage 3,
Treffen mit Sam“. Der Sicherheitsdienst prüft, ob der Ausweis mit dem Eintrag im
Besucherprotokoll übereinstimmt, kontrolliert Ihren Ausweis und entscheidet anhand des Eintrags und des Ausweises. Ein Aufkleber, der nicht mit dem Eintrag übereinstimmt, schickt Sie zurück zum Empfang,
und ein Aufkleber allein öffnet niemals eine Tür.
—

## Lernziele

- Prüfen `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, und `Mcp-Param-*`
  den JSON-RPC-Body und weisen Sie Abweichungen mit HTTP 400 und `-32020`.
- Kennzeichnen Sie ein nicht geheimes Toolargument mit `x-mcp-header`, und erkennen Sie die
  Anmerkungen, die laut Spezifikation unzulässig sind.
- Halten Sie die Authentifizierung (Signatur, Aussteller, Zielgruppe, Ablaufzeit) getrennt von der
  Autorisierung (Scopes)und weisen Sie nach, dass projizierte Header niemals Zugriff gewähren.
- Geben Sie eine `403 insufficient_scope` Challenge zurück und führen Sie anschließend einen begrenzten Step-up aus, der
  die Vereinigung der Scopes anfordert und den Fall behandelt, in dem ein Benutzer ablehnt.
- Übertragen Sie W3C `traceparent`, `tracestate`sowie `baggage` über den MCP-Hop an einen
  nachgelagerten Anbieter und entfernen Sie unterwegs vertrauliche Zusatzdaten.
- Wiederholen Sie einen Schreibvorgang, dessen Antwort verloren ging, mit einer neuen Anfrage-ID und demselben
  Operationsschlüssel, damit der Schreibvorgang nur einmal ausgeführt wird.

## Voraussetzungen

Schließen Sie [MCP-Begrüßung mit OAuth-Schutz](../mcp-oauth2-demo/README.md),
[MCP-Toolanfragen weiterleiten](../mcp-routing/README.md)und
[zustandslose Anfragen und explizite Handles](../../03-GettingStarted/17-stateless-core/README.md).
Das [CIMD-Autorisierungsbeispiel](../../02-Security/samples/cimd-dcr-auth/README.md)
führt die Header- und RFC-9207-Prüfungen ein, auf denen dieses Lab aufbaut.

| Sprache | Laufzeit | Festgelegte SDK-Version | Anweisungen |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-Lösung](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` und `@modelcontextprotocol/client` 2.4.0 | [TypeScript-Lösung](solution/typescript/README.md) |

Sie benötigen weder ein Cloud-Abonnement noch einen echten Identitätsanbieter oder produktive
Anmeldedaten. Alles läuft `127.0.0.1` mit einem lokalen Aussteller, dessen Signaturschlüssel absichtlich öffentlich ist. Verwenden Sie ihn daher niemals wieder. Die Azure-API-Management-Richtlinie
am Ende dieser Lektion ist eine optionale, nicht getestete Zusatzaufgabe.
—

## Ablauf der Anfrage

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

Jede Lösung besteht aus denselben vier Teilen:

| Teil | Python | TypeScript | Aufgabe |
| --- | --- | --- | --- |
| Gateway | `gateway.py` | `src/gateway.ts` | Validiert, authentifiziert, autorisiert, erfasst einen Span und leitet genau die geprüften Bytes weiter. |
| MCP-Server | `server.py` | `src/server.ts` | Stellt `get_forecast(region)` und `book_slot(operation_key, region, slot)`bereit, prüft Scopes erneut und ruft den Anbieter auf. |
| Host-Client | `client.py` | `src/client.ts` | Spiegelt Header, führt einen Scope-Step-up durch, überträgt den Trace-Kontext und wiederholt fehlgeschlagene Antworten sicher. |
| Lab-Aussteller | `tokens.py` | `src/tokens.ts` | Erstellt und verifiziert HS256-Token und führt einen simulierten Einwilligungs- und Codeaustausch durch. |

## Lab ausführen

Installieren Sie im Verzeichnis [`solution/python`](solution/python/README.md)das festgelegte SDK und
führen Sie den Host-Client aus. Er startet den Anbieter, den MCP-Server und das Gateway
auf freien Loopback-Ports.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Erwartete Ausgabe:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Ausgabe | Was sie zeigt |
| --- | --- |
| `tools/list` | Keines der Tools ist ausgeschlossen, daher sind beide `x-mcp-header` Anmerkungen gültig. |
| `same_trace` | Der Span des Servers hat dieselbe Trace-ID wie der des Hosts. |
| `provider hop` | Der Host hat `tenant=contoso,user.email=alice@example.com`gesendet. Nur das zugelassene `tenant` Element hat den Anbieter erreicht. |
| `step-up consent` | Das Token hatte den Scope `forecast:read`. Die `book_slot` Challenge forderte `slots:book`an, und der Client forderte die Vereinigung beider Scopes an. |
| `book_slot` | Das Gateway verwarf die erste Antwort, nachdem die Buchung verbucht worden war. Beim erneuten Versuch wurde eine neue Anfrage-ID und derselbe Operationsschlüssel verwendet, sodass der Store die Buchung erneut ausgab, anstatt eine zweite anzulegen. |

Die TypeScript-Lösung enthält nur Tests. Wechseln Sie von
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Routing-Header mit dem Body abgleichen

Ein Streamable-HTTP-Client sendet diese Header bei jedem POST. Ein Gateway kann
sie lesen, ohne JSON zu parsen, muss aber zuerst nachweisen, dass sie stimmen.

| Header | Quelle im Body | Erforderlich bei |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Jeder Anfrage |
| `Mcp-Method` | `method` | Jeder Anfrage |
| `Mcp-Name` | `params.name` | `tools/call` und `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Eine Methode, die nichts benennt, etwa `tools/list` oder `server/discover`, hat keinen
`Mcp-Name`, und das Gateway akzeptiert sie:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Ausgehend von einer gültigen Anfrage wird jeweils eine Sache geändert, und das Gateway weist sie zurück,
bevor etwas weitergeleitet wird. Dies sind dieselben Negativfälle, die das
[2.x-Sicherheitsbeispiel](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
an seinen Server sendet:

| Änderung an einer gültigen Anfrage | Ergebnis | Python-Test |
| --- | --- | --- |
| Entfernen Sie `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Senden Sie `Mcp-Method: tools/list` mit einem `tools/call` Body | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Senden Sie `tools/call` ohne `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Senden Sie `resources/read` mit `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Entfernen Sie `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Senden Sie `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` mit `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Die gültige `tools/list` Anfrage oben ohne `Mcp-Name`ist
`test_tools_list_without_mcp_name_passes`.

Für `resources/read`, `Mcp-Name` enthält die URI, zum Beispiel
`Mcp-Name: forecast://regions`. Ein Wert, der sich nicht als reines ASCII übertragen lässt, verwendet den
Sentinel `=?base64?...?=` , und das Gateway dekodiert ihn vor dem Vergleich.

Das Gateway führt seine Prüfungen in einer festen Reihenfolge aus, und jeder Fehler beendet die
Anfrage, bevor etwas weitergeleitet wird:

1. Weisen Sie eine Browseranfrage `Origin` (403), einen Nicht-JSON-Body (415)oder einen Body mit mehr als
   64 KB zurück (413).
2. Authentifizieren Sie das Bearer-Token (401).
3. Parsen Sie eine JSON-RPC-Anfrage (`-32700` oder `-32600`).
4. Weisen Sie wiederholte Routing-Header, einen fehlenden `MCP-Protocol-Version`
   (`-32020`)oder eine vom Gateway nicht unterstützte Version zurück (`-32022`).
5. Prüfen Sie `Mcp-Method` und `Mcp-Name` anhand des Bodys (`-32020`).
6. Suchen Sie das Tool oder die Methode in der Gateway-Richtlinie. Alles, was nicht aufgeführt ist, wird abgewiesen.
   403 `access_denied`.
7. Prüfen Sie jeden `Mcp-Param-*` Header anhand der Toolargumente (`-32020`).
8. Prüfen Sie die Scopes (403 `insufficient_scope`).
9. Erfassen Sie einen Gateway-Span und leiten Sie die validierten Bytes weiter.

Ein Header, der nicht mit dem Body übereinstimmt, führt zu HTTP 400 und einem JSON-RPC-Fehler,
zum Beispiel:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Ein nicht geheimes Argument mit `Mcp-Param-Region`

spiegeln `Mcp-Param-{Name}`
Ein Server kann Clients auffordern, ein Toolargument in einen

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` Header zu kopieren. Die Forecast-Region ist nicht geheim, daher versieht der Python-Server sie mit einer Anmerkung:
`Mcp-Param-Region: north` Anschließend gibt er dieses Eigenschaftsschema zurück, und der Client sendet

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

bei jedem Aufruf mit:
Laut Spezifikation ist eine Anmerkung ungültig, wenn ihr Wert leer ist, kein
RFC-9110-Token ist oder sich ohne Beachtung der Groß-/Kleinschreibung mit einer anderen Anmerkung überschneidet. Sie ist `number`, `object`auch bei einem `array` Parameter oder einer Eigenschaft
ungültig, die über `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
oder `$ref`erreicht wird. Clients müssen ein Tool mit einer ungültigen Anmerkung aus ihrer
Toolliste entfernen. Das Python-SDK geht noch weiter und verweigert die Registrierung des Tools.

> [!IMPORTANT]
> Proxys, Load Balancer und Protokolle können Headerwerte einsehen. Kennzeichnen Sie niemals ein
> Passwort, einen API-Schlüssel, ein Token oder personenbezogene Daten. Die Spezifikation besagt, dass Server dies
> **NICHT TUN SOLLTEN** .

Das Gateway leitet außerdem einen `Mcp-Param-*` Header weiter, den es nicht kennt, wie es die
Spezifikation verlangt. Dieser Header beeinflusst jedoch niemals eine Richtlinienentscheidung.

## Erst authentifizieren, dann anhand des Bodys autorisieren

Das Gateway führt zwei getrennte Prüfungen aus, und ein Test deckt jeden Fehler einzeln
ab.

**Die Authentifizierung** beantwortet die Frage „Wer ruft an?“. Das Gateway überprüft die
Signatur, `iss`, `aud`und `exp`. Ein Token von einem anderen Aussteller schlägt fehl, selbst
wenn es alle Scopes enthält; ebenso schlägt ein für eine andere Ressource ausgestelltes Token fehl,
weil die Zielgruppe die URL dieses Gateways sein muss. Beide Fälle ergeben 401 `invalid_token`.
Eine Anfrage ohne Token ergibt 401 ohne Fehlercode sowie `scope` und
`resource_metadata` , damit der Client weiß, wo er anfangen muss:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Die Autorisierung** beantwortet die Frage „Darf dieser Aufrufer tun, was der Body verlangt?“. Das Gateway
liest den Toolnamen aus dem Body (nachdem es bestätigt hat, dass die Header damit übereinstimmen,) und
schlägt den erforderlichen Scope nach. `slots:admin` impliziert `slots:book`, denn
Server müssen Scope-Hierarchien berücksichtigen. Bei einem fehlenden Scope wird eine einzige
Challenge ausgegeben, die alle für den Vorgang benötigten Scopes aufführt:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Projizierte Header autorisieren niemals. Eine Anfrage, deren Header
`get_forecast` nennen, während der Body `book_slot` aufruft, scheitert bei der Headerprüfung, bevor
die Scope-Prüfung überhaupt beginnt. Die Identität des Aufrufers stammt ausschließlich aus dem `sub`
Claim des Tokens. Das Gateway ignoriert `clientInfo` und leitet nur eine Zulassungsliste von
Headern weiter, sodass ein Header wie `X-User: admin` den Server niemals erreicht.

Der MCP-Server validiert dasselbe Token erneut und prüft die Scopes nochmals. Eine Anfrage,
die das Gateway umgeht, kann daher trotzdem nicht mehr tun, als das Token erlaubt. Wenn der
Server den Anbieter aufruft, verwendet er seine eigenen Anmeldedaten, niemals das Token des Benutzers.

## Bei fehlendem Scope einen Step-up durchführen

Wenn der Host `403 insufficient_scope`erhält, geht er folgendermaßen vor:

1. Liest `scope` aus der Challenge aus.
2. Fordert die Vereinigung der zuvor angeforderten Scopes und der in der Challenge
   aufgeführten Scopes an. In Python erledigt `union_scopes()` dies `mcp.client.auth.utils` aus
3. Führt die Einwilligung aus. Der Lab-Aussteller ruft einen Einwilligungs-Callback auf, den ein Test so einstellen kann,
   dass er die Anfrage genehmigt, ablehnt oder nur einige Scopes gewährt.
4. Validiert `iss` in der Autorisierungsantwort anhand des gespeicherten Ausstellers
   bevor der Code eingelöst wird (RFC 9207).
5. Wiederholt die ursprüngliche Anfrage einmal mit dem neuen Token und einer neuen Anfrage-ID.

Der Client erlaubt für jeden Server und Vorgang genau einen Schritt zur Rechteausweitung. Wenn der Benutzer
ablehnt, löst der Client `StepUpDeclined`aus, behält sein vorhandenes Token und
fragt für diesen Vorgang nicht erneut nach. Die Aufrufe, die das alte Token bereits
erlaubt hat, funktionieren weiterhin. Wenn der Aussteller nur einen Teil der Bereiche gewährt, schlägt der erneute Versuch
erneut fehl und der Client bricht ab, statt eine Schleife zu bilden.

> [!NOTE]
> Der Laboraussteller unterstützt weder Browser-Weiterleitung noch PKCE, Discovery oder Client
> registrierung. Er demonstriert lediglich die Zustimmungs-, Vereinigungs-, `iss`und Wiederholungslogik. Verwenden Sie
> das [CIMD-Autorisierungsbeispiel](../../02-Security/samples/cimd-dcr-auth/README.md)
> oder einen echten Identitätsanbieter für den vollständigen Autorisierungscodeablauf.

## Eine Trace über den MCP-Hop hinweg weiterführen

Der Host fügt den W3C-Trace-Kontext in die Anfrage `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

ein. Jeder Hop beginnt einen untergeordneten Span mit derselben Trace-ID und einer neuen Span-ID:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Die Gateway- und Server-Spans sind Geschwister, weil das Gateway den
Body unverändert weiterleitet; daher bezeichnet `_meta.traceparent` weiterhin den Host-Span. Damit das
Gateway zum übergeordneten Span des Servers wird, müsste es den gerade
validierten Body umschreiben.

Beim Hop zum Anbieter sendet der Server den Trace in standardmäßigen HTTP-Headern. Es
leitet `tracestate` nur weiter, wenn `traceparent` geparst wurde, und behält nur
zugelassene Baggage-Schlüssel bei. Durch Semikolons getrennte Member-Eigenschaften werden entfernt,
weil die Schlüssel-Zulassungsliste diese Eigenschaften nicht autorisiert. Dadurch werden
`user.email` sowohl als separates Member als auch als Eigenschaft auf `tenant`entfernt. Ein fehlerhafter
`traceparent` führt nicht zum Fehlschlagen des Aufrufs. Der Server beginnt eine neue Trace und verwirft
`tracestate`, wie es der W3C Trace Context vorschreibt.

## Eine verlorene Antwort wiederholen, ohne einen zweiten Seiteneffekt auszulösen

Am 2026-07-28 geht die laufende Anfrage durch einen beschädigten Antwort-Stream verloren. Es gibt
keine `Last-Event-ID` Wiederholung. Der Client muss die Anfrage mit einer neuen
Anfrage-ID erneut senden, daher muss Ihre Anwendung Wiederholungen sicher handhaben.

Das Test-Gateway leitet einen `book_slot` Aufruf weiter, lässt die Buchung festschreiben und
gibt dann einen leeren Ereignis-Stream zurück. Der Client erhält keine Antwort und löst
`ResponseLost`aus. Anschließend sendet er dieselben Argumente, einschließlich desselben
`operation_key`, mit einer neuen JSON-RPC-ID. Der Buchungsspeicher ist nach Aufrufer
und Vorgangsschlüssel indiziert und gibt daher die erste Buchung mit `replayed: true`
zurück, statt erneut zu buchen. Ein passender Test zeigt, dass ein neuer Schlüssel
zu zwei Buchungen führen würde; ein weiterer zeigt, dass die Wiederverwendung eines Schlüssels mit anderen Argumenten fehlschlägt.

> [!TIP]
> Erzeugen Sie den Vorgangsschlüssel einmal pro Benutzerabsicht, vor dem ersten
> Versuch, und verwenden Sie ihn für jede Wiederholung dieser Absicht erneut.

## Normative Anforderungen und Laborpraxis

| Regel | Stufe | Quelle | Labornachweis |
| --- | --- | --- | --- |
| Bei jeder Anfrage `Mcp-Method` senden und `Mcp-Name` bei `tools/call`, `resources/read`senden sowie `prompts/get` | ERFORDERLICH | [Standard-Anfrageheader](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Routingtests |
| Einen fehlenden oder nicht übereinstimmenden Routing-Header mit 400 und `-32020` | MUSS | [Servervalidierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Routingtests |
| Ein Vermittler, der sich auf gespiegelte Header stützt, weist eine fehlende oder veraltete Version zurück | SOLLTE | [Servervalidierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Versionstests |
| Server dürfen Parameter annotieren; Clients spiegeln die Annotationen und verwerfen Tools mit ungültigen Annotationen | DARF / MUSS | [Benutzerdefinierte Header aus Toolparametern](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` tests |
| Keine sensiblen Parameter annotieren | SOLLTE NICHT | [Tools: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` ist der einzige annotierte Wert |
| Headerwerte anhand des Bodys validieren; unbekannte `Mcp-Param-*` Header | MUSS | [Serververhalten für benutzerdefinierte Header](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` Tests |
| Den `Origin` Header validieren und ungültige Werte mit 403 zurückweisen | MUSS | [Sicherheit und Endpunkt](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin-Test |
| Die Token-Audience validieren; bei ungültigem oder abgelaufenem Token 401 zurückgeben | MUSS | [Tokenverarbeitung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Authentifizierungstests |
| Das Token des Clients nicht an eine Upstream-API weitergeben | DARF NICHT | [Sicherheitsüberlegungen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Test der Anbieter-Anmeldedaten |
| 403 mit `insufficient_scope`, `scope`und `resource_metadata`zurückgeben und alle benötigten Bereiche in einer einzigen Challenge aufführen | SOLLTE | [Laufzeitfehler wegen unzureichender Berechtigungen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Bereichstests |
| Bereichshierarchien berücksichtigen | MUSS | [Autorisierungsablauf zur Rechteausweitung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` Test |
| Die Vereinigung der Bereiche anfordern, höchstens einige Male wiederholen und die Versuche nachverfolgen | SOLLTE | [Autorisierungsablauf zur Rechteausweitung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Tests zur Rechteausweitung |
| Ein vorhandenes `iss` vor dem Einlösen des Codes validieren | MUSS | [Validierung der Autorisierungsantwort](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207-Tests |
| Wenn vorhanden, `traceparent`, `tracestate`und `baggage` W3C-Formate einhalten | MUSS | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Trace-Tests |
| Eine Anfrage aus einem beschädigten Stream mit einer neuen Anfrage-ID erneut senden | MUSS | [Changelog-Eintrag 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Tests für verlorene Antworten |
| Unbekannte Tools ablehnen, weitergeleitete Header auf eine Zulassungsliste beschränken, Baggage filtern und einen Vorgangsschlüssel verwenden | Praxis | Dieses Labor | Alle Testgruppen |

## Die Prüfungen Azure API Management zuordnen (optional)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) skizziert dieselben Prüfungen als Azure API
Management-Richtlinie gemäß
[APIM-Grenze konfigurieren](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Es verwendet `validate-jwt` zur Authentifizierung, parst den Body mit
`preserveContent: true`und vergleicht `Mcp-Method`, `Mcp-Name`sowie
`Mcp-Param-Region` mit dem Body, prüft Bereiche anhand des validierten Tokens und
leitet die Anfrage mit `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` weiter. Dies ist eine ungeprüfte optionale Übung. Sie wurde weder bereitgestellt noch ausgeführt. Testen Sie
> sie in einer nicht produktiven API-Management-Instanz, bevor Sie sich darauf verlassen. Die
> Python- und TypeScript-Tests definieren das Referenzverhalten.

## Auffällige SDK-Unterschiede

- **Ungültige Annotationen:** Python löst `InvalidSignature` aus, wenn Sie
  das Tool registrieren. TypeScript 2.4.0 protokolliert eine Warnung und registriert es trotzdem; daher prüft der
  TypeScript-Test den eigenen Annotation-Scanner des Gateways.
- **Routingprüfungen:** Pythons `classify_inbound_request()` prüft `Mcp-Name`.
  Das TypeScript-SDK hält seine Prüfungen auf Vorhandensein und Namen intern, daher
  `src/gateway.ts` führt sie selbst aus.
- **Challenge bei fehlendem Token:** Beide Labor-Gateways senden keinen Fehlercode, wenn das
  Token fehlt, wie RFC 6750 Abschnitt 3.1 empfiehlt. Die eigene
  des TypeScript-SDKs `requireBearerAuth` fügt `invalid_token`.
- **Topologie:** Python führt Gateway, Server und Anbieter als drei
  Loopback-Listener aus. TypeScript führt nur das Gateway auf Loopback aus und ruft
  Server und Anbieter innerhalb des Prozesses auf.

## Verhalten überprüfen

Python umfasst 44 Tests in `test_gateway.py`und TypeScript 27 Tests in
`test/gateway.test.ts`. Sie laufen offline und verwenden temporäre Loopback-Ports.

| Kriterium | Python-Test | TypeScript-Test |
| --- | --- | --- |
| Eine gültige Anfrage ohne `Mcp-Name` wird akzeptiert | `test_tools_list_without_mcp_name_passes` | „tools/list ohne Mcp-Name wird akzeptiert“ |
| `Mcp-Name` ist der URI auf `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Nicht portiert |
| Ein fehlender oder nicht übereinstimmender `Mcp-Method` führt zu 400 und `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | „Ein fehlendes Mcp-Method wird mit 400 und -32020 zurückgewiesen“, „Ein Mcp-Method, das nicht mit dem Body übereinstimmt, wird zurückgewiesen“ |
| Ein fehlender oder nicht übereinstimmender `Mcp-Name` wird zurückgewiesen und nicht weitergeleitet | `test_missing_mcp_name_on_tools_call_rejected` | „Ein Mcp-Name, der nicht mit dem Body übereinstimmt, wird zurückgewiesen und nicht weitergeleitet“, „Ein tools/call ohne Mcp-Name wird zurückgewiesen und nicht weitergeleitet“ |
| Die Protokollversion wird geprüft | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | „Bei fehlender Protokollversion wird -32020 ausgegeben, bei einer älteren Version -32022“ |
| Wiederholte Header, `Origin`und GET werden zurückgewiesen | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | „Ein wiederholter Routing-Header wird zurückgewiesen“ |
| Eine gültige `Mcp-Param-Region` Annotation wird gespiegelt und validiert | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | „Das aufgeführte Schema enthält x-mcp-header und der SDK-Client spiegelt es“ |
| Eine ungültige Annotation wird zurückgewiesen | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | „Gültige und ungültige x-mcp-header-Annotationen“ |
| Ein Header-/Body-Konflikt oder ein fehlender `Mcp-Param` Header wird zurückgewiesen | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | „Ein Region-Header, der nicht mit dem Body übereinstimmt, wird zurückgewiesen und nicht weitergeleitet“, „Ein fehlender Region-Header wird zurückgewiesen“ |
| Ein unbekannter `Mcp-Param` Header wird weitergeleitet und gewährt keine Berechtigungen | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Nicht portiert |
| Authentifizierung: fehlendes Token, Aussteller, Audience, Ablaufzeit, Signatur | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | „Ein fehlendes Token führt zu 401 mit Ressourcenmetadaten und ohne Fehlercode“, „Ein Token vom falschen Aussteller führt selbst mit allen Bereichen zu 401“, „Ein Token für eine andere Ressource führt zu 401“, „Ein abgelaufenes Token führt zu 401“ |
| Autorisierung: Bereiche, getrennt vom Aussteller | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | „Ein fehlender Bereich führt zu 403 insufficient_scope mit dem anzufordernden Bereich“ |
| Projizierte Header und `clientInfo` gewähren keine Berechtigung | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | „Projizierte Header gewähren keine Berechtigung: Die Header nennen ein zulässiges Tool, der Body ein anderes“, „Die Identität stammt aus dem Token, nicht aus clientInfo oder einem Header“ |
| Der Server prüft Bereiche erneut | `test_server_rechecks_scope_when_gateway_bypassed` | „Der Server prüft Bereiche erneut, wenn das Gateway umgangen wird“ |
| Rechteausweitung: Challenge, Zustimmung, Vereinigung, eine Wiederholung | `test_step_up_challenge_consent_union_and_single_retry` | „Challenge, Zustimmung, Vereinigung der Bereiche und eine Wiederholung“ |
| Bei Ablehnung der Rechteausweitung bleibt der bestehende Zugriff erhalten und es gibt keine Schleife | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | „Bei Ablehnung bleibt der bestehende Zugriff erhalten und es gibt keine Schleife“ |
| Wiederholungen zur Rechteausweitung sind begrenzt | `test_step_up_bounded_when_issuer_grants_subset` | „Wiederholungen sind begrenzt, wenn der Aussteller nur einen Teil der Bereiche gewährt“ |
| RFC 9207 `iss` wird vor dem Code-Austausch geprüft | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | „RFC 9207: Ein falscher oder fehlender iss-Wert verhindert den Token-Austausch“ |
| Gleiche Trace-ID und korrekte übergeordnete Verknüpfungen zum Anbieter | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | „Gleiche Trace-ID, neue Span-IDs, tracestate beibehalten, sensible Baggage verworfen“ |
| `tracestate` beibehalten, sensible Baggage verworfen, Benutzertoken nicht weitergeleitet | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | „Gleiche Trace-ID, neue Span-IDs, tracestate beibehalten, sensible Baggage verworfen“ |
| Ein fehlerhafter `traceparent` beginnt eine neue Trace | `test_malformed_traceparent_starts_new_trace_not_rejected` | „Ein fehlerhafter traceparent beginnt eine neue Trace, statt den Aufruf fehlschlagen zu lassen“ |
| Verlorene Antwort: neue ID, gleicher Schlüssel, ein Seiteneffekt, kein `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | „Neue Anfrage-ID, gleicher Vorgangsschlüssel, eine Buchung“ |
| Eine verlorene Antwort ohne verbleibende Wiederholungsversuche löst aus `ResponseLost` | `test_fresh_key_retry_would_double_book` | „Bei ausgeschöpften Wiederholungsversuchen wird eine verlorene Antwort als ResponseLost ausgegeben“ |
| Ein neuer Schlüssel bucht zweimal, und die Wiederverwendung eines Schlüssels mit neuen Argumenten schlägt fehl | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Nicht portiert |
| Die dokumentierte Demo-Ausgabe stimmt überein | `test_documented_demo_output` | Nicht zutreffend |

## Was dieses Lab nicht abdeckt

- Ein echter Identitätsanbieter, Browser-Weiterleitungen, PKCE, Autorisierungsserver
  Discovery, Clientregistrierung und Refresh-Tokens.
- Ein OpenTelemetry-SDK und Exporter. Das Lab zeichnet Spans im Arbeitsspeicher auf, sodass Tests
  Assertions darauf ausführen können.
- Antwort-Caching am Gateway. Prüfen Sie bei jedem Ergebnis dessen `cacheScope` bevor ein
  gemeinsamer Zwischen-Cache es zwischenspeichert.
- Die Tasks-Erweiterung, Ratenbegrenzung und Schlüsselverwaltung für den Produktivbetrieb.

## Quellenherkunft

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, und
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (weist einen ungültigen `x-mcp-header` bei der Registrierung) und
  `src/mcp/client/auth/utils.py` (`union_scopes` und
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) und
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Die Muster des Labs folgen `02-Security/samples/cimd-dcr-auth` in diesem
  Repository, ohne es zu ändern.
- [Streamable-HTTP-Transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autorisierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  und das [Änderungsprotokoll vom 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), und
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Zurück zu den [Lektionen zu fortgeschrittenen Themen](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->