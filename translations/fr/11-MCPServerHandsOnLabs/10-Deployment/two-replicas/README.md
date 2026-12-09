# Exécuter le même appel sur deux réplicas réels

> Cette leçon cible la [spécification MCP 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).

Cet atelier facultatif prolonge le [lab 10, stratégies de déploiement](../README.md)&#46; Vous démarrez
deux serveurs MCP dans des processus distincts du système d’exploitation, placez un proxy à répartition cyclique
devant eux et leur attribuez un magasin partagé&#46; Ensuite, vous en arrêtez un volontairement
et vérifiez que votre appelant ne s’en aperçoit pas&#46;

Imaginez un vestiaire avec deux préposés et un seul portant&#46; Le numéro de votre ticket se trouve
sur le portant, et non dans la mémoire d’un préposé, donc l’un ou l’autre peut récupérer votre
manteau&#46; Le préposé vérifie tout de même que le ticket vous appartient&#46; Si l’un des préposés
part en pause, l’autre continue à travailler avec le même portant&#46;

Prévoyez 45 à 60 minutes pour la partie locale&#46; La partie Azure est facultative&#46;

## Ce que vous allez apprendre

- Pourquoi un serveur 2026&#45;07&#45;28 n’a pas besoin d’affinité de session et ce qui la remplace&#46;
- Comment un identifiant fourni par le serveur reste lié à l’appelant qui l’a créé, sur
  chaque réplica&#46;
- Comment réessayer sans risque lorsqu’un réplica meurt après avoir validé l’opération &#58; un nouvel identifiant JSON&#45;RPC
  `id`, la même clé d’opération applicative et aucun effet secondaire en double&#46;
- Comment une `traceparent` W3C `_meta` dans
  permet de joindre des spans provenant de différents réplicas&#46;
- Comment mesurer la latence à froid et à chaud, les appels par réplica et les opérations sur le magasin, puis convertir ces nombres en une
  estimation des coûts *estimée*.
- Pourquoi un long `subscriptions/listen` flux et les limites de durée d’exécution sans serveur vont dans des
  directions différentes&#46;

## Prérequis

- Terminez [les requêtes sans état et les identifiants explicites](../../../03-GettingStarted/17-stateless-core/README.md).
  Cet atelier déplace ses réplicas en mémoire vers de vrais processus&#46;
- Lisez [les abonnements et les événements de changement](../../../03-GettingStarted/19-subscriptions/README.md)
  pour consulter le tableau comparatif plus loin dans cet atelier&#46;
- CPython 3.13.17 (la version cible du cours) et `mcp==2.3.0`&#46; Les exécutions consignées
  ci&#45;dessous utilisaient CPython 3&#46;13&#46;14 sous Windows&#46;
- Aucun Docker, compte cloud, API de modèle ni identifiant d’accès n’est nécessaire pour la partie locale&#46;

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
| `server.py` | Un réplica&#46; HTTP Streamable sans état `MCPServer` avec des réponses JSON&#46; Outils `create_basket`, `add_item`, et `view_basket`&#46; Associe un jeton porteur à un principal, ajoute `x-replica` et `x-replica-pid` des en&#45;têtes de réponse et expose `/healthz`. |
| `balancer.py` | Un proxy inverse à répartition cyclique&#46; Il n’associe jamais un appelant à un réplica&#46; S’il ne peut pas se connecter, il essaie le réplica suivant&#46; Si un réplica meurt après l’envoi de la requête, il renvoie `502` avec `x-upstream-error: after-send`, car il ne peut pas savoir si l’outil a validé l’opération&#46; |
| `fleet.py` | Démarre les deux réplicas et l’équilibreur sur des ports de bouclage éphémères, attend `/healthz` avec une échéance, puis arrête ou redémarre un réplica&#46; |
| `client.py` | Exécute le scénario, consigne quel réplica a traité chaque requête, réessaie sans risque et affiche les mesures&#46; |
| `cost_estimate.py` | Convertit les nombres mesurés en une estimation des coûts clairement étiquetée&#46; |
| `test_two_replicas.py` | Sept tests qui vérifient les invariants&#46; |
| `Dockerfile`, `../infra/` | Déploiement facultatif sur Azure Container Apps&#46; Non exécuté par les auteurs du cours&#46; |

L’équilibreur est un processus distinct plutôt qu’une répartition cyclique côté client&#46; Une
boucle côté client pourrait choisir elle&#45;même les réplicas, mais votre client connaîtrait alors
les réplicas, ce qui est précisément ce qu’un véritable équilibreur de charge masque&#46; Avec un proxy,
le client ne voit qu’une seule URL, comme ce serait le cas sur Azure&#46;

## Exécution

Depuis la racine du dépôt &#58;

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

Sous macOS ou Linux, utilisez `python3` si `python` ne se trouve pas dans votre chemin d’accès&#46;

### Résultat attendu

Les identifiants de processus, les ports, les identifiants de trace et les temps varient à chaque exécution&#46; L’ordre des réplicas
peut commencer par `B`&#46; Voici le résultat d’une exécution consignée &#58;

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

Chaque `[A#9:502 -> B#10:200]` journal de traces indique le réplica, le `id`JSON&#45;RPC et
le statut HTTP de chaque tentative&#46; Sous Windows, le code de sortie d’un processus arrêté est
`1`&#46; Le code de sortie `70` provient du crochet de test qui fait planter un réplica après qu’il a
validé l’opération&#46;

## Pourquoi l’affinité de session n’est pas nécessaire

La spécification fait de MCP un protocole sans état&#46; Dans
[la section Statelessness](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
les serveurs **NE DEVRAIENT PAS** exiger qu’un client réutilise la même connexion ou le même
processus, et l’état qui s’étend sur plusieurs requêtes **DOIT** être référencé par un
identifiant explicite que le client transmet à chaque requête&#46; Le transport
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
a supprimé les sessions au niveau du protocole &#58; il n’y a donc pas de `Mcp-Session-Id` sur lequel effectuer le routage&#46;

Votre code a donc deux tâches &#58;

1. **Conserver l’état en dehors du processus.** Les deux réplicas ouvrent le même fichier SQLite&#46;
   Chaque appel d’outil ouvre sa propre transaction courte, et les écritures utilisent
   `BEGIN IMMEDIATE`, afin que les deux processus n’entremêlent jamais des écritures incomplètes&#46;
2. **Autoriser chaque utilisation d’un identifiant.** `create_basket` renvoie un identifiant
   imprévisible `basket_id`, et le magasin enregistre le principal qui en est propriétaire
   &#46; `view_basket` et `add_item` recherchent le panier *et* son propriétaire&#46; bob
   obtient la même `Basket unavailable` réponse pour le panier de quelqu’un d’autre que pour un
   panier qui n’existe pas ; l’erreur ne confirme donc pas qu’un identifiant est
   valide&#46;

Puisque ces deux tâches sont gérées par le code et les données, le paramètre Azure Container Apps pour
[l’affinité de session](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
conserve sa valeur par défaut, `none`.

## Redémarrer un réplica tout en conservant l’état

`fleet.kill("A")` met fin au processus du réplica A&#46; La tentative de connexion de l’équilibreur
échoue, alors il envoie la requête à B, qui lit le panier dans le magasin&#46;
`fleet.restart("A")` démarre un nouveau processus avec un nouvel identifiant de processus et un nouveau
port, et l’équilibreur est informé de la nouvelle adresse&#46; Le réplica A redémarré traite alors un
panier dont il n’a jamais vu la création&#46; C’est la propriété de mise à l’échelle horizontale &#58; aucun réplica
ne possède quoi que ce soit&#46;

## Réessayer sans dupliquer les effets secondaires

Le cas d’échec dangereux est celui d’un réplica qui valide l’opération, puis meurt avant de
répondre&#46; Le crochet de test fait précisément cela pour l’appel `cheese` &#58;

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

Deux règles rendent la nouvelle tentative sûre &#58;

- **Un nouvel identifiant JSON&#45;RPC `id` pour chaque tentative.** L’ `id` associe uniquement une réponse
  à sa requête&#46; La spécification exige qu’il diffère de tout identifiant de requête
  dont l’expéditeur attend encore la réponse, et ne dit rien sur le fait que le travail
  a déjà été effectué ou non&#46; Le SDK attribue un nouvel identifiant `id` à chaque tentative &#58; n’utilisez donc pas
  l’ `id` pour détecter les doublons&#46;
- **La même clé d’opération pour une même intention.** `add_item` et
  `create_basket` exigent une `operation_key`&#46; Le magasin enregistre chaque clé, pour chaque
  principal, avec une empreinte des arguments et le résultat, dans la même
  transaction que la modification&#46; Une répétition avec les mêmes arguments renvoie le
  résultat enregistré avec `replayed: true`&#46; Une répétition avec des *arguments différents* est
  rejetée avec `Operation key already used for a different request`.

`client.py` ne réessaie que les outils en lecture seule ou les appels qui transmettent une clé d’opération&#46;
Les clés et les paniers expirent, ce qui permet de limiter la taille du magasin&#46;

## Corréler les traces sur plusieurs réplicas

La spécification réserve les champs `traceparent`, `tracestate`, ainsi que les clés `baggage` pour le W3C Trace Context&#46;
dans [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
pour le W3C Trace Context&#46; `client.py` envoie un seul identifiant de trace pour toute l’opération `cheese`
et un nouvel identifiant de span pour chaque tentative &#58;

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

L’équilibreur consigne l’identifiant de trace qu’il a transmis, et chaque réplica écrit une ligne de journal JSON
`tool_call` avec `trace_id`, `parent_span_id`, `jsonrpc_id`, et
`operation_key`&#46; Dans le résultat attendu, le réplica A a consigné la tentative validée
et le réplica B la relecture, toutes deux avec la trace
`ba68082fee58d280957fa593d06a6a0d`&#46; Recherchez cet identifiant pour obtenir les deux spans&#46;
Un `traceparent` mal formé est ignoré, et le réplica démarre une nouvelle trace&#46;

Cet atelier écrit des lignes de journal plutôt que d’exporter des spans OpenTelemetry, ce qui vous
permet de les lire sans collecteur&#46; Les noms de champs correspondent à ceux qu’un
exporteur enverrait&#46;

## Mesurer la latence, les appels et les opérations sur le magasin

Le tableau de latence comporte une ligne par processus de réplica *&#42;*, ; un réplica redémarré
obtient donc une nouvelle ligne &#58;

- **Démarrage, ms**: du lancement du processus jusqu’à ce qu’il soit sain `/healthz`.
- **À froid, ms**: la première requête MCP traitée par ce processus&#46;
- **Médiane à chaud, ms**: la médiane des requêtes restantes&#46;
- **Requêtes** et **opérations sur le magasin**: comptabilisées par le client, par chaque
  route du réplica `/stats` et par les lignes de journal&#46; Les tests vérifient que les
  trois concordent&#46;

Il s’agit de mesures de bouclage sur une seule machine&#46; Elles montrent où passe le temps,
par exemple au démarrage de l’interpréteur, mais ne représentent pas la latence du cloud&#46; Les tests vérifient
les invariants, et non des seuils de temps &#58; les deux réplicas ont traité des requêtes et l’état a été conservé&#46;

## Estimer les coûts à partir de vos mesures

`cost_estimate.py` est une **estimation**, présentée comme une pratique d’ingénierie&#46; Ce
n’est ni une facture, ni une liste de prix, ni une exigence du protocole &#58;

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Le cours ne fournit pas de prix, car ils changent et dépendent de la région et de la
devise&#46; Copiez `prices.example.json` vers `prices.json`, renseignez les tarifs unitaires
à partir des pages de tarification Azure liées, puis exécutez &#58;

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

L’estimation utilise des tailles de processeur virtuel et de mémoire correspondant à `infra/main.bicep`&#46; Elle
ne déduit pas l’allocation mensuelle gratuite, car celle&#45;ci est partagée par toutes les
applications de votre abonnement&#46; Une extrapolation linéaire surestime les ressources de calcul pour une application très sollicitée et
les sous&#45;estime lorsque `minReplicas` maintient des réplicas inactifs en cours d’exécution ; comparez donc l’estimation
avec les chiffres réels si vous déployez l’application&#46;

## Flux de longue durée et limites d’hébergement

Les appels d’outils courts conviennent à presque tous les hôtes&#46; Un `subscriptions/listen` flux est
différent &#58; il s’agit d’une requête dont la réponse reste ouverte&#46;

| Question | `subscriptions/listen` (protocole) | Azure Container Apps | Azure Functions, déclencheur HTTP |
| --- | --- | --- | --- |
| Quelle est la durée maximale d’une requête ? | Aucune limite imposée par le protocole&#46; Le flux reste ouvert jusqu’à ce que le client l’annule, que le serveur y mette fin ou que le transport se ferme&#46; | Le délai d’expiration des requêtes de l’entrée [est de 240 secondes](https://learn.microsoft.com/azure/container-apps/ingress-overview)&#46; L’entrée Premium, qui s’exécute sur un profil de charge dédié facturé, ajoute un [délai d’expiration des requêtes inactives de 4 à 30 minutes](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (&#40;4 par défaut&#41;&#46;). | Une fonction déclenchée par HTTP doit répondre dans un délai de [230 secondes](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) pour tous les plans&#46; Passé ce délai, l’appelant reçoit `502` tandis que la fonction continue de s’exécuter&#46; |
| Limite d’exécution distincte | Aucune&#46; | Aucune par requête au&#45;delà de l’entrée&#46; Les réplicas continuent de fonctionner jusqu’à leur réduction à zéro&#46; | Délai d’expiration de la fonction &#58; 5 minutes par défaut, 10 au maximum pour Consumption&#46; 30 minutes par défaut pour Flex Consumption, Premium et Dedicated&#46; |
| Que se passe&#45;t&#45;il lorsque le flux se termine de façon inattendue ? | Le [transport se ferme sans résultat final](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation)&#46; Le client peut se reconnecter, doit renvoyer `subscriptions/listen` la requête et devrait récupérer l’état actuel, car les notifications manquées ne sont pas rejouées&#46; | Mêmes règles de protocole&#46; Une réduction à zéro ou une nouvelle révision peut aussi mettre fin aux flux ouverts&#46; | Mêmes règles de protocole, mais ce cas se produit beaucoup plus souvent&#46; |
| Adapté à cet atelier | Non utilisé&#46; Les outils de cet atelier effectuent des appels courts&#46; | Convient aux appels courts&#46; Les flux longs nécessitent un client qui se reconnecte et récupère à nouveau les données&#46; | Les appels courts conviennent&#46; Un flux d’écoute de longue durée ne respecte pas la limite HTTP&#46; |

Les limites d’hébergement sont des caractéristiques des plateformes&#46; La décision d’accepter des reconnexions fréquentes relève
de la pratique d’ingénierie, et non d’une exigence du protocole&#46; Il n’a pas été vérifié si la limite de 240 secondes
de Container Apps interrompt un flux qui continue d’envoyer des événements
dans ce cas&#46; Testez&#45;le sur votre propre déploiement avant de vous y fier&#46;

## Facultatif &#58; déployer sur Azure Container Apps à moindre coût

> [!IMPORTANT]
> **Déploiement NON VÉRIFIÉ.** Les auteurs du cours ont compilé
> `infra/main.bicep` avec Bicep CLI 0&#46;49&#46;2 et effectué le lint, mais n’ont pas créé l’image ni
> déployez-le. Les étapes créent des ressources facturables : un registre de conteneurs de niveau Basic
> un compte de stockage, un espace de travail Log Analytics et une
> application conteneur. Un budget envoie des alertes, mais n'arrête pas les dépenses, et les données de coût
> peuvent avoir un retard de 8 à 24 heures. Supprimez tout une fois terminé.

`infra/main.bicep` permet de limiter la taille du déploiement :

- `minReplicas: 0` par défaut, ce qui permet à l'application de [descendre jusqu'à zéro](https://learn.microsoft.com/azure/container-apps/scale-app)
  et de n'entraîner aucun frais d'utilisation lorsqu'elle est inactive.
- `maxReplicas: 2`, le maximum autorisé par le modèle.
- Affinité de session `none`, mode à révision unique et 0,25 vCPU avec 0,5 Gio par
  réplique.
- Une limite d'ingestion quotidienne pour Log Analytics et une rétention de 30 jours.
- Un budget mensuel avec des alertes à 50 % et 90 % du coût réel et à 100 % du
  coût prévu.
- L'image est extraite à l'aide d'une identité managée, et des jetons porteurs aléatoires sont transmis comme
  secret. Le serveur refuse de démarrer hors de l'interface de bouclage avec les jetons
  de démonstration publics.

> [!WARNING]
> Le modèle monte le fichier SQLite depuis un partage Azure Files. Cela limite
> cet exercice à un seul élément mobile, mais SQLite sur un système de fichiers réseau
> n'est sûr que pour une faible concurrence, selon les
> [recommandations de SQLite](https://www.sqlite.org/useovernet.html). Pour du trafic réel,
> placez le même contrat de stockage dans une base de données managée.

Effectuez le déploiement avec PowerShell 7 et Azure CLI. `az acr build` crée l'image dans
Azure, vous n'avez donc pas besoin de Docker :

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Le script affiche l'URL MCP et définit `TWO_REPLICAS_TOKEN` et
`TWO_REPLICAS_BOB_TOKEN` dans votre session PowerShell sans les afficher.

Pour mesurer deux réplicas actifs, relevez le minimum uniquement pendant la mesure :

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Pour mesurer un démarrage à froid, attendez que l'application ait atteint zéro. La réduction du nombre de réplicas
intervient après un délai de refroidissement ; vérifiez avec
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Exécutez ensuite à nouveau le client. Sa première requête inclut le démarrage d'un réplica.

Les noms des réplicas proviennent de la variable d'environnement `CONTAINER_APP_REPLICA_NAME`.
Les opérations sur le stockage et la corrélation des traces proviennent des
[journaux de console dans Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring) :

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

Mesurez le coût réel dans le portail Azure : ouvrez **Gestion des coûts** > **Analyse des
coûts**, définissez l'étendue sur votre groupe de ressources, regroupez par **Compteur** et choisissez
la granularité quotidienne. Comparez avec le résultat de `cost_estimate.py` et ajustez
vos hypothèses. Attendez une journée pour que les données arrivent.

Supprimez tout :

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

La deuxième commande affiche `false` lorsque la suppression est terminée.

## Vérification

Exécutez les tests depuis `solution/python` :

```powershell
python -m pytest -q test_two_replicas.py
```

Résultat attendu : `7 passed`. Chaque test démarre sa propre paire de réplicas, donc la
suite prend une ou deux minutes. Ajoutez `-s` pour afficher le tableau de latence.

| Critère | Test |
| --- | --- |
| Les appels alternent entre deux processus, et un handle provenant d'un réplica fonctionne sur l'autre sans en-tête de session | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Un autre principal est refusé sur les deux réplicas, et une requête sans jeton obtient `401` | `test_other_principal_is_denied_on_either_replica` |
| Arrêter le réplica qui a créé un handle, continuer à travailler sur l'autre, redémarrer le premier et lire le même état sur les deux ; bob est toujours refusé | `test_recycling_a_replica_preserves_authorized_state` |
| Un plantage après la validation est retenté avec un nouvel `id` JSON-RPC et la même clé d'opération, sans élément dupliqué ; la réutilisation de la clé avec des arguments différents est refusée | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Un seul ID de trace relie l'équilibreur de charge et les deux réplicas ; un `traceparent` mal formé démarre une nouvelle trace | `test_traceparent_correlates_spans_across_replicas` |
| La latence à froid et à chaud, les requêtes par réplica et les opérations sur le stockage sont mesurées, comptées de trois façons et intégrées à une estimation étiquetée | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Un réplica lié au-delà de l'interface de bouclage refuse les jetons de démonstration publics | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Vérifiez votre compréhension :

- Pourquoi l'équilibreur de charge peut-il basculer en cas d'erreur de connexion, mais pas après avoir
  envoyé la requête ?
- Que se passerait-il si la nouvelle tentative réutilisait la clé d'opération, mais modifiait
  l'élément ?
- Quels nombres du tableau changeraient sur Azure, et lesquels resteraient
  identiques ?

## Provenance des sources

Spécification (2026-07-28) :

- [Absence d'état](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  et [contexte de trace `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Transport HTTP à flux](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Abonnements et annulation](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

SDK Python `mcp==2.3.0`
([version](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)) :

- `MCPServer(...)`, `tool()` et `streamable_http_app()` avec
  `stateless_http=True` et `json_response=True` :
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` transmet le `_meta` du client, y compris
  `traceparent` : `src/mcp/server/mcpserver/context.py` et
  `src/mcp/server/context.py`.
- Un nouvel `id` JSON-RPC par requête : `src/mcp/shared/jsonrpc_dispatcher.py`.
- Un `502` de l'équilibreur de charge apparaît comme `MCPError` avec le code `-32603` :
  `src/mcp/client/streamable_http.py`.

Azure, sur Microsoft Learn :

- [Vue d'ensemble de l'entrée](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [affinité de session](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  et [paramètres d'entrée de l'environnement](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Règles de mise à l'échelle et limites de réplicas](https://learn.microsoft.com/azure/container-apps/scale-app),
  [sondes d'intégrité](https://learn.microsoft.com/azure/container-apps/health-probes),
  et [montages de stockage Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Facturation et allocation gratuite](https://learn.microsoft.com/azure/container-apps/billing)
  et [variables d'environnement intégrées](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Délais d'expiration d'Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  et [limites des déclencheurs HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Créer des budgets](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  et [limite quotidienne de Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Tarifs : [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/) et
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Les auteurs du cours ont compilé et vérifié avec lint `infra/main.bicep` (Bicep CLI 0.49.2,
aucun avertissement) et analysé `infra/deploy.ps1` sans erreur. Non vérifiés : le
déploiement du modèle, la création de l'image, l'exécution du script de déploiement,
le verrouillage SQLite sur Azure Files, la suppression du budget, les requêtes KQL, le coût réel,
et le comportement de Container Apps ou Functions face à un flux `subscriptions/listen`
de longue durée.

## Et ensuite

Revenez au [laboratoire 10, stratégies de déploiement](../README.md), ou consultez
[mettre à l'échelle une application MCP sans état](../../../05-AdvancedTopics/mcp-scaling/README.md)
pour découvrir des modèles de production.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->