# Note sur les lacunes de production : rapport de mise en œuvre

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Date du rapport :** 2026-12-05.
**Note :** « MCP pour les débutants : là où le cours actuel s’arrête avant la production »,
auditée à `063e064` par rapport à la révision stable 2026-07-28.
**Base de branche :** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Portée :** sources anglaises des modules 00–12, documents racine et CI. Aucun fichier sous
`translations/` ou `translated_images/` n’a été modifié.

> [!NOTE]
> Ce rapport remplace les déclarations de lacunes encore ouvertes dans
> [l’inventaire de migration du 2026-07-28](mcp-2026-07-28-migration.md) lorsque les deux
> sont en désaccord. Cet inventaire est conservé tel quel comme historique d’audit daté.

## Comment lire les résultats

**Le contrôle client/serveur manquant est désormais mis en œuvre.** Le rapprochement du plan
effectué le 5 décembre a révélé que le contrôle initial ne testait que les serveurs. Le suivi
ajoute les 32 scénarios client requis en amont ainsi qu’un client négatif, avec
les éléments de preuve conservés. Les 36 lignes de la matrice sont OK selon les critères d’enseignement/de fixture
ci-dessous, et ne constituent pas une certification de préparation à la production. Cinq défaillances canoniques du serveur
ont été corrigées ; **29 restent explicitement répertoriées comme non
mises en œuvre dans le périmètre des leçons**.

- **Testé** signifie qu’un test archivé exerce le comportement et a réussi dans l’environnement
  ci-dessous.
- **Enseigné** signifie qu’une leçon explique la règle, mais qu’aucun exemple du cours ne dispose d’une
  interface exécutable pour celle-ci. La raison est indiquée.
- **NON VÉRIFIÉ** signifie qu’un contrôle n’a pas été exécuté, avec la raison.
- Un état OK dans la matrice des lacunes signifie que l’action recommandée dans la note a été
  réalisée et que sa fixture ou son test a réussi. Cela ne certifie pas chaque
  mise en œuvre du cours.

## Environnement

| Outil | Version utilisée | Cible du dépôt |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (indisponible sur la machine de build ; NON VÉRIFIÉ pour le correctif exact) |
| `mcp` (SDK Python) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| SDK .NET | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Conformité en amont | `@modelcontextprotocol/conformance@0.2.0-alpha.12` à `c37eec8` | Voir [l’épinglage de conformité](#open-decisions-and-defaults) |

Toutes les exécutions locales ont eu lieu sous Windows 11. Les restaurations de paquets ont utilisé un miroir interne ; une
restauration publique depuis npm ou PyPI est donc NON VÉRIFIÉE.

L’environnement local ci-dessus est distinct des
[exécutions GitHub Actions observées](#observed-github-actions). Les
[observations distantes datées](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
ont utilisé le même client Python, sans identifiants ni appels d’outils.

## Reproduction de la section 10

| Commande | Résultat |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 tests OK, y compris l’acceptation de l’Origin localhost/127.0.0.1 et le rejet d’un Origin externe |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 tests OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 réussis |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 réussis |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 réussis |

Les cinq commandes ont été réexécutées le 5 décembre après les modifications apportées aux observations distantes.
Après la modification de l’Origin en boucle locale, les tests de protocole 3.17 et les deux exécutions du
serveur en amont ont été relancés : le serveur de la leçon compte 29 vérifications de référence connues, 0 inattendue et 0 obsolète,
et la fixture de référence réussit les 37 scénarios requis
sans référence. La suite de migration étendue a réussi séparément **25 tests,
21 sous-tests** ; ses cinq tests d’observation n’utilisent que la boucle locale ou des trames figées.

La sonde de disponibilité HTTP 3.18 n’expire plus lors d’une première exécution à froid. Le correctif
se trouve dans [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) ;
aucune assertion n’a été assouplie.

### CI des exemples et suites par langage

Le lanceur d’exemples est [`samples_ci.py`](../../../.github/scripts/samples_ci.py), piloté
par [`samples.json`](../../../.github/samples.json). Ses propres tests unitaires réussissent (55 OK,
y compris la sélection de la suite de migration hors ligne lorsqu’une capture distante change).
Il s’agit de résultats par suite, et non d’un taux de réussite pour l’ensemble du cours.

| Écosystème | Résultat | Non exécuté, et pourquoi |
| --- | --- | --- |
| npm (TypeScript) | Réussi | Aucun |
| pip (Python) | Réussi | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` NON VÉRIFIÉ (nécessite l’hôte AI Toolkit). La commande de la suite du module 05 réussit (33 tests réussis), mais l’installation CI est NON VÉRIFIÉE car le miroir est en retard sur `openai==3.61.0`, une version épinglée en amont par Dependabot |
| NuGet (.NET) | Réussi | Aucun |
| Maven (Java) | Réussi | Aucun |
| Cargo (Rust) | Réussi | `03-llm-client` et le serveur HTTP `06-http-streaming` nécessitent un compilateur C pour `ring`/`aws-lc-sys` ; NON VÉRIFIÉ sur cette machine |
| Conformité en amont | Exécutions locales de suivi : 32 scénarios client requis réussis (402 vérifications) ; 37 scénarios requis du serveur fixture réussis ; les deux contrôles négatifs échouent exactement comme prévu ; serveur canonique : 29 échecs connus, 0 inattendu, 0 obsolète | Les exécutions GitHub Actions précédentes à `def2bac38` ne couvraient que les serveurs et 34 échecs canoniques ; elles ne témoignent pas du suivi |

Un `pytest` seul dans `05-AdvancedTopics` collectait auparavant les dossiers de labo
de façon récursive, là où les noms `client.py` et `server.py` entrent en collision.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) le limite désormais
à la suite du module, conformément à la commande CI. Les labos conservent leurs propres
commandes `unittest`.

### GitHub Actions observées

L’[exécution de conformité](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
s’est terminée avec succès le **2026-12-05 à 01:58:02 UTC** pour
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Ses journaux indiquent :

- Serveur canonique : 34 échecs connus répertoriés comme référence, 0 inattendu, 0 obsolète.
- Serveur fixture : aucune vérification requise en échec.
- Fixture négative : code de sortie 1 pour exactement les trois vérifications de version attendues.

L’[exécution CI des exemples](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
pour cette même révision s’est terminée avec succès le **2026-12-05 à 02:08:12 UTC** :
les **58 tâches** ont toutes réussi (sélection plus 57 tâches d’exemples). Cela comprend les
tests d’authentification TypeScript, les pilotes de protocole, les contrats Python/.NET et les suites Java/Rust.
Le workflow s’est exécuté sur `ubuntu-24.04` ; les cinq tâches par langage de la leçon 3.20, y compris
les nouveaux tests hors ligne d’observation distante, ont réussi. Il s’agit de résultats de tâches du
workflow, et non d’un taux de réussite des cas de test pour l’ensemble du cours.

Ces exécutions remplacent les éléments de preuve antérieurs à `da9ffd081`, y compris la réserve
précédente du rapport concernant une vérification Linux en attente. Elles attestent uniquement la révision indiquée ;
ni une tâche en attente ni la réussite d’une révision antérieure ne certifie un commit plus récent.

### Suivi de conformité, 5 décembre

Le nouveau [contrôle client](../.github/conformance/README.md#sdk-client-and-negative-client)
n’a aucune référence d’échec. Les 32 scénarios requis réussissent, y compris les
cas négatifs liés à l’émetteur, l’élévation de portée, les métadonnées, la mise en miroir des en-têtes et MRTR.
Sept scénarios informatifs supplémentaires ne sont explicitement pas pris en charge par ce
pilote ; leurs échecs en amont sont conservés séparément.

Le client sans métadonnées échoue uniquement sur
`request-metadata:sep-2575-client-populates-meta`. Sept tests du lanceur couvrent
les résultats manquants, les réussites inattendues et les échecs incorrects. Deux tests de passerelle réelle
couvrent le flux d’abonnement corrigé et les métadonnées d’identité. Les cinq commandes de la §10
conservent leurs nombres de réussites consignés après les modifications.

La référence canonique est passée de 34 à 29 après la correction des
réponses d’écoute mises en tampon, l’ajout des métadonnées de version des réplicas et l’autorisation des Origins en boucle locale uniquement
dans les ports de langage HTTP 3.17.
Chaque entrée restante est étiquetée `not implemented in lesson scope` ; l’exemple du panier à deux outils n’expose pas ces capacités
de fixture en amont.
Séparément, la fixture de référence complète réussit les 37 scénarios serveur requis
sans référence. Ce résultat de fixture ne certifie pas l’exemple de la leçon.

Le mock client `json-schema-ref-no-deref` épinglé exige qu’un ancien cycle de vie soit
sélectionné explicitement. Sa réussite prouve la gestion sûre de `$ref`, et non la prise
en charge du protocole filaire de juillet. Le pilote consigne cette exception avec les autres éléments de preuve du protocole filaire.

## Matrice des lacunes mise à jour

Chaque ligne conserve la formulation de la note pour le domaine concerné. Les numéros de ligne de la note renvoient
au commit audité.

| Domaine de la spécification | Avant | Maintenant | Éléments de preuve | Lacune résiduelle ou blocage |
| --- | --- | --- | --- | --- |
| Enveloppe de requête moderne et erreurs de version | OK | OK | Enveloppe annotée dans le [premier serveur](../03-GettingStarted/01-first-server/README.md) ; [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) vérifie `-32022` avec `supported`/`requested` | Aucun |
| Le client doit-il commencer par la découverte ? | INCORRECT | OK | L’[inspecteur](../03-GettingStarted/13-mcp-inspector/README.md) indique désormais « ce client commence par la découverte » et montre deux premières requêtes valides ; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) envoie `tools/list` comme première requête moderne dans cinq langages | Aucun |
| Champs d’identité et authentification | INCOHÉRENT | OK | [Sécurité](../02-Security/README.md) et [Concepts fondamentaux](../01-CoreConcepts/README.md) concordent : l’identité est une recommandation SHOULD et une convention des exemples. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Aucun |
| Compatibilité stdio et solution de repli | SUPERFICIEL | OK | Homologues figés dans la [leçon 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md) ; [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 tests, y compris les protections d’observation distante) ainsi que les ports TypeScript, C#, Rust et Java. Les erreurs d’autorisation sont distinguées de la solution de repli | Les observations distantes ne certifient pas la prise en charge hébergée du protocole de juillet |
| Aucune session ; handles émis par le serveur | OK | OK | Formulation « ticket de réclamation » dans [3.17](../03-GettingStarted/17-stateless-core/README.md) ; le handle de l’appelant A est refusé à l’appelant B dans [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Aucun |
| En-têtes HTTP requis et GET obsolète | OK | OK | Cas d’en-têtes négatifs réutilisés dans [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), y compris `test_tools_list_without_mcp_name_passes` | Aucun |
| Mise en miroir des paramètres personnalisés et politique de passerelle | SUPERFICIEL | OK | [Labo de passerelle](../05-AdvancedTopics/mcp-gateway-policy/README.md) : `region` non secret annoté, annotations valides/invalides, divergence du corps ; Python (44 tests) et [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | La politique APIM facultative n’est pas appliquée à une passerelle en production (NON VÉRIFIÉ ; aucune ressource payante) |
| Réponse SSE abandonnée, nouvelles tentatives | SUPERFICIEL | OK | Tests de réponse abandonnée de la passerelle (un nouvel ID de requête ne répète pas l’écriture) ; [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) ; [traces en temps réel](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Les traces en temps réel utilisent des transports en mémoire |
| Abonnements et notifications de requête | SUPERFICIEL | OK | [Leçon 3.19](../03-GettingStarted/19-subscriptions/README.md) : accusé de réception, filtre, ID d’abonnement, interruption et nouvelle écoute, `test_graceful_close_then_relisten_and_refetch` ; [enregistreur de protocole filaire](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Python uniquement |
| Champs de cache et ordre stable des outils | OK | OK | Vérifications 3.17 ; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Aucun |
| Cache privé, pagination, économie du cache d’invites | SUPERFICIEL | OK | [Labo de mise en cache](../04-PracticalImplementation/caching/README.md) ; [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13 : comptes à froid/chaud/expiré, curseurs distincts, changement d’appelant, une invalidation `listChanged`, MRTR jamais mis en cache, stabilité du préfixe d’invite mesurée séparément) ; [port TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | La stabilité du préfixe d’invite est mesurée en octets, et non selon les accès au cache du fournisseur |
| Erreurs de ressources et réservées | OK | OK | La référence rapide des erreurs du [guide du 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) couvre `-32021`, `-32002` des anciens serveurs et la plage réservée | Aucune |
| Méthodes supprimées et journalisation obsolète | OK | OK | Note sur les niveaux de journalisation sur la fiche de référence ; `ping` et `logging/setLevel` renvoient `404` avec `-32601` dans [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Aucune |
| Propagation de trace sur le saut MCP | PARTIEL | OK | Assertions W3C `traceparent`/`tracestate`/`baggage` dans les tests de la passerelle ; traces corrélées sur deux processus dans [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Aucun backend d’exportateur n’est exécuté |
| MRTR et `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) rejette une valeur inconnue et limite la règle « l’absence signifie complet » aux pairs antérieurs | Aucune |
| Élicitation en mode URL | PARTIEL | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22) : destination exacte, consentement, aucune prélecture, aucun secret dans les trames, nouvelle tentative pour le résultat, aucun `elicitation/complete` ; parité Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Aucun navigateur n’est lancé ; la destination est une fixture de bouclage local |
| Racines/échantillonnage comme concepts de compatibilité | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) conserve son URL et sa redirection ; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) met l’accent sur les arguments explicites ; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) s’intitule « Appeler directement un modèle » | Aucune |
| Négociation générique des extensions | PARTIEL | OK | Même requête avec et sans l’extension dans [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) et [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) ; solution de repli en cas de non-prise en charge de l’EMA | Aucune |
| Politique de publication des extensions | OBSOLÈTE | OK | Expérimental, bêta et stable, et prise en charge selon le paquet, le protocole filaire et l’hôte, dans [le guide du 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Aucune |
| Tâches asynchrones | PARTIEL | OK | [Atelier sur les tâches](../05-AdvancedTopics/mcp-tasks/README.md) : activation facultative, réponse immédiate ou tâche, redémarrage, interrogation avec gigue, `tasks/update`, résultat terminal, intention d’annulation, mauvais appelant ; Python (21 tests) et C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Spécification des tâches épinglée à `ext-tasks@cc9aaac` ; aucun atelier sur les tâches en TypeScript ou Rust |
| Applications MCP | OK | OK | Comparaison avec un hôte sans interface utilisateur dans [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Aucune |
| Authentification d’entreprise gérée et extension M2M | MANQUANT | OK | [Option d’entreprise](../05-AdvancedTopics/mcp-enterprise-auth/README.md) : sept transcriptions HTTP, Python (33 tests) et TypeScript (13) ; trois audiences distinctes, rejet d’une audience incorrecte et solution de repli en cas de non-prise en charge | Émetteurs locaux uniquement : Entra et Okta réels, assertions SAML et `server/discover` de la fixture sont NON VÉRIFIÉS |
| Compétences, fiches serveur, événements | MANQUANT | OK | [Page de comparaison](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) avec étape et date ; une option limitée dans [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 tests) ; vérifications des fiches et des compétences dans [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Les compétences sont testées uniquement côté hôte |
| OAuth, métadonnées de ressource, CIMD/DCR | OK | OK | L’ordre d’enregistrement est indiqué dans [Sécurité](../02-Security/README.md) ; le test de solution de repli DCR est conservé | Aucune |
| Vérifications de confusion RFC 9207 | OK | OK | La leçon renvoie au cas `flow.test.ts` et nomme les trois émetteurs | Aucune |
| Portées et élévation d’accès | PARTIEL | OK | Union des portées, nouvelles tentatives limitées, un refus conserve l’accès existant : tests d’élévation d’accès de la passerelle | Aucun flux navigateur PKCE (NON VÉRIFIÉ) |
| Jetons d’actualisation et découverte d’émetteur basée sur le chemin | PARTIEL | OK | Ordre de découverte d’émetteur avec chemin et jeton d’actualisation refusé dans les tests d’entreprise ; aucun des deux n’élargit l’accès | Aucune |
| Transmission directe de jetons, mandataire, SSRF, vol de handle | OK | OK | « Détournement de handle d’état » pour les points de terminaison modernes dans [Sécurité](../02-Security/README.md) | Aucune |
| Empoisonnement d’outils, sortie d’outil injectée, chaîne d’approvisionnement | PARTIEL | OK | Contrôle hors ligne dans [discover-vs-trust](../06-CommunityContributions/discover-vs-trust/README.md) : une description modifiée exige une nouvelle approbation, la sortie reste une donnée ; vérifications de conception d’outils | Aucune |
| Registre/découverte/publication | PARTIEL | OK | `server.json` local validé par rapport à un schéma épinglé ; identité du paquet et espace de noms réconciliés ; aucune soumission publique | Aucune |
| Inspector, contrats et régression | PARTIEL | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) comprend désormais 32 scénarios obligatoires de client SDK et 37 scénarios obligatoires de serveur fixture, des enregistrements filaires conservés et des contrôles négatifs d’échec exact pour les deux rôles ; [résultats de suivi](#conformance-follow-up-december-5) | Le serveur canonique conserve 29 vérifications étiquetées `not implemented in lesson scope` ; le résultat propre de la fixture ne le certifie pas. Un mock client amont est explicitement ancien ; sept scénarios informatifs ne sont pas pris en charge par ce pilote. Inspector 2.17.0 reste NON VÉRIFIÉ |
| Mise à l’échelle, sans serveur et coûts/latence | PARTIEL | OK | [Atelier à deux réplicas](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) : processus distincts, magasin partagé, réplica recyclé, latence et traces corrélées (7 tests) | Le déploiement ACA est une option facultative, non exécutée (NON VÉRIFIÉ ; payant) |
| Conception d’outils et résultats structurés | PARTIEL | OK | [Conception d’outils](../08-BestPractices/tool-design/README.md) (37 tests) : sorties sous forme de tableaux et scalaires, échec de schéma, composition limitée, `$ref` réservé à l’usage local | Le choix d’outil du modèle utilise un stub déterministe, pas un modèle en direct |
| Curseur de pagination vide | OK | OK | Les curseurs vides et omis sont testés séparément dans [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Aucune |
| Migration entre langages | INCOHÉRENT | OK | Une [transcription filaire partagée](../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ; des [fiches](../../../03-GettingStarted/20-migrate-legacy-peer/cards) par langage ; une [matrice des capacités](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) avec des [captures Learn datées](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) et une sonde moderne non prise en charge attendue | Go et Ruby sont uniquement des notes de référence ; les révisions hébergées de Foundry restent NON VÉRIFIÉES |
| Conseils aux contributeurs et fraîcheur des preuves | OBSOLÈTE | OK | [AGENTS.md](../AGENTS.md) utilise 00–12, la ligne C# 2.4.1 et une règle explicite de remplacement | Aucune |

## Couverture de la liste de contrôle normative

| Élément de la liste de contrôle | Leçon | Test | Résultat |
| --- | --- | --- | --- |
| M1 Pas de sessions ; les handles ne sont pas des autorisations | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Sécurité](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (l’appelant B se voit refuser le handle de l’appelant A) ; [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testé |
| M2 Pas d’initialisation ; `_meta` par requête ; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [premier serveur](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) ; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Testé |
| M3 `server/discover` ; règles de sonde stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) et ports | Testé |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testé (Python) |
| M5 Pas de `ping`/`logging/setLevel` ; `logLevel` par requête | [guide du 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) ; [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Testé |
| M6 Tâches facultatives ; récupérer/mettre à jour/annuler | [Atelier sur les tâches](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) ; [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Testé |
| M7 MRTR `input_required`, nouvel ID, état opaque borné | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) ; [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Testé |
| M8 `resultType` ; inconnu rejeté ; absence uniquement pour les pairs plus anciens | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Testé |
| M9 Pas de reprise SSE ; nouvel ID ; sûreté de la relecture au niveau applicatif | [Atelier sur la passerelle](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) ; [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Testé |
| m1 Négociation des extensions | [Atelier sur les tâches](../05-AdvancedTopics/mcp-tasks/README.md), [option bêta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) ; [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Testé |
| m2 Clés de trace W3C dans `_meta` | [Atelier sur la passerelle](../05-AdvancedTopics/mcp-gateway-policy/README.md), [deux réplicas](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) ; [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testé |
| m3 Ordre déterministe de `tools/list` | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Testé |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` ; `400`/`-32020` ; pas des identifiants | [Atelier sur la passerelle](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) ; [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Testé |
| m5 `ttlMs`/`cacheScope` ; caches privés ; le TTL n’est pas de l’interrogation | [Atelier sur la mise en cache](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) ; [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Testé |
| m6 `-32602` de ressource manquante ; accepter l’ancien `-32002` | [guide du 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) ; [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` testé ; l’acceptation de `-32002` est enseignée (aucune fixture d’ancien serveur de ressources) |
| m7 `iss` RFC 9207 | [Sécurité](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts` ; tests d’entreprise | Testé |
| m8 `application_type` DCR | [Sécurité](../02-Security/README.md), [transcription d’entreprise 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | Test DCR `cimd-dcr-auth` ; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testé |
| m9 Identifiants associés à l’émetteur | [Sécurité](../02-Security/README.md) | `flow.test.ts` ; tests d’entreprise Python et TypeScript | Testé |
| m10 JSON Schema 2020-12 ; toute valeur JSON ; aucun réseau `$ref` ; composition bornée | [Conception des outils](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) ; tests de schéma de sortie 3.20 | Testé |
| m11 Pas de `elicitation/complete` ; mode URL pour les entrées sensibles | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Testé |
| m12 Répartition des erreurs | [Guide du 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | passerelle `-32020`, tâches `-32021`, 3.17 `-32022` | Testé ; « ne jamais émettre `-32002` ni `-32042` » est enseigné |
| D1 Racines, échantillonnage, journalisation du protocole | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Remplacements testés : refus explicite de handle dans `test_advanced.py` ; `logLevel` par requête dans [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Remplacements testés ; la date d’éligibilité du 2027-07-28 est enseignée, sans promettre une suppression |
| D2 Ancien HTTP+SSE | [Guide du 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `404` nu historique dans `05-AdvancedTopics/tests/conftest.py` | Testé |
| D3 Échantillonnage `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Aucun | Enseigné : aucun échantillon actuel n’envoie d’échantillonnage |
| D4 Compatibilité DCR uniquement | [Sécurité](../02-Security/README.md) | Le test de repli DCR est conservé | Testé |
| Bornes numériques de PR 2710 | [Guide du 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Aucun | Enseigné : une correction du générateur de schéma sans surface d’exécution |
| Cycle de vie SEP-2596, processus SEP-1850 | [Guide du 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Aucun | Enseignés comme processus, et non comme RPC |
| Jetons d’actualisation SEP-2207 | [Cours à option Entreprise](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test de jeton d’actualisation refusé | Testé |
| Accumulation des portées SEP-2350 | [Atelier passerelle](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Tests de step-up | Testé |
| Ordre des métadonnées AS SEP-2351 | [Cours à option Entreprise](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test d’émetteur avec chemin | Testé |
| PR 2463 liste = ensemble autorisé, peut être vide | [Guide du 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [atelier de mise en cache](../04-PracticalImplementation/caching/README.md) | Basculement d’appelant dans `test_caching.py` | Enseigné ; les listes par appelant sont mises en pratique, mais pas une liste autorisée vide |
| Pagination : curseur vide, une portée, gigue/reprise progressive | [Pagination](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) ; `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Testé |
| Annulation et cadrage HTTP | [Fonctionnalités du protocole](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` vide) | Testé |
| Signaux de maintien SSE, `X-Accel-Buffering: no` | [Fonctionnalités du protocole](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Testé |
| Durée de vie de stdio, arrêt, unicité des ID de requête | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [temps réel](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | Tests de fermeture de stdin ; test d’ID de requête dans [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Testé |
| Aucun secret dans les formulaires ; Roots n’imposent rien ; complétions limitées à 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Tests de secrets dans les trames dans `test_url_mode.py` | Formulaires testés ; la limite de 100 est enseignée (aucun exemple du cours n’implémente les complétions) |
| SEP-2484 est une condition SEP | [README de conformité](../.github/conformance/README.md) | Aucun | Enseigné |
| Extension : Apps (stable) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Projet hôte Apps existant | Enseigné avec comparaison à un hôte sans interface utilisateur |
| Extension : EMA, identifiants client (stable) | [Cours à option Entreprise](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testé (émetteurs locaux) |
| Extension : Tasks (bêta) | [Atelier Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` est l’ID de tâche ; l’annulation n’est pas l’achèvement | Testé |
| Extension : Skills, Server Cards, Events (bêta) | [Page de comparaison](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py` ; `test_events.py` | Testé (cours à option) |
| Extension : expérimentale | [Page de comparaison](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Aucun | Enseigné : épingler les révisions, cours à option uniquement |

## Résumé des changements

| Section du brief | Élément | Changements effectués | Fichiers | Tests | Résultat |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Lacune 1 : mise en cache privée | Client de cache à deux principaux ; une invalidation `listChanged` ; MRTR jamais mis en cache | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Réussi |
| §1, §6.2 | Lacune 2 : écouter et récupérer | Leçon 3.19 avec deux flux capturés, une nouvelle écoute et une clé d’opération | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Réussi |
| §1, §6.3 | Lacune 3 : Tasks durables | Atelier Tasks en Python et C# (package Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Réussi |
| §1, §6.5 | Lacune 4 : passerelle | Mise en miroir `x-mcp-header`, stratégie authentifiée, step-up et trace W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Réussi |
| §1, §6.7 | Lacune 5 : condition de migration | Leçon 3.20 avec des pairs figés dans cinq langages | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25 ; TypeScript 30 ; C# 7 ; Rust 13 ; Java 19 | Réussi |
| §2 | Fiches de migration des SDK | Fiches TypeScript, Python, C#, Rust et Java ; note de référence Go/Ruby ; notes sur les niveaux et les outils | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Suites de tests de la leçon 3.20 | Réussi |
| §2, §4 | C# 2.4.1 | Versions épinglées passées de 2.4.0 à 2.4.1 après des tests de régression ; package Tasks ajouté | Fichiers `.csproj` dans les modules 03–05 | Suites NuGet | Réussi |
| §3 | Lignes de la matrice des lacunes | Les 36 lignes sont maintenant OK avec des notes sur les lacunes restantes | Voir [la matrice des lacunes](#updated-gap-matrix) | Comme indiqué | Réussi |
| §4 | Sonde de disponibilité 3.18 | La sonde attend une vraie réponse ; aucune assertion n’a été affaiblie | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | Exécution §10 | Réussi |
| §4 | Parité Java et Rust | Fixtures Java core-only 3.17/3.18 et port Java 3.20 de l’ancien pair ; Rust 3.17 avec la sélection Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Suites Maven et Cargo | Réussi |
| §4 | Réserves concernant l’hébergement | Les pages Foundry indiquent qu’une révision d’un point de terminaison hébergé n’est pas attestée | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Aucune (texte) | Terminé |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Anciens libellés de navigation retirés, URL conservées ; phrases sur le cycle de vie réécrites | README des leçons | Aucune (texte) | Terminé |
| §5 | Temps réel et processus auxiliaires | « Redemandez plus tard », « dites-moi quand cela change », « dites-moi comment ça se passe » côte à côte, une trace d’échec chacune | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Réussi |
| §6.4 | Consentement en mode URL | Mode formulaire ou URL, destination exacte, consentement, aucune prélecture, nouvelle tentative pour connaître le résultat | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Réussi |
| §6.6 | Discover n’est pas une preuve de confiance | Registre, Server Cards, `server/discover` et `tools/list` comparés ; `server.json` local | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Réussi |
| §6.8 | Cours à option Entreprise | Délégation utilisateur, M2M, ID-JAG EMA, trois audiences, repli | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Réussi |
| §6.9 | Deux répliques | Processus distincts, stockage partagé, réplique recyclée, latence et traces | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Réussi ; ACA NON VÉRIFIÉ |
| §3 | Conception des outils | Résultats structurés et sécurité du schéma | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Réussi |
| §3 | Extensions bêta | Comparaison avec indication des étapes et un cours à option Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Réussi |
| §3, §7 | Condition de conformité | Suites client et serveur épinglées ; contrôles négatifs ; correction du streaming/de l’identité/de l’origine dans le serveur canonique | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [passerelle](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 scénarios client, 37 scénarios de serveur fixture, les deux contrôles négatifs et les tests de régression de la passerelle | La fixture passe sans problème ; l’exemple de leçon conserve 29 vérifications de base explicitement délimitées |
| §7 Plus tard | Observations distantes datées | Capture d’une sonde de découverte de juillet refusée et d’une connexion historique choisie indépendamment négociant 2025-06-18 ; aucun identifiant ni appel d’outil | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Cinq `RemoteObservationTests` dans la suite de migration de 25 tests ; pairs locaux et trames conservées uniquement | Réussi ; aucune affirmation de prise en charge distante en juillet |
| §8 | Couverture | Chaque élément de la liste de contrôle est associé | Voir [la couverture](#coverage-of-the-normative-checklist) | Comme indiqué | Terminé |
| §0.7 | Guide des contributeurs | Périmètre 00–12, tableau des SDK daté, règle de remplacement | [AGENTS.md](../AGENTS.md), [journal des modifications](../changelog.md) | Aucune (texte) | Terminé |
| §10 | Correction de la collecte | Le `pytest` nu dans le module 05 n’exécute que la suite du module | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 réussis | Réussi |

## Définitions de « terminé » de la feuille de route

| Phase | Définition de « terminé » | État |
| --- | --- | --- |
| Maintenant | Aucune affirmation universelle sur la négociation ou le premier appel dans le parcours d’apprentissage | Atteint : leçons Inspector et client réécrites ; le transcript partagé envoie `tools/list` en premier |
| Maintenant | Le test de cache échoue si les clés sont partagées entre les principaux | Atteint : tests de partitionnement `test_caching.py` et de changement d’appelant |
| Maintenant | CI indique la version amont, la révision et le scénario exacts ; une fixture négative fait échouer le travail | Atteint : `conformance.yml` épingle la version, la révision et l’ensemble d’exigences ; `broken_server.py` fait échouer `sep-2575`. [Preuve GitHub Actions](#observed-github-actions) à la révision indiquée |
| Maintenant | Correctif .NET évalué | Réalisé : 2.4.1 examiné et épingles mises à jour |
| Ensuite | Deux flux distincts capturés | Réalisé : enregistreur de flux 3.19 |
| Ensuite | Une tâche survit au redémarrage d’un client ; les tâches ne sont pas utilisées sans activation explicite | Réalisé : `test_tasks.py` |
| Ensuite | Cohérence des en-têtes et du corps, et identité vérifiées | Réalisé : tests de la passerelle |
| Ensuite | Aucun test n’a besoin d’identifiants de production | Réalisé : émetteurs locaux, pairs de bouclage et données figées uniquement |
| Plus tard | Matrice des capacités avec preuves ou motif NON VÉRIFIÉ pour chaque cellule | Réalisé : [matrice des capacités](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Plus tard | Observations distantes datées | Réalisé pour le point de terminaison public Learn : [trames datées en UTC et reproduction](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) distinguent la sonde de juillet, censée ne pas être prise en charge, d’un catalogue du 2025-06-18. Foundry et les hôtes interactifs restent NON VÉRIFIÉS |
| Plus tard | Revérifier les extensions bêta et la cible de mars 2027 après publication | Reporté jusqu’à l’existence d’une révision stable étiquetée, comme l’exige le cahier des charges |

### Acceptation de l’implémentation réconciliée

Le contrôle de fumée du serveur de la phase Now ne constituait pas à lui seul l’intégralité de la recommandation du §3. Le
suivi fournit le client SDK tenant compte des scénarios, les 32 scénarios
client requis, un travail CI client distinct et des résultats conservés. Les
[limites de conformité](../.github/conformance/README.md#read-the-results-with-care)
distinguent toujours la couverture complète des fixtures du serveur de référence,
ainsi que les scénarios informatifs non pris en charge des échecs requis.

Les éléments d’implémentation précédemment ouverts ont été réconciliés avec leurs commits
et les preuves d’exécution. Le suivi des traductions est exclu à la demande de l’utilisateur,
car les traductions sont générées automatiquement.

## Décisions et valeurs par défaut en suspens

Les responsables de maintenance doivent confirmer ces valeurs par défaut.

1. **Contrôle d’interopérabilité requis :** Python et TypeScript. La
   cible de conformité de référence est le serveur Python de la leçon 3.17.
2. **Extensions garanties :** Apps (stable) et Tasks (bêta). Tout le reste est
   facultatif.
3. **Déploiement cloud payant :** option facultative, pas un résultat évalué.
4. **Aucune garantie pour chaque cellule :** les limites des extensions Java, les deux réserves
   concernant les services hébergés et le module Go manquant sont indiqués dans la matrice des capacités.
5. **Épingle de conformité :** le cahier des charges indiquait v0.1.16, antérieur à l’ensemble
   des exigences de juillet. Le contrôle épingle `0.2.0-alpha.12` à `c37eec8` avec
   `--requirements 2026-07-28`. Remplacez-le par la première version stable qui
   inclut l’ensemble de juillet.

### Notes des responsables de maintenance

- TypeScript, C# et Rust `Auto` reviennent à `initialize` après un transport stdio
  `-32010`. Les ateliers pratiques empêchent cette rétrogradation ; cette protection relève de la pratique, et non d’une
  règle de spécification. Aucun ticket n’a encore été déposé en amont.
- Le proxy npm interne apparaît dans les URL `resolved` de certains fichiers de verrouillage.
- Les exemples Aspire et Foundry tirent toujours transitivement d’anciens packages MCP.
- `openai==3.61.0` (une épingle Dependabot en amont) n’était pas disponible sur le miroir de la machine de compilation ; l’installation CI du module 05 n’a pas pu être reproduite localement.

- markdownlint (règles par défaut) ne signale aucune nouvelle erreur par rapport au commit
  de base, à l’exception de la longueur des lignes (MD013, valeur de référence existante) et d’un MD034 dans
  `08-BestPractices/tool-design/README.md`. Cette adresse e-mail sans délimiteurs est conservée exprès :
  `test_lesson_readme_lists_every_fixture_request` vérifie que le README
  contient chaque requête de fixture à l’identique.

## Éléments NON VÉRIFIÉS

| Élément | Motif |
| --- | --- |
| Exécutions locales sous Windows avec Python 3.13.17 | Seule la version 3.13.14 était disponible localement ; le flux de travail Linux observé est configuré pour la version 3.13.17 |
| Restaurations depuis npm et PyPI publics | Les restaurations ont utilisé un miroir interne |
| Scénarios informatifs du contrôle client | Sept cas d’extension/non postérieurs à la publication non implémentés sont conservés comme non pris en charge, et ne sont pas évalués pour juillet. Les scénarios requis sont testés |
| Inspector 2.17.0 | Nécessite une session de navigateur interactive |
| Stratégie APIM | Non appliquée ; nécessiterait une passerelle payante |
| Déploiement ACA à deux réplicas | Option facultative payante |
| Entra ou Okta réels, SAML, flux de navigateur PKCE | Émetteurs locaux uniquement, par conception |
| Exemples Rust locaux sous Windows nécessitant un compilateur C | Aucun compilateur sur la machine locale ; leurs tâches CI d’exemple ont réussi sous Linux à la révision indiquée |
| Intégration de l’hôte AI Toolkit du module 10 | Sa tâche CI d’exemple hors ligne a réussi ; cela ne teste pas l’hôte AI Toolkit réel |
| Révisions Foundry hébergées et interopérabilité avec les hôtes interactifs | L’observation distante datée ne couvre que le point de terminaison public Learn et le client SDK Python ; aucun point de terminaison de locataire, identifiant réel, Inspector ou VS Code n’a été utilisé |
| Java 3.20 : Spring AI `protocol: MODERN` ; `-32022`, `-32020`, `-32021` provenant d’un pair réel | La suite utilise directement le SDK ; aucun pair figé n’envoie ces erreurs, un transport simulé les couvre donc |
| Spécification Tasks au-delà de `ext-tasks@cc9aaac` | L’extension bêta peut changer |
| Tasks en TypeScript ou Rust ; Rust 3.18 ; abonnements autres qu’en Python | Hors des langages requis par le cahier des charges |

## Suivi des traductions

Exclu à la demande de l’utilisateur : les traductions sont générées automatiquement.
Aucun fichier traduit ni aucune configuration de traduction n’ont été modifiés.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->