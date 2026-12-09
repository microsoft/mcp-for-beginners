# Pagination et grands ensembles de résultats

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** intermédiaire. **Durée estimée :** 45–90 minutes, sans compter la configuration
et les téléchargements. Utilisez CPython `3.13.17` et le SDK officiel `mcp` `2.3.0`.

Avant de commencer, terminez [l’implémentation pratique](../README.md) ou soyez
à l’aise avec l’exécution d’un client et d’un serveur Python via l’entrée/sortie standard
(`stdio`). Un curseur est un signet fourni par le serveur pour la page suivante ; un
curseur opaque est une valeur que le client traite comme une valeur non interprétée.

Apprenez à renvoyer des pages limitées, à transmettre un curseur opaque, à préserver un ordre stable
et à rejeter les curseurs invalides. Le
[serveur](../../../../04-PracticalImplementation/pagination/server.py) et le [client](../../../../04-PracticalImplementation/pagination/client.py) exécutables utilisent le SDK officiel.

## Pourquoi paginer ?

Renvoyer une base de données ou un répertoire entier peut épuiser la mémoire, retarder la première
réponse utile et dépasser le contexte ou le budget de requêtes d’un client. Récupérez et
traitez une page limitée à la fois.

MCP prend en charge la pagination par curseur pour `tools/list`, `resources/list`,
`prompts/list` et `resources/templates/list`. Une page contient des entrées et,
lorsqu’il existe une autre page, `nextCursor`. Le client envoie cette valeur exacte comme
`cursor` dans la requête suivante. L’absence de `nextCursor` ou sa valeur null met fin au parcours.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Exécuter l’exemple complet

Depuis ce répertoire, utilisez Python `3.13.17` :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Le client lance son propre sous-processus et affiche les noms des douze éléments au format JSON.
La suite de tests couvre ce catalogue, un scénario de curseur vide, le labo de mise en cache
et l’exemple Python pratique.
Recherchez `"items": ["Item 001", ... "Item 012"]` et
`"supported_versions"` contenant `2026-07-28`. Le JSON exact est affiché sur
une seule ligne. Pour interrompre l’exécution plus tôt, appuyez sur Ctrl+C.

Si PowerShell bloque l’activation, utilisez directement l’interpréteur :
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
puis `.\.venv\Scripts\python.exe client.py` et
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` après
l’installation. Si un import échoue, vérifiez que la commande d’installation a réussi
dans l’environnement actif.

**Dépannage sous Windows :** la découverte peut expirer même avec
`PYTHONUNBUFFERED=1`. Si le client ou les tests expirent en attendant
`server/discover`, vérifiez les versions de Python et de `mcp`, consignez l’erreur,
et ne supposez pas que le catalogue a été parcouru.

Le catalogue est public, immuable et volontairement petit : douze ressources
servies par pages de quatre. Il ne démontre pas les performances d’une base de données ni
l’autorisation. Les deux points de terminaison sont des processus locaux stdio, pas des services distants.

## Comprendre l’implémentation

### Rappels du serveur

[server.py](../../../../04-PracticalImplementation/pagination/server.py) utilise le rappel `on_list_resources` du SDK de bas niveau
parce qu’il doit contrôler explicitement la pagination. Un rappel est une fonction que le
SDK appelle à la réception d’une requête. Ce rappel reçoit les paramètres de
pagination et renvoie un `ListResourcesResult`. Le SDK ajoute les
détails du serveur et les indications de cache : privé signifie que le résultat n’est pas destiné à un cache partagé,
et une durée de vie nulle signifie qu’il ne doit pas être réutilisé comme un nouveau résultat.

Le serveur reconnaît uniquement les signets exacts qu’il peut émettre pour la version
`v1` du catalogue. Il ne convertit jamais une entrée arbitraire en décalage de liste sans vérification.
Un curseur vide, mal formé, hors plage ou périmé renvoie `-32602`
(`Invalid Params`), au lieu de redémarrer silencieusement à la première page. Ce
serveur n’émet jamais `""` ; ici, un curseur vide est donc simplement un curseur qu’il n’a pas
émis. Un autre serveur peut émettre `""` comme curseur valide ; voir
[Distinguer un curseur vide d’un curseur omis](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` ne résout que les URI présentes dans le même catalogue ; un élément
inconnu renvoie également `-32602`.

La représentation sous forme de chaîne de ces signets ne constitue pas une API client. Les clients
ne doivent ni l’analyser, ni l’incrémenter, ni fabriquer leurs propres signets.

### Parcours côté client

[client.py](../../../../04-PracticalImplementation/pagination/client.py) sélectionne le protocole actuel et envoie
`server/discover` pour demander les capacités prises en charge par le serveur. Le SDK contient aussi un
résultat de découverte prérempli lorsqu’une version est sélectionnée. Ce résultat local
ne prouve pas à lui seul que le serveur a reçu une requête ; le client vérifie et
utilise donc la réponse réelle.

Le parcours procède ensuite ainsi :

1. Demande la première page sans curseur.
2. Traite les entrées renvoyées et lit leurs ressources.
3. Renvoie `next_cursor` sans le modifier.
4. S’arrête uniquement lorsqu’il n’y a plus de curseur suivant. La vérification est `cursor is None`, donc
   un curseur sous forme de chaîne vide poursuit le parcours.
5. Rejette un curseur répété au lieu de boucler indéfiniment.

Le helper `iter_pages(client)` de [client.py](../../../../04-PracticalImplementation/pagination/client.py) implémente les étapes 1,
3, 4 et 5, et renvoie les pages une par une.

Cette petite démonstration accumule les noms des douze éléments pour produire un affichage lisible.
Pour les grands ensembles de données, traitez ou renvoyez chaque page dans la boucle au lieu de
conserver toutes les entrées. Limitez également le nombre total de pages, le temps écoulé et les
lectures des ressources en aval en fonction du budget de votre application.

## Distinguer un curseur vide d’un curseur omis

Une requête sans `cursor` demande la première page. Une requête avec
`cursor: ""` demande la page que le serveur a désignée par la chaîne vide.
Ce sont des requêtes différentes, à traiter différemment.

La [spécification de pagination](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
indique :

- Les clients **DOIVENT** traiter les curseurs comme des jetons opaques.
- Une chaîne vide est un curseur valide et ne **DOIT DONC PAS** être traitée comme la
  fin des résultats.
- Les clients **DEVRAIENT** traiter un `nextCursor` manquant comme la fin des résultats.
- Les curseurs invalides **DEVRAIENT** entraîner une erreur avec le code `-32602`.
- Les clients **NE DOIVENT PAS** supposer une taille de page fixe.

La [spécification de mise en cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
ajoute que les serveurs **DOIVENT** appliquer le même `cacheScope` à toutes les pages de réponse
d’une même requête de liste.

Exercice : en Python, comparez le curseur à `None`. `if not cursor` et
`if cursor:` traitent tous deux `""` comme « plus aucune page », ce qui interrompt le parcours trop tôt
et supprime silencieusement le reste de la liste. En TypeScript, comparez avec
`undefined` au lieu de tester la valeur de vérité.

Les [tests de pagination](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) utilisent un petit
serveur de test dont le premier `nextCursor` est `""`. Ils vérifient chaque cas
séparément :

| Test | Requête | Ce que cela démontre |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Aucun curseur | Le serveur renvoie la première page, et son `nextCursor` est `""`, ce qui signifie qu’il y a d’autres résultats. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Le serveur renvoie la deuxième page, pas la première. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Le parcours n’envoie aucun curseur, puis `""`, puis `page-3`, renvoie les cinq éléments, et chaque page a le même `ttlMs` et le même `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Première page mise en cache, puis `cursor: ""` | Le client SDK n’a mis en cache que la page sans curseur. La requête `""` est tout de même parvenue au serveur. |

Pour vérifier vous-même les tests, remplacez `if cursor is None` dans `iter_pages` par
`if not cursor` et exécutez-les. Le test de parcours échoue, car seule la première
page est récupérée. Annulez ensuite la modification.

## Choisir une stratégie de curseur

| Données | Approche adaptée | Limitation importante |
| --- | --- | --- |
| Catalogue immuable | Signets exacts avec version | Rejeter les versions périmées |
| Table évolutive | Clé stable et critère de départage | Définir le comportement pour les insertions et suppressions |
| Rapport d’instantané, figé à un instant donné | ID d’instantané et dernière clé | Expirer les instantanés conservés |
| Requête privée | État protégé et lié à l’appelant | Réautoriser chaque page |

Lorsque plusieurs lignes partagent une valeur de tri, un critère de départage est une valeur unique supplémentaire,
comme un ID d’élément, qui leur attribue un ordre cohérent.

Opaque ne signifie ni chiffré ni impossible à deviner. Un curseur n’est ni une authentification
ni une autorisation de lire un élément. Base64 représente les données sous forme de texte et se
décode facilement ; ce n’est pas du chiffrement. Base64 ne garantit à lui seul ni l’intégrité ni
la confidentialité. Pour les données sensibles, liez tout état de curseur à l’appelant vérifié,
à la requête, à l’ordre de tri, à la version de l’ensemble de données et à son expiration. Rejetez tout état altéré ou
expiré et évitez d’inclure des secrets dans les curseurs.

Pour les bases de données, appliquez le tri, le filtrage et les limites de page à la source des données.
Charger toutes les lignes puis en extraire une tranche ne résout pas la pression sur la mémoire.
Ne supposez pas que l’ordre d’itération d’un répertoire reste stable d’une requête de page à l’autre.

## Valider le comportement

Les [tests de protocole](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) utilisent de véritables clients SDK
et des sous-processus. Ils vérifient :

- Les trois pages sont limitées, ordonnées, complètes et sans chevauchement.
- La dernière page n’a pas de curseur de continuation.
- Une requête répétée de la première page est déterministe.
- Les curseurs invalides et périmés échouent au lieu de renvoyer une page qui semble valide.
- Les ressources répertoriées peuvent être lues ; les ressources inconnues échouent.
- Les types de résultats actuels et les champs de cache sont présents.

Les [tests de pagination](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) vérifient
séparément les curseurs omis et les curseurs sous forme de chaîne vide, comme décrit dans
[Distinguer un curseur vide d’un curseur omis](#tell-an-empty-cursor-from-an-omitted-one).
Depuis ce répertoire, exécutez les deux fichiers :

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Avec la [configuration de l’interface CLI Inspector](../README.md#inspector-cli-setup), exécutez :

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

La commande de liste d’Inspector peut suivre automatiquement les curseurs et afficher les
douze entrées. Utilisez les tests SDK pour examiner les pages individuelles de quatre entrées.

## Poursuivre l’apprentissage

**Vérification :** pourquoi un client doit-il renvoyer `nextCursor` sans le modifier ? Le serveur
est seul à connaître le sens du signet ; le créer ou le modifier peut sélectionner la
mauvaise page ou provoquer une erreur de curseur invalide.

Vous avez parcouru trois pages limitées et appris qu’un curseur ne constitue pas une
autorisation. Revenez à [l’implémentation pratique](../README.md), ou
poursuivez avec les [bonnes pratiques](../../08-BestPractices/README.md) et les
[études de cas](../../09-CaseStudy/README.md). Pour approfondir la gestion du contexte,
consultez la leçon facultative sur [l’ingénierie de contexte](../../05-AdvancedTopics/mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->