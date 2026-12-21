# Débogage avec MCP Inspector

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Débutant. **Durée estimée:** 30 à 45 minutes, hors configuration.
**Prérequis:** [Votre premier serveur](../01-first-server/README.md) et
[Streamable HTTP](../06-http-streaming/README.md).

**Parcours:** [Précédent : Streamable HTTP](../06-http-streaming/README.md) |
[Suivant : Sécurité MCP](../../02-Security/README.md).

> [!NOTE]
> Les exemples réseau de ce guide utilisent le transport **Streamable HTTP** et le point de terminaison du serveur
> (`--transport http`) et son point de terminaison `/mcp` Le transport HTTP+SSE plus ancien
> transport (`/sse` point de terminaison) a été déprécié dans la spécification MCP `2025-03-26`; utilisez
> `--transport sse` uniquement pour tester les anciens serveurs qui n’ont pas encore migré.

Le **MCP Inspector** est un outil de débogage essentiel qui vous permet de tester et de dépanner vos serveurs MCP de façon interactive sans avoir besoin d’une application hôte d’IA complète. Considérez-le comme « Postman pour MCP » : il fournit une interface visuelle pour envoyer des requêtes, afficher les réponses et comprendre le comportement de votre serveur.

## Ce que vous apprendrez

Connecter Inspector à un serveur, examiner ses outils et ses réponses, et utiliser les messages d’erreur
pour dépanner une requête.

## Pourquoi utiliser MCP Inspector ?

Lors de la création de serveurs MCP, vous rencontrerez souvent les difficultés suivantes :

- **"Mon serveur est-il bien en cours d’exécution?"** - Inspector affiche l’état de la connexion
- **"Mes outils sont-ils correctement enregistrés?"** - Inspector répertorie tous les outils disponibles
- **"Quel est le format de la réponse?"** - Inspector affiche les réponses JSON complètes
- **"Pourquoi cet outil ne fonctionne-t-il pas?"** - Inspector affiche des messages d’erreur détaillés

## Prérequis

- Node.js 26.14.0 LTS (utilisé pour les vérifications en ligne de commande)
- npm (fourni avec Node.js)
- Un serveur MCP à tester (voir [Module 3.1 - Premier serveur](../01-first-server/README.md))

## Installation

Inspector 2.17.0 est concerné par un avis de sécurité [en amont](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Utilisez plutôt la version corrigée 2.18.0.

Ces commandes nécessitent que la version 2.18.0 d’Inspector soit disponible dans votre registre npm.
Si le registre ne trouve pas cette version, utilisez plutôt les
[instructions de compilation à partir des sources](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
pour une solution de rechange limitée à l’interface CLI, au lieu d’opter pour une version plus ancienne.

### Option 1 : exécution avec npx (Recommandé pour les tests rapides)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Option 2 : installation globale

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Option 3 : ajout à votre projet

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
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

Sélectionnez l’époque du protocole **moderne** dans l’interface. Les commandes CLI doivent inclure
`--protocol-era modern`; la valeur par défaut pour une cible ponctuelle peut être ancienne.
La solution de rechange par compilation des sources ci-dessus concerne la CLI, pas l’interface Web.

Pour obtenir un exemple local complet, suivez le
[guide TypeScript du premier serveur](../01-first-server/solution/typescript/README.md):
installez-le et compilez-le, puis utilisez sa commande CLI Inspector pour répertorier l’ `add`
outil. Les commandes ci-dessous utilisent des chemins de serveur fictifs ; remplacez-les par les chemins
de votre propre serveur.

### Serveurs stdio (Processus local)

Pour les serveurs qui communiquent par l’entrée standard/et la sortie standard :

Inspector démarre le serveur avec un environnement minimal ; les variables d’environnement du shell
ne sont donc pas transmises automatiquement. Utilisez `-e` uniquement pour les valeurs non sensibles.
Pour les serveurs qui nécessitent des identifiants, utilisez un mécanisme sécurisé de gestion des identifiants
adapté à votre environnement plutôt que de placer des secrets dans les arguments.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Les arguments de commande peuvent apparaître dans la liste des processus et l’historique du shell. Ne
placez pas de vrais identifiants sur la ligne de commande.

### Serveurs Streamable HTTP (Réseau)

Pour les serveurs exécutés en tant que services HTTP :

1. Démarrez d’abord votre serveur :
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Lancez Inspector et connectez-vous :
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Présentation de l’interface Inspector

Le diagramme conceptuel suivant illustre une session Inspector ; il ne s’agit pas
d’une capture d’écran exacte de l’interface actuelle :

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

## Test des outils

### Répertorier les outils disponibles

Un schéma d’entrée décrit les paramètres acceptés par un outil.

1. Cliquez sur l’onglet **Outils** de l’interface
2. Inspector appelle automatiquement `tools/list`
3. Vous verrez tous les outils enregistrés, avec :
   - Le nom de l’outil
   - La description
   - Le schéma d’entrée (des paramètres)

### Appeler un outil

1. Sélectionnez un outil dans la liste
2. Renseignez les paramètres obligatoires dans le formulaire
3. Cliquez sur **Exécuter l’outil**
4. Affichez la réponse dans le panneau des résultats

**Exemple : tester un outil de calculatrice**

Il s’agit d’un résultat donné à titre d’exemple ; le texte exact dépend du serveur.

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

### Débogage des erreurs d’outil

Lorsqu’un outil échoue, Inspector affiche :

Voici une erreur de protocole donnée à titre d’exemple. Certains échecs d’outils
renvoient plutôt un résultat d’outil avec `isError: true`.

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
| -32700 | Erreur d’analyse (JSON non valide) |
| -32600 | Requête non valide |
| -32601 | Méthode introuvable |
| -32602 | Paramètres non valides |
| -32603 | Erreur interne |

---

## Test des ressources

### Répertorier les ressources

Un URI identifie une ressource ; son type MIME décrit la nature du contenu qu’elle
renvoie, par exemple `application/json`.

1. Cliquez sur l’onglet **Ressources** de l’interface
2. Inspector appelle `resources/list`
3. Vous verrez :
   - Les URI des ressources
   - Les noms et les descriptions
   - Les types MIME

### Lire une ressource

1. Sélectionnez une ressource
2. Cliquez sur **Lire la ressource**
3. Affichez le contenu renvoyé

**Résultat donné à titre d’exemple:** La ressource et le contenu de votre serveur seront différents.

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

## Test des invites

### Répertorier les invites

1. Cliquez sur l’onglet **Invites** de l’interface
2. Inspector appelle `prompts/list`
3. Affichez les modèles d’invite disponibles

### Obtenir une invite

1. Sélectionnez une invite
2. Renseignez les arguments obligatoires, le cas échéant
3. Cliquez sur **Obtenir l’invite**
4. Affichez les messages d’invite générés

---

## Analyse du journal des messages

Le journal des messages affiche les messages du protocole MCP. `2026-07-28` n’a pas de
`initialize` établissement de liaison, et aucune requête préalable n’est nécessaire. Chaque serveur DOIT
implémenter `server/discover`; un client PEUT l’appeler ou PEUT envoyer une requête ordinaire
en premier, car chaque requête contient sa propre version et ses propres capacités
dans `_meta`.

Les deux transcriptions ci-dessous sont des **exemples de deux ordres valides**, et non une règle
suivie par Inspector ou tout autre client. Elles sont abrégées : les métadonnées obligatoires des requêtes et leur contenu sont omis pour plus de lisibilité. Utilisez l’
exemple HTTP manuel complet
[exemple HTTP manuel](../08-testing/README.md#manual-testing) pour les requêtes brutes.

**Exemple A : ce client commence par découvrir les capacités.**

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

L’ `first-request-without-discovery` étape de la transcription partagée
[de la transcription filaire 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) vérifie
l’exemple B sur un vrai serveur. Exécutez-le avec
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Éléments à vérifier

- **Requête/paires de réponses**: Chaque `→` doit avoir une correspondance `←`
- **Messages d’erreur**: Recherchez `"error"` dans les réponses
- **Durée**: Des intervalles importants peuvent indiquer des problèmes de performances
- **Version du protocole**: Le champ `_meta` de chaque requête déclare une version parmi celles prises en charge par le serveur `supportedVersions`; une version non prise en charge renvoie une erreur `-32022`

---

## Intégration à VS Code

Vous pouvez exécuter Inspector directement depuis VS Code :

### Utilisation de launch.json

Ouvrez l’exemple [TypeScript du premier serveur](../01-first-server/solution/typescript/README.md)
comme espace de travail VS Code. Les configurations suivantes utilisent son
`build/index.js`; compilez d’abord l’exemple.

Commencez par générer un nouveau `MCP_INSPECTOR_API_TOKEN` aléatoire dans l’environnement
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
        "@modelcontextprotocol/inspector@2.18.0",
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
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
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
la fenêtre de navigateur intégrée d’Inspector ; son `endsPattern` attend le message indiquant que le service Web est prêt. Gardez le jeton et l’URL locale privés.
message indiquant que le service Web est prêt. Gardez le jeton et l’URL locale privés.

---

## Scénarios de débogage courants

### Scénario 1 : le serveur ne se connecte pas

**Symptômes:** Inspector affiche « Déconnecté » ou reste bloqué sur « Connexion… »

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

### Scénario 2 : les outils ne s’affichent pas

**Symptômes:** L’onglet Outils affiche une liste vide

**Causes possibles:**
1. Les outils n’ont pas été enregistrés lors de l’initialisation du serveur
2. Le serveur a planté après le démarrage
3. `tools/list` Le gestionnaire renvoie un tableau vide

**Étapes de débogage:**
1. Vérifiez dans le journal des messages la `tools/list` réponse
2. Ajoutez de la journalisation au code d’enregistrement de vos outils
3. Vérifiez que les `@mcp.tool()` décorateurs sont présents (Python)

### Scénario 3 : l’outil renvoie une erreur

**Symptômes:** L’appel de l’outil renvoie une réponse d’erreur

**Approche de débogage:**
1. Lisez attentivement le message d’erreur
2. Vérifiez que les types des paramètres correspondent au schéma
3. Ajoutez un bloc try/catch avec des messages d’erreur détaillés
4. Vérifiez les traces de pile dans les journaux du serveur

**Exemple de gestion des erreurs améliorée:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Scénario 4 : le contenu de la ressource est vide

**Symptômes:** La ressource est renvoyée, mais son contenu est vide ou nul

**Liste de vérification:**
1. ✅ Le chemin du fichier ou l’URI est correct
2. ✅ Le serveur est autorisé à lire la ressource
3. ✅ Le contenu de la ressource est correctement renvoyé

---

## Fonctionnalités avancées d’Inspector

### En-têtes personnalisés (HTTP et SSE)

Ces commandes utilisent un jeton fictif. Évitez de transmettre de vrais identifiants sur la
ligne de commande, où d’autres processus ou l’historique du shell pourraient les exposer.

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Traces de pile pour les erreurs d’Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (ou `DEBUG`) fait afficher par Inspector des traces de pile complètes en cas d’échec. Pour voir ce que fait votre serveur, consultez sa sortie stderr, qu’Inspector affiche dans l’interface Web, ainsi que les messages du panneau d’historique.

### Enregistrement des sessions

Inspector peut exporter les journaux de messages pour une analyse ultérieure :
1. Cliquez sur **Exporter le journal** dans le panneau des messages
2. Enregistrez le fichier JSON
3. Avant de le partager, supprimez du journal les identifiants, jetons, données personnelles et autres
   informations sensibles.

---

## Bonnes pratiques

1. **Testez tôt et souvent** - Utilisez Inspector pendant le développement, pas seulement en cas de problème
2. **Commencez simplement** - Testez la connectivité de base avant les appels d’outils complexes
3. **Vérifiez le schéma** - De nombreuses erreurs sont dues à des types de paramètres incompatibles
4. **Lisez les messages d’erreur** - Les erreurs MCP sont généralement explicites
5. **Gardez Inspector ouvert** - Il aide à détecter les problèmes au fil du développement

---

## Résumé

Inspector vous aide à découvrir et à appeler les fonctionnalités du serveur, ainsi qu’à examiner les
réponses. Utilisez le mode de protocole moderne pour les exemples de cette leçon.

## Vérifiez votre compréhension

1. Que montre Inspector lorsque vous répertoriez les outils ?
2. Un appel local réussi à un outil prouve-t-il qu’un déploiement distant est sécurisé ?

La liste des outils décrit les outils disponibles sur le serveur. Un appel réussi aide à
vérifier le comportement, mais ne garantit pas la sécurité d’un déploiement distant.

## Étape suivante

Passez à [la sécurité MCP](../../02-Security/README.md). Ensuite, étudiez
[l’authentification simple](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), et
[la sécurité Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
Ensuite, revenez aux thèmes des [tests](../08-testing/README.md) et du
[déploiement](../09-deployment/README.md).

---

## Ressources complémentaires

- [Dépôt GitHub de MCP Inspector](https://github.com/modelcontextprotocol/inspector)
- [Spécification MCP - Messages de protocole](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Spécification JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->