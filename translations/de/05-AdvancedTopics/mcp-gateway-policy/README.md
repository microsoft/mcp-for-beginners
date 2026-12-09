# Gateway-Richtlinie: Autorisieren Sie die Anfrage, die ein Gateway tatsächlich weiterleitet

> Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Viele MCP-Bereitstellungen schalten dem Server ein Gateway vor. Das Gateway leitet Datenverkehr weiter,
begrenzt die Rate und autorisiert den Datenverkehr, oft ohne JSON zu analysieren. Seit
dem 2026-07-28 kopieren HTTP-Clients die JSON-RPC-Methode, den Tool- oder Ressourcennamen
und ausgewählte Tool-Argumente in HTTP-Header, damit Gateways dies
kostengünstig erledigen können. Diese Header sind Angaben des Clients, keine Fakten. In diesem Lab
erstellen Sie ein Gateway, das nachweist, dass die Header mit dem Body übereinstimmen, das
Token authentifiziert und dann anhand des Tokens und des Bodys autorisiert, den es weiterleitet – niemals
allein anhand eines Headers.

Stellen Sie sich den Empfang eines Bürogebäudes vor. Auf Ihrem Besucherausweis steht „3. Stock,
Treffen mit Sam.“ Der Sicherheitsdienst prüft, ob der Ausweis mit dem Eintrag im
Besucherprotokoll übereinstimmt, kontrolliert Ihren Ausweis und entscheidet anhand des Eintrags und des
Ausweises. Ein Ausweis, der dem Eintrag widerspricht, schickt Sie zurück zum Empfang,
und ein Ausweis allein öffnet niemals eine Tür.

## Lernziele

- Prüfen Sie `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name` und `Mcp-Param-*`
  anhand des JSON-RPC-Bodys und weisen Sie bei einer Abweichung die Anfrage mit HTTP 400 und `-32020` zurück.
- Kennzeichnen Sie ein nicht geheimes Tool-Argument mit `x-mcp-header` und erkennen Sie die
  Anmerkungen, die laut Spezifikation unzulässig sind.
- Trennen Sie Authentifizierung (Signatur, Aussteller, Zielgruppe, Ablaufzeit) von
  Autorisierung (Scopes) und weisen Sie nach, dass projizierte Header niemals Zugriff gewähren.
- Geben Sie eine `403 insufficient_scope`-Challenge zurück und führen Sie dann einen begrenzten Step-up durch, der
  die Vereinigung der Scopes anfordert und den Fall behandelt, dass ein Nutzer ablehnt.
- Übertragen Sie W3C `traceparent`, `tracestate` und `baggage` über den MCP-Hop an einen
  nachgelagerten Anbieter und entfernen Sie unterwegs sensible Begleitdaten.
- Wiederholen Sie einen Schreibvorgang, dessen Antwort verloren ging, mit einer neuen Request-ID und demselben
  Operationsschlüssel, damit der Schreibvorgang nur einmal erfolgt.

## Voraussetzungen

Schließen Sie [OAuth-geschützte MCP-Begrüßung](../mcp-oauth2-demo/README.md),
[MCP-Tool-Anfragen weiterleiten](../mcp-routing/README.md) und
[Zustandslose Anfragen und explizite Handles](../../03-GettingStarted/17-stateless-core/README.md) ab.
Das [CIMD-Autorisierungsbeispiel](../../02-Security/samples/cimd-dcr-auth/README.md)
führt die Header- und RFC-9207-Prüfungen ein, auf denen dieses Lab aufbaut.

| Sprache | Laufzeit | Fixierte SDK-Version | Anweisungen |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-Lösung](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` und `@modelcontextprotocol/client` 2.4.0 | [TypeScript-Lösung](solution/typescript/README.md) |

Sie benötigen weder ein Cloud-Abonnement noch einen echten Identitätsanbieter oder Produktions-
Zugangsdaten. Alles läuft auf `127.0.0.1` mit einem lokalen Aussteller, dessen Signatur-
schlüssel absichtlich öffentlich ist – verwenden Sie ihn daher niemals wieder. Die Azure API Management-Richtlinie
am Ende dieser Lektion ist eine optionale, nicht getestete Zusatzaufgabe.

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
| Gateway | `gateway.py` | `src/gateway.ts` | Validiert, authentifiziert und autorisiert, zeichnet einen Span auf und leitet exakt die geprüften Bytes weiter. |
| MCP-Server | `server.py` | `src/server.ts` | Stellt `get_forecast(region)` und `book_slot(operation_key, region, slot)` bereit, prüft Scopes erneut und ruft den Anbieter auf. |
| Host-Client | `client.py` | `src/client.ts` | Spiegelt Header, führt einen Step-up für Scopes durch, propagiert den Trace-Kontext und wiederholt verlorene Antworten sicher. |
| Lab-Aussteller | `tokens.py` | `src/tokens.ts` | Stellt HS256-Token aus und prüft sie; führt einen simulierten Einwilligungs- und Code-Austausch durch. |

## Lab ausführen

Installieren Sie von [`solution/python`](solution/python/README.md) aus das fixierte SDK und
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

| Ausgabe | Bedeutung |
| --- | --- |
| `tools/list` | Keines der beiden Tools ist ausgeschlossen, daher sind beide `x-mcp-header`-Anmerkungen gültig. |
| `same_trace` | Der Span des Servers verwendet dieselbe Trace-ID wie der des Hosts. |
| `provider hop` | Der Host hat `tenant=contoso,user.email=alice@example.com` gesendet. Nur das freigegebene Element `tenant` erreichte den Anbieter. |
| `step-up consent` | Das Token hatte `forecast:read`. Die `book_slot`-Challenge forderte `slots:book` an, und der Client forderte die Vereinigung beider Scopes an. |
| `book_slot` | Das Gateway verwarf die erste Antwort, nachdem die Buchung abgeschlossen war. Beim erneuten Versuch wurde eine neue Request-ID und derselbe Operationsschlüssel verwendet, sodass der Speicher die Buchung erneut ausgab, anstatt eine zweite anzulegen. |

Die TypeScript-Lösung enthält nur Tests. Führen Sie Folgendes aus
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Routing-Header anhand des Bodys prüfen

Ein Streamable-HTTP-Client sendet diese Header bei jedem POST. Ein Gateway kann
sie ohne JSON-Analyse lesen, daher muss es zunächst nachweisen, dass sie stimmen.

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

Beginnen Sie mit einer gültigen Anfrage und ändern Sie eine Sache – das Gateway weist sie zurück,
bevor es irgendetwas weiterleitet. Dies sind dieselben negativen Testfälle, die das
[2.x-Sicherheitsbeispiel](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
an seinen Server sendet:

| Änderung an einer gültigen Anfrage | Ergebnis | Python-Test |
| --- | --- | --- |
| `Mcp-Method` entfernen | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| `Mcp-Method: tools/list` mit einem `tools/call`-Body senden | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| `tools/call` ohne `Mcp-Name` senden | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| `resources/read` mit `Mcp-Name: forecast://other` senden | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| `MCP-Protocol-Version` entfernen | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| `MCP-Protocol-Version: 2025-06-18` senden | 400, `-32022` mit `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Die oben gezeigte gültige `tools/list`-Anfrage ohne `Mcp-Name` ist
`test_tools_list_without_mcp_name_passes`.

Bei `resources/read` enthält `Mcp-Name` den URI, zum Beispiel
`Mcp-Name: forecast://regions`. Ein Wert, der nicht als einfaches ASCII übertragen werden kann, verwendet
den `=?base64?...?=`-Platzhalter, und das Gateway decodiert ihn vor dem Vergleich.

Das Gateway führt seine Prüfungen in einer festen Reihenfolge aus, und jeder Fehler bricht die
Anfrage ab, bevor etwas weitergeleitet wird:

1. Einen Browser-`Origin` (403), einen Nicht-JSON-Body (415) oder einen Body mit mehr als
   64 KB (413) zurückweisen.
2. Das Bearer-Token authentifizieren (401).
3. Eine JSON-RPC-Anfrage parsen (`-32700` oder `-32600`).
4. Einen wiederholten Routing-Header, ein fehlendes `MCP-Protocol-Version`
   (`-32020`) oder eine vom Gateway nicht unterstützte Version (`-32022`) zurückweisen.
5. `Mcp-Method` und `Mcp-Name` mit dem Body abgleichen (`-32020`).
6. Das Tool oder die Methode in der Gateway-Richtlinie nachschlagen. Alles, was nicht aufgeführt ist, erhält
   403 `access_denied`.
7. Jeden `Mcp-Param-*`-Header mit den Tool-Argumenten abgleichen (`-32020`).
8. Scopes prüfen (403 `insufficient_scope`).
9. Einen Gateway-Span aufzeichnen und die validierten Bytes weiterleiten.

Ein Header, der nicht mit dem Body übereinstimmt, führt zu HTTP 400 und einem JSON-RPC-Fehler,
zum Beispiel:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Ein nicht geheimes Argument mit `Mcp-Param-Region` spiegeln

Ein Server kann Clients auffordern, ein Tool-Argument in einen `Mcp-Param-{Name}`
-Header zu kopieren. Die Forecast-Region ist nicht geheim, daher versieht der Python-Server sie mit einer Annotation:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` gibt dann dieses Eigenschaftsschema zurück, und der Client sendet
`Mcp-Param-Region: north` bei jedem Aufruf mit:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Die Spezifikation erklärt eine Annotation für ungültig, wenn ihr Wert leer ist, kein
RFC-9110-Token ist oder sich ohne Beachtung der Groß-/Kleinschreibung mit einer anderen Annotation wiederholt. Sie ist
auch bei einem Parameter vom Typ `number`, `object` oder `array` ungültig oder bei einer Eigenschaft,
die über `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
oder `$ref` erreicht wird. Clients müssen ein Tool mit einer ungültigen Annotation aus ihrer
Toolliste entfernen. Das Python-SDK geht noch weiter und verweigert die Registrierung des Tools.

> [!IMPORTANT]
> Proxys, Load-Balancer und Logs können Headerwerte sehen. Versehen Sie niemals ein
> Passwort, einen API-Schlüssel, ein Token oder personenbezogene Daten mit einer Annotation. Die Spezifikation besagt,
> dass Server dies **NICHT TUN SOLLTEN**.

Das Gateway leitet auch einen `Mcp-Param-*`-Header weiter, den es nicht erkennt, wie von der
Spezifikation gefordert, aber dieser Header beeinflusst niemals eine Richtlinienentscheidung.

## Erst authentifizieren, dann anhand des Bodys autorisieren

Das Gateway führt zwei separate Prüfungen durch, und ein Test deckt jeden Fehler für sich
ab.

**Authentifizierung** beantwortet die Frage „Wer ruft auf?“ Das Gateway überprüft die
Signatur, `iss`, `aud` und `exp`. Ein Token von einem anderen Aussteller schlägt fehl, selbst
wenn es alle Scopes enthält, und ein für eine andere Ressource ausgestelltes Token schlägt fehl,
weil die Zielgruppe die URL dieses Gateways sein muss. Beide Fälle erhalten 401 `invalid_token`.
Eine Anfrage ohne Token erhält 401 ohne Fehlercode sowie `scope` und
`resource_metadata`, damit der Client weiß, wo er beginnen soll:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Autorisierung** beantwortet die Frage „Darf dieser Aufrufer tun, worum der Body bittet?“ Das Gateway
liest den Toolnamen aus dem Body (nachdem es bestätigt hat, dass die Header damit übereinstimmen) und
schlägt den erforderlichen Scope nach. `slots:admin` impliziert `slots:book`, weil
Server Scope-Hierarchien berücksichtigen müssen. Bei einem fehlenden Scope gibt es eine einzelne
Challenge, die alle für den Vorgang erforderlichen Scopes auflistet:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Projizierte Header autorisieren niemals. Eine Anfrage, deren Header
`get_forecast` angeben, während der Body `book_slot` aufruft, scheitert bei der Headerprüfung, bevor
irgendeine Scope-Logik ausgeführt wird. Die Identität des Aufrufers stammt ausschließlich aus dem `sub`-
-Claim des Tokens. Das Gateway ignoriert `clientInfo` und leitet nur eine Zulassungsliste von
Headern weiter, sodass ein Header wie `X-User: admin` den Server niemals erreicht.

Der MCP-Server validiert dasselbe Token erneut und prüft die Scopes nochmals, sodass eine Anfrage,
die das Gateway umgeht, trotzdem nicht mehr tun kann, als ihr Token erlaubt. Wenn der
Server den Anbieter aufruft, verwendet er seine eigenen Zugangsdaten, niemals das Token des Benutzers.

## Höherstufung anfordern, wenn ein Scope fehlt

Wenn der Host `403 insufficient_scope` erhält, führt er Folgendes aus:

1. `scope` aus der Challenge auslesen.
2. Die Vereinigung der zuvor angeforderten Scopes und der in der Challenge genannten Scopes anfordern.
   In Python übernimmt dies `union_scopes()` aus `mcp.client.auth.utils`.
3. Die Einwilligung einholen. Der Lab-Aussteller ruft einen Einwilligungs-Callback auf, den ein Test so einstellen kann,
   dass er genehmigt, ablehnt oder nur einige Scopes gewährt.
4. `iss` in der Autorisierungsantwort anhand des aufgezeichneten Ausstellers validieren,
   bevor der Code eingelöst wird (RFC 9207).
5. Die ursprüngliche Anfrage einmal mit dem neuen Token und einer neuen Anfrage-ID wiederholen.

Der Client erlaubt für jeden Server und Vorgang eine einmalige Höherstufung. Wenn der Benutzer
ablehnt, löst der Client `StepUpDeclined` aus, behält sein vorhandenes Token und
fragt für diesen Vorgang nicht erneut nach. Aufrufe, die das alte Token bereits
erlaubt hat, funktionieren weiterhin. Wenn der Aussteller nur einige Scopes gewährt, schlägt der Wiederholungsversuch
erneut fehl, und der Client bricht ab, statt in einer Schleife weiterzumachen.

> [!NOTE]
> Der Lab-Aussteller hat weder Browser-Weiterleitung noch PKCE, Discovery oder Client-
> Registrierung. Er veranschaulicht nur die Einwilligungs-, Vereinigungs-, `iss`- und Wiederholungslogik. Verwenden Sie
> das [CIMD-Autorisierungsbeispiel](../../02-Security/samples/cimd-dcr-auth/README.md)
> oder einen echten Identitätsanbieter für den vollständigen Autorisierungscode-Ablauf.

## Einen Trace über den MCP-Hop hinweg übertragen

Der Host setzt W3C-Trace-Kontext in das `_meta` der Anfrage:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Jeder Hop startet einen untergeordneten Span mit derselben Trace-ID und einer neuen Span-ID:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Die Gateway- und Server-Spans sind Geschwister, weil das Gateway den
Body unverändert weiterleitet, sodass `_meta.traceparent` weiterhin den Host-Span bezeichnet. Damit das
Gateway zum übergeordneten Span des Servers wird, müsste es den gerade
validierten Body umschreiben.

Beim Hop zum Anbieter sendet der Server den Trace in standardmäßigen HTTP-Headern. Er
leitet `tracestate` nur weiter, wenn `traceparent` geparst wurde, und behält nur
zugelassene Baggage-Schlüssel bei. Er entfernt durch Semikolons getrennte Member-Eigenschaften,
weil die Schlüsselliste diese Eigenschaften nicht autorisiert. Dadurch wird
`user.email` sowohl als separates Member als auch als Eigenschaft von `tenant` entfernt. Ein fehlerhaftes
`traceparent` lässt den Aufruf nicht fehlschlagen. Der Server startet einen neuen Trace und verwirft
`tracestate`, wie vom W3C Trace Context gefordert.

## Eine verlorene Antwort wiederholen, ohne einen zweiten Seiteneffekt auszulösen

Am 2026-07-28 geht bei einem fehlerhaften Antwort-Stream die laufende Anfrage verloren. Es gibt keine
`Last-Event-ID`-Wiederholung. Der Client muss die Anfrage mit einer neuen
Anfrage-ID erneut senden, daher muss Ihre Anwendung Wiederholungen sicher machen.

Das Test-Gateway leitet einen `book_slot`-Aufruf weiter, lässt die Buchung festschreiben und
gibt dann einen leeren Ereignis-Stream zurück. Der Client erhält keine Antwort und löst
`ResponseLost` aus. Anschließend sendet er dieselben Argumente, einschließlich desselben
`operation_key`, unter einer neuen JSON-RPC-ID. Der Buchungsspeicher ist nach Aufrufer
und Vorgangsschlüssel indiziert und gibt daher die erste Buchung mit `replayed: true`
zurück, statt erneut zu buchen. Ein passender Test zeigt, dass ein neuer Schlüssel zweimal buchen würde,
und ein anderer zeigt, dass die Wiederverwendung eines Schlüssels mit anderen Argumenten fehlschlägt.

> [!TIP]
> Erzeugen Sie den Vorgangsschlüssel einmal pro Benutzerabsicht, vor dem ersten
> Versuch und verwende ihn bei jedem Wiederholungsversuch für diese Absicht erneut.

## Normative Anforderungen und Laborpraxis

| Regel | Ebene | Quelle | Labornachweis |
| --- | --- | --- | --- |
| Sende `Mcp-Method` bei jeder Anfrage und `Mcp-Name` bei `tools/call`, `resources/read`, und `prompts/get` | ERFORDERLICH | [Standard-Anfrageheader](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Routingtests |
| Einen fehlenden oder nicht übereinstimmenden Routing-Header mit 400 zurückweisen und `-32020` | MUSS | [Servervalidierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Routingtests |
| Ein Vermittler, der sich auf gespiegelte Header stützt, weist eine fehlende oder ältere Version zurück | SOLLTE | [Servervalidierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Versionstests |
| Server dürfen Parameter annotieren; Clients spiegeln sie und entfernen Tools mit ungültigen Annotationen | DARF / MUSS | [Benutzerdefinierte Header aus Tool-Parametern](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` Tests |
| Sensible Parameter nicht annotieren | SOLLTE NICHT | [Tools: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` ist der einzige annotierte Wert |
| Headerwerte mit dem Body abgleichen; nicht erkannte `Mcp-Param-*` Header | MUSS | [Serververhalten für benutzerdefinierte Header](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` Tests |
| Den `Origin` Header validieren und einen ungültigen mit 403 zurückweisen | MUSS | [Sicherheit und Endpunkt](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin-Test |
| Die Token-Audience validieren; bei einem ungültigen oder abgelaufenen Token 401 zurückgeben | MUSS | [Token-Verarbeitung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Authentifizierungstests |
| Das Token des Clients nicht an eine Upstream-API weitergeben | DARF NICHT | [Sicherheitsüberlegungen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Test der Anbieteranmeldedaten |
| 403 zurückgeben mit `insufficient_scope`, `scope`, und `resource_metadata`, wobei alle erforderlichen Scopes in einer einzigen Challenge aufgeführt werden | SOLLTE | [Laufzeitfehler wegen unzureichender Scopes](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Scope-Tests |
| Scope-Hierarchien berücksichtigen | MUSS | [Step-up-Autorisierungsablauf](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` Test |
| Die Vereinigung der Scopes anfordern, höchstens einige Male erneut versuchen und die Versuche nachverfolgen | SOLLTE | [Step-up-Autorisierungsablauf](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Step-up-Tests |
| Ein vorhandenes `iss` vor dem Einlösen des Codes validieren | MUSS | [Validierung der Autorisierungsantwort](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC-9207-Tests |
| Sofern vorhanden, `traceparent`, `tracestate`, und `baggage` den W3C-Formaten folgen | MUSS | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Trace-Tests |
| Eine Anfrage aus einem unterbrochenen Stream mit einer neuen Anfrage-ID erneut senden | MUSS | [Changelog-Eintrag 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Tests für verworfene Antworten |
| Unbekannte Tools ablehnen, weitergeleitete Header auf eine Zulassungsliste setzen, Baggage filtern und einen Operationsschlüssel verwenden | Praxis | Dieses Lab | Alle Testgruppen |

## Die Prüfungen Azure API Management zuordnen (optional)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) skizziert dieselben Prüfungen als Azure-API-
Management-Richtlinie und folgt dabei
[Die APIM-Grenze konfigurieren](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Sie verwendet `validate-jwt` zur Authentifizierung, parst den Body mit
`preserveContent: true`, vergleicht `Mcp-Method`, `Mcp-Name`und
`Mcp-Param-Region` mit dem Body, prüft Scopes anhand des validierten Tokens und
leitet die Anfrage weiter mit `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` ist eine nicht getestete Wahloption. Sie wurde weder bereitgestellt noch ausgeführt. Teste
> sie in einer nicht produktiven API-Management-Instanz, bevor du dich darauf verlässt. Die
> Python- und TypeScript-Tests definieren das Referenzverhalten.

## SDK-Unterschiede, die auffallen werden

- **Ungültige Annotationen:** Python löst `InvalidSignature` aus, wenn du
  das Tool registrierst. TypeScript 2.4.0 protokolliert eine Warnung und registriert es trotzdem; daher prüft der
  TypeScript-Test den eigenen Annotationsscanner des Gateways.
- **Routingprüfungen:** Pythons `classify_inbound_request()` Prüfungen `Mcp-Name`.
  Das TypeScript-SDK hält seine Anwesenheits- und Namensprüfungen intern, daher
  `src/gateway.ts` führt sie selbst durch.
- **Challenge bei fehlendem Token:** Beide Lab-Gateways senden keinen Fehlercode, wenn das
  Token fehlt, wie in Abschnitt 3.1 von RFC 6750 empfohlen. Die
  eigene `requireBearerAuth` fügt hinzu `invalid_token`.
- **Topologie:** Python führt Gateway, Server und Anbieter als drei
  Loopback-Listener aus. TypeScript führt nur das Gateway auf Loopback aus und ruft
  Server und Anbieter innerhalb des Prozesses auf.

## Das Verhalten überprüfen

Python hat 44 Tests in `test_gateway.py`und TypeScript hat 27 Tests in
`test/gateway.test.ts`. Sie laufen offline und verwenden temporäre Loopback-Ports.

| Kriterium | Python-Test | TypeScript-Test |
| --- | --- | --- |
| Eine gültige Anfrage ohne `Mcp-Name` wird akzeptiert | `test_tools_list_without_mcp_name_passes` | „tools/list ohne Mcp-Name wird akzeptiert“ |
| `Mcp-Name` ist der URI unter `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Nicht portiert |
| Fehlender oder nicht übereinstimmender `Mcp-Method` wird mit 400 zurückgewiesen und `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | „fehlendes Mcp-Method wird mit 400 und -32020 zurückgewiesen“, „Mcp-Method, das nicht mit dem Body übereinstimmt, wird zurückgewiesen“ |
| Fehlender oder nicht übereinstimmender `Mcp-Name` wird zurückgewiesen und nicht weitergeleitet | `test_missing_mcp_name_on_tools_call_rejected` | „Mcp-Name, das nicht mit dem Body übereinstimmt, wird zurückgewiesen und nicht weitergeleitet“, „ein tools/Aufruf ohne Mcp-Name wird zurückgewiesen und nicht weitergeleitet“ |
| Die Protokollversion wird geprüft | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | „fehlende Protokollversion ergibt -32020 und eine ältere Version -32022“ |
| Wiederholte Header, `Origin`und GET werden zurückgewiesen | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | „ein wiederholter Routing-Header wird zurückgewiesen“ |
| Eine gültige `Mcp-Param-Region` Annotation wird gespiegelt und validiert | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | „das aufgeführte Schema enthält x-mcp-header und der SDK-Client spiegelt es“ |
| Eine ungültige Annotation wird zurückgewiesen | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | „gültige und ungültige x-mcp-header-Annotationen“ |
| Ein/Body-Widerspruch oder ein fehlender `Mcp-Param` Header wird zurückgewiesen | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | „ein Region-Header, der nicht mit dem Body übereinstimmt, wird zurückgewiesen und nicht weitergeleitet“, „ein fehlender Region-Header wird zurückgewiesen“ |
| Ein nicht erkannter `Mcp-Param` Header wird weitergeleitet und gewährt keine Berechtigungen | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Nicht portiert |
| Authentifizierung: fehlendes Token, Aussteller, Audience, Ablauf, Signatur | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | „ein fehlendes Token führt zu 401 mit Ressourcenmetadaten und ohne Fehlercode“, „ein Token vom falschen Aussteller führt zu 401, selbst wenn alle Scopes vorhanden sind“, „ein Token für eine andere Ressource führt zu 401“, „ein abgelaufenes Token führt zu 401“ |
| Autorisierung: Scopes, getrennt vom Aussteller | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | „Ein fehlender Scope führt zu 403 insufficient_scope mit dem anzufordernden Scope“ |
| Projizierte Header und `clientInfo` autorisieren nicht | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | „Projizierte Header autorisieren nicht: Die Header nennen ein zulässiges Tool, der Body ein anderes“, „Die Identität stammt aus dem Token, nicht aus clientInfo oder einem Header“ |
| Der Server überprüft die Scopes erneut | `test_server_rechecks_scope_when_gateway_bypassed` | „Der Server überprüft die Scopes erneut, wenn das Gateway umgangen wird“ |
| Step-up: Challenge, Einwilligung, Vereinigung, ein erneuter Versuch | `test_step_up_challenge_consent_union_and_single_retry` | „Challenge, Einwilligung, Vereinigung der Scopes und ein erneuter Versuch“ |
| Bei einer Ablehnung des Step-up bleiben bestehende Zugriffsrechte erhalten, und es gibt keine Schleife | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | „Bei einer Ablehnung bleiben bestehende Zugriffsrechte erhalten, und es gibt keine Schleife“ |
| Step-up-Wiederholungen sind begrenzt | `test_step_up_bounded_when_issuer_grants_subset` | „Wiederholungen sind begrenzt, wenn der Aussteller nur eine Teilmenge gewährt“ |
| RFC 9207 `iss` wird vor dem Codeaustausch überprüft | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | „RFC 9207: Ein falsches oder fehlendes iss verhindert den Tokenaustausch“ |
| Dieselbe Trace-ID und korrekte Parent-Verknüpfungen zum Provider | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | „Dieselbe Trace-ID, neue Span-IDs, tracestate bleibt erhalten, sensibles Baggage wird verworfen“ |
| `tracestate` bleibt erhalten, sensibles Baggage wird verworfen, das Benutzer-Token wird nicht weitergeleitet | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | „Dieselbe Trace-ID, neue Span-IDs, tracestate bleibt erhalten, sensibles Baggage wird verworfen“ |
| Ein fehlerhaftes `traceparent` startet einen neuen Trace | `test_malformed_traceparent_starts_new_trace_not_rejected` | „Ein fehlerhafter traceparent startet einen neuen Trace, statt den Aufruf fehlschlagen zu lassen“ |
| Verlorene Antwort: neue ID, derselbe Schlüssel, ein Seiteneffekt, kein `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | „Neue Request-ID, derselbe Operationsschlüssel, eine Buchung“ |
| Eine verlorene Antwort ohne verbleibenden Wiederholungsversuch löst `ResponseLost` aus | `test_fresh_key_retry_would_double_book` | „Eine verlorene Antwort wird als ResponseLost gemeldet, wenn keine Wiederholungsversuche mehr übrig sind“ |
| Mit einem neuen Schlüssel wird zweimal gebucht, und ein wiederverwendeter Schlüssel mit neuen Argumenten schlägt fehl | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Nicht portiert |
| Die dokumentierte Demo-Ausgabe stimmt überein | `test_documented_demo_output` | Nicht zutreffend |

## Was dieses Lab nicht abdeckt

- Einen echten Identitätsanbieter, Browser-Weiterleitungen, PKCE, die Erkennung des
  Autorisierungsservers, die Clientregistrierung und Refresh-Tokens.
- Ein OpenTelemetry-SDK und einen Exporter. Das Lab zeichnet Spans im Arbeitsspeicher auf, damit Tests
  diese überprüfen können.
- Antwort-Caching am Gateway. Prüfen Sie das `cacheScope` jedes Ergebnisses, bevor ein
  gemeinsam genutzter Zwischenserver es zwischenspeichert.
- Die Tasks-Erweiterung, Ratenbegrenzung und Schlüsselverwaltung für den Produktivbetrieb.

## Herkunft der Quellen

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers` und
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (weist ein ungültiges `x-mcp-header` bei der Registrierung zurück) und
  `src/mcp/client/auth/utils.py` (`union_scopes` und
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) und
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Die Muster des Labs orientieren sich an `02-Security/samples/cimd-dcr-auth` in diesem
  Repository, ohne es zu ändern.
- [Streamable-HTTP-Transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autorisierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  und dem [Änderungsprotokoll vom 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/) und
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Zurück zu den [Lektionen zu fortgeschrittenen Themen](../README.md#lessons-and-sample-projects).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->