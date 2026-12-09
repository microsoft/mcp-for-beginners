# Bonnes pratiques de développement MCP

[![Vidéo de la leçon sur les bonnes pratiques de développement MCP](../../../translated_images/fr/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

La vidéo est complémentaire. Utilisez les recommandations associées à la version et les exemples exécutables
ci-dessous pour le protocole actuel.

## Vue d'ensemble

Créez des outils Model Context Protocol (MCP) fiables en vérifiant trois éléments :
les messages entre le client et le serveur, le comportement de votre application et les
services externes qu'elle appelle. Un test unitaire réussi ne prouve pas à lui seul qu'un
client et un serveur peuvent communiquer ou qu'un déploiement est prêt pour la production.

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Elle comprend un serveur et un client MCP Python locaux, ainsi qu'un exercice facultatif
de fiabilité avec SQLite. Les exemples utilisent des données fictives et ne nécessitent ni compte
cloud ni clé d'API de modèle.

**Niveau :** Intermédiaire. **Durée :** 20 à 40 minutes, hors configuration et téléchargements.

## Avant de commencer

Suivez [Implémentation pratique](../04-PracticalImplementation/README.md)
ou un exercice équivalent de création d'un premier serveur et client MCP. Vous devez connaître
les fonctions Python, les objets JSON, les outils en ligne de commande et les termes MCP
*client*, *serveur* et *outil*. Une expérience du déploiement en production n'est pas nécessaire.

Commencez par la recherche de documents ci-dessous, puis utilisez ses tests pour relier chaque
pratique à un résultat observable. Après la vérification des connaissances, choisissez la
leçon facultative sur la fiabilité ou passez aux études de cas.

## Objectifs d'apprentissage

À la fin de cette leçon, vous serez capable de :

- Concevoir des outils ciblés avec des entrées délimitées et des sorties structurées.
- Distinguer les erreurs de protocole des échecs d'exécution d'outils.
- Combiner des outils sans masquer les échecs ni répéter des écritures au résultat incertain.
- Tester séparément le comportement de l'application, la communication client-serveur et les messages
  bruts.
- Planifier les contrôles d'accès, la surveillance, la mise en cache et les tests de performance sans
  confondre un exercice avec un déploiement en production.

## Principes fondamentaux de MCP

MCP utilise JSON-RPC 2.0 (les requêtes indiquent une méthode et comportent un identifiant permettant d'associer
la réponse), et non un ensemble normalisé de routes REST telles que
`GET /tools` ou `POST /mcp/execute`. Pour Streamable HTTP, envoyez les méthodes JSON-RPC
au point de terminaison POST MCP du serveur. Pour stdio, échangez des messages délimités par des sauts de ligne
avec le processus serveur via ses flux d'entrée et de sortie standard.

Un SDK (kit de développement logiciel) fournit du code pour implémenter un client ou
un serveur. Un schéma décrit la forme et les limites des entrées ou des sorties.
L'autorisation détermine si un appelant identifié peut effectuer une action.
Une opération est *idempotente* lorsque sa répétition ne répète pas son effet.

### Commencer par la découverte et un appel d'outil

L'exemple local présenté plus loin dans cette leçon suit ces étapes :

1. Le client demande au serveur quelles versions du protocole et quelles fonctionnalités il
   propose. Cette étape s'appelle la *découverte* et utilise `server/discover`.
2. Le client vérifie que le serveur propose `2026-07-28` et appelle
   `search_documents`. Les tests vérifient également les outils disponibles.
3. Le serveur renvoie un résultat ; le client vérifie si l'outil a signalé une erreur et
   valide le résultat avant de l'utiliser.

Chaque requête contient la version du protocole, l'identité du client et les
fonctionnalités du client dans un objet de métadonnées nommé `_meta`. Ces métadonnées ne prouvent pas
l'identité : les opérations protégées nécessitent toujours une authentification et une autorisation.
Dans cette révision, les requêtes ne reposent pas sur une négociation initiale MCP ni sur une session de protocole.

Pour Streamable HTTP, envoyez les en-têtes `MCP-Protocol-Version` et `Mcp-Method`.
Envoyez également `Mcp-Name` pour `tools/call`, `resources/read` et `prompts/get`.
La valeur de chaque en-tête doit correspondre au champ associé dans le corps de la requête.
L'exercice local utilise stdio ; il ne teste donc pas ces en-têtes HTTP.

### Fonctionnalités à vérifier lorsque vous en avez besoin

L'exemple utilise un petit sous-ensemble de MCP. Lorsque votre application ajoute d'autres
fonctionnalités, testez-les séparément :

| Si votre application a besoin de... | Vérifiez ce comportement |
| --- | --- |
| Résultats ou réponses réutilisables | `resultType` vaut `"complete"` ou `"input_required"`, ou `"task"` lorsque l'extension Tasks a été négociée. Rejetez toute valeur non reconnue. La découverte, les listes et les lectures de ressources comprennent des indications de cache : `ttlMs` décrit la durée pendant laquelle une réponse peut être réutilisée, et `cacheScope` décrit où elle peut l'être. |
| Notifications de modification | Activez-les avec `subscriptions/listen`. Une notification de modification est distincte des mises à jour de progression d'une requête individuelle. |
| Plusieurs échanges pour terminer une requête | Une requête à plusieurs allers-retours (MRTR) se poursuit avec le même `requestState` et un nouvel identifiant JSON-RPC. Avant de se fier à cet état, le serveur vérifie son intégrité, l'appelant, la requête d'origine et son expiration. |
| Traitement de longue durée | Utilisez l'extension facultative Tasks plutôt que l'API expérimentale Tasks de `2025-11-25`. Un identifiant de tâche n'empêche pas les écritures en double. |

Utilisez un SDK qui implémente la révision choisie, puis testez les messages envoyés
sur le transport réellement utilisé. Une importation réussie ou un paramètre de version seul
ne suffit pas à établir la compatibilité. La prise en charge des anciens clients est un choix
distinct qui nécessite ses propres tests. Les [règles de gestion des versions][versioning],
la [liaison de transport][http] et le [journal des modifications][changelog] fournissent les détails.

## Bonnes pratiques officielles MCP

### Contrôle par l'utilisateur et autorisation

La [spécification des outils][tools] recommande une intervention humaine, une activité des outils
visible et des demandes de confirmation, en particulier pour les opérations sensibles. Elle
n'impose **pas** d'interface utilisateur particulière ni de nouvelle boîte de dialogue de confirmation
avant chaque appel d'outil. Choisissez une politique d'approbation pour l'application qui
reflète le risque de l'opération ; ne remplacez jamais l'autorisation côté serveur
par une approbation.

Validez l'identité et les permissions pour chaque requête protégée. Déduisez l'identité
du contexte de transport ou de serveur fiable, et non d'un
`caller_id`, d'un rôle ou d'un locataire fourni par le modèle. Un identifiant de document ou un identifiant de workflow renvoyé désigne
un état ; il n'en autorise pas l'accès.

Pour les déploiements HTTP distants, suivez la [spécification d'autorisation][auth]
et les exigences de transport, notamment la validation de l'origine, une
authentification appropriée, des limites de débit et une taille de requête limitée. Limitez les identifiants
à l'émetteur et au destinataire prévus. Ne transmettez pas un jeton
amont comme identifiant à usage général.

### Limites des entrées, des sorties et des fonctionnalités

Décrivez les entrées avec JSON Schema et appliquez les mêmes contraintes à l'exécution.
Utilisez des opérations ciblées telles que `search_documents(category, limit)` plutôt qu'
un outil d'exécution SQL à usage général. Liez les valeurs de la base de données à l'aide de paramètres fictifs ;
ne construisez pas de requêtes SQL en concaténant des arguments et ne vous fiez pas au filtrage par mots-clés.

Ne renvoyez que les champs dont l'appelant a besoin. Lorsqu'un outil déclare un `outputSchema`,
son `structuredContent` doit s'y conformer. Traitez les descriptions et annotations d'outils,
le texte des ressources et le contenu en aval comme des données, non comme des instructions ou une autorité.

N'ajoutez pas de nouvelles dépendances aux fonctionnalités obsolètes Roots, Sampling, Logging ou Dynamic
Client Registration. Le [registre des fonctionnalités obsolètes][deprecated] explique
les voies de migration et la période de compatibilité.

## Exemples d'implémentation pratique

### Exécuter la recherche de documents

Prérequis : **Python 3.13**, y compris `sqlite3`, et un accès à Internet pour
installer les dépendances aux versions fixées. À partir de la racine du dépôt, créez un environnement
virtuel et activez-le :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Sur macOS ou Linux, utilisez `python3 -m venv .venv` et
`source .venv/bin/activate` à la place. Exécutez ensuite les commandes suivantes depuis la racine
du dépôt. La variable d'environnement désactive la mise en mémoire tampon des flux standard Python pour
le client et son sous-processus serveur :

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

Sur macOS ou Linux, définissez `export PYTHONUNBUFFERED=1` à la place et utilisez des barres
obliques dans les chemins.

Le client démarre et arrête son propre serveur stdio. Le JSON sur la sortie standard contient deux guides et une
référence :

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

La commande de test se termine par `Ran 7 tests` et `OK`. Pour examiner une limite,
ouvrez `test_practices.py` et recherchez
`test_workflow_does_not_report_partial_success` : l'échec d'une recherche obligatoire doit
faire échouer le workflow plutôt que de renvoyer une liste de lecture incomplète.

Si `python` est introuvable, installez Python 3.13 et rouvrez le terminal. Si
`No module named 'mcp'` apparaît, activez le même environnement virtuel que celui utilisé
pour l'installation et relancez la commande `pip install`. Si `server/discover`
expire, vérifiez que `PYTHONUNBUFFERED` est défini dans le terminal qui exécute le
client. Sous Windows, des délais d'attente peuvent toujours survenir avec ce paramètre. Si un délai d'attente
persiste, relancez la commande et examinez son erreur. Vous pouvez poursuivre avec le
[complément sur la fiabilité](./reliability-sidecars/README.md)
pendant vos recherches. Si un test échoue, vérifiez qu'il s'exécute depuis la racine du
dépôt avec les dépendances aux versions fixées ; ne considérez pas un résultat partiel comme une réussite.

Ouvrez les sources complètes plutôt que de reconstituer un SDK à partir de fragments :

- [Serveur et opération sur la base de données](../../../08-BestPractices/samples/python/server.py)
- [Client SDK et workflow délimité](../../../08-BestPractices/samples/python/client.py)
- [Tests de l'application, du SDK et des échanges](../../../08-BestPractices/samples/python/test_practices.py)
- [Dépendance à version fixée](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Il s'agit d'un exercice stdio local avec une identité de démonstration fixe et une
> base de données temporaire. Ce n'est pas un service distant, authentifié et multi-utilisateur.
> Le filtre par propriétaire montre où une identité fiable limite une requête ; il
> n'implémente ni authentification ni limiteur de débit de production.

### Garder l'outil ciblé

`search_documents` accepte une catégorie et une limite. Ses annotations de type Python
et ses contraintes Pydantic produisent le schéma d'entrée du SDK : la catégorie est une
énumération et la limite est un entier strict compris entre 1 et 20. Le modèle ne peut pas sélectionner
un chemin de base de données ou un appelant via les arguments déclarés de l'outil.

Le gestionnaire délègue à `query_documents`, qui vérifie indépendamment ses
entrées applicatives. Les appels directs peuvent ainsi être testés sans exécuter de serveur MCP.
Il ouvre la base de données configurée en lecture seule et sélectionne des
colonnes explicites, dans un ordre déterministe, avec une limite liée :

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Il s'agit d'un extrait de `query_documents`, et non d'un programme autonome.
Consultez les [recommandations SQLite sur la liaison des paramètres][sqlite] pour l'API sous-jacente.
Dans un service déployé, obtenez `caller_id` à partir du contexte de requête vérifié et
utilisez un compte de base de données doté des permissions minimales requises.

### Rendre explicites les contrats de résultat et d'erreur

`SearchResult` définit `matches` et `returned_count`. Le SDK génère son
schéma de sortie et émet du contenu structuré ainsi qu'un bloc de contenu textuel
JSON. `returned_count` est la longueur de cette page délimitée, et non une estimation de
toutes les correspondances.

Un résultat vide correspond à une requête réussie sans enregistrement correspondant. Une défaillance
de la base de données n'est pas un résultat vide : le gestionnaire consigne une exception sur `stderr`
et déclenche `ToolError` du SDK avec un message maîtrisé et exploitable. Il
ne renvoie pas au client les chemins de base de données ni le texte de l'exception.

Le [contrat d'erreur des outils][tools] distingue les erreurs de protocole (une requête
ne peut pas être traitée comme un message MCP) des erreurs d'outil (l'opération demandée
a échoué) :

| Échec | Traitement attendu |
| --- | --- |
| JSON-RPC mal formé ou méthode inconnue | Erreur de protocole ; examinez son code. |
| Version du protocole non prise en charge | Choisissez une version prise en charge par les deux parties ou arrêtez. |
| Échec de validation ou d'exécution d'un outil | Un résultat d'outil avec `isError: true`. |
| Ressource inconnue | Paramètres invalides (`-32602`), et non l'ancien `-32002`. |
| Déconnexion après l'envoi d'une écriture | Résultat inconnu ; vérifiez d'abord l'état réel. |

Une version non prise en charge produit `UnsupportedProtocolVersionError` (`-32022`).
Ne traitez jamais un résultat d'outil en erreur comme un résultat métier valide.

Le client vérifie `is_error` et valide `structured_content` par rapport à
`SearchResult` avant de l'utiliser. Ne déduisez pas la réussite d'un outil du seul code HTTP 200.

## Bonnes pratiques de test

### Tests de l'application

Les `QueryTests` de l'exemple vérifient les résultats limités au propriétaire, l'ordre déterministe,
les limites, une page vide valide, les entrées invalides, les valeurs entre guillemets et le comportement
en l'absence de base de données. Des jeux de données temporaires isolent les tests et sont supprimés après chaque exécution.
Ils ne nécessitent ni compte cloud ni LLM.

Ne remplacez un service externe par un substitut de test que lorsque vous devez
l'isoler. Par exemple, un faux client MCP peut tester la gestion des erreurs du workflow, mais
il ne peut pas prouver que les messages réels, la découverte, les schémas ou le transport fonctionnent.

### Tests du SDK et des échanges

Les `ProtocolTests` démarrent le véritable processus serveur et utilisent le client MCP
installé. Ils envoient `server/discover`, vérifient la révision proposée et utilisent la
réponse avant de répertorier et d'appeler les outils. C'est important, car le SDK testé
peut remplir son cache de découverte à partir de `Client(..., mode="2026-07-28")` sans
interroger le serveur. Un paramètre de version seul ne prouve pas que le serveur la prend en charge.

Le test du SDK vérifie le schéma de l'outil, les résultats structurés et textuels JSON, ainsi que
les appels invalides. Un test stdio brut distinct examine les messages eux-mêmes,
notamment les métadonnées de requête, `resultType`, les indications de cache, l'identité du serveur et
l'erreur de version non prise en charge. Cela peut révéler des différences masquées par le SDK.

Le test de sous-processus exécute la commande client documentée et analyse sa sortie.
Le test d’échec du workflow vérifie qu’un échec de recherche obligatoire ne devient pas
une liste de lecture partielle réussie.

Il s’agit de tests de régression ciblés, **et non d’une suite complète de conformité MCP**.
Ils ne testent pas les en-têtes HTTP, les vérifications Origin, OAuth, les abonnements, MRTR,
les tâches ou la charge en production. Ajoutez des tests pour les fonctionnalités et le déploiement que vous utilisez
avant de revendiquer leur prise en charge.

### Automatisation des tests

Exécutez les commandes `unittest` documentées en CI avec la dépendance épinglée
installée. Faites échouer le travail en cas de code de sortie différent de zéro et conservez la version d’exécution,
les versions des dépendances, les commandes et les sorties comme preuves.

Distinguez trois types de preuves :

1. Les tests de l’application établissent le comportement métier et la gestion des échecs.
2. Les tests du protocole établissent le comportement du transport et des fonctionnalités testés.
3. Les tests de déploiement établissent le comportement avec votre proxy, votre fournisseur d’identité,
   votre base de données, vos limites de ressources et votre configuration d’observabilité.

Un test de bout en bout piloté par un modèle apporte des preuves supplémentaires concernant la sélection des outils,
l’expérience d’approbation et la présentation des résultats. Il ne remplace pas des
tests de protocole reproductibles.
Utilisez des données fictives et des identités de test dotées du moindre privilège plutôt qu’un
jeton Bearer codé en dur.

## Modèles de conception de workflows MCP

### Chaînage et composition

Utilisez le [`reading_list` du client](../../../08-BestPractices/samples/python/client.py) comme petit
exemple de composition. Il effectue deux recherches indépendantes, valide les deux
résultats, puis construit une sortie classée par catégorie. Le workflow a une
échéance de 10 secondes et crée exactement deux tâches enfants.

Par exemple, réessayer une création de ticket idempotente ne devrait pas créer un deuxième
ticket. Une recherche en lecture seule est plus simple, mais nécessite toujours une échéance et une gestion
des erreurs.

Pour une chaîne de traitement de documents, rendez explicite chaque transition :

| Étape | Contrat à valider avant l’étape suivante |
| --- | --- |
| Récupération | ID de document autorisé, taille limitée et type de média pris en charge. |
| Extraction | Texte et état de l’extraction ; aucun résumé si l’extraction a échoué. |
| Classification | Valeur appartenant à un ensemble de catégories documenté, avec sa provenance. |
| Résumé | Résumé associé à l’ID source et à la version du contenu. |

Ne transmettez que les champs nécessaires, et non le résultat complet de l’outil précédent. Conservez
l’état entre appels sous un identifiant explicite si nécessaire, et autorisez chaque utilisation
de cet identifiant. Ne comptez pas sur une connexion pour se souvenir de l’appel précédent.

### Répartition et traitement parallèle

Si un répartiteur choisit entre des extracteurs, utilisez une correspondance format-gestionnaire autorisée
par une liste d’autorisation. Rejetez les formats non pris en charge au lieu d’importer dynamiquement du code ou de
construire un nom d’outil à partir d’une entrée arbitraire. Vérifiez à nouveau les autorisations à
destination ; le routage ne délègue pas les droits.

Ne parallélisez que les tâches indépendantes. Le `TaskGroup` de l’exemple annule les tâches sœurs
lorsqu’une branche obligatoire échoue et ne signale pas de réussite avant la fin des deux
branches. Pour répartir des tâches selon la taille de l’entrée, utilisez une file d’attente limitée et un nombre de travailleurs
défini au lieu de créer une tâche par document. Définissez si des résultats partiels sont
autorisés et représentez-les explicitement.

### Récupération après erreur et nouvelles tentatives sûres

Ne réessayez une dépendance en lecture seule qu’en cas d’échecs transitoires documentés, avec
un nombre de tentatives limité, une échéance globale, un délai d’attente progressif, une gigue et toute
recommandation applicable concernant `Retry-After`. Ne réessayez pas après des échecs de validation ou d’autorisation.
Indiquez la source et la fraîcheur d’une solution de repli approuvée plutôt que de
remplacer silencieusement les données par d’autres ayant une sémantique différente.

Pour les écritures, un délai d’attente dépassé ou une annulation ne prouve pas que l’action n’a pas été
validée. Conservez la même clé d’opération stable, associez-la à l’appelant, à la version de l’outil
et aux entrées qui déterminent l’effet, puis réconciliez l’état faisant autorité avant une nouvelle
tentative. Les continuations MRTR ne rendent pas non plus les effets secondaires idempotents.
Protégez l’intégrité des continuations et appliquez une utilisation unique côté serveur ou une
déduplication lorsque l’application l’exige.

## Leçon complémentaire sur la conception des outils

[Concevoir des outils qu’un modèle peut choisir et auxquels un client peut faire confiance](./tool-design/README.md)
approfondit les résultats structurés, les limites de JSON Schema 2020-12, les violations de schéma de sortie,
les règles de nommage des outils, l’ordre stable de `tools/list` et l’épinglage des
définitions vérifiées afin qu’une description modifiée soit refusée avant utilisation. Ses tests s’exécutent
hors ligne avec un client en processus :

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Leçon complémentaire sur la fiabilité

[Nouvelles tentatives sûres pour les outils MCP : un modèle de sidecar de fiabilité][sidecar] comprend
six tests déterministes d’injection d’échecs couvrant les réponses perdues, la récupération
après redémarrage, les entrées modifiées, les déclarations incertaines et l’admission concurrente.

Depuis la racine du dépôt, exécutez :

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Ces utilitaires n’utilisent que Python et SQLite. Ce sont du **code
d’application ordinaire, pas des points de terminaison MCP sur le fil**. La réussite de leurs tests démontre l’algorithme de récupération,
et non la conformité au protocole. La définition d’outil proposée en complément
illustre un contrat d’adaptateur ; l’utilitaire ne l’enregistre ni ne la valide.

Un point de contrôle d’opération constitue une preuve de ce que votre application a enregistré.
Une relecture faisant autorité depuis la destination établit l’effet externe.
Si cette preuve est absente ou contradictoire, arrêtez-vous au lieu de supposer qu’une
nouvelle tentative est sûre.

## Optimisation des performances

### Mise en cache et limites des ressources

Mesurez avant de mettre en cache. L’exemple de document renvoie au plus 20 petits enregistrements,
ne gère pas de cache des résultats et utilise un délai d’attente de verrouillage SQLite. Ce
délai n’est **pas** une échéance générale d’exécution des requêtes. L’échéance du workflow du client
limite son attente ; l’annulation ne garantit pas que les opérations bloquantes de la
base de données s’arrêtent immédiatement.

Pour un cache de résultats en production, incluez dans la clé de cache le périmètre d’autorisation,
les arguments normalisés, la version du schéma et la version pertinente des données.
Réautorisez l’accès au cache, appliquez une durée de conservation limitée et invalidez-le après les modifications.
Ne réutilisez jamais pour un locataire le résultat mis en cache d’un autre locataire.

Les indications de cache du protocole relèvent d’un contrat différent. Respectez `ttlMs` et
`cacheScope` pour la découverte, les listes et les ressources ; elles ne rendent pas automatiquement
arbitraires les résultats d’outils pouvant être mis en cache. Renvoyez les listes d’outils dans un ordre déterministe.

Limitez la concurrence, la longueur des files d’attente, la taille des charges utiles, les pools de connexions et les
échéances des services en aval. Utilisez un limiteur de débit atomique à la frontière de déploiement appropriée ;
un compteur local au processus ne constitue pas un quota partagé entre plusieurs réplicas.

### Observabilité et tests de charge

Réservez exclusivement le flux stdio `stdout` aux messages MCP. Envoyez les diagnostics vers `stderr`
et utilisez OpenTelemetry pour le traçage structuré. Ne consignez pas les jetons, le contenu des documents
ni les identifiants bruts des utilisateurs. Utilisez des étiquettes à cardinalité limitée, telles que le nom de
l’outil et le résultat, plutôt que les identifiants de requête comme étiquettes de métriques.

Enregistrez les distributions de latence (par exemple p50, p95 et p99), le débit, le taux d’erreur,
le temps d’attente en file, la mémoire, le processeur et la saturation des services en aval. Distinguez les erreurs de l’application
des défaillances de transport. Définissez des seuils d’acceptation à partir d’une charge de travail et d’un objectif de service
spécifiés, et non d’une moyenne inexpliquée.

Testez la charge sur le transport réel avec des requêtes MCP valides et des données réalistes.
Prévoyez une phase de préchauffage, une montée en charge, une charge en régime établi et une période de récupération. Vérifiez que
les résultats restent corrects en cas de concurrence, de limitation de débit et d’échecs injectés.
Un test HTTP générique visant une route `/execute` personnalisée n’établit pas
l’interopérabilité ni la capacité MCP.

## Implémentations de SDK référencées

Utilisez les projets complets du [Module 04](../04-PracticalImplementation/README.md)
pour comparer l’enregistrement des SDK et la configuration du transport dans différents langages :

- [Serveur Python](../../../04-PracticalImplementation/samples/python/server.py)
  et [client](../../../04-PracticalImplementation/samples/python/client.py).
- [Serveur TypeScript](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [Serveur JavaScript](../../../04-PracticalImplementation/samples/javascript/index.js).
- [Outil C#](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  et [hôte](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Application Java](../04-PracticalImplementation/samples/java/containerapp/README.md).

Ces projets ont leurs propres dépendances et exigences de validation.
Les tests du Module 08 ne compilent ni ne certifient ces projets. Consultez le fichier README de chaque projet
pour connaître sa révision cible et sa configuration avant de l’exécuter.

L’exemple Python local utilise les mêmes véritables API `MCPServer`, `@server.tool()`,
`Client` et `StdioServerParameters` que le projet Python. Il
n’introduit pas d’interface `ITool` de remplacement, de classes de réponse d’outil inventées ni
de points de terminaison REST personnalisés présentés comme des API de SDK MCP.

## Exercice

Commencez par utiliser les tests existants pour répondre aux questions suivantes :

1. Que se passe-t-il lorsque l’une ou l’autre des recherches obligatoires échoue ?
2. Pourquoi la réussite d’un test local ne prouve-t-elle pas qu’un utilisateur distant est autorisé ?
3. Si la réponse à une création de ticket est perdue, est-il sûr de créer à nouveau le ticket ?

Vérifiez vos réponses : le workflow échoue ; l’exemple utilise une identité de démonstration fixe
plutôt qu’une authentification à distance ; et le résultat de l’écriture est inconnu,
il faut donc le réconcilier avant de réessayer.

Pour une extension facultative, étendez le workflow de documents afin qu’il accepte les formats TXT, PDF
et DOCX via des références de documents explicites et
autorisées. Commencez par implémenter un format, puis ajoutez :

1. Un schéma avec des entrées limitées, des sorties documentées et des erreurs pour les formats non pris en charge.
2. Des tests unitaires pour l’extraction et la classification à l’aide de données fictives.
3. Un test d’intégration du SDK qui vérifie la découverte réelle et les résultats structurés.
4. Un test d’échec qui empêche le résumé après un échec de l’extraction.
5. Un lot exécuté en parallèle dans des limites définies, avec une politique explicite en cas d’échec partiel.
6. Une conception distincte de l’idempotence et de la réconciliation avant d’ajouter toute écriture.

Consignez les commandes exactes et les résultats observés. Distinguez ce que vous avez testé de
ce que vous n’avez pas testé. Une donnée fictive locale ne prouve pas l’authentification, les performances
ni le déploiement dans le cloud en production.

## Résumé

Des outils ciblés et limités ainsi que des erreurs explicites facilitent les tests des workflows.
Testez séparément le comportement de l’application, les messages MCP réels et les contrôles de déploiement.
En cas d’écriture incertaine, vérifiez la destination avant de réessayer.

## Références supplémentaires

- [Spécification MCP `2026-07-28`][spec]
- [Gestion des versions et compatibilité][versioning]
- [Outils, schémas, résultats et erreurs][tools]
- [HTTP en flux continu][http]
- [Requêtes à allers-retours multiples][mrtr]
- [Extension Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Fonctionnalités obsolètes][deprecated]
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)
- [Communauté de développeurs Microsoft Foundry](https://aka.ms/foundrydevs)

## Étape suivante

Précédent : [Mise en œuvre pratique](../04-PracticalImplementation/README.md).
Facultatif : [Nouvelles tentatives sûres et sidecars de fiabilité][sidecar] approfondit
le cas des écritures incertaines et revient sur cette leçon.
Suivant : [Études de cas](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->