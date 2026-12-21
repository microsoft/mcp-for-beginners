# Exécuter le même appel sur deux répliques réelles

> Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Cet atelier optionnel prolonge [l’atelier 10, consacré aux stratégies de déploiement](../README.md). Vous démarrez
deux serveurs MCP comme processus distincts du système d’exploitation, placez un proxy à tour de rôle
devant eux et leur attribuez un magasin partagé. Puis vous en arrêtez volontairement un
et vérifiez que votre appelant ne s’en aperçoit pas.

Imaginez un vestiaire avec deux préposés et un même porte-manteau. Votre numéro de ticket se trouve
sur le porte-manteau, pas dans la mémoire d’un préposé : chacun peut donc récupérer votre
manteau. Le préposé vérifie tout de même que le ticket est bien le vôtre. Si l’un des préposés
part en pause, l’autre continue à travailler à partir du même porte-manteau.

Prévoyez 45 à 60 minutes pour la partie locale. La partie Azure est facultative.

## Ce que vous apprendrez

- Pourquoi un serveur 2026-07-28 n’a pas besoin d’affinité de session et ce qui la remplace.
- Comment un handle émis par le serveur reste lié à l’appelant qui l’a créé, sur
  chaque réplique.
- Comment réessayer sans risque lorsqu’une réplique meurt après validation : un nouvel appel JSON-RPC
  `id`, la même clé d’opération applicative et aucun effet secondaire en double.
- Comment un contexte de trace `traceparent` W3C `_meta` permet de relier des spans provenant de différentes
  répliques.
- Comment mesurer la latence à froid et à chaud, les appels par réplique et les opérations de
  stockage, puis convertir les décomptes en une estimation des *coûts*.
- Pourquoi un long `subscriptions/listen` flux
  et les limites de durée du serverless vont dans des directions différentes.

## Prérequis

- Terminez [les requêtes sans état et les handles explicites](../../../03-GettingStarted/17-stateless-core/README.md).
  Cet atelier déplace ses répliques en mémoire vers de vrais processus.
- Lisez [les abonnements et les événements de changement](../../../03-GettingStarted/19-subscriptions/README.md)
  pour consulter le tableau comparatif plus loin dans cet atelier.
- CPython 3.13.17 (la version cible du cours) et `mcp==2.3.0`. Les exécutions enregistrées
  ci-dessous utilisaient CPython 3.13.14 sous Windows.
- Aucun Docker, compte cloud, API de modèle ou identifiant n’est nécessaire pour la partie locale.

## Comment les éléments de l’environnement de test s’articulent

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| Fichier | Rôle |
| --- | --- |
| `server.py` | Une réplique. HTTP Streamable sans état `MCPServer` avec des réponses JSON. Outils `create_basket`, `add_item`, et `view_basket`. Associe un jeton Bearer à un principal, ajoute `x-replica` et `x-replica-pid` des en-têtes de réponse, et expose `/healthz`. |
| `balancer.py` | Un petit proxy inverse à tour de rôle. Il n’associe jamais un appelant à une réplique. S’il ne peut pas se connecter, il essaie la réplique suivante. Si une réplique meurt après l’envoi de la requête, il renvoie `502` avec `x-upstream-error: after-send`, car il ne peut pas savoir si l’outil a été validé. |
| `fleet.py` | Démarre les deux répliques et le répartiteur sur des ports de bouclage éphémères, attend `/healthz` avec un délai limite, et arrête ou redémarre une réplique. |
| `client.py` | Exécute le scénario, consigne quelle réplique a traité chaque requête, réessaie sans risque et affiche les mesures. |
| `cost_estimate.py` | Convertit les décomptes mesurés en une estimation des coûts clairement identifiée. |
| `test_two_replicas.py` | Sept tests qui vérifient les invariants. |
| `Dockerfile`, `../infra/` | Déploiement facultatif sur Azure Container Apps. Non exécuté par les auteurs du cours. |

Le répartiteur est un processus distinct plutôt qu’un mécanisme à tour de rôle côté client. Une
boucle côté client pourrait choisir elle-même les répliques, mais le client connaîtrait alors
l’existence des répliques, précisément ce qu’un véritable répartiteur de charge masque. Avec un proxy,
le client ne voit qu’une URL, comme dans Azure.

## Lancer l’atelier

Depuis la racine du dépôt :

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

Sur macOS ou Linux, utilisez `python3` si `python` n’est pas dans votre PATH.

### Résultat attendu

Les identifiants de processus, les ports, les identifiants de trace et les durées varient à chaque exécution. L’ordre des répliques
peut commencer par `B`. Voici le résultat d’une exécution enregistrée :

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

Chaque `[A#9:502 -> B#10:200]` trace répertorie la réplique, l’appel JSON-RPC `id`, ainsi que
le statut HTTP de chaque tentative. Sous Windows, le code de sortie d’un processus arrêté est
`1`. Le code de sortie `70` provient du crochet de test qui fait planter une réplique après sa
validation.

## Pourquoi l’affinité de session n’est pas nécessaire

La spécification définit MCP comme un protocole sans état. Dans
[l’architecture sans état](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
les serveurs **NE DEVRAIENT PAS** exiger qu’un client réutilise la même connexion ou le même
processus, et l’état qui s’étend sur plusieurs requêtes **DOIT** être référencé par un
identifiant explicite transmis par le client à chaque requête. Le
[transport HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
a supprimé les sessions au niveau du protocole ; il n’y a donc aucun `Mcp-Session-Id` à utiliser pour le routage.

Il reste donc deux tâches à votre code :

1. **Conserver l’état hors du processus.** Les deux répliques ouvrent le même fichier SQLite.
   Chaque appel d’outil ouvre sa propre transaction courte, et les écritures utilisent
   `BEGIN IMMEDIATE`, afin que les deux processus ne puissent jamais entrelacer des écritures partielles.
2. **Autoriser chaque utilisation d’un handle.** `create_basket` renvoie un
   imprévisible `basket_id`, et le magasin consigne le principal auquel il appartient
   . `view_basket` et `add_item` recherchent le panier *et son propriétaire. bob* obtient la même
   réponse pour le panier d’une autre personne que pour un panier `Basket unavailable` inexistant, de sorte que l’erreur ne confirme pas qu’un handle
   est réel.
   Puisque ces deux tâches sont gérées par le code et les données, le paramètre Azure Container Apps pour

l’affinité de session
[reste à sa valeur par défaut,](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
Redémarrer une réplique tout en conservant l’état `none`.

## met fin au processus de la réplique A. La tentative de connexion du répartiteur

`fleet.kill("A")` échoue, qui envoie alors la requête à B, laquelle lit le panier dans le magasin.
démarre un nouveau processus avec un nouvel identifiant de processus et un nouveau
`fleet.restart("A")` port, et le répartiteur reçoit la nouvelle adresse. La réplique A redémarrée sert alors un
panier dont elle n’a jamais vu la création. Voilà la propriété de mise à l’échelle horizontale : aucune réplique
ne possède quoi que ce soit.
Réessayer sans provoquer d’effet secondaire en double

## Le cas d’échec dangereux est celui d’une réplique qui valide l’opération, puis meurt avant d’y

répondre. Le crochet de test fait précisément cela pour l’appel
: `cheese` Deux règles rendent la nouvelle tentative sûre :

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

Un nouvel appel JSON-RPC

- **pour chaque tentative `id` L’.** associe uniquement une réponse `id` à sa requête. La spécification exige qu’il soit différent de tout identifiant de requête
  auquel l’expéditeur attend encore une réponse, et il ne donne aucune indication sur la réalisation
  de l’opération. Le SDK attribue un nouvel
  à chaque tentative ; n’utilisez donc pas le `id` pour détecter les doublons.
  La même clé d’opération pour une même intention `id` et
- **exigez un.** `add_item` . Le magasin enregistre chaque clé, par
  `create_basket` principal, avec une empreinte des arguments et du résultat, dans la même `operation_key`transaction que la modification. Une répétition avec les mêmes arguments renvoie le
  résultat enregistré avec
  . Une répétition avec des arguments
  différents `replayed: true`est *refusée avec* .
  Les nouvelles tentatives ne concernent que les outils en lecture seule ou les appels qui comprennent une clé d’opération. `Operation key already used for a different request`.

`client.py` Les clés et les paniers expirent, ce qui permet de limiter la taille du magasin.
Corréler les traces entre les répliques

## La spécification réserve les champs

, ainsi que `traceparent`, `tracestate`les clés `baggage` dans
pour le contexte de trace W3C. [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
envoie un seul identifiant de trace pour toute l’opération et un nouvel identifiant de span pour chaque tentative : `client.py` Le répartiteur consigne l’identifiant de trace qu’il a transmis, et chaque réplique écrit une ligne de journal JSON `cheese`
avec

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

, et
`tool_call` . Dans le résultat attendu, la réplique A a consigné la tentative validée `trace_id`, `parent_span_id`, `jsonrpc_id`et la réplique B la nouvelle tentative, toutes deux sous la trace
`operation_key`. Recherchez cet identifiant pour retrouver les deux spans.
Un
`ba68082fee58d280957fa593d06a6a0d`mal formé est ignoré, et la réplique démarre une nouvelle trace.
Cet atelier écrit des lignes de journal plutôt que d’exporter des spans OpenTelemetry, ce qui vous `traceparent` permet de les lire sans collecteur. Les noms de champs correspondent à ceux qu’un

exportateur enverrait.
Mesurer la latence, les appels et les opérations du magasin
Le tableau de latence comporte une ligne par processus de réplique

## ;

une réplique redémarrée *obtient donc une nouvelle ligne :*, Durée de démarrage, en ms
du lancement du processus jusqu’à ce que son état soit sain

- **Latence à froid, en ms**: de la première requête MCP traitée par ce processus. `/healthz`.
- **Latence à chaud p50, en ms**: la médiane des requêtes restantes.
- **Requêtes**: et
- **opérations du magasin** comptabilisées par le client, par chaque route de **la réplique**: et dans les lignes de journal. Les tests vérifient que ces
  trois valeurs concordent. `/stats` Ce sont des mesures de bouclage réalisées sur une seule machine. Elles montrent où passe le temps,
  par exemple au démarrage de l’interpréteur, mais ne représentent pas la latence du cloud. Les tests vérifient

les invariants, et non des seuils de durée : les deux répliques ont traité des requêtes et l’état a été conservé.
Estimer les coûts à partir de vos mesures
est une

## estimation

`cost_estimate.py` identifiée comme une pratique d’ingénierie. Ce n’ **est pas une facture, une liste de prix ni une exigence du protocole :**, Le cours ne fournit pas de tarifs, car ils changent et dépendent de la région et de la
devise. Copiez

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

vers
, renseignez les prix unitaires à partir des pages de tarification Azure référencées, puis exécutez : `prices.example.json` L’estimation utilise des tailles de vCPU et de mémoire correspondant à `prices.json`. Elle
ne soustrait pas le quota mensuel gratuit, car celui-ci est partagé entre toutes les

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

applications de votre abonnement. Une mise à l’échelle linéaire surestime les ressources de calcul pour une application très utilisée et `infra/main.bicep`les sous-estime lorsque
laisse des répliques inactives en cours d’exécution ; comparez donc l’estimation
aux chiffres réels si vous effectuez un déploiement.
Flux de longue durée et limites d’hébergement `minReplicas` Les appels d’outils courts conviennent à presque tous les hôtes. Un
flux est

## différent : il s’agit d’une seule requête dont la réponse reste ouverte.

Question `subscriptions/listen` Protocole
Azure Container Apps

| Azure Functions, déclencheur HTTP | `subscriptions/listen` (Quelle est la durée maximale d’une requête ?) | Aucune limite définie par le protocole. Le flux reste ouvert jusqu’à ce que le client l’annule, que le serveur y mette fin ou que le transport se ferme. | Le délai d’expiration des requêtes à l’entrée est de 240 secondes |
| --- | --- | --- | --- |
| . L’entrée Premium, qui s’exécute sur un profil de charge dédié facturé, ajoute un | délai d’expiration des requêtes inactives de 4 à 30 minutes | (4 minutes par défaut). [Une fonction déclenchée par HTTP doit répondre dans un délai de](https://learn.microsoft.com/azure/container-apps/ingress-overview)230 secondes [sur tous les plans. Passé ce délai, l’appelant reçoit](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (tandis que la fonction continue à s’exécuter.). | Limite d’exécution distincte [Aucune.](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) Aucune par requête, au-delà de l’entrée. Les répliques continuent de s’exécuter jusqu’à leur réduction à zéro. `502` Délai d’expiration des fonctions : 5 minutes par défaut et 10 minutes maximum pour le plan Consumption. Pour Flex Consumption, Premium et Dedicated : 30 minutes par défaut. |
| Que se passe-t-il lorsque le flux se termine de manière inattendue ? | Le | transport se ferme sans résultat de fin | . Le client peut se reconnecter, doit renvoyer |
| et devrait récupérer l’état actuel, car les notifications manquées ne sont pas rejouées. | Mêmes règles du protocole. Une réduction du nombre de répliques ou une nouvelle révision peut également mettre fin aux flux ouverts. [Mêmes règles du protocole, mais cela arrive beaucoup plus souvent.](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation)Adapté à cet atelier `subscriptions/listen` Non utilisé. Les outils de cet atelier effectuent des appels courts. | Bien adapté aux appels courts. Les flux longs nécessitent un client qui se reconnecte et récupère à nouveau les données. | Adapté aux appels courts. Un flux d’écoute de longue durée ne respecte pas la limite HTTP. |
| Les limites d’hébergement sont des caractéristiques des plateformes. Accepter ou non des reconnexions fréquentes relève de la | pratique d’ingénierie, et non d’une exigence du protocole. Il n’a pas été vérifié ici si la limite de 240 secondes de | Container Apps interrompt un flux qui continue d’envoyer des événements. Faites un essai sur votre propre déploiement avant de vous y fier. | Facultatif : déployer sur Azure Container Apps à petit budget |

DÉPLOIEMENT NON VÉRIFIÉ
Les auteurs du cours ont compilé et vérifié la syntaxe de
avec Bicep CLI 0.49.2, mais n’ont pas créé l’image ni
déployé l’application.

## Durée d’exécution distincte

> [!IMPORTANT]
> **Qu’advient-il lorsque le flux se termine de façon inattendue ?.** Le
> `infra/main.bicep` avec Bicep CLI 0.49.2, mais n’ont pas créé l’image ni
> déployez-le. Les étapes créent des ressources facturables : un registre de conteneurs Basic
> un compte de stockage, un espace de travail Log Analytics et une application conteneur. Un budget envoie des alertes, mais n’arrête pas les dépenses, et les données de coût peuvent accuser un retard de 8 à 24 heures. Supprimez toutes les ressources lorsque vous avez terminé.
> un compte de stockage, un espace de travail Log Analytics et une application conteneur. Un budget envoie des alertes, mais n’arrête pas les dépenses, et les données de coût peuvent accuser un retard de 8 à 24 heures. Supprimez toutes les ressources lorsque vous avez terminé.
> un compte de stockage, un espace de travail Log Analytics et une application conteneur. Un budget envoie des alertes, mais n’arrête pas les dépenses, et les données de coût peuvent accuser un retard de 8 à 24 heures. Supprimez toutes les ressources lorsque vous avez terminé.

`infra/main.bicep` permet de limiter la taille du déploiement :

- `minReplicas: 0` par défaut, afin que l’application [passe à zéro](https://learn.microsoft.com/azure/container-apps/scale-app)
  et n’engendre aucuns frais d’utilisation lorsqu’elle est inactive.
- `maxReplicas: 2`, le maximum autorisé par le modèle.
- Affinité de session `none`, mode à révision unique et 0,25 vCPU avec 0,5 Gio par
  réplique.
- Un plafond d’ingestion quotidienne pour Log Analytics et une conservation de 30 jours.
- Un budget mensuel avec des alertes à 50 % et 90 % du coût réel, et à 100 % du coût
  prévisionnel.
- L’image est extraite à l’aide d’une identité managée, et des jetons porteurs aléatoires sont transmis comme
  secret. Le serveur refuse de démarrer hors de l’interface loopback avec les jetons de fixture
  publics.

> [!WARNING]
> Le modèle monte le fichier SQLite depuis un partage Azure Files. Cela limite
> cet exercice à un seul élément variable, mais SQLite sur un système de fichiers réseau est
> sûr uniquement avec une faible concurrence, selon les recommandations de
> [SQLite](https://www.sqlite.org/useovernet.html). Pour du trafic
> réel, utilisez le même contrat de stockage avec une base de données managée.

Effectuez le déploiement avec PowerShell 7 et Azure CLI. `az acr build` crée l’image dans
Azure, vous n’avez donc pas besoin de Docker :

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Le script affiche l’URL MCP et définit `TWO_REPLICAS_TOKEN` et
`TWO_REPLICAS_BOB_TOKEN` dans votre session PowerShell sans les afficher.

Pour mesurer deux réplicas actifs, augmentez le minimum uniquement pendant la mesure :

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Pour mesurer un démarrage à froid, attendez que l’application passe à zéro. La réduction du nombre de réplicas
a lieu après un délai de refroidissement ; vérifiez donc avec
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Exécutez ensuite le client à nouveau. Sa première requête inclut le démarrage du réplica.

Les noms des réplicas proviennent de la variable d’environnement `CONTAINER_APP_REPLICA_NAME` .
Les opérations de stockage et la corrélation des traces proviennent des
[journaux de la console dans Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

Mesurez le coût réel dans le portail Azure : ouvrez **Gestion des coûts** > **Coût
analyse**, définissez l’étendue sur votre groupe de ressources, regroupez par **compteur**, et utilisez une granularité
quotidienne. Comparez avec la sortie de `cost_estimate.py` et ajustez
vos hypothèses. Prévoyez une journée pour que les données soient disponibles.

Supprimez toutes les ressources :

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

La deuxième commande affiche `false` une fois la suppression terminée.

## Vérification

Exécutez les tests depuis `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Résultat attendu : `7 passed`. Chaque test démarre sa propre paire de réplicas ; la
suite prend une ou deux minutes. Ajoutez `-s` pour afficher le tableau de latence.

| Critère | Test |
| --- | --- |
| Les appels alternent entre deux processus, et un handle provenant d’un réplica fonctionne sur l’autre sans en-tête de session | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Un autre principal est refusé sur les deux réplicas, et une requête sans jeton reçoit `401` | `test_other_principal_is_denied_on_either_replica` |
| Arrêtez le réplica qui a créé un handle, continuez à travailler sur l’autre, redémarrez-le et lisez le même état sur les deux ; bob reste refusé | `test_recycling_a_replica_preserves_authorized_state` |
| Un incident après la validation est réessayé avec un nouveau message JSON-RPC `id` et la même clé d’opération, sans élément en double ; la réutilisation de la clé avec des arguments différents est refusée | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Un seul identifiant de trace relie l’équilibreur de charge et les deux réplicas ; un message `traceparent` mal formé démarre une nouvelle trace | `test_traceparent_correlates_spans_across_replicas` |
| La latence à froid et à chaud, les requêtes par réplica et les opérations de stockage sont mesurées, comptabilisées de trois façons et intégrées à une estimation annotée | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Un réplica lié au-delà de l’interface loopback refuse les jetons de fixture publics | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Vérifiez votre compréhension :

- Pourquoi l’équilibreur de charge peut-il basculer en cas d’erreur de connexion, mais pas après avoir
  envoyé la requête ?
- Que se passerait-il si la nouvelle tentative réutilisait la clé d’opération, mais changeait l’
  élément ?
- Quels nombres du tableau changeraient sur Azure, et lesquels resteraient les
  mêmes ?

## Provenance des sources

Spécification (2026-07-28):

- [Absence d’état](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  et [`_meta` contexte de trace](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Transport HTTP en continu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Abonnements et annulation](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

SDK Python `mcp==2.3.0`
([version](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, et `streamable_http_app()` avec
  `stateless_http=True` et `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` transmet le `_meta`, y compris
  `traceparent`: `src/mcp/server/mcpserver/context.py` et
  `src/mcp/server/context.py`.
- Un nouveau message JSON-RPC `id` par requête : `src/mcp/shared/jsonrpc_dispatcher.py`.
- Une `502` provenant de l’équilibreur de charge apparaît comme `MCPError` avec le code `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, sur Microsoft Learn :

- [Vue d’ensemble de l’entrée](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [affinité de session](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  et [paramètres d’entrée de l’environnement](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Règles de mise à l’échelle et limites des réplicas](https://learn.microsoft.com/azure/container-apps/scale-app),
  [sondes d’intégrité](https://learn.microsoft.com/azure/container-apps/health-probes),
  et [montages de stockage Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Facturation et crédit gratuit](https://learn.microsoft.com/azure/container-apps/billing)
  et [variables d’environnement intégrées](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Délais d’expiration d’Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  et [limites des déclencheurs HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Créer des budgets](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  et [plafond quotidien de Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Tarifs : [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), et
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Les auteurs du cours ont compilé et vérifié avec lint `infra/main.bicep` (Bicep CLI 0.49.2,
sans avertissement) et analysé `infra/deploy.ps1` sans erreur. N’ont pas été vérifiés : un
déploiement du modèle, la création de l’image, l’exécution du script de déploiement,
le verrouillage de SQLite sur Azure Files, la suppression du budget, les requêtes KQL, le coût réel,
et la façon dont Container Apps ou Functions gèrent un long `subscriptions/listen`
flux.

## Et ensuite

Retournez au [labo 10, stratégies de déploiement](../README.md), ou consultez
[mettre à l’échelle une application MCP sans état](../../../05-AdvancedTopics/mcp-scaling/README.md)
pour découvrir des modèles adaptés à la production.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->