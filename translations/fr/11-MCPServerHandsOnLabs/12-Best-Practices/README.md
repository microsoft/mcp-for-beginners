# Bonnes pratiques et optimisation

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez CPython **3.13.17**, **mcp 2.3.0**, et l’Inspector facultatif **2.18.0**.
Terminez la [solution partagée](../solution/README.md) avant le projet de synthèse.
Prévoyez 45 à 90 minutes, sans compter la configuration et le provisionnement. Consultez les précédents
ateliers au préalable. Les tâches en direct de récupération, de base de données, d’empaquetage et de cloud nécessitent
leurs dépendances facultatives respectives.

## Objectifs d’apprentissage

- Appliquer des optimisations de performance fondées sur des mesures.
- Renforcer les frontières de l’application, de l’identité, du réseau et de la base de données.
- Concevoir des modèles de déploiement évolutifs.
- Établir des procédures de surveillance, de maintenance et de reprise.
- Maîtriser les coûts sans dissimuler les défaillances.
- Apporter des améliorations reproductibles à la communauté MCP.

## Optimiser en s’appuyant sur des preuves

Préservez les limites des requêtes nommées et des locataires lors de l’optimisation. Commencez par
les plans de requête, l’attente dans le pool et la latence du fournisseur sur un jeu de données connu. Préservez des
résultats exacts et l’isolation des locataires lors de la comparaison d’un index, d’un cache ou d’une modification du classement.

Ne désactivez pas globalement les scans séquentiels, ne définissez pas de paramètres serveur privilégiés lors des
acquisitions ordinaires du pool, et n'augmentez pas les limites du pool en vous basant uniquement sur le nombre de CPU. Tenez
compte de chaque réplica, processus d'ingestion, tâche de maintenance et quota en aval.
Les délais d'attente et les annulations doivent effectuer un rollback et libérer les connexions.

La mise en cache ajoute une nouvelle limite de données. Indexez les résultats par locataire, identité/version de politique
pertinente pour l’autorisation, arguments de requête et version du modèle/corpus, selon le cas.
Limitez la taille et la durée de vie du cache. Les révocations et les mises à jour des données nécessitent une invalidation.
L’application pédagogique évite délibérément tout cache de résultats/d’incorporations global au processus,
afin qu’aucun cache caché ne puisse faire fuiter les résultats d’un magasin vers un autre.

## Préserver l’intégrité du modèle de sécurité

Consultez le [laboratoire de sécurité](../02-Security/README.md) avant d’exposer un point de terminaison
réseau. Une liste de vérification de production comprend des indicateurs actuels de métadonnées OAuth/PKCE/ressource,
la validation exacte de la réponse de l’émetteur, les vérifications d’audience, l’absence de transmission directe des jetons,
la protection Host/Origin/DNS, le principe du moindre privilège, les requêtes SQL paramétrées,
des clés sécurisées par locataire et de véritables tests négatifs RLS.

Aucun argument de modèle ou d’outil n’accorde l’accès au stockage. Un handle de
continuation doit être explicite, lié à l’appelant, limité à un périmètre, expirable et révocable, et l’autorisation doit être
revérifiée à chaque utilisation. Ne transformez jamais requestState, la découverte, un paramètre de base de données,
ou une connexion persistante en justificatif d’identité.

Maintenez distinctes les identités d’exécution, d’ingestion, de migration, de sauvegarde et de déploiement.
Faites tourner les identifiants en suivant la procédure approuvée pour les opérateurs et vérifiez que les anciens
identifiants/références ne fonctionnent plus. Ne faites pas tourner de vrais identifiants et n’affaiblissez pas
les paramètres de sécurité dans le cadre de la commande de test par défaut d’un tutoriel.

## Planifiez des opérations fiables

Promouvez des artefacts immuables avec leur révision source, la résolution des dépendances,
les preuves des tests exécutés et les lacunes connues. Revérifiez le comportement du protocole après les mises à niveau du SDK :
la découverte, les types de résultats requis, les erreurs de version, MRTR et les métadonnées de requête
sont des comportements observables, pas une case à cocher pour la version du package.

Maintenir un guide d’exploitation de sauvegarde/restauration testé, un plan de basculement, un artefact de retour arrière,
un responsable d’astreinte, une politique de conservation et une politique de nouvelles tentatives avec limites. Prévoir un budget pour les journaux,
le stockage et les index de la base de données, les représentations vectorielles, le réseau et la capacité inactive. Une erreur du fournisseur
n’autorise pas à renvoyer des représentations vectorielles inventées ni à prétendre qu’un résultat vide a été
obtenu avec succès.

Le déploiement dans le cloud, l’interopérabilité de l’hôte et les objectifs de niveau de service nécessitent
des vérifications dans l’environnement correspondant.

## Évaluation de synthèse

| Tâche | Preuve d’acceptation |
| --- | --- |
| Lancer le client officiel | Découverte actuelle et rapport structuré avec les totaux attendus des données d’initialisation |
| Démontrer MRTR | Série de questions sans accès à la base de données ; résultats d’acceptation et d’annulation |
| Rejeter un magasin non autorisé | Aucun appel au dépôt/fournisseur et une erreur explicite |
| Vérifier la liaison SQL/le contexte | Tests de contrat hors ligne et test RLS réel avec un pool d’une seule connexion |
| Comparer la récupération | Résultats sémantiques/hybrides autorisés et ensemble de pertinence mesuré à l’aide de véritables embeddings |
| Optimiser une requête | Plans avant/après, même exactitude et données de latence réalistes |
| Empaqueter l’application | Contenu de l’image examiné, exécution sans privilèges root, aucun identifiant intégré |
| Concevoir le déploiement distant | Limites du jeton/de l’Origin/du locataire testées avant l’exposition à l’ingress |
| S’exercer aux opérations | Résultat de la restauration, critères de retour arrière, responsable des alertes et télémétrie expurgée |

Effectuez chaque vérification applicable avant de considérer le projet de fin d’études comme terminé.
La réussite de la suite de tests hors ligne ne suffit pas à établir le comportement de la base de données ou du cloud en conditions réelles
ni l’aptitude à la mise en production.

## Contribuer de manière responsable

Soumettez les modifications avec un exemple minimal reproductible, la révision actuelle du SDK/de la spécification, les
commandes de test explicites et la source de chaque exemple. Utilisez le
[guide de contribution](../../CONTRIBUTING.md) du dépôt et la
[politique de sécurité](../../SECURITY.md) pour choisir le canal de signalement approprié.

Pour poursuivre le travail, ajoutez un rapport métier délimité ou évaluez une
stratégie de récupération différente. N'élargissez pas le serveur à du SQL arbitraire simplement pour rendre
la démo plus flexible.

## Ce que vous avez appris

Le parcours complet combine les mécanismes MCP actuels, une autorité explicite et un modèle
de base de données cohérent, de véritables adaptateurs de récupération et des opérations fondées sur des preuves.
[Précédent : surveillance](../11-Monitoring/README.md) |
[Suivant : module 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->