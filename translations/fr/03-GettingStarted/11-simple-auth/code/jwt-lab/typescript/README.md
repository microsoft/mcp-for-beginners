# Découvrir les revendications JWT signées en TypeScript

Cette leçon porte sur la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Cet exercice local signe et vérifie un jeton Web JSON (JWT) à l'aide d'un secret
pédagogique fixe. Il ne démarre pas de serveur MCP et n'implémente pas OAuth. N'utilisez
ni le secret ni les jetons générés pour une authentification réelle.

## Ce que vous allez apprendre

Signer un JWT et examiner les revendications renvoyées par la vérification.

## Prérequis

Utilisez Node.js 26.14.0 LTS et consultez d'abord la
[leçon sur l'authentification](../../../README.md). Depuis ce répertoire,
installez les dépendances verrouillées :

```sh
npm ci
```

## Exécuter le code

```sh
npm run build
```

```sh
npm start
```

La sortie contient un jeton généré et les revendications décodées. Les heures d'émission et
d'expiration varient. Si la vérification échoue, consultez l'erreur affichée par le programme ; ne
partagez pas de vrais identifiants ni jetons lorsque vous demandez de l'aide.

## Concepts

Un JWT contient des revendications, comme un sujet et une date d'expiration. Sa signature aide à détecter
toute modification de ces revendications ; signer un jeton n'implémente pas une connexion OAuth.

## Vérifiez votre compréhension

Devriez-vous utiliser le secret fixe de ce laboratoire pour une authentification réelle ? Non. C'est
uniquement une valeur pédagogique.

## Résumé

L'exemple signe et vérifie un jeton pédagogique à l'aide d'un secret partagé.

## Et ensuite

Explorez la [solution d'autorisation JWT locale](../../../solution/typescript/README.md),
qui utilise un secret généré et vérifie la portée d'autorisation.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->