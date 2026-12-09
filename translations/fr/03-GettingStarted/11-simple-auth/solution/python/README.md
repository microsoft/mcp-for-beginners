# Vérifier des jetons d’accès OAuth à portée limitée

Cette leçon cible [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Exécutez un serveur MCP local qui accepte des jetons à portée limitée provenant d’un émetteur de confiance.

## Ce que vous apprendrez

Vérifier la signature et les revendications d’un jeton et exiger une portée spécifique.

## Prérequis

Utilisez CPython **3.13.17**, **mcp==2.3.0** et **PyJWT==2.15.1**.
Vous avez besoin d’un émetteur de confiance capable d’émettre un jeton d’accès pour cette ressource locale.
Pour la terminologie JWT, RS256 et JWKS, consultez le
[laboratoire JWT](../../code/jwt-lab/python/README.md).

## Configurer et exécuter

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
Définissez `OAUTH_ISSUER`, `OAUTH_JWKS_URL` et `MCP_RESOURCE` pour votre serveur d’autorisation
de confiance et votre point de terminaison local. La ressource doit être
`http://127.0.0.1:8000/mcp` pour cette commande de lancement.
Obtenez un jeton d’accès avec cette ressource/audience et la portée exacte
`Admin.Write` ; définissez `MCP_ACCESS_TOKEN`. Le vérificateur exige `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id` et une chaîne `scope` délimitée par des espaces.
Gardez la configuration de l’émetteur cohérente avec l’URL exacte de l’émetteur du jeton.
Utilisez HTTPS pour l’émetteur et JWKS en dehors du développement local.

```powershell
python server.py
```

Dans un autre terminal avec le même environnement, exécutez `python client.py`.
Le résultat contient l’heure actuelle avec un décalage UTC de `+00:00`.
Ne validez jamais `.env` dans le dépôt. `util.py` vérifie les jetons ; il ne génère plus
de jetons ni n’écrit d’identifiants dans `.env`.

## Ce que vous apprenez et vérifiez

Le serveur valide les signatures RS256 par l’intermédiaire de l’URL JWKS configurée,
l’émetteur, l’audience, l’expiration, les revendications d’identité et l’appartenance exacte à la portée.
Le SDK `AuthSettings(validate_token_resource=True)` ajoute la liaison à la ressource.
Le SDK fournit les métadonnées de ressource protégée RFC 9728 et les défis 401 ;
RFC 8707 lie les jetons émis à cette ressource.
Le serveur ne transmet pas les jetons d’accès à un autre service.

L’[étape de base](../../code/basic/python/README.md) partage ce vérificateur, mais
exige `mcp:read` ; cette étape illustre une politique d’autorisation différente.
Le [laboratoire JWT](../../code/jwt-lab/python/README.md) explique les signatures, et non
l’émission OAuth. Aucune des deux étapes ne remplace un véritable serveur d’autorisation.

Exécutez les [tests Python partagés](../../../tests/python/README.md) depuis la racine du dépôt.
Ils exercent un véritable écouteur HTTP et un émetteur JWKS réservé aux tests,
les en-têtes bearer mal formés, les signatures invalides, les échecs d’émetteur, d’audience et
d’expiration, les vérifications de portée exacte, les métadonnées, les horodatages UTC et les vérifications Host/Origin.
Ces tests hors ligne ne valident pas l’intégration avec un émetteur externe ni la connexion interactive
/PKCE ; ces fonctions nécessitent un serveur d’autorisation configuré séparément.

Modèle source : [autorisation du SDK officiel](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Vérifiez votre compréhension

Ce serveur émet-il des jetons ? Non. Il valide les jetons d’accès d’un serveur
d’autorisation configuré.

## Dépannage

Si le client ne peut pas se connecter, vérifiez que le serveur fonctionne sur le port 8000.
En cas d’erreur 401 ou 403, vérifiez que l’émetteur, l’audience, l’expiration et la portée
`Admin.Write` du jeton correspondent aux paramètres. Ne partagez pas le jeton ni les journaux qui le contiennent
.

## Résumé

Le serveur valide les jetons fournis par l’émetteur et applique la portée requise.

## Étape suivante

Poursuivez avec [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->