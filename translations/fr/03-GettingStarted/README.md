# Pour commencer

Cette leçon porte sur la [spécification MCP du 28/07/2026](https://modelcontextprotocol.io/specification/2026-07-28).

[![Créez votre premier serveur MCP](../../../translated_images/fr/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Cliquez sur l’image ci-dessus pour voir la vidéo de cette leçon)_

## Votre parcours d’apprentissage

Commencez par terminer les [concepts fondamentaux](../01-CoreConcepts/README.md). Suivez ensuite ces
leçons dans l’ordre. Un **serveur** expose des outils ou des données ; un **client** s’y connecte.
Un grand modèle de langage (LLM) est facultatif pour les deux premières leçons.
Stdio signifie entrée et sortie standard : les flux qu’un hôte utilise pour échanger
des messages avec un processus serveur local.

1. [Créez votre premier serveur](01-first-server/README.md).
2. [Créez un client](02-client/README.md).
3. [Ajoutez un LLM à votre client](03-llm-client/README.md).
4. [Utilisez un serveur dans Visual Studio Code](04-vscode/README.md).
5. [Utilisez le transport stdio local](05-stdio-server/README.md).
6. [Utilisez Streamable HTTP](06-http-streaming/README.md).
7. [Inspectez et déboguez un serveur](13-mcp-inspector/README.md).

Étudiez ensuite la [sécurité MCP](../02-Security/README.md), puis
[l’authentification simple](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md) et
[la sécurité Microsoft Entra](../05-AdvancedTopics/mcp-security-entra/README.md).
Revenez ici pour les [tests](08-testing/README.md) et le
[déploiement](09-deployment/README.md), puis poursuivez avec
[la mise en œuvre pratique](../04-PracticalImplementation/README.md).

### Parcours facultatifs

Découvrez [Microsoft Foundry Toolkit](07-aitk/README.md) ou
[d’autres hôtes MCP](12-mcp-hosts/README.md) après avoir appris à lancer un serveur local.
Après le parcours principal, essayez [l’utilisation avancée des serveurs](10-advanced/README.md),
[les requêtes sans état et les handles explicites](17-stateless-core/README.md),
[les demandes d’entrée utilisateur en plusieurs allers-retours](18-multi-round-trip/README.md) (y compris le
mode URL : posez une question dans le navigateur sans exposer d’identifiants),
[les abonnements et les événements de modification](19-subscriptions/README.md),
[la migration d’un pair de novembre et la preuve du protocole exécuté](20-migrate-legacy-peer/README.md), ou
[MCP Apps](15-mcp-apps/README.md). Ces sujets dépassent le parcours pour débutants.

Les démos Sampling autonomes ont été supprimées. Consultez
[ce qu’est devenu le cours 3.14](14-sampling/README.md) : demandez à un utilisateur en 3.18, ou appelez
directement un modèle en 5.6.

**Facultatif – cloud requis :** [Qu’est-ce que Foundry Toolbox ?](16-foundry-toolbox/README.md)
répertorie les outils d’une boîte à outils Microsoft Foundry. Elle nécessite Azure (ressources payantes)
et ne fait pas partie du parcours gratuit pour débutants.

Le Model Context Protocol (MCP) est un protocole ouvert qui standardise la manière dont les applications fournissent du contexte aux LLM. Voyez MCP comme un port USB-C pour les applications d’IA : il offre un moyen standardisé de connecter des modèles d’IA à différentes sources de données et à divers outils.

## Objectifs d’apprentissage

À la fin de cette leçon, vous serez en mesure de :

- Configurer des environnements de développement MCP en C#, Java, Python, TypeScript et JavaScript
- Créer et déployer des serveurs MCP de base avec des fonctionnalités personnalisées (ressources, invites et outils)
- Créer des applications hôtes qui se connectent aux serveurs MCP
- Tester et déboguer des implémentations MCP
- Comprendre les difficultés courantes de configuration et leurs solutions
- Connecter vos implémentations MCP aux services LLM populaires

## Configurer votre environnement MCP

Avant de commencer à travailler avec MCP, il est important de préparer votre environnement de développement et de comprendre le flux de travail de base. Cette section vous guidera à travers les étapes de configuration initiales pour vous assurer un bon démarrage avec MCP.

### Prérequis

Avant de vous lancer dans le développement MCP, assurez-vous d’avoir :

- **Environnement de développement** : pour le langage de votre choix (C#, Java, Python, TypeScript ou JavaScript)
- **IDE/éditeur** : Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm ou tout éditeur de code moderne
- **Gestionnaires de packages** : NuGet, Maven/Gradle, pip ou npm/yarn
- **Clés API** : uniquement pour les exemples qui appellent un service d’IA externe ; le premier
  serveur et le premier client locaux n’en nécessitent pas. Ne stockez pas les clés dans le contrôle de code source.


### SDK officiels

Dans les prochains chapitres, vous découvrirez des solutions développées en Python, TypeScript,
Java et .NET. Voici les SDK officiels.

La prise en charge de MCP `2026-07-28` par les SDK est déployée indépendamment pour chaque langage.
Avant d’exécuter un exemple, vérifiez la version de son package et les notes de version du SDK
pour connaître les révisions de protocole prises en charge. Consultez la
[liste officielle des SDK](https://modelcontextprotocol.io/docs/sdk) :
- [SDK C#](https://github.com/modelcontextprotocol/csharp-sdk) - Maintenu en collaboration avec Microsoft
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk) - Maintenu en collaboration avec Spring AI
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - L’implémentation officielle de TypeScript
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk) - L’implémentation officielle de Python (`MCPServer`, appelé `FastMCP` avant le SDK 2.x)
- [SDK Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - L’implémentation officielle de Kotlin
- [SDK Swift](https://github.com/modelcontextprotocol/swift-sdk) - Maintenu en collaboration avec Loopwork AI
- [SDK Rust](https://github.com/modelcontextprotocol/rust-sdk) - L’implémentation officielle de Rust
- [SDK Go](https://github.com/modelcontextprotocol/go-sdk) - L’implémentation officielle de Go

## Vérifiez votre compréhension

1. Quelle est la différence entre un client MCP et un serveur MCP ?
2. Quel transport lance un serveur local en tant que sous-processus ?
3. Que devriez-vous étudier avant d’exposer un serveur à d’autres utilisateurs ?

Un client MCP se connecte à un serveur, qui expose des fonctionnalités telles que des outils.
Le transport stdio utilise un sous-processus local. Étudiez la partie consacrée à la sécurité avant
de rendre un serveur accessible à d’autres personnes.

## Points clés à retenir

- La configuration d’un environnement de développement MCP est simple grâce aux SDK propres à chaque langage
- La création de serveurs MCP consiste à créer et à enregistrer des outils dotés de schémas clairs
- Les clients MCP se connectent aux serveurs et aux modèles pour tirer parti de capacités étendues
- Les tests et le débogage sont essentiels pour obtenir des implémentations MCP fiables
- Les options de déploiement vont du développement local aux solutions basées sur le cloud

## Mise en pratique

Nous proposons un ensemble d’exemples qui complète les exercices que vous trouverez dans tous les chapitres de cette section. De plus, chaque chapitre comporte également ses propres exercices et travaux pratiques

- [Calculatrice Java](./samples/java/calculator/README.md)
- [Calculatrice .NET](./samples/csharp/README.md)
- [Calculatrice JavaScript](./samples/javascript/README.md)
- [Calculatrice TypeScript](./samples/typescript/README.md)
- [Calculatrice Python](./samples/python/README.md)

## Ressources supplémentaires

- [Créer des agents à l’aide du Model Context Protocol sur Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Étape suivante

Commencez par la première leçon : [Créer votre premier serveur MCP](01-first-server/README.md)

Après Inspector, suivez les étapes consacrées à la sécurité et aux tests dans
[votre parcours d’apprentissage](#your-learning-path) avant de passer au module 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->