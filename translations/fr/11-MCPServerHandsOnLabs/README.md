# Ateliers sur les bases de données et la récupération MCP

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ce parcours facultatif et avancé suit le module 10 et applique les concepts MCP précédents
à un scénario de vente au détail. Créez un serveur d’analytique du commerce de détail en lecture seule avec PostgreSQL,
sécurité au niveau des lignes (RLS), et la récupération de produits à l’aide d’Azure OpenAI dans Microsoft
Foundry. Utilisez **CPython 3.13.17**, **mcp 2.3.0**, et, facultativement,
**MCP Inspector 2.18.0**.
Les [dépendances verrouillées](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) et la
[solution exécutable](./solution/README.md) font partie de ce programme.
La génération augmentée par récupération (RAG) utilise les données récupérées pour ancrer la réponse d’un modèle.
Une requête à plusieurs allers-retours (MRTR) permet à un serveur de demander au client des
données manquantes avant de terminer une opération.

## Choisissez votre prochain atelier

Ces 13 ateliers utilisent une seule application partagée ; il ne s’agit pas de serveurs distincts. Prévoyez
45 à 90 minutes par atelier, sans compter la configuration, les téléchargements et le provisionnement du cloud.
Les premiers ateliers expliquent la conception ; les suivants s’appuient sur la configuration et le travail sur la base de données.
Les exercices sur le cloud et les hôtes sont facultatifs et nécessitent des services supplémentaires.
Cet exemple pédagogique ne constitue pas une certification de production.

| Leçon | Sujet principal | Source ou exercice |
| --- | --- | --- |
| [00 Introduction](./00-Introduction/README.md) | Avantages de MCP, besoins du commerce de détail, architecture, modèles d’entreprise, technologies | Cas d’affaires et limites de confiance |
| [01 Architecture](./01-Architecture/README.md) | Couches, multilocation, regroupement, durée de vie des ressources, erreurs et compromis | `server.py`, `retail.py`, `schema.sql` |
| [02 Sécurité](./02-Security/README.md) | RLS, identité Azure, autorisation, audit, tests et réponse aux menaces | Vérifications du principal, contexte local à la transaction, conception actuelle de l’autorisation HTTP |
| [03 Configuration](./03-Setup/README.md) | Outils, provisionnement Azure, conteneurs, connectivité, dépannage, flux de travail | D’abord une configuration hors ligne ; services facultatifs contrôlés par l’opérateur |
| [04 Base de données](./04-Database/README.md) | Schéma de vente au détail, pgvector, RLS, données synthétiques, performances, sauvegarde et récupération | `schema.sql`, `seed.sql`, vérification sur une vraie base de données |
| [05 Serveur](./05-MCP-Server/README.md) | Serveur SDK, regroupement, introspection, exécution des requêtes, contexte, état de santé, tests locaux | `MCPServer` officiel, découverte, composition stdio |
| [06 Outils](./06-Tools/README.md) | Validation, requêtes sûres, introspection, analytique, erreurs, optimisation | Cinq outils acheminés et sélection du magasin MRTR |
| [07 Recherche](./07-Semantic-Search/README.md) | Intégrations, pgvector, recherche sémantique/hybride, optimisation, recommandations | Adaptateur de fournisseur, ingestion, classement et outils de recommandation |
| [08 Tests](./08-Testing/README.md) | Tests unitaires/d’intégration, débogage, charge réaliste, surveillance, CI | Tests hors ligne du SDK/du protocole et test RLS réel facultatif |
| [09 VS Code](./09-VS-Code/README.md) | Paramètres de l’hôte, discussion, débogage, invites, espace de travail et plusieurs serveurs | Configuration stdio actuelle et arguments de requête explicites |
| [10 Déploiement](./10-Deployment/README.md) | Conteneur à plusieurs étapes, Container Apps, réseau, haute disponibilité PostgreSQL, CI/CD, mise à l’échelle, surveillance | Conteneur stdio et exercice de déploiement distant à accès contrôlé ; [atelier facultatif à deux réplicas](./10-Deployment/two-replicas/README.md) |
| [11 Surveillance](./11-Monitoring/README.md) | Application Insights, journaux, métriques, alertes, tableaux de bord, guides d’exploitation | Télémétrie locale et exercices facultatifs d’observabilité cloud |
| [12 Bonnes pratiques](./12-Best-Practices/README.md) | Performances, renforcement de la sécurité, mise à l’échelle, opérations, coûts, communauté | Projet de synthèse mesurable et critères d’acceptation de production |

## Commencez ici

**Parcours précédent :** [module 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Si vous avez déjà une expérience équivalente de l’exécution d’un serveur et d’un client MCP,
poursuivez avec cette étape facultative. Une connaissance de Python, d’un terminal, des bases
de SQL et des variables d’environnement est utile.
Lisez [l’introduction](./00-Introduction/README.md), puis suivez les ateliers
dans l’ordre. Commencez par les [tests hors ligne](./solution/README.md#run-without-external-services)
avant de provisionner quoi que ce soit. Python et le téléchargement des dépendances sont requis ;
Azure, PostgreSQL, Docker et VS Code ne sont pas requis pour les tests hors ligne.

L’application expose des opérations de lecture nommées et paramétrées plutôt que du SQL sans restriction
écrit par le modèle. La leçon sur les requêtes sûres couvre également l’introspection et
l’analytique sans laisser entendre qu’un filtre sur les mots-clés SQL constitue une limite de sécurité.
La sélection du magasin est explicite à chaque appel ; si elle est absente, une requête à
plusieurs échanges (MRTR) est utilisée, et non l’état de la connexion.

## Choisissez les vérifications appropriées

Les tests hors ligne exercent le **véritable SDK officiel**, la découverte, le protocole JSON-RPC via stdio,
l’élément `resultType` requis, le rejet de versions, les cinq outils, MRTR, la validation des arguments,
la journalisation des opérations sur stderr et les points d’injection des bases de données et des fournisseurs.
Ils ne prouvent **pas** le fonctionnement de la RLS PostgreSQL, la qualité du classement pgvector, l’identité Azure,
la disponibilité du déploiement Foundry, l’interopérabilité avec VS Code, la création de conteneurs
ni le fonctionnement de l’infrastructure Azure.

Le test de base de données réel s’exécute uniquement si `TEST_DATABASE_URL` désigne une base de données de laboratoire
déjà provisionnée, contenant des données et jetable. Sans ce paramètre, pytest
ignore le test réel ; utilisez une vraie base de données pour vérifier la RLS. La commande de test par défaut
ne déploie pas de ressources cloud, ne démarre pas Docker et n’entraîne aucuns frais liés au cloud.

## Références officielles

- [Journal des révisions](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [SDK Python 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Bonnes pratiques de sécurité](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Communauté MCP](https://modelcontextprotocol.io/community/communication)

Après le projet de synthèse, poursuivez avec le [module 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->