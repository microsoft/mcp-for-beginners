# Intégration de la recherche sémantique

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez CPython **3.13.17**, **mcp 2.3.0** et l’Inspector facultatif **2.17.0**.
Les [adaptateurs du fournisseur et du dépôt](../../../../11-MCPServerHandsOnLabs/solution/retail.py) et la
[commande d’ingestion](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) sont le code source exécutable de cette étape.
Prévoyez 45 à 90 minutes, sans compter la configuration et le provisionnement cloud. Terminez le
[développement d’outils](../06-Tools/README.md). L’ingestion et la recherche en direct nécessitent
la base de données du lab 04 et la configuration facultative du fournisseur du lab 03 ;
les tests des adaptateurs ne nécessitent aucun de ces services.

## Objectifs d’apprentissage

- Intégrer les embeddings Azure OpenAI dans Microsoft Foundry.
- Utiliser la similarité cosinus de pgvector.
- Créer une recherche de produits en langage naturel.
- Combiner les signaux de recherche en texte intégral et vectorielle.
- Mesurer et optimiser les requêtes vectorielles.
- Générer des recommandations à partir de la similarité des produits.

## Maintenir la compatibilité entre ingestion et récupération

Un embedding est une représentation numérique, et non un identifiant de document ni une
autorisation. Comparez les vecteurs uniquement s’ils ont été produits avec des paramètres de
modèle/déploiement et des dimensions compatibles. Cet exemple demande 1536 dimensions
et stocke `vector(1536)`. Sélectionnez un déploiement qui prend en charge cette demande ;
ne déduisez pas la compatibilité à partir du nom de déploiement choisi par l’utilisateur.

L’adaptateur du fournisseur de l’application utilise le point de terminaison de la ressource ainsi que
`/openai/v1/embeddings`. `model` de la requête correspond au nom réel du déploiement.
Il obtient un jeton d’accès Entra distinct pour le fournisseur et ne transmet pas
de jeton MCP. Consultez le [guide officiel sur les embeddings](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Aucun remplacement par des vecteurs aléatoires ou des classements inventés n’est prévu. Les échecs HTTP sont
signalés clairement ; les vecteurs mal formés, non finis, nuls ou de longueur incorrecte sont rejetés.
Le test du fournisseur injecté vérifie la requête sortante et la forme de la réponse,
mais la vérification d’un déploiement et d’une identité réels nécessite un appel en direct avec des
identifiants appropriés.

## Générer les vecteurs de produits

Terminez la [configuration de la base de données](../04-Database/README.md) et la
[configuration du fournisseur](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Examinez les descriptions avant de les envoyer à un fournisseur externe. Les
enregistrements inclus sont synthétiques ; les données réelles de catalogue/clientèle peuvent être soumises à des
exigences supplémentaires en matière de résidence des données et de confidentialité.

Fournissez `INGEST_DATABASE_URL` uniquement au processus d’ingestion de l’opérateur, en utilisant
la connexion restreinte distincte qui hérite de `mcp_ingest` du lab 04. Elle peut lire
les descriptions de produits et ajouter ou mettre à jour les embeddings dans le cadre de politiques délimitées par magasin, mais ne peut pas
modifier les données de ventes ou de clientèle. Cette connexion est distincte de celle à l’exécution. L’ingestion
ne reçoit pas de texte arbitraire d’un appelant MCP et n’est pas exposée comme outil.

Depuis `solution`, exécutez :

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Fournissez également `DATABASE_URL` et `ALLOWED_STORES` comme indiqué dans la
[configuration de la solution](../solution/README.md#run-against-real-dependencies), ainsi que
les paramètres du fournisseur du lab 03. Le programme d’ingestion n’affiche pas de bannière de réussite :
une sortie normale signifie qu’il a terminé ; une erreur est affichée en cas d’échec. Effacez le
DSN d’ingestion du terminal ensuite avec `Remove-Item Env:INGEST_DATABASE_URL`.

L’ingestion délimite chaque transaction par magasin, appelle le vrai fournisseur en dehors
de la transaction, puis lie le vecteur renvoyé comme valeur SQL. Elle ne
maintient pas une transaction de base de données ouverte pendant l’attente d’une requête d’embedding externe.
Une nouvelle exécution met à jour les embeddings `(store_id, product_id)` existants.

Ce petit lab utilise un seul déploiement configuré et aucun cache d’embeddings. Pour une
migration de modèle, reconstruisez le corpus vectoriel dans une table/index versionné et
basculez les requêtes de façon atomique ; ne mélangez pas les anciens et nouveaux vecteurs. La clé d’un cache
de production doit inclure le locataire/la classification des données, la version du modèle, les dimensions et
le texte normalisé, avec une taille limitée, une expiration et une invalidation.

## Comparer la récupération sémantique et hybride

Appelez `search_products` via un hôte compatible, comme la
[configuration facultative de VS Code](../09-VS-Code/README.md), avec :

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Il s’agit de l’objet d’arguments de l’outil. L’outil vérifie l’autorisation **avant**
d’appeler le fournisseur, afin que les magasins refusés n’entraînent ni traitement par le fournisseur ni
lecture de la base de données. Le `client.py` fourni illustre uniquement `sales_summary` ;
il n’exécute pas cette recherche. En l’absence d’un hôte compatible, utilisez plutôt les tests hors ligne
du fournisseur et du protocole ; ils ne testent pas la recherche en direct.

Le mode sémantique classe selon `1 - cosine_distance`. Le mode hybride combine ce score
avec le classement de recherche en texte intégral de PostgreSQL, en utilisant des pondérations d’exemple explicites de 0,7 et 0,3.
Ces scores ne sont pas des probabilités de pertinence étalonnées et les pondérations ne constituent pas
un optimum étayé par des preuves. Un critère de départage déterministe fondé sur l’ID produit stabilise
le classement en cas de scores égaux.

La requête hybride fixe privilégie la clarté et une évaluation exacte sur un petit jeu de données.
Elle ne prétend pas effectuer une récupération efficace des candidats HNSW. Pour des données plus volumineuses, comparez
les ensembles de candidats filtrés par locataire, la fusion réciproque des rangs et les références exactes
avant de modifier le comportement de récupération. La fusion réciproque des rangs combine les classements
en utilisant la position de chaque élément dans les listes ; le rappel mesure le nombre d’éléments pertinents
trouvés par une recherche. Évaluez le rappel après le filtrage RLS.

## Recommander des produits similaires

`recommend_products(store_id, product_id, limit)` lit le vecteur du produit de départ
dans le même contexte de magasin, recherche des produits similaires et exclut le produit de départ.
Un ID de produit provenant d’un autre magasin ne contourne ni RLS ni la vérification du magasin par
l’application. L’absence d’embeddings est signalée explicitement.

La recherche renvoie les ID, noms et descriptions des produits sources, ainsi que leur similarité. Un hôte
peut utiliser ces informations comme contexte de génération augmentée par récupération, avec des citations
et une séparation entre instructions et données. Cet exemple n’invente pas de déploiement de modèle de
conversation et n’envoie pas silencieusement les résultats de recherche à un second fournisseur.

## Exercice

Préparez un petit jeu de pertinence : texte de requête, magasin autorisé, produits attendus
et éléments volontairement non pertinents. Comparez le rappel sémantique et hybride à une
limite fixe, ainsi que la latence et le coût fournisseur. Incluez des résultats vides et un magasin sans
vecteurs. Ne présentez jamais des mesures fondées sur des réponses simulées du fournisseur.

Exécutez d’abord les tests de l’adaptateur du fournisseur depuis `solution` :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Les tests doivent se terminer sans échec ; ils utilisent un fournisseur injecté.
Après l’ingestion en direct, vérifiez le nombre et les dimensions des vecteurs par magasin et effectuez une recherche
avec le rôle d’exécution. Conservez le modèle/déploiement/la version utilisés et les dates avec
vos mesures.

Vérifiez votre compréhension : si les embeddings du fournisseur échouent, la recherche renvoie une
erreur plutôt que des résultats fabriqués. Une comparaison de pertinence en direct nécessite de vrais vecteurs générés avec des paramètres
de modèle et de dimension compatibles.

## Ce que vous avez appris

Une récupération utile nécessite des vecteurs compatibles, l’isolation des locataires et une pertinence
mesurée. [Précédent : développement d’outils](../06-Tools/README.md) |
[Suivant : tests et débogage](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->