# MCP en action : études de cas en conditions réelles

[![MCP en action : études de cas en conditions réelles](../../../translated_images/fr/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Cliquez sur l’image ci-dessus pour regarder la vidéo de cette leçon)_

Le Model Context Protocol (MCP) transforme la façon dont les applications d’IA interagissent avec les données, les outils et les services. Cette section présente des études de cas en conditions réelles qui illustrent les applications pratiques de MCP dans différents scénarios d’entreprise.

## Présentation

Cette section présente des exemples concrets d’implémentations de MCP et montre comment les organisations tirent parti de ce protocole pour résoudre des problèmes métier complexes. L’étude de ces cas vous permettra de mieux comprendre la polyvalence, l’évolutivité et les avantages pratiques de MCP dans des situations réelles.

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Les serveurs externes peuvent prendre en charge une révision différente ; vérifiez leur compatibilité
avant de vous connecter. L’exemple de documentation locale prend en charge la révision cible.

## Votre parcours parmi les cas

Après le [module 8](../08-BestPractices/README.md), commencez par le
[cas sur la récupération de documentation](./docs-mcp/README.md) : son exercice hors ligne nécessite Python,
mais aucun compte cloud. Choisissez ensuite un cas qui vous intéresse. Les autres cas
sont principalement des études de conception ; leurs flux de travail en direct facultatifs nécessitent
des services externes et peuvent entraîner des frais.

| Cas | Ce que vous allez pratiquer | Niveau et durée |
|---|---|---|
| [Récupération de documentation](./docs-mcp/README.md) | Exécuter un client local et comparer les résultats hors ligne à la documentation en direct. | Intermédiaire, 45–90 minutes |
| [Agents de voyage](./travelagentsample.md) | Suivre une requête dans une application et des outils MCP. | Intermédiaire, 20–40 minutes |
| [Azure DevOps et YouTube](./UpdateADOItemsFromYT.md) | Concevoir une mise à jour approuvée après vérification de la révision. | Intermédiaire, 20–40 minutes |
| [Gestion des API](./apimsample.md) | Exposer une opération REST sous forme d’outil et examiner les contrôles d’accès. | Intermédiaire, 20–40 minutes |
| [Publication sur les réseaux sociaux](./publora-social-publishing.md) | Concevoir des garde-fous pour un outil qui modifie des données externes. | Intermédiaire, 20–40 minutes |
| [Répertoire GitHub MCP](#7-github-mcp-registry--accelerating-agentic-integration) | Évaluer une intégration avant de lui faire confiance. | Intermédiaire, 20–40 minutes |

Les estimations n’incluent pas l’installation, les téléchargements, la création de comptes ni le
provisionnement cloud. L’index sert à la navigation ; ce n’est pas une leçon supplémentaire chronométrée.
Avant de commencer, terminez les exercices de base sur les serveurs et les clients dans le
[module 3](../03-GettingStarted/README.md) et consultez la section sur la
[sécurité](../02-Security/README.md). Un *hôte* MCP est l’application qui
utilise un client MCP pour communiquer avec un serveur ; un *outil* est une opération que le
serveur expose. Consultez les [concepts fondamentaux](../01-CoreConcepts/README.md) pour vous rafraîchir la mémoire.

## Principaux objectifs d’apprentissage

En explorant ces études de cas, vous allez :

- Comprendre comment MCP peut être appliqué à la résolution de problèmes métier spécifiques
- Découvrir différents modèles d’intégration et approches architecturales
- Identifier les bonnes pratiques pour l’implémentation de MCP dans des environnements d’entreprise
- Comprendre les défis rencontrés dans des implémentations en conditions réelles et les solutions apportées
- Repérer des occasions d’appliquer des modèles similaires à vos propres projets

## Études de cas à la une

### 1. [Agents de voyage Azure AI – Implémentation de référence](./travelagentsample.md)

Suivez une demande de voyage à travers un orchestrateur d’application et des outils MCP
hébergés indépendamment. L’orchestrateur coordonne les agents ; MCP fournit la
frontière client-serveur des outils.

### 2. [Mise à jour d’éléments Azure DevOps à partir de données YouTube](./UpdateADOItemsFromYT.md)

Planifiez une mise à jour approuvée d’un élément de travail Azure DevOps à l’aide du nombre de vues
d’une vidéo YouTube. Vérifiez la source, le nombre de vues, l’horodatage et la révision de l’élément avant toute écriture.

### 3. [Récupération de documentation en temps réel avec MCP](./docs-mcp/README.md)

Exécutez un client Python avec un serveur de documentation local et sélectionné. En option,
comparez le résultat à une recherche en direct dans Microsoft Learn en utilisant explicitement
la compatibilité avec les versions antérieures.

### 4. [Générateur interactif de plans d’étude avec MCP](./docs-mcp/README.md)

Dans le même cas de documentation, saisissez un sujet et une durée pour créer des sections
hebdomadaires à partir des résultats de recherche. Le résultat n’est pas une réponse générée par un LLM ni un
programme de certification vérifié.

### 5. [Documentation dans l’éditeur avec un serveur MCP dans VS Code](./docs-mcp/README.md)

Le même cas de documentation propose un parcours facultatif dans VS Code. Configurez
le serveur distant, lancez une recherche en lecture seule et vérifiez ses sources.

### 6. [Création d’un serveur MCP APIM](./apimsample.md)

Choisissez une opération d’API à exposer sous forme d’outil et examinez les contrôles d’accès.
Un parcours facultatif utilise Azure API Management (APIM), ce qui peut entraîner des frais.

### 7. [Registre GitHub MCP — Accélérer l’intégration agentique](https://github.com/mcp)

Le répertoire GitHub MCP vous aide à trouver des intégrations de serveurs.

#### Présentation
Les serveurs connectent les applications à des outils et données externes. Un répertoire peut vous aider
à trouver des candidats ; il ne garantit ni leur sécurité ni leur compatibilité.

#### Énoncé du problème
Les serveurs varient selon leur éditeur, leurs autorisations, leur qualité et la version du protocole qu’ils prennent en charge.
Toute intégration inconnue doit être examinée avant de vous y connecter.

#### Architecture de la solution
Examinez la fiche, le code source de l’éditeur et les instructions de configuration. Vérifiez
les autorisations demandées et la compatibilité avec votre client avant de vous connecter.

#### Avantages potentiels
Les fiches peuvent faciliter la recherche des détails de configuration. Ce sont des points de départ
pour une évaluation, et non des recommandations.

#### Valeur stratégique
Consignez la version et les autorisations que vous avez examinées afin qu’une autre personne puisse
reproduire l’évaluation.

#### À essayer : évaluer une fiche

Ouvrez le [répertoire GitHub MCP](https://github.com/mcp), choisissez une fiche,
et consignez son éditeur, son dépôt source, les autorisations demandées et la
version du protocole documentée. Ne l’installez pas pour cet exercice. Si l’un de ces
détails est manquant, indiquez qu’il est inconnu et consultez la documentation de l’éditeur
avant de vous connecter. Une fiche de répertoire facilite la découverte ; elle ne prouve pas
qu’un serveur est sûr ni qu’il prend en charge une révision particulière du protocole.

### 8. [Publier sur les réseaux sociaux depuis un agent](./publora-social-publishing.md)

Cette étude de cas explore un **serveur MCP distant doté de capacités d’écriture** — dont les outils
peuvent effectuer des actions externes — en prenant la publication sur les réseaux sociaux comme exemple. Elle
examine un brouillon, une approbation humaine et une programmation sans nécessiter de publication réelle.

Tenez compte de l’autorisation, de l’approbation humaine, des nouvelles tentatives sans risque et des tests isolés.
Les annotations des outils sont des indications, pas des mécanismes d’application des autorisations.

## Conclusion

Ces cas illustrent différents usages de MCP : lire de la documentation, connecter
des API existantes et coordonner des tâches susceptibles de modifier des données externes. Utilisez ces
modèles comme points de départ, et non comme des certifications d’aptitude à la production.
Vérifiez la révision du protocole, le SDK, le comportement du fournisseur et les autorisations
dans l’environnement où vous comptez exécuter chaque intégration.

## Ressources supplémentaires

- [Dépôt GitHub des agents de voyage Azure AI](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Outil MCP Azure DevOps](https://github.com/microsoft/azure-devops-mcp)
- [Outil MCP Playwright](https://github.com/microsoft/playwright-mcp)
- [Serveur MCP Microsoft Docs](https://github.com/MicrosoftDocs/mcp)
- [Registre GitHub MCP — Accélérer l’intégration agentique](https://github.com/mcp)
- [Exemples de la communauté MCP](https://github.com/microsoft/mcp)

## Vérifiez votre compréhension

Choisissez un cas et expliquez quelle application coordonne le travail, quelle
opération est un outil MCP et de quelle autorisation l’outil a besoin. Par exemple, dans
le cas de la documentation, le client Python appelle un outil de recherche en lecture seule ; le
serveur ne coordonne pas un plan d’étude.

## Étape suivante

- Précédent : [Module 8 : Bonnes pratiques](../08-BestPractices/README.md)
- Commencer : [Récupération de documentation](./docs-mcp/README.md)
- Après les cas : [Module 5 : Sujets avancés](../05-AdvancedTopics/README.md)
- Atelier facultatif ultérieur : [Module 10 : Flux de travail d’IA](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->