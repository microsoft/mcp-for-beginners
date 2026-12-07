# Réessayer sans risque les outils MCP : un modèle de sidecar de fiabilité

Une réponse manquante ne signifie pas que l'action n'a pas eu lieu. Un outil de gestion des
tickets d'assistance peut créer le ticket `T-0001`, puis perdre sa connexion avant que le client voie
le résultat. Si le client réessaie à l'aveugle, il peut créer `T-0002`.

Cette leçon montre comment reconnaître ce résultat incertain, conserver une identité stable
pour l'action prévue et vérifier le système de gestion des tickets avant de réessayer.
L'exercice Python associé s'exécute localement avec la bibliothèque standard
et SQLite.

> Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** Intermédiaire. **Durée :** 60–120 minutes, hors configuration et téléchargements.
Cette branche facultative suit les [bonnes pratiques de développement MCP](../README.md) ;
terminez d'abord la consultation de documents correspondante. Vous devriez être à l'aise pour lire du Python,
exécuter des commandes et reconnaître les outils MCP et les objets JSON. Aucun compte cloud
ni clé d'API de modèle n'est nécessaire.

## Objectifs pédagogiques

À la fin de cette leçon, vous pourrez :

- Expliquer pourquoi une réponse perdue ne prouve pas qu'une écriture a échoué.
- Distinguer une clé d'opération d'un ID de requête, de tâche ou de ticket.
- Utiliser les tests fournis pour comparer une nouvelle tentative à l'aveugle à une nouvelle tentative protégée.
- Décider quand réconcilier un résultat et quand s'arrêter au lieu de réessayer.
- Distinguer la reprise au niveau du protocole pour les tâches, les abonnements et la progression
  de votre propre reprise par sidecar.

## Pourquoi un délai d'attente signifie « résultat inconnu »

Supposons que le client appelle `create_support_ticket` avec la clé d'opération
`op-login-ticket-0001`. Une clé d'opération est un identifiant stable pour une
action prévue, réutilisé si cette action doit être réessayée :

```mermaid
sequenceDiagram
    participant Client
    participant Tool as MCP tool
    participant Store as Operation store
    participant Tickets as Ticket system

    Client->>Tool: Create (op-login-ticket-0001)
    Tool->>Store: Claim key
    Store-->>Tool: Claimed
    Tool->>Tickets: Create ticket
    Tickets-->>Tool: Committed T-0001
    Tool--xClient: Reply lost
    Client->>Tool: Retry same key
    Tool->>Store: Read claim
    Tool->>Tickets: Find by key
    Tickets-->>Tool: Found T-0001
    Tool->>Store: Save verified result
    Tool-->>Client: Return T-0001
```

La connexion échoue après la validation du ticket, mais avant l'arrivée du résultat.
Le client sait seulement que la réponse manque. Il ne sait pas si le ticket
manque. Réutiliser la clé d'opération permet à l'outil de trouver et de renvoyer
`T-0001` au lieu de créer `T-0002`.

## Rôle d'un sidecar de fiabilité

Un sidecar de fiabilité est du code applicatif qui conserve l'état de reprise associé à un
outil. Il peut s'agir d'une bibliothèque, d'un intergiciel, d'un service s'appuyant sur une base de données, ou simplement
d'une partie de l'implémentation de l'outil. Il n'a pas besoin d'être un processus distinct,
et ce n'est pas une fonctionnalité du protocole MCP.

Le sidecar a quatre rôles :

1. enregistrer l'action prévue avant d'appeler le système externe ;
2. permettre à un seul processus de travail de revendiquer cette action ;
3. conserver suffisamment d'état pour reprendre après un plantage ; et
4. vérifier le système externe lorsque le résultat est incertain.

Dans MCP `2026-07-28`, MCP ne possède pas de
session au niveau du protocole ; la clé d'opération est donc un argument d'outil ordinaire
associé à un état applicatif persistant. Le même modèle fonctionne aussi avec les versions antérieures
de MCP.

## Quatre ID qui résolvent des problèmes différents

Ces identifiants sont liés, mais ils ne sont pas interchangeables :

| Identifiant | Ce qu'il identifie | Est-il conservé lors d'une nouvelle tentative ? |
| --- | --- | --- |
| ID JSON-RPC | Une requête et une réponse | Non ; utiliser un nouvel ID de requête |
| ID de tâche MCP | Une tâche de longue durée | Oui ; le conserver pour l'interrogation |
| Clé d'opération | Une action prévue | Oui ; la réutiliser pour cette action |
| ID de ticket | Le résultat enregistré | Oui ; le renvoyer après vérification |

Les notifications de progression et le contexte de trace vous aident à observer une requête.
L'annulation demande l'arrêt du travail. Aucun de ces éléments n'empêche la création d'un ticket en double.

## Mettre en place la protection

Créez la clé d'opération avant le premier appel d'outil et enregistrez-la avec le
flux de travail. Chaque tentative de création du même ticket prévu utilise la même clé :

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Un autre ticket prévu reçoit une nouvelle clé. En production, générez une valeur opaque
et impossible à deviner plutôt que d'inclure des données client dans la clé.

Voici une définition proposée d'outil MCP pour un adaptateur autour de l'assistant.
L'exercice ci-dessous appelle des méthodes Python ordinaires : il n'enregistre pas cette
définition, ne valide pas ces schémas et n'expose pas de point de terminaison MCP sur le réseau.

```json
{
  "name": "create_support_ticket",
  "title": "Create support ticket",
  "description": "Creates or recovers one support ticket for an operation key.",
  "inputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "operation_key": {
        "type": "string",
        "minLength": 16,
        "maxLength": 128,
        "description": "Stable key reused for the same intended action."
      },
      "title": {
        "type": "string",
        "minLength": 1,
        "maxLength": 200
      }
    },
    "required": ["operation_key", "title"],
    "additionalProperties": false
  },
  "outputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "ticket_id": {
        "type": "string"
      },
      "operation_key": {
        "type": "string"
      },
      "status": {
        "type": "string",
        "const": "verified"
      }
    },
    "required": ["ticket_id", "operation_key", "status"],
    "additionalProperties": false
  }
}
```

L'identité de l'appelant authentifié provient du contexte serveur, et non
de l'entrée d'outil fournie par le modèle. Limitez chaque opération enregistrée à :

- cet appelant, locataire ou compte de service ;
- le nom et la version de l'outil ; et
- un hachage des entrées normalisées qui définissent l'action externe.

Le hachage des entrées répond à une question simple : « Cette nouvelle tentative demande-t-elle le même
ticket ? » Si la clé correspond déjà à un autre titre, rejetez l'appel.
Renvoyer un résultat antérieur pour des entrées modifiées masquerait une erreur de contrat.

Enregistrez la revendication au moyen d'une seule opération atomique de base de données. « Atomique » signifie que deux processus de travail
ne peuvent pas tous deux constater l'absence d'enregistrement et en devenir propriétaires. Un verrou local au processus
ne suffit pas si une autre instance de serveur peut recevoir la nouvelle tentative.

Le flux de travail crée la clé lorsque l'action est `planned`. L'exemple
enregistre ensuite ces états :

- `claimed` : un processus de travail a réservé l'opération ;
- `completed` : le système de gestion des tickets a renvoyé un résultat ; et
- `verified` : une lecture du système de gestion des tickets confirme le résultat.

Un plantage peut laisser l'état enregistré à `claimed` même après la création du ticket.
Considérez toute revendication non terminale comme incertaine jusqu'à ce que des éléments externes
permettent de trancher. Ne supposez pas que `claimed` signifie « rien ne s'est passé ».

## Reprendre avant de réessayer

Lorsqu'un appel d'outil échoue, déterminez ce qui est connu avant d'envoyer une autre écriture
externe :

```mermaid
flowchart TD
    A[Tool call failed] --> B{Before the external call?}
    B -- Yes --> C[Fix the cause; retry only when appropriate]
    B -- No or unsure --> D[Check the ticket system]
    D --> E{What was found?}
    E -- One match --> F[Verify and return it]
    E -- Proven absent --> G{Is another attempt safe?}
    G -- Yes --> H[Retry with the same key]
    G -- No --> I[Stop for review]
    E -- Unknown/conflict --> I
```

Une validation qui échoue avant l'appel de l'API de gestion des tickets constitue un échec connu.
Ne réessayez pas avec la même entrée invalide : corrigez-la d'abord. Si la correction modifie
le ticket prévu, créez une nouvelle clé pour cette nouvelle action.

Si la requête a pu atteindre le système de gestion des tickets, réconciliez-la d'abord.
La réconciliation consiste à comparer la revendication enregistrée au dossier de ticket faisant autorité.
Renvoyez le ticket existant si un seul dossier correspondant est trouvé.
Ne réessayez que si l'absence du ticket est certaine et que le contrat du système en aval
garantit qu'une nouvelle tentative est sûre.

« Introuvable » n'est pas toujours une conclusion certaine. Un fournisseur avec une recherche à cohérence éventuelle
peut nécessiter une attente limitée et une nouvelle vérification. Si le système ne peut pas être
interrogé, renvoie des résultats contradictoires ou ne peut pas dédupliquer en toute sécurité une autre
tentative, arrêtez-vous et signalez `outcome unknown`. On appelle parfois cela
« échouer de manière fermée » : le flux de travail refuse de faire une supposition.

## Éléments probants, tâches et annulation

Une réponse d'outil indique ce que l'outil a signalé. Un point de contrôle enregistré indique ce que le
flux de travail a consigné. Les éléments les plus probants proviennent du système qui détient le
résultat : dans cet exemple, une lecture du système de gestion des tickets qui trouve exactement un
ticket correspondant.

Adaptez les éléments probants au risque. L'ID de message d'un fournisseur peut suffire pour une
notification à faible risque. Les paiements, déploiements et actions destructrices peuvent
nécessiter une preuve de statut du fournisseur, du grand livre ou un examen manuel.

L'extension MCP Tasks complète ce modèle pour les tâches de longue durée. Un ID de tâche
permet au client de reprendre l'interrogation après une déconnexion, mais il n'identifie pas
le ticket lui-même et n'en empêche pas les doublons. Lorsque Tasks est utilisé, les identités sont reliées
ainsi :

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

L'annulation est coopérative, pas un retour en arrière. Le ticket peut tout de même être créé
après la confirmation de l'annulation ; un résultat incertain doit donc toujours faire l'objet
d'une réconciliation.

## Reprendre selon chaque mode d'attente

Un sidecar répond à une question : mon écriture a-t-elle eu lieu ? MCP 2026-07-28 offre au
client trois autres moyens d'attendre un travail, et chacun échoue différemment. Aucun
ne répond à cette question à votre place :

| Modèle | Mécanisme MCP | Flux utilisé | Qui le démarre | Ce qui se passe en cas d'échec | Ce que fait ensuite le client | Atelier |
| --- | --- | --- | --- | --- | --- | --- |
| **Redemander plus tard** | L'extension Tasks, `io.modelcontextprotocol/tasks` : une extension bêta à laquelle vous choisissez d'adhérer, qui ne fait pas partie du protocole de base. Un appel renvoie un ID de tâche à interroger avec `tasks/get`. | Aucun flux maintenu ouvert. Chaque interrogation est une requête distincte. | Le client déclare l'extension. Le serveur décide, pour chaque requête, de renvoyer ou non une tâche. | Un `tasks/cancel` est confirmé alors que la tâche est toujours `working`. | Conservez l'ID de tâche à côté de la clé d'opération. Après une annulation, réconciliez avant toute nouvelle écriture. | [Atelier Tasks](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Prévenez-moi lorsque le catalogue change** | `subscriptions/listen` du protocole de base. | Le flux de réponse de longue durée de la requête d'écoute. | Le client, en nommant les types de notification qu'il souhaite recevoir. | Le flux se termine sans résultat. Une modification survenue pendant son interruption n'est pas rejouée. | Écoutez à nouveau avec un nouvel ID de requête, puis relisez le dossier dont vous dépendez. | [Atelier sur les abonnements](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Dites-moi comment progresse cette requête** | `notifications/progress` du protocole de base pour le `progressToken` de la requête. | Le flux de réponse de cette requête. | Le client, en envoyant un `progressToken`. Le serveur choisit de signaler ou non la progression. | La réponse est perdue après l'exécution de l'écriture. | Envoyez une nouvelle requête avec un nouvel ID de requête et la **même** clé d'opération. | [Atelier sur les abonnements](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Distinguez bien les deux couches :

- **Les mécanismes du protocole** déterminent quelle requête, quel flux ou quel identifiant utiliser ensuite.
  Une réponse perdue ne peut pas être reprise : « Un flux de réponse interrompu fait perdre la
  requête en cours ; les clients **DOIVENT** la renvoyer sous forme de nouvelle requête avec un nouvel
  ID » ([historique des modifications](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Pour continuer à recevoir les modifications après la coupure d'un flux d'écoute, vous en ouvrez un nouveau,
  et un ID de tâche vous permet de lancer une nouvelle interrogation.
- **La reprise locale par sidecar** relève des pratiques d'ingénierie : la clé d'opération, la
  revendication atomique, la réconciliation avec le système de référence et l'arrêt
  lorsque le résultat est inconnu. Seule cette couche empêche une nouvelle tentative de créer
  `T-0002`. Elle s'exécute dans votre code, quel que soit le comportement du protocole.

Les traces ci-dessous proviennent d'exécutions réelles des ateliers sur des transports en mémoire ; elles
ne montrent donc pas une véritable coupure réseau. La
[leçon sur le streaming en temps réel](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
présente chacune d'elles en entier, avec les commandes permettant de les capturer et de les vérifier.
Chaque extrait présente une ligne par message, avec `->` du client au serveur, `<-`
du serveur au client, `XX` pour une réponse abandonnée par le relais de test et `#` pour ce que
l'application cliente a vu. Les extraits omettent `jsonrpc`, les métadonnées de requête et
certains champs de résultat ; cette leçon énumère toutes les omissions.

### Une confirmation d'annulation n'est pas un retour en arrière

Extrait de [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
où `<taskId>` masque un ID aléatoire :

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Ce que cela montre :** le serveur a confirmé l'annulation, mais l'interrogation suivante
indiquait toujours `working`. La
[spécification Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
précise que le statut « **PEUT** rester `working` (ou prendre un autre statut non terminal)
après la confirmation et **PEUT** finalement atteindre un statut terminal autre que
`cancelled` si le travail s'est achevé avant que l'annulation puisse prendre effet ». Si
ce travail consistait à écrire un ticket, vous devriez tout de même réconcilier.

### Une modification manquée n'est pas rejouée

Extrait de [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
après la coupure du flux d'écoute de la connexion `A` `listen-1` :

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Ce que cela montre :** le nouveau flux a un nouvel ID et une nouvelle confirmation, mais
l'écriture effectuée alors qu'aucun flux n'était ouvert n'arrive que par la lecture.
Considérez une notification comme un signal invitant à lire le système de référence, et non comme un journal
des modifications.

### Une réponse perdue nécessite la même clé d'opération

Extrait de [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
où le relais de test abandonne la réponse à un `add_task` muni d'une clé :

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Ce que cela montre :** c'est l'histoire `T-0001` dans de vrais messages MCP. L'écriture
a été exécutée avant la perte de la réponse. La nouvelle tentative est une nouvelle requête (ID 4) avec la même
clé d'opération ; le serveur renvoie donc le résultat initial au lieu d'ajouter une
deuxième tâche. `-32001` est le code de délai d'attente propre au SDK Python, et non une erreur de spécification.

## Exécuter l'exercice d'injection de défaillances

L'exemple utilise deux fichiers SQLite : l'un représente le magasin d'opérations et l'
autre représente le système externe de gestion des tickets. Aucune transaction ne s'étend
aux deux fichiers. La défaillance est injectée après la validation du ticket, mais avant que le
sidecar n'enregistre la fin de l'opération.

La méthode Python directe accepte `caller_id` comme substitut du contexte serveur authentifié.
N'ajoutez pas `caller_id` au schéma d'entrée MCP contrôlé par le modèle.


Prédisez le résultat avant d'exécuter les tests :

| Parcours | Résultat après nouvelle tentative | Nombre de tickets |
| --- | --- | --- |
| Nouvelle tentative à l'aveugle | Crée `T-0002` après avoir perdu la réponse pour `T-0001` | 2 |
| Nouvelle tentative protégée | Recherche et renvoie `T-0001` | 1 |

Installez Python 3.13 avec son module standard `sqlite3`. Depuis la racine du dépôt,
exécutez :

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

Sous Windows, les mêmes commandes fonctionnent dans PowerShell ; si nécessaire, remplacez
`python` par `py -3.13`. La commande se termine par `Ran 6 tests` et `OK`.
Elle crée des fichiers SQLite temporaires et les supprime après les tests.

Si Python est introuvable, installez Python 3.13 et rouvrez le terminal. Si la
commande indique `No module named 'sqlite3'`, utilisez une installation de Python qui
inclut SQLite. Si aucun test n'est trouvé, vérifiez que votre répertoire actuel est
`08-BestPractices/reliability-sidecars/python`, puis relancez la commande.

Les six tests montrent que :

1. une nouvelle tentative aveugle crée un doublon ;
2. la perte de la réponse suivie d'un redémarrage permet de récupérer un ticket à partir d'une réservation durable ;
3. une nouvelle tentative vérifiée réutilise le résultat enregistré ;
4. une entrée modifiée ou des preuves externes contradictoires sont rejetées ;
5. une réservation existante sans preuve externe entraîne un arrêt sûr ; et
6. les réservations concurrentes n'admettent qu'un seul propriétaire, sans faire régresser un résultat vérifié.

Ouvrez l'exemple :

- [Implémentation Python](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Tests déterministes](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Suivez `test_guarded_retry_reconciles_after_response_loss` dans le fichier de test :
repérez où le premier appel perd sa réponse, où le sidecar redémarré
réutilise la clé, ainsi que les assertions concernant le nombre de tickets et l'état final. Comparez
cela avec `test_naive_retry_repeats_a_committed_effect`. Expliquez ensuite pourquoi une nouvelle
clé pour la même action neutraliserait la protection.

Vérifiez votre explication : le premier appel laisse un enregistrement `claimed` durable
après la création du ticket. Le sidecar redémarré retrouve le ticket à l'aide de la
même clé, renvoie `T-0001` et enregistre `verified` ; le nombre de tickets reste
égal à un. Une nouvelle clé désigne une opération différente et ne peut pas récupérer cette réservation.

Suivez maintenant `test_existing_claim_without_evidence_does_not_repeat_effect` et
`test_same_key_with_different_input_is_rejected`. Pour chacun, notez l'état
enregistré ou l'entrée modifiée, l'exception levée et si un deuxième
ticket est créé. Comparez vos notes aux assertions : une réservation dont l'état est incertain
lève `OperationInProgress`, une entrée modifiée lève `OperationKeyConflict`,
et aucun de ces cas ne justifie la création d'un autre ticket. Le test de conflit
vérifie également que des preuves externes incompatibles lèvent `ReconciliationConflict`.

Enfin, esquissez comment votre propre opération d'écriture pourrait rechercher l'enregistrement
de destination à l'aide d'une clé d'opération. Si la destination ne peut pas établir si elle
a validé l'action, décrivez comment vous signalerez l'incertitude du résultat à un
opérateur au lieu de faire une supposition.

L'exemple omet volontairement les baux pour les réservations obsolètes. Une politique de reprise en production
nécessite un bail à durée limitée, un transfert atomique de propriété et une nouvelle
vérification externe avant l'exécution.

## Implémentation communautaire facultative

Agent Enhancer Utilities est une implémentation communautaire de ce
modèle au niveau de l'application. Son planificateur sélectionne une approche de récupération, tandis que son
point de contrôle enregistre les états de réservation et de résultat incertain. L'outil métier ou le serveur MCP
effectue et vérifie toujours l'action réelle. Ce service ne fait pas
partie de la spécification MCP et n'est pas requis pour cette leçon.

| Concept de la leçon | Composant Agent Enhancer | Limite importante |
| --- | --- | --- |
| Plan de récupération | `workflow-guard-planner` | N'appelle pas l'outil métier |
| Réservation et récupération | `workflow-checkpoint` | `external_proof` reste `false` |
| Rejeu exact du sidecar | `lab.invoke_tool` | Utilise une clé d'idempotence distincte |
| Vérifier l'action réelle | Recherche/lecture de la destination | Géré par le MCP métier |

Pour réessayer exactement un appel du sidecar, `lab.invoke_tool` accepte une clé externe
`idempotency_key`. Cette clé identifie l'invocation du sidecar ; ce n'est pas la clé
`operation_key` métier utilisée pour le ticket.

Le contrat public balisé et un exemple facultatif avec réseau sont disponibles
ici :

- [Contrat du sidecar de fiabilité v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Exemple de planificateur et de domaine simulé](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Ces liens illustrent le modèle de l'application. Ils n'affirment pas que le
service hébergé est conforme à MCP `2026-07-28`, et l'état du point de contrôle ne constitue jamais
une preuve externe du ticket.

## Liste de contrôle pour la production

- [ ] Créer et enregistrer la clé d'opération avant la première tentative externe.
- [ ] Associer la clé à l'appelant, à la version de l'outil et au hachage de l'entrée normalisée.
- [ ] Rejeter toute entrée modifiée associée à une clé existante.
- [ ] N'admettre qu'un seul propriétaire au moyen d'une opération atomique sur le stockage partagé.
- [ ] Transmettre la clé au fournisseur en aval s'il prend en charge l'idempotence.
- [ ] Réconcilier les résultats incertains avant toute nouvelle écriture.
- [ ] Conserver les résultats vérifiés et les preuves pendant toute la fenêtre de nouvelle tentative.
- [ ] Interrompre le processus pour examen lorsque le résultat externe ne peut pas être établi de manière sûre.

## Résumé et prochaines étapes

Une expiration de délai laisse le résultat d'une écriture inconnu. Conservez la même clé d'opération,
vérifiez l'enregistrement de destination et arrêtez-vous si les preuves sont absentes ou
contradictoires. L'exemple local illustre la récupération au niveau de l'application, et non un point de terminaison MCP
ni une implémentation complète destinée à la production.

Précédent : [Bonnes pratiques de développement MCP](../README.md).
Suivant : [Études de cas](../../09-CaseStudy/README.md).

## Références

- [Spécification MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [Guide MCP sur les outils `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Extension MCP Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Abonnements MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [Annulation MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [Journal des modifications MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Spécification JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->