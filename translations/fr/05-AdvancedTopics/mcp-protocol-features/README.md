# Fonctionnalités du protocole dans une application MCP sans état

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tous les exemples Python exécutables utilisent **3.13.17** et le SDK officiel `mcp`
**2.3.0**. Installez [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) pour
`pytest` **9.2.0** et l’ensemble des dépendances épinglées.

**Étape 5 · Avancé · Durée estimée : 60–120 minutes**, hors configuration, téléchargements,
et provisionnement cloud. Terminez le [module 09](../../09-CaseStudy/README.md),
puis préparez l’[environnement de test local](../README.md#run-and-validate).
La durée de vie (TTL) indique combien de temps un résultat mis en cache peut être réutilisé.
JSON-RPC est le format de message utilisé pour les requêtes, les réponses et les erreurs.
Les événements envoyés par le serveur (SSE) transmettent les événements du serveur sur HTTP.

## Objectifs d’apprentissage

- Découvrir les fonctionnalités du serveur sans poignée de main d’initialisation.
- Tester les outils, les ressources, les modèles de ressources et les prompts.
- Signaler l’avancement associé à une requête et nettoyer le travail annulé.
- Effectuer une requête à plusieurs allers-retours (MRTR).
- Distinguer les erreurs de protocole des échecs d’exécution des outils.
- Appliquer les indications de cache actuelles, les règles de journalisation et les limites des extensions.

## Exécuter les exemples réels

Depuis `05-AdvancedTopics` :

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Le [serveur](../../../../05-AdvancedTopics/samples/advanced_server.py) et le
[client](../../../../05-AdvancedTopics/samples/advanced_client.py) constituent le code source exécutable de cette
leçon. Le client lance un véritable sous-processus stdio avec `sys.executable`,
utilise `Client(..., mode="2026-07-28")` et appelle la découverte, l’énumération des outils,
la lecture des ressources, la récupération des prompts et un outil sollicitant des informations. Il n’appelle pas
`initialize()` et n’annonce pas Roots, Sampling ou Logging.

Le client affiche `Protocol: 2026-07-28 complete`, une liste d’outils, la ressource,
ainsi que les résultats des outils brief et observation. La commande de test affiche un
récapitulatif de réussite ou d’échec. Si l’importation de `mcp` échoue, activez l’environnement à partir de
la [configuration du module](../README.md#run-and-validate) et relancez les commandes.

## Découverte et métadonnées de requête

`server/discover` annonce les versions prises en charge, les fonctionnalités et l’identité
du serveur. Chaque requête transporte indépendamment sa version et les fonctionnalités du client
dans `_meta` ; il est recommandé d’identifier le client. Le SDK
renseigne ces champs. La découverte n’est ni une session authentifiée ni une attribution de
droits. Ne faites pas confiance aux métadonnées d’identité du client comme preuve de l’identité de l’appelant.

Le client appelle explicitement `client.session.send_discover("2026-07-28")`,
valide le `DiscoverResult` renvoyé et l’adopte. Dans le SDK 2.3.0, forcer un
mode moderne peut préremplir une découverte synthétique ; appeler simplement
`session.discover()` ensuite ne prouve pas qu’une sonde réseau a eu lieu.
L’adoption du résultat réel met à jour les métadonnées locales sans créer de session
de protocole.

Les résultats ordinaires réussis contiennent `resultType: "complete"`. La découverte,
les énumérations, les lectures de ressources et les énumérations de modèles de ressources contiennent aussi `ttlMs`
et `cacheScope`. Un TTL nul signifie qu’aucune réutilisation sur la base de la fraîcheur n’est permise. Les données privées mises en cache
doivent rester associées à leur appelant autorisé, même si un URI de ressource correspond.
Renvoyez les outils dans un ordre déterministe ; il n’a pas besoin d’être alphabétique.

## MRTR

L’outil `prepare_brief` a besoin d’un choix d’audience non sensible :

1. Le client appelle l’outil avec un sujet.
2. Le serveur vérifie la fonctionnalité de sollicitation d’informations du client et renvoie un
   `InputRequiredResult` avec une requête `elicitation/create` et un schéma d’objet.
3. Le client recueille l’audience et relance le même outil avec
   `inputResponses`, en utilisant un nouvel ID de requête JSON-RPC.
4. Le serveur lit `ctx.input_responses`, valide la réponse et renvoie
   le brief terminé.

L’`Client` de haut niveau gère les nouvelles tentatives via son rappel. Le test
utilise aussi `client.session.call_tool(..., allow_input_required=True)` pour examiner le
résultat intermédiaire et fournir explicitement la réponse. L’assistant de canal secondaire hérité
`ctx.elicit()` du SDK 2.3.0 n’est volontairement **pas** utilisé par le serveur moderne.
Aucun travail ayant des effets secondaires n’est effectué avant la validation de la réponse.

Un `requestState` opaque, lorsqu’il est présent, doit être renvoyé sans modification. Protégez
l’état du serveur qui influe sur l’accès ou la logique métier en le liant à son intégrité, au principal,
aux paramètres de la requête et à son expiration. Les actions à usage unique nécessitent aussi une
protection contre les rejeux côté serveur. Cet exemple d’audience en lecture seule n’a pas besoin d’état
de continuation et ne considère pas la sollicitation d’informations comme une authentification ou une approbation d’action.

## Progression et annulation

`stream_observations` traite un lot synthétique de taille limitée. Chaque enregistrement
terminé produit `ctx.report_progress(...)` ; le résultat n’est renvoyé que lorsque
le lot est terminé. Le client fournit un rappel de progression pour recevoir ces
notifications associées à la requête.

Utilisez des attentes sensibles à l’annulation, des lots de taille limitée, des échéances et le nettoyage de `finally`.
N’interceptez pas `BaseException` et ne supprimez pas l’annulation. L’annulation d’une
requête MCP n’annule pas une écriture en aval. Avant de réessayer une
requête interrompue, déterminez si l’application a besoin d’une clé d’idempotence.

Les notifications de modifications de longue durée appartiennent à `subscriptions/listen`, un
flux après réponse POST auquel on a explicitement souscrit, et non à une requête GET autonome ou à un canal SSE couvrant toute la session.
La progression d’une opération reste sur le flux de réponse de cette opération.

## Ressources, prompts et erreurs

Le serveur fournit `lesson://catalog`, le modèle
`lesson://documents/{document}` et `review_evidence`. Le paramètre du document
est limité à une liste autorisée plutôt qu’interprété comme un chemin de système de fichiers. Un prompt
crée une entrée suggérée pour le modèle ; ce n’est pas une politique d’autorisation exécutable.

| Échec | Traitement actuel |
| --- | --- |
| Version non prise en charge | `-32022` JSON-RPC, avec les versions prises en charge |
| Incompatibilité de routage/en-tête HTTP | `-32020` JSON-RPC |
| Fonctionnalité requise manquante | `-32021` JSON-RPC |
| Ressource manquante ou paramètres invalides | `-32602` JSON-RPC |
| Méthode inconnue | `-32601` JSON-RPC |
| Échec de validation/d’exécution du fournisseur de l’outil | Résultat de l’outil avec `isError: true` |

Avec Streamable HTTP, le code d’état constitue une partie de la réponse :

- Une méthode non prise en charge, comme `ping` qui a été supprimée, renvoie HTTP `404` avec
  `-32601`. Ce cas diffère d’un `404` sans contenu renvoyé par un point de terminaison qui ne parle pas
  du tout MCP.
- Une requête POST de notification acceptée renvoie `202 Accepted` sans corps. Le cœur de juillet
  ne définit aucune notification client qu’un client HTTP doit envoyer ; pour annuler une
  requête HTTP, fermez sa réponse.
- Lorsqu’un appel émet des informations de progression avant de se terminer, le serveur valide une
  réponse `text/event-stream`. Les serveurs DEVRAIENT envoyer `X-Accel-Buffering: no` pour que
  les mandataires ne la mettent pas en tampon, et des commentaires SSE périodiques la maintiennent active. Un appel qui
  n’émet rien renvoie du JSON brut.

`test_http_request_contract_and_boundary` et
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
dans [tests/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) vérifient chaque cas.

Levez l’exception `ToolError` du SDK pour les échecs d’outil prévus ; ne renvoyez pas une
chaîne apparemment réussie commençant par « Error ». N’exposez pas les URL des fournisseurs
contenant des clés, des jetons ou des charges utiles d’exception brutes.

## Journalisation et extensions

Écrivez les journaux opérationnels sur stderr pour stdio, jamais sur stdout. Privilégiez
OpenTelemetry pour la télémétrie en production. La journalisation du protocole est obsolète ; si
vous la maintenez, définissez `io.modelcontextprotocol/logLevel` sur **chaque** appel
qui en fait la demande et n’émettez aucun message de protocole pour les appels qui l’omettent. `logging/setLevel`
et `ping` ont été supprimés.

Les tâches de longue durée ont été retirées du cœur et déplacées dans l’
[extension Tasks](https://modelcontextprotocol.io/extensions/tasks).
Négociez explicitement la prise en charge des extensions. Ne reprenez pas les anciens exemples expérimentaux
`tasks/result` ou `tasks/list` dans une implémentation actuelle. Cet
exemple de cœur à durée limitée n’annonce pas Tasks.

## Exercice

Examinez le résultat MRTR brut dans le test. Refusez la sollicitation d’informations et confirmez
qu’aucun brief n’est renvoyé. Ajoutez un test d’annulation autour d’une opération de fournisseur
que vous contrôlez, y compris le nettoyage de ses ressources, plutôt que de supposer que l’annulation
annule une action externe.

## Vérification et récapitulatif

Un résultat `input_required` autorise-t-il un effet secondaire ? Non. Il demande
des informations supplémentaires ; l’autorisation et toute approbation requise restent distinctes.
La découverte décrit les fonctionnalités, et chaque requête actuelle transporte ses propres
métadonnées au lieu de s’appuyer sur une session de protocole.

## Références

- [Journal des révisions](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Code source du SDK Python en v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Étape suivante

**Précédent :** [transport personnalisé](../mcp-transport/README.md) ·
**Suivant :** [raisonnement multi-agent contradictoire](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->