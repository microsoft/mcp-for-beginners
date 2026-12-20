<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Rapport de remédiation du cursus MCP

## Verdict et périmètre

**Statut actualisé le 3 décembre 2026, d'après `main` à
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Les PR de migration décrites ci-dessous
(#à #1302) et les PR du parcours débutant (#à #1332) ont été
fusionnées dans `main`; aucune autre PR n'était ouverte au moment de cette vérification. Les
exemples de première partie ciblent MCP `2026-07-28`, avec des preuves d'exécution native hors ligne pour les
périmètres ci-dessous. Il ne s'agit **ni d'une validation de sécurité ni d'une certification de chaque
SDK, déploiement, intégration externe ou extrait de documentation**.

L'audit initial a commencé à `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. La
révision combinée de validation des sources est
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Les preuves par module ci-dessous ont été
consignées à partir de ces révisions antérieures à la fusion et sont **historiques**; ; les
preuves hébergées actuelles figurent dans [CI, couverture des mises à jour et
reproduction](#ci-update-coverage-and-reproduction). Ce rapport remplace les
déclarations d'état de migration figurant dans l' [audit historique](AUDIT_REPORT.md); il
ne modifie pas les résultats initiaux de cet audit.

Les modules **00 à 12** sont couverts. Les éléments générés `translations/` et
`translated_images/` n'ont été ni modifiés ni comptabilisés comme programmes de première partie.
Les exports bruts de sécurité authentifiés, le registre complet des alertes, les preuves de sécurité des sources
et les journaux détaillés des commandes restent dans les artefacts de session à accès restreint, et non dans
ce dépôt public.

## Base officielle

Les versions officielles des/spécifications ont été vérifiées les 2 et 3 décembre 2026. L'
historique complet des versions de la spécification ne contenait aucune révision stable plus récente ni
RC plus récente. L'ancien `2026-07-28-RC` n'est pas la révision finale.

| Composant                            | Cible observée                                          | Preuve officielle                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, finale                                      | [Spécification][spec], [version][spec-release], [journal des modifications][spec-changelog]                |
| SDK Python                           | `mcp==2.3.0`                                             | [Version][python-release]                                                                  |
| SDK TypeScript                       | client modulaire/serveur/cœur `2.4.0`; adaptateur Node `2.1.2` | [Version][typescript-release]                                                              |
| Ancien package TypeScript monolithique | `@modelcontextprotocol/sdk` version `1.32.2`             | [Version][legacy-typescript-release]; pas un SDK monolithique `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [Version][csharp-release]                                                                  |
| SDK Java / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| SDK Rust                             | `rmcp` `3.12.1`                                          | [Version][rust-release]                                                                    |
| Go                                   | Sans objet                                           | Aucune source Go suivie ni `go.mod` dans le périmètre                                                  |
| MCP Inspector                        | Version officielle du code source `2.17.0`                         | [Version][inspector-release]; exécution des sources, et non installation réussie de l'artefact npm |
| Sécurité / autorisation             | Révision `2026-07-28`                                    | [Guide de sécurité][security-spec], [autorisation][authorization-spec]                    |

Les chaînes d'outils testées étaient Node `26.14.0`, CPython `3.13.17`, SDK .NET `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`et Rust `1.100.1`.
Il s'agit de **versions testées**, et non d'une preuve que toutes les versions minimales déclarées du runtime
fonctionnent. Les outils et environnements étaient isolés ; aucun runtime global, identifiant
paramètre de sécurité ni validation de certificat n'a été modifié.

## Instantané historique des alertes de sécurité et applicabilité locale

> **Instantané historique, et non état actuel des alertes.** Tout ce qui figure dans cette section
> a été recueilli le 3 décembre 2026, entre environ 02:00 et 02:32 UTC, avant la
> fusion des PR de migration. L'état actuel des alertes n'a pas été vérifié à nouveau pour ce
> rapport et n'est pas affirmé ici. Les changements fusionnés ne prouvent pas qu'une alerte
> GitHub est clôturée. Un responsable autorisé doit consulter l'onglet Sécurité
> et relancer les requêtes paginées ((voir [les tâches restantes de l'opérateur
> )](#documentation-and-remaining-operator-work)).

La collecte API paginée finale du **3 décembre 2026, vers 02:00
UTC**, a d'abord renvoyé les mêmes **185 identifiants d'enregistrement** que la
collecte initiale. Toutes les pages ont été collectées. Point important : le point de terminaison interrogé avec
`state=open` comprenait **un enregistrement déjà marqué comme corrigé le 23 octobre**. . Une
requête répétée indépendante a confirmé cet écart. Le décompte des états réels des enregistrements
a donné **184 alertes ouvertes**, et non 185. L'export historique est conservé
sans supprimer silencieusement l'enregistrement corrigé. Une requête finale à **02:32 UTC**
a renvoyé **182 enregistrements ouverts plus cet enregistrement déjà corrigé**. Les lectures API individuelles directes
ont confirmé que les deux autres enregistrements critiques obsolètes de la base sont devenus corrigés
à 02:28 UTC. Aucune clôture n'est attribuée aux PR de migration, qui n'étaient pas encore
fusionnées à ce moment-là.

| Gravité  | Ouvertes auparavant | Ouvertes à la fin | Nouvellement hors de la plage d'origine localement | Corrigées pendant l'audit, déjà obsolètes dans la base | Toujours dans la plage d'origine localement |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Critique  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Élevée      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Moyenne    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Faible       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Total** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Il s'agit de **décomptes d'instances d'alerte**, et non d'avis uniques ou de chemins d'exploitation avérés
. Le rapprochement a comparé la plage fournie pour chaque avis à la plage d'origine
et aux fichiers de verrouillage d'intégration validés :

- **75** instances ont conservé des packages en dehors de leur plage d'origine.
- **98** instances ont des packages absents des arborescences de dépendances régénérées.
- **9** instances concernent des manifestes obsolètes de dépendances intégrées qui ont été supprimés.
- **2 enregistrements initialement ouverts** étaient déjà résolus dans la base et ont été
  marqués comme corrigés par GitHub pendant l'instantané.
- **1 enregistrement supplémentaire corrigé** était également déjà résolu dans la base.

L'absence n'est pas un résultat de test : les preuves concernant les programmes de remplacement sont consignées
séparément. Une comparaison locale des plages ne constitue pas une nouvelle analyse de toutes les alertes, un rejet d'alerte
ni une clôture GitHub. Les décomptes de la bannière de push correspondaient aux
états réellement ouverts, et non aux nombres de lignes renvoyées sans filtrage.

| Source ou paramètre                  | Résultat observé ((instantané))                   | Action restante                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Alertes Dependabot ouvertes / rejetées        | `182` / `0`; un enregistrement corrigé supplémentaire a été renvoyé | Relancer la requête paginée et inspecter les états maintenant que les PR sont fusionnées                  |
| Alertes d'analyse de code ouvertes          | `0`                                          | Ne pas déduire la configuration complète de l'analyseur d'une liste vide                            |
| Avis du dépôt              | `0`                                          | Ne prouve pas l'absence de défauts non divulgués                                               |
| Alertes de détection de secrets             | **NON VÉRIFIÉ**, HTTP `404`                   | L'administrateur doit distinguer l'accès indisponible de l'analyse désactivée                  |
| PR ouvertes créées par Dependabot       | `0`                                          | Les PR de remédiation ont été préparées manuellement, pas par le bot                                   |
| Configuration de l'installation par défaut de CodeQL | **NON VÉRIFIÉ**, HTTP `403`                   | L'administrateur doit inspecter les paramètres effectifs                                             |
| Mises à jour de sécurité / paramètres des alertes | **NON VÉRIFIÉ**, HTTP `404`                   | Aucun paramètre n'a été modifié                                                                  |
| Signalement privé                  | L'API a renvoyé `enabled: false`                | Suivre [SECURITY.md](SECURITY.md) et MSRC ; ne pas activer d'alternative sans approbation |

Le **registre des alertes de 185 lignes** conserve les 182 enregistrements ouverts au moment de
l'instantané et les trois enregistrements corrigés déjà obsolètes dans la base. Il comprend l'identifiant/source,
GHSA,/CVE, CVSS, package,/écosystème, manifeste et lignes de base, exemple, plage
affectée, première version corrigée, relation de dépendance, état de la PR du bot, ancienneté UTC,
de base/versions actuelles, état GitHub, groupe de correctifs et disposition. Les données API
manquantes sont explicitement **NON VÉRIFIÉ**. Les trois entrées déjà obsolètes dans la base ne sont pas
attribuées à ces changements et n'ont pas été rejetées. Aucune clôture en direct n'est attribuée à
ce travail.

### Groupes de remédiation des dépendances

Les huit PR ci-dessous ont toutes été fusionnées dans `main` le 3 décembre 2026.

| Périmètre                     | Instances d'origine nouvellement traitées | PR de sécurité     | Migration actuelle |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Module 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Module 03, y compris Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Module 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Module 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

La migration complète du module 04 (#1301) remplace la mise à jour minimale de dépendance héritée
mise à jour (#1282); les deux sont fusionnées. Les nombres d'instances correspondent au rapprochement de la plage d'origine
consigné dans l'instantané ci-dessus et ne constituent pas un décompte actuel des alertes.

## Suivi de la migration et de l'exécution native

Toutes les PR de ce tableau ont été fusionnées dans `main` (le 3 décembre 2026). Les
preuves ont été consignées sur le code source pré-fusion de chaque PR, et non sur `main`; l'
exécution hébergée ultérieure du `main` est décrite dans [CI, couverture des mises à jour et
reproduction](#ci-update-coverage-and-reproduction). **RÉUSSI** signifie que le contrôle local nommé
a réussi sur la source pour laquelle il a été consigné. Les mocks de fournisseur exercent l'intégration SDK
sans prouver l'accès réel au fournisseur. Les suites partagées et les contrôles natifs qui se chevauchent
de l'/Inspector ne doivent pas être additionnés comme des comptes d'applications indépendants
.

| Module | Action et preuve                                                                                                                                                                                                                   | PR fusionnée       | Limite explicite                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Hôte corrigé/client/rôles du modèle, découverte, MRTR, fédération et affirmations sur le contrôle des données ; quatre références locales et vérification Markdown ciblée réussies                                                                                           | [#1293][pr1293] | Trois diagrammes relus dans les sources, non rendus                                                                                  |
| 01     | A remplacé les API fictives obsolètes de quatre langages ; C/; compilation Java, Python#/; chargement JS/; vérification syntaxique réussie ; 36 échanges réels limités sur le fil ; vérifications finales du schéma JSON/Exemples intégrés testés séparément ; conformité complète en amont non certifiée                                                                                | [#1302][pr1302] | Leçons actuelles sur la sécurité OAuth et exemple protégé du SDK officiel ; installation npm propre                                                    |
| 02     | OAuth actuel/leçons de sécurité et exemple protégé du SDK officiel ; installation npm propre/compilation, 21 tests, liste Inspector protégée séparée/deux appels                                                                                      | [#1284][pr1284] | Navigateur/fournisseur/CIMD/l'intégration cloud et l'actualisation finale des avis restent non vérifiées                                          |
| 03     | Les 14 racines npm se restaurent ; 13 compilations plus la vérification syntaxique JS, six suites ciblées et 14 contrôles centraux du protocole ; sept compilations .NET/test de fumée partagé ; six racines Java/19 tests ; six groupes natifs Rust ; 46 vérifications Python                              | [#1289][pr1289] | Un délai d'attente au démarrage d'un processus enfant Python s'est produit ; la relance complète, sans modification, a réussi ; modèles en direct/identité/éditeur/déploiement non vérifié |
| 04     | JS/TS : quatre tests réels du protocole ; Python/pagination : cinq tests et les deux clients documentés ; test de fumée HTTP .NET autonome et géré par Aspire ; trois tests Java et vérification propre ; huit opérations Inspector                                | [#1301][pr1301] | Les données d'achèvement sont explicitement simulées ; le déploiement cloud et l'actualisation finale de l'audit npm ne sont pas vérifiés                              |
| 05     | A remplacé les canaux auxiliaires hérités par des flux actuels explicites, des appels contrôlés par le fournisseur et des exemples exécutables ; 31 vérifications Python, quatre tests Java, vérifications hors ligne du notebook et cinq opérations Inspector                                      | [#1285][pr1285] | Azure en direct/Foundry/recherche/intermédiaires/qualité et analyse NVD non vérifiées                                                             |
| 06     | A remplacé les API fictives de contribution de la bibliothèque standard/par un serveur CSV réel à périmètre limité ; six tests, client documenté et appel de liste Inspector/du filtre réussi                                                                                   | [#1296][pr1296] | Aucun accès aux URL/ou aux fichiers ; publication et autres plateformes non vérifiées                                                                 |
| 07     | API non prises en charge remplacées/statistiques/affirmations de conformité par trois scénarios synthétiques ancrés dans les sources ; neuf tests, client et liste Inspector/appel avec perte de décimales réussi                                                                  | [#1298][pr1298] | Aucune validité clinique ni aucun EHR réel/financier/prise en charge des révisions du serveur fournisseur ; non vérifiée en externe                          |
| 08     | Le pseudo-code incomplet a été remplacé par la recherche de documents actuelle et le flux de travail du client ; sept nouveaux tests, six tests conservés du sidecar SQLite et liste Inspector/appel de recherche réussi                                                               | [#1297][pr1297] | Le sidecar est un assistant Python ordinaire, pas un point de terminaison MCP                                                                     |
| 09     | Chainlit supprimé/Semantic Kernel `mcp<2` obstacle ; stdio local actuel/HTTP par défaut et CLI de plan d’étude avec limites ; 11 vérifications unittest, compilation et commandes documentées réussies                                                           | [#1286][pr1286] | Le point de terminaison public Learn a rejeté la découverte moderne ; l’interopérabilité héritée explicite facultative est distincte                        |
| 10     | Les laboratoires du SDK actuel ont été unifiés et les arborescences Inspector intégrées obsolètes supprimées ; 17 tests dans les environnements pip verrouillés par hachage et uv figés ; écouteurs réels, Chromium, Git temporaire et lancement d’éditeur capturé ; CLI et preuve de l’interface graphique réelle d’Inspector | [#1290][pr1290] | Inférence en direct, Toolkit authentifié/interface Copilot, clonage externe et véritable interface graphique d’éditeur non vérifiés                             |
| 11     | Ajout d’une base de données canonique/application RAG pour les 13 leçons ; 39 tests réussis, un test ignoré sur base de données en direct ; régression de découverte réelle et vérifications des outils Inspector                                                                                 | [#1283][pr1283] | PostgreSQL en direct/RLS, identité, intégrations, déploiement et charge non vérifiés                                                     |
| 12     | Configuration des outils et compatibilité corrigées/limites de sécurité ; les destinations locales et externes réussissent ; les vérifications existantes du calculateur et des données brutes modernes réussissent                                                                                   | [#1288][pr1288] | interface utilisateur actuelle de l’application/OAuth/étapes cloud non exécutées                                                                                 |

L’inventaire actuel restreint complète les 77 racines candidates d’origine
avec les suites partagées nouvellement introduites et les exemples de remplacement. Il consigne
les dépendances déclarées séparément des environnements d’exécution testés et du comportement
observé sur le fil. Les leçons documentaires, racines agrégées, notebooks, assistants et clients, ainsi que les
offres de lancement supprimées, ne sont pas présentés comme des serveurs fonctionnant indépendamment.
Les déclarations du SDK actuel et les fichiers de verrouillage sont conservés pour permettre la reproductibilité par rapport aux
éléments natifs consignés, et non comme garanties permanentes de compatibilité. La
ancienne `mcp<2` contrainte de la valeur par défaut du module 09 a été supprimée. Aucune déclaration conservée
n’empêche de corriger les plages d’alertes d’origine ; cette conclusion ne remplace pas
les analyses de sécurité récentes bloquées. L’inventaire privé des décisions de verrouillage
distingue les déclarations réelles du SDK des résultats de recherche génériques portant sur les noms ou
propriétés des projets.

## Modifications du protocole et des consignes de sécurité

| Exigence             | Mis en œuvre ou testé                                                                                                             | Limite                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Noyau sans état          | Découverte réelle ; requête `_meta`, identité du serveur, résultats complets ; aucune négociation héritée/en-tête de session dans les chemins modernes testés        | Pas une suite exhaustive de conformité au SDK amont                                                            |
| Transport               | Clients natifs stdio et Streamable HTTP/serveurs ; routage HTTP moderne/vérifications des résultats                                                  | Le proxy de production, le navigateur, le déploiement et les politiques d’origine nécessitent une validation propre à l’environnement              |
| MRTR                    | Résolution réelle des entrées par le client/intégration fournisseur, réponses typées et état protégé dans les exemples concernés                 | L’intégrité ne garantit ni une consommation à usage unique ni l’idempotence des effets ; la répétition exacte autorisée peut répéter un effet |
| Éléments de preuve de découverte      | Les clients Python envoient explicitement la découverte, valident `DiscoverResult`, puis l’adoptent                                                   | Le mode forcé `discover()` à lui seul peut renvoyer des données synthétiques mises en cache et ne constitue pas une preuve sur le fil                       |
| Comportement du/cache des résultats   | Les vérifications brutes couvrent `resultType`, les champs de cache, l’identité du serveur, l’énumération déterministe et les entrées invalides/ou manquantes dans les suites nommées       | La normalisation Inspector ne constitue pas une preuve pour chaque champ brut                                                 |
| Pagination              | Catalogue immuable de 12 ressources, pages de quatre éléments, validation du curseur, entrées lisibles et erreurs de curseur obsolète/et invalide                  | Aucune affirmation concernant la sémantique d’instantané en production avec plusieurs rédacteurs                                                      |
| Fonctionnalités obsolètes     | Échantillonnage/Racines/Distinctions de journalisation, remplacements actuels, abonnements facultatifs/étiquetage de progression et d’extension Tasks                | Aucune affirmation selon laquelle chaque extension facultative a été déployée ou testée                                            |
| OAuth et autorisation | Responsabilités du serveur de ressources par opposition à celles du client/du fournisseur, audience/émetteur/vérifications de portée, aucune transmission de jeton, CIMD/PKCE/consignes SSRF | Intégration interactive de l’émetteur et contrôles de production multi-tenant non vérifiés                              |
| Confiance et effets secondaires  | Autorisation liée à l’appelant, entrées limitées, moindre privilège, contenu d’outil non fiable et consignes de rapprochement                      | Aucune affirmation générique selon laquelle les handles, annotations ou filtres de contenu appliquent l’autorisation                         |

Une recherche des anciens motifs dans les sources suivies a produit **19** correspondances, classées plutôt que
supprimées aveuglément : quatre appels valides à C# stdio-builder, six assertions indiquant que les
en-têtes de session sont absents, une assertion intégrée sur la méthode d’échantillonnage MRTR, une initialisation du générateur de clés
RSA et sept utilisations/tests de la classe du SDK. Cela n’établit pas le comportement hérité sur le fil. Les comparaisons historiques, `ClientSession`
modes de compatibilité externe explicites, alias de CLI et explications des fonctionnalités
obsolètes restent délibérément étiquetés comme tels.
Les explications des fonctionnalités obsolètes restent délibérément étiquetées.

Un examen statique indépendant ciblé des limites de confiance modifiées en production
a signalé **aucune nouvelle vulnérabilité du code source à haut niveau de confiance dans le périmètre examiné
. Il ne s’agissait pas d’une évaluation générale de la base de référence, de l’exécution, des dépendances, du déploiement ou de la sécurité formelle.**. Les éléments de preuve restreints conservent les limites des cas particuliers du SDK ; aucun
constat sensible n’a été publié sous forme d’avis de sécurité public.
Aucun constat sensible n’a été publié sous forme d’avis de sécurité public.

## Éléments de preuve et lacunes des analyses

| Vérification                           | Éléments de preuve actuels                                                                                                              | Réserve                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Plages d’alertes GitHub d’origine    | Les 185 identifiants d’origine ont tous été rapprochés dans l’instantané du 3 décembre : 182 ouverts et trois déjà corrigés dans la référence ; 182 désormais résolus localement       | État historique, et non état actuel des alertes ; aucune couverture des nouvelles alertes ni clôture en direct attribuée à ce travail         |
| Audits npm                      | Plusieurs audits ciblés ont réussi ; plusieurs actualisations finales ont renvoyé HTTP `429`; les échecs TLS du point de terminaison direct sont consignés            | **NON VÉRIFIÉ** là où ils ont échoué ; les graphes antérieurs limités à la sécurité ne sont pas des résultats d’audit de la migration moderne             |
| NuGet                           | Douze analyses de projets n’ont signalé aucune vulnérabilité connue dans les vérifications des projets compilés                                           | Ne prouve pas la sécurité de toutes les applications                                                                        |
| Cargo                           | Six audits natifs ont réussi après correction ; les avertissements informatifs de maintenance sont conservés                                       | Les correspondances d’avis et le nombre d’instances d’alertes GitHub sont des mesures différentes                                     |
| Java dependency-check           | Base de données NVD/Accès à l’API incomplet                                                                                            | **NON VÉRIFIÉ**, il ne s’agit pas d’une analyse sans résultat                                                                             |
| Python                          | Les éléments de preuve d’audit natifs antérieurs sont conservés ; les nouveaux environnements verrouillés s’installent et réussissent `pip check`                                  | La cohérence des dépendances n’est pas une analyse des vulnérabilités ; les résultats antérieurs ne certifient pas chaque environnement final |
| Compilation facultative des sources d’Inspector | Remplacements explicites du module 10 : les audits de la racine, du Web et du lanceur n’ont révélé aucun problème ; l’actualisation du sous-projet CLI distinct a échoué `429`/TLS | Version des sources, publication npm, CLI, interface graphique et audit de l’arborescence complète sont des affirmations distinctes                           |
| CodeQL                          | Les vérifications de PR du module 03 ont réussi cinq analyses de langages ; l’exécution [`main` à `5fea3b7`][main-codeql] a réussi les six (ajoute Actions)   | Les exécutions observées ne prouvent pas la configuration à l’échelle du dépôt ; les paramètres de configuration par défaut restent **NON VÉRIFIÉS**       |
| Secrets                         | L’analyse finale expurgée de l’arborescence de travail a trouvé un JWT de laboratoire inchangé et expiré ; aucun identifiant actif confirmé ; API inaccessible         | Pas de vérification de validité d’identifiants en direct ni d’analyse complète de l’historique ; aucune rotation ni réécriture de l’historique                      |

Les vérifications de la CLI Inspector ont utilisé le commit officiel des sources
`2069a1a4d8c777360621f4c90c04017012bd5fae`. La version `2.17.0` en cours d’exécution a été
établie à partir de ces sources. La parité avec la publication npm est restée impossible à vérifier.
Le module 10 documente des remplacements d’outils facultatifs ciblés et reproductibles, ainsi qu’une preuve
distincte pour l’interface graphique ; ces résultats ne certifient pas l’arborescence CLI vierge utilisée ailleurs.

## CI, couverture des mises à jour et reproduction

[La PR #1281][pr1281] a ajouté la validation native filtrée par chemin, la découverte des manifestes,
les dépendances des suites partagées et la couverture Dependabot. Elle a été fusionnée dans
`main`.

### Éléments de preuve hébergés actuels le `main`

Au `main` commit `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, qui comprend toutes les PR de migration et de parcours débutant :
les PR de migration et de parcours débutant :

- L’exécution [de validation de l’exemple][main-ci] (événement push ; [définition du
  flux de travail](.github/workflows/samples-ci.yml)) **a réussi : 29 tâches sur 29
  ont réussi**. Elles comprennent la tâche de sélection plus **28 unités d’exécution natives**
  (6 Cargo, 8 Maven, 3 npm, 2 NuGet et 9 pip). Aucune n’a été ignorée.
- L’exécution [CodeQL][main-codeql] a réussi les **six** tâches d’analyse : Rust,
  Actions, Python, JavaScript/TypeScript, Java/Kotlin et C#. GitHub a indiqué que son
  événement était de type `dynamic`; la configuration effective par défaut reste
  **NON VÉRIFIÉE** (voir [le tableau des paramètres](#historical-security-alert-snapshot-and-local-applicability)).
- Une nouvelle exécution locale au même commit a réussi **50** régressions d’infrastructure
  (l’instantané antérieur ci-dessous en avait consigné 49). Le rapport de sélection complet a de nouveau
  détecté **71** entrées de répertoires d’écosystèmes couvrant/les manifestes et fichiers de verrouillage suivis **99** les unités exécutables et
  les fichiers de manifeste et de verrouillage suivis, **28** les unités exécutables et **43** les membres couverts
  par une suite partagée.

Les PR ultérieures de parcours débutant sont principalement documentaires, mais quatre d’entre elles
(#1323, #1325, #1329 et #1332) ont également modifié des notebooks, du code ou des tests, et la
PR #1332 a modifié le registre d’exemples. Ces modifications sont postérieures aux éléments de preuve du
suivi des modules avant fusion ; l’exécution hébergée réussie sur `main` les couvre.
Cette exécution n’établit pas l’accès aux fournisseurs en direct, le comportement des outils graphiques ou des
technologies d’assistance, la confidentialité des fichiers de jetons Windows, ni chaque exemple de documentation
intégré au texte.
Les modules 00, 01 et 12 n’ont pas d’unité d’exécution hébergée ; leurs éléments de preuve sont les
vérifications locales et intégrées antérieures consignées ci-dessus, et non la matrice hébergée.

### Éléments de preuve historiques avant fusion

À l’instantané antérieur des sources intégrées (`a76d99d1…`):

- **77** les candidats d’audit d’origine conservent leurs classifications explicites.
- **71** entrées de répertoires d’écosystèmes détectées/couvrent **99** les manifestes suivis
  et les fichiers de verrouillage.
- **28** les unités d’exécution natives se couvrent elles-mêmes et couvrent les **43** membres des suites
  partagées ; aucune de ces 71 entrées n’est écartée en silence.
- **49** régressions d’infrastructure réussies, notamment la couverture réelle du YAML de Dependabot,
  du client autonome/de la pagination/du routage de l’assistant et des chemins de solutions
  suivis.
- L’inventaire statique régénéré a trouvé **72** déclarations de dépendances et
  fichiers Python **96** analysés. L’analyse syntaxique n’est pas l’exécution du programme.

Les nombres utilisent des dénominateurs explicites et différents. Une suite partagée n’est pas répétée
pour chaque projet de production. Les exemples Markdown intégrés ne sont pas tous exécutés par
le flux de travail ; les éléments de preuve distincts sur quatre langages du module 01 ne doivent pas être
présentés comme une couverture de la matrice hébergée.

Les tableaux exacts d’arguments d’installation/de compilation/et de test pour chaque unité sont gérés dans
[le registre d’exemples](../../.github/samples.json) et expliqués dans
[la documentation du lanceur](.github/scripts/README.md). Les commandes manquantes, les codes de sortie non nuls
et l’absence de détection de tests entraînent un échec, pas une omission.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

La commande ci-dessus crée un rapport de sélection local ; ne validez pas les journaux générés
ni les exports authentifiés. La compilation syntaxique Python n’est pas une compilation de paquet,
et la réussite du sélecteur ne signifie pas que la matrice d’application a réussi.

L’exécution [de la première intégration][initial-ci] a échoué à cause d’un chemin de solution incorrect du module 04
et des manifestes antérieurs manquants des modules 08 à/10. Ces derniers ont été fournis par
leurs migrations. Une deuxième exécution a confirmé le défaut du chemin de solution. Il a été
corrigé dans la PR #1281, avec une régression qui échoue avant la correction. La
deuxième exécution a réussi ses 28 autres tâches, y compris les remplacements des modules 08 à/10.
L’exécution [corrigée sur les sources combinées][final-ci] a validé la révision avant fusion
`a76d99d1…`: **SUCCÈS, 29 tâches sur 29 réussies**. Elles comprenaient la tâche de découverte
et d’infrastructure ainsi que les **28 unités d’exécution natives**. Aucune tâche n’était
en attente, annulée, en échec ou ignorée à la lecture du résultat final. Les omissions de cas de test documentées,
comme le cas de la base de données en direct, restent applicables ; la réussite des tâches ne
prouve ni une couverture de l’intégration en direct ni l’exécution de chaque exemple de documentation intégré.

### Historique de l’intégration

Les PR des modules ont été préparées sous forme de piles natives et de PR indépendantes, puis fusionnées
dans `main` le 3 décembre 2026. L’ordre de révision précédent est conservé à titre de
référence :

- Pile native **1287**: [#1278][pr1278] puis [#1284][pr1284].
- Pile native **1299**: [#1279][pr1279], [#1289][pr1289], puis [#1301][pr1301];
  la suite .NET du module 04 utilise l’assistant du module 03.
- Pile native **1300**: [#1277][pr1277] puis [#1290][pr1290].
- Les PR restantes des modules étaient indépendantes. Les mises à jour du document historique à la racine
  figurent dans [#1280][pr1280]; ce rapport et l’infrastructure CI figurent dans
  [#1281][pr1281].

Base de la pile/ordre/tête/les contrôles de file d’attente ont été vérifiés avant l’enregistrement et les conditions postérieures exactes
après. L’enregistrement de la pile n’a pas **lui-même** fusionné les
PR, activé la fusion automatique, fermé les alertes, rebasé les branches d’autres propriétaires ni modifié
paramètres. Les fusions ultérieures sont consignées dans l’historique des PR.

## Documentation et tâches restantes pour les opérateurs

Les références locales manquantes et les destinations obsolètes initialement confirmées ont été
corrigées ou supprimées dans les PR de leurs modules respectifs. Les liens de remplacement ont été
vérifiés, et non supposés. Les destinations conditionnelles à accès restreint/restent
explicitement non vérifiées. Les éléments de preuve issus du lintage ciblé ne signifient pas que l’ensemble du dépôt est exempt de problèmes de formatage : les problèmes conservés, notamment les lignes trop longues dans les modules 01
ne constituent pas une affirmation selon laquelle tout le dépôt est exempt de problèmes : les problèmes de formatage conservés, notamment les lignes trop longues dans les modules 01/02/à 04 ainsi que
certains contenus avancés, sont signalés dans les PR individuelles. Une vérification complète des liens Markdown avant fusion a résolu
818 références locales **dans** documents **174
Sur**. 449 cibles externes **ont répondu avec succès ; huit restent**, **441** non vérifiées en raison de réponses conditionnelles refusées,
de délais d’attente réseau ou de deux/pages de navigation sociale de GitHub renvoyant une erreur HTTP 404 aux utilisateurs anonymes. Les ancres, le HTML brut,
les URL d’exécution et le comportement de l’interface une fois connecté n’ont pas été certifiés. Un passage distinct, limité aux documents anglais, effectué lors de cette actualisation
en dehors de
hors de (et `translations/` a trouvé
`translated_images/`) 1 520 références à des fichiers locaux **dans** 175 documents **et aucune cible réellement manquante ; son unique élément signalé est un faux positif lié à une clôture de bloc de code**
dans
. La méthode de `03-GettingStarted/10-advanced/README.md`comptage utilisée diffère de celle des chiffres historiques ci-dessus : les deux ensembles ne sont donc pas
comparables, et les liens externes n’ont pas été vérifiés à nouveau ; ils restent
NON VÉRIFIÉS **pour l’état après fusion.**
Chaque fichier source Markdown anglais modifié doit être retraduit après révision. Chaque

PR de module et du parcours pour débutants répertorie ses chemins source exacts ; le document
final restreint
fournit l’union des chemins pour les PR de migration. Cette `retranslation-paths.json` actualisation modifie également
et `README.md`, `changelog.md` Ne modifiez pas manuellement les traductions générées. Au `REMEDIATION_REPORT.md`.
commit `main` , aucun commit `5fea3b7`n’a modifié
depuis le 2 décembre 2026 ; les copies traduites sont donc à la traîne par rapport `translations/` aux modifications anglaises fusionnées. Seul
est suivi dans `samples-ci.yml` ; le processus de traduction qui
`.github/workflows/`y fait référence `AGENTS.md` n’est pas présent dans cette copie de travail. Les responsables doivent confirmer le processus Co-op Translator utilisé, plutôt que de supposer qu’une régénération a eu lieu.
Les actions restantes doivent être effectuées par un responsable autorisé ou dans un environnement approuvé :
Maintenant que les PR ont été fusionnées, relancez toutes les exportations paginées des alertes et de nouveaux

scans natifs des avis de sécurité, puis comparez-les à l’instantané historique ci-dessus.

1. Ne considérez pas les correctifs fusionnés comme des alertes clôturées. Rapprochez les trois
   enregistrements périmés par rapport à la référence avant tout rejet.
   Confirmez l’analyse des secrets, la protection contre les envois, les paramètres de mises à jour de sécurité et
   la couverture effective de CodeQL. Suivez les recommandations de MSRC pour les signalements sensibles.
2. Effectuez les vérifications en conditions réelles de l’émetteur
   PKCE
3. CIMD, base de données/RLS, modèle, cloud/proxy, UI et/déploiement avec des ressources et des identifiants approuvés. Ne considérez pas les simulations/ni les configurations de boucle locale comme équivalentes à ces intégrations.
   Examinez les limites des SDK en amont et les éléments de preuve bloqués du scanner, puis vérifiez la
   suite complète de tests de conformité avant d’affirmer une conformité totale.
4. Régénérez les traductions selon le processus en vigueur et confirmez que celui-ci
   a bien été exécuté, car les modifications anglaises fusionnées ne sont pas encore reflétées.
5. En bref
   les modifications de migration et du parcours pour débutants ont été fusionnées dans

**. Au:** , les 29 tâches sur 29 de la validation hébergée de Sample
`main`et les six analyses sur six de CodeQL `5fea3b7`ont réussi ; les exemples pédagogiques de première partie disposent de solutions hors ligne (fonctionnelles et à jour, et les lacunes restantes sont consignées. L’état actuel de) l’onglet Sécurité n’a pas été vérifié à nouveau pour ce rapport : les 182 alertes ouvertes
(dans l’instantané historique sont antérieures aux fusions et ne constituent pas un décompte actuel.) La certification complète du déploiement, des scanners et des protocoles n’est
pas établie.
Les modifications de migration et du parcours pour débutants ont été fusionnées dans
à
; **n’est pas établi**.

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