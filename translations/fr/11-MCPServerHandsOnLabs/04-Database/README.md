# Conception de base de données et schéma

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez CPython **3.13.17**, **mcp 2.3.0**, et l'Inspector optionnel **2.17.0**.
Le SQL dans cette leçon concerne la configuration de la base de données, pas un serveur MCP indépendant.
Prévoyez 45 à 90 minutes, installation et provisionnement exclus. Complétez
[la configuration](../03-Setup/README.md) ; l'exercice en direct nécessite également une
installation PostgreSQL jetable, pgvector, `psql`, et un rôle de provisionnement.

## Objectifs d'apprentissage

- Concevoir un schéma de commerce multi-locataire.
- Utiliser PostgreSQL avec pgvector.
- Configurer le RLS pour l'isolation des données.
- Générer des données de test synthétiques.
- Optimiser les requêtes commerciales à partir de plans mesurés.
- Implémenter et vérifier les procédures de sauvegarde/récupération.

## Créer un modèle commercial cohérent

Lisez [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) de haut en bas avant de l'appliquer.
Il crée six tables avec des clés locataires :

| Table | Objectif | Relation importante |
| --- | --- | --- |
| `stores` | Registre des locataires | Clé primaire `store_id` |
| `products` | Catalogue, prix et inventaire | `(store_id, product_id)` |
| `customers` | Enregistrements clients synthétiques | `(store_id, customer_id)` |
| `sales` | Achats clients datés | Clé étrangère composite client |
| `sale_items` | Quantité et prix produit au moment de la vente | Clés étrangères composite vente et produit |
| `product_embeddings` | Vecteurs de recherche | Clé étrangère composite produit |

Le prix-à-la-vente appartient à la ligne d'article, ainsi les changements de prix ultérieurs du catalogue ne
réécrivent pas le chiffre d'affaires historique. Les contraintes numériques empêchent les prix négatifs et
les inventaires ainsi que les quantités de vente non positives. Les clés composites empêchent les références inter-magasins
même lorsque les magasins réutilisent les mêmes IDs numériques produit/client.

Les six tables activent et imposent le RLS. La politique SELECT compare `store_id`
avec un paramètre transaction-local et ne renvoie aucune ligne si ce paramètre est
manquant/vide. Le rôle `mcp_reader` reçoit uniquement le droit SELECT.

## Provisionner une base de données de laboratoire jetable

Utilisez une installation PostgreSQL isolée avec pgvector disponible et un
écouteur en boucle locale protégé par mot de passe ou un service privé approuvé. N'activez pas
l'authentification trust, n'exposez pas un hôte partagé, ni ne réutilisez une base de données de production.

En tant qu'opérateur, créez une **nouvelle base de données dédiée vide** en utilisant vos outils
de base de données approuvés. Par exemple, avec les outils `createdb` et `psql` de PostgreSQL
installés, sélectionnez d'abord l'hôte et l'utilisateur de provisionnement via
une configuration libpq protégée. L'identité de provisionnement doit avoir la permission de
créer la base, les rôles et l'extension. Sur un cluster partagé, vérifiez d'abord que
les noms de rôles `mcp_reader` et `mcp_ingest` ne sont pas déjà utilisés : les rôles sont
globaux au cluster.

Les commandes suivantes s'exécutent depuis `solution`. Utilisez une invite de mot de passe ou un fichier
de crédential protégé plutôt que d'intégrer un mot de passe dans une commande :

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` affiche normalement rien en cas de succès ; chaque commande `psql` se termine par
`COMMIT`. Arrêtez-vous si une commande échoue. Les fichiers créent des objets; ils ne suppriment pas
les bases existantes ni n'écrasent silencieusement un laboratoire précédent. Le seed nécessite un
superutilisateur de provisionnement parce que le RLS forcé s'applique aux propriétaires ordinaires.

Dans ce cluster dédié, provisionnez un login non propriétaire qui hérite
de `mcp_reader`. Utilisez une invite de mot de passe interactive, pas un mot de passe SQL commité :

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

Dans psql, exécutez `\password zava_app`, puis accordez CONNECT sur la base
de laboratoire dédiée selon votre politique d'accès à la base. Gardez le rôle de provisionnement
et le rôle d'ingestion séparés de `zava_app`. Vérifiez que le login en exécution ne peut pas
créer d'objets dans `public` ou `retail` ; révoquez les privilèges de création du schéma public
si vos paramètres par défaut de cluster les accordent encore.

Pour l'étape d'intégration, créez un **login différent** héritant de `mcp_ingest`
et définissez son mot de passe de façon interactive :

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Le schéma accorde à ce groupe un accès en lecture et seulement INSERT/UPDATE sur les embeddings,
avec des politiques d'écriture limitées au magasin. Il ne donne pas le droit d'écriture sur ventes/clients ni
l'appartenance au login en exécution. Utilisez ce login uniquement pour `INGEST_DATABASE_URL`.

Le fichier seed contient deux magasins, trois produits, des clients synthétiques, et
des ventes avec totaux connus. Il ne contient **aucun embedding fabriqué**. Exécutez-le en tant que
superutilisateur dédié de provisionnement ; le RLS forcé n'est intentionnellement pas une excuse
pour accorder des permissions d'écriture au rôle d'exécution.

## Vérifier une isolation réelle

Configurez `TEST_DATABASE_URL` avec le login d'exécution restreint et lancez le
[test RLS en direct](../solution/README.md#verify-real-postgresql-isolation).
Il vérifie le contexte manquant, les deux magasins sur une piscine à une connexion, les requêtes concurrentes,
le nettoyage par rollback, et les écritures refusées.

Les simulations de transaction hors ligne ne prouvent pas le RLS. Un parseur PostgreSQL ne prouve pas
que l'extension pgvector est installée ni que les accréditations et politiques de rôles fonctionnent. Exécutez le
test en direct sur votre propre base de données pour vérifier ces propriétés.

## Comprendre le stockage vectoriel et les index

L'exemple utilise `vector(1536)`, la distance cosinus, et un index HNSW. C'est un
choix explicite de schéma, pas une affirmation sur la sortie de chaque modèle. Les embeddings d'ingestion et
de requête doivent utiliser la même configuration déploiement/modèle et la même dimension.
Consultez [la recherche sémantique](../07-Semantic-Search/README.md) avant de générer des vecteurs.
La distance cosinus compare les directions vectorielles. Hierarchical Navigable Small World
(HNSW) est un index pour trouver efficacement des vecteurs proches.

La requête des ventes limitées a un index `(store_id, sold_on)`. Les descriptions des produits
ont un index général inversé (GIN) pour la recherche textuelle intégrale. La requête hybride combinée simple
peut ne pas
utiliser de manière optimale ni l'index texte ni l'index vectoriel ; conservez un classement exact pour les petits laboratoires,
puis évaluez les plans de récupération/fusion de candidats et sélectifs par locataire sur des données réelles.

Utilisez `EXPLAIN (ANALYZE, BUFFERS)` sur des requêtes représentatives en lecture seule dans une base
de test. Comparez les plans et les résultats avant/après indexation. N'imposez pas
`enable_seqscan=off`, ne définissez pas de paramètres serveurs privilégiés sur des connexions ordinaires du pool,
et ne revendiquez pas de chiffres de débit sans mesures.

## Exercice sauvetage et restauration

Avec `pg_dump` approuvé, sauvegardez uniquement votre base de données de laboratoire dédiée au format personnalisé.
Restaurez-la dans une **base jetable vide différente** avec `pg_restore`
et arrêtez-vous en cas d'erreur. Les rôles sont des objets au niveau du cluster; recréez
délibérément l'appartenance aux rôles restreints et revoyez les accréditations après restauration.

Vérifiez le nombre de lignes, les totaux de revenus connus, la dimension des vecteurs, le refus RLS sans
contexte, et les résultats du magasin autorisé sur la base restaurée. Un fichier
existant sur disque n'est pas un test de récupération réussi. Protégez les fichiers de sauvegarde comme
données sensibles et appliquez la politique de rétention de votre organisation.

Vérifiez votre compréhension : le login d'exécution ne doit pas posséder les tables ni contourner
le RLS. Le seed inclut un revenu de Seattle de `"160.00"` pour deux vestes de pluie ;
le test en direct vérifie cela sur la base réelle.

## Ce que vous avez appris

L'intégrité du schéma, le principe du moindre privilège, le RLS et la portée de la transaction se renforcent
mutuellement. [Précédent : configuration](../03-Setup/README.md) |
[Suivant : implémentation serveur](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->