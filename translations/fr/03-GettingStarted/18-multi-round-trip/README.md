# Saisie utilisateur en plusieurs allers-retours

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Demandez à un utilisateur de choisir un style de note sans laisser ouverte
la requête d'outil initiale. Le serveur renvoie `input_required` ; le client obtient une décision et
réessaie avec un nouvel ID de requête. L'outil ne fait qu'afficher un aperçu du texte : il n'appelle pas de
modèle, n'enregistre pas de fichier et n'effectue aucune action dans le monde réel.

## Objectifs d'apprentissage

- Annoncer la sollicitation de formulaire dans les capacités du client pour chaque requête.
- Reconnaître `input_required`, `inputRequests` et `requestState` protégé.
- Renvoyer l'état sans modification avec `inputResponses` et un nouvel ID JSON-RPC.
- Gérer l'acceptation, le refus, l'annulation, les réponses mal formées et l'expiration de l'état.
- Associer une continuation à son appelant et à ses arguments sans prétendre empêcher
  les rejeux ni traiter la saisie de l'utilisateur comme une autorisation.
- Rejeter un `resultType` que votre client ne reconnaît pas au lieu de le traiter
  comme terminé.
- Collecter un secret avec la sollicitation en mode URL : afficher la destination exacte, demander
  le consentement, ne jamais précharger et réessayer la requête initiale pour connaître le résultat.

## Prérequis

Terminez [la leçon sur le client](../02-client/README.md) et
[les requêtes sans état](../17-stateless-core/README.md). Choisissez une implémentation :

| Langage | Environnement d'exécution | SDK épinglé | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solution Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Paquets modulaires 2.4.0 ; adaptateur Node 2.1.2 | [Solution TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` et intégration ASP.NET Core 2.4.1 | [Solution C#](solution/dotnet/README.md) |

Aucune ressource cloud ni aucun identifiant de modèle ne sont nécessaires. Il s'agit des versions
ciblées par le dépôt, et non des premières versions compatibles ; consultez le
[tableau des versions minimales prises en charge](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java ne dispose que d'un client en mode URL ; consultez
[Exercice de parité (Java)](#parity-exercise-java). Rust n'est pas implémenté ici ;
son absence ne prouve pas une limitation des fonctionnalités du SDK.

## Exécuter et observer l'échange

Suivez le README de votre langage. Par défaut, le client démarre un véritable serveur STDIO.
Pour HTTP, démarrez le serveur avec `--http`, puis transmettez
`--url http://127.0.0.1:8018/mcp` au client.

| Étape | Comportement réel |
| --- | --- |
| Avant la saisie | Le client appelle `preview_note` avec `topic: "MCP"` et les métadonnées de capacité de sollicitation par formulaire. |
| Saisie requise | Le serveur termine cette requête avec `resultType: "input_required"`, une requête de saisie `style` dont la méthode est `elicitation/create`, ainsi qu'un état de continuation protégé. |
| Décision de l'utilisateur | Le client propose `brief`, `detailed`, `decline` ou `cancel`. Une saisie non reconnue ne vaut pas approbation. Aucune requête serveur-vers-client n'est envoyée. |
| Nouvelle tentative | Le client appelle le même outil avec les mêmes arguments, un nouvel ID JSON-RPC, le `requestState` exact et `inputResponses.style`. Toutes les métadonnées requises sont renvoyées. |
| Terminé | Le serveur valide l'état et la réponse, puis renvoie `resultType: "complete"`. L'acceptation de `brief` produit `brief note about MCP` ; un refus ou une annulation produit un résultat d'erreur sans note. |

Python et TypeScript montrent explicitement les deux appels. C# utilise le gestionnaire de
sollicitation de son SDK et la nouvelle tentative automatique ; les tests sur le protocole vérifient le nouvel ID,
l'état inchangé, les arguments et la réponse de saisie, au lieu de les supposer.

Demander une saisie de formulaire sans cette capacité renvoie `-32021`. Python et C#
la vérifient explicitement à chaque appel d'outil. L'assistant de sollicitation de TypeScript vérifie
la capacité lors du renvoi d'une requête de saisie, y compris lors d'une nouvelle demande après une réponse manquante.
Il n'exige pas la sollicitation si l'aperçu est déjà complet. Les clients des trois
SDK continuent d'annoncer la capacité de formulaire lors de leurs nouvelles tentatives.

### Vérifiez `resultType` avant d'agir

Le [protocole de base](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
établit trois règles pour les résultats :

- Un résultat **DOIT** inclure `resultType`. Un serveur utilisant la révision 2026-07-28
  qui l'omet a envoyé un résultat invalide.
- Une valeur de `resultType` que le client ne reconnaît pas **DOIT** être considérée
  comme invalide. L'ensemble pris en charge comprend les valeurs de base, `complete` et
  `input_required`, ainsi que les valeurs des extensions annoncées via
  les capacités. Ce client n'en annonce aucune.
- Les clients **DOIVENT** traiter l'absence de `resultType` comme `complete` uniquement pour
  assurer la rétrocompatibilité avec les serveurs utilisant des révisions antérieures du protocole,
  qui n'envoient pas ce champ.

Le SDK Python rejette un résultat d'outil sans `resultType` sur une connexion 2026-07-28,
mais accepte une chaîne inconnue telle que `"mystery"`. Les clients Python
comblent cette lacune par une petite vérification `known()` qui déclenche une erreur
au lieu d'afficher un résultat. `test_result_type.py` vérifie les deux cas auprès du
véritable serveur.

## Protéger l'état de continuation

> [!WARNING]
> Le mode HTTP utilise les identités pédagogiques publiques `Bearer local-alice` et
> `Bearer local-bob`. Elles ne constituent pas une authentification de production : un autre utilisateur local
> peut usurper l'identité de l'une ou l'autre. Les écouteurs sont liés à l'interface de bouclage, restreignent l'hôte,
> et rejettent les en-têtes Origin du navigateur. Ne les exposez pas et ne les faites pas transiter par un tunnel.

Le serveur déduit l'identité à cette frontière locale, jamais à partir de `clientInfo`
ou d'un argument d'outil. STDIO utilise la frontière du processus et `local-process`.
Les déploiements en production nécessitent des identifiants validés indépendamment et une autorisation
pour chaque appel.

| Implémentation | Protection de l'état |
| --- | --- |
| Python | `RequestStateSecurity` avec une clé aléatoire propre au processus, une expiration, une association à la requête du SDK et un rappel d'association à l'appelant. |
| TypeScript | `createRequestStateCodec` avec une clé aléatoire et une expiration ; association signée à la méthode et à l'appelant, plus valeurs d'outil et de sujet protégées et vérifiées lors de la nouvelle tentative. Le jeton est signé, **pas chiffré**. |
| C# | Protection des données ASP.NET Core éphémère et limitée dans le temps ; appelant, méthode, outil et sujet protégés et vérifiés lors de la nouvelle tentative. Aucune clé n'est écrite dans le profil de l'utilisateur. |

L'état expire au bout de dix minutes. Les tests définissent `SAMPLE_STATE_TTL_SECONDS=1` pour
vérifier l'expiration sans longue attente. Toutes les implémentations perdent leurs clés au
redémarrage. Un véritable déploiement à plusieurs instances nécessite des clés partagées de manière sécurisée et une
frontière d'identité cohérente.

Gardez les jetons opaques pour les clients et n'y mettez pas de secrets. L'intégrité et
l'expiration ne rendent pas un jeton à usage unique. Le test rejoue délibérément une
continuation valide et reçoit le même aperçu inoffensif. Un outil modifiant des données
aurait besoin d'une idempotence durable liée à l'appelant ou d'une consommation transactionnelle de nonce.
La validation des saisies et le consentement de l'utilisateur ne remplacent pas l'autorisation.

## Vérifier le comportement

Chaque langage exécute les mêmes cinq tests sur son véritable serveur SDK. Ils couvrent
les deux transports, les véritables clients SDK, les capacités déclarées, l'acceptation/le refus/
l'annulation, les styles invalides, les réponses manquantes, la falsification, les changements d'appelant/de sujet,
l'expiration et le rejeu sans danger. Un enregistreur HTTP de transfert vérifie le nouvel ID de la nouvelle tentative
du client SDK et le renvoi exact de l'état. Les tests fournissent des réponses déterministes uniquement
au client lancé par le test ; le client normal attend le choix de l'utilisateur.

Utilisez Inspector 2.18.0 en mode moderne pour découvrir chaque serveur et répertorier `preview_note`.
La vérification enregistrée avec Inspector 2.17.0 couvrait **la découverte des outils**, et non la fonctionnalité interactive MRTR
de complétion ; utilisez le client SDK ou les tests pour l’échange complet des entrées.

Les tests HTTP ne démarrent qu'une fois que le serveur répond à une véritable requête `server/discover`.
L'assistant partagé `readiness.py` réessaie avec un délai croissant pendant jusqu'à 20
secondes, puis échoue en renvoyant la dernière erreur, afin qu'une machine lente ne provoque pas un
faux échec. Les serveurs commencent également à écouter avant d'imprimer leur URL.

## Poser une question dans le navigateur sans exposer les identifiants

Un formulaire, c'est comme répondre à voix haute à la question d'un réceptionniste : le réceptionniste
entend votre réponse et la transmet. Le mode URL, c'est comme si le réceptionniste vous indiquait
une cabine privée appartenant à la banque. Vous saisissez votre code PIN dans la
cabine, et le réceptionniste ne l'entend jamais. À votre retour, le
réceptionniste pose à nouveau la question à la banque, qui lui indique si vous avez terminé.

Dans ce laboratoire, le réceptionniste est le client MCP, la cabine est une petite page hébergée par le
serveur sur `127.0.0.1`, et la nouvelle question est une nouvelle tentative de l'appel d'outil
initial. L'outil `demo_forecast` a besoin d'une fausse clé API avant de renvoyer une
fausse prévision. La clé ne parvient jamais au client, à ses journaux ou à un modèle.
Cette partie est implémentée uniquement en Python.

### Choisir le mode formulaire ou le mode URL

| | Mode formulaire (`preview_note`) | Mode URL (`demo_forecast`) |
| --- | --- | --- |
| Le serveur envoie | `mode: "form"`, `message` et `requestedSchema` | `mode: "url"`, `message` et `url` ; aucun champ |
| La personne répond | Dans l'interface du client | Sur la page du serveur, dans un navigateur |
| Le client renvoie | `accept` avec `content`, `decline` ou `cancel` | `accept` (consentement uniquement), `decline` ou `cancel` ; aucun contenu |
| Qui voit la réponse | Le client, puis le serveur | Le serveur uniquement |
| À utiliser pour | Les choix non sensibles, comme un style de note | Les mots de passe, les clés API, les jetons d'accès, les identifiants de paiement |
| Activation côté client | `elicitation.form` (un objet `elicitation` vide signifie aussi formulaire) | `elicitation.url` |

> [!IMPORTANT]
> Les serveurs **NE DOIVENT PAS** utiliser le mode formulaire pour demander des mots de passe, des clés API, des
> jetons d'accès ou des identifiants de paiement, et **DOIVENT** utiliser le mode URL pour ces éléments
> ([Sollicitation : modèle d'interaction avec l'utilisateur](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> N'ajoutez jamais de champ de mot de passe à un formulaire, même pour une démonstration.

### Suivre l'échange

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **Activer la fonctionnalité.** Le client déclare
   `{"elicitation": {"form": {}, "url": {}}}` dans le
   `_meta["io.modelcontextprotocol/clientCapabilities"]` de chaque requête. Les serveurs **NE DOIVENT PAS**
   envoyer un mode que le client ne prend pas en charge
   ([capacités](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Sans `url`, le serveur renvoie l'erreur `-32021` avec
   `data.requiredCapabilities` et ne crée aucun lien. Il n'y a pas de repli vers le formulaire,
   car un secret ne peut pas utiliser le mode formulaire. Le SDK Python annonce les deux modes
   dès que vous transmettez un `elicitation_callback`, donc `url_client.py` annule
   les requêtes de formulaire qu'il ne peut pas afficher.
2. **Établir une corrélation opaque.** Le lien se termine par un ID aléatoire de 32 caractères. Il ne contient
   ni nom d'utilisateur, ni ville, ni clé. Le serveur conserve le propriétaire et l'expiration dans sa propre
   mémoire et place le même ID dans `requestState`, que `MCPServer` scelle afin
   que le client ne puisse ni le lire ni le modifier.
3. **Demander le consentement.** Le client affiche le serveur qui fait la demande, le motif,
   l'URL complète et l'hôte mis en évidence, ainsi que des avertissements en cas de Punycode, de texte
   avant `@` et de pages non HTTPS. Seul `open` ouvre le navigateur ; toute autre
   réponse entraîne une annulation. Le client ne récupère jamais l'URL ni ses métadonnées.
4. **Terminer hors bande.** La page accepte la clé uniquement de la même personne
   qui a lancé la requête, uniquement depuis sa propre origine et une seule fois.
5. **Réessayer pour connaître le résultat.** `accept` signifie « J'ai donné mon consentement », et non « J'ai terminé ».
   Le client réessaie le `tools/call` initial avec un nouvel ID JSON-RPC, les
   mêmes arguments, le `requestState` exact et `inputResponses.connect`.
   Le serveur vérifie son propre stockage. Si la page n'est pas terminée, le serveur
   renvoie un autre `input_required` avec le même lien, et le client ne
   redemande pas le consentement
   ([Requêtes en mode URL](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

La révision 2026-07-28 a supprimé `notifications/elicitation/complete` et le
champ `elicitationId`. Le client apprend le résultat en réessayant la requête initiale,
et les serveurs qui doivent corréler les nouvelles tentatives placent leur propre identifiant dans
`requestState` ([élément 11 du journal des modifications](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
N'attendez pas de notification de fin.

### Exécuter le laboratoire en mode URL

Dans `solution/python`, avec l’environnement issu de la
[solution Python](solution/python/README.md) activé :

```powershell
python -W error url_client.py
```

Saisissez `open`. Votre navigateur par défaut ouvre la page. Connectez-vous sous le nom `local-process`,
saisissez une clé fictive telle que `demo-key-12345` (8 à 64 lettres, chiffres, traits d’union ou
traits de soulignement), puis sélectionnez **Connect**. Revenez au terminal et appuyez sur Entrée.
Le port et l’ID de lien diffèrent à chaque exécution :

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

Si vous appuyez sur Entrée avant d’avoir terminé, une deuxième
ligne `input_required` et `The server says the browser step isn't finished yet.` s’affiche.
Relancez et saisissez `decline` pour obtenir un résultat clairement non réussi :

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Utilisez `--no-browser` pour afficher l’URL au lieu d’ouvrir un navigateur. Pour HTTP,
exécutez `python -W error url_server.py --http` dans un terminal et
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` dans un autre.
Le client envoie `Bearer local-alice` ; connectez-vous donc à la page sous le nom `local-alice`.
Ces connexions de démonstration sont publiques ; une vraie page utilise son propre mécanisme de connexion, tel qu’une
session OpenID Connect.

### Comment le labo respecte les règles de sécurité

Toutes les règles proviennent de la
[page d’élicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
sauf indication contraire.

| Règle | Niveau d’exigence | Dans ce labo |
| --- | --- | --- |
| Indiquer quel serveur demande des informations | Client **DOIT** | L’invite nomme le serveur et son transport. |
| Proposer des options claires de refus et d’annulation | Client **DOIT** | `decline` et `cancel` à l’invite ; `cancel` pendant l’attente. |
| Ne pas précharger l’URL ni ses métadonnées | Client **NE DOIT PAS** | Le client ne se connecte jamais à la page ; les tests comptent chaque requête à la page. |
| Ne pas ouvrir l’URL sans consentement explicite | Client **NE DOIT PAS** | Seul `open` lance le navigateur. |
| Afficher l’URL complète avant le consentement | Client **DOIT** | Ligne `Full URL:`, avec les caractères non ASCII échappés. |
| Mettre le domaine en évidence ; avertir au sujet de Punycode | Client **DEVRAIT** | `Destination: >>> host <<<` et avertissements. |
| Ouvrir l’URL de sorte que ni le client ni le modèle ne puissent voir le contenu ou les données saisies | Client **DOIT** | Le navigateur du système l’ouvre ; le client ne lit jamais la page. |
| Ne pas inclure de données d’utilisateur final ni d’accès préauthentifié dans l’URL | Serveur **NE DOIT PAS** | Le lien ne contient qu’un ID aléatoire ; la page exige toujours une connexion. |
| L’utilisateur qui termine l’étape est celui qui l’a commencée | Serveur **DOIT** | La connexion à la page doit correspondre à l’appelant qui a créé le lien. |
| Lier l’élicitation à l’identité du client et de l’utilisateur | Serveur **DOIT** | Le lien et `requestState` scellé sont liés à l’appelant. |
| Les identifiants ne transitent pas par le client ; le serveur ne les envoie pas au client | **DOIT** ([section sur les flux OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Le résultat de l’outil indique seulement que la clé est restée sur le serveur. |
| Gérer le refus et l’annulation | Serveur **DOIT** | Le serveur supprime le lien et renvoie un résultat d’erreur. |
| Utiliser HTTPS en dehors du développement | Serveur **DEVRAIT** | HTTP sur loopback est réservé à ce labo. |

Ces choix sont des pratiques, pas des règles du protocole : chaque lien ne fonctionne qu’une fois et
expire avec l’état de la requête après dix minutes, et la page vérifie `Host`
et `Origin` et envoie `no-store` ainsi qu’une Content Security Policy restrictive.
Le mode URL se connecte à un service tiers ; il ne s’agit pas d’une connexion au serveur MCP.
Les serveurs **NE DOIVENT PAS** s’appuyer sur le mode URL pour autoriser leurs propres utilisateurs.

### Vérifier le mode URL

Dans `solution/python` :

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Attendez-vous à `Ran 27 tests` et `OK`. Les tests répondent à la place de la personne à l’aide de rappels injectés
et jouent le rôle du navigateur avec un client HTTP local ; aucun vrai navigateur
ne s’ouvre.

| Ce qui est vérifié | Tests dans `test_url_mode.py` sauf indication contraire |
| --- | --- |
| Activation locale explicite | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Destination exacte et consentement | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Absence de préchargement | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Corrélation opaque | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Le secret reste hors du client | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Nouvelle tentative pour obtenir le résultat ; pas de `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Formulaire ou URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Le refus est un résultat clairement non réussi | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Le même utilisateur commence et termine | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Un `resultType` inconnu n’est pas valide | `test_result_type.py` : `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Exercice de parité (Java)

Portez le client en mode URL vers l’API moderne du SDK Java
(`io.modelcontextprotocol.modern`). Une solution détaillée se trouve dans le
[client Java en mode URL](solution/java/README.md). C’est uniquement un client ; il communique
avec le `url_server.py` Python.

1. Annoncez `elicitation.url` dans les capacités client de chaque requête.
2. Lorsqu’un outil renvoie `input_required` avec une requête en mode URL, affichez le
   nom du serveur, l’URL complète et l’hôte, puis lisez `open`, `decline` ou
   `cancel`.
3. N’ouvrez l’URL qu’après `open`, avec `java.awt.Desktop.browse` ou en
   l’affichant. N’envoyez aucune requête HTTP à cette URL depuis le client.
4. Réessayez le `tools/call` d’origine avec un nouvel ID de requête, les mêmes
   arguments, le `requestState` exact et `inputResponses.connect`.
5. Rejetez tout `resultType` autre que `complete` ou `input_required`.
6. Pointez-le vers `url_server.py --http` et vérifiez qu’il affiche les mêmes lignes
   `complete:` et `error: decline:` que le client Python.

La solution détaillée contient 4 tests JUnit, et `parity_check.py` exécute 6 scénarios
qui comparent ligne par ligne les transcriptions Java et Python. Une lacune subsiste :
le SDK Java 2.2.0 accepte un résultat sans `resultType` comme `complete`, même d’un
serveur daté du 2026-07-28, et un test de parité le consigne. L’ouverture d’un vrai navigateur est
**NON VÉRIFIÉE** ; les vérifications automatisées utilisent `--no-browser`.

## Ce que cela remplace

L’élicitation utilise le modèle actuel
[MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Elle ne transforme pas les charges utiles obsolètes de Sampling ou Roots en API recommandées.
Pour la génération par modèle, utilisez les
[clients existants avec fournisseur direct](../03-llm-client/README.md) ou
[appelez directement un modèle (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Pour le contexte, utilisez les [arguments de document sur liste d’autorisation](../17-stateless-core/README.md).
Voir [où la leçon 3.14 a été déplacée](../14-sampling/README.md) et le
[registre obsolète](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Provenance des sources

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  et `src/mcp/server/mcpserver/tools/base.py` ;
  [guide MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  et `packages/server/src/server/requestStateCodec.ts`
  ([source](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  et `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([source](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- Le mode URL utilise les types `mcp==2.3.0` installés `ElicitRequestURLParams` et
  `InputRequiredResult` (`mcp_types/_types.py`). La capacité client provient
  de `ClientSession` (`mcp/client/session.py`), qui déclare ensemble les modes formulaire et URL
  dès qu’un `elicitation_callback` est défini.
- Spécification : [élicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [requêtes à allers-retours multiples (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [règles `resultType`](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  et [journal des modifications](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Les exécutions consignées et les limites sont décrites dans le [rapport de migration](../../working/mcp-2026-07-28-migration.md).
Retour au [parcours d’apprentissage du module](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->