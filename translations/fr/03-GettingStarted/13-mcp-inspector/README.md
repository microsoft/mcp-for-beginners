# Déboguer avec MCP Inspector

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Débutant. **Durée estimée:** 30 à 45 minutes, hors installation.
**Prérequis:** [Votre premier serveur](../01-first-server/README.md) et
[Streamable HTTP](../06-http-streaming/README.md).

**Parcours:** [Précédent : Streamable HTTP](../06-http-streaming/README.md) |
[Suivant : sécurité MCP](../../02-Security/README.md).

> [!NOTE]
> Les exemples réseau de ce guide utilisent le transport **Streamable HTTP** ainsi que
> (`--transport http`) et le point de terminaison `/mcp` du serveur. L’ancien transport HTTP+SSE
> et son point de terminaison (`/sse` point de terminaison) ont été rendus obsolètes dans la spécification MCP `2025-03-26`; utilisez
> `--transport sse` uniquement pour tester les anciens serveurs qui n’ont pas encore migré.

L’outil **MCP Inspector** est un outil de débogage essentiel qui vous permet de tester et de dépanner vos serveurs MCP de manière interactive, sans avoir besoin d’une application hôte d’IA complète. Voyez-le comme un « Postman pour MCP » : il fournit une interface visuelle pour envoyer des requêtes, consulter les réponses et comprendre le comportement de votre serveur.

## Ce que vous allez apprendre

Connecter Inspector à un serveur, examiner ses outils et leurs réponses, puis utiliser les
détails des erreurs pour dépanner une requête.

## Pourquoi utiliser MCP Inspector ?

Lors de la création de serveurs MCP, vous rencontrerez souvent les difficultés suivantes :

- **"Mon serveur fonctionne-t-il vraiment?"** - Inspector affiche l’état de la connexion
- **"Mes outils sont-ils correctement enregistrés?"** - Inspector répertorie tous les outils disponibles
- **"Quel est le format de la réponse?"** - Inspector affiche les réponses JSON complètes
- **"Pourquoi cet outil ne fonctionne-t-il pas?"** - Inspector affiche des messages d’erreur détaillés

## Prérequis

- Node.js 26.14.0 LTS (utilisé pour les vérifications en ligne de commande)
- npm (fourni avec Node.js)
- Un serveur MCP à tester (voir [Module 3.1 - Premier serveur](../01-first-server/README.md))

## Installation

Ces commandes nécessitent que Inspector 2.17.0 soit disponible dans votre registre npm.
Si le registre ne trouve pas cette version, utilisez les
[instructions de compilation à partir du code source](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
pour disposer d’une solution limitée à la CLI, plutôt que de choisir une version plus ancienne.

### Option 1 : exécuter avec npx (Recommandé pour un test rapide)

```bash
npx @modelcontextprotocol/inspector@2.17.0
```

### Option 2 : installer globalement

```bash
npm install -g @modelcontextprotocol/inspector@2.17.0
mcp-inspector
```

### Option 3 : ajouter à votre projet

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.17.0
```

Ajoutez à `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Connexion à votre serveur

Sélectionnez l’ère du protocole **modern** dans l’interface. Les commandes CLI doivent inclure
`--protocol-era modern`; la valeur par défaut pour une cible ponctuelle peut être legacy.
La solution de compilation à partir du code source ci-dessus concerne la CLI, pas l’interface Web.

Pour un exemple local complet, suivez le
[guide du premier serveur TypeScript](../01-first-server/solution/typescript/README.md):
installez-le et compilez-le, puis utilisez sa commande Inspector CLI pour répertorier l’outil `add`
. Les commandes ci-dessous utilisent des chemins de serveur fictifs ; remplacez-les par les chemins
de votre propre serveur.

### Serveurs stdio (Processus local)

Pour les serveurs qui communiquent via l’entrée/sortie standard :

Inspector démarre le serveur avec un environnement minimal, de sorte que les variables du shell
ne sont pas transmises automatiquement. Utilisez `-e` uniquement pour les valeurs non sensibles.
Pour les serveurs nécessitant des identifiants, utilisez un mécanisme sécurisé
adapté à votre environnement plutôt que de placer des secrets dans les arguments.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.17.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.17.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.17.0 -e LOG_LEVEL=info python server.py
```

Les arguments de commande peuvent apparaître dans la liste des processus et dans l’historique du shell. Ne placez pas
de véritables identifiants sur la ligne de commande.

### Serveurs Streamable HTTP (Réseau)

Pour les serveurs exécutés en tant que services HTTP :

1. Démarrez d’abord votre serveur :
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Lancez Inspector et connectez-vous :
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.17.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.17.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Présentation de l’interface Inspector

Le schéma conceptuel suivant illustre une session Inspector ; il ne s’agit pas
d’une capture exacte de l’interface actuelle :

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Tester les outils

### Répertorier les outils disponibles

Un schéma d’entrée décrit les paramètres acceptés par un outil.

1. Cliquez sur l’onglet **Tools** pour afficher les outils
2. Inspector appelle automatiquement `tools/list`
3. Vous verrez tous les outils enregistrés avec :
   - Le nom de l’outil
   - Sa description
   - Son schéma d’entrée (paramètres)

### Appeler un outil

1. Sélectionnez un outil dans la liste
2. Renseignez les paramètres requis dans le formulaire
3. Cliquez sur **Run Tool**
4. Consultez la réponse dans le panneau des résultats

**Exemple : tester un outil de calcul**

Ce résultat est donné à titre d’exemple ; le texte exact dépend du serveur.

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### Déboguer les erreurs d’outil

Lorsqu’un outil échoue, Inspector affiche les détails de l’erreur :

L’exemple suivant illustre une erreur de protocole. Certains échecs d’outil
renvoient plutôt un résultat d’outil contenant `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Codes d’erreur courants :
| Code | Signification |
|------|---------|
| -32700 | Erreur d’analyse (JSON invalide) |
| -32600 | Requête invalide |
| -32601 | Méthode introuvable |
| -32602 | Paramètres invalides |
| -32603 | Erreur interne |

---

## Tester les ressources

### Répertorier les ressources

Une URI identifie une ressource ; son type MIME décrit le type de contenu qu’elle
renvoie, par exemple `application/json`.

1. Cliquez sur l’onglet **Resources** pour afficher les ressources
2. Inspector appelle `resources/list`
3. Vous verrez :
   - Les URI des ressources
   - Les noms et descriptions
   - Les types MIME

### Lire une ressource

1. Sélectionnez une ressource
2. Cliquez sur **Read Resource**
3. Consultez le contenu renvoyé

**Résultat à titre d’exemple:** La ressource et le contenu de votre serveur seront différents.

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## Tester les prompts

### Répertorier les prompts

1. Cliquez sur l’onglet **Prompts** pour afficher les prompts
2. Inspector appelle `prompts/list`
3. Consultez les modèles de prompts disponibles

### Obtenir un prompt

1. Sélectionnez un prompt
2. Renseignez les arguments requis
3. Cliquez sur **Get Prompt**
4. Consultez les messages du prompt généré

---

## Analyse du journal des messages

Le journal des messages affiche les messages du protocole MCP. `2026-07-28` ne comporte pas de
`initialize` négociation initiale et aucune requête ne doit nécessairement être envoyée en premier. Chaque serveur DOIT
implémenter `server/discover`; un client PEUT l’appeler ou PEUT envoyer d’abord une requête
ordinaire, car chaque requête comporte sa propre version et ses propres capacités
dans `_meta`.

Les deux échanges ci-dessous sont **des exemples de deux séquences valides**, et non une règle
suivie par Inspector ou tout autre client. Ils sont abrégés : par souci de lisibilité, ils omettent
les métadonnées et le contenu obligatoires des requêtes. Utilisez l’
[exemple HTTP manuel](../08-testing/README.md#manual-testing) complet pour les requêtes brutes.

**Exemple A : ce client effectue d’abord une découverte.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Exemple B : ce client ignore la découverte.** `tools/list` est la première requête moderne
et elle réussit :

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

L’étape `first-request-without-discovery` de l’
[échange réseau 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) partagé vérifie
l’exemple B avec un serveur réel. Exécutez-le avec
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Points à examiner

- **Paires requête/réponse**: Chaque `→` doit avoir un élément correspondant `←`
- **Messages d’erreur**: Recherchez `"error"` dans les réponses
- **Délais**: De longs intervalles peuvent indiquer des problèmes de performance
- **Version du protocole**: Le champ `_meta` de chaque requête déclare une version issue du champ `supportedVersions`du serveur ; une version non prise en charge renvoie l’erreur `-32022`

---

## Intégration à VS Code

Vous pouvez exécuter Inspector directement depuis VS Code :

### Utilisation de launch.json

Ouvrez l’ [exemple compilé du premier serveur TypeScript](../01-first-server/solution/typescript/README.md)
comme espace de travail VS Code. Les configurations suivantes utilisent son
`build/index.js`; compilez d’abord l’exemple.

Générez d’abord un nouveau `MCP_INSPECTOR_API_TOKEN` aléatoire dans l’environnement
utilisé pour démarrer VS Code. Par exemple, dans un shell où Node.js est disponible :

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Démarrez VS Code depuis cet environnement afin que ses tâches et sa configuration de lancement
héritent de la même valeur. Ne partagez pas le jeton.

Ajoutez à `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.17.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### Utilisation des tâches

Ajoutez à `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.17.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

La tâche et le navigateur utilisent le même jeton fourni par l’environnement. La tâche désactive
la fenêtre de navigateur propre à Inspector ; son `endsPattern` attend le message indiquant que le service Web
est prêt. Gardez le jeton et l’URL locale confidentiels.

---

## Scénarios de débogage courants

### Scénario 1 : le serveur ne se connecte pas

**Symptômes:** Inspector affiche « Disconnected » ou reste bloqué sur « Connecting... »

**Liste de vérification:**
1. ✅ La commande du serveur est-elle correcte ?
2. ✅ Toutes les dépendances sont-elles installées ?
3. ✅ Le chemin du serveur est-il absolu ou relatif au répertoire courant ?
4. ✅ Les variables d’environnement requises sont-elles définies ?

**Étapes de débogage:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Scénario 2 : les outils n’apparaissent pas

**Symptômes:** L’onglet Tools affiche une liste vide

**Causes possibles:**
1. Les outils ne sont pas enregistrés lors de l’initialisation du serveur
2. Le serveur a planté après son démarrage
3. `tools/list` Le gestionnaire renvoie un tableau vide

**Étapes de débogage:**
1. Recherchez la réponse `tools/list` dans le journal des messages
2. Ajoutez des traces au code d’enregistrement des outils
3. Vérifiez que les décorateurs `@mcp.tool()` sont présents (Python)

### Scénario 3 : l’outil renvoie une erreur

**Symptômes:** L’appel de l’outil renvoie une réponse d’erreur

**Méthode de débogage:**
1. Lisez attentivement le message d’erreur
2. Vérifiez que les types de paramètres correspondent au schéma
3. Ajoutez un bloc try/catch avec des messages d’erreur détaillés
4. Recherchez les traces de pile dans les journaux du serveur

**Exemple de gestion améliorée des erreurs:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Scénario 4 : contenu de ressource vide

**Symptômes:** La ressource est renvoyée, mais son contenu est vide ou nul

**Liste de vérification:**
1. ✅ Le chemin du fichier ou l’URI est correct
2. ✅ Le serveur est autorisé à lire la ressource
3. ✅ Le contenu de la ressource est renvoyé correctement

---

## Fonctionnalités avancées d’Inspector

### En-têtes personnalisés (HTTP et SSE)

Ces commandes utilisent un jeton fictif. Évitez de passer de véritables identifiants sur la
ligne de commande, où d’autres processus ou l’historique du shell pourraient les exposer.

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.17.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.17.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Traces de pile pour les erreurs d’Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.17.0 python server.py
```

`MCP_DEBUG` (ou `DEBUG`) permet à Inspector d’afficher les traces de pile complètes lorsqu’il échoue. Pour voir ce que fait votre serveur, consultez sa sortie stderr, qu’Inspector affiche dans l’interface Web, ainsi que les messages du panneau d’historique.

### Enregistrer les sessions

Inspector peut exporter les journaux de messages pour une analyse ultérieure :
1. Cliquez sur **Export Log** dans le panneau des messages
2. Enregistrez le fichier JSON
3. Avant de le partager, supprimez du journal les identifiants, jetons, données personnelles et autres
   informations sensibles.

---

## Bonnes pratiques

1. **Testez tôt et souvent** - Utilisez Inspector pendant le développement, pas seulement en cas de panne
2. **Commencez simplement** - Testez la connectivité de base avant les appels d’outils complexes
3. **Vérifiez le schéma** - De nombreuses erreurs proviennent de types de paramètres incompatibles
4. **Lisez les messages d’erreur** - Les erreurs MCP sont généralement explicites
5. **Gardez Inspector ouvert** - Il aide à détecter les problèmes pendant le développement

---

## Résumé

Inspector vous aide à découvrir et à appeler les fonctionnalités du serveur, ainsi qu’à examiner
les réponses. Utilisez le mode de protocole moderne pour les exemples de cette leçon.

## Vérifiez vos connaissances

1. Qu’affiche Inspector lorsque vous répertoriez les outils ?
2. Un appel d’outil local réussi prouve-t-il qu’un déploiement distant est sécurisé ?

La liste des outils décrit les outils disponibles sur le serveur. Un appel réussi aide à
vérifier le comportement, mais ne garantit pas la sécurité d’un déploiement distant.

## Prochaines étapes

Passez à la [sécurité MCP](../../02-Security/README.md). Étudiez ensuite
[l’authentification simple](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), puis
[la sécurité Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
Revenez ensuite aux [tests](../08-testing/README.md) et au
[déploiement](../09-deployment/README.md).

---

## Ressources supplémentaires

- [Dépôt GitHub de MCP Inspector](https://github.com/modelcontextprotocol/inspector)
- [Spécification MCP - Messages du protocole](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Spécification JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->