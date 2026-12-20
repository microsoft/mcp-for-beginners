# Traiter des données en temps réel via MCP

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Les exemples exécutables utilisent Python **3.13.17** et `mcp` **2.3.0** depuis
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Étape 5 · Avancé · Durée estimée : 60 à 120 minutes**, hors configuration, téléchargements
et provisionnement cloud. Terminez [le module 09](../../09-CaseStudy/README.md)
et préparez l’ [environnement de test local](../README.md#run-and-validate).
Un broker est un service qui reçoit et distribue des événements entre applications.
Une souscription Pulsar définit la façon dont les consommateurs se partagent les messages et en accusent réception.
Les événements envoyés par le serveur (SSE) permettent à un serveur d’envoyer des événements via HTTP.

## Objectifs pédagogiques

- Distinguer le flux de données du broker du flux de réponse MCP.
- Traiter un lot d’événements limité avec une progression propre à la requête.
- Appliquer des politiques de contre-pression, d’annulation, d’ordre et de rejeu.
- Choisir entre un handle de tâche, une souscription et la progression d’une requête, et
  récupérer après l’échec de chacun.
- Concevoir une intégration Kafka/Pulsar derrière un point de terminaison MCP interopérable.

## Exécuter l’exemple

Commencez par `stream_observations` dans
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Il traite de 1 à 10
observations synthétiques, signale la progression après chacune et renvoie un
résultat structuré final. Les valeurs synthétiques sont des données de test
explicites, et non une solution de repli en production en cas de défaillance du broker.

À partir de `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Le test appelle le serveur via le SDK officiel, vérifie l’ordre des observations et les
trois mises à jour de progression, puis vérifie le résultat final `resultType: "complete"`.
Dans la sortie du client, cherchez un résultat contenant trois observations avec des
valeurs de séquence `0`, `1`, et `2`. Si l’importation Python échoue, activez l’
environnement à partir de la [configuration du module](../README.md#run-and-validate).
L’ [adaptateur de file d’attente](../../../../05-AdvancedTopics/samples/queue_transport.py) montre des files d’attente bornées à
un message et un nettoyage déterministe du transport.

## Trois flux différents

| Flux | Objectif | Durée de vie |
| --- | --- | --- |
| Sujet du broker | Événements durables et points de contrôle | Indépendant de MCP |
| Réponse d’outil/Progression | Signaler le travail effectué pour une opération | Cette requête |
| `subscriptions/listen` | Notifications de changement activées explicitement | Un flux POST |

N’envoyez pas de télémétrie arbitraire sous forme de notifications de modification de ressources MCP et ne laissez pas
une requête d’outil ouverte indéfiniment pour en faire une souscription générique à un broker. Exposez des
requêtes limitées, des instantanés ou des handles de curseur générés par le serveur, adaptés à
l’application. Les handles doivent expirer, pouvoir être révoqués et être autorisés à chaque utilisation.

MCP ne comporte ni initialisation à l’échelle de la connexion ni session de protocole. Un flux de
réponse interrompu perd la requête en cours ; le transport HTTP Streamable actuel ne reprend pas
à l’aide des identifiants d’événement SSE ni de `Last-Event-ID`. Un curseur applicatif peut
permettre un rejeu délibéré, mais il ne permet pas de reprendre le transport.

## Redemande-moi plus tard, dis-moi quand ça change, ou dis-moi comment ça avance

Quand un client ne peut pas simplement attendre une réponse, il pose l’une de trois
questions. MCP 2026-07-28 répond à chacune par un mécanisme différent, et chacun
échoue différemment. Choisissez en fonction de la question posée, et non du mot
« flux » :

| Modèle | Mécanisme MCP | Flux utilisé | Qui le démarre | Conséquence d’un échec | Action suivante du client | Atelier |
| --- | --- | --- | --- | --- | --- | --- |
| **Redemande-moi plus tard** | L’extension Tasks, `io.modelcontextprotocol/tasks`. Il s’agit d’une extension bêta à laquelle vous devez adhérer, et non du protocole de base. Un appel renvoie un handle de tâche ; vous utilisez ensuite `tasks/get`, `tasks/update`, et `tasks/cancel`. | Aucun flux n’est maintenu ouvert. Chaque interrogation est une requête courte avec sa propre réponse. | Le client déclare l’extension. Le serveur décide, pour chaque requête, s’il renvoie un handle. | La `tasks/get` d’un autre appelant renvoie `-32602`. Un `tasks/cancel` est acquitté alors que la tâche est toujours `working`. | Conservez l’identifiant de tâche dans un stockage durable et interrogez-la à `pollIntervalMs` jusqu’à ce que la tâche atteigne un état terminal. | [Atelier sur les tâches](../mcp-tasks/README.md#run-the-lab) |
| **Dis-moi quand le catalogue change** | Le protocole de base `subscriptions/listen`, avec des filtres comme `toolsListChanged` ou `resourceSubscriptions`, un accusé de réception et des notifications étiquetées avec l’identifiant de souscription. | Le flux de réponse longue durée propre à la requête d’écoute. | Le client, en indiquant les types de notification qu’il souhaite recevoir. | Le flux se termine sans `subscriptions/listen` résultat. Un changement survenu pendant l’interruption n’est pas rejoué. | Relancez l’écoute avec un nouvel identifiant de requête, attendez le nouvel accusé de réception, puis relisez les données dont vous dépendez. | [Atelier sur les souscriptions](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Dis-moi comment cette requête avance** | Le protocole de base `notifications/progress`, associé au `progressToken` que la requête a envoyé dans `_meta`. | Le flux de réponse de cette seule requête. | un `progressToken`. Le serveur décide s’il en fait état. | La réponse est perdue après une progression de 2 sur 2. Rien ne reprend le flux ni ne renvoie la réponse. | Relisez pour connaître le résultat ou envoyez une nouvelle requête avec un nouvel identifiant de requête. Pour une écriture, envoyez une clé d’opération. | [Atelier sur les souscriptions, flux d’appel](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Vous pouvez les utiliser ensemble. L’atelier sur les souscriptions maintient un flux d’écoute ouvert
pendant qu’il appelle un outil qui signale sa progression, et le client distingue les deux
grâce à `subscriptionId` et `progressToken`.

### Capturer et vérifier les traces

Chaque trace d’échec ci-dessous provient d’une exécution réelle du code serveur des ateliers,
et non d’un exemple rédigé à la main. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) exécute
chaque scénario dans un processus Python distinct, enregistre chaque message et injecte
un échec. Depuis `05-AdvancedTopics/mcp-realtimestreaming/traces`, exécutez :

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` réexécute les deux ateliers et compare une nouvelle capture aux
données de test. Le script affiche `Checked 3 fixtures: a fresh capture of each lab matches.`
Exécutez le script sans `--check` pour réécrire les données de test après une modification d’un atelier.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) ne lit que les données de test enregistrées, il
n’a pas besoin du réseau. Il se termine par `Ran 19 tests` et `OK`, et chaque test est
nommé d’après l’affirmation qu’il vérifie, par exemple
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Chaque extrait est condensé sur une ligne par message :

- `->` désigne un message du client vers le serveur, `<-` un message du serveur vers le client, et `XX` un
  message serveur que le relais de test a abandonné.
- `#` Les lignes indiquent ce que l’application cliente a vu, ou une étape exécutée par l’atelier.
- Les extraits omettent `jsonrpc`, la `_meta` (version du protocole,
  les informations et capacités du client), les indications de cache, les TTL, les horodatages des tâches,
  `isError: false`, le contenu `type`, ainsi que le `uri` et le `mimeType` d’une ressource dans
  les résultats de lecture. Ils omettent aussi les échanges `server/discover` et `tools/list`
  . Ils conservent `progressToken` et l’identifiant de souscription. Les données de test
  contiennent tous les messages, et `test_readme_excerpts_come_from_the_fixtures`
  vérifie chaque ligne d’extrait par rapport à celles-ci.

### Trace d’échec : redemande-moi plus tard

Source : [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
capturé depuis l’ [atelier Python sur les tâches](../mcp-tasks/solution/python/README.md)
via HTTP Streamable en mémoire. Chaque paire `->` et `<-` constitue un POST et sa réponse
HTTP. Alice et Bob sont des clients distincts avec leurs propres jetons bearer,
si bien que chacun commence à l’identifiant de requête 1. Le `server/discover`. `<taskId>`
remplace l’identifiant de tâche aléatoire, et la donnée de test n’enregistre jamais l’en-tête `Authorization`
.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**Ce que cela montre:** un handle de tâche n’est pas un justificatif d’accès, et un accusé de réception d’annulation
ne signifie pas que le travail est terminé. Bob se voit refuser l’accès, et la tâche d’Alice
reste `working` jusqu’à ce qu’une interrogation ultérieure indique `cancelled`.

Dans une réponse `tasks/get` , `resultType: "complete"` décrit la réponse elle-même,
et `status` décrit la tâche. Ces règles proviennent de la
[spécification Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Annulation de tâche](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  « En cas de réussite, le serveur **DOIT** accuser réception de la demande avec un résultat
  vide. » L’état observable de la tâche "**PEUT** rester `working` (ou correspondre à un autre
  état non terminal) après l’accusé de réception. » « L’annulation est
  **coopérative**: La demande signale l’intention, et le serveur décide s’il doit y donner suite
  et à quel moment. »
- [Considérations de sécurité](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  « Les serveurs **DOIVENT** effectuer des vérifications d’authentification et d’autorisation pour chaque requête
  liée à une tâche afin de s’assurer que le client est autorisé à accéder à cette
  tâche. »
- [Interrogation des tâches](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  « Les clients **DEVRAIENT** conserver les identifiants de tâche dans un stockage durable afin de pouvoir reprendre les interrogations
  après un plantage ou un redémarrage. »

Pour une tâche « invalide ou inexistante `taskId`», les
[erreurs de protocole](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
indiquent : « Les serveurs **DOIVENT** renvoyer cette erreur pour `tasks/get`», ce qui signifie `-32602`. La
spécification ne définit pas d’erreur pour la tâche d’un autre appelant. Renvoyer la même
`-32602` erreur est la
[pratique](../mcp-tasks/README.md#practice-in-this-lab)de l’atelier, afin qu’un appelant ne puisse pas
savoir si la tâche d’un autre existe. La spécification permet également au client d’arrêter
les interrogations dès qu’il appelle `tasks/cancel`. Si le résultat est important pour vous, continuez à
interroger : le travail peut encore se terminer par `completed`.

### Trace d’échec : dis-moi quand le catalogue change

Source :
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
capturé depuis l’ [atelier sur les souscriptions](../../03-GettingStarted/19-subscriptions/README.md)
via les flux en mémoire du SDK officiel, qui transportent les mêmes messages que
stdio. `A`, `writer`, et `B` sont trois connexions clientes à un même serveur et
un même tableau. Les identifiants de requête sont ceux du SDK, et rien n’est masqué.

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Ce que cela montre:** le nouveau flux d’écoute reçoit un nouvel identifiant et un nouvel
accusé de réception, mais pas le changement manqué. Le client ne découvre
`Missed during disconnect` ce changement qu’en relisant le tableau, qui est passé de la
révision 0 à la révision 1.

Ces règles proviennent de la page
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Accusé de réception](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  « Le serveur **DOIT** envoyer `notifications/subscriptions/acknowledged` comme premier message contenant l’identifiant de souscription dans
  sous `_meta` »
  `io.modelcontextprotocol/subscriptionId`".
- [Fermeture normale](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  Un transport qui se ferme sans le résultat de fin « indique une déconnexion inattendue, que le client
  PEUT **considérer comme un déclencheur de** reconnexion. » Sur stdio, « le client
  DOIT **renvoyer** pour `subscriptions/listen` rétablir ses souscriptions — le serveur ne conserve aucun état de souscription
  entre les reconnexions. »
  »

Rien sur le nouveau flux ne renvoie le changement manqué ; relire après
le nouvel accusé de réception permet donc au client de rattraper son retard. L’atelier s’abonne aux mises à jour d’une seule
ressource. Les `toolsListChanged`, `promptsListChanged`, et
`resourcesListChanged` filtres utilisent le même flux d’écoute, le même accusé de réception et la même
procédure de récupération, mais cette trace ne les met pas à l’épreuve.

### Trace d’échec : dis-moi comment cette requête avance

Source : [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
capturé depuis les outils `import_tasks` et `add_task` de l’atelier sur les souscriptions via
les mêmes flux en mémoire. La connexion `C` a déjà un flux d’écoute
`listen-1` ouvert. Le relais abandonne deux réponses : le résultat `import_tasks` après
les deux notifications de progression, ainsi que la réponse à une requête `add_task`avec clé. Le délai d’expiration d’une seconde du SDK
signale alors `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Ce que cela montre:** la progression a atteint 2 sur 2, mais la réponse n’est jamais arrivée, donc
La progression indiquait au client que le travail avançait, et non comment il s'était terminé. Le client
découvre le résultat de l'importation en le lisant, et réessaie l'écriture dans une nouvelle requête
(ID 4, et non 3) avec la même clé d'opération, que le serveur ne traite pas
deux fois.

Ces règles proviennent de la spécification :

- [Journal des modifications, changement majeur 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  « Les notifications liées à une requête, telles que `notifications/progress` et
  `notifications/message` continuent de circuler sur le flux de réponse de la
  requête à laquelle elles se rapportent, et non sur le `subscriptions/listen` flux. »
- [Journal des modifications, changement majeur 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  « La rupture d'un flux de réponse entraîne la perte de la requête en cours ; les clients **DOIVENT**
  la renvoyer comme une nouvelle requête avec un nouvel ID de requête. »
- [Progression](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  « Les notifications de progression **DOIVENT** cesser après la fin de la requête. »
- [Annulation](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  sur stdio, « Le client **DOIT** envoyer une `notifications/cancelled`
  notification faisant référence à l'ID de requête. » Sur Streamable HTTP, « La fermeture du
  flux de réponse SSE est le signal d'annulation. »

Sur ces flux en mémoire, comme sur stdio, la mise à jour d'écoute et la progression
partagent un canal ; `subscriptionId` et `progressToken` les maintiennent séparés. Sur
sur Streamable HTTP, la progression circulerait sur le flux SSE de réponse propre à la requête `tools/call` elle-même
flux de réponse `-32001` est le code de délai d'expiration du SDK Python, et non une erreur de spécification :
le journal des modifications laisse `-32000` à `-32019` défini par l'implémentation. L'argument
`operation_key` relève de la pratique d'ingénierie du labo, et non d'une fonctionnalité du protocole
voir [les modules complémentaires de fiabilité](../../08-BestPractices/reliability-sidecars/README.md).

## Connecter Kafka ou Pulsar derrière un outil

Gardez le serveur MCP standard comme interface publique et utilisez un consommateur
sujet/autorisation des partitions,
propriété du groupe de consommateurs, validation des offsets et gestion des doublons. Pour Pulsar,
définissez le type d'abonnement, les accusés de réception, les accusés de réception négatifs et la
politique de remise en livraison. N'utilisez pas un sujet ou un abonnement fourni par le modèle pour contourner
une liste d'autorisation.

Limitez les files d'attente internes et appliquez une contre-pression plutôt que d'utiliser une mémoire sans limite.
Propagez les échéances et les annulations, et fermez les consommateurs lors du nettoyage du cycle de vie.
Distinguez l'accusé de réception de la réception du traitement réussi.
N'enregistrez un point de contrôle sûr qu'une fois l'invariant de votre application satisfait.
Ni MCP ni un courtier ne garantissent automatiquement l'exécution exactement une fois d'un effet de bord.

Pour l'IoT, utilisez l'heure de l'événement et tolérez les relevés tardifs. Pour les décisions financières ou opérationnelles,
n'assimilez pas faible latence et exactitude ; définissez des politiques pour les données obsolètes et
les traitements de rejeu/et de remplissage rétroactif
et protégez les quotas partagés.

## Limites des tests et des éléments de preuve

Remplacez le producteur d'observations synthétiques par un courtier que vous contrôlez, tout en conservant
l'interface d'outil à capacité limitée. Testez les événements en double et dans le désordre, les pannes de consommateur,
l'expiration d'un curseur, l'annulation et une file d'attente interne pleine. Mesurez
l'ancienneté des événements de bout en bout ainsi que la latence des requêtes.

L'exemple local teste la frontière MCP ; il ne démontre pas une connectivité
Kafka/Pulsar, une relecture persistante, un déploiement dans le cloud, le débit ou une
plateforme complète de traitement des événements. Testez ces aspects avec des courtiers provisionnés.

Les traces de défaillance utilisent des transports en mémoire et une horloge fictive. Elles ne montrent pas
une véritable coupure réseau, l'interruption à mi-parcours d'un flux de réponse Streamable HTTP
ou le labo C# Tasks

## Vérification et récapitulatif

Le flux de progression d'un appel d'outil est-il un abonnement durable à un courtier ?
Non. Il appartient à cette requête ; la relecture durable et les points de contrôle relèvent séparément
de l'application et du courtier. L'exemple local traite un lot synthétique
à capacité limitée, et non des événements en direct.

Un serveur a accusé réception de votre `tasks/cancel`. Le travail est-il terminé ? Pas
nécessairement. L'annulation étant coopérative, continuez à interroger si le résultat
vous importe. Et si votre flux d'écoute s'interrompt, relancez l'écoute et relisez : le nouveau
flux ne rejouera pas ce que vous avez manqué.

## Et ensuite

**Précédent:** [recherche sur le Web](../web-search-mcp/README.md) ·
**Suivant:** [recherche sur le Web en temps réel](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->