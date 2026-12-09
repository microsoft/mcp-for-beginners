# Sécurité et mutualisation

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez CPython **3.13.17**, **mcp 2.3.0** et l’Inspector facultatif **2.17.0**.
Consultez les [exigences d’autorisation actuelles](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
et les [bonnes pratiques de sécurité](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
en parallèle de l’[application exécutable](../solution/README.md).
Prévoyez 45 à 90 minutes, sans compter la configuration et les téléchargements. Lisez d’abord le
[atelier sur l’architecture](../01-Architecture/README.md) ; la vérification d’isolation en direct
nécessite également la base de données dédiée de l’[atelier 04](../04-Database/README.md).

## Objectifs d’apprentissage

- Implémenter et vérifier le RLS pour l’isolation des données entre locataires.
- Concevoir l’authentification et l’autorisation avec Microsoft Entra ID.
- Configurer la journalisation d’audit avec une protection des données appropriée.
- Appliquer une défense en profondeur dans l’application et la base de données.
- Valider les contrôles au moyen de tests systématiques.
- Surveiller les événements de sécurité et définir une procédure d’intervention.

## Définir la frontière de confiance

L’application fournie fonctionne **uniquement via stdio**. Son opérateur local de confiance fournit
`DATABASE_URL` et `ALLOWED_STORES`. Les arguments des outils, les réponses aux demandes d’information,
les métadonnées du client et le texte des produits récupérés ne sont pas fiables. Aucun de ces éléments ne peut ajouter un magasin
à la liste d’autorisation du principal. Utilisez un processus distinct et des identifiants de base de données à privilèges restreints pour chaque frontière
de sécurité locale.

`Principal.authorize` s’exécute avant tout accès à la base de données ou au fournisseur pour chaque opération d’outil.
MRTR sert uniquement à obtenir un choix de magasin manquant ; il n’accorde jamais d’accès.
L’appelant peut envoyer une réponse arbitraire à une demande d’information, l’autorisation est donc exécutée
de nouveau après la sélection. Aucun appel d’outil précédent, aucune réponse de découverte, aucune connexion
ni aucun état opaque de continuation ne constitue une preuve d’identité.

## Superposer les contrôles de la base de données

Examinez [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) et
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Utilisez une connexion d’exécution qui n’est ni propriétaire ni superutilisateur, qui hérite de `mcp_reader`,
   ne possède pas `BYPASSRLS` et n’a aucun privilège d’écriture ou de création de schéma.
1. Activez et imposez le RLS sur chaque table appartenant à un locataire, y compris les embeddings
   et les éléments de ligne. Les clés étrangères composites incluent la clé du locataire.
1. Utilisez des politiques SELECT avec un paramètre de magasin manquant ou vide qui entraîne un refus par défaut.
1. Ouvrez une transaction en lecture seule avant de définir le contexte avec
   `set_config('app.store_id', $1, true)`.
1. Paramétrez chaque valeur de requête. Exposez des opérations nommées, et non du SQL fourni par l’appelant ou des identifiants
   de table/colonne arbitraires.
1. Limitez la plage de dates, le nombre de résultats, la taille du pool et le temps d’exécution.

Un paramètre PostgreSQL personnalisé **n’est pas un mécanisme d’authentification**. Toute personne détenant
les identifiants de connexion à la base de données peut être en mesure de le définir. L’application doit garder ses
identifiants de base de données secrets, refuser les magasins non autorisés et ne proposer aucune route SQL arbitraire.
Pour une protection renforcée contre une application compromise, utilisez
des identifiants/bases de données distincts par locataire ou une association d’identités imposée par la base de données.

`FORCE ROW LEVEL SECURITY` ne limite pas les superutilisateurs ni les rôles `BYPASSRLS`.
Le provisionnement et l’ingestion s’appuient sur une autorité d’opérateur distincte. Ne placez jamais ces
identifiants dans la configuration de l’hôte MCP. L’exemple ne lit que des noms de clients synthétiques ; l’ajout de données personnelles
nécessite une analyse de classification et de conservation des données.

## Concevoir une frontière d’autorisation HTTP distante

Le principal local ne suffit pas pour Azure Container Apps ou un serveur HTTP partagé.
OAuth délègue l’accès au moyen de jetons ; un **émetteur** crée un jeton et
son **audience** désigne le destinataire prévu. L’échange de code d’autorisation avec preuve de
possession (PKCE) lie un code d’autorisation au client qui l’a demandé.
La falsification de requête intersite (CSRF) pousse un navigateur à envoyer une requête indésirable ;
la falsification de requête côté serveur (SSRF) pousse un serveur à récupérer une destination
indésirable. Le rebinding DNS modifie les résultats de résolution de noms pour rediriger une
requête vers une adresse non prévue. La sécurité de la couche transport (TLS) protège
le trafic réseau. Mettez en place ces contrôles avant d’exposer un point de terminaison :

| Domaine | Conception requise |
| --- | --- |
| Découverte des ressources protégées | Publiez des métadonnées conformes à la RFC 9728 et un défi `WWW-Authenticate` utile ; les clients découvrent les métadonnées des serveurs d’autorisation de confiance via la RFC 8414 ou la découverte OpenID Connect. |
| Flux du code d’autorisation | Utilisez OAuth 2.1, PKCE avec S256, une correspondance exacte des URI de redirection, une protection CSRF et un état à usage unique de courte durée. |
| Indicateurs de ressource | Incluez `resource` de la RFC 8707 dans les requêtes d’autorisation et de jeton, en identifiant l’URI canonique du serveur MCP. |
| Vérification des jetons | À chaque requête, validez la signature/l’algorithme, l’émetteur de confiance, l’audience du serveur MCP, l’expiration/la date de début de validité et les portées propres à l’opération ; associez l’identité vérifiée aux magasins côté serveur. |
| Validation de la réponse de l’émetteur | Enregistrez l’émetteur attendu validé avec la requête PKCE. Comparez exactement toute valeur `iss` présente, y compris dans les réponses d’erreur, avant d’envoyer le code à un point de terminaison de jeton. Rejetez une valeur `iss` manquante si les métadonnées annoncent `authorization_response_iss_parameter_supported=true` ; si cette valeur n’est pas annoncée et qu’elle est absente, la spécification permet de poursuivre. Ne normalisez pas la chaîne de l’émetteur. |
| Enregistrement du client | Préférez les documents de métadonnées d’identifiant client (CIMD) ou le préenregistrement, selon les possibilités offertes. L’enregistrement dynamique des clients est obsolète et n’est pas le choix par défaut du nouvel exemple. Traitez les métadonnées récupérées comme non fiables et protégez-vous contre les attaques SSRF et le rebinding DNS. |
| Identifiants en aval | Ne transmettez jamais le jeton d’accès MCP du client à PostgreSQL ou Foundry. Obtenez un jeton/identifiant distinct doté de portées appropriées en aval. |
| Frontière réseau | Utilisez TLS, validez Host et Origin par rapport à des listes d’autorisation explicites, rejetez les origines invalides, protégez la résolution DNS et gardez les écouteurs locaux sur l’interface de bouclage. L’absence d’Origin n’est pas une authentification. |
| Consentement et portée | Demandez le minimum de privilèges et n’augmentez le niveau d’autorisation que pour l’opération en cours. Un proxy nécessite le consentement de l’utilisateur pour chaque client avant toute autorisation par un tiers. |

Utilisez la prise en charge actuelle de HTTP Streamable sans état du SDK et des
clients utilisant le protocole actuel. Les requêtes HTTP brutes nécessitent des en-têtes de routage correspondants (`Mcp-Method`,
et `Mcp-Name` pour les opérations nommées), des métadonnées de version et un en-tête Authorization sur
chaque requête. Ne réintroduisez pas de poignée de main, d’identifiant de session, de point de terminaison SSE obsolète
ni de paramètre `logging/setLevel` persistant.

Cette leçon décrit la frontière distante ; l’application n’inclut pas de vérificateur de jeton
ni de point de terminaison cloud. Testez l’interopérabilité des serveurs d’autorisation, de la passerelle et d’Entra
dans un déploiement réel, y compris avec des tests négatifs.

## Auditer et valider

Conservez les événements d’audit de l’opérateur concernant les refus d’autorisation, le résultat des outils, la durée
et un identifiant de corrélation non sensible. Limitez l’accès et la durée de conservation.
Ne consignez pas les jetons porteurs, les chaînes de connexion, les arguments complets, les embeddings de produits
ni les données clients. Un message de journal constitue un élément de preuve pour une enquête,
et non la preuve que PostgreSQL a refusé l’accès.

Exécutez les [tests hors ligne](../solution/README.md#run-without-external-services)
pour les magasins refusés et l’annulation MRTR. Exécutez le
[test de base de données en direct](../solution/README.md#verify-real-postgresql-isolation)
pour vérifier le RLS réel, la réutilisation du pool, l’annulation de transaction et les privilèges en lecture seule. Les mocks testent uniquement le
contrat de l’application ; les tests d’analyse SQL vérifient uniquement la syntaxe.

## Exercice

Créez un tableau des menaces comprenant un appelant d’outil non fiable, un hôte compromis, une description de produit malveillante,
des identifiants de base de données divulgués et un rôle d’opérateur attribué par erreur.
Pour chacune, indiquez la prévention, la détection, le risque résiduel et un responsable.

Pour l’autorisation distante, ajoutez des plans de tests négatifs couvrant une audience incorrecte, un jeton expiré,
un émetteur incorrect, une valeur `iss` présente mais non concordante, une valeur `iss` annoncée mais manquante,
une origine non fiable, un accès au magasin révoqué et la réutilisation d’un handle entre locataires. Notez
l’échec HTTP/protocolaire attendu et confirmez qu’aucun appel en aval n’a eu lieu.

Vérifiez votre tableau des menaces : la divulgation d’identifiants de base de données d’exécution constitue un risque résiduel,
car un paramètre de base de données ne suffit pas à authentifier un magasin. Un appel d’outil refusé
ne doit pas atteindre le dépôt ni le fournisseur.

En cas d’incident, limitez l’accès, conservez les éléments de preuve expurgés, révoquez les identifiants/handles concernés
selon la procédure approuvée, vérifiez les frontières entre locataires
et suivez la [politique de sécurité](../../SECURITY.md) du dépôt. Ne publiez pas
publiquement des détails non divulgués sur une vulnérabilité.

## Ce que vous avez appris

L’authentification établit qui appelle ; l’autorisation limite les opérations ;
le RLS fournit un contrôle supplémentaire au niveau de la base de données.
[Précédent : architecture](../01-Architecture/README.md) |
[Suivant : configuration de l’environnement](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->