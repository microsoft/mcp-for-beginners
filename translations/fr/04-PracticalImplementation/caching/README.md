# Mettre en cache un catalogue sans partager les données d’un locataire

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** Intermédiaire. **Durée estimée :** 45–60 minutes, sans compter la configuration
et les téléchargements. Utilisez CPython `3.13.17` et le SDK officiel `mcp` `2.3.0`.

Avant de commencer, suivez la [leçon sur la pagination](../pagination/README.md).
Elle utilise la même idée de catalogue et les mêmes commandes.

Découvrez comment un serveur indique aux clients combien de temps un résultat reste à jour et qui peut
le réutiliser. Observez ensuite le client du SDK servir les lectures répétées depuis son cache. Le
[serveur](../../../../04-PracticalImplementation/caching/server.py) et le [client](../../../../04-PracticalImplementation/caching/client.py) exécutables utilisent le SDK officiel.
Un [portage TypeScript](typescript/README.md) exécute les mêmes scénarios avec le SDK
TypeScript.

## Objectifs pédagogiques

- Définir `ttlMs` et `cacheScope` sur un résultat, ou les remplir à partir d’une indication globale du serveur.
- Prévoir quels appels du client atteignent le serveur et lesquels sont servis depuis le cache,
  et le prouver en comptant les requêtes.
- Choisir des valeurs `cache_mode` pour un appel unique : `use`, `refresh` ou `bypass`.
- Conserver les résultats privés dans un seul contexte d’autorisation lorsque le cache
  est partagé.
- Invalider une entrée encore valide à la réception d’une notification de modification, et ne jamais mettre en cache
  une nouvelle tentative MRTR (multi-round-trip).
- Mesurer la stabilité du préfixe d’invite séparément du taux de succès du cache du catalogue.

## Pourquoi mettre en cache ?

Un client demande souvent la même liste ou la même ressource plusieurs fois : avant chaque
tour du modèle, après une reconnexion ou lorsqu’un utilisateur ouvre un panneau. Si la réponse
n’a pas changé, chaque requête gaspille du temps et des ressources serveur. La
[spécification de mise en cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) permet au serveur d’ajouter deux indications à un résultat complet :

| Champ | Signification | Exemple dans cette leçon |
| --- | --- | --- |
| `ttlMs` | Pendant combien de millisecondes le client peut considérer le résultat comme à jour. `0` signifie qu’il est immédiatement périmé. | Liste du catalogue : `60000`. État en direct : `0`. |
| `cacheScope` | `"public"` si le résultat ne contient aucune donnée propre à l’utilisateur, `"private"` dans le cas contraire. | Éléments du catalogue : `public`. Profil : `private`. |

Les serveurs **doivent** inclure ces indications dans les résultats complets de
`server/discover`, des quatre méthodes de liste et de `resources/read`. Un
résultat `input_required` issu d’un
[échange en plusieurs allers-retours](../../03-GettingStarted/18-multi-round-trip/README.md)
ne peut pas être mis en cache.

### Un TTL n’est pas un intervalle d’interrogation

Considérez `ttlMs` comme une date limite de consommation, pas comme un réveil. Le client vérifie
la fraîcheur lorsqu’il a besoin des données et ne les récupère à nouveau que si la copie est périmée.
La spécification indique que les clients **NE DEVRAIENT PAS** considérer le TTL comme un intervalle d’interrogation
déclenchant des récupérations automatiques en arrière-plan. Les implémentations qui choisissent de
procéder à des interrogations **DOIVENT** appliquer une temporisation aléatoire et un délai progressif.

Le test à froid, à chaud et après expiration permet de le vérifier : lorsqu’une entrée expire, le
compteur de requêtes ne change pas tant que votre code ne lit pas à nouveau l’entrée.

## Exécuter l’exemple complet

Depuis ce répertoire, utilisez Python `3.13.17` :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Le client démarre le serveur en tant que sous-processus, lit certaines ressources plusieurs
fois et affiche les réponses obtenues. Chaque réponse du serveur porte un nombre qui
augmente à chaque lecture atteignant le serveur. Si un nombre se répète, cela signifie que le
client a servi cette lecture depuis son cache :

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

La sortie réelle est indentée sur davantage de lignes. Interprétez-la ainsi :

- La deuxième lecture de l’élément est un succès du cache, elle répète donc la réponse 1.
- L’état en direct a `ttlMs: 0`, les deux lectures atteignent donc le serveur.
- La troisième lecture du profil utilise `cache_mode="refresh"`. Elle récupère la réponse 5
  et la stocke, la quatrième lecture réutilise donc la réponse 5.

Si PowerShell bloque l’activation, exécutez `.\.venv\Scripts\python.exe` à la place
de `python` pour chaque commande.

## Comprendre le serveur

[server.py](../../../../04-PracticalImplementation/caching/server.py) utilise le SDK de bas niveau `Server` et définit les indications de deux
façons :

- **Indication globale du serveur.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  remplit les deux champs sur chaque page `resources/list`. La spécification exige
  que chaque page d’une même liste utilise le même `cacheScope`, et une indication globale du serveur
  garantit cette cohérence.
- **Valeurs par résultat.** Le gestionnaire `resources/read` renvoie `ttl_ms` et
  `cache_scope` pour chaque `ReadResourceResult`, car chaque URI nécessite
  des valeurs différentes. Un champ défini par le gestionnaire a toujours priorité sur une
  indication globale du serveur.

| Ressource | `ttlMs` | `cacheScope` | Pourquoi |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Identique pour tout le monde et change rarement. |
| `account://profile` | `30000` | `private` | Le contenu dépend de la personne qui le demande. |
| `status://live` | `0` | `private` | Change à chaque lecture. |
| `report://export` | `30000` | `private` | Demande un format au moyen d’un échange en plusieurs allers-retours préalable. Le client ne le met jamais en cache, quelles que soient les indications. |

`resources/list` renvoie ces six ressources par groupes de trois, la deuxième
page a donc le curseur `catalog-v1:3`. Le texte du profil et du rapport nomme
l’appelant que `build_server(caller=...)` reçoit. Cet argument représente
l’identité résolue par votre intergiciel d’authentification ; sa valeur par défaut est « l’utilisateur
connecté ».

Choisissez `public` uniquement lorsque le résultat ne contient rien de spécifique à l’appelant.
Une passerelle ou un proxy partagé peut servir un résultat public à n’importe quel utilisateur, même si la
requête d’origine était authentifiée.

## Comprendre le client

Le SDK `Client` met en cache par défaut. `Client(server, mode="2026-07-28")` utilise un
magasin privé en mémoire pour ce client et respecte les indications du serveur. Maintenez
son contexte d’autorisation inchangé pendant toute la durée de vie du client, même sans
magasin partagé. Passez `cache=None` pour désactiver la mise en cache.

Le client ne met en cache que :

- La **première page** de `tools/list`, `prompts/list`, `resources/list` et
  `resources/templates/list`. Les pages suivantes avec un curseur atteignent toujours
  le serveur. Un curseur de chaîne vide est considéré comme un curseur, et non comme la première
  page.
- Les résultats `resources/read`, indexés par URI.

Un appel qui passe `meta` atteint toujours le serveur, puis remplace l’entrée
en cache.

### Ne jamais mettre en cache une nouvelle tentative MRTR

Un [échange en plusieurs allers-retours](../../03-GettingStarted/18-multi-round-trip/README.md)
répond à une requête avec `resultType: "input_required"`, puis le client réessaie
avec `inputResponses` et `requestState`. La spécification indique que les résultats intermédiaires
avec `resultType: "input_required"` ne peuvent pas être mis en cache et ne comportent aucune
indication de mise en cache. Elle précise également que les résultats produits en réessayant une requête au moyen
du mécanisme de requêtes à plusieurs allers-retours, c’est-à-dire les requêtes contenant
`inputResponses` ou `requestState`, **NE DOIVENT PAS** être mis en cache, car ils dépendent
d’entrées qui ne font pas partie de la clé du cache.

`report://export` montre pourquoi. Son résultat final contient `ttlMs: 30000` et
`cacheScope: "private"`, mais le texte dépend du format choisi par l’utilisateur.
Si le client le mettait en cache avec l’URI seule, la lecture suivante réutiliserait la
réponse précédente sans poser à nouveau la question.

Le client du SDK Python respecte cette règle pour vous. Il ne met jamais en cache un résultat
obtenu via `input_required`, et un appel que vous initialisez avec
`input_responses` ou `request_state` atteint toujours le serveur sans
lire ni écrire dans le cache. Chaque aller-retour compte comme une requête réelle : deux
lectures de `report://export` atteignent le serveur quatre fois.

### Choisir un mode de cache

Chaque appel pouvant être mis en cache accepte un `cache_mode` :

| `cache_mode` | Lit le cache ? | Écrit dans le cache ? | À utiliser quand |
| --- | --- | --- | --- |
| `"use"` (par défaut) | Oui | Oui | Lectures normales. |
| `"refresh"` | Non | Oui | Vous savez que les données ont changé, par exemple après votre propre écriture. |
| `"bypass"` | Non | Non | Vous avez besoin d’une réponse ponctuelle à jour sans perturber le cache. |

### Quand les entrées sont évincées

Le TTL n’est pas le seul facteur qui rend une entrée périmée. Le client évince également :

- La première page d’une liste lorsqu’un curseur de continuation renvoie `-32602`
  (`Invalid Params`). La spécification indique que si un curseur devient
  invalide, le client **DEVRAIT** supprimer toutes les pages mises en cache et les récupérer à nouveau
  depuis le début.
- Une liste ou une ressource lorsqu’un événement de modification correspondant arrive sur un
  flux `subscriptions/listen`. La
  [leçon sur les abonnements](../../03-GettingStarted/19-subscriptions/README.md)
  présente le flux lui-même.

### Invalider à la réception d’une notification de modification

La spécification indique que lorsqu’une notification pertinente est reçue alors qu’une réponse mise en cache
est toujours à jour, la notification **invalide** la réponse mise en cache,
qui doit alors être considérée comme immédiatement périmée. Dans `2026-07-28`, les notifications de modification
arrivent sur un flux `subscriptions/listen`, vous ne les recevez donc
que lorsqu’un bloc `client.listen(...)` est ouvert.

Dans le SDK Python, cette invalidation est **automatique**. Vous n’écrivez aucun
code d’éviction. Tant qu’un flux d’écoute est ouvert, le client évince les entrées correspondantes
avant que votre boucle ne reçoive l’événement :

| Événement | Entrées évincées par le SDK |
| --- | --- |
| La liste des outils a changé | La première page `tools/list` mise en cache. |
| La liste des invites a changé | La première page `prompts/list` mise en cache. |
| La liste des ressources a changé | Les premières pages `resources/list` et `resources/templates/list` mises en cache. Une modification de liste n’évince pas les entrées `resources/read`. |
| Une ressource a été mise à jour | L’entrée `resources/read` mise en cache pour cette URI uniquement. |

Ainsi, la lecture suivante après l’événement atteint le serveur exactement une fois, et la
lecture d’après bénéficie à nouveau du cache. Si vous êtes informé d’une modification par un autre moyen,
comme un webhook, passez vous-même `cache_mode="refresh"` lors de la lecture suivante.

`build_server(bus=...)` relie un gestionnaire `subscriptions/listen` à un
bus d’événements en mémoire, afin que les tests puissent publier une modification alors qu’une entrée est
encore à jour.

## Partager un magasin de cache en toute sécurité

Une passerelle ou un hôte multi-utilisateur qui partage un magasin doit séparer les **contextes
d’autorisation**, et pas seulement les utilisateurs. Un même sujet peut avoir des portées,
locataires, identifiants ou autorisations effectives différents. La spécification indique que les caches privés
**ne doivent pas** être partagés entre des contextes d’autorisation, y compris
lorsque les jetons d’accès sont différents.

L’assistant `AuthorizationContext` de [client.py](../../../../04-PracticalImplementation/caching/client.py) crée une partition
à partir de l’émetteur, du sujet, du locataire, de l’audience, des portées effectives, de l’identité de l’identifiant
et de la révision de la politique d’autorisation. Il trie les portées avant de hacher
les champs, afin que leur ordre ne modifie pas la partition.

Cet exemple de configuration exécutable utilise des **données de test**, et non une
authentification réelle. Dans une application, renseignez chaque champ à partir d’un intergiciel
d’authentification et d’autorisation de confiance, après qu’il a validé les identifiants
et résolu les autorisations effectives :

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` est obligatoire avec un magasin personnalisé. N’utilisez jamais uniquement l’identifiant du principal,
  et ne faites pas confiance à `clientInfo`, à un argument d’outil ou à des revendications de jeton non validées pour
  le choisir. Hacher des champs ne valide pas les identifiants et n’accorde aucune autorisation.
- `credential_id` est un identifiant opaque attribué par un intergiciel de confiance à
  un identifiant validé. Modifiez-le lors de la rotation du jeton, même si le sujet
  et les portées ne changent pas. Ne placez pas de jetons porteurs dans les clés de cache ni dans les journaux.
- `policy_revision` change lorsque l’autorisation effective change, par exemple lors d’une
  révocation d’autorisation sans nouveau jeton. Cet exemple utilise une politique fondée sur les portées ;
  incluez tous les rôles ou revendications supplémentaires dont dépend votre politique, ou
  désactivez la réutilisation du cache si vous ne pouvez pas identifier de façon fiable les contextes équivalents.
- Construisez un nouvel `Client` avec la nouvelle partition chaque fois que **l’un quelconque** de ces
  champs de contexte change, y compris lorsque les portées diminuent pour un même sujet.
  Ne réutilisez pas l’ancien client après une modification d’autorisation.
- `target_id` identifie le serveur. Il est requis avec un magasin personnalisé lorsque
  le serveur n'est pas une URL, par exemple un sous-processus stdio.

Authentifiez et autorisez avant de rechercher des données privées mises en cache. Un TTL
ne prolonge pas la validité d'un justificatif d'identité, et `cacheScope` ne remplace pas
les contrôles d'accès par ressource. Le texte de profil et les valeurs de contexte de cet atelier sont
des données de test ; l'atelier n'implémente ni validateur de jetons ni service d'autorisations.

> [!WARNING]
> `share_public=True` sert les entrées que le serveur a marquées `"public"` à chaque
> partition qui l'active également. Activez-le uniquement pour les serveurs auxquels vous faites confiance
> pour étiqueter correctement leurs résultats. Un résultat privé mal étiqueté divulguerait des données
> entre utilisateurs. Les entrées privées ne sont jamais partagées, quel que soit ce paramètre.

## Compter les requêtes qui parviennent au serveur

Un test du cache qui inspecte uniquement l'état du client peut réussir alors que le client
appelle toujours le serveur, ou alors qu'il sert les données d'un appelant à un autre. Le serveur de l'atelier
enregistre chaque requête reçue par ses gestionnaires, sous forme de paires `(method, cursor or
URI)` dans `Counters.requests`. Le port TypeScript conserve le même enregistrement
dans `RequestLog`. Chaque test vérifie cet enregistrement et utilise une horloge de test
au lieu d'attendre l'expiration d'un TTL.

| Scénario | Requêtes qui parviennent au serveur | Test Python | Test TypeScript |
| --- | --- | --- | --- |
| Lecture à froid | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Lecture à chaud dans le délai TTL | 0 de plus | Même test | Même test |
| Lecture après expiration | 1 de plus à la lecture suivante. L'expiration à elle seule n'envoie rien. | Même test | Même test |
| Curseurs distincts | 1 pour la première page, puis 1 pour chaque appel de continuation, même pour un curseur répété | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Curseur vide `""` | 1, envoyé comme curseur. La première page mise en cache n'est pas servie. | Même test Python, et [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Changement d'appelant sur un magasin partagé | 1 par contexte d'autorisation pour le profil privé, soit 2 pour deux appelants. Aucun des deux appelants ne voit jamais l'entrée de l'autre. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Liste de ressources modifiée alors que la liste est encore fraîche | 1 de plus, une seule fois. Les lectures ultérieures sont de nouveau à chaud, et les entrées de lecture restent en cache. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Ressource mise à jour | 1 de plus pour cet URI uniquement | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| Échange MRTR ou nouvelle tentative avec graine | À chaque tour, à chaque fois : 2 par lecture terminée, 1 par nouvelle tentative avec graine | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

Le [port TypeScript](typescript/README.md) présente quelques différences que vous pouvez
constater dans les décomptes. Son client parcourt toutes les pages lors d'un appel
`listResources()` sans curseur et met en cache la liste combinée ; une première lecture de liste à froid envoie donc deux
requêtes ici. Il n'évince pas les pages mises en cache lors de `-32602`, l'atelier les actualise donc
lui-même. Son `readResource()` met également en cache un résultat obtenu via
`input_required` ; l'atelier TypeScript effectue donc les tours MRTR en dehors du cache.

### Mesurer séparément la stabilité du préfixe de prompt

Un succès dans le cache du catalogue évite une requête MCP. Le cache de prompt d'un fournisseur de modèles
fait autre chose : il réutilise le travail uniquement si le début du prompt est
identique octet pour octet à la fois précédente. Ce sont deux mesures différentes, alors
mesurez-les séparément.

[client.py](../../../../04-PracticalImplementation/caching/client.py) rend le catalogue pour un prompt de modèle avec
`catalog_prompt_prefix()`. Il conserve l'ordre du serveur et exclut
tout ce qui varie d'une récupération à l'autre. Sur cinq tours de modèle (à froid, à chaud, après expiration,
après une modification de la liste, puis de nouveau à chaud),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
enregistre les deux mesures :

| Mesure | Résultat sur cinq tours | Pourquoi |
| --- | --- | --- |
| Taux de succès du cache du catalogue | 2 lectures de première page sur 5 | L'expiration et la modification de la liste imposent toutes deux une nouvelle récupération. |
| Préfixe de prompt stable | 1 préfixe distinct | Le contenu du catalogue n'a pas changé ; une nouvelle récupération produit donc les mêmes octets. |
| Préfixe avec horodatage de récupération | 5 préfixes distincts | Une valeur volatile empêche la réutilisation du cache de prompt, même en cas de succès du cache. |

Un faible taux de succès du catalogue n'empêche pas nécessairement de réutiliser le cache de prompt, et un
taux élevé ne le garantit pas. Bonne pratique : générez le texte destiné au modèle uniquement à partir
du contenu du catalogue, dans un ordre stable, et excluez les horodatages et les identifiants de requête
du préfixe de prompt. La mise en cache des prompts relève du fournisseur de modèles,
pas de MCP, et cet atelier n'appelle aucun modèle ni ne mesure le cache d'un fournisseur.

### Prouver que le test d'isolation peut échouer

Bonne pratique : après avoir écrit un test d'isolation, cassez le code qu'il protège et
vérifiez que le test échoue pour la raison attendue. Dans
[client.py](../../../../04-PracticalImplementation/caching/client.py), faites en sorte que `cache_partition()` renvoie la même chaîne pour
chaque contexte, puis exécutez :

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob reçoit alors le profil mis en cache d'Alice, et le test échoue. La sortie
contient :

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Annulez la modification et relancez le test avant de continuer. Un test qui réussit toujours
avec une partition constante ne prouve pas que les appelants sont isolés les uns des autres.

## Valider le comportement

Les [tests de mise en cache](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) exécutent de vrais clients SDK
contre ce serveur. Ils utilisent une horloge de test au lieu d'attendre. Ils
vérifient que :

- L'indication de liste est respectée jusqu'à ce que `ttlMs` se soit écoulé exactement, puis la liste est récupérée de nouveau.
- Les pages de continuation parviennent toujours au serveur, et un curseur périmé évince la
  première page mise en cache.
- `ttlMs: 0`, `refresh` et `bypass` se comportent comme décrit dans le tableau ci-dessus.
- Dans un magasin partagé, un deuxième principal récupère de nouveau les résultats privés. Avec
  `share_public` activé sur les deux clients, les résultats publics sont réutilisés, mais
  pas les résultats privés.
- Le même sujet réutilise une entrée privée uniquement avec le même contexte d'autorisation.
  Une portée réduite, un justificatif d'identité renouvelé, une révision de politique modifiée
  ou un autre locataire imposent chacun une nouvelle lecture, même avec `share_public=True`.
- Les lectures à froid, à chaud et après expiration, les curseurs distincts, le changement d'appelant, la modification de liste,
  la mise à jour d'une ressource et les tours MRTR envoient exactement le nombre de requêtes indiqué dans le
  [tableau du nombre de requêtes](#count-the-requests-that-reach-the-server).
- La stabilité du préfixe de prompt est mesurée séparément du taux de succès du cache du catalogue :
  un seul préfixe sur cinq tours, alors que deux seulement d'entre eux utilisent le cache.
- Le client documenté affiche la sortie montrée plus haut.

Les [tests de pagination](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) vérifient que
un curseur vide et un curseur omis sont traités séparément.

Depuis ce répertoire, exécutez la suite Python :

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Pour exécuter les mêmes scénarios en TypeScript, suivez le
[port TypeScript](typescript/README.md).

## Poursuivre l'apprentissage

**Vérification :** Un serveur renvoie `ttlMs: 300000` pour `tools/list`. Votre
client doit-il appeler `tools/list` toutes les cinq minutes ? Non. Le TTL indique au client combien de temps
sa copie reste fraîche. Récupérez de nouveau la liste lorsque vous en avez besoin et que la
copie est périmée.

Ensuite, découvrez comment les événements de modification remplacent l'interrogation périodique dans la
[leçon sur les abonnements](../../03-GettingStarted/19-subscriptions/README.md), ou
revenez à [l'implémentation pratique](../README.md).

## Provenance des sources

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py` et `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` et `@modelcontextprotocol/server@2.4.0`
  pour le [port TypeScript](typescript/README.md).
- [Spécification de mise en cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  et le [journal des modifications du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Spécification de pagination](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->