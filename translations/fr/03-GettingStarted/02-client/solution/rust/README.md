# Client de calculatrice Rust

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Cet exemple utilise le SDK Rust officiel `rmcp` 3.12.1.

Exécutez un client qui démarre un serveur de calculatrice Rust local.

## Ce que vous apprendrez

Découvrez le serveur et appelez son outil d'addition via stdio.

## Prérequis

Utilisez Rust 1.100.1 (édition 2024). Ce client démarre le
[premier serveur Rust](../../../01-first-server/solution/rust/README.md) avec
`cargo run --quiet --locked` ; aucune installation de .NET n'est nécessaire.
Utilisez un clone complet du dépôt et exécutez les commandes depuis ce répertoire.
Consultez la [première leçon sur les clients](../../README.md).

## -1- Installer les dépendances et générer le projet

```bash
cargo build --locked
```

## -2- Exécuter l'exemple

```bash
cargo run --locked
```

Vous n'avez pas besoin de démarrer le serveur vous-même. Le client répertorie l'outil `add`
et signale `Result: 5` ; les journaux du serveur apparaissent également sur stderr. Les autres détails de
découverte dépendent du serveur.

Le client sélectionne explicitement le mode de découverte plutôt que le mode
d'initialisation hérité du SDK. Chaque requête inclut sa version et les capacités du client ;
le serveur rejette les versions non prises en charge.

## -3- Tester l'exemple

```bash
cargo test --locked
```

Le test rapide démarre ce client, qui découvre le véritable serveur Rust, répertorie
ses outils et appelle `add`.

## Ce que vous avez appris

Démarrer un serveur en tant que processus enfant et utiliser la découverte, le listage des outils et les appels d'outils
via stdio.

## Dépannage

Si le client ne parvient pas à démarrer le serveur, vérifiez que Rust et Cargo sont disponibles
et que la solution du premier serveur référencée existe dans le clone de votre dépôt.

## Vérifier votre compréhension

Faut-il démarrer le serveur séparément ? Non. Le client le lance en tant que processus
enfant.

## Résumé

Le client démarre un serveur Rust et appelle son outil d'addition.

## Et ensuite

Poursuivez avec la [leçon sur les clients LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->