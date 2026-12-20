# Cine a emis acest token și pentru cine?

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Fiecare token de acces răspunde la două întrebări: cine l-a emis și pentru cine este. În
acest laborator vei rula alături trei moduri de a obține un token pentru un server MCP,
folosind fixture-uri locale. Apoi vei citi emitentul (`iss`), subiectul
(`sub`)și publicul (`aud`)fiecărui token și vei vedea serverele resping tokenurile care
răspund greșit la oricare dintre întrebări.

Imaginează-ți o clădire de birouri. Un **ecuson pentru vizitator** reprezintă delegarea utilizatorului: recepția
îl tipărește pentru un oaspete, pentru un etaj, după ce acesta se autentifică. Un **permis
de acces pentru dubă** reprezintă acreditările clientului: permite accesul unui vehicul, dar nu există nicio persoană în spatele lui,
așa că nu poate deschide biroul nimănui. Un **ecuson de angajat** emis de sediul
central reprezintă autorizarea gestionată de întreprindere (EMA): sediul central garantează identitatea
angajatului, iar recepția locală schimbă acea scrisoare cu un ecuson de acces la etaj. Nimeni
nu folosește scrisoarea sediului central pentru a deschide direct o ușă.

Laboratorul acoperă două extensii stabile de autorizare, o modificare a modului în care clienții
descoperă metadatele și verificările care împiedică utilizarea necorespunzătoare a tokenurilor:

- [Autorizare gestionată de întreprindere](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stabilă)
- [Acreditările clientului OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stabilă)
- [Descoperirea serverului de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  pentru emitenții cu o cale (SEP-2351)
- [Tokenuri de reîmprospătare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  pe care un server de autorizare poate refuza să le emită (SEP-2207)
- Verificări ale emitentului răspunsului de autorizare
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), și acreditări de client
  păstrate pentru fiecare emitent

> [!IMPORTANT]
> Tot ce găsești aici este o simulare didactică. Furnizorul de identitate, serverele de autorizare
> și serverele MCP sunt obiecte Python care semnează tokenuri cu chei ES256 de unică folosință
> și cu un ceas fix. Cererile nu părăsesc procesul. Nu copia
> simulările în producție. Folosește-ți furnizorul de identitate și SDK-ul MCP.

## Obiective de învățare

- Desenează cele trei fluxuri: delegarea utilizatorului cu cod de autorizare și PKCE,
  comunicarea de la mașină la mașină (M2M) cu extensia de acreditări ale clientului și
  schimbul unei aserțiuni de identitate cu un token de acces.
- Numește emitentul, subiectul și publicul fiecărui token din fiecare flux și
  explică de ce tokenul ID, ID-JAG și tokenul de acces au trei
  publicuri diferite.
- Compară identitatea unui serviciu cu un utilizator delegat prin furnizorul de identitate
  al întreprinderii (IdP).
- Detectează când un server de autorizare nu anunță o extensie și revino
  la fluxul de bază sau eșuează în mod controlat.
- Construiește URL-urile metadatelor pentru un emitent cu o cale, în ordinea cerută de MCP.
- Gestionează un server de autorizare care refuză să emită un token de reîmprospătare,
  fără a solicita acces suplimentar.
- Distinge cele trei verificări ale emitentului: emitentul metadatelor, emitentul răspunsului
  de autorizare și emitentul tokenului de acces.
- Păstrează acreditările clientului asociate emitentului serverului de autorizare și înregistrează-le în
  ordinea recomandată.

## Cerințe preliminare

Citește secțiunile despre OAuth din [securitatea MCP](../../02-Security/README.md). Lecția despre
[Entra ID](../mcp-security-entra/README.md) și
[demonstrația OAuth 2.0](../mcp-oauth2-demo/README.md) prezintă un tenant real și un server de autorizare Spring.
Acest laborator nu are nevoie de niciunul dintre ele.

| Limbaj | Runtime | SDK fixat | Instrucțiuni |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Soluție Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Niciunul; TypeScript `6.0.3` pentru compilare | [Soluție TypeScript](solution/typescript/README.md) |
| HTTP | Orice vizualizator Markdown | Niciunul | [Transcrieri](#run-the-lab) |

Nu sunt necesare resurse cloud, conturi sau acces la rețea. Portarea TypeScript
rulează contractul de bază cu aceiași emitenți locali. Nu repetă
fiecare test Python; consultă fișierul README.

Alocă între 60 și 90 de minute.

## Fă cunoștință cu participanții

| Participant | Identificator | Rol |
| --- | --- | --- |
| IdP-ul întreprinderii | `https://idp.example.com` | Autentifică utilizatorii și emite tokenuri ID și ID-JAG |
| Serverul de autorizare MCP, tenantul 1 | `https://auth.example.com/tenant1` | Emite tokenuri de acces pentru ambele servere MCP. Emitentul său are o cale. |
| Serverul de autorizare MCP, tenantul 2 | `https://auth.example.com/tenant2` | Folosit numai când serverul de notițe este mutat |
| Serverul MCP A | `https://mcp.example.com/notes` | Instrumente pentru notițe: `list_my_notes`, `create_note`, `index_stats` |
| Serverul MCP B | `https://mcp.example.com/reports` | Instrument pentru rapoarte: `nightly_summary` |
| Utilizatori | `00u-alice` (finanțe), `00u-bob` (vânzări) | Politica întreprinderii permite finanțelor să citească și să scrie, iar vânzărilor doar să citească |

Clienții sunt `notes-desktop` (o aplicație desktop în care se autentifică un utilizator),
`notes-agent` (un agent AI garantat de IdP-ul întreprinderii)și două servicii
fără utilizator: `notes-indexer` și `nightly-report-bot`.

## Trei moduri de a obține un token de acces

### Delegarea utilizatorului cu cod de autorizare și PKCE

Acesta este fluxul MCP de bază. Alice folosește o aplicație desktop. Aplicația îi trimite browserul
la serverul de autorizare MCP cu o provocare PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) și un parametru `resource`
de resurse ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) care identifică
serverul MCP. Tokenul de acces primit este despre Alice și destinat acelui singur
server.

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

Când `create_note` returnează `403 insufficient_scope`, aplicația rulează fluxul
[de escaladare a privilegiilor](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
și solicită reuniunea a ceea ce a cerut anterior și a ceea ce indică provocarea
de autentificare (SEP-2350). Consultă [transcrierea 01](transcripts/01-user-delegation.md).

### De la mașină la mașină cu extensia de acreditări ale clientului

O sarcină nocturnă nu are utilizator. Își dovedește propria identitate cu o aserțiune de client
semnată ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) și folosește
grantul `client_credentials` . Nu există browser și nici ecran de consimțământ.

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

Consultă [transcrierea 02](transcripts/02-client-credentials.md). De asemenea, este prezentată
`notes-indexer`, un al doilea serviciu care se autentifică folosind un secret de client.

### Autorizare gestionată de întreprindere

Alice s-a autentificat deja într-un agent AI prin IdP-ul companiei sale, așa că agentul
deține tokenul ei ID. Agentul îi cere IdP-ului să schimbe acel token ID cu o
acordare JWT cu aserțiunea de identitate (ID-JAG) folosind schimbul de tokenuri
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Apoi prezintă
ID-JAG-ul serverului de autorizare MCP folosind grantul de tip JWT bearer. Alice nu vede
niciun ecran de consimțământ, iar politica IdP-ului decide ce poate face agentul.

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

Consultă [transcrierea 03](transcripts/03-enterprise-managed-authorization.md). Ultima
cerere trimite ID-JAG-ul direct la serverul MCP, care îl respinge.

## Citește emitentul și publicul fiecărui token

### Emitenții și publicurile în schimbul ID-JAG

Trei tokenuri, doi emitenți, trei publicuri. Fiecare token este valid doar la
următorul pas. Etichetele sunt valorile reale ale revendicărilor din fixture, iar un test
le compară cu tokenurile transmise în rețea.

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

- Tokenul **ID**'are drept public clientul SSO (`notes-agent-sso`). Dovedește că
  Alice s-a autentificat în agent. Nu este valabil nicăieri altundeva.
- Tokenul **ID-JAG**'are drept public emitentul serverului de autorizare MCP. Specificația EMA
  spune că schimbul de tokenuri `audience` "**TREBUIE** să fie identificatorul emitentului
  serverului de autorizare a resurselor», iar `resource`, dacă este setat,
  "**TREBUIE** să fie identificatorul resursei serverului MCP»
  ([secțiunea 4 din EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Tokenul **de acces**'are drept public serverul MCP. Serverul de autorizare
  "**TREBUIE**" să îl restricționeze «la serverul MCP identificat de revendicarea `resource` aud
  din ID-JAG» (secțiunea 5.1 din EMA).

Serverul MCP acceptă numai `at+jwt` tokenuri
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) de la propriul său
server de autorizare, avându-se pe sine drept public. De aceea nu acceptă niciodată
un ID-JAG, chiar dacă Alice este subiectul ambelor tokenuri.

### Emitenții și publicurile în contractul de acreditări ale clientului

În M2M, clientul își emite propria aserțiune și nu există nicăieri vreun utilizator.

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

Extensia de acreditări ale clientului spune că revendicarea `iss` iss `sub` și revendicarea
sub `aud` din aserțiune sunt ID-ul clientului, iar revendicarea
aud
([este identificatorul emitentului serverului de autorizare «ca](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
singură valoare», nu URL-ul punctului final de token
Acreditările clientului OAuth

### Fixture-ul respinge o aserțiune adresată punctului final de token și

| respinge o aserțiune reluată. | Fiecare token din laborator (`iss`) | Token (`sub`) | Emitent (`aud`) | Subiect | Public |
| --- | --- | --- | --- | --- | --- |
| Acționează în numele | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Verificat de `notes-desktop` | Token de acces pentru delegarea utilizatorului |
| Alice, prin | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | serverul MCP A | Aserțiune de client |
| Nimeni. Dovedește identitatea clientului. | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Serverul de autorizare MCP | Token de acces pentru acreditările clientului |
| Serviciul însuși | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Serverul MCP B | Token ID |
| Alice, autentificându-se în agent | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Agentul `notes-agent` | ID-JAG |
| Alice, prin | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | serverul de autorizare MCP `notes-agent` | Token de acces EMA |

Alice, prin
serverul MCP A
`https://auth.example.com`Un token destinat serverului B este respins de serverul A; la fel și un token care are ambele
`401 invalid_token`.

## servere în public, un token de la tenantul 2, un token care indică emitentul rădăcină

și un token expirat. Fiecare este
Identitatea serviciului versus delegarea utilizatorului `notes-indexer` Ambele extensii omit browserul, așa că se confundă ușor. Diferența este
`notes-agent` în numele cui este emis tokenul. Aici,

| folosește acreditările clientului, iar | folosește EMA pentru același server de notițe. (Întrebare) | Acreditările clientului (identitatea serviciului) |
| --- | --- | --- |
| Autorizare gestionată de întreprindere | `io.modelcontextprotocol/oauth-client-credentials` (delegarea utilizatorului) | `io.modelcontextprotocol/enterprise-managed-authorization` (Extensie) |
| Stabilă | Stabilă | Cine o inițiază |
| O sarcină programată, în absența utilizatorului | Alice, printr-un agent AI în care s-a autentificat | Cine garantează identitatea apelantului |
| Clientul însuși, cu un secret sau o aserțiune semnată | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| IdP-ul întreprinderii, cu un ID-JAG despre Alice | Grant la serverul de autorizare MCP | Redirecționare în browser |
| Niciuna `sub` | `notes-indexer`Niciuna. Agentul nu accesează niciodată punctul final de autorizare al serverului MCP. | `00u-alice`Token de acces |
| , clientul `client_id` | `notes-indexer` | `notes-agent` |
| , utilizatorul `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Token de acces | Token de acces (`notes:read`) | Token de acces |
| `list_my_notes` (Cine limitează domeniile de aplicare) | 403 `user_delegation_required` | Limita permisă de serverul de autorizare pentru clientul respectiv `00u-alice` |
| `index_stats` (instrument de serviciu) | 200, fără utilizator: serviciul acționează în nume propriu | 200, acționând în numele `00u-alice` |
| Token de reîmprospătare | Niciunul. Solicitați un token nou cu aceleași acreditări. | Niciunul. Obțineți un ID-JAG nou de la IdP. |

Un token cu acreditările clientului are `sub` egal cu `client_id`. Serverul de note
tratează acest lucru ca „fără utilizator” și refuză instrumentele care acționează în numele unui utilizator. Aceasta este o
politică a serverului în acest laborator, nu o regulă a extensiei. Serverul dvs. decide ce
instrumente poate apela un serviciu. Nu permiteți niciodată unui ID de client care se întâmplă să corespundă subiectului unui utilizator să acționeze ca acel utilizator; serverul de autorizare din acest laborator refuză să
înregistreze un astfel de client.
înregistreze un astfel de client.

Politica funcționează la fel și prin EMA. Bob lucrează în departamentul de vânzări, așa că IdP îi acordă
`notes:read` doar. Când `create_note` solicită `notes:write`, agentul încearcă să obțină privilegii
superioare, IdP păstrează accesul doar pentru citire, iar agentul se oprește cu
`403 insufficient_scope` în loc să încerce din nou.

## Negociați extensia și folosiți o alternativă când lipsește

Extensiile sunt opționale: „Extensiile sunt opționale și nu sunt niciodată active în mod implicit”
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Fiecare parte declară ce acceptă:

- Clientul enumeră extensia în fiecare cerere, în
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. Transcrierile
  o arată în fiecare `tools/call`.
- Pentru EMA, clientul verifică metadatele serverului de autorizare MCP pentru
  `urn:ietf:params:oauth:grant-profile:id-jag` în
  `authorization_grant_profiles_supported` (secțiunea 6 din EMA), iar metadatele IdP pentru
  metadatele pentru `urn:ietf:params:oauth:token-type:id-jag` în
  `identity_chaining_requested_token_types_supported`.
- Pentru acreditările clientului, serverul de autorizare enumeră `client_credentials`
  în `grant_types_supported`. Un server MCP poate, de asemenea, să anunțe extensia în
  capacitățile sale `server/discover` , pe care extensia le consideră opționale, dar
  recomandate.

Când una dintre părți nu acceptă o extensie, „partea care o acceptă trebuie fie să
revină la comportamentul protocolului de bază, fie să respingă cererea cu o
eroare adecvată, dacă extensia este obligatorie”
([Degradare elegantă](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Laboratorul testează ambele rezultate:

| Situație | Acțiunea clientului | Acces acordat |
| --- | --- | --- |
| Serverul de autorizare nu anunță profilul ID-JAG, iar agentul are o alternativă | Folosește fluxul de bază cu cod de autorizare. Nu apelează niciodată IdP. | La fel `notes:read` ar fi solicitat |
| La fel, dar agentul cere EMA | Generează `ExtensionUnavailable` înainte de a trimite orice cerere de token | Nimic |
| Serverul de autorizare nu acceptă `client_credentials` | Generează `ExtensionUnavailable`. Nu se trimit acreditări. | Nimic |
| Serverul MCP nu anunță extensia pentru acreditările clientului | Funcționează în continuare: metadatele serverului de autorizare stabilesc | `reports:read` doar |

Folosirea unei alternative nu înseamnă niciodată solicitarea unui acces mai larg. Clientul alternativ solicită
domeniile de acces indicate de serverul MCP, nu orice domenii pe care extensia le-ar fi permis. Consultați
[transcrierea 04](transcripts/04-extension-not-advertised.md).

## Găsiți metadatele unui emitent cu cale

Emitentul locatarului 1 are o cale: `https://auth.example.com/tenant1`. Există două
moduri de a introduce un `/.well-known/` nume într-un URL de acest fel:

- **Inserarea în cale** plasează numele bine-cunoscut între gazdă și cale.
- **Adăugarea la cale** adaugă numele bine-cunoscut după cale.

Pentru URL-urile emitentului cu componente de cale, „clienții **TREBUIE SĂ** încerce punctele finale în următoarea ordine de
prioritate”
([Descoperirea serverului de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Metadate ale serverului de autorizare OAuth 2.0 cu inserare în cale:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Descoperire OpenID Connect cu inserare în cale:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Descoperire OpenID Connect cu adăugare la cale:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Pentru un emitent fără cale, cum este IdP, clientul încearcă
`/.well-known/oauth-authorization-server` și apoi
`/.well-known/openid-configuration` la rădăcină.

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

Setul de date de test poate furniza metadatele locatarului 1 la oricare dintre cele trei URL-uri. De asemenea, furnizează
la rădăcina gazdei un rezultat-capcană care declară emitentul `https://auth.example.com`
și oferă domeniul de acces `notes:admin` . Clientul se oprește la primul rezultat `200`, nu
solicită URL-ul rădăcină și refuză orice document al cărui `issuer` nu este exact
emitentul pe care l-a căutat. Specificația spune că, dacă emitenții diferă,
„clientul **NU TREBUIE SĂ** folosească metadatele”. SDK-ul MCP Python construiește aceeași
listă, iar un test le compară pe cele două. Consultați
[transcrierea 05](transcripts/05-pathful-issuer-discovery.md), unde primele două
URL-uri returnează `404`.

## Nu vă bazați pe un token de reîmprospătare

Regulile privind tokenurile de reîmprospătare [privind tokenurile de reîmprospătare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) acordă clienților permisiunea, nu o promisiune. Un client "**POATE** adăuga
`offline_access` la parametrul `scope` când serverul de autorizare enumeră
acest lucru în `scopes_supported`, iar clientul "**NU TREBUIE SĂ** presupună că se vor emite tokenuri de reîmprospătare”; AS păstrează libertatea de decizie”. Serverele MCP
AR TREBUI SĂ NU "**enumere**" în metadatele resursei protejate.
`offline_access` în metadatele resursei protejate.

Locatarul 1 enumeră `offline_access` și grantul `refresh_token` , dar în acest
scenariu refuză să emită unul. Acordă `notes:read` și renunță la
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

Clientul nu încearcă din nou cu domenii de acces suplimentare și nu trimite o cerere de reîmprospătare
pentru care nu are token. Când tokenul de acces expiră, autorizează din nou
folosind exact domeniile de acces solicitate prima dată. Consultați
[transcrierea 06](transcripts/06-refresh-token-declined.md).

Două reguli conexe se aplică peste tot în laborator:

- O reîmprospătare nu extinde niciodată domeniul de acces. O cerere de reîmprospătare care solicită un domeniu mai larg decât acordul
  inițial este respinsă `invalid_scope`
  ([secțiunea 6 din RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  un token de reîmprospătare nu poate fi mutat la altă resursă, iar fiecare token de reîmprospătare rotit poate fi folosit o singură dată. Un domeniu de acces mai larg înseamnă întotdeauna să solicitați din nou utilizatorului.
  Un domeniu de acces mai larg înseamnă întotdeauna să solicitați din nou utilizatorului.
- Tokenurile de acces EMA nu sunt însoțite de un token de reîmprospătare. Serverul de autorizare
  „AR TREBUI SĂ NU returneze un token de reîmprospătare” pentru un ID-JAG, iar clientul obține un ID-JAG nou
  când tokenul de acces expiră
  ([secțiunea 4.4.3 din ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Verificați trei emitenți diferiți

„Emitentul” apare în trei verificări separate, iar fiecare oprește un atac diferit:
iar fiecare oprește un atac diferit:

| Verificare | Comparație | Cu | Regulă | În caz de nepotrivire |
| --- | --- | --- | --- | --- |
| Emitentul metadatelor | `issuer` din documentul de metadate | Emitentul folosit la construirea URL-ului | [secțiunea 3 din RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Nu folosiți metadatele |
| Emitentul răspunsului de autorizare | `iss` din redirecționarea către aplicația dvs. | Emitentul către care ați trimis utilizatorul | [secțiunea 2.4 din RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Nu valorificați codul și nu afișați eroarea |
| Emitentul tokenului de acces | `iss` atributul din token | propriul server de autorizare al serverului MCP | [secțiunea 4 din RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

A doua verificare oprește un atac de confuzie, în care un server de autorizare rău intenționat
vă păcălește aplicația să-i trimită codul emis de un alt server. Clienții MCP "**TREBUIE SĂ**
aplice validarea din secțiunea 2.4 a RFC 9207 înainte de a transmite
codul de autorizare către orice punct final de token” și să compare printr-o simplă
comparație de șiruri, fără conversia literelor la aceeași majusculă/minusculă și fără normalizarea barei oblice finale
([Validarea răspunsului de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` în răspuns | Acțiunea clientului |
| --- | --- | --- |
| `true` | Prezent | Comparați cu emitentul înregistrat |
| `true` | Absent | Respingeți răspunsul |
| `false` sau absent | Prezent | Comparați cu emitentul înregistrat |
| `false` sau absent | Absent | Continuați |

Testele laboratorului parcurg fiecare rând al tabelului în raport cu
`validate_authorization_response_iss`SDK-ul MCP Python și verifică dacă o nepotrivire oprește
clientul înainte de orice cerere de token. Exemplul TypeScript din
[Securitatea MCP](../../02-Security/samples/cimd-dcr-auth/README.md) are aceleași
verificări în
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
„nepotrivirea emitentului trebuie să oprească procesul înainte de schimbul tokenului”.

> [!WARNING]
> Subiectul unui token nu vă spune cine l-a emis. Atât ID-JAG, cât și tokenul de acces
> se referă la `00u-alice`. Verificați întotdeauna `iss`, `aud`și `typ`
> împreună și aveți încredere numai în emitenții pe care i-ați configurat.

## Înregistrați-vă o singură dată pentru fiecare server de autorizare

Clienții care acceptă toate opțiunile "**AR TREBUI SĂ**" se înregistreze în această ordine
([Înregistrarea clientului](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Informații despre client preînregistrat pentru serverul de autorizare respectiv.
2. Un document de metadate al ID-ului clientului (CIMD), atunci când serverul de autorizare configurează
   `client_id_metadata_document_supported`.
3. Înregistrarea dinamică a clientului (DCR), care este depreciată și păstrată pentru
   compatibilitate retroactivă.
4. Întrebați utilizatorul.

Acreditările aparțin serverului de autorizare care le-a emis. Clienții
"**TREBUIE SĂ** asocieze aceste acreditări serverului de autorizare specific
care le-a emis, folosind drept cheie `issuer` identificatorul serverului de autorizare”, și
"**NU TREBUIE SĂ** reutilizeze acreditările clientului de la un alt server de autorizare”
(aceeași pagină, Asocierea la serverul de autorizare).

În [transcrierea 07](transcripts/07-client-registration.md), serverul de note
trece de la locatarul 1 la locatarul 2. Trei clienți desktop dețin acreditări `notes-desktop`,
emise de locatarul 1, așa că niciunul nu le trimite locatarului 2:

- Clientul CIMD folosește ID-ul de client HTTPS, care funcționează pe orice server de autorizare
  care acceptă CIMD. Nu apelează niciodată punctul final de înregistrare.
- Un client DCR care omite `application_type` este respins, deoarece OIDC
  îl tratează ca `web` iar o aplicație `web` nu poate folosi un URI de redirecționare de tip loopback. Clienții DCR
  clienții "**TREBUIE SĂ** specifice un `application_type`".
- Un client DCR care trimite `application_type: "native"` reușește și stochează
  noul ID de client sub emitentul locatarului 2.

Nici DCR nu poate crea o identitate de serviciu. Serverul de autorizare din acest
laborator înregistrează numai clienți publici cu granturile `authorization_code` și
`refresh_token` , iar un document CIMD nu se poate atribui singur
`client_credentials`.

## Trimiteți metadate de solicitare pe care serverul le poate verifica

Fiecare cerere MCP din transcrieri include `Mcp-Method` și `Mcp-Name`
anteturi alături de corpul JSON-RPC
([HTTP cu flux continuu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Serverul MCP din setul de test verifică tokenul, apoi respinge o cerere ale cărei anteturi
nu corespund corpului, cu HTTP `400` și eroarea JSON-RPC `-32020`, înainte să
execute orice instrument. Clientul
trimite, de asemenea, versiunea protocolului și informațiile despre client în `_meta` la fiecare
cerere, deoarece nicio sesiune nu le păstrează.

## Rulați laboratorul

Urmați [soluția Python](solution/python/README.md) pentru configurare, apoi rulați
demonstrația din `solution/python`:

```powershell
python -W error demo.py
```

Demonstrația rulează opt scenarii și afișează un raport JSON. Transcrierile HTTP incluse în depozit
arată aceleași cereri transmise prin rețea:

| Transcriere | Ce trebuie urmărit |
| --- | --- |
| [01 Delegarea utilizatorului](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` în redirecționare, trecerea la un nivel superior de acces pentru `notes:read notes:write` |
| [02 Acreditările clientului](transcripts/02-client-credentials.md) | Afirmația clientului, `sub` este egal cu `client_id`, `403 user_delegation_required` |
| [03 Autorizare gestionată de întreprindere](transcripts/03-enterprise-managed-authorization.md) | Schimb de tokenuri `audience`, grant JWT bearer, ID-JAG respins de serverul MCP |
| [04 Extensie neanunțată](transcripts/04-extension-not-advertised.md) | Nicio cerere către IdP, revenire la fluxul cu cod de autorizare |
| [05 Descoperirea unui emitent cu cale](transcripts/05-pathful-issuer-discovery.md) | Două `404` răspunsuri, apoi metadatele la al treilea URL |
| [Tokenul de reîmprospătare a fost refuzat](transcripts/06-refresh-token-declined.md) | `offline_access` solicitat, `notes:read` acordat, reautorizare |
| [Înregistrarea clientului](transcripts/07-client-registration.md) | CIMD, o cerere DCR respinsă, apoi `application_type` `native` |

### Rezultatul așteptat

Raportul este prescurtat aici: unele chei sunt omise, iar fiecare valoare afișată
se potrivește exact cu demonstrația. Un test verifică acest bloc față de `demo.py`.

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

## Verificarea comportamentului

Din `solution/python`, executați:

```powershell
python -W error -m pytest -q
```

Așteptați-vă la 33 de teste reușite. Fiecare test se încheie cu un audit care citește jurnalul
solicitărilor, verifică fiecare token emis sau acceptat și îl compară cu
limitele preluate din configurație: domeniile de aplicare definite de fiecare server MCP, limita fiecărui
serviciu și politica IdP pentru fiecare grup. Se verifică și o reîmprospătare
în raport cu autorizarea din care provine. Astfel, niciun test nu poate reuși în timp ce vreun flux extinde în tăcere
accesul, iar un metatest demonstrează că auditul detectează fiecare tip de extindere.

| Criteriu | Test |
| --- | --- |
| Emitenții și audiențele din diagrama schimbului ID-JAG corespund tokenurilor reale | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Emitenții și audiențele din diagrama contractului pentru acreditările clientului corespund tokenurilor reale | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Tabelul identității serviciului față de delegarea utilizatorului corespunde datelor de test | `test_c2_service_identity_versus_user_delegation_table` |
| Doar metadate locale, cu socketurile dezactivate | `test_c3_all_metadata_comes_from_local_fixtures` |
| Emitent cu cale: inserare, apoi adăugare, în ordinea SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Serverul de autorizare refuză un token de reîmprospătare, iar clientul se reautorizează cu aceleași domenii de aplicare | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Delegarea utilizatorului cu PKCE și `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Trei audiențe distincte, iar serverul MCP nu acceptă niciodată un ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Un token cu audiență greșită este respins | `test_wrong_audience_token_rejected` |
| Fallback dacă EMA nu este anunțat | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Acreditările clientului nu sunt acceptate | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` neconcordanța este respinsă înainte de solicitarea tokenului | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Cele trei verificări ale emitentului sunt distincte | `test_three_issuer_checks_are_distinct` |
| O reîmprospătare nu extinde niciodată domeniul de aplicare | `test_refresh_never_broadens_scope` |
| EMA reînnoiește folosind un ID-JAG nou, nu un token de reîmprospătare | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Serverul de autorizare respinge ID-JAG-urile nevalide: emitent greșit, `aud`, `resource`, `client_id`, `typ`, sau cheie de semnare greșită, expirat, fără subiect ori cu un domeniu de aplicare care depășește ID-JAG-ul | `test_as_rejects_id_jag_claim_violations` |
| IdP aplică politica de grup și regulile audienței la schimbul de tokenuri | `test_idp_enforces_policy_on_token_exchange` |
| Acreditările clientului rămân în limita permisă fiecărui serviciu | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Ambele endpointuri de token resping mai multe metode de autentificare a clientului cu HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` și `Mcp-Name` trebuie să corespundă corpului | `test_mcp_request_headers_must_match_body` |
| Acreditări asociate emitentului | `test_credentials_keyed_by_issuer_after_server_moves` |
| Ordinea înregistrării, CIMD și DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Furnizorii SDK-ului Python MCP funcționează cu datele de test | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Auditul detectează extinderea | `test_audit_detects_each_kind_of_broadening` |
| Transcrierile și acest README corespund datelor de test | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Portul [TypeScript](solution/typescript/README.md) rulează testele cu același
audit. Din `solution/typescript`, executați `npm ci`, `npm run build`, și
`npm test`. Acestea acoperă cele trei audiențe, respingerea audienței greșite,
fallbackul și eșecul său controlat, neconcordanța RFC 9207 `iss` și tokenul de reîmprospătare
refuzat, descoperirea cu cale și acreditările asociate emitentului.

## Încercați cu un tenant real

Pentru a repeta laboratorul cu un furnizor real de identitate, verificați mai întâi metadatele
publicate. Căutați `authorization_grant_profiles_supported` pe serverul de autorizare MCP și
pe IdP. Dacă lipsește oricare dintre ele, furnizorul nu acceptă EMA, iar `identity_chaining_requested_token_types_supported`
clientul ar trebui să folosească fallbackul, ca în transcrierea 04. Apoi comparați tokenurile decodate
cu tabelul din
Fiecare token din laborator [Fiecare token din laborator](#every-token-in-the-lab).

> [!NOTE]
> Acest laborator nu a fost rulat cu Microsoft Entra ID, Okta sau cu vreun alt
> IdP găzduit. Dacă un anumit furnizor emite ID-JAG-uri și cu ce revendicări, rămâne
> **NEVERIFICAT** aici. Lecția [Entra ID](../mcp-security-entra/README.md)
> prezintă o configurare funcțională de delegare a utilizatorului cu un tenant real.

## Ce nu verifică acest laborator

Aceste aspecte nu au fost incluse în rularea testelor și fiecare este marcat **NEVERIFICAT**:

- Comportamentul furnizorilor reali de identitate, inclusiv Microsoft Entra ID și Okta.
- Rețelistică reală și TLS. Toate solicitările sunt apeluri de funcții în același proces.
- Părți ale laboratorului Python pe care portul TypeScript nu le reproduce, precum
  testele furnizorului SDK și înregistrarea CIMD și DCR. README-ul său le enumeră.
- Verificarea sintaxei Markdown și redarea Mermaid a acestui README.
- Conformitatea completă a serverului MCP. Serverul cu date de test răspunde `tools/call` doar.
  Obiectul său capabilities este cel pe care l-ar include un rezultat de tip `server/discover` rezultat,
  dar nu oferă metoda `server/discover` .
- Afirmații SAML sau tokenuri de reîmprospătare ale IdP ca subiect al schimbului de tokenuri.
- Gestionarea cheilor în producție. Datele de test generează chei temporare la pornire.

## Legătura cu alte lecții

- [Securitatea MCP](../../02-Security/README.md) prezintă OAuth pentru MCP și include
  exemplul TypeScript CIMD și DCR.
- [Entra ID](../mcp-security-entra/README.md) emite tokenuri generice de acces Entra
  pentru delegarea utilizatorului. Nu prezintă schimbul ID-JAG.
- [Demonstrația OAuth 2.0](../mcp-oauth2-demo/README.md) rulează un server de autorizare Spring
  cu `client_credentials`. Este anterioară contractului extensiei pentru acreditările clientului,
  precum audiența afirmației clientului.

## Proveniența surselor

Verificat la 2026-12-03 față de paginile publicate de mai jos. Ambele extensii de
autorizare sunt listate ca **Stabile** în
[prezentarea generală a extensiilor](https://modelcontextprotocol.io/extensions/overview).

### Surse normative

| Subiect | Sursă | Stare |
| --- | --- | --- |
| EMA: schimb de tokenuri `audience` și `resource` (OBLIGATORIU), audiența tokenului de acces (OBLIGATORIU), descoperire prin `authorization_grant_profiles_supported` | [Prezentarea generală EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Specificația EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) secțiunile 4, 5.1, 6 | SEP-990, stabil |
| Formatul ID-JAG, `typ` `oauth-id-jag+jwt`, fără token de reîmprospătare (NU AR TREBUI), metadatele IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) secțiunile 4.4.1, 4.4.3, 7 | Internet-Draft IETF |
| Acreditările clientului: afirmație `iss`, `sub`, și `aud` (doar emitentul), capacitatea clientului în `_meta`, anunțarea opțională de către server | [Acreditările clientului OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [specificația 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, stabil |
| Extensiile sunt opționale; folosiți fallbackul sau respingeți dacă nu sunt acceptate | [Prezentarea generală a extensiilor](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Actual |
| Ordinea descoperirii emitentului cu cale (OBLIGATORIU), emitentul exact din metadate (OBLIGATORIU) | [Descoperirea serverului de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (POATE), fără a presupune existența unui token de reîmprospătare (NU TREBUIE), nu în metadatele resursei (NU AR TREBUI) | [Tokenuri de reîmprospătare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Solicitarea de escaladare cere reuniunea domeniilor de aplicare | [Fluxul de autorizare pentru escaladare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Răspunsul de autorizare `iss` validare (OBLIGATORIU), fără normalizare (NU TREBUIE) | [Validarea răspunsului de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Ordinea înregistrării (AR TREBUI), `application_type` (OBLIGATORIU), acreditări asociate emitentului (OBLIGATORIU) | [Înregistrarea clientului](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR este depreciat |
| Reîmprospătarea nu poate extinde domeniul de aplicare | [RFC 6749 secțiunea 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| URL-urile metadatelor și emitentul coincid | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) secțiunile 3.1 și 3.3 | RFC |
| Token de acces `typ` `at+jwt` și `iss` și `aud` verificări | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) secțiunea 4 | RFC |
| Schimb de tokenuri, grant JWT bearer și afirmații client, PKCE, indicatori de resurse, metadate ale resurselor protejate | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Practici de laborator, nu specificații

- Eroarea `user_delegation_required` și regula conform căreia tokenurile de serviciu nu pot
  apela instrumente de utilizator sunt politici ale serverului acestui laborator.
- Politica IdP pentru grupuri, limitele domeniilor de aplicare per serviciu și
  alegerea serverului de autorizare de a elimina `offline_access` sunt configurări ale datelor de test.
- Reautorizarea cu aceleași domenii de aplicare după refuzarea unui token de reîmprospătare este o practică sigură
  care decurge din cerința de mai sus. Specificația nu
  prescrie ce face clientul în continuare.
- Refuzul unui ID de client care corespunde unui subiect de utilizator, respingerea afirmațiilor
  reutilizate și limitarea duratei de viață a afirmației la 300 de secunde sunt opțiuni
  de consolidare a securității.
- `X-Fixture-User` reprezintă o sesiune de browser. Serverele de autorizare reale
  folosesc cookie-uri și o pagină de autentificare.

Reveniți la [Subiecte avansate](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->