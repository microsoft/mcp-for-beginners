# Exécuter cet exemple

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Cet exemple utilise le SDK Rust officiel `rmcp` 3.12.1.

Exécutez un client qui connecte un modèle à un serveur de calculatrice local.

## Ce que vous apprendrez

Laissez un modèle sélectionner un outil et renvoyer le résultat de l'outil pour une réponse finale.

## Prérequis

Utilisez Rust 1.100.1 (édition 2024) ; consultez le [guide d'installation officiel](https://www.rust-lang.org/tools/install).
Utilisez un clone complet du dépôt contenant le serveur Rust frère ainsi qu'un
déploiement de modèle Microsoft Foundry. Exécutez les commandes depuis ce répertoire. Les requêtes au fournisseur
peuvent entraîner des frais.
L'invite arithmétique fixe et les définitions d'outils sont envoyées au fournisseur, tout comme
le résultat de l'outil lorsque le modèle sélectionne un outil. Utilisez des exemples non sensibles
si vous modifiez l'invite.

Le client appelle un modèle Microsoft Foundry déployé via le point de terminaison
Azure OpenAI v1.

> [!NOTE]
> La valeur transmise à `model` est le nom de votre déploiement Foundry, pas nécessairement
> le nom du modèle sous-jacent.

## -0- Configurer Microsoft Foundry

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- Compiler l'exemple

```bash
cargo build --locked
```

## -2- Exécuter l'exemple

```bash
cargo run --locked
```

Le client démarre le serveur MCP de calculatrice depuis `01-first-server/solution/rust`
lui-même (avec `cargo run`), récupère sa liste d'outils et demande au modèle déployé d'
additionner deux nombres. Si le modèle sélectionne `add`, le client affiche le nom proposé
et les arguments pour approbation. Saisissez `y` pour l'exécuter
; toute autre réponse, ou une exécution sans terminal interactif, refuse l'
appel. L'approbation ne garantit pas qu'un outil est sûr. Si l'appel est approuvé, le client
renvoie le résultat au modèle et affiche la réponse finale. La formulation et le comportement du modèle
peuvent varier. La sortie peut ressembler à :

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

La connexion MCP utilise `server/discover` sans poignée de main d'initialisation.
Le SDK joint la version et les capacités du client à chaque requête.

## -3- Tester sans identifiants cloud

```bash
cargo test --locked
```

Le test utilise un mock local du point de terminaison du modèle et le véritable serveur MCP Rust.
Il vérifie qu'un outil sélectionné par le modèle est refusé lorsque l'entrée n'est pas interactive.
L'assistant d'approbation est également testé avec des réponses approuvées, rejetées et vides.
Il n'appelle pas Azure et ne nécessite pas de clé. Une exécution Foundry
réelle nécessite votre propre déploiement et vos identifiants.

## Ce que vous avez appris

Convertir les schémas d'outils MCP en définitions de fonctions du modèle et renvoyer les résultats des outils au modèle.

## Dépannage

Si le serveur ne démarre pas, vérifiez que le clone complet comprend le serveur Rust
frère. En cas d'erreurs du fournisseur, vérifiez le point de terminaison, le déploiement et la clé dans le
même terminal, sans partager la clé.

## Vérifiez votre compréhension

Est-ce que `cargo test` contacte le modèle cloud ? Non. Il utilise un mock local du modèle.

## Résumé

Le client exécute l'outil sélectionné par le modèle et renvoie le résultat au modèle.

## Étape suivante

Continuez avec [utiliser un serveur dans VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->