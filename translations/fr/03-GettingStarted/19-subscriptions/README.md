# Abonnements et événements de changement

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Apprenez à être informé des changements au lieu de les rechercher par interrogation répétée. Un client ouvre un
`subscriptions/listen` flux, indique les changements qui l’intéressent et récupère à nouveau les
données uniquement lorsque le serveur signale un changement. Vous apprendrez aussi quoi faire lorsque le
flux se termine, car les événements manqués ne sont jamais rejoués.

Imaginez un abonnement comme une notification de livraison. Vous ne vérifiez pas constamment
votre pas de porte. Vous attendez le message, puis allez chercher le colis. Si votre
téléphone était éteint, vous vérifiez le pas de porte une fois rallumé.

## Objectifs pédagogiques

- Ouvrir un `subscriptions/listen` flux avec un filtre de notification.
- Vérifier le filtre confirmé et l’ID d’abonnement.
- Récupérer à nouveau une ressource lorsqu’un `ResourceUpdated` événement arrive, et comprendre pourquoi
  le SDK évince d’abord la copie mise en cache.
- Distinguer une fermeture normale d’une interruption du flux.
- Écouter de nouveau et récupérer les données après toute fin de flux.
- Distinguer le flux d’écoute d’un appel distinct qui signale la progression,
  à l’aide d’une trace réseau enregistrée.
- Réessayer une écriture dont la réponse a été perdue sans l’appliquer deux fois, à l’aide d’une
  clé d’opération au niveau de l’application.

## Prérequis

Terminez [la leçon sur le client](../02-client/README.md) et
[les requêtes sans état](../17-stateless-core/README.md). L’
[atelier sur la mise en cache](../../04-PracticalImplementation/caching/README.md) explique
`ttlMs` et `cache_mode`, utilisés dans cette leçon.

| Langage | Environnement d’exécution | SDK épinglé | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solution Python](solution/python/README.md) |

Aucune ressource cloud ni aucun identifiant de modèle ne sont requis. L’atelier utilise uniquement le transport
stdio. Les versions TypeScript et C# ne sont pas implémentées ici ; leur
absence ne prouve pas une limitation du SDK.

## Fonctionnement d’un abonnement

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

Le client choisit les événements qu’il souhaite recevoir à l’aide de ces champs de filtre. Ils sont tous
facultatifs ; omettre un champ signifie que vous ne recevez pas cet événement.

| Champ de filtre | Événement reçu par le client |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` pour les URI indiqués |

La [spécification des abonnements](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
définit les règles suivantes :

- Le serveur **ne doit pas** envoyer un type de notification que le client n’a pas demandé.
- Le serveur **doit** envoyer `notifications/subscriptions/acknowledged` d’abord.
  Son filtre est le sous-ensemble que le serveur a accepté de respecter. Le client **devrait**
  le comparer à celui qu’il a demandé.
- Chaque message du flux contient
  `io.modelcontextprotocol/subscriptionId` un champ `_meta`. Sa valeur est l’
  ID JSON-RPC de la `subscriptions/listen` requête. Avec stdio, les clients
  **doivent** l’utiliser pour associer les notifications à leur abonnement.
- Un client **peut** maintenir plusieurs abonnements simultanément.
- Un serveur qui met fin lui-même à un abonnement **devrait** répondre à la
  `subscriptions/listen` requête initiale avec un `complete` résultat. Il s’agit d’une fermeture
  normale.
- Avec stdio, après une reconnexion, le client **doit** renvoyer
  `subscriptions/listen` . Le serveur ne conserve aucun état d’abonnement.

## Exécuter l’atelier

Suivez le [README de la solution Python](solution/python/README.md). Le client
démarre le serveur en tant que sous-processus, puis :

1. Lit le tableau vide.
2. Écoute les mises à jour de `board://tasks`.
3. Ajoute une tâche, attend l’événement, puis relit le tableau.
4. Appelle `import_tasks` avec un rappel de progression pendant que le flux d’écoute reste
   ouvert. La progression arrive avec l’appel ; un événement de changement arrive sur le
   flux d’écoute.
5. Appelle `drain_subscriptions`, ce qui amène le serveur à fermer normalement tous les
   flux ouverts, comme cela pourrait se produire lors d’un déploiement.
6. Ajoute une autre tâche pendant que personne n’écoute.
7. Écoute de nouveau, puis lit le tableau deux fois : une fois depuis son cache et une fois
   avec `cache_mode="refresh"`.

Sortie attendue, espaces superflus supprimés. La `revision` correspond à son nombre de tâches
:

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| Sortie | Ce que cela montre |
| --- | --- |
| `honored` | Le serveur a accepté l’ensemble du filtre. Comparez-le à votre demande. |
| `board_after_event` | La révision du tableau `ttlMs` est de 60 secondes, pourtant la lecture a renvoyé des données actualisées. Le SDK a évincé le tableau mis en cache avant de vous transmettre l’événement. |
| `import_progress` | `[done, total]` paires provenant de `notifications/progress`. Elles appartiennent à l’ `import_tasks` appel, pas à l’abonnement. |
| `import_event` | Le lot a produit un événement de changement sur le flux d’écoute. |
| `first_stream_end` | La boucle s’est terminée sans erreur : le serveur a donc fermé le flux intentionnellement. |
| `cached_board_revision` | La quatrième tâche a été ajoutée pendant que personne n’écoutait. Aucun événement n’est arrivé, donc le cache contient toujours la révision 3. |
| `refetched_board` | Une récupération après une nouvelle écoute renvoie le changement que vous avez manqué. |

## Distinguer le flux d’écoute du flux d’appel

Un abonnement et un appel qui signale la progression sont des requêtes distinctes, et chacune
possède ses propres messages. Ne les confondez pas :

| Vous voulez savoir | Demandez avec | Les messages contiennent |
| --- | --- | --- |
| « Indiquez-moi quand le tableau change » | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, égal à l’ID de la requête d’écoute |
| « Indiquez-moi l’état d’avancement de cette requête » | Toute requête avec `_meta.progressToken` | `params.progressToken`, égal au jeton envoyé par cette requête |

Enregistrez le trafic réel pour le voir. `--record` lance le serveur derrière
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), un proxy stdio qui
écrit un objet JSON par message :

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Cet extrait d’une exécution enregistrée montre les deux flux entrelacés sur une seule
connexion stdio, condensée à une ligne par message :

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

Le vérificateur rejette la trace si une requête autre que `server/discover` ne contient pas
la version du protocole `2026-07-28`, si l’accusé de réception ne contient pas d’ID d’abonnement, si
une mise à jour n’est pas corrélée à la requête d’écoute, si l’appel qui signale la progression
réutilise l’ID d’écoute, si la progression contient un ID d’abonnement, ou si l’
appel ne renvoie jamais de résultat. La dernière ligne d’une trace complète est souvent une erreur
pour la requête d’écoute `listen-2` ouverte, `-32000 Connection closed`: le client a fermé
la connexion sans mettre fin à cette écoute auparavant.

L’enregistreur fonctionne avec n’importe quel langage. Placez-le devant la commande du serveur
que votre client lance :

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Réessayer une écriture perdue sans la dupliquer

Les transports du 2026-07-28 ne reprennent pas une réponse perdue. Lorsqu’une réponse n’
arrive pas, le client ne peut que renvoyer la requête, et une nouvelle tentative est une **nouvelle
requête avec un nouvel ID JSON-RPC**. Le protocole ne permet pas au client de savoir si
la première tentative a déjà été exécutée. Pour une lecture, c’est sans conséquence. Pour une écriture, elle peut
appliquer le changement deux fois.

`add_task` accepte un champ `operation_key` facultatif de 8 à 128 caractères. Le
client crée une clé pour chaque changement qu’il prévoit d’effectuer et envoie la même clé à
chaque nouvelle tentative de ce changement. Le serveur enregistre le résultat pour chaque clé. Une
répétition renvoie `Already applied: <original message>` et n’écrit pas ni ne
publie à nouveau.

Les tests simulent une réponse perdue : le relais d’enregistrement abandonne la première
`add_task` réponse, le client expire donc au bout d'une seconde avec
`MCPError(-32001, "Request 'tools/call' timed out")`, et le SDK envoie
`notifications/cancelled`. L'écriture a déjà eu lieu. Le client réessaie ensuite :

| Nouvelle tentative | Tableau ensuite | Mises à jour sur le réseau | Réponse à la nouvelle tentative |
| --- | --- | --- | --- |
| Avec `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Sans clé | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Le SDK Python fusionne les événements identiques que vous n'avez pas encore lus, donc le
> flux d'écoute a produit un événement dans **les deux** exécutions, bien que le serveur en ait envoyé deux
> sans clé. Considérez un événement comme un indice indiquant qu'il faut récupérer de nouveau les données, et non comme un journal des modifications.
> Comptez les modifications à partir des données ou du réseau, jamais des événements produits.

Voici des pratiques d'ingénierie, et non des règles de protocole :

- Réessayez les délais d'attente et les connexions interrompues en utilisant la même clé. Ne réessayez pas silencieusement
  les échecs d'authentification ou d'autorisation. Un résultat d'outil avec
  `isError: true` signifie que l'appel a été exécuté ; ne le réessayez pas aveuglément.
- L'annulation est une demande, pas une garantie. Le serveur peut terminer l'écriture
  avant de voir `notifications/cancelled`.
- Ce tableau n'a qu'un seul utilisateur, donc ses clés s'appliquent à tout le tableau. Un vrai service limite la portée
  des clés à l'appelant et à l'outil, les expire après une période de conservation et
  stocke chaque clé dans la même transaction que l'écriture.

## Gérez toutes les façons dont un flux peut se terminer

Les événements ne sont jamais rejoués, donc chaque terminaison mène à la même récupération : réécoutez
puis récupérez de nouveau tout ce dont vous dépendez, en ignorant toute copie en cache. La
différence tient uniquement à la façon dont vous apprenez que le flux s'est terminé.

| Comment il se termine | Comportement du SDK Python | Ce que vous faites |
| --- | --- | --- |
| Fermeture normale : le serveur envoie un résultat `complete` | La boucle `async for` se termine normalement | Réécoutez lorsque vous êtes prêt, puis récupérez de nouveau les données |
| Flux interrompu : la connexion échoue sans résultat | La boucle lève `SubscriptionLost` | Reconnectez-vous si nécessaire, réécoutez, puis récupérez de nouveau les données |
| Votre code quitte le bloc `async with` | Le SDK annule la requête `subscriptions/listen` | Rien, sauf si vous avez encore besoin d'événements |
| Plus de 1 024 événements non lus | Le SDK termine le flux en le déclarant perdu et lève `SubscriptionLost` | Lisez les événements rapidement ; réécoutez et récupérez de nouveau les données |

N'appelez pas à répétition `listen()` sur un client déconnecté. Le
[test de connexion interrompue](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) illustre
la séquence de récupération :

1. Observez `SubscriptionLost` lorsque la sortie de transport du serveur se ferme sans
   résultat `subscriptions/listen` final.
2. Quittez les anciens contextes d'abonnement et de client afin que leurs tâches soient nettoyées.
3. Ouvrez un **nouveau transport et un nouveau client**. Un cache de réponses partagé peut toujours contenir
   un tableau qui semble récent, mais qui est obsolète ; la reconnexion ne le rend pas à jour.
4. Envoyez de nouveau `subscriptions/listen` et vérifiez le nouvel accusé de réception et le filtre.
5. Lisez le tableau avec `cache_mode="refresh"` pour réconcilier les modifications manquées.
6. Gérez les événements suivants normalement. Le SDK évince l'entrée correspondante avant
   de vous transmettre chaque événement, de sorte que ces lectures n'ont pas besoin de `refresh`.

Le test conserve le tableau en mémoire tout en remplaçant la connexion. Il ferme
un transport SDK en flux mémoire pour produire EOF, au lieu d'injecter
`SubscriptionLost` ou d'appeler l'outil de vidage normal du premier flux.
Il effectue ensuite une modification pendant la déconnexion, prouve qu'aucun événement manqué n'est
rejoué, puis reçoit une nouvelle mise à jour après la récupération. Il s'agit d'un test déterministe de
perte de transport, et non d'un test d'échec TCP ou de redémarrage d'un sous-processus.

Une boucle de récupération en production devrait signaler la déconnexion, appliquer un délai d'attente
exponentiel limité avec une gigue, et respecter l'annulation. Ne réessayez pas silencieusement les échecs
d'authentification ou d'autorisation. Revalidez le contexte d'autorisation avant de réutiliser
un cache partagé ; le [partitionnement du cache](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
s'applique toujours après une reconnexion.

> [!TIP]
> Récupérez de nouveau les données *après* l'accusé de réception du nouveau flux, et non avant. Sinon, une modification effectuée
> entre cette nouvelle récupération et l'accusé de réception ne serait pas détectée.

## Comprendre le serveur

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) utilise le `Server` de bas niveau afin de pouvoir
conserver une référence à son gestionnaire d'écoute :

- `InMemorySubscriptionBus` transporte les événements au sein d'un même processus. `add_task`
  y publie `ResourceUpdated(uri="board://tasks")` après avoir modifié le
  tableau.
- `ListenHandler(bus)` sert `subscriptions/listen`. Il envoie l'accusé de réception, filtre les
  événements pour chaque flux et associe à chaque trame l'ID d'abonnement.
  `drain_subscriptions` appelle sa méthode `close()`, qui démarre
  une fermeture normale de chaque flux sans attendre qu'ils se terminent.
- Le résultat du tableau a `ttlMs: 60000`. Les événements de mise à jour transmis évinceraient la copie du client
  avant son expiration, mais les événements manqués ne peuvent pas le faire. Actualisez après avoir réécouté.

`MCPServer` crée un bus et un gestionnaire pour vous. Publiez depuis un outil avec
`await ctx.notify_resource_updated(uri)` ou
`await ctx.notify_tools_changed()`. Passez `subscriptions=False` pour désactiver
`subscriptions/listen`.

Le tableau et le bus sont en mémoire : le redémarrage du sous-processus de l'exemple fait perdre ses
tâches. Utilisez un stockage applicatif persistant si vous devez récupérer l'état après un
redémarrage du serveur ; se reconnecter ne rend pas les données persistantes.

Un bus en mémoire n'atteint que les clients connectés au même processus. Si vous
exécutez plusieurs réplicas derrière un répartiteur de charge, passez `MCPServer` ou
`ListenHandler`, un `SubscriptionBus` reposant sur un service de publication-abonnement
partagé afin que chaque réplica reçoive tous les événements.

## Vérifier le comportement

Depuis [`solution/python`](solution/python/README.md), exécutez les 14 tests dans
`test_subscriptions.py`. Ils utilisent de vrais clients SDK et vérifient que :

- L'accusé de réception contient un ID d'abonnement et le filtre demandé.
- Un événement de mise à jour évince le tableau mis en cache, de sorte que la lecture suivante atteint le serveur.
- Sans abonnement, le tableau mis en cache reste obsolète jusqu'à l'expiration de son TTL
  ou jusqu'à son actualisation.
- Un événement atteint uniquement les flux dont le filtre lui correspond.
- Une fermeture normale termine la boucle sans erreur ; une deuxième écoute obtient un nouvel
  ID, et une nouvelle récupération renvoie la modification manquée.
- Un EOF de transport lève `SubscriptionLost`. Un nouveau client et un nouveau transport
  réécoutent avec un ID récent, actualisent le tableau toujours en cache, ne reçoivent aucun rejeu
  des événements manqués et reçoivent normalement les mises à jour suivantes.
- La progression de `import_tasks` contient le jeton de progression de l'appel et aucun
  ID d'abonnement, tandis que son événement de modification arrive sur le flux d'écoute.
- Une nouvelle tentative après une réponse perdue utilise un nouvel ID JSON-RPC. Avec une clé d'opération, le
  tableau contient une tâche et le réseau transporte une mise à jour. Sans clé, le
  tableau contient deux tâches et le réseau transporte deux mises à jour.
- Le vérificateur de traces rejette une mise à jour non corrélée, une progression contenant un
  ID d'abonnement et une requête qui déclare `2025-11-25`.
- `add_task` rejette un titre vide et une clé d'opération de moins de huit
  caractères ; `import_tasks` rejette un lot vide.
- Le client documenté affiche le résultat présenté plus haut, et sa trace stdio enregistrée
  passe la vérification.

## Ce que cela remplace

`subscriptions/listen` remplace `resources/subscribe`,
`resources/unsubscribe` et le flux d'événements autonome HTTP GET. En HTTP,
chaque requête d'écoute obtient son propre flux de réponse, et le client annule en le
fermant. Sur une connexion ayant négocié une version antérieure du protocole, le
SDK Python lève `ListenNotSupportedError` et vous renvoie vers l'ancienne
API `subscribe_resource()`. Consultez le
[journal des modifications du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
et [ce qui a changé le 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Provenance des sources

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, et
  `src/mcp/server/mcpserver/context.py`.
- Le scénario de perte de transport utilise
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Spécification des abonnements](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Revenir au [parcours d’apprentissage du module](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->