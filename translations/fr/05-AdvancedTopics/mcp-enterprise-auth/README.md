# Qui a émis ce jeton et à qui est-il destiné ?

> Cette leçon porte sur [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chaque jeton d’accès répond à deux questions : qui l’a émis et à qui est-il destiné ? Dans
ce lab, vous exécutez côte à côte trois façons d’obtenir un jeton pour un serveur MCP,
à partir de fixtures locales. Vous examinez ensuite l’émetteur (`iss`), le sujet
(`sub`)et l’audience (`aud`)de chaque jeton, et vous voyez les serveurs rejeter les jetons qui
répondent mal à l’une ou l’autre question.

Imaginez un immeuble de bureaux. Un **badge visiteur** correspond à une délégation d’utilisateur : l’accueil
l’imprime pour un invité, pour un étage, après que l’invité s’est connecté. Un **fourgon de
livraison** correspond aux identifiants client : il permet à un véhicule d’entrer, mais personne ne se trouve derrière
le volant, donc il ne peut ouvrir le bureau de personne. Un **badge d’employé** émis par le siège
correspond à l’autorisation gérée par l’entreprise (EMA): le siège se porte garant de l’
employé, et l’accueil local échange cette lettre contre un badge d’accès à un étage. Personne
n’utilise la lettre du siège pour ouvrir directement une porte.

Le lab couvre deux extensions d’autorisation stables, une modification de la façon dont les clients
découvrent les métadonnées, ainsi que les vérifications qui empêchent l’utilisation abusive des jetons :

- [Autorisation gérée par l’entreprise](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, stable)
- [Identifiants client OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, stable)
- [Découverte du serveur d’autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  pour les émetteurs avec un chemin (SEP-2351)
- [Jetons d’actualisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  que le serveur d’autorisation peut refuser d’émettre (SEP-2207)
- Vérifications de l’émetteur dans la réponse d’autorisation
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), et identifiants client
  conservés par émetteur

> [!IMPORTANT]
> Tout ce qui suit est une fixture pédagogique. Le fournisseur d’identité, les
> serveurs d’autorisation et les serveurs MCP sont des objets Python qui signent des jetons avec des clés
> ES256 temporaires et une horloge fixe. Les requêtes ne quittent jamais le processus. Ne copiez pas les
> fixtures en production. Utilisez plutôt votre fournisseur d’identité et le SDK MCP.

## Objectifs pédagogiques

- Représenter les trois flux : délégation d’utilisateur avec code d’autorisation et PKCE,
  de machine à machine (M2M) avec l’extension des identifiants client, et l’
  échange d’une assertion d’identité contre un jeton d’accès.
- Nommer l’émetteur, le sujet et l’audience de chaque jeton dans chaque flux, et
  expliquer pourquoi le jeton d’ID, l’ID-JAG et le jeton d’accès ont trois
  audiences différentes.
- Distinguer une identité de service d’un utilisateur délégué par le fournisseur d’identité
  d’entreprise (IdP).
- Détecter quand un serveur d’autorisation n’annonce pas une extension et revenir
  au flux principal ou échouer proprement.
- Construire les URL de métadonnées pour un émetteur avec un chemin, dans l’ordre exigé par MCP.
- Gérer le refus d’émission d’un jeton d’actualisation par un serveur d’autorisation,
  sans demander davantage d’accès.
- Distinguer les trois vérifications d’émetteur : émetteur des métadonnées, émetteur de la réponse
  d’autorisation et émetteur du jeton d’accès.
- Associer les identifiants client à l’émetteur du serveur d’autorisation et les enregistrer dans
  l’ordre recommandé.

## Prérequis

Lisez les sections OAuth de [la sécurité MCP](../../02-Security/README.md). La
[leçon sur Entra ID](../mcp-security-entra/README.md) et la
[démo OAuth 2.0](../mcp-oauth2-demo/README.md) présentent un véritable locataire et un serveur d’autorisation Spring.
Ce lab n’a besoin ni de l’un ni de l’autre.

| Langage | Environnement d’exécution | SDK épinglé | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solution Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Aucun ; TypeScript `6.0.3` pour la compilation | [Solution TypeScript](solution/typescript/README.md) |
| HTTP | N’importe quel lecteur Markdown | Aucun | [Transcriptions](#run-the-lab) |

Aucune ressource cloud, aucun compte ni accès réseau ne sont nécessaires. Le portage TypeScript
exécute le contrat principal avec les mêmes émetteurs locaux. Il ne reprend pas
tous les tests Python ; consultez son README.

Prévoyez de 60 à 90 minutes.

## Découvrir les parties prenantes

| Partie | Identifiant | Rôle |
| --- | --- | --- |
| IdP d’entreprise | `https://idp.example.com` | Authentifie les utilisateurs et émet des jetons d’ID et des ID-JAG |
| Serveur d’autorisation MCP, locataire 1 | `https://auth.example.com/tenant1` | Émet des jetons d’accès pour les deux serveurs MCP. Son émetteur comporte un chemin. |
| Serveur d’autorisation MCP, locataire 2 | `https://auth.example.com/tenant2` | Utilisé uniquement lors du déplacement du serveur de notes |
| Serveur MCP A | `https://mcp.example.com/notes` | Outils de notes : `list_my_notes`, `create_note`, `index_stats` |
| Serveur MCP B | `https://mcp.example.com/reports` | Outil de rapports : `nightly_summary` |
| Utilisateurs | `00u-alice` (finance), `00u-bob` (ventes) | La politique d’entreprise autorise la lecture et l’écriture pour finance, et la lecture seule pour ventes |

Les clients sont `notes-desktop` (une application de bureau à laquelle un utilisateur se connecte),
`notes-agent` (un agent IA dont l’IdP d’entreprise se porte garant), et deux services
sans utilisateur : `notes-indexer` et `nightly-report-bot`.

## Trois façons d’obtenir un jeton d’accès

### Délégation d’utilisateur avec code d’autorisation et PKCE

Il s’agit du flux MCP principal. Alice utilise une application de bureau. L’application redirige son navigateur
vers le serveur d’autorisation MCP avec un défi PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) et un paramètre `resource`
parameter ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) qui désigne le
serveur MCP. Le jeton d’accès renvoyé concerne Alice et est destiné à ce seul
serveur.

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

Lorsque `create_note` renvoie `403 insufficient_scope`, l’application exécute le flux de
[renforcement de l’authentification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
et demande l’union de ce qu’elle avait demandé auparavant et de ce que le défi
désigne (SEP-2350). Voir la [transcription 01](transcripts/01-user-delegation.md).

### Machine à machine avec l’extension des identifiants client

Une tâche nocturne n’a pas d’utilisateur. Elle prouve sa propre identité au moyen d’une assertion client
signée ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) et utilise
la `client_credentials` subvention. Il n’y a ni navigateur ni écran de consentement.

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

Voir la [transcription 02](transcripts/02-client-credentials.md). Elle présente également
`notes-indexer`, un deuxième service qui s’authentifie avec un secret client.

### Autorisation gérée par l’entreprise

Alice s’est déjà connectée à un agent IA via l’IdP de son entreprise ; l’agent
détient donc son jeton d’ID. L’agent demande à l’IdP d’échanger ce jeton d’ID contre une
subvention JWT d’assertion d’identité (ID-JAG) au moyen de l’échange de jetons
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Il présente ensuite
l’ID-JAG au serveur d’autorisation MCP avec la subvention de porteur JWT. Alice ne voit
aucun écran de consentement, et la politique de l’IdP décide de ce que l’agent peut faire.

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

Voir la [transcription 03](transcripts/03-enterprise-managed-authorization.md). Sa
dernière requête envoie directement l’ID-JAG au serveur MCP, qui le rejette.

## Lire l’émetteur et l’audience de chaque jeton

### Émetteurs et audiences dans l’échange ID-JAG

Trois jetons, deux émetteurs, trois audiences. Chaque jeton n’est valable qu’au
saut suivant. Les libellés correspondent aux valeurs réelles des claims de la fixture, et un test
les compare aux jetons transmis.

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

- Le **jeton d’ID**'a pour audience le client SSO (`notes-agent-sso`). Il prouve que
  Alice s’est connectée à l’agent. Il n’est valable nulle part ailleurs.
- L’ **ID-JAG**'a pour audience l’émetteur du serveur d’autorisation MCP. La spécification EMA
  indique que l’échange de jetons `audience` "**DOIT** être l’identifiant de l’émetteur du Resource Authorization Server », et que le
  paramètre `resource`, s’il est défini,
  "**DOIT** être l’identifiant de ressource du serveur MCP »
  ([section 4 de l’EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Le **jeton d’accès**'a pour audience le serveur MCP. Le serveur d’autorisation
  "**DOIT**" le limiter « au serveur MCP identifié par le claim `resource` audience
  dans l’ID-JAG » (section 5.1 de l’EMA).

Le serveur MCP n’accepte que les `at+jwt` jetons
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) provenant de son propre serveur d’autorisation, avec lui-même comme audience. C’est pourquoi il n’accepte jamais
un ID-JAG, même si Alice est le sujet des deux jetons.
an ID-JAG, even though Alice is the subject of both.

### Émetteurs et audiences dans le contrat des identifiants client

En M2M, le client émet sa propre assertion, et aucun utilisateur n’intervient.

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

L’extension des identifiants client précise que les paramètres `iss` et `sub` de l’assertion sont l’
ID client, et que son paramètre `aud` est l’identifiant de l’émetteur du serveur d’autorisation, « comme
seule valeur », et non l’URL du point de terminaison de jeton
([Identifiants client OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
La fixture rejette une assertion destinée au point de terminaison de jeton, et elle
rejette une assertion rejouée.

### Tous les jetons du lab

| Jeton | Émetteur (`iss`) | Sujet (`sub`) | Audience (`aud`) | Agit pour le compte de | Vérifié par |
| --- | --- | --- | --- | --- | --- |
| Jeton d’accès de délégation d’utilisateur | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, par l’intermédiaire de `notes-desktop` | Serveur MCP A |
| Assertion client | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Personne. Elle prouve l’identité du client. | Serveur d’autorisation MCP |
| Jeton d’accès des identifiants client | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Le service lui-même | Serveur MCP B |
| Jeton d’ID | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, qui se connecte à l’agent | L’agent |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, par l’intermédiaire du `notes-agent` | serveur d’autorisation MCP |
| Jeton d’accès EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, par l’intermédiaire du `notes-agent` | serveur MCP A |

Un jeton destiné au serveur B est rejeté par le serveur A, tout comme un jeton ayant les deux
serveurs dans son audience, un jeton du locataire 2, un jeton désignant l’émetteur racine
`https://auth.example.com`et un jeton expiré. Chacun est rejeté.
`401 invalid_token`.

## Identité de service ou délégation d’utilisateur

Les deux extensions évitent le navigateur, d’où le risque de les confondre. La différence est
l’identité concernée par le jeton. Ici, `notes-indexer` utilise les identifiants client et
`notes-agent` utilise l’EMA sur le même serveur de notes.

| Question | Identifiants client (identité de service) | Autorisation gérée par l’entreprise (délégation d’utilisateur) |
| --- | --- | --- |
| Extension | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| Qui lance le flux | Une tâche planifiée, sans utilisateur présent | Alice, par l’intermédiaire d’un agent IA auquel elle s’est connectée |
| Qui se porte garant de l’appelant | Le client lui-même, avec un secret ou une assertion signée | L’IdP d’entreprise, avec un ID-JAG concernant Alice |
| Subvention sur le serveur d’autorisation MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Redirection du navigateur | Aucune | Aucune. L’agent ne visite jamais le point de terminaison d’autorisation du serveur MCP. |
| Jeton d’accès `sub` | `notes-indexer`, le client | `00u-alice`, l’utilisateur |
| Jeton d’accès `client_id` | `notes-indexer` | `notes-agent` |
| Jeton d’accès `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Qui fixe les limites des portées | Les autorisations accordées par le serveur d’autorisation à ce client (`notes:read`) | La politique de l’IdP pour le groupe de l’utilisateur, puis le serveur d’autorisation |
| `list_my_notes` (agit pour un utilisateur) | 403 `user_delegation_required` | 200, agissant pour le compte `00u-alice` |
| `index_stats` (outil de service) | 200, aucun utilisateur : le service agit en son nom propre | 200, en agissant pour le compte de `00u-alice` |
| Jeton d’actualisation | Aucun. Demandez un nouveau jeton avec les mêmes identifiants. | Aucun. Obtenez un nouvel ID-JAG auprès de l’IdP. |

Un jeton d’identifiants client a `sub` égal à `client_id`. Le serveur de notes
traite cela comme « aucun utilisateur » et refuse les outils qui agissent pour le compte d’un utilisateur. C’est une
règle du serveur dans ce labo, pas une règle de l’extension. Votre serveur décide quels
outils un service peut appeler. Ne laissez jamais un ID client qui correspond par hasard au
sujet d’un utilisateur agir en tant que cet utilisateur ; le serveur d’autorisation de ce labo refuse d’
enregistrer un tel client.

La politique fonctionne de la même manière avec EMA. Bob travaille aux ventes, donc l’IdP ne lui accorde que
`notes:read` en lecture seule. Lorsque `create_note` demande `notes:write`, l’agent passe
à une étape supérieure, l’IdP maintient l’accès en lecture seule et l’agent s’arrête avec
`403 insufficient_scope` au lieu de réessayer.

## Négocier l’extension et prévoir un repli si elle est absente

Les extensions sont facultatives : « Les extensions sont facultatives et ne sont jamais actives par défaut »
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Chaque partie indique ce qu’elle prend en charge :

- Le client inclut l’extension dans le
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`de chaque requête. Les
  transcriptions le montrent dans chaque `tools/call`.
- Pour EMA, le client vérifie les métadonnées du serveur d’autorisation MCP afin d’y trouver
  `urn:ietf:params:oauth:grant-profile:id-jag` dans
  `authorization_grant_profiles_supported` (section 6 d’EMA), et les métadonnées de l’IdP pour
  métadonnées pour `urn:ietf:params:oauth:token-type:id-jag` dans
  `identity_chaining_requested_token_types_supported`.
- Pour les identifiants client, le serveur d’autorisation répertorie `client_credentials`
  dans `grant_types_supported`. Un serveur MCP peut également annoncer l’extension dans
  ses `server/discover` capacités, ce que l’extension qualifie de facultatif, mais
  recommandé.

Lorsqu’une partie ne prend pas en charge une extension, « la partie qui la prend en charge doit
soit revenir au comportement du protocole de base, soit rejeter la requête avec une
erreur appropriée si l’extension est obligatoire »
([Dégradation gracieuse](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Le labo teste les deux issues :

| Situation | Action du client | Accès accordé |
| --- | --- | --- |
| Le serveur d’autorisation n’annonce pas le profil ID-JAG et l’agent dispose d’un mécanisme de repli | Utilise le flux de code d’autorisation de base. Il n’appelle jamais l’IdP. | La même `notes:read` chose qu’il aurait demandée |
| La même chose, mais l’agent exige EMA | Lève `ExtensionUnavailable` une erreur avant d’envoyer une quelconque requête de jeton | Rien |
| Le serveur d’autorisation ne prend pas en charge `client_credentials` | Lève `ExtensionUnavailable`une erreur. Aucun identifiant n’est envoyé. | Rien |
| Le serveur MCP n’annonce pas l’extension d’identifiants client | Fonctionne quand même : les métadonnées du serveur d’autorisation déterminent | `reports:read` uniquement |

Le repli ne signifie jamais demander davantage. Le client de repli demande les
portées indiquées par le serveur MCP, et non tout ce que l’extension aurait pu autoriser. Voir la
[transcription 04](transcripts/04-extension-not-advertised.md).

## Découvrir les métadonnées d’un émetteur avec chemin

L’émetteur du locataire 1 comporte un chemin : `https://auth.example.com/tenant1`. Il existe deux
façons d’insérer un `/.well-known/` nom dans une URL de ce type :

- **Insertion dans le chemin** place le nom bien connu entre l’hôte et le chemin.
- **Ajout au chemin** ajoute le nom bien connu après le chemin.

Pour les URL d’émetteur comportant des composants de chemin, « les clients **DOIVENT** essayer les points de terminaison dans l’ordre de priorité
suivant »
([Découverte du serveur d’autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Métadonnées du serveur d’autorisation OAuth 2.0 avec insertion dans le chemin :
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Découverte OpenID Connect avec insertion dans le chemin :
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Découverte OpenID Connect avec ajout au chemin :
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Pour un émetteur sans chemin, comme l’IdP, le client essaie
`/.well-known/oauth-authorization-server` puis
`/.well-known/openid-configuration` à la racine.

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

La fixture peut fournir les métadonnées du locataire 1 à l’une des trois URL. Elle
fournit aussi un leurre à la racine de l’hôte qui indique l’émetteur `https://auth.example.com`
et propose une `notes:admin` portée. Le client s’arrête à la première `200`, ne
demande jamais l’URL racine et refuse tout document dont le `issuer` n’est pas exactement
l’émetteur recherché. La spécification indique que si les émetteurs diffèrent,
« le client **NE DOIT PAS** utiliser les métadonnées ». Le SDK MCP Python construit la même
liste, et un test compare les deux. Voir la
[transcription 05](transcripts/05-pathful-issuer-discovery.md), où les deux premières
URL renvoient `404`.

## Ne comptez pas sur un jeton d’actualisation

Les [règles relatives aux jetons d’actualisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(du SEP-2207) donnent une autorisation aux clients, pas une garantie. Un client "**PEUT** ajouter
`offline_access` à la `scope` « paramètre » lorsque le serveur d’autorisation répertorie
cet élément dans `scopes_supported`, et il "**NE DOIT PAS** supposer que des jetons d’actualisation seront
délivrés ; le serveur d’autorisation conserve toute latitude. » Les serveurs MCP "**NE DEVRAIENT PAS**" répertorier
`offline_access` dans leurs métadonnées de ressource protégée.

Le locataire 1 répertorie `offline_access` et la `refresh_token` autorisation, mais dans ce
scénario il refuse d’en délivrer un. Il accorde `notes:read` et omet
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

Le client ne réessaie pas avec des portées supplémentaires et n’envoie pas de requête d’actualisation
sans disposer d’un jeton. À l’expiration du jeton d’accès, il s’autorise à nouveau
avec exactement les portées demandées la première fois. Voir la
[transcription 06](transcripts/06-refresh-token-declined.md).

Deux règles connexes s’appliquent partout dans le labo :

- Un jeton d’actualisation n’élargit jamais la portée. Une demande d’actualisation qui demande davantage que l’
  autorisation initiale est rejetée par `invalid_scope`
  ([la section 6 de la RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  un jeton d’actualisation ne peut pas être transféré vers une autre ressource, et chaque jeton d’actualisation renouvelé
  ne fonctionne qu’une fois. Pour obtenir une portée plus large, il faut toujours redemander à l’utilisateur.
- Les jetons d’accès EMA ne sont accompagnés d’aucun jeton d’actualisation. Le serveur d’autorisation
  « NE DEVRAIT PAS renvoyer de jeton d’actualisation » pour un ID-JAG, et le client obtient un nouvel
  ID-JAG lorsque le jeton d’accès expire
  ([section 4.4.3 d’ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Vérifier trois émetteurs distincts

Le terme « émetteur » intervient dans trois vérifications distinctes, chacune bloquant une attaque différente :
Vérification

| Comparer | Avec | Règle | En cas de non-correspondance | Émetteur des métadonnées |
| --- | --- | --- | --- | --- |
| dans le document de métadonnées | `issuer` L’émetteur à partir duquel vous avez construit l’URL | section 3.3 de la RFC 8414 | [Ne pas utiliser les métadonnées](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Émetteur de la réponse d’autorisation |
| dans la redirection vers votre application | `iss` L’émetteur vers lequel vous avez envoyé l’utilisateur | section 2.4 de la RFC 9207 | [Ne pas échanger le code et ne pas afficher l’erreur](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Émetteur du jeton d’accès |
| revendication dans le jeton | `iss` Le propre serveur d’autorisation du serveur MCP | section 4 de la RFC 9068 | [La deuxième vérification bloque une attaque par confusion, dans laquelle un serveur d’autorisation malveillant](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

incite votre application à lui envoyer le code d’un autre serveur. Les clients MCP
DOIVENT "**appliquer la validation de la section 2.4 de la RFC 9207 avant de transmettre le**
code d’autorisation à un point de terminaison de jeton » et comparer par simple
comparaison de chaînes, sans conversion de casse ni normalisation de la barre oblique finale
Validation de la réponse d’autorisation
([dans la réponse](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` Action du client | Présent |
| --- | --- | --- |
| `true` | Comparer à l’émetteur enregistré | Absent |
| `true` | Rejeter la réponse | présent ou absent |
| `false` Présent | Comparer à l’émetteur enregistré | présent ou absent |
| `false` Absent | Continuer | Les tests du labo exécutent chaque ligne de ce tableau avec le |

du SDK MCP Python, et vérifient qu’une non-correspondance arrête le
`validate_authorization_response_iss`client avant toute requête de jeton. L’exemple TypeScript dans
Sécurité MCP
[applique les mêmes](../../02-Security/samples/cimd-dcr-auth/README.md) vérifications dans
« une non-correspondance d’émetteur doit interrompre le processus avant l’échange de jeton ».
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
Le sujet d’un jeton ne vous indique pas qui l’a émis. L’ID-JAG et le jeton d’accès concernent tous deux

> [!WARNING]
> l’utilisateur
> . Vérifiez toujours `00u-alice`et `iss`, `aud`ensemble, et ne faites confiance qu’aux émetteurs que vous avez configurés. `typ`
> Enregistrer une fois par serveur d’autorisation

## Les clients qui prennent en charge toutes les options

DEVRAIENT "**s’enregistrer dans cet ordre**" Informations client préenregistrées pour ce serveur d’autorisation.
([Un document de métadonnées d’ID client](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. CIMD
2. , lorsque le serveur d’autorisation définit (Enregistrement dynamique du client)DCR
   `client_id_metadata_document_supported`.
3. , désormais obsolète et conservé pour (compatibilité ascendante.)Demander à l’utilisateur.
   Les identifiants appartiennent au serveur d’autorisation qui les a émis. Les clients
4. DOIVENT

associer ces identifiants au serveur d’autorisation spécifique
"**qui les a émis, en les indexant par l’** identifiant du serveur d’autorisation », et
NE DOIVENT PAS `issuer` réutiliser des identifiants client provenant d’un autre serveur d’autorisation »
"**même page, Liaison au serveur d’autorisation** Dans
(la).

transcription 07 [, le serveur de notes passe du locataire 1 au locataire 2. Trois clients de bureau détiennent](transcripts/07-client-registration.md)des identifiants émis par le locataire 1, donc aucun ne les envoie au locataire 2 :
Le client CIMD utilise son ID client HTTPS, qui fonctionne sur tout serveur d’autorisation `notes-desktop`,
prenant en charge CIMD. Il n’appelle jamais le point de terminaison d’enregistrement.

- Un client DCR qui omet
  est rejeté, car OIDC
- le considère comme `application_type` obligatoire et une
  application ne peut pas utiliser d’URI de redirection en boucle locale. Les clients DCR `web` DOIVENT `web` spécifier un URI de redirection approprié
  Un client DCR qui envoie "**réussit et stocke le** nouvel ID client sous l’émetteur du locataire 2. `application_type`".
- DCR ne peut pas non plus créer une identité de service. Le serveur d’autorisation de ce `application_type: "native"` labo n’enregistre que des clients publics avec les autorisations
  et

, et un document CIMD ne peut pas s’octroyer
Envoyer des métadonnées de requête que le serveur peut vérifier `authorization_code` Chaque requête MCP des transcriptions comporte
`refresh_token` ainsi que
`client_credentials`.

## des en-têtes à côté du corps JSON-RPC

HTTP à flux continu `Mcp-Method` Le serveur MCP fixture vérifie le jeton, puis rejette une requête dont les en-têtes `Mcp-Name`
ne concordent pas avec le corps, avec HTTP
([et une erreur JSON-RPC](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
, avant d’
exécuter le moindre outil. Le `400` client envoie aussi sa version de protocole et les informations client dans `-32020`à chaque
requête, car aucune session ne les mémorise.
Exécuter le labo `_meta` Suivez la
solution Python

## pour la configuration, puis lancez la

démo depuis [Le démonstrateur exécute huit scénarios et affiche un rapport JSON. Les transcriptions HTTP](solution/python/README.md) validées montrent les mêmes requêtes sur le réseau :
Transcription `solution/python`:

```powershell
python -W error demo.py
```

Éléments à vérifier
01 Délégation utilisateur

| PKCE, | dans la redirection, passage à un niveau supérieur vers |
| --- | --- |
| [02 Identifiants client](transcripts/01-user-delegation.md) | Assertion client, `resource`, `iss` est égal à `notes:read notes:write` |
| [03 Autorisation gérée par l’entreprise](transcripts/02-client-credentials.md) | Échange de jetons `sub` , autorisation JWT bearer, ID-JAG rejeté par le serveur MCP `client_id`, `403 user_delegation_required` |
| [04 Extension non annoncée](transcripts/03-enterprise-managed-authorization.md) | Aucune requête à l’IdP, repli sur le flux de code d’autorisation `audience`05 Découverte d’un émetteur avec chemin |
| [Deux](transcripts/04-extension-not-advertised.md) | réponses, puis métadonnées à la troisième URL |
| [Réponses, puis métadonnées à la troisième URL](transcripts/05-pathful-issuer-discovery.md) | Deux `404` réponses, puis métadonnées à la troisième URL |
| [Jeton d’actualisation refusé](transcripts/06-refresh-token-declined.md) | `offline_access` demandé, `notes:read` accordé, nouvelle autorisation |
| [Enregistrement du client](transcripts/07-client-registration.md) | CIMD, puis une requête DCR rejetée `application_type` `native` |

### Résultat attendu

Le rapport est abrégé ici : certaines clés sont omises, et chaque valeur affichée
correspond exactement à la démo. Un test compare ce bloc à `demo.py`.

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

## Vérifier le comportement

Depuis `solution/python`, exécutez :

```powershell
python -W error -m pytest -q
```

Attendez-vous à 33 tests réussis. Chaque test se termine par un audit qui lit le journal des
requêtes, vérifie chaque jeton émis ou accepté et le compare aux
limites définies dans la configuration : les portées définies par chaque serveur MCP, les limites de chaque
service et la politique IdP de chaque groupe. Une actualisation est également vérifiée
par rapport à l’autorisation dont elle provient. Aucun test ne peut donc réussir si un flux
élargit discrètement les accès, et un méta-test prouve que l’audit détecte chaque type d’élargissement.

| Critère | Test |
| --- | --- |
| Les émetteurs et les audiences du diagramme d’échange ID-JAG correspondent aux jetons réels | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Les émetteurs et les audiences du diagramme du contrat Client Credentials correspondent aux jetons réels | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Le tableau sur l’identité du service par opposition à la délégation utilisateur correspond aux fixtures | `test_c2_service_identity_versus_user_delegation_table` |
| Métadonnées locales uniquement, sockets désactivées | `test_c3_all_metadata_comes_from_local_fixtures` |
| Émetteur avec chemin : insertion, puis ajout, dans l’ordre SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Le serveur d’autorisation refuse un jeton d’actualisation, et le client renouvelle l’autorisation avec les mêmes portées | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Délégation utilisateur avec PKCE et `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Trois audiences distinctes, et le serveur MCP n’accepte jamais un ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Un jeton avec une audience incorrecte est rejeté | `test_wrong_audience_token_rejected` |
| Solution de repli lorsque EMA n’est pas annoncée | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Client Credentials non pris en charge | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` l’incohérence est rejetée avant la requête de jeton | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Trois vérifications d’émetteur sont distinctes | `test_three_issuer_checks_are_distinct` |
| Une actualisation n’élargit jamais la portée | `test_refresh_never_broadens_scope` |
| EMA renouvelle avec un nouvel ID-JAG, et non avec un jeton d’actualisation | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Le serveur d’autorisation rejette les ID-JAG incorrects : mauvais `aud`, `resource`, `client_id`, `typ`, ou clé de signature, expiré, sans sujet, ou avec une portée dépassant celle de l’ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| L’IdP applique la politique de groupe et les règles d’audience lors de l’échange de jetons | `test_idp_enforces_policy_on_token_exchange` |
| Client Credentials reste dans les limites autorisées pour chaque service | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Les deux points de terminaison de jeton rejettent plusieurs méthodes d’authentification du client avec HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` et `Mcp-Name` doivent correspondre au corps | `test_mcp_request_headers_must_match_body` |
| Identifiants associés à l’émetteur | `test_credentials_keyed_by_issuer_after_server_moves` |
| Ordre d’enregistrement, CIMD et DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Les fournisseurs du SDK Python MCP fonctionnent avec les fixtures | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| L’audit détecte les élargissements | `test_audit_detects_each_kind_of_broadening` |
| Les transcriptions et ce README correspondent aux fixtures | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Le [port TypeScript](solution/typescript/README.md) exécute les tests avec le
même audit. Depuis `solution/typescript`, exécutez `npm ci`, `npm run build`, et
`npm test`. Ils couvrent les trois audiences, le rejet d’une audience incorrecte, la
solution de repli et son échec propre, l’incohérence RFC 9207 `iss` et le jeton d’actualisation
refusé, la découverte avec chemin et les identifiants associés à l’émetteur.

## Essayez avec un véritable tenant

Pour répéter le labo avec un véritable fournisseur d’identité, vérifiez d’abord ses
métadonnées publiées. Recherchez `authorization_grant_profiles_supported` sur le serveur d’autorisation
MCP et `identity_chaining_requested_token_types_supported`
sur l’IdP. Si l’un des deux manque, le fournisseur ne prend pas en charge EMA et votre
client doit utiliser la solution de repli comme dans la transcription 04. Comparez ensuite les jetons décodés
au tableau de [Chaque jeton du labo](#every-token-in-the-lab).

> [!NOTE]
> Ce labo n’a pas été exécuté avec Microsoft Entra ID, Okta ou un autre
> IdP hébergé. Le fait qu’un fournisseur donné émette des ID-JAG, et avec quelles revendications, n’est
> **PAS VÉRIFIÉ** ici. La leçon [Entra ID](../mcp-security-entra/README.md)
> présente une configuration fonctionnelle de délégation utilisateur avec un véritable tenant.

## Ce que ce labo ne vérifie pas

Ces éléments ne font pas partie des tests exécutés, et chacun est marqué **PAS VÉRIFIÉ**:

- Le comportement des fournisseurs d’identité réels, notamment Microsoft Entra ID et Okta.
- Les communications réseau réelles et TLS. Toutes les requêtes sont des appels de fonction en processus.
- Les parties du labo Python que le port TypeScript ne reproduit pas, comme
  les tests du fournisseur SDK ainsi que l’enregistrement CIMD et DCR. Le README les énumère.
- La vérification de la syntaxe Markdown et le rendu Mermaid de ce README.
- La conformité complète du serveur MCP. Le serveur fixture répond `tools/call` uniquement.
  Son objet capabilities est celui qu’un résultat `server/discover` contiendrait,
  mais il ne fournit pas la méthode `server/discover` .
- Les assertions SAML ou les jetons d’actualisation IdP comme sujet de l’échange de jetons.
- La gestion des clés en production. Les fixtures génèrent des clés temporaires au démarrage.

## Lien avec les autres leçons

- [Sécurité MCP](../../02-Security/README.md) présente OAuth pour MCP et propose
  l’exemple TypeScript CIMD et DCR.
- [Entra ID](../mcp-security-entra/README.md) émet des jetons d’accès Entra génériques pour la
  délégation utilisateur. L’échange ID-JAG n’y est pas présenté.
- [Démo OAuth 2.0](../mcp-oauth2-demo/README.md) exécute un serveur d’autorisation
  Spring avec `client_credentials`. Elle est antérieure au contrat de l’extension
  Client Credentials, par exemple l’audience de l’assertion du client.

## Provenance des sources

Vérifié le 2026-12-03 par rapport aux pages publiées ci-dessous. Les deux extensions
sont indiquées comme **stables** dans la
[présentation des extensions](https://modelcontextprotocol.io/extensions/overview).

### Sources normatives

| Sujet | Source | Statut |
| --- | --- | --- |
| EMA : échange de jetons `audience` et `resource` (DOIT), audience du jeton d’accès (DOIT), découverte via `authorization_grant_profiles_supported` | [Présentation d’EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Spécification EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) sections 4, 5.1, 6 | SEP-990, stable |
| Format ID-JAG, `typ` `oauth-id-jag+jwt`, aucun jeton d’actualisation (NE DEVRAIT PAS), métadonnées IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) sections 4.4.1, 4.4.3, 7 | Internet-Draft de l’IETF |
| Client Credentials : assertion `iss`, `sub`, et `aud` (émetteur uniquement), capacité du client dans `_meta`, annonce facultative du serveur | [Client Credentials OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [Spécification 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, stable |
| Les extensions sont facultatives ; utiliser la solution de repli ou rejeter si elles ne sont pas prises en charge | [Présentation des extensions](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | En vigueur |
| Ordre de découverte d’un émetteur avec chemin (DOIT), émetteur exact des métadonnées (DOIT) | [Découverte du serveur d’autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (PEUT), aucun jeton d’actualisation présumé (NE DOIT PAS), pas dans les métadonnées de ressource (NE DEVRAIT PAS) | [Jetons d’actualisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| La demande d’élévation de privilèges demande l’union des portées | [Flux d’autorisation avec élévation de privilèges](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Validation de la réponse d’autorisation `iss` validation (DOIT), aucune normalisation (NE DOIT PAS) | [Validation de la réponse d’autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Ordre d’enregistrement (DEVRAIT), `application_type` (DOIT), identifiants associés à l’émetteur (DOIT) | [Enregistrement du client](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28 ; DCR obsolète |
| L’actualisation ne peut pas élargir la portée | [RFC 6749, section 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Correspondance des URL de métadonnées et de l’émetteur | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) sections 3.1 et 3.3 | RFC |
| Jeton d’accès `typ` `at+jwt` et `iss` et `aud` vérifications | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) section 4 | RFC |
| Échange de jetons, autorisation JWT bearer et assertions client, PKCE, indicateurs de ressource, métadonnées de ressource protégée | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Pratiques du labo, non spécifiées

- L’ `user_delegation_required` erreur et la règle selon laquelle les jetons de service ne peuvent pas
  appeler les outils utilisateur relèvent de la politique du serveur de ce labo.
- La politique de groupe de l’IdP, les limites de portée par service et le choix du serveur
  d’autorisation d’omettre `offline_access` sont des paramètres des fixtures.
- Réautoriser avec les mêmes portées après le refus d’un jeton d’actualisation est une pratique sûre
  qui découle du NE DOIT PAS ci-dessus. La spécification ne
  prescrit pas la prochaine action du client.
- Refuser un ID client correspondant à un sujet utilisateur, rejeter les assertions
  rejouées et limiter la durée de vie de l’assertion à 300 secondes sont des choix
  de renforcement de la sécurité.
- `X-Fixture-User` remplace une session de navigateur. Les véritables serveurs d’autorisation
  utilisent des cookies et une page de connexion.

Revenir aux [Sujets avancés](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->