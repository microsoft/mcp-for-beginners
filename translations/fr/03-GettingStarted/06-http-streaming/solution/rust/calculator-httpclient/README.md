# Client HTTP Streamable en Rust

Cette leçon porte sur la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Exécutez un client Rust avec un serveur de calcul local distinct.

## Ce que vous apprendrez

Découvrir et appeler un outil MCP via Streamable HTTP.

## Prérequis

Utilisez le SDK Rust officiel `rmcp` 3.12.1 et un clone complet du dépôt contenant
le serveur associé.
Utilisez Rust 1.100.1 (édition 2024).
Consultez la [leçon sur Streamable HTTP](../../../README.md).

## -1- Exécuter le serveur Streamable HTTP

Depuis le répertoire de ce client, ouvrez un terminal et exécutez :

```bash
cd ../calculator-httpserver
cargo run --locked
```

Laissez le terminal du serveur ouvert. Ouvrez un autre terminal dans le répertoire de ce client
pour les étapes suivantes.

## -2- Installer les dépendances et compiler le projet

```bash
cargo build --locked
```

## -3- Exécuter l'exemple

```bash
cargo run --locked
```

Le client répertorie l'outil `add` et indique `Result: 5`. Les autres détails de
découverte dépendent du serveur.

Le point de terminaison par défaut est `http://127.0.0.1:8000/mcp`. Pour choisir un autre serveur
local, transmettez son URL : `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Le client sélectionne explicitement le mode de découverte. Le SDK envoie la version du protocole
et les capacités du client dans l'`_meta` de chaque requête, ainsi que les en-têtes standard
`Mcp-Method` et `Mcp-Name`. Aucune négociation d'initialisation ni aucun identifiant de session
n'est utilisé.

## -4- Tester l'exemple

```bash
cargo test --locked
```

Le test exécute ce client avec une fixture de bouclage local et vérifie les métadonnées et en-têtes
réels de la requête, la découverte, la liste et l'addition.

## Ce que vous avez appris

Découvrir et appeler des outils via Streamable HTTP sans état.

## Dépannage

Si le client ne parvient pas à se connecter, vérifiez que le serveur associé est en cours d'exécution à l'URL
fournie au client et que le port n'est pas occupé par un autre processus.

## Vérifier votre compréhension

Le client HTTP démarre-t-il le serveur ? Non. Démarrez le serveur dans un terminal distinct
avant d'exécuter le client.

## Résumé

Le client découvre et appelle un serveur de calcul via HTTP.

## Et ensuite

Continuez avec [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->