# Consommer un serveur avec Microsoft Foundry Toolkit pour Visual Studio Code

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** débutant ; facultatif. **Durée estimée :** 45–90 minutes, sans compter
la configuration. **Prérequis :** [Votre premier serveur](../01-first-server/README.md).

**Parcours facultatif :** à partir de [votre premier serveur](../01-first-server/README.md) ;
puis retournez au [parcours d’apprentissage](../README.md#your-learning-path).

Lorsque vous créez un agent d’IA, il ne s’agit pas seulement de générer des réponses intelligentes ; il s’agit aussi de donner à votre agent la capacité d’agir. C’est là qu’intervient le Model Context Protocol (MCP). MCP permet aux agents d’accéder facilement à des outils et services externes de manière cohérente. Voyez-le comme une boîte à outils à laquelle vous branchez votre agent et qu’il peut *vraiment* utiliser.
Ce n’est qu’une analogie, pas le produit Microsoft Foundry Toolbox ; voir
[Toolkit, Toolbox et pont](#toolkit-vs-toolbox-vs-bridge).

Supposons que vous connectiez un agent à votre serveur MCP de calculatrice. Tout à coup, votre agent peut effectuer des opérations mathématiques simplement en recevant une requête comme « Combien font 47 fois 89 ? » — sans avoir besoin d’écrire la logique en dur ni de créer des API personnalisées.

## Vue d’ensemble

Cette leçon explique comment connecter un serveur MCP de calculatrice à un agent avec
[Microsoft Foundry Toolkit pour Visual Studio Code](https://aka.ms/AIToolkit),
afin que votre agent puisse effectuer des opérations mathématiques en langage naturel.

Microsoft Foundry Toolkit simplifie le développement et les tests d’applications
d’IA générative avec des modèles locaux et hébergés dans le cloud.

*Remarque* : Toolkit prend actuellement en charge les modèles MCP Python et TypeScript.

## Toolkit, Toolbox et pont

Trois noms similaires désignent des choses différentes
([glossaire](../../00-Introduction/glossary.md#foundry-toolkit)).

| Nom | Description | À utiliser lorsque | En savoir plus |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Une extension VS Code, utilisée dans cette leçon | Vous développez des agents et des serveurs MCP dans votre éditeur | [Présentation de Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Un point de terminaison MCP géré dans un projet Foundry pour de nombreux outils : serveurs MCP, OpenAPI, A2A, recherche Web et plus encore | Plusieurs agents ont besoin d’un point de terminaison gouverné ; Azure est requis (ressources payantes) | [Présentation de Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **Pont MCP** | Un modèle de cours : votre code hôte propose des outils MCP à un agent Foundry sous forme d’outils de fonction | Vous voulez que votre code approuve et exécute chaque appel | [Leçon 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) et [appel de fonction](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit peut générer le code de démarrage d’une toolbox. Un outil Toolbox marqué
`require_approval=always` ne bloque pas `tools/call` ; le code de votre agent doit donc
[d’abord demander l’autorisation de l’utilisateur](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Note sur le protocole :** la compatibilité de Toolbox avec MCP 2026-07-28 n’a pas été
> testée ; ce cours ne fait aucune déclaration de compatibilité. Suivez le sujet dans
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Objectifs d’apprentissage

À la fin de cette leçon, vous serez en mesure de :

- Utiliser un serveur MCP avec Microsoft Foundry Toolkit.
- Configurer un agent pour qu’il puisse découvrir et utiliser les outils fournis par le serveur MCP.
- Utiliser des outils MCP en langage naturel.

## Approche

Voici, dans les grandes lignes, l’approche à adopter :

- Créer un agent et définir son invite système.
- Créer un serveur MCP avec des outils de calculatrice.
- Connecter Agent Builder au serveur MCP.
- Tester l’appel d’outils par l’agent en langage naturel.

Maintenant que nous comprenons le déroulement, configurons un agent d’IA pour utiliser des outils externes via MCP et ainsi améliorer ses capacités !

## Prérequis

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit pour Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 et un projet Microsoft Foundry avec un déploiement de modèle.
  Les requêtes de modèle peuvent entraîner des frais.

## Exercice : consommer un serveur

Dans cet exercice, vous allez créer, exécuter et améliorer un agent d’IA doté d’outils provenant
d’un serveur MCP dans Visual Studio Code à l’aide de Microsoft Foundry Toolkit.

### -0- Étape préliminaire : ajouter un déploiement Microsoft Foundry GPT-5.1

Créez une ressource Microsoft Foundry, déployez **GPT-5.1** et ajoutez le déploiement
à **Mes modèles**. Consultez le
[calendrier de retrait des modèles](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
au moment de choisir un déploiement.

1. Ouvrez **Microsoft Foundry Toolkit** depuis la **barre d’activité**.
1. Dans la section **Catalogue**, sélectionnez **Modèles** pour ouvrir le **Catalogue de modèles**. La sélection de **Modèles** ouvre le **Catalogue de modèles** dans un nouvel onglet de l’éditeur.
1. Connectez votre projet Microsoft Foundry et sélectionnez votre déploiement **GPT-5.1**.
1. Cliquez sur **+ Ajouter** pour ajouter le déploiement à votre liste **Mes modèles**.
1. Dans la **barre d’activité**, vérifiez que le déploiement apparaît dans la liste.

### -1- Créer un agent

**Agent (Prompt) Builder** vous permet de créer et de personnaliser vos propres agents alimentés par l’IA. Dans cette section, vous allez créer un agent et lui attribuer un modèle pour alimenter la conversation.

1. Ouvrez **Microsoft Foundry Toolkit** depuis la **barre d’activité**.
1. Dans la section **Outils**, sélectionnez **Agent (Prompt) Builder**. La sélection d’**Agent (Prompt) Builder** ouvre **Agent (Prompt) Builder** dans un nouvel onglet de l’éditeur.
1. Cliquez sur le bouton **+ Nouvel agent**. L’extension lance un assistant de configuration via la **palette de commandes**.
1. Saisissez le nom **Calculator Agent** et appuyez sur **Entrée**.
1. Dans **Agent (Prompt) Builder**, sélectionnez votre déploiement Foundry **GPT-5.1**.

### -2- Créer une invite système pour l’agent

Une fois la structure de l’agent créée, il est temps de définir sa personnalité et son objectif. Dans cette section, vous utiliserez la fonctionnalité **Générer une invite système** pour décrire le comportement attendu de l’agent — dans ce cas, un agent calculateur — et demander au modèle de rédiger l’invite système à votre place.

1. Dans la section **Invites**, cliquez sur le bouton **Générer une invite système**. Ce bouton ouvre le générateur d’invites, qui utilise l’IA pour créer une invite système pour l’agent.
1. Dans la fenêtre **Générer une invite**, saisissez ce qui suit : `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Cliquez sur le bouton **Générer**. Une notification apparaît dans le coin inférieur droit pour confirmer que l’invite système est en cours de génération. Une fois la génération terminée, l’invite apparaît dans le champ **Invite système** d’**Agent (Prompt) Builder**.
1. Vérifiez l’**invite système** et modifiez-la si nécessaire.

### -3- Créer un serveur MCP

Maintenant que vous avez défini l’invite système de votre agent — qui guide son comportement et ses réponses — il est temps de lui fournir des capacités pratiques. Dans cette section, vous allez créer un serveur MCP de calculatrice doté d’outils pour effectuer des additions, des soustractions, des multiplications et des divisions. Ce serveur permettra à votre agent d’effectuer des opérations mathématiques en temps réel en réponse à des invites en langage naturel.

![Capture d’écran de la partie inférieure de l’interface Calculator Agent dans Microsoft Foundry Toolkit pour Visual Studio Code.](../../../../translated_images/fr/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit comprend des modèles pour créer des serveurs MCP. Nous allons
utiliser le modèle Python pour le serveur MCP de calculatrice.

Pour cet exercice local, gardez le serveur lié à l’interface de bouclage. N’envoyez pas de données
sensibles dans les invites et ne partagez pas vos identifiants ; le fournisseur du modèle reçoit les invites.

*Remarque* : Toolkit prend actuellement en charge les modèles MCP Python et TypeScript.

1. Dans la section **Outils** d’**Agent (Prompt) Builder**, cliquez sur le bouton **+ Serveur MCP**. L’extension lance un assistant de configuration via la **palette de commandes**.
1. Sélectionnez **+ Ajouter un serveur**.
1. Sélectionnez **Créer un serveur MCP**.
1. Sélectionnez **python-weather** comme modèle.
1. Sélectionnez **Dossier par défaut** pour enregistrer le modèle de serveur MCP.
1. Saisissez le nom suivant pour le serveur : **Calculator**
1. Une nouvelle fenêtre Visual Studio Code s’ouvre. Sélectionnez **Oui, je fais confiance aux auteurs**.
1. Dans le terminal (**Terminal** > **Nouveau terminal**), créez un environnement virtuel : `python -m venv .venv`
1. Dans le terminal, activez l’environnement virtuel :
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Ouvrez **pyproject.toml** et vérifiez que la dépendance `mcp` est verrouillée sur le SDK Python 2.x utilisé dans cette leçon : `"mcp[cli]>=2.3.0,<3"`.
1. Dans le terminal, installez les dépendances : `pip install -e .[dev]`
1. Dans la vue **Explorateur** de la **barre d’activité**, développez le répertoire **src** et sélectionnez **server.py** pour ouvrir le fichier dans l’éditeur.
1. Remplacez le code du fichier **server.py** par ce qui suit, puis enregistrez :

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. Ouvrez **src/\_\_init\_\_.py**. Dans mcp 2.x, `host` et `port` sont transmis à `server.run()` au lieu d’être définis sur `server.settings`. Si le modèle contient `server.settings.port = port` et `server.settings.host = "127.0.0.1"`, supprimez ces deux lignes et modifiez l’appel à `server.run(...)` dans la même branche afin que le serveur utilise le transport HTTP Streamable (point de terminaison `/mcp`) au lieu du transport SSE obsolète :

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Ouvrez **.aitk/mcp.json**. Si l’entrée du serveur utilise `"type": "sse"` avec une URL se terminant par `/sse`, modifiez-la afin qu’Agent Builder se connecte au point de terminaison HTTP Streamable (conservez le nom et le port du serveur générés par le modèle) :

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Exécuter l’agent avec le serveur MCP de calculatrice

Maintenant que votre agent dispose d’outils, il est temps de les utiliser ! Dans cette section, vous allez envoyer des invites à l’agent pour vérifier et valider qu’il utilise l’outil approprié du serveur MCP de calculatrice.

![Capture d’écran de Calculator Agent appelant les outils MCP de calculatrice dans Microsoft Foundry Toolkit.](../../../../translated_images/fr/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Vous allez exécuter le serveur MCP de calculatrice sur votre machine locale. Le **Générateur
d’agents** héberge un client MCP qui s’y connecte.

1. Appuyez sur `F5` pour démarrer le débogage du serveur MCP. **Agent (Prompt) Builder** s’ouvre dans un nouvel onglet de l’éditeur. L’état du serveur est visible dans le terminal.
1. Dans le champ **Invite utilisateur** d’**Agent (Prompt) Builder**, saisissez l’invite suivante : `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Cliquez sur le bouton **Exécuter** pour générer la réponse de l’agent.
1. Vérifiez la sortie de l’agent. Le résultat arithmétique correct est **55 $**.
1. Examinez les détails de l’appel d’outil. Le modèle peut choisir différents outils ou répondre
   sans en utiliser. Une exécution faisant appel à des outils pourrait suivre ces étapes :
    - L’agent sélectionne les outils **multiply** et **subtract**.
    - Les valeurs `a` et `b` correspondantes sont attribuées à l’outil **multiply**.
    - Les valeurs `a` et `b` correspondantes sont attribuées à l’outil **subtract**.
    - La réponse de chaque outil est affichée dans le **Tool Response** correspondant.
    - La sortie finale du modèle est affichée dans le **Model Response** final.
1. Envoyez d’autres invites pour tester davantage l’agent. Vous pouvez modifier l’invite existante dans le champ **Invite utilisateur** en cliquant dans le champ et en remplaçant l’invite existante.
1. Une fois les tests de l’agent terminés, vous pouvez arrêter le serveur depuis le **terminal** en saisissant **CTRL/CMD+C** pour quitter.

## Dépannage

Si l’installation des dépendances échoue, vérifiez la version de Python et la sortie du
terminal, puis réessayez après avoir activé l’environnement virtuel. Si l’agent
ne parvient pas à se connecter, vérifiez le port généré et la sortie du terminal du serveur.

## Exercice

Essayez d’ajouter une entrée d’outil supplémentaire à votre fichier **server.py** (par exemple : renvoyer la racine carrée d’un nombre). Envoyez d’autres invites qui obligeraient l’agent à utiliser votre nouvel outil (ou les outils existants). N’oubliez pas de redémarrer le serveur pour charger les nouveaux outils.

## Solution

[Solution](./solution/README.md)

## Points clés à retenir

Voici les points clés à retenir de ce chapitre :

- Microsoft Foundry Toolkit peut utiliser des serveurs MCP et leurs outils.
- Vous pouvez ajouter de nouveaux outils aux serveurs MCP afin d’élargir les capacités de l’agent et de répondre à l’évolution des besoins.
- Microsoft Foundry Toolkit comprend des modèles de serveur MCP permettant de créer des outils personnalisés.

## Vérifier votre compréhension

Que devez-vous faire après avoir ajouté un outil à un serveur en cours d’exécution ? Redémarrer le
serveur, puis vérifier que l’hôte détecte et appelle le nouvel outil.

## Ressources supplémentaires

- [Documentation Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## Et ensuite

Retournez au [parcours d’apprentissage](../README.md#your-learning-path) pour continuer le
leçons essentielles et étape de sécurité.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->