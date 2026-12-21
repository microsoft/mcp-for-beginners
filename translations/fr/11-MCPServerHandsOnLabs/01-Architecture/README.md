# Concepts fondamentaux de l’architecture

Cette leçon cible [la spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez CPython **3.13.17**, **mcp 2.3.0**, et Inspector facultatif **2.18.0**.
Il s’agit d’une leçon d’architecture pour l’ [application partagée](../solution/README.md),
et non d’un deuxième serveur autonome.
Prévoyez 45 à 90 minutes, sans compter l’installation et les téléchargements. Lisez d’abord l’
[introduction](../00-Introduction/README.md) ; l’exercice hors ligne
nécessite également la [configuration de la solution](../solution/README.md#run-without-external-services).

## Objectifs d’apprentissage

- Analyser les couches du protocole, métier, des données et de l’infrastructure.
- Expliquer la responsabilité de chaque composant.
- Concevoir un schéma relationnel multi-locataire.
- Mettre en œuvre le regroupement de connexions et la gestion de leur durée de vie.
- Appliquer des modèles de gestion des erreurs et de journalisation.
- Évaluer les compromis architecturaux.

## Suivre le graphe des dépendances

| Fichier | Responsabilité | À lire pour |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, outils, vérifications du principal, MRTR | Limites des requêtes |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Paramètres, protocoles de dépôt et d’embedder, adaptateurs réels | Durée de vie des ressources et SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Tables de vente au détail, clés, RLS et index | Intégrité des données |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Client officiel, découverte et appels explicites | Flux du protocole côté hôte |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Ingestion d’embeddings réservée aux opérateurs | Séparation des autorisations de lecture et d’écriture |

`create_server(repository, embedder, principal)` compose le SDK officiel avec
des dépendances externes injectées. En production, les adaptateurs réels sont construits dans
`dependencies` ; les tests construisent des faux dans le paquet de tests. Il n’existe pas de variable
d’environnement de production qui désactive la sécurité ou remplace la base de données par de fausses données.

Le cycle de vie de production ouvre un pool et un client HTTP une seule fois, puis les ferme à
l’arrêt. Chaque opération de base de données acquiert sa propre connexion et transaction.
Ne conservez jamais une connexion empruntée, une sélection de magasin ou un jeton porteur dans un
objet global au processus représentant « l’utilisateur courant ».

## Séparer la durée de vie du transport des autorisations

Les requêtes MCP 2026-07-28 sont autonomes. La réutilisation d’une connexion HTTP ou d’un
canal stdio n’authentifie pas une nouvelle opération. Le principal du processus local est
défini par son opérateur de confiance, tandis que chaque appel d’outil fournit son magasin et ses
paramètres de requête.

Pour un fonctionnement distant multi-utilisateur, dérivez un principal d’un jeton validé à
**chaque requête HTTP**, puis utilisez ce principal propre à la requête dans la même limite de service.
Ne rendez pas `ALLOWED_STORES` contrôlable par le client et n’utilisez pas un en-tête transmis
comme identité sans contrat de passerelle protégé et authentifié.

Aucun identifiant d’application persistant entre les appels n’est nécessaire pour ces requêtes limitées. Si vous
ajoutez la pagination ou une tâche de rapport, rendez cet identifiant explicite, opaque, de courte durée,
révocable et lié à l’appelant authentifié, au locataire, à l’opération et aux arguments
normalisés. Réautorisez chaque recherche. Un identifiant n’est pas un justificatif porteur
ni une autorisation de changer de magasin.

## Concevoir la couche de base de données

Chaque table appartenant à un locataire inclut `store_id`. Les clés étrangères composites empêchent
qu’un article d’une ligne pointe vers le produit ou la vente d’un autre magasin.
Les requêtes incluent un prédicat explicite sur le magasin **et** utilisent RLS comme défense en profondeur.

`PostgresRepository.connection` ouvre `transaction(readonly=True)` et appelle
`set_config('app.store_id', $1, true)`. Le dernier `true` rend le contexte
local à la transaction. La validation, l’annulation et l’interruption doivent toutes libérer la
connexion sans laisser le magasin de l’appelant suivant attaché.

Le rôle d’exécution n’est ni propriétaire d’une table, ni superutilisateur, ni rôle `BYPASSRLS`. Il ne dispose
que des privilèges SELECT. Le pool limite à cinq le nombre de connexions simultanées et
applique un délai maximal de dix secondes pour les commandes et les instructions. Ce sont des limites données à titre d’exemple,
et non des recommandations universelles de dimensionnement.

## Choisir des erreurs et une télémétrie utiles

Les erreurs attendues de saisie, d’autorisation et de dépendance deviennent des erreurs d’outil,
et non des rapports vides renvoyés comme si tout avait réussi. Les détails de la base de données et du fournisseur restent réservés aux diagnostics des opérateurs,
sous forme de types d’échec assainis. Les noms d’outils et le temps écoulé sont des libellés opérationnels
sûrs ; les invites brutes, les valeurs SQL, les jetons et les lignes client
ne le sont pas.

L’outil de rapport écrit un nombre de lignes assaini sur stderr par l’intermédiaire du
module `logging` de Python. Il n’envoie pas de notifications de journal MCP : la journalisation du protocole
(`logging/setLevel`, `notifications/message`) est obsolète dans la version 2026-07-28, si bien
que l’exemple ne dépend pas de l’outil de journalisation obsolète du SDK. Une requête qui
fournit la clé de métadonnées `io.modelcontextprotocol/logLevel` ne reçoit tout de même aucune
notification de journal du protocole. Les journaux des opérateurs restent sur stderr afin que stdout contienne le JSON-RPC MCP.

## Exercice

Exécutez [la suite hors ligne](../solution/README.md#run-without-external-services).
Suivez dans le code source et les tests un rapport réussi et un échec de base de données.
Dessinez ensuite votre propre limite de couche pour un principal distant authentifié par jeton,
sans modifier l’interface du dépôt.

Comparez une conception RLS à schéma partagé avec des bases de données distinctes pour chaque locataire. Discutez
du nombre de connexions, des migrations, de la restauration des sauvegardes, des erreurs des opérateurs et du rayon
d’impact. Expliquez pourquoi imposer des parcours d’index ou augmenter un pool sans mesures
peut dégrader les performances.

Vérifiez votre réponse : un paramètre de magasin local à la transaction prend fin avec la transaction,
tandis que le pool peut réutiliser la connexion. Une base de données distincte par locataire fournit
une autre limite d’isolation, mais ajoute du travail de provisionnement et de migration.

## Ce que vous avez appris

Partagez l’infrastructure, pas les autorisations implicites des utilisateurs.
[Précédent : introduction](../00-Introduction/README.md) |
[Suivant : sécurité et multi-location](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->