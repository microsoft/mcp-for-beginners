# Protéger un point de terminaison MCP

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Connectez un client MCP local à un serveur protégé par un jeton fourni par un émetteur.

## Ce que vous apprendrez

Configurez la vérification des jetons et distinguez l’authentification de l’émission de jetons.

## Prérequis

Utilisez CPython **3.13.17**, **mcp==2.3.0** et **PyJWT==2.15.1**.
Vous avez besoin d’un émetteur de confiance capable d’émettre un jeton d’accès pour cette ressource locale.
Pour la terminologie JWT, RS256 et JWKS, consultez le [TP sur JWT](../../jwt-lab/python/README.md).

## Configuration et exécution

Depuis ce répertoire :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Sur macOS ou Linux, utilisez `source .venv/bin/activate` et
`[ -e .env ] || cp .env.example .env`. L’étape de copie préserve un fichier
`.env` existant.
Définissez `OAUTH_ISSUER` et `OAUTH_JWKS_URL` sur votre émetteur de confiance et l’URL de son jeu de clés
publiques, puis définissez
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Obtenez auprès de cet émetteur un jeton d’accès RS256 dont l’audience/la ressource est égale
à `MCP_RESOURCE` et dont le scope exact est `mcp:read`. Placez-le dans `MCP_ACCESS_TOKEN`.
Utilisez HTTPS pour l’émetteur et JWKS en dehors du développement local.

```powershell
python server.py
```

Exécutez `python client.py` dans un deuxième terminal avec le même environnement.
Le client découvre le serveur moderne et appelle `get_time`, qui renvoie
un horodatage UTC avec fuseau horaire. Ne validez jamais `.env` et n’utilisez pas une clé API de fournisseur comme
jeton d’accès MCP.

## Ce que vous apprendrez

Les méthodes `TokenVerifier` et `AuthSettings` du SDK officiel imposent l’authentification,
les scopes exacts et la liaison à la ressource. Cette étape utilise le
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py) partagé, qui vérifie les
signatures RS256 à l’aide de JWKS, l’émetteur, l’audience, les revendications d’identité requises et
l’expiration. L’étape de solution requiert `Admin.Write` au lieu de `mcp:read`.
Aucun jeton fixe ni intergiciel personnalisé d’analyse des en-têtes ne subsiste.

Le SDK publie `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Les appels non authentifiés reçoivent une réponse 401 avec `WWW-Authenticate` et un pointeur vers les
métadonnées. Les jetons valides sans le scope requis reçoivent une réponse 403.
La demande d’un jeton pour la ressource exacte suit la RFC 8707.
Cet exemple utilise un jeton existant ; il ne présente pas la connexion interactive,
le consentement ni PKCE.

Exécutez les [tests Python partagés](../../../../tests/python/README.md) depuis la
racine du dépôt. Ils utilisent un émetteur JWKS local réservé aux tests, avec de vraies
signatures RSA, et non un vérificateur de contournement. L’intégration d’un émetteur externe nécessite
des identifiants et un émetteur de confiance.

Modèle source : [autorisation du SDK officiel](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Vérifiez votre compréhension

Cet exemple émet-il des jetons d’accès ? Non. Il valide les jetons d’un
émetteur de confiance.

## Dépannage

Si le client ne parvient pas à se connecter, vérifiez que le serveur fonctionne sur le port 8000.
En cas de réponse 401 ou 403, vérifiez que l’émetteur, l’audience et l’expiration du jeton, ainsi que son scope `mcp:read`,
correspondent aux paramètres. Ne partagez pas le jeton ni les journaux qui le contiennent.

## Résumé

Le serveur valide un jeton fourni par un émetteur avant de traiter la requête.

## Étape suivante

Continuez avec la [solution d’authentification](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->