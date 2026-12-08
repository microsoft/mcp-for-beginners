# Wer hat dieses Token ausgestellt und für wen?

> Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jedes Zugriffstoken beantwortet zwei Fragen: Wer hat es ausgestellt und für wen ist es bestimmt? In
diesem Lab führen Sie drei Verfahren zum Abrufen eines Tokens für einen MCP-Server nebeneinander
mit lokalen Testumgebungen aus. Anschließend lesen Sie für jedes Token den Issuer (`iss`), den Subject
(`sub`)und die Audience (`aud`)aus und beobachten, wie die Server Tokens ablehnen, die
eine der beiden Fragen falsch beantworten.

Stellen Sie sich ein Bürogebäude vor. Ein **Besucherausweis** steht für die Benutzerdelegierung: Der Empfang
stellt ihn nach der Anmeldung für einen Gast und eine Etage aus. Eine **Zufahrtsgenehmigung für
Lieferwagen** steht für Client Credentials: Sie lässt ein Fahrzeug hinein, aber dahinter steht
keine Person, sodass sie keine Bürotür öffnen kann. Ein **Mitarbeiterausweis** der
Zentrale steht für Enterprise-Managed Authorization (EMA): Die Zentrale bürgt für den
Mitarbeiter, und der örtliche Empfang tauscht dieses Schreiben gegen einen Etagen-Ausweis. Niemand
verwendet das Schreiben der Zentrale, um direkt eine Tür zu öffnen.

Das Lab behandelt zwei stabile Autorisierungserweiterungen, eine Änderung bei der
Metadatensuche durch Clients und die Prüfungen gegen den Missbrauch von Tokens:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, stabil)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, stabil)
- [Ermittlung des Autorisierungsservers](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  für Issuer mit einem Pfad (SEP-2351)
- [Refresh Tokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  deren Ausstellung ein Autorisierungsserver ablehnen kann (SEP-2207)
- Issuer-Prüfungen bei Autorisierungsantworten
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207))sowie pro Issuer
  gespeicherte Client-Anmeldedaten

> [!IMPORTANT]
> Alles hier ist eine Testumgebung zu Lehrzwecken. Der Identitätsanbieter, die Autorisierungs-
> und MCP-Server sind Python-Objekte, die Tokens mit Einweg-
> ES256-Schlüsseln und einer fest eingestellten Uhrzeit signieren. Anfragen verlassen den Prozess nie. Übernehmen Sie die
> Testumgebungen nicht in die Produktion. Verwenden Sie stattdessen Ihren Identitätsanbieter und das MCP SDK.

## Lernziele

- Zeichnen Sie die drei Abläufe: Benutzerdelegierung mit Authorization Code und PKCE,
  Machine-to-Machine (M2M) mit der Client-Credentials-Erweiterung sowie den EMA-
  Austausch einer Identitätsassertion gegen ein Zugriffstoken.
- Benennen Sie Issuer, Subject und Audience jedes Tokens in jedem Ablauf und
  erklären Sie, warum das ID-Token, der ID-JAG und das Zugriffstoken drei
  verschiedene Audiences haben.
- Stellen Sie eine Dienstidentität einem über den Identitätsanbieter des Unternehmens delegierten
  Benutzer gegenüber (IdP).
- Erkennen Sie, wenn ein Autorisierungsserver eine Erweiterung nicht bekannt gibt, und
  greifen Sie auf den Kernablauf zurück oder brechen Sie kontrolliert ab.
- Erstellen Sie die Metadaten-URLs für einen Issuer mit Pfad in der von MCP geforderten Reihenfolge.
- Behandeln Sie einen Autorisierungsserver, der die Ausstellung eines Refresh Tokens ablehnt,
  ohne zusätzliche Zugriffsrechte anzufordern.
- Unterscheiden Sie die drei Issuer-Prüfungen: Issuer der Metadaten, Issuer der Autorisierungsantwort
  und Issuer des Zugriffstokens.
- Speichern Sie Client-Anmeldedaten anhand des Issuers des Autorisierungsservers und registrieren Sie sich in
  der empfohlenen Reihenfolge.

## Voraussetzungen

Lesen Sie die OAuth-Abschnitte von [MCP-Sicherheit](../../02-Security/README.md). Die
[Entra ID-Lektion](../mcp-security-entra/README.md) und die
[OAuth 2.0-Demo](../mcp-oauth2-demo/README.md) zeigen einen echten Mandanten und einen Spring-
Autorisierungsserver. Dieses Lab benötigt keines von beiden.

| Sprache | Laufzeit | Festgelegtes SDK | Anleitungen |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-Lösung](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Keines; TypeScript `6.0.3` für den Build | [TypeScript-Lösung](solution/typescript/README.md) |
| HTTP | Beliebiger Markdown-Viewer | Keines | [Protokolle](#run-the-lab) |

Es werden keine Cloud-Ressourcen, Konten oder Netzwerkzugriffe benötigt. Die TypeScript-
Portierung führt den Kernvertrag mit denselben lokalen Issuern aus. Sie wiederholt nicht
jeden Python-Test; siehe ihre README.

Planen Sie 60 bis 90 Minuten ein.

## Die Beteiligten

| Beteiligter | Kennung | Rolle |
| --- | --- | --- |
| Unternehmens-IdP | `https://idp.example.com` | Meldet Benutzer an und stellt ID-Tokens und ID-JAGs aus |
| MCP-Autorisierungsserver, Mandant 1 | `https://auth.example.com/tenant1` | Stellt Zugriffstokens für beide MCP-Server aus. Sein Issuer hat einen Pfad. |
| MCP-Autorisierungsserver, Mandant 2 | `https://auth.example.com/tenant2` | Wird nur verwendet, wenn der Notizenserver umzieht |
| MCP-Server A | `https://mcp.example.com/notes` | Notizen-Tools: `list_my_notes`, `create_note`, `index_stats` |
| MCP-Server B | `https://mcp.example.com/reports` | Berichte-Tool: `nightly_summary` |
| Benutzer | `00u-alice` (Finanzabteilung), `00u-bob` (Vertrieb) | Die Unternehmensrichtlinie gewährt der Finanzabteilung Lese- und Schreibzugriff, dem Vertrieb nur Lesezugriff |

Die Clients sind `notes-desktop` (eine Desktop-App, bei der sich ein Benutzer anmeldet),
`notes-agent` (ein KI-Agent, für den der Unternehmens-IdP bürgt), und zwei Dienste
ohne Benutzer: `notes-indexer` und `nightly-report-bot`.

## Drei Wege zu einem Zugriffstoken

### Benutzerdelegierung mit Authorization Code und PKCE

Dies ist der MCP-Kernablauf. Alice verwendet eine Desktop-App. Die App leitet ihren Browser
mit einer PKCE-Challenge an den MCP-Autorisierungsserver weiter
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) und einem `resource`
Parameter ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) , der den
MCP-Server angibt. Das zurückgegebene Zugriffstoken bezieht sich auf Alice und ist für diesen einen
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

Wenn `create_note` den Wert `403 insufficient_scope`zurückgibt, führt die App den
[Step-up-Ablauf](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
aus und fordert die Vereinigung der zuvor angeforderten Berechtigungen und der in der Challenge
genannten Berechtigungen an (SEP-2350). Siehe [Protokoll 01](transcripts/01-user-delegation.md).

### Machine-to-Machine mit der Client-Credentials-Erweiterung

Ein nächtlicher Auftrag hat keinen Benutzer. Er weist seine eigene Identität mit einer signierten Client-
Assertion nach ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) und verwendet
den Grant `client_credentials` . Es gibt weder einen Browser noch einen Zustimmungsbildschirm.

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

Siehe [Protokoll 02](transcripts/02-client-credentials.md). Es zeigt auch
`notes-indexer`, einen zweiten Dienst, der sich mit einem Client-Secret authentifiziert.

### Unternehmensverwaltete Autorisierung

Alice hat sich bereits über den IdP ihres Unternehmens bei einem KI-Agenten angemeldet, sodass der Agent
ihr ID-Token besitzt. Der Agent bittet den IdP, dieses ID-Token mittels Token-Austausch gegen einen
Identity Assertion JWT Authorization Grant (ID-JAG) einzutauschen
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Anschließend legt er
dem MCP-Autorisierungsserver den ID-JAG mit dem JWT-Bearer-Grant vor. Alice sieht
keinen Zustimmungsbildschirm, und die Richtlinie des IdP bestimmt, was der Agent tun darf.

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

Siehe [Protokoll 03](transcripts/03-enterprise-managed-authorization.md). Die
letzte Anfrage sendet den ID-JAG direkt an den MCP-Server, der ihn ablehnt.

## Issuer und Audience jedes Tokens auslesen

### Issuer und Audiences beim ID-JAG-Austausch

Drei Tokens, zwei Issuer, drei Audiences. Jedes Token ist nur für die
nächste Station gültig. Die Beschriftungen sind die tatsächlichen Claim-Werte aus der Testumgebung, und ein Test
vergleicht sie mit den übertragenen Tokens.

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

- Die **Audience des ID-Tokens** ist der SSO-Client (`notes-agent-sso`). Es beweist
  dass Alice sich beim Agenten angemeldet hat. Anderswo ist es nutzlos.
- Die **Audience des ID-JAGs** ist die Issuer-Kennung des MCP-Autorisierungsservers. Die EMA-
  Spezifikation besagt, dass der Tokenaustausch `audience` „**MUSS** die Issuer-
  Kennung des Resource Authorization Server sein“ und dass `resource`, falls gesetzt,
  „**MUSS** der Resource Identifier des MCP Server sein“
  ([EMA-Abschnitt 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Die **Audience des Zugriffstokens** ist der MCP-Server. Der Autorisierungsserver
  „**MUSS**“ es „auf den MCP Server beschränken, der durch den `resource`-Claim
  im ID-JAG identifiziert wird“ (EMA-Abschnitt 5.1).

Der MCP-Server akzeptiert nur `at+jwt`-Tokens
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) von seinem eigenen
Autorisierungsserver, mit sich selbst als Audience. Deshalb akzeptiert er niemals
einen ID-JAG, obwohl Alice bei beiden das Subjekt ist.

### Issuer und Audiences im Vertrag für Client-Credentials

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

Die Client-Credentials-Erweiterung besagt, dass `iss` und `sub` der Assertion die
Client-ID sind und `aud` die Issuer-Kennung des Autorisierungsservers ist, und zwar „als
einziger Wert“ und nicht die URL des Token-Endpunkts
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Die Testkonfiguration weist eine an den Token-Endpunkt adressierte Assertion zurück und
weist auch eine wiederverwendete Assertion zurück.

### Jedes Token im Lab

| Token | Issuer (`iss`) | Subjekt (`sub`) | Audience (`aud`) | Handelt für | Geprüft von |
| --- | --- | --- | --- | --- | --- |
| Zugriffstoken zur Benutzerdelegierung | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, über `notes-desktop` | MCP-Server A |
| Client-Assertion | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Niemand. Sie beweist die Identität des Clients. | MCP-Autorisierungsserver |
| Client-Credentials-Zugriffstoken | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Der Dienst selbst | MCP-Server B |
| ID-Token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, die sich beim Agenten anmeldet | Der Agent |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, über `notes-agent` | MCP-Autorisierungsserver |
| EMA-Zugriffstoken | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, über `notes-agent` | MCP-Server A |

Ein Token für Server B wird bei Server A zurückgewiesen, ebenso ein Token mit beiden
Servern in seiner Audience, ein Token von Mandant 2, ein Token mit dem Root-Issuer
`https://auth.example.com` und ein abgelaufenes Token. Jedes davon führt zu
`401 invalid_token`.

## Dienstidentität oder Benutzerdelegierung

Beide Erweiterungen umgehen den Browser und sind daher leicht zu verwechseln. Der Unterschied ist,
um wen es beim Token geht. Hier verwendet `notes-indexer` Client-Credentials und
`notes-agent` EMA mit demselben Notizenserver.

| Frage | Client-Credentials (Dienstidentität) | Unternehmensverwaltete Autorisierung (Benutzerdelegierung) |
| --- | --- | --- |
| Erweiterung | `io.modelcontextprotocol/oauth-client-credentials` (Stabil) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stabil) |
| Wer startet sie | Ein geplanter Auftrag, ohne anwesenden Benutzer | Alice über einen KI-Agenten, bei dem sie angemeldet ist |
| Wer bürgt für den Aufrufer | Der Client selbst, mit einem Secret oder einer signierten Assertion | Der Unternehmens-IdP mit einem ID-JAG über Alice |
| Grant beim MCP-Autorisierungsserver | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Browser-Weiterleitung | Keine | Keine. Der Agent besucht niemals den Autorisierungsendpunkt des MCP-Autorisierungsservers. |
| Zugriffstoken `sub` | `notes-indexer`, der Client | `00u-alice`, der Benutzer |
| Zugriffstoken `client_id` | `notes-indexer` | `notes-agent` |
| Zugriffstoken `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Wer die Scopes begrenzt | Die Berechtigung des Autorisierungsservers für diesen Client (`notes:read`) | IdP-Richtlinie für die Gruppe des Benutzers, dann der Autorisierungsserver |
| `list_my_notes` (handelt für einen Benutzer) | 403 `user_delegation_required` | 200, handelt für `00u-alice` |
| `index_stats` (Diensttool) | 200, kein Benutzer: Der Dienst handelt für sich selbst | 200, handelt für `00u-alice` |
| Aktualisierungstoken | Keines. Fordere mit denselben Anmeldedaten ein neues Token an. | Keines. Hole einen neuen ID-JAG vom IdP. |

Bei einem Client-Credentials-Token ist `sub` gleich `client_id`. Der Notizenserver
behandelt das als „kein Benutzer“ und verweigert Tools, die für einen Benutzer handeln. Das ist eine
Serverrichtlinie in diesem Lab, keine Regel der Erweiterung. Dein Server entscheidet, welche
Tools ein Dienst aufrufen darf. Lass niemals eine Client-ID, die zufällig mit dem Subjekt eines Benutzers
übereinstimmt, als dieser Benutzer handeln; der Autorisierungsserver in diesem Lab verweigert die
Registrierung eines solchen Clients.

Die Richtlinie funktioniert mit EMA genauso. Bob ist im Vertrieb, also gibt ihm der IdP
nur `notes:read`. Wenn `create_note` `notes:write` anfordert, führt der Agent
eine Step-up-Authentifizierung durch, der IdP gewährt weiterhin nur Lesezugriff, und der Agent bricht mit
`403 insufficient_scope` ab, anstatt es erneut zu versuchen.

## Erweiterung aushandeln und bei fehlender Unterstützung darauf zurückfallen

Erweiterungen sind optional: „Erweiterungen sind optional und standardmäßig niemals aktiv“
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Jede Seite gibt an, was sie unterstützt:

- Der Client führt die Erweiterung in jedem Request unter
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions` auf. Die
  Transkripte zeigen sie bei jedem `tools/call`.
- Bei EMA prüft der Client die Metadaten des MCP-Autorisierungsservers auf
  `urn:ietf:params:oauth:grant-profile:id-jag` in
  `authorization_grant_profiles_supported` (EMA-Abschnitt 6) und die
  Metadaten des IdP auf `urn:ietf:params:oauth:token-type:id-jag` in
  `identity_chaining_requested_token_types_supported`.
- Bei Client-Credentials führt der Autorisierungsserver `client_credentials`
  in `grant_types_supported` auf. Ein MCP-Server kann die Erweiterung auch in seinen
  `server/discover`-Fähigkeiten bekanntgeben; die Erweiterung bezeichnet dies als optional, aber
  empfohlen.

Wenn eine Seite eine Erweiterung nicht unterstützt, „muss die unterstützende Seite
entweder auf das Verhalten des Kernprotokolls zurückfallen oder die Anfrage mit einem
geeigneten Fehler zurückweisen, wenn die Erweiterung erforderlich ist“
([Graceful Degradation](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Das Lab testet beide Fälle:

| Situation | Verhalten des Clients | Gewährter Zugriff |
| --- | --- | --- |
| Der Autorisierungsserver gibt das ID-JAG-Profil nicht bekannt, und der Agent verfügt über einen Fallback | Verwendet den standardmäßigen Authorization-Code-Flow. Er ruft den IdP niemals auf. | Dasselbe `notes:read`, das er angefordert hätte |
| Dasselbe, aber der Agent verlangt EMA | Löst `ExtensionUnavailable` aus, bevor eine Tokenanfrage gesendet wird | Keiner |
| Der Autorisierungsserver unterstützt `client_credentials` nicht | Löst `ExtensionUnavailable` aus. Es werden keine Anmeldedaten gesendet. | Keiner |
| Der MCP-Server gibt die Client-Credentials-Erweiterung nicht bekannt | Funktioniert weiterhin: Die Metadaten des Autorisierungsservers sind maßgeblich | Nur `reports:read` |

Ein Fallback bedeutet niemals, mehr anzufordern. Der Fallback-Client fordert das
beschränkt den Geltungsbereich auf den genannten MCP-Server, nicht auf das, was die Erweiterung möglicherweise erlaubt hätte. Siehe
[Transkript 04](transcripts/04-extension-not-advertised.md).

## Metadaten eines Issuers mit Pfad finden

Der Issuer von Tenant 1 hat einen Pfad: `https://auth.example.com/tenant1`. Es gibt zwei
Möglichkeiten, einen `/.well-known/` Namen in eine solche URL einzufügen:

- **Einfügen vor dem Pfad** setzt den Well-Known-Namen zwischen Host und Pfad.
- **Anhängen an den Pfad** fügt den Well-Known-Namen nach dem Pfad an.

Bei Issuer-URLs mit Pfadkomponenten „ **MÜSSEN** Clients Endpunkte in der
folgenden Prioritätsreihenfolge ausprobieren“
([Discovery des Autorisierungsservers](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. OAuth-2.0-Autorisierungsserver-Metadaten durch Einfügen vor dem Pfad:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. OpenID-Connect-Discovery durch Einfügen vor dem Pfad:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. OpenID-Connect-Discovery durch Anhängen an den Pfad:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Bei einem Issuer ohne Pfad, etwa dem IdP, versucht der Client
`/.well-known/oauth-authorization-server` und dann
`/.well-known/openid-configuration` im Root-Verzeichnis.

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

Die Testumgebung kann die Metadaten von Tenant 1 unter jeder der drei URLs bereitstellen. Sie
stellt außerdem im Root-Verzeichnis des Hosts ein Lockangebot bereit, das den Issuer `https://auth.example.com`
nennt und einen `notes:admin` Scope anbietet. Der Client hält beim ersten `200`an, fragt niemals
die Root-URL ab und weist jedes Dokument zurück, dessen `issuer` nicht exakt
dem gesuchten Issuer entspricht. Die Spezifikation besagt, dass bei unterschiedlichen Issuern
„der Client die Metadaten **NICHT** verwenden DARF“. Das MCP Python SDK erstellt dieselbe
Liste, und ein Test vergleicht die beiden. Siehe
[Transkript 05](transcripts/05-pathful-issuer-discovery.md), wo die ersten beiden
URLs Folgendes zurückgeben: `404`.

## Nicht auf ein Refresh-Token verlassen

Die [Regeln für Refresh-Tokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) geben Clients eine Erlaubnis, aber keine Zusage. Ein Client "**DARF** dem
`offline_access` Parameter `scope` hinzufügen“, wenn der Autorisierungsserver es
in `scopes_supported`aufführt, und er "**DARF NICHT** davon ausgehen, dass Refresh-Tokens
ausgestellt werden; dies liegt im Ermessen des AS“. MCP-Server "**SOLLTEN NICHT**" in ihren Metadaten zur geschützten Ressource
`offline_access` aufführen.

Tenant 1 führt `offline_access` und den `refresh_token` Grant auf, entscheidet sich in diesem
Szenario aber gegen die Ausstellung eines solchen Tokens. Er gewährt `notes:read` und lässt Folgendes weg:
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

Der Client versucht es nicht erneut mit zusätzlichen Scopes und sendet auch keine
Refresh-Anfrage, für die er kein Token hat. Wenn das Access-Token abläuft, autorisiert er sich erneut
mit genau den Scopes, die er beim ersten Mal angefordert hat. Siehe
[Transkript 06](transcripts/06-refresh-token-declined.md).

Zwei verwandte Regeln gelten in der gesamten Testumgebung:

- Ein Refresh erweitert niemals den Scope. Eine Refresh-Anfrage, die mehr als den
  ursprünglich gewährten Umfang anfordert, erhält `invalid_scope`
  ([RFC 6749 Abschnitt 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  ein Refresh-Token kann nicht auf eine andere Ressource übertragen werden, und jedes rotierte Refresh-
  Token funktioniert nur einmal. Mehr Scope bedeutet immer, den Benutzer erneut zu fragen.
- EMA-Access-Tokens werden ohne Refresh-Token ausgegeben. Der Autorisierungsserver
  „SOLLTE für ein ID-JAG kein Refresh-Token zurückgeben“, und der Client erhält ein neues
  ID-JAG, wenn das Access-Token abläuft
  ([ID-JAG Abschnitt 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Drei verschiedene Issuer-Prüfungen

Der „Issuer“ wird bei drei getrennten Prüfungen betrachtet, von denen jede einen anderen
Angriff verhindert:

| Prüfung | Vergleichswert | Verglichen mit | Regel | Bei Abweichung |
| --- | --- | --- | --- | --- |
| Issuer der Metadaten | `issuer` im Metadatendokument | Der Issuer, aus dem die URL erstellt wurde | [RFC 8414 Abschnitt 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Metadaten nicht verwenden |
| Issuer der Autorisierungsantwort | `iss` bei der Rückleitung zu Ihrer App | Der Issuer, zu dem der Benutzer weitergeleitet wurde | [RFC 9207 Abschnitt 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Code nicht einlösen und Fehler nicht anzeigen |
| Issuer des Access-Tokens | `iss` Claim im Token | Der eigene Autorisierungsserver des MCP-Servers | [RFC 9068 Abschnitt 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Die zweite Prüfung verhindert einen Mix-up-Angriff, bei dem ein bösartiger Autorisierungsserver
Ihre App dazu bringt, ihm den Code eines anderen Servers zu senden. MCP-Clients "**MÜSSEN**
die Validierung gemäß RFC 9207 Abschnitt 2.4 durchführen, bevor sie den
Autorisierungscode an einen Token-Endpunkt übertragen“, und sie vergleichen mittels einfachem Zeichenkettenvergleich
ohne Anpassung der Groß- und Kleinschreibung oder Normalisierung abschließender Schrägstriche
([Validierung der Autorisierungsantwort](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` in der Antwort | Aktion des Clients |
| --- | --- | --- |
| `true` | Vorhanden | Mit dem gespeicherten Issuer vergleichen |
| `true` | Nicht vorhanden | Antwort zurückweisen |
| `false` oder nicht vorhanden | Vorhanden | Mit dem gespeicherten Issuer vergleichen |
| `false` oder nicht vorhanden | Nicht vorhanden | Fortfahren |

Die Tests der Testumgebung prüfen jede Zeile dieser Tabelle anhand von
`validate_authorization_response_iss`des MCP Python SDK und stellen sicher, dass eine Abweichung den
Client vor jeder Token-Anfrage stoppt. Das TypeScript-Beispiel in
[MCP security](../../02-Security/samples/cimd-dcr-auth/README.md) enthält dieselben
Prüfungen in
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
„Eine Issuer-Abweichung muss vor dem Token-Austausch zum Abbruch führen“.

> [!WARNING]
> Das Subject eines Tokens verrät nicht, wer es ausgestellt hat. Das ID-JAG und das Access-
> Token beziehen sich beide auf `00u-alice`. Prüfen Sie immer `iss`, `aud`und `typ`
> zusammen und vertrauen Sie nur den von Ihnen konfigurierten Issuern.

## Einmal pro Autorisierungsserver registrieren

Clients, die alle Optionen unterstützen, "**SOLLTEN**" sich in dieser Reihenfolge registrieren
([Client-Registrierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Vorab registrierte Client-Informationen für diesen Autorisierungsserver.
2. Ein Client ID Metadata Document (CIMD), wenn der Autorisierungsserver Folgendes setzt:
   `client_id_metadata_document_supported`.
3. Dynamic Client Registration (DCR), die veraltet ist und aus
   Gründen der Abwärtskompatibilität beibehalten wird.
4. Den Benutzer fragen.

Zugangsdaten gehören zu dem Autorisierungsserver, der sie ausgestellt hat. Clients
"**MÜSSEN** diese Zugangsdaten dem spezifischen Autorisierungsserver zuordnen,
der sie ausgestellt hat, wobei die Zuordnung über die `issuer` Kennung des Autorisierungsservers erfolgt“, und
"**DÜRFEN NICHT** Client-Zugangsdaten eines anderen Autorisierungsservers wiederverwenden“
(gleiche Seite, Authorization Server Binding).

In [Transkript 07](transcripts/07-client-registration.md)wechselt der Notes-Server
von Tenant 1 zu Tenant 2. Drei Desktop-Clients besitzen `notes-desktop`,
die Tenant 1 ausgestellt hat, daher sendet keiner sie an Tenant 2:

- Der CIMD-Client verwendet seine HTTPS-Client-ID, die bei jedem Autorisierungsserver
  funktioniert, der CIMD unterstützt. Er ruft den Registrierungsendpunkt nie auf.
- Ein DCR-Client, der `application_type` weglässt, wird abgewiesen, weil OIDC
  dies als `web` behandelt und eine `web` App keine Loopback-Redirect-URI verwenden kann. DCR-
  Clients "**MÜSSEN** einen geeigneten Wert angeben für `application_type`".
- Ein DCR-Client, der `application_type: "native"` sendet, ist erfolgreich und speichert die
  neue Client-ID unter dem Issuer von Tenant 2.

Auch DCR kann keine Dienstidentität erstellen. Der Autorisierungsserver in diesem
Das Labor registriert nur öffentliche Clients mit den Grants `authorization_code` und
`refresh_token`, und ein CIMD-Dokument kann sich nicht selbst
`client_credentials`.

## Anfragemetadaten senden, die der Server überprüfen kann

Jede MCP-Anfrage in den Transkripten enthält die Header `Mcp-Method` und `Mcp-Name`
neben dem JSON-RPC-Body
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Der MCP-Fixtureserver überprüft das Token und lehnt dann eine Anfrage ab, deren Header
nicht mit ihrem Body übereinstimmen, mit HTTP `400` und dem JSON-RPC-Fehler `-32020`, bevor er
ein Tool ausführt. Der
Client sendet außerdem bei jeder Anfrage seine Protokollversion und Clientinformationen in `_meta`,
da sie sich keine Sitzung merkt.

## Das Labor ausführen

Folge der [Python-Lösung](solution/python/README.md) zur Einrichtung und führe dann die
Demo von `solution/python` aus:

```powershell
python -W error demo.py
```

Die Demo führt acht Szenarien aus und gibt einen JSON-Bericht aus. Die eingecheckten HTTP-
Transkripte zeigen dieselben Anfragen auf dem Transportweg:

| Transkript | Worauf zu achten ist |
| --- | --- |
| [01 Benutzerdelegierung](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` bei der Weiterleitung, Höherstufung auf `notes:read notes:write` |
| [02 Client-Anmeldeinformationen](transcripts/02-client-credentials.md) | Client-Assertion, `sub` entspricht `client_id`, `403 user_delegation_required` |
| [03 Unternehmensverwaltete Autorisierung](transcripts/03-enterprise-managed-authorization.md) | Token-Austausch `audience`, JWT-Bearer-Grant, ID-JAG vom MCP-Server abgelehnt |
| [04 Erweiterung nicht angekündigt](transcripts/04-extension-not-advertised.md) | Keine IdP-Anfrage, Rückfall auf den Autorisierungscodeablauf |
| [05 Issuer mit Pfad entdecken](transcripts/05-pathful-issuer-discovery.md) | Zwei `404`-Antworten, danach Metadaten unter der dritten URL |
| [06 Aktualisierungstoken abgelehnt](transcripts/06-refresh-token-declined.md) | `offline_access` angefordert, `notes:read` gewährt, erneute Autorisierung |
| [07 Clientregistrierung](transcripts/07-client-registration.md) | CIMD, eine abgelehnte DCR-Anfrage, dann `application_type` `native` |

### Erwartete Ausgabe

Der Bericht ist hier gekürzt: Einige Schlüssel sind ausgelassen, und jeder angezeigte Wert
entspricht exakt der Demo. Ein Test vergleicht diesen Block mit `demo.py`.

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

Führe in `solution/python` Folgendes aus:

```powershell
python -W error -m pytest -q
```

Es werden 33 bestandene Tests erwartet. Jeder Test endet mit einer Prüfung, die das Anfrage-
protokoll ausliest, jedes ausgegebene oder akzeptierte Token überprüft und es mit
den Grenzwerten aus der Konfiguration abgleicht: den Scopes, die jeder MCP-Server definiert, der
Berechtigung jedes Dienstes und der IdP-Richtlinie jeder Gruppe. Auch ein Aktualisierungstoken wird
anhand des Grants überprüft, aus dem es stammt. Daher kann kein Test bestehen, während ein Ablauf unbemerkt
den Zugriff ausweitet, und ein Meta-Test beweist, dass die Prüfung jede Art von Ausweitung erkennt.

| Kriterium | Test |
| --- | --- |
| Issuer und Audiences im ID-JAG-Austauschdiagramm stimmen mit echten Tokens überein | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Issuer und Audiences im Vertragsdiagramm für Client-Anmeldeinformationen stimmen mit echten Tokens überein | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Tabelle zu Dienstidentität und Benutzerdelegierung stimmt mit den Fixtures überein | `test_c2_service_identity_versus_user_delegation_table` |
| Nur lokale Metadaten, Sockets deaktiviert | `test_c3_all_metadata_comes_from_local_fixtures` |
| Issuer mit Pfad: Einfügen, dann Anhängen, in SEP-2351-Reihenfolge | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Der Autorisierungsserver lehnt ein Aktualisierungstoken ab, und der Client autorisiert sich mit denselben Scopes erneut | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Benutzerdelegierung mit PKCE und `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Drei unterschiedliche Audiences, und der MCP-Server akzeptiert niemals ein ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Ein Token mit falscher Audience wird abgelehnt | `test_wrong_audience_token_rejected` |
| Rückfall, wenn EMA nicht angekündigt wird | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Client-Anmeldeinformationen werden nicht unterstützt | `test_client_credentials_not_supported_fails_cleanly` |
| Eine RFC-9207-`iss`-Abweichung wird vor der Tokenanfrage abgelehnt | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Drei Issuer-Prüfungen sind voneinander unabhängig | `test_three_issuer_checks_are_distinct` |
| Ein Aktualisierungstoken erweitert niemals den Scope | `test_refresh_never_broadens_scope` |
| EMA erneuert mit einem neuen ID-JAG und nicht mit einem Aktualisierungstoken | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Der Autorisierungsserver lehnt ungültige ID-JAGs ab: falsches `aud`, `resource`, `client_id`, `typ` oder falscher Signaturschlüssel, abgelaufen, kein Subject oder ein Scope, der über den des ID-JAG hinausgeht | `test_as_rejects_id_jag_claim_violations` |
| Der IdP wendet beim Tokenaustausch Gruppenrichtlinien und Audience-Regeln an | `test_idp_enforces_policy_on_token_exchange` |
| Client-Anmeldeinformationen bleiben innerhalb der Berechtigung jedes Dienstes | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Beide Token-Endpunkte lehnen mehrere Client-Authentifizierungsmethoden mit HTTP 400 ab `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` und `Mcp-Name` müssen mit dem Body übereinstimmen | `test_mcp_request_headers_must_match_body` |
| An Issuer gebundene Anmeldeinformationen | `test_credentials_keyed_by_issuer_after_server_moves` |
| Registrierungsreihenfolge, CIMD und DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Die MCP-Python-SDK-Provider funktionieren mit den Fixtures | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Die Prüfung erkennt eine Ausweitung | `test_audit_detects_each_kind_of_broadening` |
| Die Transkripte und diese README stimmen mit den Fixtures überein | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Der [TypeScript-Port](solution/typescript/README.md) führt Tests mit derselben
Prüfung aus. Führe in `solution/typescript` `npm ci` und `npm run build` aus sowie
`npm test`. Sie decken die drei Audiences, die Ablehnung einer falschen Audience, den
Rückfall und dessen korrektes Scheitern, die RFC-9207-`iss`-Abweichung, das abgelehnte
Aktualisierungstoken, die Erkennung von Issuern mit Pfad und an Issuer gebundene Anmeldeinformationen ab.

## Mit einem echten Mandanten ausprobieren

Um das Labor mit einem echten Identitätsanbieter zu wiederholen, überprüfe zuerst dessen veröffentlichte
Metadaten. Suche nach `authorization_grant_profiles_supported` auf dem MCP-
Autorisierungsserver und nach `identity_chaining_requested_token_types_supported`
auf dem IdP. Fehlt eines davon, unterstützt der Anbieter EMA nicht, und dein
Client sollte wie in Transkript 04 auf den Rückfall ausweichen. Vergleiche dann die dekodierten Tokens
mit der Tabelle unter [Jedes Token im Labor](#every-token-in-the-lab).

> [!NOTE]
> Dieses Labor wurde nicht mit Microsoft Entra ID, Okta oder einem anderen
> gehosteten IdP ausgeführt. Ob ein bestimmter Anbieter ID-JAGs ausgibt und mit welchen Claims, ist
> hier **NICHT VERIFIZIERT**. Die [Entra-ID-Lektion](../mcp-security-entra/README.md)
> zeigt eine funktionierende Einrichtung der Benutzerdelegierung mit einem echten Mandanten.

## Was dieses Labor nicht überprüft

Diese Punkte liegen außerhalb des Testumfangs und sind jeweils als **NICHT VERIFIZIERT** gekennzeichnet:

- Verhalten echter Identitätsanbieter, einschließlich Microsoft Entra ID und Okta.
- Echte Vernetzung und TLS. Alle Anfragen sind prozessinterne Funktionsaufrufe.
- Teile des Python-Labors, die der TypeScript-Port nicht wiederholt, wie etwa
  die SDK-Provider-Tests sowie die CIMD- und DCR-Registrierung. Die README des Ports führt sie auf.
- Markdown-Linting und Mermaid-Rendering dieser README.
- Vollständige MCP-Server-Konformität. Der Fixtureserver beantwortet nur `tools/call`.
  Sein Capabilities-Objekt entspricht dem, das ein Ergebnis von `server/discover` enthalten würde,
  aber er stellt die Methode `server/discover` nicht bereit.
- SAML-Assertions oder IdP-Refresh-Token als Subjekt des Token-Austauschs.
- Schlüsselverwaltung für den Produktivbetrieb. Die Fixtures erzeugen beim Start kurzlebige Schlüssel.

## Zusammenhang mit anderen Lektionen

- [MCP-Sicherheit](../../02-Security/README.md) führt OAuth für MCP ein und enthält
  das TypeScript-Beispiel für CIMD und DCR.
- [Entra ID](../mcp-security-entra/README.md) stellt generische Entra-Zugriffstoken
  für die Benutzerdelegierung aus. Der ID-JAG-Austausch wird nicht gezeigt.
- [OAuth-2.0-Demo](../mcp-oauth2-demo/README.md) betreibt einen Spring-Autorisierungsserver
  mit `client_credentials`. Sie entstand vor dem Vertrag der Client-Credentials-
  Erweiterung, etwa der Audience der Client-Assertion.

## Herkunft der Quellen

Am 2026-12-03 anhand der unten aufgeführten veröffentlichten Seiten geprüft. Beide
Autorisierungserweiterungen sind als **Stabil** aufgeführt in der
[Übersicht der Erweiterungen](https://modelcontextprotocol.io/extensions/overview).

### Normative Quellen

| Thema | Quelle | Status |
| --- | --- | --- |
| EMA: Token-Austausch `audience` und `resource` (MUSS), Audience des Zugriffstokens (MUSS), Discovery über `authorization_grant_profiles_supported` | [EMA-Übersicht](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA-Spezifikation vom 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) Abschnitte 4, 5.1, 6 | SEP-990, Stabil |
| ID-JAG-Format, `typ` `oauth-id-jag+jwt`, kein Refresh-Token (SOLLTE NICHT), IdP-Metadaten | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) Abschnitte 4.4.1, 4.4.3, 7 | IETF-Internet-Draft |
| Client Credentials: Assertion `iss`, `sub`, und `aud` (nur Issuer), Client-Fähigkeit in `_meta`, optionale Bekanntgabe durch den Server | [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [Spezifikation vom 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, Stabil |
| Erweiterungen sind optional; bei fehlender Unterstützung zurückfallen oder ablehnen | [Übersicht der Erweiterungen](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Aktuell |
| Discovery-Reihenfolge für Issuer mit Pfad (MUSS), exakter Issuer in den Metadaten (MUSS) | [Autorisierungsserver-Discovery](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (DARF), kein Refresh-Token vorausgesetzt (DARF NICHT), nicht in Ressourcenmetadaten (SOLLTE NICHT) | [Refresh-Token](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Step-up fordert die Vereinigungsmenge der Scopes an | [Step-up-Autorisierungsablauf](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Validierung der Autorisierungsantwort `iss` Validierung (MUSS), keine Normalisierung (DARF NICHT) | [Validierung der Autorisierungsantwort](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Registrierungsreihenfolge (SOLLTE), `application_type` (MUSS), Zuordnung der Zugangsdaten nach Issuer (MUSS) | [Client-Registrierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR veraltet |
| Refresh darf den Scope nicht erweitern | [RFC 6749 Abschnitt 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Metadaten-URLs und Issuer-Übereinstimmung | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) Abschnitte 3.1 und 3.3 | RFC |
| Zugriffstoken `typ` `at+jwt` und `iss` und `aud` Prüfungen | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) Abschnitt 4 | RFC |
| Token-Austausch, JWT-Bearer-Grant und Client-Assertions, PKCE, Ressourcenindikatoren, Metadaten geschützter Ressourcen | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Lab-Praxis, keine Spezifikation

- Der `user_delegation_required` Fehler und die Regel, dass Dienst-Token keine
  Benutzer-Tools aufrufen dürfen, sind Serverrichtlinien dieses Labs.
- Die Gruppenrichtlinie des IdP, die zulässigen Scopes pro Dienst und die
  Entscheidung des Autorisierungsservers, `offline_access` zu verwerfen, sind Fixture-Einstellungen.
- Eine erneute Autorisierung mit denselben Scopes nach einem abgelehnten Refresh-Token ist eine sichere
  Vorgehensweise, die sich aus dem obigen DARF NICHT ergibt. Die Spezifikation
  schreibt nicht vor, was der Client danach tut.
- Das Ablehnen einer Client-ID, die einem Benutzersubjekt entspricht, das Zurückweisen erneut abgespielter
  Assertions und die Begrenzung der Assertion-Lebensdauer auf 300 Sekunden sind Maßnahmen zur
  Härtung.
- `X-Fixture-User` steht stellvertretend für eine Browser-Sitzung. Echte Autorisierungsserver
  verwenden Cookies und eine Anmeldeseite.

Zurück zu [Weiterführende Themen](../README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->