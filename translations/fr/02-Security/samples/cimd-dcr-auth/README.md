# Exemple d'autorisation CIMD

Cette leçon cible [la spécification MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Atelier avancé facultatif. Durée estimée :** 60–120 minutes, sans compter la configuration,
les téléchargements, la configuration du fournisseur et le provisionnement du cloud. Suivez d'abord
[la leçon sur la sécurité](../../README.md), [l'authentification simple](../../../03-GettingStarted/11-simple-auth/README.md),
et [la leçon sur OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
Cet atelier nécessite un fournisseur d'autorisation externe compatible et un point de terminaison
HTTPS public ; les tests locaux n'en ont pas besoin.
Les [termes avancés](../../README.md#terms-for-the-advanced-references)
définissent JWT, PKCE et les concepts d'autorisation associés.

Cet exemple TypeScript compare deux façons pour un client OAuth d'obtenir une identité
avant d'accéder à un serveur MCP protégé :

- **Documents de métadonnées d'ID client (CIMD)** utilisent une URL HTTPS stable comme
  `client_id`. Il s'agit du mécanisme privilégié pour les clients et les serveurs d'autorisation
  qui n'ont aucune relation préexistante.
- **Enregistrement dynamique du client (DCR)** demande au serveur d'autorisation de générer
  un ID client opaque à l'exécution. MCP `2026-07-28` conserve DCR uniquement pour la rétrocompatibilité.

L'exemple utilise le SDK TypeScript stable MCP v2 et le modèle de requête MCP sans état
`2026-07-28`. Il est conçu pour un serveur d'autorisation OAuth 2.1/OpenID
Connect externe, tel qu'Auth0. Le serveur MCP est un serveur de ressources :
il valide les jetons d'accès, mais n'authentifie pas les utilisateurs et ne délivre pas
de jetons.

**Cible :** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
serveur/client/core TypeScript **2.4.0**, adaptateur Node **2.1.2** et adaptateur Express
**2.0.2**. Le serveur rejette le trafic ancien ; les clients de test épinglent la
révision plutôt que d'activer le repli automatique vers l'ancien protocole. Suivez les
[exigences d'autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
et les [bonnes pratiques de sécurité](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Objectifs pédagogiques

En terminant cet exemple, vous serez en mesure de :

- Expliquer pourquoi CIMD est préférable à DCR pour les nouveaux clients MCP.
- Publier un document CIMD valide pour un client natif public.
- Configurer un serveur de ressources MCP pour la découverte OAuth et la validation JWT.
- Tester CIMD et DCR avec le même serveur MCP et le même serveur d'autorisation.
- Appliquer une portée OAuth dans un outil MCP.
- Déterminer quelles responsabilités incombent au client, au serveur de ressources et au
  serveur d'autorisation.

## Architecture

```mermaid
flowchart LR
    Client[MCP Inspector or client]
    CIMD[HTTPS client metadata document]
    AS[OAuth authorization server]
    MCP[MCP resource server]

    Client -->|CIMD: URL client_id| AS
    AS -->|fetch and validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token and MCP request| MCP
    MCP -->|discover keys and validate token| AS
```

Le serveur d'autorisation choisit et valide le mécanisme d'enregistrement.
Le serveur MCP ne voit que la revendication `client_id` vérifiée qui en résulte. Une URL HTTPS
avec un chemin a la forme d'un identifiant CIMD ; cela ne prouve pas que le fournisseur
a validé un document de métadonnées. Un ID opaque ne suffit pas à prouver qu'il s'agit de DCR, car un
client préenregistré peut également utiliser un ID opaque ; le paramètre facultatif
`DCR_CLIENT_ID_PREFIX` fournit un indice de démonstration propre au fournisseur.

## Priorité d'enregistrement

Les clients MCP qui prennent en charge tous les mécanismes doivent respecter cet ordre :

1. Utiliser les informations du client préenregistré lorsqu'elles sont déjà disponibles.
2. Utiliser CIMD lorsque le serveur d'autorisation annonce
   `client_id_metadata_document_supported: true`.
3. Utiliser DCR uniquement comme solution de repli lorsque le serveur annonce un
   `registration_endpoint`.
4. Demander à l'utilisateur les informations du client préenregistré lorsque rien de ce qui précède n'est
   disponible.

## Structure du projet

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## Prérequis

- Node.js **26.14.0 LTS** ou une version ultérieure. Les scripts utilisent `--env-file` et `--import`.
- Un serveur d’autorisation OAuth 2.1/OpenID Connect prenant en charge :
  - Flux de code d’autorisation avec PKCE S256.
  - Métadonnées de ressources protégées OAuth et indicateurs de ressources.
  - Jetons d’accès JWT et point de terminaison JWKS.
  - CIMD, ainsi que DCR si vous souhaitez comparer la solution de repli héritée.
- MCP Inspector **2.18.0** ou un autre client MCP explicitement moderne compatible avec `2026-07-28` client.
- Une URL HTTPS publique pour le document CIMD. Un tunnel de développement convient
  pour le laboratoire ; utilisez un domaine stable en production.

## Installation et tests

Depuis la racine du dépôt, accédez au répertoire de l'exemple :

```bash
cd 02-Security/samples/cimd-dcr-auth
```

Dans PowerShell, utilisez plutôt `cd 02-Security\samples\cimd-dcr-auth`. Ensuite, exécutez :

```bash
npm ci
npm run build
npm test
```

Les tests utilisent des clés de signature locales éphémères, un émetteur de test en boucle locale et le
même application HTTP et le même vérificateur JWT qu'`npm start`. Ils ne nécessitent pas de compte auprès d'un
serveur d'autorisation. Une exécution réussie se termine sans aucun échec de test.
Les tests couvrent :

- La forme du document CIMD et les contraintes d'URL.
- La classification honnête des ID client sous forme d'URL et des ID opaques.
- Le traitement des requêtes et des réponses DCR.
- Le rejet des points de terminaison DCR non sécurisés qui ne sont pas en boucle locale.
- La validation de la signature JWT, de l'émetteur, de l'audience, de l'expiration, de l'ID client et de la portée.
- La découverte et les deux outils via HTTP réel, sans en-têtes de négociation ni de session.
- `resultType`, les indications de cache privé, les en-têtes HTTP requis et les erreurs `-32022`.
- Les vérifications Host/Origin, l'analyse Bearer, le rejet des jetons et la demande d'accès supplémentaire de portée HTTP `403`.
- L'échange du code d'autorisation avec PKCE S256, `resource` RFC 8707 et des identifiants
  associés à l'émetteur à l'aide du client SDK officiel. Le scénario simule le consentement de l'utilisateur ;
  il ne s'agit pas d'un test de connexion interactif dans un navigateur ni auprès d'un fournisseur réel.
- Les vérifications RFC 9207 avant l'échange du code, y compris la présence de `iss` sans
  annonce et l'absence de `iss` alors que la prise en charge est annoncée.
- Le nouvel enregistrement après la sélection d'un autre serveur d'autorisation.

Le scénario ne récupère pas d'URL CIMD publique et n'implémente pas de serveur d'autorisation
de production. L'hébergement du document HTTPS public et les paramètres de consentement,
de validation CIMD, de politique de jetons d'actualisation et de tableau de bord de votre fournisseur nécessitent encore
une vérification manuelle.

### Intégration Inspector

Définissez `INSPECTOR_CLI` sur le chemin absolu d’un point d’entrée CLI d’Inspector
2.18.0 installé ou compilé à partir des sources, puis exécutez :

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Cela démarre des services isolés en boucle locale, exécute le véritable Inspector avec
`--transport http --protocol-era modern --connect-timeout 15000`, répertorie les
outils, appelle les deux outils avec un JWT de test vérifié et arrête tous les services.
Cela n'utilise pas votre état OAuth enregistré.

## Configurer le serveur d'autorisation

Les noms exacts des paramètres varient selon le fournisseur. Configurez les fonctionnalités suivantes :

1. Créez une API ou un serveur de ressources dont l'identifiant correspond exactement à votre URL MCP,
   y compris `/mcp`, par exemple `http://127.0.0.1:3001/mcp`.
2. Utilisez des jetons d'accès RS256 et incluez une revendication `client_id` ou `azp`.
3. Ajoutez l'autorisation ou la portée `tool:greet`.
4. Activez le flux de code d'autorisation avec PKCE S256 pour les clients natifs publics.
5. Activez les documents de métadonnées d'ID client.
6. Pour la comparaison uniquement, activez l'enregistrement dynamique du client.
7. Assurez-vous que les métadonnées du serveur d'autorisation annoncent :
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` si DCR est activé
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` lorsque les réponses
     incluent `iss` RFC 9207

### Exemple Auth0

Pour Auth0, activez l'enregistrement des documents de métadonnées d'ID client, l'enregistrement dynamique
des applications OIDC et la compatibilité avec le paramètre Resource. Créez une API
dont l'identifiant est l'URL MCP exacte et ajoutez l'autorisation `tool:greet`.
Autorisez l'utilisateur de test et les clients tiers à demander cette autorisation.

Les tableaux de bord des fournisseurs et la disponibilité des fonctionnalités évoluent au fil du temps. Consultez la
documentation du fournisseur avant d'utiliser ces paramètres en dehors de cet atelier.

## Configurer l'exemple

Créez `.env` à partir de l'exemple :

```powershell
Copy-Item .env.example .env
```

Dans les shells compatibles avec bash :

```bash
cp .env.example .env
```

Définissez les valeurs suivantes :

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Détails importants :

- `AUTHORIZATION_SERVER_ISSUER` doit correspondre exactement à `issuer` dans les métadonnées
  du serveur d'autorisation découvert, y compris toute barre oblique finale.
- `MCP_SERVER_URL` doit correspondre à l'audience du jeton d'accès.
- `CLIENT_METADATA_URL` doit utiliser HTTPS, contenir un chemin autre que la racine et être l'URL publique
  qui sert la route de métadonnées. Les chaînes de requête et les fragments sont
  rejetés afin que la route et `client_id` restent identiques.
- `OAUTH_REDIRECT_URIS` est une liste d'autorisation séparée par des virgules. La valeur par défaut correspond au rappel en boucle locale
  de MCP Inspector.
- `DCR_CLIENT_ID_PREFIX` est facultatif et propre au fournisseur. Laissez-le vide si
  votre fournisseur ne dispose pas d'un préfixe DCR fiable.

## Publier le document CIMD

Démarrez un tunnel qui achemine son origine HTTPS publique vers `127.0.0.1:3001`.
Définissez `CLIENT_METADATA_URL` sur cette origine suivie de `/client-metadata.json`, puis exécutez :

```bash
npm run build
npm start
```

Vérifiez les deux documents de découverte :

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Le point de terminaison d'état renvoie `{"status":"ok"}` ; les points de terminaison de métadonnées renvoient
du JSON. Vérifiez que le `client_id` dans les métadonnées du client et l'identifiant de ressource
dans les métadonnées de ressource protégée correspondent aux URL configurées.

Le `client_id` renvoyé par l'URL de métadonnées HTTPS publique doit être identique octet pour octet
à cette URL. Le serveur d'autorisation doit valider le document et
son URI de redirection avant d'émettre un jeton.

> [!NOTE]
> L'exemple héberge le document client et le serveur de ressources MCP dans un même processus
> afin de simplifier l'atelier. En production, le client MCP possède et héberge son document CIMD
> indépendamment du serveur de ressources.

## Comparer CIMD et DCR

Démarrez MCP Inspector :

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Utilisez Streamable HTTP et connectez-vous à `http://127.0.0.1:3001/mcp`.
Utilisez Inspector 2.18.0 avec le **mode protocole moderne** ; ne sélectionnez pas le mode automatique
repli hérité. Si le registre n’a pas publié la version 2.18.0, utilisez la
[source officielle de publication](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
plutôt que de remplacer par une version plus ancienne d’Inspector.

### CIMD (recommandé)

1. Saisissez le `CLIENT_METADATA_URL` public comme ID client OAuth.
2. Demandez `tool:greet` ainsi que toutes les portées d'identité requises par votre fournisseur.
3. Terminez la connexion et le consentement.
4. Appelez `registration-info`. Il indique `mechanism: "cimd"`.
5. Appelez `greet` avec `{"name":"Ada"}`. Avec `tool:greet`, le résultat textuel est
   `Hello, Ada.` Sans cette portée, le serveur lance plutôt un défi pour la requête.

### DCR (solution de repli de compatibilité)

1. Effacez l'état OAuth enregistré d'Inspector.
2. Laissez l'ID client OAuth vide pour qu'Inspector puisse utiliser le
   `registration_endpoint` annoncé.
3. Terminez la connexion et le consentement.
4. Appelez `registration-info`.
5. Si `DCR_CLIENT_ID_PREFIX` correspond aux ID générés par le fournisseur, l'outil
   indique `mechanism: "dcr"` ; sinon, il indique correctement
   `opaque-client-id`.

Vous pouvez également démontrer directement la requête d'enregistrement :

```bash
npm run build
npm run register:dcr
```

L'outil auxiliaire affiche l'ID client renvoyé, mais n'affiche jamais de secret client.
Traitez tout secret renvoyé comme une information sensible et stockez-le dans un gestionnaire de secrets adapté.

## Dépannage

- **Variable d'environnement manquante :** Vérifiez `.env` par rapport à `.env.example` et
  redémarrez le serveur. Ne partagez pas de jetons ni de secrets lorsque vous demandez de l'aide.
- **Incompatibilité d'émetteur ou d'audience :** Comparez l'émetteur configuré exactement,
  y compris la barre oblique finale, avec les métadonnées du fournisseur. L'audience du jeton
  doit correspondre à `MCP_SERVER_URL`, y compris `/mcp`.
- **Portée insuffisante :** Demandez `tool:greet` au fournisseur et obtenez un
  nouveau jeton avant d'appeler `greet`.
- **CIMD n'est pas récupéré :** Vérifiez que l'URL de métadonnées HTTPS publique est
  accessible au fournisseur et correspond exactement à son `client_id` renvoyé.
  La prise en charge et les paramètres de consentement varient selon le fournisseur.
- **Paquet Inspector indisponible :** Utilisez la version officielle des sources indiquée
  ci-dessus ; la suite de tests locale ne nécessite pas Inspector.

Arrêtez le serveur avec Ctrl+C et arrêtez le tunnel de développement lorsque vous avez terminé.

## Outils

| Outil | Portée requise | Objectif |
| --- | --- | --- |
| `registration-info` | Client vérifié | Indiquer le type d'ID client |
| `greet` | `tool:greet` | Démontrer l'autorisation par outil |

## Notes de sécurité

- Validez les signatures JWT au moyen du point de terminaison JWKS du serveur d'autorisation.
- Exigez une correspondance exacte de l'émetteur et de l'audience.
- Exigez les revendications d'expiration et d'ID client.
- N'acceptez jamais un jeton émis pour une autre ressource.
- Ne transmettez jamais le jeton MCP à une API en aval.
- Associez les identifiants DCR à l'émetteur qui les a créés.
- Associez les jetons et les enregistrements à l'émetteur ; réenregistrez-vous si vous changez de
  serveur d'autorisation. Avant d'échanger un code, comparez toute valeur présente de
  `iss` exactement avec l'émetteur enregistré avant la redirection, même si elle n'a pas été
  annoncée. Rejetez l'absence de `iss` lorsque les métadonnées annoncent la prise en charge.
- Valider les URI de redirection CIMD par correspondance exacte.
- Appliquer des contrôles SSRF lorsqu’un serveur d’autorisation récupère des URL CIMD.
- Appliquer une politique pour les adresses résolues et les redirections lors des récupérations OAuth/CIMD, limiter
  la taille des réponses et les délais d’attente, et restreindre le trafic réseau sortant. Ce laboratoire local vérifie
  les schémas des points de terminaison configurés et l’identité de l’émetteur, mais pas une politique SSRF
  générale pour des métadonnées publiques arbitraires.
- Utiliser HTTPS pour les points de terminaison d’autorisation et de métadonnées hors du développement
  en boucle locale.
- Ne pas déduire l’utilisation de DCR d’un identifiant client opaque, sauf si le fournisseur documente une
  convention d’identification fiable.

## Comportement actuel des échanges

Chaque requête contient la version réservée du protocole, les informations client et les capacités
dans `_meta`. HTTP exige en outre `MCP-Protocol-Version`, `Mcp-Method`,
et `Mcp-Name` pour `tools/call`. Le SDK fournit et valide ces champs.
Utilisez `server/discover`, et non `initialize` ; GET et DELETE renvoient `405`.
Le serveur valide `Host` et `Origin` s’il est présent, vérifie chaque JWT et
soumet `greet` à un défi avec `403 insufficient_scope` avant l’invocation si nécessaire.
`registration-info` fonctionne toujours avec un jeton vérifié dépourvu de `tool:greet`.

Le SDK émet `resultType: "complete"` et définit par défaut les résultats de découverte et de liste
pouvant être mis en cache sur `ttlMs: 0`, `cacheScope: "private"`. Cet exemple annonce uniquement des outils
: aucune ressource, invite, souscription ou interaction MRTR n’est implémentée.
Pour les recommandations sur MRTR, les identifiants d’état explicites, l’isolation du système de fichiers et la journalisation par requête,
consultez la [liste de vérification du module](../../README.md#secure-the-current-request-model).

### Notes sur les fonctionnalités héritées

[Roots, Sampling, Logging et DCR sont obsolètes, mais pas supprimés](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
L’utilitaire DCR facultatif compare les mécanismes d’enregistrement ; il n’active pas
la prise en charge du protocole MCP hérité. Privilégiez CIMD ou le préenregistrement pour les nouveaux clients.

## Références

- [Spécification d’autorisation MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Enregistrement des clients MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [Bonnes pratiques de sécurité MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Guide d’autorisation du SDK MCP TypeScript v2](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [Enregistrement dynamique des clients OAuth (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [Ébauche du document de métadonnées d’identifiant client OAuth](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Remerciements

L’approche pédagogique comparative a été inspirée par
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Cet
exemple est une implémentation originale, indépendante de tout fournisseur, construite avec le SDK officiel
MCP TypeScript v2 pour ce programme de formation.

## Ce que vous avez appris

Le serveur local valide les jetons à chaque requête et exige `tool:greet`
pour `greet`. CIMD et DCR permettent d’identifier ou d’enregistrer un client ; aucun des deux
ne remplace la validation des jetons ni l’autorisation par le serveur de ressources.

## Poursuivez votre parcours

**Précédent :** [Leçon sur la sécurité](../../README.md) et
[leçon sur OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Suivant :** [Sécurité Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->