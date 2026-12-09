<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Rapport de remédiation du cursus MCP

## Verdict et périmètre

**Statut actualisé le 3 décembre 2026, d’après `main` au
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Les PR de migration décrites ci-dessous
(#1277 à #1302) et les PR du parcours débutant (#1318 à #1332) sont
fusionnées dans `main`; aucune autre PR n’était ouverte au moment de la vérification de ce statut. Les
exemples de première partie ciblent MCP `2026-07-28`, avec des preuves d’exécution native hors ligne pour les
périmètres ci-dessous. Il ne s’agit **pas d’une autorisation de sécurité ni d’une certification de chaque
SDK, déploiement, intégration externe ou extrait de documentation**.

L’audit initial a commencé à `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. La
révision combinée de validation des sources est
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Les preuves par module ci-dessous ont été
consignées pour ces révisions antérieures à la fusion et sont **historiques**; les preuves actuelles
hébergées se trouvent dans [CI, couverture des mises à jour et
reproduction](#ci-update-coverage-and-reproduction). Ce rapport remplace les
affirmations sur l’état de la migration dans l’ [audit historique](AUDIT_REPORT.md)daté ; il
ne modifie pas les résultats initiaux de cet audit.

Les modules **00 à 12** sont couverts. Les éléments générés `translations/` et
`translated_images/` n’ont été ni modifiés ni comptabilisés comme programmes de première partie.
Les exports bruts d’alertes de sécurité authentifiés, le registre complet des alertes, les preuves de sécurité des sources
et les journaux détaillés des commandes restent dans les artefacts de session à accès restreint, et non dans
ce dépôt public.

## Référence officielle

Les sources de la spécification des versions officielles/ont été vérifiées les 2 et 3 décembre 2026. L’historique complet des versions de la spécification ne contenait aucune révision stable plus récente ni
aucune RC plus récente. L’ancienne version
n’est pas la révision finale. `2026-07-28-RC` n’est pas la révision finale.

| Composant                            | Version cible observée                                          | Preuve officielle                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, finale                                      | [Spécification][spec], [version][spec-release], [journal des modifications][spec-changelog]                |
| SDK Python                           | `mcp==2.3.0`                                             | [Version][python-release]                                                                  |
| SDK TypeScript                       | Client modulaire/serveur/core `2.4.0`; adaptateur Node `2.1.2` | [Version][typescript-release]                                                              |
| Ancien package TypeScript monolithique | `@modelcontextprotocol/sdk` version `1.32.2`             | [Version][legacy-typescript-release]; pas un SDK monolithique `2.4.0`                         |
| SDK# C#                               | `ModelContextProtocol` `2.4.0`                           | [Version][csharp-release]                                                                  |
| SDK Java / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| SDK Rust                             | `rmcp` `3.12.1`                                          | [Version][rust-release]                                                                    |
| Go                                   | Sans objet                                           | Aucun code source Go ni `go.mod` dans le périmètre                                                  |
| MCP Inspector                        | Version officielle des sources `2.17.0`                         | [Version][inspector-release]; exécution des sources, pas installation réussie d’un artefact npm |
| Sécurité / autorisation             | Révision `2026-07-28`                                    | [Conseils de sécurité][security-spec], [autorisation][authorization-spec]                    |

Les chaînes d’outils testées étaient Node `26.14.0`, CPython `3.13.17`, SDK .NET `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`et Rust `1.100.1`.
Il s’agit de **versions testées**, et non de preuves que chaque version minimale déclarée du runtime
fonctionne. Les outils et environnements étaient isolés ; aucun runtime global, identifiant,
paramètre de sécurité ni validation de certificat n’a été modifié.

## Instantané historique des alertes de sécurité et applicabilité locale

> **Instantané historique, pas état actuel des alertes.** Tout ce qui figure dans cette section
> a été recueilli le 3 décembre 2026, entre environ 02:00 et 02:32 UTC, avant la
> fusion des PR de migration. L’état actuel des alertes n’a pas été vérifié à nouveau pour ce
> rapport et n’est pas affirmé ici. Les modifications fusionnées ne prouvent pas qu’une alerte GitHub soit
> clôturée. Un responsable autorisé devrait consulter l’onglet Security
> et relancer les requêtes paginées (voir [travail restant de l’opérateur
> travail](#documentation-and-remaining-operator-work)).

La collecte finale paginée via l’API, le **3 décembre 2026, vers 02:00
UTC**, a initialement renvoyé les mêmes **185 identifiants d’enregistrement** que la collecte d’origine. Toutes les pages ont été collectées. Point important : le point de terminaison interrogé avec
comprenait
`state=open` un enregistrement déjà marqué comme corrigé le 23 octobre **Un**. a confirmé indépendamment cet écart. Le décompte des états réels des enregistrements a donné
En comptant les états réels des enregistrements, on obtient
184 alertes ouvertes **et non 185. L’export historique est conservé**, sans supprimer discrètement l’enregistrement corrigé. Une dernière requête à
02:32 UTC **a renvoyé**
182 enregistrements ouverts plus cet enregistrement déjà corrigé **Les lectures individuelles directes de l’API**. ont confirmé que les deux autres enregistrements critiques obsolètes dans la référence avaient été corrigés
à 02:28 UTC. Aucune clôture n’est attribuée aux PR de migration, qui n’étaient pas encore
fusionnées à ce moment-là.
fusionnées à ce moment-là.

| Gravité  | Ouvertes précédemment | Ouvertes à la fin | Nouvellement hors de la plage initiale en local | Corrigées pendant l’audit, déjà obsolètes dans la référence | Toujours dans la plage initiale en local |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Critique  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Élevée      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Moyenne    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Faible       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Total** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Il s’agit de **décomptes d’instances d’alertes**, et non d’avis uniques ni de chemins d’exploitation avérés
La réconciliation a comparé la plage fournie pour chaque avis aux fichiers de verrouillage d’intégration d’origine
et validés :

- **75** instances ont conservé des packages hors de leurs plages d’origine.
- **98** instances concernent des packages absents des arborescences de dépendances régénérées.
- **9** instances concernent des manifestes de dépendances intégrées obsolètes supprimés.
- **2 enregistrements initialement ouverts** étaient déjà résolus dans la référence et ont été
  marqués comme corrigés par GitHub pendant l’instantané.
- **1 enregistrement supplémentaire corrigé** était lui aussi déjà résolu dans la référence.

Une absence ne constitue pas un résultat de test : les preuves relatives aux programmes de remplacement sont consignées
séparément. Une comparaison locale des plages n’est pas une nouvelle analyse de tous les avis, un rejet d’alerte
ni une clôture GitHub. Les nombres affichés dans les bannières correspondaient aux états réellement ouverts respectifs, et non au nombre de lignes renvoyées non filtrées.
et non au nombre de lignes renvoyées non filtrées.

| Source ou paramètre                  | Résultat observé (instantané)                   | Action restante                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Alertes Dependabot ouvertes / rejetées        | `182` / `0`; un enregistrement corrigé supplémentaire a été renvoyé | Relancer la requête paginée et vérifier les états maintenant que les PR sont fusionnées                  |
| Alertes d’analyse du code ouvertes          | `0`                                          | Ne pas déduire la configuration complète de l’analyseur à partir d’une liste vide                            |
| Avis du dépôt              | `0`                                          | Ne prouve pas l’absence de défauts non divulgués                                               |
| Alertes de détection des secrets             | **NON VÉRIFIÉ**, HTTP `404`                   | L’administrateur doit distinguer un accès indisponible d’une analyse désactivée                  |
| PR ouvertes créées par Dependabot       | `0`                                          | Les PR de remédiation ont été préparées manuellement, et non par un bot                                   |
| Configuration de la configuration par défaut de CodeQL | **NON VÉRIFIÉ**, HTTP `403`                   | L’administrateur doit vérifier les paramètres effectifs                                             |
| Mises à jour de sécurité / paramètres des alertes | **NON VÉRIFIÉ**, HTTP `404`                   | Aucun paramètre n’a été modifié                                                                  |
| Signalement privé                  | L’API a renvoyé `enabled: false`                | Suivre [SECURITY.md](SECURITY.md) et MSRC ; ne pas activer d’alternative sans approbation |

Le registre privé **des 185 lignes d’alertes** conserve les 182 enregistrements qui étaient ouverts au moment de
l’instantané ainsi que les trois enregistrements corrigés déjà obsolètes dans la référence. Il comprend l’identifiant source,/l’
GHSA/CVE, le CVSS, le package/l’écosystème, le manifeste et les lignes de référence, l’exemple, la plage
affectée, la première version corrigée, la relation de dépendance, l’état des PR bot, l’ancienneté UTC, la référence,
les versions/actuelles, l’état GitHub, le groupe de correctifs et le traitement. Les données manquantes de l’API sont explicitement
marquées **NON VÉRIFIÉ**. Les trois entrées corrigées déjà obsolètes dans la référence ne sont pas
attribuées à ces modifications et n’ont pas été rejetées. Aucune clôture en direct n’est attribuée à
ce travail.

### Groupes de remédiation des dépendances

Les huit PR ci-dessous ont toutes été fusionnées dans `main` le 3 décembre 2026.

| Périmètre                     | Instances d’origine nouvellement traitées | PR de sécurité     | Migration actuelle |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Module 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Module 03, y compris Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Module 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Module 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

La migration complète du module 04 (#1301) remplace la mise à jour minimale de dépendance héritée
mise à jour (#1282); les deux ont été fusionnées. Le décompte des instances correspond à la réconciliation avec les plages d’origine
consignée dans l’instantané ci-dessus et ne représente pas le nombre actuel d’alertes.

## Suivi de la migration et de l’exécution native

Toutes les PR de ce tableau ont été fusionnées dans `main` (le 3 décembre 2026). Les preuves locales
ont été consignées sur les sources de chaque PR avant fusion, et non sur `main`; l’exécution hébergée ultérieure
le `main` est décrite dans [CI, couverture des mises à jour et
reproduction](#ci-update-coverage-and-reproduction). **RÉUSSITE** signifie que la vérification locale indiquée a réussi sur la source consignée. Les simulations de fournisseurs testent l’intégration du SDK
sans prouver l’accès à un fournisseur réel. Les suites partagées et les vérifications natives
chevauchantes de
l’/Inspector ne doivent pas être additionnées comme des décomptes indépendants d’applications
.

| Module | Action et preuve                                                                                                                                                                                                                   | PR fusionnée       | Limite explicite                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Hôte corrigé/client/rôles de modèles, découverte, MRTR, fédération et affirmations sur le contrôle des données ; réussite de quatre références locales et du lint Markdown ciblé                                                                                           | [#1293][pr1293] | Trois diagrammes examinés à partir des sources, non rendus                                                                                  |
| 01     | Remplacement d’API/fictives et obsolètes pour quatre langages ; C#/compilation Java, Python/chargement JS/vérification de syntaxe réussie ; 36 échanges réels sur le réseau, dans un périmètre limité ; vérifications finales du schéma JSON                                                                                | [#1302][pr1302] | Exemples intégrés testés séparément ; conformité complète en amont non certifiée                                                    |
| 02     | Leçons de sécurité OAuth actuelles/et exemple protégé du SDK officiel ; installation npm propre/compilation, 21 tests, liste Inspector protégée distincte/deux appels                                                                                      | [#1284][pr1284] | Navigateur/fournisseur/CIMD/l’intégration cloud et l’actualisation finale des avis restent non vérifiées                                          |
| 03     | Restauration des 14 racines npm ; 13 compilations plus vérification de syntaxe JS, six suites ciblées et 14 vérifications centrales du protocole ; sept compilations .NET/test de fumée partagé ; six racines Java/19 tests ; six groupes natifs Rust ; 46 vérifications Python                              | [#1289][pr1289] | Un délai d’expiration au démarrage d’un processus enfant Python est survenu ; une nouvelle exécution complète, inchangée, a réussi ; modèles en direct/identité/éditeur/déploiement non vérifié |
| 04     | JS/TS : quatre vrais tests de protocole ; Python/pagination : cinq tests et les deux clients documentés ; test de fumée HTTP .NET autonome et géré par Aspire ; trois tests Java et vérification propre ; huit opérations Inspector                                | [#1301][pr1301] | Les données d’achèvement sont explicitement simulées ; déploiement cloud et actualisation finale de l’audit npm non vérifiés                              |
| 05     | Remplacement des canaux de communication auxiliaires hérités par des flux actuels explicites, des appels gérés par le fournisseur et des exemples exécutables ; 31 vérifications Python, quatre tests Java, vérifications hors ligne du notebook et cinq opérations Inspector                                      | [#1285][pr1285] | Azure en direct/Foundry/recherche/courtiers/qualité et analyse NVD non vérifiées                                                             |
| 06     | Remplacement des API fictives de contribution de la bibliothèque standard/par un serveur CSV réel et limité ; six tests, client documenté et vérification de la liste Inspector/appel de filtrage réussi                                                                                   | [#1296][pr1296] | Aucun accès URL ni/accès aux fichiers ; publication et autres plateformes non vérifiées                                                                 |
| 07     | API non prises en charge remplacées/statistiques/allégations de conformité par trois scénarios synthétiques fondés sur les sources ; neuf tests, listes côté client et Inspector/appel de perte décimale réussi                                                                  | [#1298][pr1298] | Aucune validité clinique ni aucun dossier médical électronique actif/finance/allégation concernant un fournisseur ; prise en charge des révisions du serveur externe non vérifiée                          |
| 08     | Pseudocode incomplet remplacé par la recherche documentaire et le flux client actuels ; sept nouveaux tests, six tests SQLite-sidecar conservés et liste Inspector/appel de recherche réussi                                                               | [#1297][pr1297] | Le sidecar est un simple auxiliaire Python, pas un point de terminaison MCP                                                                     |
| 09     | Suppression du blocage Chainlit/Semantic Kernel `mcp<2` ; stdio local actuel/HTTP par défaut et CLI de plan d'étude limitée ; 11 vérifications unittest, compilation et commandes documentées réussies                                                           | [#1286][pr1286] | Le point de terminaison public Learn a rejeté la découverte moderne ; l'interopérabilité explicite optionnelle avec les versions antérieures est distincte                        |
| 10     | Unification des laboratoires SDK actuels et suppression des arborescences Inspector obsolètes intégrées ; 17 tests dans des environnements pip verrouillés par hachage et uv gelés ; écouteurs réels, Chromium, Git temporaire et lancement d'éditeur capturé ; preuve par CLI et interface graphique Inspector réelle | [#1290][pr1290] | Inférence en direct, Toolkit authentifié/interface Copilot, clonage externe et interface graphique réelle de l'éditeur non vérifiés                             |
| 11     | Ajout d'une base de données canonique/application RAG pour les 13 leçons ; 39 tests réussis, un test de base de données active ignoré ; régression de découverte réelle et vérifications des outils Inspector                                                                                 | [#1283][pr1283] | PostgreSQL actif/RLS, identité, embeddings, déploiement et charge non vérifiés                                                     |
| 12     | Correction de la configuration et de la compatibilité des outils/limites de sécurité ; destinations locales et externes validées ; vérifications existantes de la calculatrice et vérifications modernes brutes réussies                                                                                   | [#1288][pr1288] | Interface actuelle de l'application/OAuth/étapes cloud non exécutées                                                                                 |

L'inventaire actuel restreint complète les 77 racines candidates initiales
par de nouvelles suites partagées et des exemples de remplacement. Il consigne
séparément les dépendances déclarées, les environnements d'exécution testés et le comportement
observé sur le réseau. Les leçons documentaires, racines agrégées, notebooks, auxiliaires, clients et
bundles de lancement supprimés ne sont pas présentés comme des serveurs fonctionnant indépendamment.
Les déclarations et fichiers de verrouillage SDK actuels sont conservés pour assurer la reproductibilité par rapport
aux preuves natives consignées, et non comme garanties permanentes de compatibilité. L'ancienne
contrainte de `mcp<2` par défaut du Module 09 a été supprimée. Aucune déclaration conservée
ne bloque un correctif pour les plages d'alertes initiales ; cette conclusion ne remplace
pas les nouvelles analyses d'avis bloquées. L'inventaire privé des décisions de verrouillage
distingue les déclarations SDK réelles des résultats de recherche large portant sur des noms ou
propriétés de projets.

## Modifications du protocole et des recommandations de sécurité

| Exigence             | Implémentation ou vérification                                                                                                             | Limite                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Noyau sans état          | Découverte réelle ; requête `_meta`, identité du serveur, résultats complets ; aucune négociation ancienne/en-tête de session dans les parcours modernes testés        | Il ne s'agit pas d'une suite exhaustive de conformité au SDK amont                                                            |
| Transport               | Clients stdio et Streamable HTTP natifs/serveurs ; routage HTTP moderne/vérifications des résultats                                                  | Les politiques de proxy, navigateur, déploiement et origine en production exigent une validation propre à l'environnement              |
| MRTR                    | Résolution effective des entrées par le client/intégration du fournisseur, réponses typées et état protégé dans les exemples concernés                 | L'intégrité ne garantit ni la consommation unique ni l'idempotence des effets ; une répétition exacte autorisée peut reproduire un effet |
| Preuve de découverte      | Les clients Python envoient explicitement une découverte, valident `DiscoverResult`, puis l'adoptent                                                   | Le mode forcé `discover()` seul peut renvoyer des données synthétiques en cache et ne constitue pas une preuve réseau                       |
| Résultat/comportement du cache   | Les vérifications brutes couvrent `resultType`, les champs de cache, l'identité du serveur, le listage déterministe et les entrées invalides/manquantes dans les suites nommées       | La normalisation par Inspector ne prouve pas la validité de chaque champ brut                                                 |
| Pagination              | Catalogue immuable de 12 ressources, pages de quatre éléments, validation des curseurs, entrées lisibles et erreurs de curseur périmé/invalide                  | Aucune garantie de sémantique d'instantané multi-rédacteur en production                                                      |
| Fonctionnalités obsolètes     | Sampling/Roots/Distinctions Logging, remplacements actuels, abonnements facultatifs/étiquetage de la progression et de l'extension Tasks                | Aucune affirmation selon laquelle toutes les extensions facultatives ont été déployées ou testées                                            |
| OAuth et autorisation | Responsabilités du serveur de ressources par rapport à celles du client/fournisseur, vérifications de l'audience/émetteur/portée, aucune transmission directe de jeton, recommandations CIMD/PKCE/SSRF | Intégration interactive de l'émetteur et contrôles multilocataires en production non vérifiés                              |
| Confiance et effets de bord  | Autorisation liée à l'appelant, entrées limitées, moindre privilège, contenu d'outil non fiable et recommandations de rapprochement                      | Aucune affirmation générale selon laquelle les handles, annotations ou filtres de contenu imposent l'autorisation                         |

Une recherche de motifs obsolètes dans les sources suivies a produit **19** correspondances, classées plutôt
que supprimées aveuglément : quatre appels valides au constructeur stdio C# , six assertions d'absence
d'en-têtes de session, une assertion intégrée sur la méthode d'échantillonnage MRTR, une initialisation
du générateur de clés RSA et sept utilisations/tests de la classe SDK `ClientSession`
. Ces éléments ne démontrent pas un comportement réseau ancien. Les comparaisons historiques,
modes explicites de compatibilité externe, alias CLI et explications des fonctionnalités
obsolètes restent volontairement signalés.

Une revue statique indépendante ciblée des limites de confiance modifiées en production
n'a signalé **aucune nouvelle vulnérabilité source à haut niveau de confiance dans le périmètre
examiné**. Il ne s'agissait pas d'une évaluation de sécurité couvrant toute la base de référence, l'exécution, les dépendances, le déploiement ou d'une évaluation formelle.
Les preuves restreintes conservent les limites liées aux cas particuliers du SDK ; aucune
découverte sensible n'a été publiée sous forme d'avis public.

## Preuves des analyses et lacunes

| Vérification                           | Preuves actuelles                                                                                                              | Réserve                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Plages d'alertes GitHub initiales    | Les 185 identifiants initiaux ont tous été rapprochés dans l'instantané du 3 décembre : 182 ouverts et trois corrigés mais périmés dans la base de référence ; 182 désormais résolus localement       | État historique, non actuel, des alertes ; ne couvre pas les nouveaux avis et n'attribue pas de clôture effective à ce travail         |
| Audits npm                      | Plusieurs audits ciblés ont réussi ; plusieurs actualisations finales ont renvoyé HTTP `429`; échecs TLS du point de terminaison direct conservés            | **NON VÉRIFIÉ** en cas d'échec ; les graphes antérieurs limités à la sécurité ne sont pas des résultats d'audit de la migration moderne             |
| NuGet                           | Douze analyses de projets n'ont signalé aucune vulnérabilité connue dans les vérifications des propriétaires compilés                                           | Ne prouve pas la sécurité globale des applications                                                                        |
| Cargo                           | Six audits natifs ont réussi après correction ; avertissements informatifs de maintenance conservés                                       | Les correspondances d'avis et les nombres d'instances d'alertes GitHub sont des mesures différentes                                     |
| Vérification des dépendances Java           | Base de données NVD/accès API incomplet                                                                                            | **NON VÉRIFIÉ**, pas une analyse sans problème                                                                             |
| Python                          | Preuves d'audit natif antérieures conservées ; les nouveaux environnements épinglés se restaurent et réussissent `pip check`                                  | La cohérence des dépendances n'est pas une analyse de vulnérabilités ; les résultats antérieurs ne certifient pas chaque environnement final |
| Build source facultatif d'Inspector | Substitutions explicites du Module 10 : audits racine, web et lanceur à zéro ; échec de l'actualisation du sous-projet CLI distinct `429`/TLS | Version source, publication npm, CLI, interface graphique et audit de toute l'arborescence sont des affirmations distinctes                           |
| CodeQL                          | Les vérifications de PR du Module 03 ont réussi cinq analyses de langages ; l'exécution [`main` sur `5fea3b7`][main-codeql] a réussi les six (ajoute Actions)   | Les exécutions observées ne prouvent pas la configuration à l'échelle du dépôt ; les paramètres de configuration par défaut sont **NON VÉRIFIÉS**       |
| Secrets                         | L'analyse finale expurgée de l'arbre de travail a trouvé un JWT de laboratoire inchangé et expiré ; aucun identifiant actif confirmé ; API inaccessible         | Ni vérification de validité des identifiants actifs ni analyse complète de l'historique ; aucune rotation ni réécriture de l'historique                      |

Les vérifications de la CLI Inspector ont utilisé le commit source officiel
`2069a1a4d8c777360621f4c90c04017012bd5fae`. Version `2.17.0` dont l'exécution a été
établie à partir de cette source. La parité avec la publication npm est restée indisponible.
Le Module 10 documente des substitutions ciblées et reproductibles pour les outils facultatifs ainsi qu'une preuve
distincte de l'interface graphique ; ces résultats ne certifient pas l'arborescence CLI intacte utilisée ailleurs.

## CI, couverture des mises à jour et reproduction

[La PR #1281][pr1281] a ajouté une validation native filtrée par chemin, la découverte des manifestes,
les liens de dépendance des suites partagées et la couverture Dependabot. Elle a été fusionnée dans
`main`.

### Preuves hébergées actuelles sur `main`

À `main` commit `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, qui comprend toutes les
PR de migration et du parcours débutant :

- L' [exécution de validation des exemples][main-ci] (événement push ; [définition du
  workflow](.github/workflows/samples-ci.yml)) **a réussi : 29 tâches sur 29
  réussies**. Elles comprennent la tâche de sélection et **28 unités d'exécution natives**
  (6 Cargo, 8 Maven, 3 npm, 2 NuGet et 9 pip). Aucune n'a été ignorée.
- L' [exécution CodeQL][main-codeql] a réussi les **six** tâches d'analyse : Rust,
  Actions, Python, JavaScript/TypeScript, Java/Kotlin et C#. GitHub a indiqué
  comme événement `dynamic`; la configuration effective par défaut reste
  **NON VÉRIFIÉE** (voir [le tableau des paramètres](#historical-security-alert-snapshot-and-local-applicability)).
- Une nouvelle exécution locale au même commit a réussi **50** tests de régression de l'infrastructure
  (l'instantané antérieur ci-dessous en indiquait 49). Le rapport de sélection complet a de nouveau
  découvert **71** entrées d'écosystèmes/répertoires couvrant **99** fichiers de manifeste et de verrouillage
  suivis, **28** unités exécutables et **43** membres couverts
  par une suite partagée.

Les PR ultérieures du parcours débutant concernent principalement la documentation, mais quatre d'entre elles
(#1323, #1325, #1329 et #1332) ont aussi modifié des notebooks, du code ou des tests, et
la PR #1332 a modifié le registre des exemples. Ces changements sont postérieurs aux preuves préalables à la fusion du suivi du module
; l'exécution hébergée réussie sur `main` les couvre.
Cette exécution ne démontre pas l'accès à un fournisseur actif, le comportement des outils graphiques ou
des technologies d'assistance, la confidentialité des fichiers de jetons Windows, ni le fonctionnement de chaque exemple
intégré à la documentation.
Les Modules 00, 01 et 12 n'ont aucune unité d'exécution hébergée ; leurs preuves sont les
vérifications locales et intégrées antérieures consignées ci-dessus, et non la matrice hébergée.

### Preuves historiques avant fusion

Dans l'instantané antérieur des sources intégrées (`a76d99d1…`):

- **77** candidats initiaux à l'audit conservent des classifications explicites.
- **71** entrées d'écosystèmes/répertoires découvertes couvrent **99** fichiers de manifeste
  et de verrouillage suivis.
- **28** unités d'exécution natives se couvrent elles-mêmes et couvrent **43** membres de suites
  partagées ; aucune de ces 71 entrées n'est écartée silencieusement.
- **49** tests de régression de l'infrastructure ont réussi, notamment pour la couverture réelle du YAML Dependabot
  le routage du client autonome/de la pagination/des auxiliaires et les chemins de solutions
  suivies.
- L'inventaire statique régénéré a trouvé **72** déclarations de dépendances et
  analysé **96** fichiers Python. L'analyse syntaxique n'est pas une exécution de programme.

Les décomptes utilisent des dénominateurs distincts et explicites. Une suite partagée n'est pas répétée
pour chaque projet de production. Le workflow n'exécute pas tous les exemples Markdown intégrés ; les preuves
distinctes du Module 01 pour quatre langages ne doivent pas être
présentées comme une couverture de la matrice hébergée.

Les tableaux exacts d'arguments d'installation/build/test par unité sont maintenus dans
[le registre des exemples](../../.github/samples.json) et expliqués dans
[la documentation du lanceur](.github/scripts/README.md). Les commandes manquantes, les codes de sortie
non nuls et une découverte de tests vide provoquent un échec plutôt qu'une omission.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

La commande ci-dessus crée un rapport de sélection local ; ne commitez pas les journaux générés
ni les exports authentifiés. La compilation syntaxique Python n'est pas un build de paquet,
et la réussite du sélecteur ne signifie pas la réussite de la matrice applicative.

La [première exécution d'intégration][initial-ci] a échoué à cause d'un chemin de solution incorrect du Module 04
et de manifestes antérieurs manquants des Modules 08/10. Ces derniers ont été fournis par
leurs migrations. Une deuxième exécution a confirmé le défaut de chemin de solution. Il a été
corrigé dans la PR #1281, avec un test de régression qui échoue avant la correction. La
deuxième exécution a réussi ses 28 autres tâches, y compris les remplacements des Modules 08/10.
L' [exécution corrigée des sources combinées][final-ci] a validé la révision avant fusion
`a76d99d1…`: **SUCCÈS, 29 tâches sur 29 réussies**. Elles comprenaient la tâche de découverte
et d'infrastructure ainsi que les **28 unités d'exécution natives**. Aucune tâche n'était
en attente, annulée, échouée ou ignorée lors de la lecture du résultat final. Les omissions de cas de test
documentées, comme le cas de la base de données active, restent applicables ; la réussite des tâches
ne démontre pas une couverture d'intégration active ni de chaque exemple intégré à la documentation.

### Historique d'intégration

Les PR des modules ont été préparées sous forme de piles natives et de PR indépendantes, puis fusionnées
dans `main` le 3 décembre 2026. L'ancien ordre de revue est conservé à titre
de référence :

- Pile native **1287**: [#1278][pr1278] puis [#1284][pr1284].
- Pile native **1299**: [#1279][pr1279], [#1289][pr1289], puis [#1301][pr1301];
  La suite .NET du Module 04 utilise l'auxiliaire du Module 03.
- Pile native **1300**: [#1277][pr1277] puis [#1290][pr1290].
- Les autres PR de modules étaient indépendantes. Les mises à jour des documents historiques racine
  figurent dans [#1280][pr1280]; ce rapport et l'infrastructure CI figurent dans
  [#1281][pr1281].

Base de pile/ordre/tête/gardes de file d'attente vérifiés avant l'enregistrement et
postconditions exactes vérifiées ensuite. L'enregistrement des piles n'a **pas** en soi fusionné
de PR, activé la fusion automatique, ignoré d'alertes, rebasé les branches d'autres propriétaires ni modifié
paramètres. Les fusions ultérieures sont consignées dans l’historique des PR.

## Documentation et tâches restantes pour les opérateurs

Les références locales manquantes et les destinations retirées initialement confirmées ont été
corrigées ou supprimées dans les PR de leurs modules respectifs. Les liens de remplacement ont été
vérifiés, et non supposés. Les destinations à accès restreint/ou conditionnelles restent
explicitement non vérifiées. Les résultats d’analyse limités à un périmètre donné ne prouvent pas que l’ensemble du dépôt est exempt de problèmes :
les problèmes de formatage subsistants, notamment les lignes longues dans les modules 01/02/04 et
certains contenus avancés, sont signalés dans les PR correspondantes. Une vérification complète des liens Markdown avant fusion a résolu
818 références locales **818 références locales** dans **174
documents**. Sur **449 cibles externes**, **441** ont répondu avec succès ; huit restent
non vérifiées en raison de réponses refusées/ou conditionnelles, de délais d’attente réseau ou de deux
pages de navigation sociale GitHub renvoyant une erreur HTTP 404 en accès anonyme. Les ancres, le HTML brut,
les URL d’exécution et le comportement de l’interface en session authentifiée n’ont pas été certifiés. Une vérification distincte, limitée aux références locales,
des documents en anglais lors de cette actualisation (hors de `translations/` et de
`translated_images/`) a trouvé **1 520 références à des fichiers locaux** dans **175 documents**
et aucune cible réellement manquante ; le seul élément signalé est un faux positif lié à un bloc de code
dans `03-GettingStarted/10-advanced/README.md`. Elle a utilisé une
méthode de comptage différente de celle des chiffres historiques ci-dessus ; les deux ensembles ne sont donc pas
comparables. Elle n’a pas non plus revérifié les liens externes, qui restent **NON VÉRIFIÉS**
pour l’état après fusion.

Chaque source Markdown en anglais modifiée doit être retraduite après révision. Chaque
PR de module et du parcours débutant indique les chemins exacts de ses sources ; le
dernier `retranslation-paths.json` à accès restreint fournit l’ensemble des chemins pour les PR de migration. Cette
actualisation modifie également `README.md`, `changelog.md` et `REMEDIATION_REPORT.md`.
Ne modifiez pas manuellement les traductions générées. Au `main` commit `5fea3b7`, aucun commit
n’a modifié `translations/` depuis le 2 décembre 2026 ; les copies traduites ne reflètent donc pas encore
les modifications fusionnées en anglais. Seul `samples-ci.yml` est suivi dans
`.github/workflows/`; le workflow de traduction qui `AGENTS.md` fait référence à
n’est pas présent dans cette copie du dépôt. Les mainteneurs doivent confirmer le processus
Co-op Translator maintenu plutôt que de supposer que la régénération a eu lieu.

Les actions restantes nécessitent un mainteneur autorisé ou un environnement approuvé :

1. Maintenant que les PR sont fusionnées, relancer tous les exports paginés d’alertes et de nouvelles
   analyses natives des avis de sécurité, puis les comparer à l’instantané historique ci-dessus.
   Ne pas considérer les alertes comme closes du seul fait que les correctifs ont été fusionnés. Réconcilier les trois
   enregistrements périmés de la référence initiale avant toute clôture.
2. Confirmer les paramètres d’analyse des secrets, de protection des push et de mises à jour de sécurité, ainsi que
   la couverture effective de CodeQL. Suivre les procédures MSRC pour les signalements sensibles.
3. Effectuer les vérifications en conditions réelles de l’émetteur/PKCE/CIMD, de la base de données/RLS, du modèle, du cloud/proxy, de l’interface utilisateur et du
   déploiement à l’aide de ressources et d’identifiants approuvés. Ne pas considérer les simulations
   ou les dispositifs de test en boucle locale comme ces intégrations.
4. Examiner les limites des SDK en amont et les éléments relatifs aux analyses bloquées, et vérifier la
   suite complète de tests de conformité avant de déclarer une conformité totale.
5. Régénérer les traductions selon le processus maintenu et confirmer qu’il
   a été exécuté, car les modifications fusionnées en anglais ne s’y reflètent pas encore.

**En résumé:** les modifications de migration et du parcours débutant ont été fusionnées dans
`main`. Au `5fea3b7`, les exécutions hébergées de validation Sample (29 tâches sur 29) et de CodeQL
(six analyses sur six) ont réussi, les exemples pédagogiques internes disposent de solutions de remplacement hors ligne fonctionnelles et à jour, et les lacunes restantes sont consignées. L’état actuel
de l’onglet Security n’a pas été interrogé à nouveau pour ce rapport : les 182 alertes ouvertes
de l’instantané historique datent d’avant les fusions et ne constituent pas un décompte actuel.
La certification complète du déploiement, des analyseurs et du protocole
n’est **pas établie**.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->