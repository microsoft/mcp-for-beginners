# Exemple de calculatrice en Rust

Cette leçon cible [la spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Cet exemple facultatif accompagne [votre premier serveur](../../01-first-server/README.md)
et utilise le SDK officiel Rust `rmcp` 3.12.1.

Utilisez Rust 1.100.1 (édition 2024).

## Ce que vous apprendrez

Exécuter une calculatrice locale et déterminer comment elle signale une division invalide.

## Prérequis

Consultez la leçon sur le premier serveur ci-dessus et utilisez Rust 1.100.1. Inspector
nécessite également Node.js.

Voici la partie calculatrice de [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs) :

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

#[tool_router]
impl Calculator {
    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }

    #[tool(description = "Subtracts b from a")]
    async fn subtract(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a - b).to_string()
    }

    #[tool(description = "Multiply a with b")]
    async fn multiply(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a * b).to_string()
    }

    #[tool(description = "Divides a by b")]
    async fn divide(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> CallToolResult {
        if b == 0.0 {
            CallToolResult::error(vec![ContentBlock::text("Division by zero")])
        } else {
            CallToolResult::success(vec![ContentBlock::text((a / b).to_string())])
        }
    }
}
```

## Installation

Depuis `03-GettingStarted/samples/rust`, exécutez :

```bash
cargo build --locked
```

## Exécution

```bash
cargo run --locked
```

Le serveur attend un client sur stdin et réserve stdout aux messages du protocole.
Stdio est la connexion d'entrée standard et de sortie standard utilisée par le client.
Les clients incluent la version du protocole et les capacités du client dans chaque requête,
donc aucune négociation d'initialisation n'est nécessaire. Un client peut appeler `server/discover`
en premier pour découvrir ce que le serveur prend en charge, ou envoyer une requête ordinaire telle que
`tools/list` en premier ; les deux sont valides.

## Test

```bash
cargo test --locked
```

Les tests couvrent les opérations arithmétiques, la division par zéro et un client officiel du SDK qui
découvre le serveur, répertorie les outils dans un ordre déterministe et appelle chaque outil.
La division par zéro est une erreur d'outil (`isError: true`), et non un résultat textuel réussi.

Préparez l'interface en ligne de commande Inspector 2.17.0 compilée à partir des sources en suivant les
[instructions du premier serveur](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2170).
Pour inspecter un appel d'outil, exécutez en mode protocole moderne :

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Dans PowerShell, utilisez `$env:INSPECTOR_CLI` à la place de `"$INSPECTOR_CLI"` et
remplacez le `\` final par une accent grave.
Le résultat de l'addition devrait contenir `5`.

## Ce que vous avez appris

Exposer plusieurs outils typés via stdio et signaler explicitement les erreurs de calcul.

## Vérifiez votre compréhension

Que se passe-t-il lorsque le diviseur est nul ? L'outil renvoie un résultat d'erreur.

## Dépannage

Si le serveur ne se compile pas, vérifiez que Rust et Cargo sont installés et que
vous avez exécuté la commande de compilation dans ce répertoire.

## Résumé

Le serveur local expose des outils arithmétiques et rejette la division par zéro.

## Étape suivante

Continuez avec [votre premier client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->