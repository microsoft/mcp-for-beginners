# Premier serveur Rust

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Cet exemple utilise le SDK officiel Rust `rmcp` 3.12.1.

Exécutez un serveur Rust local qui expose un outil d'addition.

## Ce que vous allez apprendre

Démarrer le serveur sur stdio et inspecter son outil.

## Prérequis

Utilisez Rust 1.100.1 (édition 2024) ; consultez [rustup](https://rustup.rs/). Les
commandes Inspector nécessitent également [Node.js](https://nodejs.org/).
Exécutez les commandes ci-dessous depuis ce répertoire.
Consultez la [leçon sur le premier serveur](../../README.md).

## -1- Installer les dépendances et compiler le projet

```bash
cargo build --locked
```

## -2- Exécuter l'exemple

```bash
cargo run --locked
```

Le serveur utilise le transport stdio et attend un client sur stdin. Cargo peut
afficher des informations de compilation. Appuyez sur `Ctrl+C` pour l'arrêter.

## -3- Tester l'exemple

Exécutez les tests arithmétiques, du client SDK officiel et du protocole brut :

```bash
cargo test --locked
```

Le client utilise `server/discover`, puis envoie la version et les capacités dans chaque
`_meta` de requête. Aucune négociation d'initialisation n'est nécessaire. Les tests vérifient aussi
`resultType`, les indications de mise en cache des listes et le rejet d'une version de protocole non prise en charge.

### Préparer MCP Inspector 2.18.0

Les commandes ci-dessous utilisent l’interface CLI compilée à partir du
[code source officiel d’Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Si le package npm correspondant n’est pas disponible dans votre registre, compilez à partir des sources.
Dans un répertoire tools séparé, exécutez :

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

Dans PowerShell, utilisez le [guide de compilation depuis les sources](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
puis définissez `$env:INSPECTOR_CLI = $inspector`. Utilisez `$env:INSPECTOR_CLI` à la place
de `"$INSPECTOR_CLI"` ci-dessous, et remplacez chaque `\` par un accent grave.
Revenez au répertoire de l’exemple Rust avant d’exécuter les commandes Inspector.
Inspector filtre l’environnement du serveur. Pour une installation Rust locale à la session,
transmettez `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, et
`CARGO_TARGET_DIR` explicitement à l’aide de plusieurs `-e KEY=VALUE` options avant `--`.

Inspector démarre sa propre copie du serveur ; vous n'avez donc pas besoin de laisser tourner
celle de l'étape 2.

Pour lister les outils, exécutez :

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Vous devriez voir l'outil `add` avec ses paramètres numériques `a` et `b`.

Pour appeler l'outil, exécutez :

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Le contenu de l'outil renvoyé devrait inclure `3` et indiquer qu'il n'y a pas d'erreur d'outil.

Inspector affiche le contenu de l'outil, et non l'enveloppe complète sur le fil. Les tests du
protocole brut vérifient séparément `resultType: "complete"`. L'option
`--protocol-era modern` sélectionne le protocole fondé sur la découverte.

## Ce que vous avez appris

Exposer un outil de calcul typé sur stdio et le découvrir avec une
requête MCP autonome.

## Dépannage

Si Inspector ne parvient pas à démarrer le serveur, vérifiez que Rust et Cargo sont installés
et que `cargo build --locked` réussit dans ce répertoire.

## Vérifier votre compréhension

Inspector a-t-il besoin que le serveur de l'étape 2 reste en cours d'exécution ? Non. Les commandes
Inspector présentées démarrent leur propre serveur.

## Résumé

Inspector démarre le serveur et appelle son outil d'addition sur stdio.

## Étape suivante

Continuez avec [votre premier client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->