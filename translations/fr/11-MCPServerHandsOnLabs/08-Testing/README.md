# Tests et débogage

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez CPython **3.13.17**, **mcp 2.3.0** et Inspector **2.17.0** en option.
Le [répertoire de tests](../../../../11-MCPServerHandsOnLabs/solution/tests) est du code source exécutable, pas du pseudocode.
Prévoyez 45 à 90 minutes, sans compter la configuration. Terminez
le [développement de l’outil](../06-Tools/README.md) et la
[configuration hors ligne](../solution/README.md#run-without-external-services).
Les vérifications de la base de données et du fournisseur en direct nécessitent les services optionnels des ateliers 04
et 07 ; vous pouvez tout de même suivre le parcours hors ligne sans eux.

## Objectifs d’apprentissage

- Implémenter des suites de tests unitaires et d’intégration.
- Choisir les limites appropriées pour les tests d’outils et de bases de données.
- Déboguer les défaillances liées au protocole, à l’application, à la base de données et au fournisseur.
- Valider les performances sous une charge réaliste.
- Surveiller les résultats à l’aide de la télémétrie exploitable.
- Automatiser les vérifications déterministes dans CI.

## Exécuter la suite hors ligne

Depuis `solution`, après avoir installé `requirements-test.txt` :

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Fichier de test | Éléments démontrés | Ne permet pas d’établir |
| --- | --- | --- |
| `test_protocol.py` | Routage réel du client/serveur officiel, tous les outils, ordre déterministe des listes, MRTR, validation, magasins refusés, erreurs de dépendance | Exécution des règles de la base de données |
| `test_stdio.py` | Transport de sous-processus JSON-RPC réel, découverte, `resultType`, erreur de version, erreur de ressource manquante, MRTR, journalisation stderr sans notifications de journal de protocole | Autorisation HTTP ou interopérabilité de l’hôte |
| `test_database.py` | Paramètres locaux à la transaction, liaison des paramètres, contrat d’annulation/libération | Application de RLS par PostgreSQL |
| `test_embeddings.py` | Client HTTP réel avec un transport injecté, contrat de déploiement/corps/audience, erreurs du fournisseur | Une requête Foundry en direct |
| `test_documents.py` | Instructions cibles actuelles, syntaxe Python/SQL, formes JSON, extraits de code source, liens locaux | Comportement à l’exécution du cloud/de la configuration |
| `test_live_database.py` | RLS réelle avec rôle restreint et réutilisation du pool lorsqu’elle est configurée | Haute disponibilité du cloud ou échelle de production |

Les simulations de test implémentent les interfaces externes du dépôt/fournisseur. L’application
ne contient ni mode simulé ni indicateur de contournement. Le banc d’essai du protocole exécute une racine de composition réservée aux tests
avec le même enregistrement d’outils et le véritable SDK.

## Examiner le comportement multi-allers-retours

Le test MRTR manuel examine le `InputRequiredResult` intermédiaire, confirme
la forme de la méthode/du schéma et réessaie avec `ElicitResult`. Il teste également une
réponse de magasin non autorisée ainsi que les résultats de refus/annulation. Le test JSON-RPC
observe le même flux sur un véritable canal stdio.

Le client de test utilise le mode actuel et envoie explicitement `server/discover`,
valide et adopte la réponse, puis vérifie la version de protocole sélectionnée.
Un test de régression exécute le point d’entrée du client d’exemple via le routage réel du SDK
et exige une requête de découverte malgré le cache de découverte synthétique du mode fixe.
Il n’initialise pas de session héritée et ne déduit pas la prise en charge du protocole du seul
numéro de version d’un paquet.
`input_required` est un résultat intermédiaire, pas un rapport terminé avec succès.

## Vérifier séparément le véritable PostgreSQL

Provisionnez et initialisez une base de données dédiée comme décrit dans
[l’atelier 04](../04-Database/README.md). Définissez `TEST_DATABASE_URL` sur l’identifiant de connexion d’exécution
restreint, puis exécutez :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Le test ne crée ni ne supprime jamais de base de données. Il refuse de considérer des identifiants de superutilisateur ou
`BYPASSRLS` comme des éléments de preuve valides. Il utilise un pool à une connexion pour
tester la réutilisation du contexte, vérifier les totaux connus de Seattle/Redmond, contrôler le refus sans contexte,
forcer une annulation et tenter une écriture interdite.

Sans ce DSN, pytest ignore la vérification en direct. Le reste de la suite ne
prouve pas que PostgreSQL a appliqué RLS. Utilisez une base de données initialisée jetable, et non
des identifiants de production.

## Déboguer par frontière

Commencez par `test_protocol.py` pour le comportement métier, puis par `test_stdio.py` pour
la sérialisation/le cadrage. En cas de défaillance en direct, vérifiez la connectivité à la base de données avec l’identifiant
restreint avant de lancer un hôte MCP. Vérifiez indépendamment la configuration du fournisseur
à l’aide d’outils approuvés et de journaux assainis.

Utilisez des points d’arrêt dans `operation`, la transaction du dépôt et l’adaptateur du fournisseur.
Journalisez le nom de l’outil, le résultat et la durée, pas les valeurs d’entrée ni les jetons d’accès.
Gardez stderr visible pour l’opérateur ; n’ajoutez jamais d’appels de diagnostic `print` à la sortie stdout du serveur stdio.


Le serveur journalise via le module `logging` de Python vers stderr. La journalisation du protocole MCP
est obsolète depuis 2026-07-28, le programme d’exemple n’appelle donc pas l’assistant de notification de journalisation du SDK.
Le test du protocole vérifie qu’une requête qui fournit la clé de métadonnées
`io.modelcontextprotocol/logLevel` ne reçoit toujours aucune
`notifications/message`, que la ligne de journal destinée à l’opérateur apparaît sur stderr et
que stdout reste du JSON-RPC pur. Il n’appelle pas la méthode de niveau de journalisation persistante
supprimée. Exécutez la suite en traitant les avertissements comme des erreurs pour prouver que l’application n’utilise
aucun assistant SDK obsolète :

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Concevoir des tests de charge pertinents

La latence est le temps nécessaire à une requête. La latence p95 est la valeur en deçà
de laquelle se situent 95 % des latences de requête observées. Une tâche d’intégration continue (CI)
exécute automatiquement des vérifications à chaque modification.

Utilisez des données synthétiques et des identités de charge distinctes. Augmentez la concurrence par étapes,
en conservant un corpus fixe de requêtes et de pertinence. Mesurez les latences p50/p95/p99, le taux
d’expiration, l’attente dans le pool, le processeur/les E/S de la base de données, la limitation du fournisseur et l’exactitude
entre magasins. Incluez l’annulation, les réponses fournisseur 429/5xx, les caches froids et une requête lente
pendant qu’un autre magasin est actif.

Indiquez la taille du jeu de données, les limites du pool, la configuration des index, le matériel/le niveau de service,
le mélange de requêtes et la durée observée. Une boucle rapide d’outils simulés est un microbenchmark
de routage, pas une mesure du débit en production ni de l’isolation des locataires.

## Contrat CI

CI doit utiliser CPython 3.13.17, installer `solution/requirements-test.txt` et exécuter
`python -m pytest -q` depuis `solution`. Faites échouer la tâche si le code de sortie est non nul.
Aucun identifiant en direct n’est nécessaire pour les vérifications par défaut. Limitez la portée des identifiants d’intégration
à une tâche protégée activée sur option ; ne les exposez pas à du code non fiable.

Les compilations de conteneurs, le déploiement cloud et les interactions avec l’interface utilisateur sont des vérifications distinctes,
et non des garanties associées à un test unitaire réussi.

## Exercice

Introduisez un magasin incorrect dans une requête réservée aux tests et une réponse fournisseur mal formée
dans le transport simulé. Confirmez que chaque cas échoue à la frontière attendue.
Supprimez ensuite les modifications et relancez les tests. Notez les éléments de preuve nécessaires
pour vérifier chaque dépendance externe dans un environnement réel.

Vérifiez votre compréhension : la réussite de `test_database.py` démontre le
contrat de transaction simulé, pas l’application réelle de RLS. Le test configuré sur la base de données en direct
est nécessaire pour vérifier la règle elle-même.

## Ce que vous avez appris

Les tests n’établissent des propriétés qu’aux frontières qu’ils exécutent.
[Précédent : recherche sémantique](../07-Semantic-Search/README.md) |
[Suivant : intégration VS Code](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->