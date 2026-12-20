# Stratégies de déploiement

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez CPython **3.13.17**, **mcp 2.3.0**, et l’Inspector facultatif **2.18.0**.
Cette étape empaquette l’ [application locale partagée](../solution/README.md), puis
définit un exercice distinct d’acceptation du déploiement à distance.
Prévoyez 45 à 90 minutes, sans compter la configuration et le provisionnement. Lisez d’abord
[les tests](../08-Testing/README.md) Le conteneur facultatif nécessite
Docker ; l’accès à une vraie base de données nécessite le laboratoire 04. Le déploiement à distance est un exercice de conception
qui exige une implémentation supplémentaire et des ressources Azure approuvées.

## Objectifs d’apprentissage

- Empaqueter le serveur à l’aide d’une compilation de conteneur en plusieurs étapes.
- Planifier le déploiement sur Azure Container Apps avec une mise en réseau sécurisée.
- Configurer la disponibilité et la récupération de PostgreSQL.
- Concevoir des pipelines de déploiement et des étapes de promotion.
- Effectuer la mise à l’échelle en fonction des limites de ressources mesurées.
- Surveiller les déploiements et s’exercer à revenir à une version précédente.

## Empaqueter l’application stdio

Lisez le fichier [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) et
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). La compilation utilise CPython 3.13.17,
installe les dépendances directes épinglées dans un environnement virtuel à l’étape de compilation,
et ne copie que le code source d’exécution dans l’image finale non privilégiée. Sont exclus : `.env`,
les fichiers de test, les caches et l’environnement virtuel local.

À partir de `solution`, sur une machine où vous avez choisi d’installer Docker :

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

La deuxième commande lance un processus stdio qui attend un client MCP. Elle ne
publie pas de port et ne crée pas de service HTTP. Faites-le lancer par un hôte compatible,
`docker run --rm --interactive` avec la transmission des variables d’environnement, ou envoyez-lui des requêtes
via un client de test. N’utilisez pas de pseudo-terminal, car il peut corrompre le cadrage stdio.

La route vers la base de données doit être accessible **depuis le conteneur**; Le conteneur
`localhost` n’est pas le point d’écoute PostgreSQL de l’hôte. Utilisez une connexion privée approuvée
et une configuration TLS appropriée. N’exposez pas une base de données partagée sur
toutes les interfaces juste pour permettre à l’exemple de se connecter.

sales/schéma/Les outils de vérification de l’état du schéma n’ont pas besoin d’identifiants du fournisseur. La recherche dans le conteneur
nécessite également un identifiant Entra approuvé, utilisable sans interaction, ou une
identité managée sur un hôte adapté. La connexion Azure CLI d’un développeur sur l’hôte
n’est pas automatiquement disponible dans l’image. N’intégrez jamais d’identifiants dans les couches.

Compilez, exécutez et analysez le conteneur dans votre environnement. Un fichier Dockerfile syntaxiquement valide
ne prouve pas que l’image de base, les wheels binaires ou le réseau du conteneur
fonctionneront sur toutes les plateformes.

## Concevoir un déploiement distant sur Container Apps

Azure Container Apps s’attend à une charge de travail avec un écouteur d’ingress ;/un processus stdio
n’est pas un serveur réseau. Ne déployez pas cette image derrière un ingress public en prétendant qu’il s’agit d’un point de terminaison MCP fonctionnel.
L’ingress **est la route par laquelle les requêtes réseau** entrent dans un service ; un
écouteur **accepte ces requêtes sur un port.** Pour l’exercice d’extension à distance, commencez par implémenter et tester la

limite d’autorisation HTTP
[Utilisez l’application HTTP Streamable sans état actuelle du SDK officiel, avec une identité limitée à chaque requête. Rendez publiques les métadonnées d’autorisation comme requis, protégez les routes des outils,](../02-Security/README.md#design-a-remote-http-authorization-boundary).
et validez Host
Origin à la couche appropriée. N’utilisez pas
l’affinité de connexion, un cookie de session ni un locataire global à l’instance pour véhiculer l’autorité./À l’aide d’outils Azure approuvés et d’un modèle d’infrastructure examiné :
Sélectionnez l’abonnement,

le groupe de ressources, la région, le réseau privé,

1. le registre et le budget prévus. Examinez les changements proposés avant de créer les ressources./Compilez
   et analysez une image pour l’extension HTTP authentifiée ; consignez son
1. empreinte/immuable, la résolution des dépendances, la révision du code source et les preuves relatives au protocole.
   Provisionnez PostgreSQL Flexible Server avec une connectivité privée et TLS,
1. activez une version approuvée de l’extension pgvector et séparez les identités de provisionnement,
   d’ingestion et d’exécution en lecture seule.
   Configurez l’identité managée pour accéder à Azure OpenAI et les références de secrets pour
1. tous les identifiants restants. Ne stockez pas les chaînes de connexion dans le contrôle de version.
   Configurez l’écouteur de Container Apps,
1. le port cible, la politique d’ingress explicite,/les délais d’attente des requêtes, les limites de ressources et les métadonnées du serveur d’autorisation.
   Déployez dans un environnement de préproduction restreint et exécutez des tests du protocole, des jetons, de
1. Origin,
   Host, de l’isolation des locataires, de l’annulation et des défaillances des dépendances./Ne faites la promotion qu’après la réussite de ces vérifications ; conservez l’image précédente
1. et sa configuration/pour pouvoir revenir en arrière. Supprimez les ressources d’exercice inutilisées selon la procédure approuvée.
   Il s’agit de tâches guidées par un opérateur, et non de commandes de provisionnement exécutées ou d’un modèle d’infrastructure prêt pour la production.

Les tests de laboratoire par défaut ne créent aucune ressource Azure ni aucun déploiement
facturable.
Définir des limites de mise à l’échelle et de disponibilité

## Calculez le nombre total de connexions potentielles comme suit :

nombre de réplicas multiplié par le maximum du pool, **en gardant une marge pour l’administration, les migrations et l’ingestion. Effectuez la mise à l’échelle en fonction**,
du travail simultané mesuré, de l’attente dans le pool, de la latence et du quota du fournisseur, et non du seul nombre de processeurs. Évitez les tempêtes de nouvelles tentatives après une limitation du fournisseur ou un basculement de la base de données.
Activez les options de haute disponibilité PostgreSQL requises par l’organisation
(HA),

la récupération à un instant précis, (la fenêtre de maintenance et la rétention des sauvegardes. Testez la restauration et le basculement sur le niveau de service réel ; la disponibilité HA ne garantit pas le bon fonctionnement de l’application. Les transactions applicatives en lecture seule nécessitent toujours des politiques sûres de nouvelle tentative et),
d’annulation.
Définir un pipeline de déploiement
Utilisez l’intégration continue pour installer
et tester l’application, analyser la configuration SQL,
compiler et analyser l’image,

## puis publier un artefact immuable. Effectuez le déploiement dans une étape protégée

avec une approbation explicite de l’environnement, une identité à portée limitée et des critères de retour arrière./Ne transmettez pas de secrets protégés à des tâches exécutant du code non fiable./Après le déploiement, surveillez le taux d’erreur des outils, la latence p95, l’attente dans le pool de bases de données,
la limitation du fournisseur et les refus d’isolation du magasin. Vérifiez à nouveau la révision du protocole
au niveau de l’ingress réel ; un test local du SDK ne prouve pas le comportement de la passerelle.
Exercice

Rédigez un compte rendu d’acceptation pour un déploiement de préproduction : révision du code source, empreinte
de l’image, paramètres du service, émetteur d’authentification,
audience,

## portées, rôle de base de données, limites de réplicas

et de connexions, tests négatifs exécutés, preuves de restauration et responsable du retour arrière. Ne qualifiez pas le déploiement de prêt pour la production tant que les vérifications requises n’ont pas été effectuées.
Vérifiez votre compréhension : l’image fournie utilise stdio et ne possède pas d’écouteur/HTTP. Un ingress public ne peut à lui seul la transformer en serveur MCP authentifié./Facultatif : exécuter le même appel sur deux réplicas réels
Exécuter le même appel sur deux réplicas réels
45 à 60 min
lance deux processus serveur distincts derrière un proxy à répartition circulaire, avec un magasin partagé. Vous recyclez un réplica au milieu de la séquence, réessayez sans risque grâce à une clé d’opération, suivez une trace W3C sur les deux réplicas et convertissez les nombres mesurés en données de coût. Le modèle Azure Container Apps est facultatif et soumis à un plafond budgétaire ; les vérifications évaluées s’exécutent localement.

Ce que vous avez appris
L’empaquetage, le service réseau, l’authentification et l’exploitation dans le cloud sont des tâches différentes.

## Précédent : intégration à VS Code

[Suivant : surveillance](two-replicas/README.md) (Précédent : intégration à VS Code)
Suivant : surveillance
Précédent : intégration à VS Code
Suivant : surveillance
Précédent : intégration à VS Code
Suivant : surveillance

## Précédent : intégration à VS Code

Suivant : surveillance
Précédent : intégration à VS Code [Précédent : intégration à VS Code](../09-VS-Code/README.md) |
[Suivant : surveillance](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->