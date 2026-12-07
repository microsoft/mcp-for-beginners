# Saisie avec plusieurs allers-retours en TypeScript

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Découvrez les fonctions d’aide à l’élicitation typées, l’état signé, la saisie explicite
de l’utilisateur et une nouvelle tentative avec un nouvel ID. Lisez les [limites d’identité et de rejeu](../../README.md#protect-continuation-state).

## Prérequis et configuration

Utilisez Node.js 26.14.0 et Python 3.13.17 pour l’exécuteur de tests de la bibliothèque standard.
Dans ce répertoire :

```powershell
npm ci
npm run build
```

Les packages modulaires client/serveur/cœur sont fixés à la version 2.4.0, l’adaptateur Node à
la version 2.1.2, Zod à la version 4.6.7 et TypeScript à la version 6.0.3. La version minimale prise en charge
par le SDK modulaire est la 2.0.0 ; cet exemple utilise la cible plus récente du dépôt.

La surcharge `cross-spawn` fixe le commit de la version amont 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, conformément à la convention du dépôt
pour la dépendance corrigée qui lance les processus sous Windows. npm vérifie l’intégrité de l’archive du fichier de verrouillage ;
aucun contournement TLS n’est nécessaire.

## Exécuter

```powershell
npm run client
```

Attendez-vous à `input_required: original request has ended`. Saisissez `brief` lorsque
vous y êtes invité. Le tableau de contenu `complete:` contient `brief note about MCP`.
Répétez avec `decline` ou `cancel` ; attendez-vous à un résultat d’erreur sans note.

Pour HTTP, laissez ce serveur en cours d’exécution :

```powershell
npm start -- --http
```

Dans un autre terminal :

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

L’interaction est la même. Arrêtez le serveur avec Ctrl+C.

## Vérifier

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Attendez-vous à cinq tests réussis et à l’outil `preview_note`. Les tests lancent et arrêtent
leurs propres serveurs. Inspector vérifie la découverte ; les tests du client SDK exercent
l’aller-retour complet. Consultez les [sources de l’API et les éléments de preuve](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->