# Wer hat dieses Token ausgestellt und für wen?

> Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jedes Zugriffstoken beantwortet zwei Fragen: Wer hat es ausgestellt und für wen ist es bestimmt? In
diesem Lab führst du drei Möglichkeiten aus, ein Token für einen MCP-Server zu erhalten, direkt nebeneinander
anhand lokaler Fixtures. Anschließend liest du bei jedem Token den Aussteller (`iss`), das Subjekt
(`sub`)und die Audience (`aud`)aus und beobachtest, wie die Server Token ablehnen, die
eine der beiden Fragen falsch beantworten.

Stell dir ein Bürogebäude vor. Ein **Besucherausweis** ist eine Delegierung durch einen Benutzer: Die Rezeption
stellt ihn für einen Gast und für ein Stockwerk aus, nachdem sich der Gast angemeldet hat. Ein **Lieferwagen-
ausweis** entspricht den Client-Anmeldedaten: Er lässt ein Fahrzeug hinein, aber niemand sitzt dahinter,
deshalb kann er kein Büro öffnen. Ein **Mitarbeiterausweis** von der Zentrale ausgestellt
ist Enterprise-Managed Authorization (EMA): Die Zentrale bürgt für den
Mitarbeiter, und die lokale Rezeption tauscht dieses Schreiben gegen einen Stockwerksausweis ein. Niemand
verwendet das Schreiben der Zentrale, um direkt eine Tür zu öffnen.

Das Lab behandelt zwei stabile Autorisierungserweiterungen, eine Änderung daran, wie Clients
Metadaten finden, und Prüfungen, die den Missbrauch von Tokens verhindern:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, stabil)
- [OAuth-Client-Anmeldedaten](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, stabil)
- [Erkennung des Autorisierungsservers](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  für Aussteller mit einem Pfad (SEP-2351)
- [Aktualisierungstokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  deren Ausstellung ein Autorisierungsserver ablehnen kann (SEP-2207)
- Prüfungen des Ausstellers in der Autorisierungsantwort
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), sowie Client-
  Anmeldedaten, die pro Aussteller gespeichert werden

> [!IMPORTANT]
> Alles hier ist ein Lehr-Fixture. Der Identitätsanbieter, die Autorisierungs-
> server und die MCP-Server sind Python-Objekte, die Tokens mit kurzlebigen
> ES256-Schlüsseln und einer festen Uhr signieren. Anfragen verlassen den Prozess nie. Übernimm die
> Fixtures nicht in die Produktion. Verwende stattdessen deinen Identitätsanbieter und das MCP SDK.

## Lernziele

- Die drei Abläufe darstellen: Delegierung durch einen Benutzer mit Autorisierungscode und PKCE,
  Maschine-zu-Maschine-Kommunikation (M2M) mit der Client-Credentials-Erweiterung sowie den EMA-
  Austausch einer Identitätsassertion gegen ein Zugriffstoken.
- Für jedes Token in jedem Ablauf Aussteller, Subjekt und Audience benennen und
  erklären, warum ID-Token, ID-JAG und Zugriffstoken drei
  verschiedene Audiences haben.
- Eine Dienstidentität mit einem Benutzer vergleichen, der über den Unternehmens-
  Identitätsanbieter (IdP).
- Erkennen, wenn ein Autorisierungsserver eine Erweiterung nicht bekannt gibt, und
  auf den grundlegenden Ablauf zurückgreifen oder sauber abbrechen.
- Die Metadaten-URLs für einen Aussteller mit Pfad in der von MCP vorgeschriebenen Reihenfolge bilden.
- Einen Autorisierungsserver verarbeiten, der die Ausstellung eines Aktualisierungstokens ablehnt,
  ohne mehr Zugriffsrechte anzufordern.
- Die drei Ausstellerprüfungen unterscheiden: Aussteller der Metadaten, Aussteller der Autorisierungsantwort
  und Aussteller des Zugriffstokens.
- Client-Anmeldedaten nach dem Aussteller des Autorisierungsservers speichern und in der
  empfohlenen Reihenfolge registrieren.

## Voraussetzungen

Lies die OAuth-Abschnitte von [MCP-Sicherheit](../../02-Security/README.md). Die
[Entra-ID-Lektion](../mcp-security-entra/README.md) und die
[OAuth-2.0-Demo](../mcp-oauth2-demo/README.md) zeigen einen echten Mandanten und einen Spring-
Autorisierungsserver. Dieses Lab benötigt keines von beiden.

| Sprache | Laufzeit | Fixierte SDK-Version | Anleitung |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-Lösung](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Keine; TypeScript `6.0.3` für den Build | [TypeScript-Lösung](solution/typescript/README.md) |
| HTTP | Beliebiger Markdown-Viewer | Keine | [Transkripte](#run-the-lab) |

Es werden keine Cloud-Ressourcen, Konten oder Netzwerkzugriffe benötigt. Die TypeScript-
Portierung führt den zentralen Vertrag mit denselben lokalen Ausstellern aus. Sie wiederholt nicht
alle Python-Tests; siehe die README-Datei.

Plane 60 bis 90 Minuten ein.

## Die Beteiligten kennenlernen

| Beteiligter | Kennung | Rolle |
| --- | --- | --- |
| Unternehmens-IdP | `https://idp.example.com` | Meldet Benutzer an und stellt ID-Token und ID-JAGs aus |
| MCP-Autorisierungsserver, Mandant 1 | `https://auth.example.com/tenant1` | Stellt Zugriffstoken für beide MCP-Server aus. Sein Aussteller enthält einen Pfad. |
| MCP-Autorisierungsserver, Mandant 2 | `https://auth.example.com/tenant2` | Wird nur verwendet, wenn der Notes-Server umzieht |
| MCP-Server A | `https://mcp.example.com/notes` | Notes-Tools: `list_my_notes`, `create_note`, `index_stats` |
| MCP-Server B | `https://mcp.example.com/reports` | Reports-Tool: `nightly_summary` |
| Benutzer | `00u-alice` (Finanzen), `00u-bob` (Vertrieb) | Die Unternehmensrichtlinie gewährt der Finanzabteilung Lese- und Schreibzugriff, dem Vertrieb nur Lesezugriff |

Die Clients sind `notes-desktop` (eine Desktop-App, bei der sich ein Benutzer anmeldet),
`notes-agent` (ein KI-Agent, für den der Unternehmens-IdP bürgt), sowie zwei Dienste
ohne Benutzer: `notes-indexer` und `nightly-report-bot`.

## Drei Möglichkeiten, ein Zugriffstoken zu erhalten

### Delegierung durch einen Benutzer mit Autorisierungscode und PKCE

Dies ist der grundlegende MCP-Ablauf. Alice verwendet eine Desktop-App. Die App leitet ihren Browser
mit einer PKCE-Challenge an den MCP-Autorisierungsserver weiter
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) und einem `resource`
Parameter ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) der den
MCP-Server benennt. Das zurückgegebene Zugriffstoken bezieht sich auf Alice und ist für genau diesen
Server bestimmt.

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

Wenn `create_note` zurückgibt `403 insufficient_scope`, führt die App den
[Step-up-Ablauf](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
aus und fordert die Vereinigung der zuvor angeforderten Berechtigungen und derjenigen an, die die Challenge
benennt (SEP-2350). Siehe [Transkript 01](transcripts/01-user-delegation.md).

### Maschine-zu-Maschine-Kommunikation mit der Client-Credentials-Erweiterung

Ein nächtlicher Job hat keinen Benutzer. Er weist seine eigene Identität mit einer signierten Client-
Assertion ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) nach und verwendet
den `client_credentials` Grant. Es gibt weder einen Browser noch einen Einwilligungsbildschirm.

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

Siehe [Transkript 02](transcripts/02-client-credentials.md). Es zeigt außerdem
`notes-indexer`, einen zweiten Dienst, der sich mit einem Client-Secret authentifiziert.

### Unternehmensverwaltete Autorisierung

Alice hat sich bereits über den IdP ihres Unternehmens bei einem KI-Agenten angemeldet, deshalb besitzt der Agent
ihr ID-Token. Der Agent bittet den IdP, dieses ID-Token gegen ein
Identity Assertion JWT Authorization Grant ((ID-JAG)) mithilfe des Token-Austauschs
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))einzutauschen. Dann übermittelt er
den ID-JAG mit dem JWT-Bearer-Grant an den MCP-Autorisierungsserver. Alice sieht
keinen Einwilligungsbildschirm, und die Richtlinie des IdP bestimmt, was der Agent tun darf.

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

Siehe [Transkript 03](transcripts/03-enterprise-managed-authorization.md). Seine
letzte Anfrage sendet den ID-JAG direkt an den MCP-Server, der ihn ablehnt.

## Aussteller und Audience jedes Tokens lesen

### Aussteller und Audiences beim ID-JAG-Austausch

Drei Tokens, zwei Aussteller, drei Audiences. Jedes Token ist nur für den
nächsten Hop gültig. Die Bezeichnungen entsprechen den tatsächlichen Claim-Werten des Fixtures, und ein Test
vergleicht sie mit den Tokens auf der Leitung.

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- Das **ID-Token**'hat als Audience den SSO-Client (`notes-agent-sso`). Es beweist, dass
  Alice sich beim Agenten angemeldet hat. Es ist sonst nirgendwo gültig.
- Der **ID-JAG**'hat als Audience den Aussteller des MCP-Autorisierungsservers. Die EMA-
  Spezifikation besagt, dass der Token-Austausch `audience` "**MUSS** der Aussteller-
  Bezeichner des Resource Authorization Server sein“; und der `resource`, falls gesetzt,
  "**MUSS** die Resource Identifier des MCP Server sein“
  ([EMA, Abschnitt 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Das **Zugriffstoken**'hat als Audience den MCP-Server. Der Autorisierungsserver
  "**MUSS**" es „auf den MCP Server beschränken, der durch den `resource` Claim
  im ID-JAG“ identifiziert wird (EMA, Abschnitt 5.1).

Der MCP-Server akzeptiert nur `at+jwt` Tokens
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) von seinem eigenen
Autorisierungsserver, mit sich selbst als Audience. Deshalb akzeptiert er niemals
einen ID-JAG, obwohl Alice bei beiden das Subjekt ist.

### Aussteller und Audiences im Client-Credentials-Vertrag

Bei M2M stellt der Client seine eigene Assertion aus, und es gibt nirgends einen Benutzer.

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

Die Client-Credentials-Erweiterung legt fest, dass die Assertion die Werte `iss` und `sub` haben muss, die dem
Client-ID entsprechen; ihr `aud` ist der Ausstellerbezeichner des Autorisierungsservers, und zwar „
als einziger Wert“, nicht die URL des Token-Endpunkts
([OAuth-Client-Anmeldedaten](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Das Fixture lehnt eine Assertion ab, die an den Token-Endpunkt adressiert ist, und
lehnt eine wiederverwendete Assertion ab.

### Jedes Token im Lab

| Token | Aussteller (`iss`) | Subjekt (`sub`) | Audience (`aud`) | Handelt für | Geprüft von |
| --- | --- | --- | --- | --- | --- |
| Zugriffstoken für Benutzerdelegierung | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, vermittelt durch `notes-desktop` | MCP-Server A |
| Client-Assertion | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Niemand. Sie weist die Identität des Clients nach. | MCP-Autorisierungsserver |
| Zugriffstoken für Client-Anmeldedaten | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Der Dienst selbst | MCP-Server B |
| ID-Token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, die sich beim Agenten anmeldet | Der Agent |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, vermittelt durch `notes-agent` | MCP-Autorisierungsserver |
| EMA-Zugriffstoken | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, vermittelt durch `notes-agent` | MCP-Server A |

Ein Token für Server B wird von Server A abgelehnt; ebenso ein Token, das beide
Server als Audience hat, ein Token von Mandant 2, ein Token mit dem Root-Aussteller
`https://auth.example.com`und ein abgelaufenes Token. Jedes wird
`401 invalid_token`.

## Dienstidentität oder Benutzerdelegierung

Beide Erweiterungen überspringen den Browser und sind daher leicht zu verwechseln. Der Unterschied liegt darin,
auf wen sich das Token bezieht. Hier verwendet `notes-indexer` Client-Anmeldedaten und
`notes-agent` EMA für denselben Notes-Server.

| Frage | Client-Anmeldedaten (Dienstidentität) | Unternehmensverwaltete Autorisierung (Benutzerdelegierung) |
| --- | --- | --- |
| Erweiterung | `io.modelcontextprotocol/oauth-client-credentials` (Stabil) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stabil) |
| Wer startet den Ablauf? | Ein geplanter Job, ohne anwesenden Benutzer | Alice über einen KI-Agenten, bei dem sie sich angemeldet hat |
| Wer bürgt für den Aufrufer? | Der Client selbst, mit einem Secret oder einer signierten Assertion | Der Unternehmens-IdP, mit einem ID-JAG über Alice |
| Grant beim MCP-Autorisierungsserver | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Browser-Weiterleitung | Keine | Keine. Der Agent ruft den Autorisierungsendpunkt des MCP-Autorisierungsservers nie auf. |
| Zugriffstoken `sub` | `notes-indexer`, der Client | `00u-alice`, der Benutzer |
| Zugriffstoken `client_id` | `notes-indexer` | `notes-agent` |
| Zugriffstoken `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Wer begrenzt die Scopes? | Die Berechtigung des Autorisierungsservers für diesen Client (`notes:read`) | Die IdP-Richtlinie für die Benutzergruppe, dann der Autorisierungsserver |
| `list_my_notes` (handelt für einen Benutzer) | 403 `user_delegation_required` | 200, handelt im Namen von `00u-alice` |
| `index_stats` (Dienst-Tool) | 200, kein Benutzer: Der Dienst handelt als solcher | 200, im Auftrag von `00u-alice` |
| Aktualisierungstoken | Keine. Fordere mit denselben Zugangsdaten ein neues Token an. | Keine. Fordere eine neue ID-JAG vom IdP an. |

Ein Client-Credentials-Token hat `sub` gleich `client_id`. Der Notes-Server
behandelt das als „kein Benutzer“ und verweigert Tools, die im Auftrag eines Benutzers handeln. Das ist eine Server
richtlinie in diesem Labor, keine Regel der Erweiterung. Dein Server entscheidet, welche
Tools ein Dienst aufrufen darf. Lass niemals zu, dass eine zufällig mit dem Subjekt eines Benutzers übereinstimmende Client-ID als dieser Benutzer handelt; der Autorisierungsserver in diesem Labor weigert sich, einen solchen Client zu
registrieren.
Die Richtlinie funktioniert über EMA genauso. Bob arbeitet im Vertrieb, deshalb gibt ihm der IdP nur

Lesezugriff. Wenn
`notes:read` nach `create_note` fragt, schreitet der Agent `notes:write`ein, der IdP gewährt weiterhin nur Lesezugriff und der Agent bricht mit
ab, statt es erneut zu versuchen.
`403 insufficient_scope` Die Erweiterung aushandeln und bei fehlender Unterstützung zurückfallen

## Erweiterungen sind Opt-in: „Erweiterungen sind Opt-in und standardmäßig nie aktiv“

EMA
([Jede Seite gibt an, was sie unterstützt:](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Der Client führt die Erweiterung in jedem Request im

- auf. Die
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`Transkripte zeigen sie in jedem
  Für EMA prüft der Client in den Metadaten des MCP-Autorisierungsservers auf `tools/call`.
- im
  `urn:ietf:params:oauth:grant-profile:id-jag` Abschnitt 6 von EMA
  `authorization_grant_profiles_supported` (und in den Metadaten des IdP auf)Bei Client Credentials führt der Autorisierungsserver
  in `urn:ietf:params:oauth:token-type:id-jag` auf. Ein MCP-Server kann die Erweiterung außerdem in seinen
  `identity_chaining_requested_token_types_supported`.
- Fähigkeiten ankündigen; die Erweiterung bezeichnet dies als optional, aber `client_credentials`
  empfehlenswert. `grant_types_supported`Wenn eine Seite eine Erweiterung nicht unterstützt, muss „die unterstützende Seite entweder auf das Verhalten des Kernprotokolls zurückfallen oder den Request mit einem geeigneten Fehler ablehnen, wenn die Erweiterung verpflichtend ist“
  Graceful Degradation `server/discover` Das Labor testet beide Ergebnisse:
  Situation

Aktion des Clients
Zugriff gewährt
Der Autorisierungsserver kündigt das ID-JAG-Profil nicht an, und der Agent verfügt über einen Rückfallmechanismus
([Verwendet den OAuth-Autorisierungscode-Ablauf. Der IdP wird nie aufgerufen.](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Dasselbe

| wie angefordert worden wäre | Das Gleiche, aber der Agent benötigt EMA | Löst |
| --- | --- | --- |
| aus, bevor irgendein Token-Request gesendet wird | Nichts | Der Autorisierungsserver unterstützt `notes:read` nicht |
| Löst | aus. Es werden keine Zugangsdaten gesendet. `ExtensionUnavailable` Nichts | Der MCP-Server kündigt die Client-Credentials-Erweiterung nicht an |
| Funktioniert trotzdem: Die Metadaten des Autorisierungsservers bestimmen nur `client_credentials` | den Zugriff `ExtensionUnavailable`Ein Rückfall bedeutet niemals, nach mehr zu fragen. Der zurückfallende Client fordert die | vom MCP-Server angegebenen Scopes an, nicht alles, was die Erweiterung möglicherweise erlaubt hätte. Siehe |
| Transkript 04 | Die Metadaten eines Issuers mit Pfad ermitteln | `reports:read` Der Issuer von Tenant 1 hat einen Pfad: |

. Es gibt zwei
Möglichkeiten, einen
[Namen in eine URL wie diese einzufügen:](transcripts/04-extension-not-advertised.md).

## Einfügen in den Pfad

setzt den wohlbekannten Namen zwischen Host und Pfad. `https://auth.example.com/tenant1`Anhängen an den Pfad
fügt den wohlbekannten Namen nach dem Pfad hinzu. `/.well-known/` Für Issuer-URLs mit Pfadkomponenten „müssen Clients die Endpunkte in der folgenden Reihenfolge ausprobieren“

- **Autorisierungsserver-Erkennung** SEP-2351
- **OAuth-2.0-Metadaten des Autorisierungsservers mit Einfügen in den Pfad:** OpenID-Connect-Erkennung mit Einfügen in den Pfad:

OpenID-Connect-Erkennung mit Anhängen an den Pfad: **Für einen Issuer ohne Pfad, wie den IdP, probiert der Client zuerst** und danach
am Root-Pfad aus.
([Das Test-Fixture kann die Metadaten von Tenant 1 unter allen drei URLs bereitstellen. Außerdem](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
stellt es am Root-Pfad des Hosts einen Köder bereit, der den Issuer):

1. angibt und einen
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Scope anbietet. Der Client verwendet den ersten
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Treffer, fordert die Root-URL nie an und lehnt jedes Dokument ab, dessen
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

nicht exakt mit
`/.well-known/oauth-authorization-server` dem abgefragten Issuer übereinstimmt. Die Spezifikation besagt, dass der Client die Metadaten „NICHT VERWENDEN DARF“, wenn die Issuer voneinander abweichen. Das MCP Python SDK erstellt dieselbe
`/.well-known/openid-configuration` Liste, und ein Test vergleicht die beiden. Siehe

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

Transkript 05
, bei dem die ersten beiden `https://auth.example.com`
URLs `notes:admin` zurückgeben `200`Verlass dich nicht auf ein Aktualisierungstoken
Die `issuer` Regeln für Aktualisierungstoken
in SEP-2207
erteilen Clients eine Berechtigung, sind aber keine Garantie. Ein Client **DARF** „hinzufügen
zum
[Parameter“, wenn der Autorisierungsserver](transcripts/05-pathful-issuer-discovery.md)es in
aufführt, und er „DARF NICHT `404`.

## davon ausgehen, dass Aktualisierungstoken ausgegeben werden; der AS behält sich die Entscheidung vor“. MCP-Server

SOLLTEN NICHT [in ihren Metadaten geschützter Ressourcen aufführen.](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(Tenant 1 führt) und den "**Grant auf, aber in diesem** Szenario stellt er keines aus. Er gewährt
`offline_access` und lässt `scope` weg.
Der Client versucht es nicht erneut mit zusätzlichen Scopes und sendet keinen Aktualisierungs-Request, für den er kein Token hat. Wenn das Zugriffstoken abläuft, autorisiert er sich erneut `scopes_supported`mit exakt denselben Scopes, die er beim ersten Mal angefordert hat. Siehe "**Transkript 06** Zwei zusammenhängende Regeln gelten überall im Labor:
Eine Aktualisierung erweitert niemals den Scope. Ein Aktualisierungs-Request, der mehr als die ursprüngliche Genehmigung anfordert, erhält "**RFC 6749 Abschnitt 6**" Ein Aktualisierungstoken kann nicht zu einer anderen Ressource wechseln, und jedes rotierte Aktualisierungstoken ist nur einmal gültig. Mehr Scope bedeutet immer, den Benutzer erneut zu fragen.
`offline_access` EMA-Zugriffstoken werden ohne Aktualisierungstoken ausgegeben. Der Autorisierungsserver „SOLLTE für ein ID-JAG kein Aktualisierungstoken zurückgeben“, und der Client erhält ein neues

ID-JAG, wenn das Zugriffstoken abläuft `offline_access` Abschnitt 4.4.3 von ID-JAG `refresh_token` Drei verschiedene Issuer prüfen
„Issuer“ kommt in drei separaten Prüfungen vor, und jede verhindert einen anderen `notes:read` Angriff:
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

Prüfung
Vergleich
Mit
[Regel](transcripts/06-refresh-token-declined.md).

Bei Abweichung

- Issuer der Metadaten
  in `invalid_scope`
  ([dem Metadatendokument](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  Der Issuer, aus dem du die URL gebildet hast
  RFC 8414 Abschnitt 3.3
- Die Metadaten nicht verwenden
  Issuer in der Autorisierungsantwort
  in
  ([der Umleitung zurück zu deiner App](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Der Issuer, zu dem du den Benutzer geschickt hast

RFC 9207 Abschnitt 2.4
Den Code nicht einlösen und den Fehler nicht anzeigen

| Issuer des Zugriffstokens | Claim im Token | Der eigene Autorisierungsserver des MCP-Servers | RFC 9068 Abschnitt 4 | Die zweite Prüfung verhindert einen Mix-up-Angriff, bei dem ein böswilliger Autorisierungsserver |
| --- | --- | --- | --- | --- |
| deine App dazu bringt, ihm den Code eines anderen Servers zu senden. MCP-Clients | `issuer` MÜSSEN | die Validierung gemäß RFC 9207 Abschnitt 2.4 anwenden, bevor sie den | [Autorisierungscode an irgendeinen Token-Endpunkt übermitteln“, und sie vergleichen mit einem einfachen Zeichenfolgenvergleich, ohne Berücksichtigung der Groß-/Kleinschreibung oder Normalisierung nachgestellter Schrägstriche](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Validierung der Autorisierungsantwort |
| In der Antwort | `iss` Aktion des Clients | Vorhanden | [Mit dem gespeicherten Issuer vergleichen](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Nicht vorhanden |
| Antwort ablehnen | `iss` oder nicht vorhanden | Vorhanden | [Mit dem gespeicherten Issuer vergleichen](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

oder nicht vorhanden
Nicht vorhanden "**Fortfahren**
Die Tests des Labors prüfen jede Tabellenzeile mit dem MCP Python SDK und kontrollieren, dass eine Abweichung den
Client vor jedem Token-Request anhält. Das TypeScript-Beispiel in
MCP-Sicherheit
([enthält dieselben](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` Prüfungen in | „Eine Abweichung des Issuers muss vor dem Tokenaustausch zum Abbruch führen“. |
| --- | --- | --- |
| `true` | Das Subjekt eines Tokens verrät nicht, wer es ausgestellt hat. Sowohl das ID-JAG als auch das Zugriffstoken beziehen sich auf | . Prüfe immer |
| `true` | und | gemeinsam und vertraue nur Issuern, die du konfiguriert hast. |
| `false` Einmal pro Autorisierungsserver registrieren | Clients, die alle Optionen unterstützen, | SOLLTEN |
| `false` sich in dieser Reihenfolge registrieren | Vorab registrierte Clientinformationen für diesen Autorisierungsserver. | Ein Client-ID-Metadatendokument |

CIMD
`validate_authorization_response_iss`, wenn der Autorisierungsserver
Dynamische Clientregistrierung
[DCR](../../02-Security/samples/cimd-dcr-auth/README.md) festlegt; diese ist veraltet und wird aus Gründen der
Abwärtskompatibilität beibehalten.
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
Den Benutzer fragen.

> [!WARNING]
> Zugangsdaten gehören zu dem Autorisierungsserver, der sie ausgestellt hat. Clients
> MÜSSEN `00u-alice`diese Zugangsdaten dem spezifischen Autorisierungsserver zuordnen, der sie ausgestellt hat, und sie anhand des `iss`, `aud`Identifiers des Autorisierungsservers `typ`
> speichern, und sie „DÜRFEN NICHT Zugangsdaten eines anderen Autorisierungsservers wiederverwenden“

## dieselbe Seite, Bindung an den Autorisierungsserver

In "**Transkript 07**" wechselt der Notes-Server
([von Tenant 1 zu Tenant 2. Drei Desktop-Clients besitzen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. von Tenant 1 ausgestellte Zugangsdaten, daher sendet keiner sie an Tenant 2:
2. Der CIMD-Client verwendet seine HTTPS-Client-ID, die bei jedem Autorisierungsserver funktioniert, der CIMD unterstützt. Er ruft den Registrierungsendpunkt nie auf. (Ein DCR-Client, der)weglässt, wird abgelehnt, weil OIDC
   `client_id_metadata_document_supported`.
3. es als (behandelt und eine)App keine Loopback-Umleitungs-URI verwenden kann. DCR-
   Clients
4. MÜSSEN

eine geeignete
"**angeben.** Ein DCR-Client, der
sendet, ist erfolgreich und speichert die `issuer` neue Client-ID unter dem Issuer von Tenant 2.
"**Auch DCR kann keine Dienstidentität erstellen. Der Autorisierungsserver in diesem** Labor registriert nur öffentliche Clients mit dem
(und).

Grants, und ein CIMD-Dokument kann sich nicht selbst [erteilen.](transcripts/07-client-registration.md)Request-Metadaten senden, die der Server überprüfen kann
Jeder MCP-Request in den Transkripten enthält `notes-desktop`,
und

- Header zusammen mit dem JSON-RPC-Body
  Streamable HTTP
- Der MCP-Server des Test-Fixtures prüft das Token und lehnt anschließend einen Request ab, dessen Header `application_type` nicht mit seinem Body übereinstimmen: mit HTTP
  und einem JSON-RPC-Fehler `web` , bevor er `web` ein Tool ausführt. Der
  Client sendet außerdem seine Protokollversion und Clientinformationen in "**jedem** Request, da keine Sitzung diese Informationen speichert. `application_type`".
- Das Labor ausführen `application_type: "native"` Folge der
  Python-Lösung

zur Einrichtung und führe dann die
Demo aus `authorization_code` Die Demo führt acht Szenarien aus und gibt einen JSON-Bericht aus. Die eingecheckten HTTP-
`refresh_token` Transkripte zeigen dieselben Requests auf der Leitung:
`client_credentials`.

## Transkript

Worauf zu achten ist `Mcp-Method` 01 Benutzerdelegierung `Mcp-Name`
PKCE,
([in der Umleitung, Step-up zu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
02 Client Credentials
Client Assertion, `400` entspricht `-32020`03 Unternehmensverwaltete Autorisierung
Tokenaustausch
, JWT-Bearer-Grant, ID-JAG vom MCP-Server abgelehnt `_meta` 04 Erweiterung nicht angekündigt
Kein Request an den IdP, Rückfall auf den Autorisierungscode-Ablauf

## 05 Erkennung eines Issuers mit Pfad

Zwei [Antworten, dann Metadaten unter der dritten URL](solution/python/README.md) 06
07 `solution/python`:

```powershell
python -W error demo.py
```

08
09

| 10 | 11 |
| --- | --- |
| [12](transcripts/01-user-delegation.md) | 13 `resource`, `iss` 14 `notes:read notes:write` |
| [15](transcripts/02-client-credentials.md) | 16 `sub` 17 `client_id`, `403 user_delegation_required` |
| [18](transcripts/03-enterprise-managed-authorization.md) | 19 `audience`20 |
| [21](transcripts/04-extension-not-advertised.md) | 22 |
| [23](transcripts/05-pathful-issuer-discovery.md) | 24 `404` 25 |
| [06 Refresh-Token abgelehnt](transcripts/06-refresh-token-declined.md) | `offline_access` angefordert, `notes:read` gewährt, erneute Autorisierung |
| [07 Clientregistrierung](transcripts/07-client-registration.md) | CIMD, eine abgelehnte DCR-Anfrage, dann `application_type` `native` |

### Erwartete Ausgabe

Der Bericht ist hier gekürzt: Einige Schlüssel wurden ausgelassen, und jeder angezeigte Wert
stimmt exakt mit der Demo überein. Ein Test vergleicht diesen Block mit `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## Verhalten überprüfen

Führe in `solution/python`Folgendes aus:

```powershell
python -W error -m pytest -q
```

Es werden 33 bestandene Tests erwartet. Jeder Test endet mit einer Prüfung, die das Anforderungsprotokoll
ausliest, jedes ausgestellte oder akzeptierte Token überprüft und es mit den
aus der Konfiguration übernommenen Beschränkungen abgleicht: den von jedem MCP-Server definierten Scopes, den Kontingenten jedes
Dienstes und den IdP-Richtlinien jeder Gruppe. Ein Refresh wird außerdem mit der Berechtigung geprüft, aus der er hervorgegangen ist.
So kann kein Test bestehen, während ein Ablauf unbemerkt den Zugriff
ausweitet, und ein Meta-Test beweist, dass die Prüfung jede Art von Ausweitung erkennt.

| Kriterium | Test |
| --- | --- |
| Aussteller und Zielgruppen im ID-JAG-Austauschdiagramm stimmen mit echten Tokens überein | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Aussteller und Zielgruppen im Diagramm zum Client-Credentials-Vertrag stimmen mit echten Tokens überein | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Die Tabelle zu Dienstidentität und Benutzerdeligation stimmt mit den Fixtures überein | `test_c2_service_identity_versus_user_delegation_table` |
| Nur lokale Metadaten, Sockets deaktiviert | `test_c3_all_metadata_comes_from_local_fixtures` |
| Issuer mit Pfad: Einfügen, dann Anhängen, in der Reihenfolge von SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Der Autorisierungsserver lehnt ein Refresh-Token ab, und der Client autorisiert sich mit denselben Scopes erneut | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Benutzerdeligation mit PKCE und `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Drei verschiedene Zielgruppen, und der MCP-Server akzeptiert niemals ein ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Ein Token mit falscher Zielgruppe wird abgelehnt | `test_wrong_audience_token_rejected` |
| Fallback, wenn EMA nicht angekündigt wird | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Client Credentials nicht unterstützt | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` Eine Abweichung wird vor der Token-Anfrage abgelehnt | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Drei separate Issuer-Prüfungen | `test_three_issuer_checks_are_distinct` |
| Ein Refresh erweitert niemals den Scope | `test_refresh_never_broadens_scope` |
| EMA erneuert mit einem neuen ID-JAG, nicht mit einem Refresh-Token | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Der Autorisierungsserver lehnt fehlerhafte ID-JAGs ab: falscher `aud`, `resource`, `client_id`, `typ`, oder Signaturschlüssel, abgelaufen, kein Subject oder ein Scope, der über das ID-JAG hinausgeht | `test_as_rejects_id_jag_claim_violations` |
| Der IdP wendet Gruppenrichtlinien und Zielgruppenregeln beim Tokenaustausch an | `test_idp_enforces_policy_on_token_exchange` |
| Client Credentials bleiben innerhalb des Kontingents jedes Dienstes | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Beide Token-Endpunkte lehnen mehrere Client-Authentifizierungsmethoden mit HTTP 400 ab `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` und `Mcp-Name` müssen mit dem Body übereinstimmen | `test_mcp_request_headers_must_match_body` |
| Nach Issuer zugeordnete Anmeldedaten | `test_credentials_keyed_by_issuer_after_server_moves` |
| Registrierungsreihenfolge, CIMD und DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Die Provider des MCP-Python-SDK funktionieren mit den Fixtures | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Die Prüfung erkennt eine Ausweitung | `test_audit_detects_each_kind_of_broadening` |
| Die Transkripte und diese README stimmen mit den Fixtures überein | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Der [TypeScript-Port](solution/typescript/README.md) führt Tests mit derselben Prüfung aus. Führe in
derselben Prüfung. Führe in `solution/typescript`Folgendes aus `npm ci`, `npm run build`sowie
`npm test`. Sie decken die drei Zielgruppen, die Ablehnung der falschen Zielgruppe, den
Fallback und dessen sauberes Fehlschlagen, die RFC-9207-Abweichung, das abgelehnte `iss` Refresh-Token, Discovery mit Pfad und nach Issuer zugeordnete Anmeldedaten ab.
Refresh-Token, Discovery mit Pfad und nach Issuer zugeordnete Anmeldedaten ab.

## Mit einem echten Mandanten ausprobieren

Um das Lab mit einem echten Identitätsanbieter zu wiederholen, prüfe zuerst dessen veröffentlichte
Metadaten. Suche nach `authorization_grant_profiles_supported` auf dem MCP-
Autorisierungsserver und `identity_chaining_requested_token_types_supported`
beim IdP. Fehlt eines davon, unterstützt der Provider EMA nicht und dein
Client sollte wie in Transkript 04 auf den Fallback zurückgreifen. Vergleiche dann die dekodierten Tokens
mit der Tabelle in [Jedes Token im Lab](#every-token-in-the-lab).

> [!NOTE]
> Dieses Lab wurde nicht mit Microsoft Entra ID, Okta oder einem anderen
> gehosteten IdP durchgeführt. Ob ein bestimmter Provider ID-JAGs ausstellt und mit welchen Claims, ist
> **NICHT VERIFIZIERT** hier. Die [Lektion zu Entra ID](../mcp-security-entra/README.md)
> zeigt eine funktionierende Benutzerdeligation mit einem echten Mandanten.

## Was dieses Lab nicht verifiziert

Diese Punkte lagen außerhalb der durchgeführten Tests und sind jeweils als **NICHT VERIFIZIERT**:

- gekennzeichnet. Verhalten echter Identitätsanbieter, einschließlich Microsoft Entra ID und Okta.
- Echte Netzwerkanbindung und TLS. Alle Anfragen sind Funktionsaufrufe innerhalb des Prozesses.
- Teile des Python-Labs, die der TypeScript-Port nicht wiederholt, etwa
  die SDK-Provider-Tests sowie die CIMD- und DCR-Registrierung. Sie sind in der README aufgeführt.
- Markdown-Linting und Mermaid-Rendering dieser README.
- Vollständige MCP-Server-Konformität. Der Fixture-Server beantwortet `tools/call` nur
  Sein capabilities-Objekt entspricht dem, was ein `server/discover` Ergebnis enthalten würde,
  aber er stellt die Methode `server/discover` nicht bereit.
- SAML-Assertions oder IdP-Refresh-Tokens als Subject des Tokenaustauschs.
- Produktives Schlüsselmanagement. Die Fixtures erzeugen beim Start kurzlebige Schlüssel.

## Bezug zu anderen Lektionen

- [MCP-Sicherheit](../../02-Security/README.md) führt OAuth für MCP ein und enthält ein
  TypeScript-Beispiel für CIMD und DCR.
- [Entra ID](../mcp-security-entra/README.md) stellt generische Entra-Zugriffstokens für die Benutzerdeligation
  aus. Der ID-JAG-Austausch wird nicht gezeigt.
- [OAuth-2.0-Demo](../mcp-oauth2-demo/README.md) führt einen Spring-Autorisierungsserver
  mit `client_credentials`aus. Sie entstand vor dem Vertrag der Client-Credentials-Erweiterung, etwa der Audience der Client-Assertion.
  Erweiterung, etwa der Audience der Client-Assertion.

## Herkunft der Quellen

Am 2026-12-03 anhand der unten veröffentlichten Seiten geprüft. Beide Autorisierungserweiterungen
sind als **Stabil** in der
[Übersicht der Erweiterungen](https://modelcontextprotocol.io/extensions/overview).

### Normative Quellen

| Thema | Quelle | Status |
| --- | --- | --- |
| EMA: Tokenaustausch `audience` und `resource` (MUSS), Audience des Zugriffstokens (MUSS), Discovery über `authorization_grant_profiles_supported` | [EMA-Übersicht](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA-Spezifikation 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) Abschnitte 4, 5.1, 6 | SEP-990, stabil |
| ID-JAG-Format, `typ` `oauth-id-jag+jwt`, kein Refresh-Token (SOLLTE NICHT), IdP-Metadaten | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) Abschnitte 4.4.1, 4.4.3, 7 | IETF-Internet-Draft |
| Client Credentials: Assertion `iss`, `sub`, und `aud` (nur Issuer), Client-Fähigkeit in `_meta`, optionale Serverankündigung | [OAuth-Client-Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [Spezifikation 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, stabil |
| Erweiterungen sind optional; bei Nichtunterstützung auf Fallback zurückgreifen oder ablehnen | [Übersicht der Erweiterungen](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Aktuell |
| Discovery-Reihenfolge für Issuer mit Pfad (MUSS), exakter Metadaten-Issuer (MUSS) | [Discovery des Autorisierungsservers](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (KANN), kein Refresh-Token vorausgesetzt (DARF NICHT), nicht in den Ressourcenmetadaten (SOLLTE NICHT) | [Refresh-Tokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Step-up fordert die Vereinigung der Scopes an | [Step-up-Autorisierungsablauf](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Validierung der Autorisierungsantwort `iss` Validierung (MUSS), keine Normalisierung (DARF NICHT) | [Validierung der Autorisierungsantwort](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Registrierungsreihenfolge (SOLLTE), `application_type` (MUSS), nach Issuer zugeordnete Anmeldedaten (MUSS) | [Clientregistrierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR veraltet |
| Refresh darf den Scope nicht erweitern | [RFC 6749, Abschnitt 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Metadaten-URLs und Issuer stimmen überein | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) Abschnitte 3.1 und 3.3 | RFC |
| Zugriffstoken `typ` `at+jwt` und `iss` und `aud` Prüfungen | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) Abschnitt 4 | RFC |
| Tokenaustausch, JWT-Bearer-Grant und Client-Assertions, PKCE, Ressourcenindikatoren, Metadaten geschützter Ressourcen | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Praxis im Lab, keine Spezifikation

- Der `user_delegation_required` Fehler und die Regel, dass Dienst-Tokens keine Benutzertools
  aufrufen dürfen, sind Richtlinien dieses Lab-Servers.
- Die Gruppenrichtlinie des IdP, die Scope-Kontingente pro Dienst und die
  Entscheidung des Autorisierungsservers, `offline_access` wegzulassen, sind Fixture-Einstellungen.
- Nach einem abgelehnten Refresh-Token mit denselben Scopes erneut zu autorisieren, ist eine sichere
  Vorgehensweise, die sich aus dem obigen DARF NICHT ergibt. Die Spezifikation schreibt nicht vor,
  was der Client anschließend tut.
- Eine Client-ID abzulehnen, die mit einem Benutzer-Subject übereinstimmt, wiederverwendete
  Assertions abzulehnen und die Gültigkeitsdauer einer Assertion auf 300 Sekunden zu begrenzen, sind Härtungsmaßnahmen.
  Assertionen abzulehnen und die Gültigkeitsdauer einer Assertion auf 300 Sekunden zu begrenzen, sind Härtungsmaßnahmen.
- `X-Fixture-User` steht stellvertretend für eine Browsersitzung. Echte Autorisierungsserver
  verwenden Cookies und eine Anmeldeseite.

Zurück zu [Erweiterte Themen](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->