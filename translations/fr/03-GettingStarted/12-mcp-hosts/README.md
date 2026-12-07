# Configuration des clients hôtes MCP populaires

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** Débutant ; optionnel. **Estimation :** 45–90 minutes, hors
configuration. **Prérequis :** [Votre premier serveur](../01-first-server/README.md).

**Parcours optionnel :** Depuis [votre premier serveur](../01-first-server/README.md);
puis revenir au [parcours d'apprentissage](../README.md#your-learning-path).

> [!NOTE]
> Les exemples HTTP de ce guide utilisent le transport **Streamable HTTP**, accessible à
> le point de terminaison `/mcp` du serveur (par exemple `http://localhost:8080/mcp`). Le
> transport HTTP+SSE plus ancien (point de terminaison `/sse`) a été déprécié dans la spécification MCP
> `2025-03-26`; n'utilisez-le que pour des serveurs hérités qui n'ont pas encore migré.
> Les exemples `localhost` sont uniquement locaux. Les serveurs distants nécessitent HTTPS et
> une authentification et une autorisation appropriées.

Ce guide explique comment configurer et utiliser des serveurs MCP avec des applications hôtes d'IA populaires.
Chaque hôte a sa propre approche de configuration. Vérifiez sa
documentation pour la prise en charge de la révision du protocole et des fonctionnalités du serveur.

## Ce que vous apprendrez

Identifier un hôte et ses clients MCP, choisir une connexion locale ou HTTP, et
examiner les autorisations dont un serveur a besoin avant de se connecter.

## Qu'est-ce qu'un hôte MCP ?

Un **hôte MCP** est une application d'IA qui crée un client MCP pour chaque
serveur auquel elle se connecte. L'hôte est l'interface que vous utilisez ; les clients
échangent des messages avec les serveurs, qui fournissent des outils et des données.

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## Prérequis

- Un serveur MCP auquel se connecter (voir [Module 3.1 - Premier serveur](../01-first-server/README.md))
- L'application hôte installée sur votre système
- Familiarité de base avec les fichiers de configuration JSON

---

## 1. Claude Desktop

**Claude Desktop** est l'application de bureau officielle d'Anthropic qui prend en charge MCP nativement.

### Installer Claude Desktop

1. Téléchargez Claude Desktop depuis [claude.ai/download](https://claude.ai/download)
2. Installez-le et connectez-vous avec votre compte Anthropic

### Configurer Claude Desktop

Claude Desktop utilise un fichier de configuration JSON pour définir les serveurs MCP.
Les chemins et noms d'exemples de serveur ci-dessous sont des espaces réservés ; remplacez-les par
les commandes pour les serveurs que vous avez installés. Examinez chaque commande avant de l'exécuter.

**Emplacement du fichier de configuration :**
- **macOS** : `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows** : `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux** : `~/.config/Claude/claude_desktop_config.json`

**Exemple de configuration :**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### Options de configuration

| Champ | Description | Exemple |
|-------|-------------|---------|
| `command` | L'exécutable à lancer | `"python"`, `"node"`, `"npx"` |
| `args` | Arguments de la ligne de commande | `["-m", "my_server"]` |
| `env` | Variables d'environnement | `{"API_KEY": "xxx"}` |
| `cwd` | Répertoire de travail | `"/path/to/server"` |

> **Serveurs distants :** `claude_desktop_config.json` lance des serveurs locaux (stdio)
> serveurs. Pour connecter Claude Desktop à un serveur Streamable HTTP distant, ouvrez
> **Settings → Connectors → Add custom connector** et entrez
> `https://.../mcp` URL. Voir [Se connecter à des serveurs MCP distants](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Tester votre configuration

1. Enregistrez le fichier de configuration
2. Redémarrez complètement Claude Desktop (quittez l'application et rouvrez-la)
3. Ouvrez une nouvelle conversation
4. Recherchez l'icône 🔌 indiquant les serveurs connectés
5. Essayez de demander à Claude d'utiliser un de vos outils

### Dépannage de Claude Desktop

**Serveur n'apparaît pas :**
- Vérifiez la syntaxe du fichier de configuration avec un validateur JSON
- Assurez-vous que le chemin de la commande est correct
- Vérifiez les journaux de Claude Desktop : Aide → Afficher les journaux

**Le serveur plante au démarrage :**
- Testez d'abord votre serveur manuellement dans le terminal
- Vérifiez que les variables d'environnement sont correctement définies
- Assurez-vous que toutes les dépendances sont installées

---

## 2. VS Code avec GitHub Copilot

VS Code prend en charge MCP via les extensions GitHub Copilot Chat.

### Prérequis pour VS Code

1. VS Code 1.99+ installé
2. Extension GitHub Copilot installée
3. Extension GitHub Copilot Chat installée

### Configurer VS Code

Pour une nouvelle session Copilot, suivez la [leçon VS Code](../04-vscode/README.md)
et utilisez la configuration native de Copilot. Les exemples ci-dessous utilisent l'ancien
format géré par l'éditeur pour le Local harness déprécié ; les entrées existantes éligibles
peuvent être transférées vers Copilot. Voir la [référence de configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pour les différents formats et limitations.

**Configuration d'espace de travail héritée** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

Utilisez `"type": "http"` pour les serveurs qui utilisent le transport Streamable HTTP, et `"type": "sse"` uniquement pour les serveurs qui utilisent encore le transport HTTP+SSE hérité.

**Configuration utilisateur héritée :** les entrées utilisateur gérées par l'éditeur utilisent le même
`servers` format, par exemple :

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

Voir [Utiliser des serveurs MCP dans VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) pour toutes les options.

### Utiliser MCP dans VS Code

1. Ouvrez une session de chat et sélectionnez **Copilot** comme cible de session.
2. Sélectionnez **Configure Tools** dans le champ de saisie du chat pour voir les outils MCP et les activer ou les désactiver
3. Utilisez le langage naturel pour invoquer des outils : "Calculer 25 * 48 en utilisant la calculatrice"

### Dépannage de VS Code

**Les serveurs MCP ne se chargent pas :**
- Vérifiez le panneau Output → « MCP » pour les journaux d'erreurs
- Rechargez la fenêtre : Ctrl+Shift+P → « Developer: Reload Window »
- Vérifiez d'abord que le serveur fonctionne indépendamment

---

## 3. Cursor

**Cursor** est un éditeur de code orienté IA avec prise en charge MCP intégrée.

### Installer Cursor

1. Téléchargez Cursor depuis [cursor.com](https://cursor.com)
2. Installez et connectez-vous

### Configurer Cursor

Cursor utilise un format de configuration similaire à Claude Desktop.

**Emplacement du fichier de configuration :**
- **macOS** : `~/.cursor/mcp.json`
- **Windows** : `%USERPROFILE%\.cursor\mcp.json`
- **Linux** : `~/.cursor/mcp.json`

**Exemple de configuration :**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

L'entrée `github` utilise le serveur MCP distant officiel de GitHub ([github/github-mcp-server](https://github.com/github/github-mcp-server)) ; le paquet npm plus ancien `@modelcontextprotocol/server-github` est archivé et non maintenu. `${env:GITHUB_PAT}` lit un jeton d'accès personnel GitHub depuis votre environnement, de sorte que le jeton n'est pas stocké dans le fichier.

### Utiliser MCP dans Cursor

1. Ouvrez le chat IA de Cursor (Ctrl+L / Cmd+L)
2. Les outils MCP apparaissent automatiquement dans les suggestions
3. Demandez à l'IA d'effectuer des tâches en utilisant les serveurs connectés

---

## 4. Cline

**Cline** est un agent de codage open-source qui s'exécute comme extension VS Code, plugin JetBrains et outil en ligne de commande. Tous partagent la même prise en charge MCP. Les sections ci‑dessous utilisent l'interface en ligne de commande (CLI).

### Installer Cline

```bash
npm install -g cline
```

### Configurer Cline

Connectez-vous ou configurez d'abord un fournisseur de modèle :

```bash
cline auth
```

Ajoutez des serveurs MCP avec l'assistant interactif. Pour un serveur stdio, tout ce qui suit `--` est la commande et ses arguments ; les serveurs distants prennent un transport et une URL :

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

L'assistant nécessite un terminal interactif (TTY).

### Utiliser Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Voir `cline --help` et [cline.bot](https://cline.bot) pour toutes les options.

---

## 5. Windsurf

**Windsurf** est un autre éditeur de code propulsé par l'IA avec prise en charge MCP.

### Configurer Windsurf

Windsurf fait maintenant partie de Devin Desktop, et sa configuration MCP a changé. Les serveurs MCP sont configurés dans un fichier `mcp_config.json`, soit pour un projet (commité dans le dépôt), soit pour votre utilisateur. Les emplacements des fichiers et le format sont décrits dans la [documentation MCP](https://docs.windsurf.com/windsurf/cascade/mcp). Il prend en charge les transports stdio, Streamable HTTP et SSE.

---

## Comparaison des types de transport

Consultez la documentation actuelle de l'hôte pour les transports pris en charge et la version du protocole
MCP définit deux transports standard :

- **stdio** (entrée/sortie standard) connecte un hôte à un processus local qu'il démarre.
- **Streamable HTTP** peut se connecter à un serveur local ou distant (le point de terminaison généralement
  `/mcp`).

L'ancien HTTP+SSE (`/sse`) est déprécié. Certains hôtes l'acceptent encore pour des
serveurs plus anciens, mais les nouveaux serveurs devraient utiliser Streamable HTTP.

---

## Dépannage courant

### Le serveur ne démarre pas

1. **Testez d'abord le serveur manuellement :**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Vérifiez le chemin de la commande :**
   - Utilisez des chemins absolus lorsque c'est possible
   - Assurez-vous que l'exécutable est dans votre PATH

3. **Vérifiez les dépendances :**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Le serveur se connecte mais les outils ne fonctionnent pas

1. **Vérifiez les journaux du serveur** - La plupart des hôtes ont des options de journalisation
2. **Vérifiez l'enregistrement des outils** - Utilisez MCP Inspector pour tester
3. **Vérifiez les autorisations** - Certains outils nécessitent un accès aux fichiers/réseau

### Les variables d'environnement ne sont pas transmises

- Certains hôtes filtrent/assainissent les variables d'environnement
- Utilisez explicitement le champ de configuration `env`
- Évitez les données sensibles dans les fichiers de configuration (utilisez la gestion des secrets)

---

## Bonnes pratiques de sécurité

1. **Ne commitez jamais de clés API** dans les fichiers de configuration
2. **Utilisez des variables d'environnement** pour les données sensibles
3. **Limitez les autorisations du serveur** à ce qui est strictement nécessaire
4. **Passez en revue le code du serveur** avant d'accorder l'accès à votre système
5. **Utilisez des listes d'autorisation** pour l'accès au système de fichiers et au réseau

## Vérifiez votre compréhension

Pourquoi examiner un serveur avant de l'ajouter à un hôte ? Les outils d'un serveur peuvent accéder
aux fichiers ou au réseau en utilisant des autorisations accordées sur votre machine.

## Résumé

Un hôte MCP se connecte à chaque serveur via un client. Choisissez un transport
pris en charge par les deux parties et examinez les autorisations du serveur avant de vous connecter.

---

## Et ensuite

Retournez au [parcours d'apprentissage](../README.md#your-learning-path). Pour le matériel connexe,
voir [MCP Inspector](../13-mcp-inspector/README.md),
[votre premier serveur](../01-first-server/README.md), ou
[sujets avancés](../../05-AdvancedTopics/README.md).

---

## Ressources supplémentaires

- [Documentation MCP de Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Utiliser des serveurs MCP dans VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [Spécification MCP - Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Documentation MCP de Cursor](https://cursor.com/docs/context/mcp)
- [Registre officiel des serveurs MCP](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->