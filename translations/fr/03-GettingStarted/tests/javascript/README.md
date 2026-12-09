# Vérifications du protocole JavaScript et TypeScript

Cette leçon porte sur la [spécification MCP du 28/07/2026](https://modelcontextprotocol.io/specification/2026-07-28).

## Ce que vous allez apprendre

Utilisez cette référence intermédiaire facultative avec
[Tests et débogage](../../08-testing/README.md).
Elle fait partie de l'estimation de 45 à 90 minutes de cette leçon, hors configuration.
Vous exécuterez les tests d'exemple, puis vérifierez si les serveurs répondent correctement
à un véritable client MCP.

## Prérequis

Terminez le [Premier serveur TypeScript](../../01-first-server/solution/typescript/README.md).
Pour revoir les outils, les ressources et les invites, consultez
[Concepts fondamentaux](../../../01-CoreConcepts/README.md).
Utilisez Node.js 26.14.0 LTS et npm. Les commandes ci-dessous utilisent Bash (Git Bash sous
Windows) depuis la racine du dépôt. Lisez [Module 02](../../../02-Security/README.md)
avant de travailler avec les exemples d'authentification. Les tests ne nécessitent pas de véritables identifiants.

## Fonctionnement des vérifications

Chaque exemple possède ses propres dépendances. Le lanceur partagé importe le SDK 2.4.0
depuis l'exemple du premier serveur plutôt que d'en installer une autre copie. L'adaptateur Node
est en version 2.1.2 ; les exemples qui utilisent l'extension MCP Apps épinglent la version 2.0.4.

## Étape 1 : Installer et compiler

Installez les paquets exacts de chaque fichier de verrouillage avant de compiler. Le lanceur parent
[MCP Apps](../../15-mcp-apps/README.md) compile aussi `my-app`, donc les deux
doivent d'abord disposer de leurs paquets. Exécutez ce bloc dans Bash :

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## Étape 2 : Tester les exemples individuellement

Exécutez les tests propres aux exemples depuis la racine du dépôt :

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## Étape 3 : Tester les serveurs ensemble

Exécutez une fois la suite de protocoles partagée depuis la racine du dépôt :

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Recherchez zéro échec dans le résumé final des tests de Node. Si le lanceur signale
un paquet SDK manquant ou `build/index.js`, vérifiez quel exemple est
nommé dans l'erreur. Terminez les deux boucles de l'étape 1 avant de relancer l'étape 3.

Le lanceur démarre neuf serveurs utilisant l'entrée et la sortie standard (stdio),
trois cibles HTTP et un hôte de test pour MCP Apps. Ses clients utilisent la
révision `2026-07-28` sans revenir à une version antérieure. Ils découvrent
les fonctionnalités, répertorient et appellent les outils, et lisent les ressources, les modèles et les invites
lorsque ces éléments sont disponibles. D'autres vérifications examinent directement les messages : par exemple,
une version non prise en charge renvoie `-32022` et une ressource manquante renvoie `-32602`.

La même suite transpile et exécute le fichier autonome réel
`02-client/client_example_typescript.ts`, et exécute également le client de base
compilé.

Les vérifications HTTP couvrent les en-têtes de routage, les vérifications locales de Host et Origin,
les échecs d'authentification et les vérifications de jeton de
[Authentification simple](../../11-simple-auth/README.md) :
portée, utilisateur, émetteur, audience et expiration. Elles vérifient également
l'absence d'en-têtes de session du protocole et confirment qu'il n'existe pas de flux GET
autonome.
L'exercice JWT utilise des noms de fichiers fournis explicitement, et non l'état de la connexion.
Le laboratoire JWT autonome est un exercice de signature de jeton, pas un serveur MCP.

Les tests du client de modèle simulent le fournisseur tout en exécutant le véritable
serveur MCP. Aucun identifiant cloud, déploiement ou service payant n'est requis.
Le rendu dans un navigateur, les appels réels aux fournisseurs, les intégrations d'éditeurs externes et
le déploiement dans un conteneur ou dans le cloud nécessitent une vérification distincte.

## Inspector

Utilisez Inspector 2.17.0 avec `--protocol-era modern`. Si un registre renvoie une erreur 404
pour cette version, compilez la
[version officielle](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)
au lieu de la remplacer par un paquet plus ancien. Les tests du SDK ne sont pas des exécutions d'Inspector.

Inspector simplifie la sortie qu'il affiche. Les tests partagés vérifient également
les champs des messages de protocole d'origine.

## Vérifiez votre compréhension

Un test de client de modèle réussi signifie-t-il que votre fournisseur réel est configuré ?
Non. La réponse du modèle est simulée ; le client appelle tout de même un véritable serveur MCP
local.

## Résumé et étape suivante

Les tests ciblés vérifient les exemples individuellement. La suite partagée vérifie les
messages échangés entre clients et serveurs. Retournez à
[Tests et débogage](../../08-testing/README.md) pour planifier votre propre test.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->