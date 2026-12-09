# Stratégies de déploiement

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez CPython **3.13.17**, **mcp 2.3.0** et l’Inspector facultatif **2.17.0**.
Cette étape empaquette l’[application locale partagée](../solution/README.md), puis
définit un exercice distinct d’acceptation du déploiement à distance.
Prévoyez 45 à 90 minutes, hors configuration et approvisionnement. Lisez d’abord
les [tests](../08-Testing/README.md). La création de l’image facultative nécessite
Docker ; l’accès à une véritable base de données nécessite le laboratoire 04. Le déploiement à distance est un exercice de conception
nécessitant une implémentation supplémentaire et des ressources Azure approuvées.

## Objectifs d’apprentissage

- Empaqueter le serveur avec une compilation de conteneur en plusieurs étapes.
- Planifier un déploiement Azure Container Apps avec un réseau sécurisé.
- Configurer la disponibilité et la récupération de PostgreSQL.
- Concevoir des pipelines de déploiement et des portes de promotion.
- Effectuer la mise à l’échelle à partir de limites de ressources mesurées.
- Surveiller les déploiements et s’exercer à la restauration.

## Empaqueter l’application stdio

Lisez le [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) et le
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). La compilation utilise CPython 3.13.17,
installe les dépendances directes épinglées dans un environnement virtuel de compilation,
et ne copie que le code source d’exécution dans une image finale non privilégiée. Elle exclut `.env`,
les fichiers de test, les caches et l’environnement virtuel local.

Depuis `solution`, sur une machine où vous avez choisi d’installer Docker :

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

La deuxième commande est un processus stdio en attente d’un client MCP. Il ne
publie pas de port et ne crée pas de service HTTP. Demandez à un hôte compatible de lancer
`docker run --rm --interactive` en transmettant l’environnement, ou envoyez-lui des requêtes
via un client de test. N’utilisez pas de pseudo-TTY, qui peut corrompre le cadrage stdio.

La route vers la base de données doit être accessible **depuis le conteneur** ; le conteneur
`localhost` n’est pas le point d’écoute PostgreSQL de l’hôte. Utilisez une connexion privée
approuvée et une configuration TLS adéquate. N’exposez pas une base de données partagée sur
toutes les interfaces simplement pour permettre à l’exemple de se connecter.

Les outils sales/schema/health n’ont pas besoin d’identifiants de fournisseur. La recherche du conteneur
nécessite également des identifiants Entra non interactifs approuvés ou une
identité managée sur un hôte adapté. La connexion Azure CLI de l’hôte d’un développeur
n’est pas automatiquement disponible dans l’image. N’intégrez jamais d’identifiants dans les couches.

Compilez, exécutez et analysez le conteneur dans votre environnement. Un Dockerfile syntaxiquement valide
ne prouve pas que l’image de base, les roues binaires ou le réseau du conteneur
fonctionnent sur toutes les plateformes.

## Concevoir un déploiement distant avec Container Apps

Azure Container Apps attend une charge de travail avec entrée réseau/écouteur ; un processus stdio
n’est pas un serveur réseau. Ne déployez pas cette image derrière une entrée publique en
prétendant qu’il s’agit d’un point de terminaison MCP opérationnel. L’**entrée réseau** est la route par laquelle les requêtes réseau
arrivent à un service ; un **écouteur** accepte ces requêtes sur un port.

Pour l’exercice d’extension distante, commencez par implémenter et tester la
[frontière d’autorisation HTTP](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Utilisez l’application HTTP Streamable sans état actuelle du SDK officiel, avec une identité liée à la portée de chaque requête.
Laissez les métadonnées d’autorisation publiques comme requis, protégez les routes d’outils
et validez Host/Origin à la couche appropriée. N’utilisez pas d’affinité de connexion,
de cookie de session ou de locataire global à l’instance pour transmettre des autorisations.

À l’aide des outils Azure approuvés et d’un modèle d’infrastructure révisé :

1. Sélectionnez l’abonnement/groupe de ressources, la région, le réseau privé,
   le registre et le budget prévus. Examinez les modifications proposées avant de créer des ressources.
1. Créez/analysez une image pour l’extension HTTP authentifiée ; consignez son empreinte
   immuable, la résolution des dépendances, la révision source et les preuves de protocole.
1. Approvisionnez PostgreSQL Flexible Server avec une connectivité privée et TLS,
   activez une version approuvée de l’extension pgvector et séparez les identités d’approvisionnement,
   d’ingestion et d’exécution en lecture seule.
1. Configurez l’identité managée pour l’accès à Azure OpenAI et les références de secrets pour
   tous les identifiants restants. Ne stockez pas de chaînes de connexion dans le contrôle de code source.
1. Configurez l’écouteur/le port cible de Container Apps, la stratégie d’entrée explicite,
   les délais d’attente des requêtes, les limites de ressources et les métadonnées du serveur d’autorisation.
1. Déployez dans un environnement de préproduction restreint et exécutez des tests de protocole, de jeton,
   d’Origin/Host, d’isolation des locataires, d’annulation et de défaillance des dépendances.
1. Faites la promotion uniquement après la réussite de ces vérifications ; conservez l’image/la configuration précédente
   pour pouvoir restaurer. Supprimez les ressources inutilisées de l’exercice selon la procédure approuvée.

Il s’agit de tâches guidées par un opérateur, et non de commandes d’approvisionnement exécutées ni d’un
modèle d’infrastructure prêt pour la production. Aucun déploiement de ressource Azure ou
facturable n’est créé par les tests de laboratoire par défaut.

## Encadrer la mise à l’échelle et la disponibilité

Calculez le nombre total de connexions potentielles comme suit : **nombre de réplicas multiplié par le maximum du pool**,
en gardant une marge pour l’administration, les migrations et l’ingestion. Effectuez la mise à l’échelle en fonction
du travail concurrent mesuré, de l’attente dans le pool, de la latence et du quota du fournisseur, et non du seul nombre
de processeurs. Évitez les tempêtes de nouvelles tentatives après une limitation du fournisseur ou un basculement de la base de données.

Activez les paramètres de haute disponibilité (HA) PostgreSQL exigés par l’organisation,
la récupération à un instant précis,
la fenêtre de maintenance et la rétention des sauvegardes. Testez la restauration et le basculement sur
le niveau de service réel ; la disponibilité HA ne garantit pas le bon fonctionnement de l’application.
Les transactions applicatives en lecture seule nécessitent toujours des stratégies sûres de nouvelle tentative et
d’annulation.

## Définir un pipeline de déploiement

Utilisez l’intégration continue pour installer et tester l’application, analyser le SQL/la configuration, compiler et analyser l’
image et publier un artefact immuable. Réservez le déploiement à une étape protégée
avec approbation explicite de l’environnement, identité à portée limitée et critères de restauration.
Ne transmettez pas de secrets protégés aux tâches exécutant du code non fiable.

Après le déploiement, surveillez le taux d’erreur des outils, la latence p95, l’attente dans le pool de la base de données,
la limitation du fournisseur et les refus d’isolation du magasin. Vérifiez de nouveau la révision du protocole
au niveau de l’entrée réelle ; un test local du SDK ne prouve pas le comportement de la passerelle.

## Exercice

Rédigez un compte rendu d’acceptation pour un déploiement de préproduction : révision source, empreinte
de l’image, paramètres du service, émetteur/audience/portées d’authentification, rôle de base de données, limites de réplicas
et de connexions, tests négatifs exécutés, preuves de restauration et responsable du retour arrière.
Ne décrivez pas le déploiement comme prêt pour la production tant que les vérifications
requises n’ont pas été effectuées.

Vérifiez votre compréhension : l’image fournie utilise stdio et n’a pas d’écouteur
HTTP. Une entrée publique à elle seule ne peut pas la transformer en serveur MCP authentifié.

## Facultatif : exécuter le même appel sur deux réplicas réels

[Exécuter le même appel sur deux réplicas réels](two-replicas/README.md) (45-60 min)
démarre deux processus serveur distincts derrière un proxy à tourniquet avec un
magasin partagé. Vous recyclez un réplica au milieu de la séquence, réessayez en toute sécurité avec une
clé d’opération, suivez une trace W3C sur les deux réplicas et transformez les nombres
mesurés en données de coûts. Le modèle Azure Container Apps est facultatif et
plafonné par un budget ; les vérifications évaluées s’exécutent localement.

## Ce que vous avez appris

L’empaquetage, le service réseau, l’authentification et les opérations cloud sont des tâches
différentes. [Précédent : intégration à VS Code](../09-VS-Code/README.md) |
[Suivant : surveillance](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->