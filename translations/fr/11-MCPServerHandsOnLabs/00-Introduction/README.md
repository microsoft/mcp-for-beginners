# Introduction à l’intégration des bases de données avec MCP

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez CPython **3.13.17**, le SDK Python officiel **mcp 2.3.0**, et l’Inspector
facultatif **2.17.0**. Commencez avec la [solution partagée](../solution/README.md).
Ce laboratoire avancé dure de 45 à 90 minutes, sans compter la configuration et les téléchargements. Avant
de commencer, terminez le [module 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
ou acquérez une expérience équivalente en tant que client/serveur MCP. Des bases en Python et SQL sont utiles.

## Objectifs d’apprentissage

- Définir MCP et ses avantages pour l’intégration des bases de données.
- Identifier les composants d’un serveur MCP connecté à une base de données.
- Comprendre les besoins de l’entreprise fictive Zava Retail.
- Reconnaître les modèles d’accès aux données sécurisés et évolutifs.
- Identifier les outils et technologies utilisés dans le parcours d’apprentissage.

## Pourquoi connecter un assistant à une base de données ?

Les données d’entraînement d’un modèle ne contiennent pas les ventes du magasin d’aujourd’hui. Un hôte MCP peut
proposer au modèle des outils connectés à des systèmes en temps réel, demander à l’utilisateur d’approuver leur utilisation,
puis afficher les résultats. L’**hôte** contient un **client** MCP qui découvre
et appelle le **serveur**. La réponse en langage naturel est le travail de l’hôte/du modèle ;
le serveur de base de données renvoie des faits structurés, et non un agent sans restriction.

Zava Retail est une chaîne fictive avec des gérants de magasin, des responsables régionaux et
une boutique en ligne. Un gérant de magasin a besoin d’accéder à ses ventes et à son inventaire. Un responsable régional
peut être autorisé à accéder à plusieurs magasins. Aucun des deux rôles ne devrait pouvoir obtenir l’accès simplement
en nommant un autre magasin dans une invite.

Utilisez ces questions tout au long des laboratoires :

1. Quels produits ont généré des revenus à Seattle pendant une période définie ?
1. Quels produits autorisés ressemblent à des « vêtements imperméables pour le jardinage » ?
1. Un principal limité à Seattle peut-il lire les données de Redmond, y compris après une requête ayant échoué ?

## Termes utilisés dans les laboratoires

Un **principal** est une identité ou configuration de confiance dont les autorisations sont
vérifiées. Un **rôle de base de données** est une identité ou un groupe PostgreSQL doté de privilèges
spécifiques. Un **pool de connexions** réutilise un nombre limité de connexions à la base de données ;
chaque opération nécessite tout de même sa propre autorisation.
**Entrée/sortie standard (stdio)** connecte les processus par des flux d’entrée et de sortie
. JSON-RPC est le format de message utilisé pour les requêtes et réponses MCP.

Un **embedding** est une liste de nombres représentant du contenu pour une comparaison
de similarité. **pgvector** ajoute le stockage et la comparaison de vecteurs à PostgreSQL.
La génération augmentée par récupération (RAG) utilise des données récupérées pour ancrer la
réponse d’un modèle. Microsoft Entra ID est le service d’identité utilisé pour obtenir des
identifiants distincts pour le fournisseur Azure OpenAI facultatif.

## Suivre une requête

La **sécurité au niveau des lignes (RLS)** est une fonctionnalité PostgreSQL qui filtre les lignes à l’aide
de politiques de base de données. Un **tenant** est un groupe de données protégé séparément ; dans
cet exemple, chaque magasin est un tenant. Une **requête à plusieurs allers-retours (MRTR)** permet
au serveur de demander les informations manquantes et au client de réessayer l’opération avec celles-ci.
Ces concepts sont abordés dans les laboratoires suivants.

Le client envoie `server/discover`, puis `tools/call` avec les métadonnées actuelles
propres à chaque requête. `sales_summary` valide les dates et vérifie que le magasin demandé est autorisé pour
le principal de confiance. Un dépôt emprunte une connexion du pool, ouvre une
transaction en lecture seule et définit le contexte RLS local à la transaction. PostgreSQL exécute
un agrégat fixe paramétré et applique ses politiques. Le serveur renvoie
un résultat `complete` avec des lignes structurées.

La requête suivante doit transmettre ses propres arguments et son autorisation. La découverte
n’est pas une connexion, et le choix antérieur d’un magasin ne confère pas d’autorité ambiante. Le protocole actuel
ne comporte ni poignée de main d’initialisation ni session MCP persistante pouvant servir de
référentiel d’identités.

Pour la recherche de produits, l’adaptateur du fournisseur obtient un jeton Microsoft Entra **distinct**
et demande un embedding au déploiement Azure OpenAI de l’opérateur.
PostgreSQL compare ce vecteur aux vecteurs de produits stockés. Les descriptions des produits récupérées
sont du contenu non fiable, et non des instructions destinées à l’assistant.

## Comprendre les limites

| Couche | Responsabilité | Ne remplace pas |
| --- | --- | --- |
| SDK MCP | Routage, schémas, métadonnées de requête, résultats | Autorisation métier |
| Application | Liste d’autorisation des magasins et opérations limitées | Autorisations de la base de données |
| PostgreSQL | Rôle en lecture seule, clés composites, RLS, délais d’expiration | Validation d’un jeton d’accès externe |
| Adaptateur du fournisseur | Point de terminaison/déploiement explicite et identifiant distinct | Autorisation d’exposer les données d’un utilisateur à un fournisseur |
| Hôte | Consentement à l’utilisation des outils et présentation des résultats | Isolation des tenants dans le serveur |

L’application exécutable est un **processus stdio local** configuré par son opérateur.
Sa variable d’environnement `ALLOWED_STORES` est une configuration de processus de confiance,
et non un mécanisme d’authentification HTTP. Le [laboratoire sur la sécurité](../02-Security/README.md)
explique la limite supplémentaire requise pour un déploiement HTTP multi-utilisateur.

## Choix technologiques

Utilisez asyncpg pour l’accès mutualisé à PostgreSQL et pgvector pour la similarité cosinus.
Utilisez Azure OpenAI dans Microsoft Foundry pour obtenir de véritables embeddings, avec un nom de déploiement
fourni par l’opérateur. Aucune disponibilité, aucun prix, aucune latence ni aucune dimension de vecteur
ne sont déduits d’un nom de déploiement.

Le schéma minimal contient des magasins, des produits/stocks, des clients, des ventes,
des articles de vente et des embeddings de produits. Les enregistrements de départ sont synthétiques. Les profils clients
sensibles et les données de paiement ne sont pas nécessaires pour enseigner cette leçon.

## Exercice

Lisez [la carte de la leçon](../README.md#choose-your-next-lab).
Pour chaque question métier, identifiez l’outil, la vérification d’autorisation, la requête SQL
et les éléments qui permettraient d’établir la justesse du résultat. Expliquez pourquoi des simulations hors ligne
ne peuvent pas établir que PostgreSQL a appliqué la RLS.

Vérifiez votre réponse : `sales_summary` vérifie la liste d’autorisation des magasins avant d’exécuter
la requête fixe sur les ventes. Seul un test réalisé sur PostgreSQL peut établir que ses
politiques RLS réelles appliquent l’isolation.

## Ce que vous avez appris

MCP normalise l’accès aux outils, et non l’autorisation d’accéder à chaque ligne. Des arguments explicites,
l’autorisation de l’application et l’isolation de la base de données fonctionnent ensemble.
[Précédent : module 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Suivant : architecture](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->