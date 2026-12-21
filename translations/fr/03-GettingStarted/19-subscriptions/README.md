# Abonnements et événements de changement

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Apprenez à être informé des changements au lieu de les rechercher périodiquement. Un client ouvre un
`subscriptions/listen` flux, indique les changements qui l’intéressent et récupère à nouveau les
données uniquement lorsque le serveur signale un changement. Vous apprendrez aussi quoi faire lorsque le
flux se termine, car les événements manqués ne sont jamais rejoués.

Voyez un abonnement comme une notification de livraison. Vous ne vérifiez pas sans cesse
votre pas de porte. Vous attendez le message, puis allez chercher le colis. Si votre
téléphone était éteint, vous vérifiez votre pas de porte une fois qu’il est rallumé.

## Objectifs d’apprentissage

- Ouvrir un `subscriptions/listen` flux avec un filtre de notification.
- Vérifier le filtre confirmé et l’ID d’abonnement.
- Récupérer à nouveau une ressource lorsqu’un `ResourceUpdated` événement arrive, et comprendre pourquoi
  le SDK évince d’abord la copie mise en cache.
- Distinguer une fermeture normale d’un flux interrompu.
- Écouter à nouveau et récupérer les données après toute fin de flux.
- Distinguer le flux d’écoute d’un appel distinct qui signale la progression,
  à l’aide d’une trace enregistrée sur le fil.
- Réessayer une écriture dont la réponse a été perdue sans l’appliquer deux fois, à l’aide d’une
  clé d’opération au niveau de l’application.

## Prérequis

Terminez [la leçon sur le client](../02-client/README.md) et
[les requêtes sans état](../17-stateless-core/README.md). Le
[atelier sur la mise en cache](../../04-PracticalImplementation/caching/README.md) explique
`ttlMs` et `cache_mode`, utilisés dans cette leçon.

| Langage | Environnement d’exécution | SDK épinglé | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solution Python](solution/python/README.md) |

Aucune ressource cloud ni aucun identifiant de modèle ne sont nécessaires. L’atelier utilise uniquement le transport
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

Le client choisit les événements souhaités à l’aide de ces champs de filtre. Ils sont tous
facultatifs ; si l’un d’eux est omis, l’événement correspondant ne sera pas reçu.

| Champ de filtre | Événement reçu par le client |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` pour les URI indiqués |

La [spécification des abonnements](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
établit les règles suivantes :

- Le serveur **ne doit pas** envoyer un type de notification que le client n’a pas demandé.
- Le serveur **doit** envoyer `notifications/subscriptions/acknowledged` d’abord.
  Son filtre est le sous-ensemble que le serveur accepte d’honorer. Le client **devrait**
  le comparer à celui qu’il a demandé.
- Chaque message sur le flux contient
  `io.modelcontextprotocol/subscriptionId` dans `_meta`. Sa valeur est l’ID JSON-RPC de la
  requête. Sur stdio, les clients `subscriptions/listen` doivent
  **l’utiliser pour associer les notifications à leur abonnement.** Un client
- peut **maintenir plusieurs abonnements à la fois.** Un serveur qui met lui-même fin à un abonnement
- devrait **répondre à la** requête d’origine par un
  `subscriptions/listen` résultat. Il s’agit d’une fermeture `complete` normale.
  Sur stdio, après une reconnexion, le client
- doit **renvoyer** la requête. Le serveur ne conserve aucun état d’abonnement.
  `subscriptions/listen` Exécuter l’atelier

## Suivez le

README de la solution Python [. Le client](solution/python/README.md)démarre le serveur en tant que sous-processus, puis :
Lit le tableau vide.

1. Écoute les mises à jour de
2. Ajoute une tâche, attend l’événement, puis relit le tableau. `board://tasks`.
3. Appelle
4. avec un rappel de progression tandis que le flux d’écoute reste `import_tasks` ouvert. La progression arrive avec l’appel ; un événement de changement arrive sur le
   flux d’écoute.
   Appelle
5. , ce qui amène le serveur à fermer normalement chaque `drain_subscriptions`flux ouvert, comme cela pourrait arriver lors d’un déploiement.
   Ajoute une autre tâche pendant que personne n’écoute.
6. Écoute à nouveau, puis lit deux fois le tableau : une fois depuis son cache et une fois
7. avec
   Sortie attendue, espaces superflus supprimés. Le `cache_mode="refresh"`.

d’un tableau correspond à son nombre de `revision` tâches :
Sortie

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

| Ce que cela montre | Le serveur a accepté l’ensemble du filtre. Comparez-le à votre requête. |
| --- | --- |
| `honored` | Le |
| `board_after_event` | du tableau est de 60 secondes, et pourtant la lecture a renvoyé des données à jour. Le SDK a évincé le tableau mis en cache avant de vous transmettre l’événement. `ttlMs` paires provenant de |
| `import_progress` | `[done, total]` . Elles appartiennent à `notifications/progress`l’appel, pas à l’abonnement. `import_tasks` Le lot a produit un événement de changement sur le flux d’écoute. |
| `import_event` | La boucle s’est terminée sans erreur : le serveur a donc fermé volontairement le flux. |
| `first_stream_end` | La quatrième tâche a été ajoutée pendant que personne n’écoutait. Aucun événement n’est arrivé ; le cache contient donc toujours la révision 3. |
| `cached_board_revision` | Récupérer à nouveau les données après avoir repris l’écoute renvoie le changement manqué. |
| `refetched_board` | Distinguer le flux d’écoute du flux d’appel |

## Un abonnement et un appel qui signale la progression sont des requêtes distinctes, et chacune

a ses propres messages. Ne les confondez pas :
Vous voulez savoir

| Demandez avec | Les messages contiennent | « Indiquez-moi quand le tableau change » |
| --- | --- | --- |
| , égal à l’ID de la requête d’écoute | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`« Indiquez-moi l’avancement de cette requête » |
| Toute requête avec | , égal au jeton envoyé par cette requête `_meta.progressToken` | `params.progressToken`Enregistrez le trafic réel pour le constater. |

exécute le serveur derrière `--record` , un proxy stdio qui
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py)écrit un objet JSON par message :
Cet extrait d’une exécution enregistrée montre les deux flux entrelacés sur une seule

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

connexion stdio, condensés à raison d’une ligne par message :
Le vérificateur rejette la trace si une requête autre que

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

ne comporte pas de `server/discover` version du protocole
, si l’accusé de réception ne contient pas d’ID d’abonnement, si `2026-07-28`une mise à jour n’est pas associée à la requête d’écoute, si l’appel qui signale la progression réutilise l’ID d’écoute, si la progression contient un ID d’abonnement ou si l’appel ne renvoie jamais de résultat. La dernière ligne d’une trace complète est souvent une erreur pour la requête
ouverte
: le client a fermé
la connexion sans avoir d’abord terminé cette écoute.
L’enregistreur fonctionne avec n’importe quel langage. Placez-le devant la commande du serveur `listen-2` lancée par votre client : `-32000 Connection closed`Réessayer une écriture perdue sans la dupliquer
Les transports 2026-07-28 ne reprennent pas une réponse perdue. Si une réponse n’

arrive
pas, le client ne peut que renvoyer la requête, et une nouvelle tentative constitue une

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## nouvelle

requête avec un nouvel ID JSON-RPC
Le protocole ne peut pas indiquer au client si la première tentative **a déjà été exécutée. Pour une lecture, cela ne pose pas de problème. Pour une écriture, la modification peut être
appliquée deux fois.**. accepte un
facultatif de 8 à 128 caractères. Le
client crée une clé pour chaque modification prévue et envoie la même clé à

`add_task` chaque nouvelle tentative de cette modification. Le serveur enregistre le résultat pour chaque clé. Une `operation_key` répétition renvoie
et n’effectue pas de nouvelle écriture ni de nouvelle
publication.
Les tests simulent une réponse perdue : le relais d’enregistrement abandonne la première `Already applied: <original message>` réponse, si bien que le client expire au bout d’une seconde avec
, et le SDK envoie

. L’écriture a déjà eu lieu. Le client réessaie alors :
`add_task` Nouvelle tentative
`MCPError(-32001, "Request 'tools/call' timed out")`État ultérieur du tableau
`notifications/cancelled`Mises à jour sur le fil

| Réponse de la nouvelle tentative | Avec | Sans clé | Le SDK Python fusionne les événements identiques que vous n’avez pas encore lus ; le |
| --- | --- | --- | --- |
| flux d’écoute a donc fourni un seul événement lors des `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| deux | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> exécutions, bien que le serveur en ait envoyé deux
> sans clé. Considérez un événement comme un signal invitant à récupérer à nouveau les données, et non comme un journal des modifications. **Comptez les changements à partir des données ou du trafic sur le fil, jamais à partir des événements fournis.** Il s’agit de pratiques d’ingénierie, et non de règles du protocole :
> Réessayez après les délais d’attente et les interruptions de connexion avec la même clé. Ne réessayez pas silencieusement les échecs d’authentification ou d’autorisation. Un résultat d’outil avec
> signifie que l’appel a été exécuté ; ne le réessayez pas aveuglément.

L’annulation est une demande, pas une garantie. Le serveur peut terminer l’écriture

- avant de recevoir
  Ce tableau n’a qu’un seul utilisateur ; ses clés s’appliquent donc à tout le tableau. Un vrai service associe les clés à l’appelant et à l’outil, les fait expirer après une période de rétention et stocke chaque clé dans la même transaction que l’écriture.
  `isError: true` Gérer toutes les façons dont un flux peut se terminer
- Les événements ne sont jamais rejoués ; quelle que soit la fin du flux, la récupération est donc identique : reprendre l’écoute, puis récupérer à nouveau tout ce dont vous dépendez, en contournant la copie en cache. La seule différence concerne la façon dont vous apprenez que le flux est terminé.
  Fin du flux `notifications/cancelled`.
- Comportement du SDK Python
  Votre action
  Fermeture normale : le serveur envoie un

## résultat

La
boucle se termine normalement
Reprenez l’écoute lorsque vous êtes prêt, puis récupérez à nouveau les données

| Flux interrompu : la connexion échoue sans résultat | La boucle déclenche une exception | Reconnectez-vous si nécessaire, reprenez l’écoute, puis récupérez à nouveau les données |
| --- | --- | --- |
| Votre code quitte le bloc `complete` Le SDK annule la | requête `async for` Aucune, sauf si vous avez encore besoin des événements | Plus de 1 024 événements non lus |
| Le SDK termine le flux en le déclarant perdu et déclenche une exception | Lisez les événements rapidement ; reprenez l’écoute et récupérez à nouveau les données `SubscriptionLost` | N’appelez pas |
| à répétition depuis un client déconnecté. Le `async with` test de connexion interrompue | illustre `subscriptions/listen` la séquence de récupération : | Observez |
| la fermeture de la sortie de transport du serveur sans | résultat final. `SubscriptionLost` | Quittez les anciens contextes d’abonnement et de client afin que leurs tâches soient nettoyées. |

Ouvrez un `listen()` nouveau transport et un nouveau client
[Un cache de réponses partagé peut toujours contenir un tableau d’apparence récente mais obsolète ; la reconnexion ne le rend pas actuel.](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) Renvoyez
la requête et vérifiez le nouvel accusé de réception et le filtre.

1. Relisez le tableau avec `SubscriptionLost` pour rapprocher les changements manqués.
   Traitez normalement les événements suivants. Le SDK évince l’entrée correspondante avant de vous transmettre chaque événement ; ces lectures n’ont donc pas besoin de `subscriptions/listen` Le test conserve le tableau en mémoire tout en remplaçant la connexion. Il ferme un transport de flux mémoire du SDK pour produire EOF, plutôt que d’injecter
2. ou d’appeler l’outil de fermeture normale sur le premier flux.
3. Il effectue ensuite un changement pendant la déconnexion, prouve qu’aucun événement manqué n’est rejoué et reçoit une nouvelle mise à jour après la récupération. Il s’agit d’un test déterministe de perte de transport, et non d’un test de défaillance TCP ou de redémarrage d’un sous-processus. **Une boucle de récupération en production devrait signaler la déconnexion, appliquer un délai d’attente exponentiel borné avec une variation aléatoire et respecter l’annulation. Ne réessayez pas silencieusement les échecs d’authentification ou d’autorisation. Revérifiez le contexte d’autorisation avant de réutiliser**. un cache partagé ; le
   cloisonnement du cache
4. reste également applicable après une reconnexion. `subscriptions/listen` Récupérez à nouveau les données
5. après `cache_mode="refresh"` la confirmation du nouveau flux, pas avant. Sinon, un changement effectué entre votre nouvelle lecture et la confirmation pourrait être manqué.
6. Comprendre le serveur
   utilise le niveau bas `refresh`.

afin de pouvoir
conserver une référence à son gestionnaire d’écoute :
`SubscriptionLost` transporte les événements au sein d’un même processus.
publie
sur celui-ci après avoir modifié le
tableau.

sert
. Il envoie l’accusé de réception, filtre les événements pour chaque flux et associe à chaque trame l’ID d’abonnement.
appelle sa
méthode, qui [lance une fermeture normale de tous les flux sans attendre qu’ils se terminent.](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
.

> [!TIP]
> . *.* .
> .

## .

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) . `Server` .
.

- `InMemorySubscriptionBus` . `add_task`
  . `ResourceUpdated(uri="board://tasks")` .
  .
- `ListenHandler(bus)` . `subscriptions/listen`.
  .
  . `drain_subscriptions` . `close()` .
  .
- Le résultat du tableau comporte `ttlMs: 60000`les événements de mise à jour livrés évincant la
  copie du client avant expiration, mais les événements manqués ne le peuvent pas. Actualisez après vous être réabonné.

`MCPServer` crée un bus et un gestionnaire pour vous. Publiez depuis un outil avec
`await ctx.notify_resource_updated(uri)` ou
`await ctx.notify_tools_changed()`. Passez `subscriptions=False` pour
`subscriptions/listen` désactiver.

Le tableau et le bus sont en mémoire : le redémarrage du sous-processus de l’exemple fait perdre ses
tâches. Utilisez un stockage applicatif persistant si vous devez récupérer l’état après un
redémarrage du serveur ; se reconnecter ne rend pas les données persistantes.

Un bus en mémoire ne touche que les clients connectés au même processus. Si vous
exécutez plusieurs réplicas derrière un équilibreur de charge, transmettez `MCPServer` ou
`ListenHandler` un `SubscriptionBus` adossé à un service partagé de publication-abonnement
afin que chaque réplica voie tous les événements.

## Vérifier le comportement

Depuis [`solution/python`](solution/python/README.md), exécutez les 14 tests dans
`test_subscriptions.py`. Ils utilisent de véritables clients SDK et vérifient que :

- L’accusé de réception contient un ID d’abonnement et le filtre demandé.
- Un événement de mise à jour évince le tableau mis en cache, de sorte que la lecture suivante interroge le serveur.
- Sans abonnement, le tableau mis en cache reste obsolète jusqu’à l’expiration de son TTL
  ou jusqu’à son actualisation.
- Un événement n’atteint que les flux dont le filtre lui correspond.
- Une fermeture normale met fin à la boucle sans erreur ; une seconde écoute obtient un nouvel
  ID, et une nouvelle récupération renvoie la modification manquée.
- Une fin de flux de transport déclenche `SubscriptionLost`. Un nouveau client et un nouveau transport
  se réabonnent avec un nouvel ID, actualisent le tableau toujours en cache, ne reçoivent aucune rediffusion
  des événements manqués, puis reçoivent normalement les mises à jour suivantes.
- La progression provenant de `import_tasks` transporte le jeton de progression de l’appel et aucun
  ID d’abonnement, tandis que son événement de modification arrive sur le flux d’écoute.
- Une nouvelle tentative après une réponse perdue utilise un nouvel ID JSON-RPC. Avec une clé d’opération, le
  tableau contient une tâche et le protocole transporte une mise à jour. Sans clé, le
  tableau contient deux tâches et le protocole transporte deux mises à jour.
- Le vérificateur de trace rejette une mise à jour sans corrélation, une progression qui transporte un
  ID d’abonnement, ainsi qu’une requête qui déclare `2025-11-25`.
- `add_task` rejette un titre vide et une clé d’opération de moins de huit
  caractères ; `import_tasks` rejette un lot vide.
- Le client documenté affiche le résultat présenté plus haut, et sa trace
  stdio enregistrée passe la vérification.

## Ce que cela remplace

`subscriptions/listen` remplace `resources/subscribe`,
`resources/unsubscribe`, ainsi que le flux d’événements HTTP GET autonome. En HTTP,
chaque requête d’écoute obtient son propre flux de réponse, et le client l’annule en
le fermant. Sur une connexion ayant négocié une version antérieure du protocole, le
SDK Python déclenche `ListenNotSupportedError` et vous renvoie vers l’ancienne
`subscribe_resource()` API. Consultez le
[journal des modifications du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
et [les changements du 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Provenance des sources

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, et
  `src/mcp/server/mcpserver/context.py`.
- Le scénario de perte de transport utilise
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [la spécification des abonnements](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Retourner au [parcours d’apprentissage du module](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->