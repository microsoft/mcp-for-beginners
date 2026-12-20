# Serveur HTTP Streamable en Rust

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Exécutez un serveur de calcul local en Rust via HTTP Streamable.

## Ce que vous apprendrez

Exposer et tester un outil d'addition via HTTP.

## Prérequis

Utilisez le SDK Rust officiel `rmcp` 3.12.1 et Node.js pour Inspector.
Utilisez Rust 1.100.1 (édition 2024).
Exécutez les commandes ci-dessous depuis ce répertoire.
Consultez la [leçon sur HTTP Streamable](../../../README.md).

## -1- Installer les dépendances et compiler le projet

```bash
cargo build --locked
```

## -2- Exécuter l'exemple

```bash
cargo run --locked
```

Le serveur écoute sur `http://127.0.0.1:8000` et fournit MCP via Streamable HTTP
à `/mcp`. Préparez l’interface en ligne de commande Inspector 2.18.0 compilée à partir des sources, comme indiqué dans les
[premières instructions du serveur](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
puis testez-le en mode protocole moderne :

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

L'appel de l'outil renvoie le texte `6` avec `isError: false`. Dans PowerShell, utilisez
`$env:INSPECTOR_CLI` à la place de `"$INSPECTOR_CLI"` et remplacez chaque
`\` final par un accent grave.

Il s'agit d'un exemple pédagogique local sans authentification, et non d'un déploiement en production.
Il se lie uniquement à l'interface de bouclage et vérifie l'en-tête `Host`. Les requêtes de navigateur comportant un
en-tête `Origin` sont rejetées ; les clients en ligne de commande sans `Origin` sont autorisés.

Chaque requête porte son propre contexte de protocole dans `_meta` et l'en-tête
standard `Mcp-Method` (`Mcp-Name` pour les appels d'outil). Le serveur utilise des réponses
sans état, et non une négociation d'initialisation, des identifiants de session ou un flux d'événements GET.

## -3- Tester l'exemple

```bash
cargo test --locked
```

Les tests se lient à un port de bouclage inutilisé et vérifient la découverte, le listage et l'addition
avec le client Rust officiel et des requêtes HTTP brutes. Ils vérifient les types de résultats,
les indications de mise en cache des listes, les versions non prises en charge, les origines de navigateur et les hôtes rejetés,
ainsi que l'absence d'identifiant de session et de point de terminaison GET.

## Ce que vous avez appris

Exposer un outil de calcul via HTTP Streamable sans état avec un contexte propre à chaque requête.

## Dépannage

Si Inspector ne parvient pas à se connecter, vérifiez que le serveur fonctionne sur le port 8000 et
qu'aucun autre processus n'utilise ce port.

## Vérifiez vos connaissances

Le serveur de bouclage est-il un déploiement en production ? Non. Il n'authentifie pas
les appelants et est destiné à l'apprentissage local.

## Résumé

Le serveur expose un outil d'addition local sans authentification via HTTP.

## Prochaines étapes

Poursuivez avec [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->