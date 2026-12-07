# Étude de cas : Azure AI Travel Agents

## Vue d’ensemble

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
est une application de référence multi-agents. Son orchestrateur interprète une
demande de voyage et appelle des outils spécialisés par l’intermédiaire de clients MCP. MCP standardise ces
interactions avec les outils ; il n’orches tre pas lui-même les agents et ne stocke pas les conversations.

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** intermédiaire. **Durée :** 20 à 40 minutes, hors configuration, téléchargements
et approvisionnement cloud. Faites d’abord le [cas de la documentation](./docs-mcp/README.md).
Cette exploration nécessite un navigateur et la source liée ; l’exécution
de l’application est facultative.

Un *orchestrateur* est du code applicatif qui coordonne des étapes. Un client MCP
connecte cette application à un serveur, qui expose des opérations appelées outils.

Cette description suit le
[README en amont à la révision c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
examiné le 3 décembre 2026. La compatibilité de l’application externe avec
MCP 2026-07-28 n’a pas été vérifiée ici. Une description d’architecture ne prouve ni la
prise en charge du protocole ni l’aptitude à la production.

## Objectifs d’apprentissage

- Distinguer l’orchestration applicative de l’accès aux outils MCP.
- Suivre une demande utilisateur à travers des services spécialisés, puis jusqu’à l’interface utilisateur.
- Comparer les frameworks d’orchestration tout en gardant cohérente la frontière des outils.
- Déterminer où se situent le déploiement, l’identité, l’inférence de modèle et l’observabilité.

## Architecture

![Interface utilisateur de l’application de voyage, orchestrateurs et serveurs d’outils MCP hébergés indépendamment](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

L’application en amont documente trois options d’orchestration autonomes :
**LangChain.js**, **LlamaIndex.TS** et **Microsoft Agent Framework**. Chaque
orchestrateur coordonne les agents et les clients MCP. Les serveurs MCP sont implémentés
indépendamment en Python, Node.js, Java et .NET.

Les responsabilités documentées des agents sont les suivantes :

| Composant | Responsabilité |
|---|---|
| Compréhension de la requête client | Extraire les préférences de voyage de la demande de l’utilisateur. |
| Recommandation de destination | Suggérer des destinations en fonction de ces préférences. |
| Planification d’itinéraire | Élaborer un itinéraire et un plan de voyage. |
| Echo Ping | Fournir un petit exemple de serveur MCP pour les tests de connectivité. |

Les conteneurs permettent le déploiement sur Azure Container Apps. Le README en amont
décrit également l’instrumentation OpenTelemetry et le tableau de bord Aspire. L’
orchestrateur, le fournisseur de modèles et les serveurs MCP sont des éléments distincts : modifier un
point de terminaison de modèle ne nécessite pas de modifier le schéma d’entrée d’un outil.

Ne supposez pas que chaque déploiement inclut Azure AI Search, qu’un serveur MCP
gère la conversation ou que les contrôles d’identité sont activés simplement
parce que l’application s’exécute dans Azure. Examinez la variante en amont choisie
et la configuration du déploiement pour vérifier ces propriétés.

## Suivre une demande de voyage

Prenons la demande : « Planifiez un séjour de trois jours à Paris avec des musées et les transports en
commun. »

1. L’interface utilisateur envoie la demande à l’orchestrateur applicatif sélectionné.
2. Le composant de compréhension de requête extrait la destination, la durée et les
   préférences. L’hôte conserve l’état de conversation dont il a besoin.
3. L’orchestrateur utilise des clients MCP pour appeler les outils de destination et
   d’itinéraire appropriés. Chaque serveur valide indépendamment les arguments de ses outils.
4. L’orchestrateur combine les résultats des outils avec la sortie du modèle et renvoie un plan
   à l’interface utilisateur.
5. L’observabilité enregistre les appels individuels afin de pouvoir distinguer les échecs
   d’une recommandation incomplète ou non prise en charge.

Il s’agit d’un parcours conceptuel des composants documentés, et non d’une exécution
enregistrée. Les recommandations de voyage ne sont pas des réservations confirmées. Toute extension
qui effectue une réservation ou un paiement nécessite une approbation explicite et une autorisation côté serveur ;
les annotations d’outils sont des indications, pas des mécanismes d’application des permissions.

## Exploration pratique

Suivez les
[instructions de configuration et d’architecture](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
en amont pour la révision choisie plutôt que de copier un ancien script de déploiement.

1. Dans le README lié, repérez le diagramme d’architecture et choisissez un
   orchestrateur. Identifiez l’interface utilisateur, l’orchestrateur et les serveurs d’outils sur le diagramme.
2. Notez le parcours de la demande concernant Paris, de l’utilisateur au service d’itinéraire
   puis en retour. Comparez-le au [parcours conceptuel ci-dessus](#follow-a-travel-request).
3. Facultatif : examinez l’implémentation choisie pour suivre le schéma d’un outil et son
   implémentation. Notez ses entrées, ses sorties, ses sources de données et ses échecs.
4. Si vous l’exécutez dans votre propre environnement, vérifiez la révision réelle du protocole.
   Pour MCP 2026-07-28, envoyez une requête avec la version `2026-07-28` dans
   `_meta` (par exemple `server/discover`, puis vérifiez `supportedVersions`),
   puis répertoriez et appelez un outil en lecture seule. Une négociation `initialize` fonctionnelle prouve
   uniquement l’interopérabilité avec l’ancien protocole, pas la prise en charge du protocole actuel.
5. Comparez la même frontière d’outil dans une autre variante d’orchestration. Séparez
   l’état propre au framework des messages du protocole et de la logique métier.

L’aperçu local en amont utilise Docker Model Runner et un grand modèle ; il ne fait
pas partie de la suite de tests Python hors ligne de ce module. Un déploiement Azure peut créer
des ressources facturables. Vérifiez les prérequis, les estimations de coûts, les paramètres d’identité
et les instructions de nettoyage avant de l’exécuter.

Si le chemin d’une source a changé, utilisez le README épinglé ci-dessus plutôt que de supposer
que la branche la plus récente est identique. Si un modèle local ou un conteneur ne démarre pas,
vérifiez les prérequis et les journaux en amont ; l’exercice sur le diagramme ne
nécessite pas de déploiement.

## Vérifiez votre compréhension

Quel composant coordonne les agents ? C’est l’orchestrateur ; MCP transporte les
requêtes d’outils client-serveur. Une recommandation n’est pas une réservation confirmée.
Pour un outil de réservation, exigez une approbation explicite et appliquez l’autorisation sur le
serveur, et pas uniquement dans l’invite.

## Principes transférables

Gardez l’orchestration dans l’application, exposez des interfaces d’outils restreintes et
validez les données à la frontière du serveur. Utilisez une identité et une autorisation par requête
pour les outils HTTP protégés plutôt que de vous fier à une connexion précédente ou à un
identifiant de session. Privilégiez le
[flux d’autorisation MCP actuel](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
pour les serveurs distants protégés ; récupérez les identifiants stdio depuis l’environnement.

Il s’agit de recommandations de conception pour votre implémentation, et non d’affirmations selon lesquelles
chaque variante en amont les met déjà en œuvre.

## Références

- [Source Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Gestion des versions MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Client de documentation MCP moderne local](./docs-mcp/solution/python/README.md)

## Et ensuite

- Précédent : [Récupération de documentation](./docs-mcp/README.md)
- Cas suivant facultatif : [Mise à jour d’éléments Azure DevOps à partir de YouTube](./UpdateADOItemsFromYT.md)
- Retour à : [Vue d’ensemble des études de cas](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->