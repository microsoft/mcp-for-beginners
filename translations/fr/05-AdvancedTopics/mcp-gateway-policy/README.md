# Politique de passerelle : autoriser la requête réellement transférée par une passerelle

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

De nombreux déploiements MCP placent une passerelle devant le serveur. La passerelle achemine,
limite le débit et autorise le trafic, souvent sans analyser le JSON. Depuis le
2026-07-28, les clients HTTP copient la méthode JSON-RPC, le nom de l’outil ou de la ressource,
ainsi que certains arguments d’outil dans des en-têtes HTTP, afin que les passerelles puissent le faire
à moindre coût. Ces en-têtes sont des déclarations du client, pas des faits. Dans ce labo,
vous créez une passerelle qui prouve que les en-têtes correspondent au corps, authentifie le
jeton, puis autorise à partir du jeton et du corps qu’elle transfère, jamais à partir
d’un en-tête seul.

Imaginez l’accueil d’un immeuble de bureaux. Votre badge visiteur indique « 3e étage,
rendez-vous avec Sam ». Le gardien vérifie que le badge correspond à la réservation dans
le registre des visiteurs, vérifie votre pièce d’identité et prend sa décision à partir de la réservation et de la pièce
d’identité. Si le badge ne correspond pas à la réservation, il vous renvoie à l’accueil,
et un badge seul n’ouvre jamais de porte.

## Objectifs d’apprentissage

- Vérifier `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name` et `Mcp-Param-*`
  par rapport au corps JSON-RPC, et rejeter toute incohérence avec HTTP 400 et `-32020`.
- Annoter un argument d’outil non secret avec `x-mcp-header` et reconnaître les
  annotations interdites par la spécification.
- Séparer l’authentification (signature, émetteur, audience, expiration) de
  l’autorisation (portées), et prouver que les en-têtes projetés n’accordent jamais l’accès.
- Renvoyer un défi `403 insufficient_scope`, puis effectuer une élévation contrôlée qui
  demande l’union des portées et gère le refus d’un utilisateur.
- Transmettre `traceparent`, `tracestate` et `baggage` de W3C à travers le saut MCP vers un
  fournisseur en aval, et supprimer les données annexes sensibles en cours de route.
- Réessayer une écriture dont la réponse a été perdue avec un nouvel identifiant de requête et la même
  clé d’opération, afin que l’écriture ne se produise qu’une fois.

## Prérequis

Terminez [Message d’accueil MCP protégé par OAuth](../mcp-oauth2-demo/README.md),
[Acheminer les requêtes d’outils MCP](../mcp-routing/README.md) et
[Requêtes sans état et identifiants explicites](../../03-GettingStarted/17-stateless-core/README.md).
L’[exemple d’autorisation CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
présente les vérifications d’en-tête et de RFC 9207 sur lesquelles s’appuie ce labo.

| Langage | Environnement d’exécution | SDK épinglé | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solution Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` et `@modelcontextprotocol/client` 2.4.0 | [Solution TypeScript](solution/typescript/README.md) |

Vous n’avez pas besoin d’un abonnement cloud, d’un fournisseur d’identité réel ni d’identifiants
de production. Tout s’exécute sur `127.0.0.1` avec un émetteur local dont la clé de signature
est publique par conception ; ne la réutilisez donc jamais. La stratégie Azure API Management
à la fin de cette leçon est un exercice facultatif non testé.

## Déroulement de la requête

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

Chaque solution comporte les mêmes quatre parties :

| Partie | Python | TypeScript | Rôle |
| --- | --- | --- | --- |
| Passerelle | `gateway.py` | `src/gateway.ts` | Valide, authentifie, autorise, enregistre une trace et transfère les octets exacts qu’elle a vérifiés. |
| Serveur MCP | `server.py` | `src/server.ts` | Expose `get_forecast(region)` et `book_slot(operation_key, region, slot)`, revérifie les portées et appelle le fournisseur. |
| Client hôte | `client.py` | `src/client.ts` | Reproduit les en-têtes, élève les portées, transmet le contexte de trace et réessaie sans risque les réponses perdues. |
| Émetteur du labo | `tokens.py` | `src/tokens.ts` | Émet et vérifie les jetons HS256, et simule un échange de consentement et de code. |

## Exécuter le labo

Depuis [`solution/python`](solution/python/README.md), installez le SDK épinglé et
exécutez le client hôte. Il démarre le fournisseur, le serveur MCP et la passerelle
sur des ports de bouclage disponibles.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Résultat attendu :

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Résultat | Ce que cela montre |
| --- | --- |
| `tools/list` | Aucun outil n’est exclu, donc les deux annotations `x-mcp-header` sont valides. |
| `same_trace` | La trace du serveur partage l’identifiant de trace de l’hôte. |
| `provider hop` | L’hôte a envoyé `tenant=contoso,user.email=alice@example.com`. Seul le membre `tenant` de la liste d’autorisation est parvenu au fournisseur. |
| `step-up consent` | Le jeton avait `forecast:read`. Le défi `book_slot` demandait `slots:book` et le client a demandé l’union des deux. |
| `book_slot` | La passerelle a supprimé la première réponse après la validation de la réservation. La nouvelle tentative a utilisé un nouvel identifiant de requête et la même clé d’opération ; le magasin a donc renvoyé la réservation existante au lieu d’en créer une deuxième. |

La solution TypeScript ne contient que des tests. Depuis
[`solution/typescript`](solution/typescript/README.md) :

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Vérifier les en-têtes de routage par rapport au corps

Un client HTTP en continu envoie ces en-têtes à chaque requête POST. Une passerelle peut
les lire sans analyser le JSON ; elle doit donc d’abord vérifier qu’ils sont exacts.

| En-tête | Source dans le corps | Obligatoire pour |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Chaque requête |
| `Mcp-Method` | `method` | Chaque requête |
| `Mcp-Name` | `params.name` | `tools/call` et `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Une méthode qui ne désigne rien, comme `tools/list` ou `server/discover`, n’a pas de
`Mcp-Name`, et la passerelle l’accepte :

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Partez d’une requête valide, modifiez un seul élément, et la passerelle la rejette
avant de transférer quoi que ce soit. Ce sont les mêmes cas négatifs que l’
[exemple de sécurité 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
envoie à son serveur :

| Modification d’une requête valide | Résultat | Test Python |
| --- | --- | --- |
| Supprimer `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Envoyer `Mcp-Method: tools/list` avec un corps `tools/call` | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Envoyer `tools/call` sans `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Envoyer `resources/read` avec `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Supprimer `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Envoyer `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` avec `data.supported` | `test_older_protocol_version_rejected_400_32022` |

La requête `tools/list` valide ci-dessus, sans `Mcp-Name`, est
`test_tools_list_without_mcp_name_passes`.

Pour `resources/read`, `Mcp-Name` contient l’URI, par exemple
`Mcp-Name: forecast://regions`. Une valeur qui ne peut pas être transmise en ASCII brut utilise
la sentinelle `=?base64?...?=`, que la passerelle décode avant de faire la comparaison.

La passerelle effectue ses vérifications dans un ordre fixe, et chaque échec interrompt la
requête avant tout transfert :

1. Rejeter une requête `Origin` provenant d’un navigateur (403), un corps non JSON (415) ou un corps de plus de
   64 Ko (413).
2. Authentifier le jeton porteur (401).
3. Analyser une requête JSON-RPC (`-32700` ou `-32600`).
4. Rejeter un en-tête de routage répété, un `MCP-Protocol-Version` manquant
   (`-32020`) ou une version non prise en charge par la passerelle (`-32022`).
5. Vérifier `Mcp-Method` et `Mcp-Name` par rapport au corps (`-32020`).
6. Rechercher l’outil ou la méthode dans la politique de la passerelle. Tout élément non répertorié reçoit
   403 `access_denied`.
7. Vérifier chaque en-tête `Mcp-Param-*` par rapport aux arguments de l’outil (`-32020`).
8. Vérifier les portées (403 `insufficient_scope`).
9. Enregistrer une trace de passerelle et transférer les octets validés.

Un en-tête qui ne correspond pas au corps entraîne une réponse HTTP 400 et une erreur JSON-RPC,
par exemple :

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Reproduire un argument non secret avec `Mcp-Param-Region`

Un serveur peut demander aux clients de copier un argument d’outil dans un en-tête `Mcp-Param-{Name}`.
La région de prévision n’est pas secrète, alors le serveur Python l’annote :

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` renvoie alors ce schéma de propriétés, et le client envoie
`Mcp-Param-Region: north` à chaque appel :

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Selon la spécification, une annotation est invalide si sa valeur est vide, ne constitue pas
un jeton RFC 9110 ou entre en doublon sans distinction de casse avec une autre annotation. Elle est également
invalide sur un paramètre `number`, `object` ou `array`, ou sur une propriété
atteinte par `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
ou `$ref`. Les clients doivent retirer de leur liste d’outils tout outil possédant une annotation invalide.
Le SDK Python va plus loin et refuse d’enregistrer l’outil.

> [!IMPORTANT]
> Les mandataires, les équilibreurs de charge et les journaux peuvent voir les valeurs des en-têtes. N’annotez jamais un
> mot de passe, une clé API, un jeton ou des données personnelles. La spécification indique que les serveurs
> **NE DEVRAIENT PAS** le faire.

La passerelle transmet également un en-tête `Mcp-Param-*` qu’elle ne reconnaît pas, comme l’exige
la spécification, mais cet en-tête ne modifie jamais une décision de politique.

## Authentifier, puis autoriser à partir du corps

La passerelle effectue deux vérifications distinctes, et un test couvre chaque échec
séparément.

**L’authentification** répond à la question « Qui appelle ? ». La passerelle vérifie la
signature, `iss`, `aud` et `exp`. Un jeton provenant d’un autre émetteur échoue même
s’il contient toutes les portées, et un jeton destiné à une autre ressource échoue
car l’audience doit être l’URL de cette passerelle. Dans les deux cas, la réponse est 401 `invalid_token`.
Une requête sans jeton reçoit une réponse 401 sans code d’erreur, ainsi que `scope` et
`resource_metadata`, pour indiquer au client où commencer :

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**L’autorisation** répond à la question « Cet appelant peut-il faire ce que demande le corps ? ». La passerelle
lit le nom de l’outil dans le corps (après avoir confirmé que les en-têtes lui correspondent) et
recherche la portée requise. `slots:admin` implique `slots:book`, car
les serveurs doivent tenir compte des hiérarchies de portées. En cas de portée manquante, un seul
défi répertorie toutes les portées nécessaires à l’opération :

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Les en-têtes projetés n’autorisent jamais une opération. Une requête dont les en-têtes indiquent
`get_forecast` alors que le corps appelle `book_slot` échoue à la vérification des en-têtes avant
toute vérification des portées. L’identité de l’appelant provient uniquement de la revendication `sub`
du jeton. La passerelle ignore `clientInfo` et ne transfère qu’une liste d’autorisation d’
en-têtes ; un en-tête tel que `X-User: admin` ne parvient donc jamais au serveur.

Le serveur MCP revalide le même jeton et revérifie les portées, de sorte qu’une requête
qui contourne la passerelle ne peut pas non plus dépasser les autorisations accordées par son jeton. Lorsque le
serveur appelle le fournisseur, il utilise ses propres identifiants, jamais le jeton de l’utilisateur.

## Élever les privilèges lorsqu’une portée manque

Lorsque l’hôte reçoit `403 insufficient_scope`, il :

1. Lit `scope` dans le défi.
2. Demande l’union des portées qu’il avait précédemment demandées et des portées du
   défi. En Python, `union_scopes()` de `mcp.client.auth.utils` s’en charge.
3. Lance le consentement. L’émetteur du labo appelle une fonction de rappel de consentement qu’un test peut configurer
   pour approuver, refuser ou n’accorder que certaines portées.
4. Valide `iss` dans la réponse d'autorisation par rapport à l'émetteur enregistré
   avant d'échanger le code (RFC 9207).
5. Réessaie une fois la requête d'origine avec le nouveau jeton et un nouvel ID de requête.

Le client autorise une seule élévation de privilèges pour chaque serveur et opération. Si l'utilisateur
refuse, le client lève `StepUpDeclined`, conserve son jeton existant et
ne demande plus rien pour cette opération. Les appels déjà autorisés par l'ancien jeton
continuent de fonctionner. Si l'émetteur n'accorde qu'une partie des portées, la nouvelle tentative
échoue à nouveau et le client s'arrête au lieu de boucler.

> [!NOTE]
> L'émetteur de laboratoire ne propose ni redirection du navigateur, ni PKCE, ni découverte, ni
> enregistrement client. Il montre uniquement la logique de consentement, d'union, de `iss` et de nouvelle tentative. Utilisez
> le [exemple d'autorisation CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> ou un véritable fournisseur d'identité pour le flux complet de code d'autorisation.

## Transporter une trace à travers le saut MCP

L'hôte place le contexte de trace W3C dans le `_meta` de la requête :

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Chaque saut démarre une trace enfant avec le même ID de trace et un nouvel ID de trace :

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Les traces de la passerelle et du serveur sont sœurs, car la passerelle transmet le
corps sans le modifier ; `_meta.traceparent` désigne donc toujours la trace de l'hôte. Pour que la
passerelle devienne le parent du serveur, elle devrait réécrire le corps qu'elle vient de
valider.

Lors du saut vers le fournisseur, le serveur transmet la trace dans les en-têtes HTTP standard. Il
ne transmet `tracestate` que si `traceparent` a été analysé et ne conserve que
les clés de baggage figurant sur la liste d'autorisation. Il supprime les propriétés d'élément séparées par des points-virgules,
car la liste d'autorisation des clés n'autorise pas ces propriétés. Cela supprime
`user.email` à la fois en tant qu'élément séparé et en tant que propriété de `tenant`. Un
`traceparent` mal formé ne fait pas échouer l'appel. Le serveur démarre une nouvelle trace et supprime
`tracestate`, comme l'exige W3C Trace Context.

## Réessayer après une réponse perdue sans répéter un effet secondaire

Le 2026-07-28, un flux de réponse défectueux perd la requête en cours. Il n'y a
pas de rejeu `Last-Event-ID`. Le client doit renvoyer la requête avec un nouvel
ID de requête ; votre application doit donc rendre la nouvelle tentative sûre.

La passerelle de test transmet un appel `book_slot`, laisse la réservation être validée, puis
renvoie un flux d'événements vide. Le client ne reçoit aucune réponse et lève
`ResponseLost`. Il renvoie ensuite les mêmes arguments, y compris la même
`operation_key`, avec un nouvel ID JSON-RPC. Le magasin de réservations est indexé par appelant
et clé d'opération ; il renvoie donc la première réservation avec `replayed: true`
au lieu d'effectuer une nouvelle réservation. Un test correspondant montre qu'une nouvelle clé réserverait
deux fois, et un autre montre que la réutilisation d'une clé avec des arguments différents échoue.

> [!TIP]
> Générez la clé d'opération une seule fois pour chaque intention de l'utilisateur, avant la première
> tentative, et réutilisez-la pour chaque nouvelle tentative liée à cette intention.

## Exigences normatives et pratiques de laboratoire

| Règle | Niveau | Source | Preuve du laboratoire |
| --- | --- | --- | --- |
| Envoyer `Mcp-Method` sur chaque requête et `Mcp-Name` sur `tools/call`, `resources/read` et `prompts/get` | OBLIGATOIRE | [En-têtes de requête standard](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Tests de routage |
| Rejeter un en-tête de routage manquant ou incohérent avec le code 400 et `-32020` | DOIT | [Validation côté serveur](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Tests de routage |
| Un intermédiaire qui s'appuie sur les en-têtes miroirs rejette une version absente ou antérieure | DEVRAIT | [Validation côté serveur](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Tests de version |
| Les serveurs peuvent annoter les paramètres ; les clients les répercutent et ignorent les outils dont les annotations sont invalides | PEUT / DOIT | [En-têtes personnalisés issus des paramètres d'outil](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | Tests `Mcp-Param` |
| Ne pas annoter les paramètres sensibles | NE DEVRAIT PAS | [Outils : `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` est la seule valeur annotée |
| Valider les valeurs des en-têtes par rapport au corps ; transmettre les en-têtes `Mcp-Param-*` non reconnus | DOIT | [Comportement du serveur pour les en-têtes personnalisés](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | Tests `Mcp-Param` |
| Valider l'en-tête `Origin` et rejeter toute valeur invalide avec le code 403 | DOIT | [Sécurité et point de terminaison](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Test de l'origine |
| Valider l'audience du jeton ; renvoyer le code 401 pour un jeton invalide ou expiré | DOIT | [Gestion des jetons](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Tests d'authentification |
| Ne pas transmettre le jeton du client à une API en amont | NE DOIT PAS | [Considérations de sécurité](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Test des identifiants du fournisseur |
| Renvoyer le code 403 avec `insufficient_scope`, `scope` et `resource_metadata`, en listant toutes les portées nécessaires dans un seul défi | DEVRAIT | [Erreurs d'exécution pour portée insuffisante](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Tests de portée |
| Tenir compte des hiérarchies de portées | DOIT | [Flux d'autorisation avec élévation de privilèges](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Test `slots:admin` |
| Demander l'union des portées, limiter les tentatives à quelques-unes au maximum et suivre les tentatives | DEVRAIT | [Flux d'autorisation avec élévation de privilèges](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Tests d'élévation de privilèges |
| Valider tout `iss` présent avant d'échanger le code | DOIT | [Validation de la réponse d'autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Tests RFC 9207 |
| Lorsqu'ils sont présents, `traceparent`, `tracestate` et `baggage` doivent respecter les formats W3C | DOIT | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Tests de trace |
| Réémettre une requête issue d'un flux interrompu avec un nouvel ID de requête | DOIT | [Entrée 9 du journal des modifications](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Tests de réponse perdue |
| Refuser les outils inconnus, limiter les en-têtes transmis à une liste d'autorisation, filtrer le baggage et utiliser une clé d'opération | Pratique | Ce laboratoire | Tous les groupes de tests |

## Faire correspondre les vérifications à Azure API Management (facultatif)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) présente les mêmes vérifications sous forme de stratégie Azure API
Management, conformément à
[Configurer la frontière APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Elle utilise `validate-jwt` pour l'authentification, analyse le corps avec
`preserveContent: true`, compare `Mcp-Method`, `Mcp-Name` et
`Mcp-Param-Region` au corps, vérifie les portées du jeton validé et
transmet la requête avec `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` est une option non testée. Elle n'a été ni déployée ni exécutée. Testez-la
> dans une instance non destinée à la production d'API Management avant de vous y fier. Les
> tests Python et TypeScript définissent le comportement de référence.

## Différences entre les SDK que vous remarquerez

- **Annotations invalides :** Python lève `InvalidSignature` lors de l'enregistrement
  de l'outil. TypeScript 2.4.0 consigne un avertissement et l'enregistre malgré tout ; le
  test TypeScript vérifie donc le propre analyseur d'annotations de la passerelle.
- **Vérifications du routage :** `classify_inbound_request()` de Python vérifie `Mcp-Name`.
  Le SDK TypeScript garde en interne les vérifications de présence et de nom ; ainsi,
  `src/gateway.ts` les effectue lui-même.
- **Défi sans jeton :** les deux passerelles de laboratoire n'envoient aucun code d'erreur lorsque le
  jeton est absent, comme le recommande la section 3.1 de la RFC 6750. Le propre
  `requireBearerAuth` du SDK TypeScript ajoute `invalid_token`.
- **Topologie :** Python exécute la passerelle, le serveur et le fournisseur sur trois
  écouteurs de bouclage. TypeScript n'exécute que la passerelle sur le bouclage et appelle
  le serveur et le fournisseur dans le processus.

## Vérifier le comportement

Python compte 44 tests dans `test_gateway.py`, et TypeScript en compte 27 dans
`test/gateway.test.ts`. Ils fonctionnent hors ligne et utilisent des ports de bouclage éphémères.

| Critère | Test Python | Test TypeScript |
| --- | --- | --- |
| Une requête valide sans `Mcp-Name` passe | `test_tools_list_without_mcp_name_passes` | « tools/list sans Mcp-Name passe » |
| `Mcp-Name` est l'URI sur `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Non porté |
| Un `Mcp-Method` manquant ou incohérent reçoit le code 400 et `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | « Mcp-Method manquant est rejeté avec le code 400 et -32020 », « Mcp-Method en désaccord avec le corps est rejeté » |
| Un `Mcp-Name` manquant ou incohérent est rejeté et n'est pas transmis | `test_missing_mcp_name_on_tools_call_rejected` | « Mcp-Name en désaccord avec le corps est rejeté et n'est pas transmis », « un tools/call sans Mcp-Name est rejeté et n'est pas transmis » |
| La version du protocole est vérifiée | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | « une version de protocole manquante renvoie -32020 et une version antérieure renvoie -32022 » |
| Les en-têtes répétés, `Origin` et GET sont rejetés | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | « un en-tête de routage répété est rejeté » |
| Une annotation `Mcp-Param-Region` valide est répercutée et validée | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | « le schéma répertorié porte x-mcp-header et le client SDK le répercute » |
| Une annotation invalide est rejetée | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | « annotations x-mcp-header valides et invalides » |
| Une incohérence entre l'en-tête et le corps ou un en-tête `Mcp-Param` manquant est rejeté | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | « un en-tête Region en désaccord avec le corps est rejeté et n'est pas transmis », « un en-tête Region manquant est rejeté » |
| Un en-tête `Mcp-Param` non reconnu est transmis et n'accorde aucun droit | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Non porté |
| Authentification : jeton, émetteur, audience, expiration ou signature manquant | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | « un jeton manquant reçoit le code 401 avec les métadonnées de ressource et sans code d'erreur », « un jeton du mauvais émetteur reçoit le code 401 même avec toutes les portées », « un jeton destiné à une autre ressource reçoit le code 401 », « un jeton expiré reçoit le code 401 » |
| Autorisation : portées, distinctes de l'émetteur | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | « une portée manquante reçoit 403 insufficient_scope avec la portée à demander » |
| Les en-têtes projetés et `clientInfo` ne donnent pas d'autorisation | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | « les en-têtes projetés ne donnent pas d'autorisation : les en-têtes nomment un outil autorisé, le corps en nomme un autre », « l'identité provient du jeton, pas de clientInfo ni d'un en-tête » |
| Le serveur revérifie les portées | `test_server_rechecks_scope_when_gateway_bypassed` | « le serveur revérifie les portées lorsque la passerelle est contournée » |
| Élévation de privilèges : défi, consentement, union, une nouvelle tentative | `test_step_up_challenge_consent_union_and_single_retry` | « défi, consentement, union des portées et une nouvelle tentative » |
| Le refus de l'élévation de privilèges conserve l'accès existant et ne provoque pas de boucle | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | « un refus conserve l'accès existant et ne provoque pas de boucle » |
| Les nouvelles tentatives d'élévation de privilèges sont limitées | `test_step_up_bounded_when_issuer_grants_subset` | « les nouvelles tentatives sont limitées lorsque l'émetteur n'accorde qu'un sous-ensemble » |
| RFC 9207 : `iss` est vérifié avant l'échange du code | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | « RFC 9207 : un iss erroné ou manquant interrompt le processus avant l'échange du jeton » |
| Même ID de trace et liens parent corrects vers le fournisseur | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | « même ID de trace, nouveaux ID de segment, tracestate conservé, baggage sensible supprimé » |
| `tracestate` conservé, baggage sensible supprimé, jeton utilisateur non transmis | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | « même ID de trace, nouveaux ID de segment, tracestate conservé, baggage sensible supprimé » |
| Un `traceparent` mal formé démarre une nouvelle trace | `test_malformed_traceparent_starts_new_trace_not_rejected` | « un traceparent mal formé démarre une nouvelle trace au lieu de faire échouer l'appel » |
| Réponse perdue : nouvel ID, même clé, un seul effet secondaire, aucun `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | « nouvel ID de requête, même clé d'opération, une réservation » |
| Une réponse perdue sans nouvelle tentative disponible déclenche `ResponseLost` | `test_fresh_key_retry_would_double_book` | « une réponse perdue déclenche ResponseLost lorsque les tentatives sont épuisées » |
| Une nouvelle clé réserve deux fois, et une clé réutilisée avec de nouveaux arguments échoue | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Non porté |
| La sortie de démonstration documentée correspond | `test_documented_demo_output` | Sans objet |

## Ce que ce laboratoire ne couvre pas

- Un fournisseur d'identité réel, les redirections du navigateur, PKCE, la découverte
  du serveur d'autorisation, l'enregistrement des clients et les jetons d'actualisation.
- Un SDK et un exportateur OpenTelemetry. Le laboratoire enregistre les spans en mémoire afin que les tests
  puissent les vérifier.
- La mise en cache des réponses à la passerelle. Vérifiez le `cacheScope` de chaque résultat avant qu'un
  cache intermédiaire partagé ne le mette en cache.
- L'extension Tasks, la limitation du débit et la gestion des clés en production.

## Provenance des sources

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, et
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (rejette un `x-mcp-header` invalide lors de l'enregistrement) et
  `src/mcp/client/auth/utils.py` (`union_scopes` et
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0` : `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) et
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Les modèles du laboratoire suivent `02-Security/samples/cimd-dcr-auth` dans ce
  dépôt, sans le modifier.
- [Transport HTTP en continu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  et le [journal des modifications du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), et
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Retour aux [leçons sur les sujets avancés](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->