# Traiter des données en temps réel avec MCP

> Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Les exemples exécutables utilisent Python **3.13.17** et `mcp` **2.3.0** du fichier
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Étape 5 · Avancé · Durée estimée : 60 à 120 minutes**, hors configuration, téléchargements
et provisionnement cloud. Terminez le [module 09](../../09-CaseStudy/README.md)
et préparez l’ [environnement de test local](../README.md#run-and-validate).
Un broker est un service qui reçoit et distribue des événements entre applications.
Une souscription Pulsar définit la manière dont les consommateurs se partagent les messages et en accusent réception.
Les événements envoyés par le serveur (SSE) permettent à un serveur d’envoyer des événements via HTTP.

## Objectifs pédagogiques

- Distinguer le streaming de données du broker du streaming des réponses MCP.
- Traiter un lot fini d’événements avec une progression limitée à la requête.
- Appliquer des politiques de contre-pression, d’annulation, d’ordonnancement et de rejeu.
- Choisir entre un identifiant de tâche, une souscription et la progression d’une requête, et
  récupérer après une défaillance de chacun.
- Concevoir une intégration Kafka/Pulsar derrière un point de terminaison MCP interopérable.

## Exécuter l’exemple

Commencez par `stream_observations` dans
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Il traite de 1 à 10
observations synthétiques, signale la progression après chacune et renvoie un
résultat structuré final. Les valeurs synthétiques sont des données de test explicites, et non une
solution de repli en production en cas de défaillance du broker.

Depuis `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Le test effectue les appels via le SDK officiel, vérifie l’ordre des observations et les
trois mises à jour de progression, puis contrôle le `resultType: "complete"`.
Dans la sortie du client, recherchez un résultat contenant trois observations dont les
valeurs de séquence sont `0`, `1`, et `2`. Si l’import Python échoue, activez l’
environnement décrit dans la [configuration du module](../README.md#run-and-validate).
L’ [adaptateur de file d’attente](../../../../05-AdvancedTopics/samples/queue_transport.py) illustre des files bornées
à un message et un nettoyage déterministe du transport.

## Trois flux différents

| Flux | Objectif | Durée de vie |
| --- | --- | --- |
| Topic du broker | Événements et points de contrôle durables | Indépendante de MCP |
| Réponse d’outil/progression | Signaler l’avancement d’une opération | Celle de la requête |
| `subscriptions/listen` | Notifications de changement activées explicitement | Un flux POST |

N’envoyez pas de télémétrie arbitraire sous forme de notifications MCP de changement de ressource et ne gardez pas
une requête d’outil ouverte indéfiniment comme souscription générique à un broker. Exposez des
requêtes bornées, des instantanés ou des identifiants de curseur créés par le serveur et adaptés à l’
application. Les identifiants doivent expirer, être révocables et être autorisés à chaque utilisation.

MCP ne dispose ni d’une initialisation à l’échelle de la connexion ni d’une session de protocole. Un flux
de réponse interrompu perd sa requête en cours ; la version actuelle de Streamable HTTP ne
reprend pas le flux au moyen des ID d’événement SSE ni de `Last-Event-ID`. Un curseur d’application peut
permettre un rejeu délibéré, mais ce n’est pas une reprise du transport.

## Redemandez plus tard, prévenez-moi en cas de changement ou dites-moi où ça en est

Lorsqu’un client ne peut pas simplement attendre une réponse, il pose l’une de trois
questions. MCP 2026-07-28 répond à chacune par un mécanisme différent, et chacun
échoue différemment. Choisissez selon la question posée, et non d’après le mot
« streaming » :

| Modèle | Mécanisme MCP | Flux utilisé | Qui l’initie | Que se passe-t-il en cas d’échec | Que fait ensuite le client | Atelier |
| --- | --- | --- | --- | --- | --- | --- |
| **Redemandez plus tard** | L’extension Tasks, `io.modelcontextprotocol/tasks`. C’est une extension bêta à activer explicitement, qui ne fait pas partie du protocole de base. Un appel renvoie un identifiant de tâche ; vous utilisez ensuite `tasks/get`, `tasks/update`, et `tasks/cancel`. | Aucun flux maintenu ouvert. Chaque interrogation est une courte requête avec sa propre réponse. | Le client déclare l’extension. Le serveur décide, pour chaque requête, s’il renvoie un identifiant. | Un `tasks/get` d’un autre appelant reçoit `-32602`. Un `tasks/cancel` est confirmé alors que la tâche est encore `working`. | Conservez l’ID de tâche dans un stockage durable et interrogez à `pollIntervalMs` jusqu’à ce que la tâche atteigne un état terminal. | [Atelier Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Prévenez-moi quand le catalogue change** | Le mécanisme de base `subscriptions/listen`, avec des filtres tels que `toolsListChanged` ou `resourceSubscriptions`, un accusé de réception et des notifications portant l’ID de souscription. | Le flux de réponse de longue durée propre à la requête d’écoute. | Le client, en indiquant les types de notifications souhaités. | Le flux se termine sans résultat `subscriptions/listen` . Un changement effectué pendant son interruption n’est pas rejoué. | Relancez l’écoute avec un nouvel ID de requête, attendez le nouvel accusé de réception, puis relisez les données dont vous dépendez. | [Atelier Subscriptions](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Dites-moi où en est cette requête** | Le mécanisme de base `notifications/progress`, associé au `progressToken` que la requête a envoyé dans `_meta`. | Le flux de réponse de cette seule requête. | Le client, en envoyant un `progressToken`. Le serveur choisit s’il signale la progression. | La réponse est perdue après que la progression a atteint 2 sur 2. Rien ne reprend le flux ni ne renvoie la réponse. | Relisez les données pour connaître le résultat, ou envoyez une nouvelle requête avec un nouvel ID. Joignez une clé d’opération à toute écriture. | [Atelier Subscriptions, flux d’appel](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Vous pouvez les utiliser ensemble. L’atelier Subscriptions maintient un flux d’écoute ouvert
pendant qu’il appelle un outil qui signale sa progression, et le client distingue les deux
grâce à `subscriptionId` et `progressToken`.

### Capturer et vérifier les traces

Chaque trace d’échec ci-dessous provient d’une exécution réelle du code serveur des ateliers,
et non d’un exemple écrit à la main. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) exécute
chaque scénario dans un processus Python distinct, enregistre chaque message et injecte
une défaillance. Depuis `05-AdvancedTopics/mcp-realtimestreaming/traces`, exécutez :

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` réexécute les deux ateliers et compare une nouvelle capture aux données de test
enregistrées. Il affiche `Checked 3 fixtures: a fresh capture of each lab matches.`
Exécutez le script sans `--check` pour réécrire les données de test après une modification d’un atelier.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) ne lit que les données de test enregistrées ; il
n’a donc pas besoin du réseau. Il se termine par `Ran 19 tests` et `OK`, et chaque test est
nommé d’après l’affirmation qu’il vérifie, par exemple
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Chaque extrait est condensé à une ligne par message :

- `->` indique un message du client vers le serveur, `<-` un message du serveur vers le client, et `XX` un message du serveur
  que le relais de test a supprimé.
- `#` indiquent ce que l’application cliente a vu ou une étape effectuée par l’atelier.
- Les extraits omettent `jsonrpc`, le `_meta` (version du protocole,
  informations client et capacités)propre à chaque requête, les indications de cache, les TTL, les horodatages des tâches,
  `isError: false`, les `type`de contenu, ainsi que les `uri` et `mimeType` d’une ressource dans les
  résultats de lecture. Ils omettent également les échanges `server/discover` et `tools/list`
  . Ils conservent `progressToken` et l’ID de souscription. Les données de test
  contiennent tous les messages, et `test_readme_excerpts_come_from_the_fixtures`
  vérifie chaque ligne des extraits par rapport à celles-ci.

### Trace d’échec : redemandez plus tard

Source : [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
capturée depuis l’ [atelier Python Tasks](../mcp-tasks/solution/python/README.md)
sur Streamable HTTP en mémoire. Chaque paire `->` et `<-` correspond à un POST et à sa
réponse HTTP. Alice et Bob sont des clients distincts disposant chacun de leur propre jeton
bearer ; chacun commence donc à l’ID de requête 1 avec `server/discover`. `<taskId>`
remplace l’ID de tâche aléatoire, et les données de test n’enregistrent jamais l’en-tête `Authorization`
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

**Ce que montre la trace:** un identifiant de tâche n’est pas un justificatif d’identité et un accusé de réception d’
annulation ne signifie pas que le travail est terminé. Bob essuie un refus et la tâche d’Alice
reste `working` jusqu’à ce qu’une interrogation ultérieure indique `cancelled`.

Dans une réponse `tasks/get` , `resultType: "complete"` décrit la réponse elle-même,
et `status` décrit la tâche. Ces règles proviennent de la
[spécification Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Annulation d’une tâche](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  « En cas de succès, le serveur **DOIT** accuser réception de la requête avec un résultat
  vide. » L’état observable de la tâche "**PEUT** rester `working` (ou dans un
  autre état non terminal) après l’accusé de réception ». « L’annulation est
  **coopérative**: : la requête signale une intention, et le serveur décide
  s’il y donne suite et à quel moment. »
- [Considérations de sécurité](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  « Les serveurs **DOIVENT** effectuer des contrôles d’authentification et d’autorisation sur chaque
  requête liée à une tâche afin de s’assurer que le client est autorisé à accéder à
  une tâche. »
- [Interrogation des tâches](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  « Les clients **DEVRAIENT** conserver les ID de tâche dans un stockage durable afin que l’interrogation puisse
  reprendre après un plantage ou un redémarrage. »

Pour un « `taskId`invalide ou inexistant », la section
[erreurs de protocole](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
de la spécification indique que « les serveurs **DOIVENT** renvoyer cette erreur pour `tasks/get`», c’est-à-dire `-32602`. La
spécification ne définit pas d’erreur pour la tâche d’un autre appelant. Renvoyer ce même
`-32602` est la
[pratique](../mcp-tasks/README.md#practice-in-this-lab)de l’atelier, afin qu’un appelant ne puisse pas
savoir si la tâche d’un tiers existe. La spécification permet aussi à un client de cesser
les interrogations après avoir appelé `tasks/cancel`. Si le résultat vous importe, continuez à
interroger : le travail peut encore se terminer avec l’état `completed`.

### Trace d’échec : prévenez-moi quand le catalogue change

Source :
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
capturée depuis l’ [atelier Subscriptions](../../03-GettingStarted/19-subscriptions/README.md)
sur les flux en mémoire du SDK officiel, qui transportent les mêmes messages que
stdio. `A`, `writer`, et `B` sont trois connexions clientes à un serveur et à
un tableau. Les ID de requête sont ceux du SDK et rien n’est masqué.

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

**Ce que montre la trace:** le nouveau flux d’écoute reçoit un nouvel ID et un nouvel
accusé de réception, mais pas le changement qu’il a manqué. Le client ne découvre
`Missed during disconnect` qu’en relisant le tableau, qui est passé de
la révision 0 à la révision 1.

Ces règles proviennent de la page
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Accusé de réception](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  « Le serveur **DOIT** envoyer `notifications/subscriptions/acknowledged` comme
  premier message portant l’ID de souscription dans `_meta` sous
  `io.modelcontextprotocol/subscriptionId`".
- [Fermeture normale](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  un transport qui se ferme sans résultat d’achèvement « indique une
  déconnexion inattendue, que le client **PEUT** considérer comme un signal pour
  se reconnecter ». Sur stdio, « le client **DOIT** renvoyer `subscriptions/listen` pour
  rétablir ses souscriptions : le serveur ne conserve aucun état de souscription
  entre les reconnexions. »

Rien sur le nouveau flux ne renvoie le changement manqué ; le client se met donc à jour en relisant les données après
le nouvel accusé de réception. L’atelier souscrit aux mises à jour d’une
ressource. Les filtres `toolsListChanged`, `promptsListChanged`, et
`resourcesListChanged` utilisent les mêmes mécanismes de flux d’écoute, d’accusé de réception et de
récupération, mais cette trace ne les met pas en œuvre.

### Trace d’échec : dites-moi où en est cette requête

Source : [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
capturée depuis les outils `import_tasks` et `add_task` de l’atelier Subscriptions sur
les mêmes flux en mémoire. La connexion `C` a déjà le flux d’écoute
`listen-1` ouvert. Le relais supprime deux réponses : le résultat `import_tasks` après
les deux notifications de progression, et la réponse à un `add_task`avec clé. Le délai d’attente
d’une seconde du SDK signale alors `-32001`.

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

**Ce que montre la trace:** la progression a atteint 2 sur 2, mais la réponse n’est jamais arrivée, donc
La progression indiquait au client que le travail était en cours, pas comment il s'était terminé. Le client
apprend le résultat de l'importation en le lisant, et réessaie l'écriture comme une nouvelle requête
(ID 4, et non 3) avec la même clé d'opération, que le serveur n'applique pas
deux fois.

Ces règles proviennent de la spécification :

- [Journal des modifications, changement majeur 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  « Les notifications propres à une requête, telles que `notifications/progress` et
  `notifications/message` continuent de circuler sur le flux de réponse de la
  requête à laquelle elles se rapportent, et non sur le `subscriptions/listen` flux ».
- [Journal des modifications, changement majeur 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  « Un flux de réponse interrompu entraîne la perte de la requête en cours ; les clients **DOIVENT**
  la renvoyer comme une nouvelle requête avec un nouvel ID de requête ».
- [Progression](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  « Les notifications de progression **DOIVENT** cesser une fois la requête terminée ».
- [Annulation](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  sur stdio, « Le client **DOIT** envoyer une `notifications/cancelled`
  notification faisant référence à l'ID de la requête ». Avec Streamable HTTP, « La fermeture du
  flux de réponse SSE constitue le signal d'annulation ».

Sur ces flux en mémoire, comme sur stdio, la mise à jour d'écoute et la progression
partagent un même canal ; `subscriptionId` et `progressToken` gardez-les séparées. Avec
Streamable HTTP, la progression circulerait sur le flux SSE propre à la `tools/call` requête POST
de réponse. `-32001` correspond au code de délai d'attente du SDK Python, et non à une erreur de spécification :
le journal des modifications laisse `-32000` à `-32019` la discrétion de l'implémentation. L'argument
`operation_key` relève des pratiques d'ingénierie du laboratoire, et non du protocole ; voir les
modules auxiliaires de fiabilité [Connecter Kafka ou Pulsar derrière un outil](../../08-BestPractices/reliability-sidecars/README.md).

## Gardez le serveur MCP standard comme interface publique et utilisez un courtier

de messages en interne. Pour Kafka, définissez l'autorisation des topics
et de leurs partitions, la propriété des groupes de consommateurs, la validation des offsets,/et la gestion des doublons. Pour Pulsar,
définissez le type d'abonnement, les accusés de réception, les accusés de réception négatifs et
la politique de redélivrance. N'utilisez pas un topic ou un abonnement fourni par le modèle pour contourner
une liste d'autorisation.
Limitez les files d'attente internes et appliquez une contre-pression plutôt que d'utiliser une mémoire sans limites.

Propagez les délais et les annulations, et fermez les consommateurs lors du
nettoyage du cycle de vie. Distinguez l'accusé de réception de la réception du traitement réussi.
N'enregistrez un point de contrôle sûr qu'une fois l'invariant de votre application satisfait.
Ni MCP ni un courtier ne garantissent automatiquement qu'un effet secondaire ne sera exécuté qu'une seule fois.
Pour l'IoT, utilisez l'heure des événements et tolérez les mesures tardives. Pour les décisions financières ou opérationnelles,

ne confondez pas faible latence et exactitude ; définissez des politiques concernant les données périmées et
les événements hors séquence. Pour l'analytique, séparez les charges de travail de rejeu
et de retraitement/des requêtes interactives et protégez les quotas partagés.
Limites des tests et des éléments de preuve

## Remplacez le producteur d'observations synthétiques par un courtier que vous contrôlez, tout en conservant

l'interface d'outil à capacité limitée. Testez les événements en double et hors séquence, les défaillances de consommateur,
un curseur expiré, l'annulation et une file d'attente interne pleine. Mesurez
l'ancienneté des événements de bout en bout ainsi que la latence des requêtes.
L'exemple local teste la frontière MCP ; il ne démontre pas une connectivité réelle à

Kafka
ou à Pulsar, ni le rejeu durable, le déploiement dans le cloud, le débit ou l'existence d'une/plateforme complète de traitement des événements. Testez ces aspects avec des courtiers provisionnés.
Les traces d'échec utilisent des transports en mémoire et une horloge factice. Elles ne montrent pas

une véritable coupure réseau, l'interruption en cours de route d'un flux de réponse Streamable HTTP
pendant la progression, ni l'atelier
C Tasks.# Vérification et récapitulatif

## Le flux de progression d'un appel d'outil constitue-t-il un abonnement durable à un courtier ?

Non. Il est associé à cette requête ; le rejeu durable et les points de contrôle relèvent de préoccupations distinctes
de l'application et du courtier. L'exemple local traite un lot synthétique de taille limitée,
et non des événements en direct.
Le serveur a accusé réception de votre

. Le travail est-il terminé ? Pas `tasks/cancel`nécessairement. L'annulation est coopérative : continuez donc à interroger le serveur si le résultat
vous importe. Et si votre flux d'écoute est interrompu, abonnez-vous à nouveau et relisez les données : le nouveau
flux ne rediffusera pas ce que vous avez manqué.
Étape suivante

## Précédent

**recherche sur le Web:** [Suivant](../web-search-mcp/README.md) ·
**recherche Web en temps réel:** [recherche Web en temps réel](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->